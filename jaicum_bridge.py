"""Local Bongo Waifu -> Gemini bridge. Python 3.11+, no pip packages."""
import argparse
import ast
import getpass
import json
import os
from pathlib import Path
import secrets
import tomllib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

UPSTREAM = 'https://generativelanguage.googleapis.com/v1beta/openai/chat/completions'
ALIAS = 'jaicum-ai'
MAX_BODY = 1024 * 1024


def read_model(folder):
    tree = ast.parse((folder / 'jaicumai.py').read_text(encoding='utf-8-sig'))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'MODEL' for t in node.targets):
            if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                return node.value.value
    raise ValueError('MODEL not found in jaicumai.py; specify --model.')


def read_api_key(folder):
    key = os.environ.get('GEMINI_API_KEY') or os.environ.get('GOOGLE_API_KEY')
    if key:
        return key.strip()
    for path in (folder / '.streamlit' / 'secrets.toml', Path.home() / '.streamlit' / 'secrets.toml'):
        if path.is_file():
            with path.open('rb') as f:
                key = tomllib.load(f).get('GEMINI_API_KEY')
            if isinstance(key, str) and key.strip():
                return key.strip()
    return getpass.getpass('Gemini API key (hidden, not saved): ').strip()


def prepare(data, prompt, model):
    if not isinstance(data, dict) or not isinstance(data.get('messages'), list) or not data['messages']:
        raise ValueError('Expected a nonempty messages array.')
    messages = data['messages']
    if any(not isinstance(m, dict) or 'role' not in m or 'content' not in m for m in messages):
        raise ValueError('Invalid message format.')
    systems, rest = [], []
    for msg in messages:
        if msg['role'] in ('system', 'developer') and isinstance(msg['content'], str):
            systems.append(msg['content'])
        else:
            rest.append(msg)
    if not rest:
        raise ValueError('No conversation messages supplied.')
    instruction = prompt.strip() + '\n\nFor Bongo Waifu, keep dialogue concise and follow the game context and requested output format. Follow applicable safety rules.'
    if systems:
        instruction += '\n\nGame instructions:\n' + '\n\n'.join(systems)
    # Forward supported chat parameters, not arbitrary URLs or API credentials.
    allowed = ('temperature', 'top_p', 'max_tokens', 'max_completion_tokens', 'stop', 'stream', 'response_format')
    request = {k: data[k] for k in allowed if k in data}
    if 'max_completion_tokens' in request:
        request.pop('max_tokens', None)
    request.update(model=model, messages=[{'role': 'system', 'content': instruction}, *rest])
    return request


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        # Do not log prompts, query strings, keys, or upstream response contents.
        print(f'{self.command} {self.path.split("?")[0]}', flush=True)

    def send_json(self, status, body):
        raw = json.dumps(body, ensure_ascii=False).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def error_json(self, status, message):
        self.send_json(status, {'error': {'message': message, 'type': 'bridge_error', 'code': status}})

    def authorized(self):
        # Desktop client only. Reject browser-origin requests and check a separate local key.
        if self.headers.get('Origin') or not secrets.compare_digest(self.headers.get('Authorization', '').encode(), ('Bearer ' + self.server.local_key).encode()):
            self.error_json(401, 'Use the local bridge API key shown in the terminal.')
            return False
        return True

    def do_GET(self):
        if self.path.rstrip('/') == '/health':
            self.send_json(200, {'status': 'ok'})
        elif self.path.rstrip('/') in ('/v1/models', '/models'):
            if self.authorized():
                self.send_json(200, {'object': 'list', 'data': [{'id': ALIAS, 'object': 'model', 'created': 0, 'owned_by': 'local'}]})
        else:
            self.error_json(404, 'Not found.')

    def do_POST(self):
        if self.path.rstrip('/') not in ('/v1/chat/completions', '/chat/completions'):
            self.error_json(404, 'Not found.')
            return
        if not self.authorized():
            return
        try:
            size = int(self.headers.get('Content-Length', '0'))
            if not 0 < size <= MAX_BODY:
                raise ValueError('Invalid request size.')
            data = json.loads(self.rfile.read(size))
            prompt = self.server.prompt_path.read_text(encoding='utf-8-sig')
            payload = prepare(data, prompt, self.server.model)
        except (ValueError, OSError) as e:
            self.error_json(400, f'Invalid request or unreadable prompt: {e}')
            return
        req = Request(UPSTREAM, data=json.dumps(payload).encode('utf-8'), headers={
            'Authorization': 'Bearer ' + self.server.gemini_key,
            'Content-Type': 'application/json',
            'Accept': 'text/event-stream' if payload.get('stream') else 'application/json',
        }, method='POST')
        try:
            upstream = urlopen(req, timeout=90)
        except HTTPError as e:
            status = e.code
            print(f'Gemini returned HTTP {status}', flush=True)
            e.close()
            self.error_json(status, 'Gemini rejected the request. Check model availability, key, quota, or request settings.')
            return
        except (URLError, TimeoutError, OSError):
            self.error_json(502, 'Could not reach Gemini.')
            return
        try:
            with upstream:
                if payload.get('stream'):
                    self.send_response(200)
                    self.send_header('Content-Type', 'text/event-stream')
                    self.send_header('Cache-Control', 'no-cache')
                    self.end_headers()
                    for line in upstream:
                        self.wfile.write(line)
                        self.wfile.flush()
                else:
                    response = json.load(upstream)
                    response['model'] = ALIAS
                    self.send_json(200, response)
        except (OSError, ValueError):
            print('Response interrupted or invalid.', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, help='Existing JaicumAI folder (read-only)')
    parser.add_argument('--model', help='Override model from jaicumai.py if necessary')
    parser.add_argument('--port', type=int, default=8000)
    args = parser.parse_args()
    folder = args.project
    if folder is None:
        folder = Path(input('Path to existing JaicumAI folder: ').strip().strip('"'))
    folder = folder.expanduser().resolve()
    prompt_path = folder / 'system_prompt.txt'
    try:
        if not prompt_path.read_text(encoding='utf-8-sig').strip():
            raise ValueError('system_prompt.txt is empty.')
        model = args.model or read_model(folder)
        key = read_api_key(folder)
        if not key:
            raise ValueError('Gemini API key is missing.')
        # Random per launch by default. Optional stable key from local environment.
        local_key = os.environ.get('JAICUM_BRIDGE_KEY') or secrets.token_urlsafe(24)
        with ThreadingHTTPServer(('127.0.0.1', args.port), Handler) as server:
            server.prompt_path, server.model = prompt_path, model
            server.gemini_key, server.local_key = key, local_key
            print(f'\nJaicumAI bridge running\nBase URL: http://127.0.0.1:{args.port}/v1\nModel: {ALIAS}\nGemini model: {model}\nLocal API key: {local_key}\nPress Ctrl+C to stop.\n', flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                print('\nBridge stopped.')
    except (OSError, ValueError, SyntaxError) as e:
        parser.exit(1, f'Bridge setup failed: {e}\n')


if __name__ == '__main__':
    main()
