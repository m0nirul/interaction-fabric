import requests
from rich.prompt import Prompt

class Step:
	def __init__(self, steps=None, condition=None):
		self.steps = steps or []
		self.condition = condition

	def run(self, context):
		if self.condition:
			if not self.condition(context):
				return context
		for step in self.steps:
			context = step.run(context)
		return context

class APICallStep:
	def __init__(self, api_url, method='GET', params=None, data=None, headers=None, output_key=None):
		self.api_url = api_url
		self.method = method
		self.params = params
		self.data = data
		self.headers = headers
		self.output_key = output_key

	def run(self, context):
		resp = requests.request(
			self.method,
			self.api_url,
			params=self.params,
			data=self.data,
			headers=self.headers
		)
		try:
			resp.raise_for_status()
		except requests.HTTPError as e:
			context[self.output_key] = f'API error: {e}'
			return context
		context[self.output_key] = resp.json() if resp.headers.get('Content-Type','').startswith('application/json') else resp.text
		return context

class UserPromptStep:
	def __init__(self, prompt, output_key):
		self.prompt = prompt
		self.output_key = output_key

	def run(self, context):
		response = Prompt.ask(self.prompt)
		context[self.output_key] = response
		return context

class Workflow:
	def __init__(self, steps):
		self.steps = steps

	def run(self, initial_context=None):
		context = initial_context or {}
		for step in self.steps:
			context = step.run(context)
		return context