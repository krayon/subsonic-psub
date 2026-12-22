from setuptools import setup

setup(
    name='pSub',
    version='0.1',
    py_modules=['pSub'],
    install_requires=[
        'click',
        'colorama',
        'pyyaml',
        'packaging',
        'requests[security]',
        'questionary>=2.0.0',    # NOTE: There is a compatibility issue with
        'prompt_toolkit<3.0.52', # questionary <= 2.1.0 and prompt_toolkit >= 3.0.52
        "pygobject",
        "pycairo"
    ],
    entry_points='''
        [console_scripts]
        pSub=pSub:cli
    ''',
)
