from setuptools import setup, find_packages

setup(
	name='interaction-fabric',
	description='Dynamically craft and manage multi-step API workflows with conditional logic and user prompts.',
	version='0.1.0',
	packages=find_packages(),
	install_requires=[
		'requests>=2.31.0',
		'rich>=13.6.0'
	],
	python_requires='>=3.8',
	author='Your Name',
	author_email='your.email@example.com',
	license='MIT',
	url='https://github.com/your-org/interaction-fabric',
	classifiers=[
		'Programming Language :: Python :: 3',
		'License :: OSI Approved :: MIT License',
		'Operating System :: OS Independent'
	],
)