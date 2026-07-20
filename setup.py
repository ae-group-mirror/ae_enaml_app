# THIS FILE IS EXCLUSIVELY MAINTAINED by the project aedev.project_tpls v0.3.82
""" setup of ae namespace package portion enaml_app: enaml application widgets, helper functions and classes. """
import pathlib
import sys
from typing import Any
import setuptools


print("SetUp " + __name__ + ": " + sys.executable + str(sys.argv) + f" {sys.path=}")

setup_kwargs: dict[str, Any] = {
    'author': 'AndiEcker',
    'author_email': 'aecker2@gmail.com',
    'classifiers': [
        'Development Status :: 3 - Alpha',
        'Natural Language :: English',
        'Operating System :: OS Independent',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.12',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Typing :: Typed',
    ],
    'description': 'ae namespace package portion enaml_app: enaml application widgets, helper functions and classes',
    'extras_require': {
        'dev': [
            'aedev_project_tpls',
            'ae_ae',
            'anybadge',
            'flake8',
            'mypy',
            'pylint',
            'pytest',
            'pytest-cov',
            'typing',
            'types-setuptools',
        ],
        'docs': [],
        'tests': [
            'anybadge',
            'flake8',
            'mypy',
            'pylint',
            'pytest',
            'pytest-cov',
            'typing',
            'types-setuptools',
        ],
    },
    'install_requires': [
        'atom',
        'enaml',
        'pyqt5',
        'qtpy',
        'ae_base',
        'ae_files',
        'ae_gui',
    ],
    'keywords': [
        'configuration',
        'development',
        'environment',
        'productivity',
    ],
    'license': 'GPL-3.0-or-later',
    'long_description': (pathlib.Path(__file__).parent / 'README.md').read_text(encoding='utf-8'),
    'long_description_content_type': 'text/markdown',
    'name': 'ae_enaml_app',
    'package_data': {
        '': [
            'img/edit_font_size.png',
            'img/open_user_preferences.png',
            'img/light_1/edit_font_size.png',
            'img/light_1/open_user_preferences.png',
        ],
    },
    'packages': [
        'ae.enaml_app',
        'ae.enaml_app.img',
        'ae.enaml_app.img.light_1',
    ],
    'project_urls': {
        'Bug Tracker': 'https://gitlab.com/ae-group/ae_enaml_app/-/issues',
        'Documentation': 'https://ae.readthedocs.io/en/latest/_autosummary/ae.enaml_app.html',
        'Repository': 'https://gitlab.com/ae-group/ae_enaml_app',
        'Source': 'https://ae.readthedocs.io/en/latest/_modules/ae/enaml_app.html',
    },
    'python_requires': '>=3.12',
    'url': 'https://gitlab.com/ae-group/ae_enaml_app',
    'version': '0.3.31',
    'zip_safe': False,
}

if __name__ == "__main__":
    setuptools.setup(**setup_kwargs)
    ...
