import os
import json
from typing import List, Dict

try:
    from openai import OpenAI, AzureOpenAI
except Exception:
    OpenAI = AzureOpenAI = None

try:
    import anthropic
except Exception:
    anthropic = None

import requests


def _extract_system_and_messages(messages: List[Dict]):
    system_text = None
    rest = []
    for m in messages:
        if m.get('role') == 'system' and system_text is None:
            system_text = m.get('content', '')
        else:
            rest.append(m)
    return system_text, rest


class LLMClient:
    def __init__(self, config: Dict):
        self.config = config
        self.provider = os.getenv('PROVIDER', config.get('provider', 'openai'))
        self.temperature = config.get('temperature', 0.2)

        self.model = os.getenv('MODEL', config.get('model'))
        if not self.model:
            if self.provider == 'anthropic':
                self.model = config.get('anthropic', {}).get('default_model', 'claude-3-5-sonnet-latest')
            elif self.provider == 'ollama':
                self.model = config.get('ollama', {}).get('default_model', 'llama3.1:8b')

        if self.provider == 'azure':
            if AzureOpenAI is None:
                raise RuntimeError('openai package not installed')
            api_key = os.getenv(config['azure']['api_key_env'])
            endpoint = os.getenv(config['azure']['endpoint_env'])
            self.deployment = os.getenv(config['azure']['deployment_env'])
            self.client = AzureOpenAI(api_key=api_key, api_version='2024-06-01', azure_endpoint=endpoint)

        elif self.provider == 'openai':
            if OpenAI is None:
                raise RuntimeError('openai package not installed')
            api_key = os.getenv(config['openai']['api_key_env'])
            self.client = OpenAI(api_key=api_key)

        elif self.provider == 'anthropic':
            if anthropic is None:
                raise RuntimeError('anthropic package not installed')
            api_key = os.getenv(config['anthropic']['api_key_env'])
            if not api_key:
                raise RuntimeError('ANTHROPIC_API_KEY not set')
            self.client = anthropic.Anthropic(api_key=api_key)

        elif self.provider == 'ollama':
            self.ollama_base = config.get('ollama', {}).get('base_url', 'http://localhost:11434')
            self.ollama_timeout = int(config.get('ollama', {}).get('timeout_seconds', 120))
        else:
            raise ValueError(f'Unsupported provider: {self.provider}')

    def chat(self, messages: List[Dict], **kwargs) -> str:
        temperature = kwargs.get('temperature', self.temperature)

        if self.provider == 'azure':
            resp = self.client.chat.completions.create(
                model=self.deployment,
                messages=messages,
                temperature=temperature,
            )
            return resp.choices[0].message.content

        if self.provider == 'openai':
            resp = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
            )
            return resp.choices[0].message.content

        if self.provider == 'anthropic':
            system_text, user_assistant_messages = _extract_system_and_messages(messages)
            converted = []
            for m in user_assistant_messages:
                role = m['role']
                if role not in ('user', 'assistant'):
                    role = 'user'
                content = m.get('content', '')
                converted.append({'role': role, 'content': content})

            resp = self.client.messages.create(
                model=self.model,
                temperature=temperature,
                system=system_text or '',
                messages=converted,
            )
            out = []
            for block in resp.content:
                if getattr(block, 'type', None) == 'text':
                    out.append(block.text)
            return '
'.join(out).strip()

        if self.provider == 'ollama':
            url = f"{self.ollama_base.rstrip('/')}/api/chat"
            payload = {
                'model': self.model,
                'messages': messages,
                'stream': False,
                'options': {'temperature': temperature},
            }
            r = requests.post(url, json=payload, timeout=self.ollama_timeout)
            r.raise_for_status()
            data = r.json()
            msg = data.get('message', {})
            return (msg.get('content') or '').strip()

        raise ValueError(f'Unknown provider: {self.provider}')
