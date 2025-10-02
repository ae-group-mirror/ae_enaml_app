# THIS FILE IS EXCLUSIVELY MAINTAINED by the project aedev.project_tpls v0.3.57
""" setup of ae namespace package portion enaml_app: enaml application widgets, helper functions and classes. """
# noinspection PyUnresolvedReferences
import sys
print(f"SetUp {__name__=} {sys.executable=} {sys.argv=} {sys.path=}")

# noinspection PyUnresolvedReferences
import setuptools

setup_kwargs = {
    'author': 'AndiEcker',
    'author_email': 'aecker2@gmail.com',
    'classifiers': [       'Development Status :: 3 - Alpha', 'Natural Language :: English', 'Operating System :: OS Independent',
        'Programming Language :: Python', 'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.9', 'Topic :: Software Development :: Libraries :: Python Modules',
        'Typing :: Typed'],
    'description': 'ae namespace package portion enaml_app: enaml application widgets, helper functions and classes',
    'extras_require': {       'dev': [       'aedev_project_tpls', 'ae_ae', 'anybadge', 'coverage-badge', 'aedev_project_manager', 'flake8',
                       'mypy', 'pylint', 'pytest', 'pytest-cov', 'pytest-django', 'typing', 'types-setuptools'],
        'docs': [],
        'tests': [       'anybadge', 'coverage-badge', 'aedev_project_manager', 'flake8', 'mypy', 'pylint', 'pytest',
                         'pytest-cov', 'pytest-django', 'typing', 'types-setuptools']},
    'install_requires': ['atom', 'enaml', 'pyqt5', 'qtpy', 'ae_files', 'ae_gui'],
    'keywords': ['configuration', 'development', 'environment', 'productivity'],
    'license': 'GPL-3.0-or-later',
    'long_description': ('<!-- THIS FILE IS EXCLUSIVELY MAINTAINED by the project ae.ae v0.3.97 -->\n'
 '<!-- THIS FILE IS EXCLUSIVELY MAINTAINED by the project aedev.namespace_root_tpls v0.3.19 -->\n'
 '# enaml_app 0.3.30\n'
 '\n'
 '[![GitLab develop](https://img.shields.io/gitlab/pipeline/ae-group/ae_enaml_app/develop?logo=python)](\n'
 '    https://gitlab.com/ae-group/ae_enaml_app)\n'
 '[![LatestPyPIrelease](\n'
 '    https://img.shields.io/gitlab/pipeline/ae-group/ae_enaml_app/release0.3.30?logo=python)](\n'
 '    https://gitlab.com/ae-group/ae_enaml_app/-/tree/release0.3.30)\n'
 '[![PyPIVersions](https://img.shields.io/pypi/v/ae_enaml_app)](\n'
 '    https://pypi.org/project/ae-enaml-app/#history)\n'
 '\n'
 '>ae namespace package portion enaml_app: enaml application widgets, helper functions and classes.\n'
 '\n'
 '[![Coverage](https://ae-group.gitlab.io/ae_enaml_app/coverage.svg)](\n'
 '    https://ae-group.gitlab.io/ae_enaml_app/coverage/index.html)\n'
 '[![MyPyPrecision](https://ae-group.gitlab.io/ae_enaml_app/mypy.svg)](\n'
 '    https://ae-group.gitlab.io/ae_enaml_app/lineprecision.txt)\n'
 '[![PyLintScore](https://ae-group.gitlab.io/ae_enaml_app/pylint.svg)](\n'
 '    https://ae-group.gitlab.io/ae_enaml_app/pylint.log)\n'
 '\n'
 '[![PyPIImplementation](https://img.shields.io/pypi/implementation/ae_enaml_app)](\n'
 '    https://gitlab.com/ae-group/ae_enaml_app/)\n'
 '[![PyPIPyVersions](https://img.shields.io/pypi/pyversions/ae_enaml_app)](\n'
 '    https://gitlab.com/ae-group/ae_enaml_app/)\n'
 '[![PyPIWheel](https://img.shields.io/pypi/wheel/ae_enaml_app)](\n'
 '    https://gitlab.com/ae-group/ae_enaml_app/)\n'
 '[![PyPIFormat](https://img.shields.io/pypi/format/ae_enaml_app)](\n'
 '    https://pypi.org/project/ae-enaml-app/)\n'
 '[![PyPILicense](https://img.shields.io/pypi/l/ae_enaml_app)](\n'
 '    https://gitlab.com/ae-group/ae_enaml_app/-/blob/develop/LICENSE.md)\n'
 '[![PyPIStatus](https://img.shields.io/pypi/status/ae_enaml_app)](\n'
 '    https://libraries.io/pypi/ae-enaml-app)\n'
 '[![PyPIDownloads](https://img.shields.io/pypi/dm/ae_enaml_app)](\n'
 '    https://pypi.org/project/ae-enaml-app/#files)\n'
 '\n'
 '\n'
 '## installation\n'
 '\n'
 '\n'
 'execute the following command to install the\n'
 'ae.enaml_app package\n'
 'in the currently active virtual environment:\n'
 ' \n'
 '```shell script\n'
 'pip install ae-enaml-app\n'
 '```\n'
 '\n'
 'if you want to contribute to this portion then first fork\n'
 '[the ae_enaml_app repository at GitLab](\n'
 'https://gitlab.com/ae-group/ae_enaml_app "ae.enaml_app code repository").\n'
 'after that pull it to your machine and finally execute the\n'
 'following command in the root folder of this repository\n'
 '(ae_enaml_app):\n'
 '\n'
 '```shell script\n'
 'pip install -e .[dev]\n'
 '```\n'
 '\n'
 'the last command will install this package portion, along with the tools you need\n'
 'to develop and run tests or to extend the portion documentation. to contribute only to the unit tests or to the\n'
 'documentation of this portion, replace the setup extras key `dev` in the above command with `tests` or `docs`\n'
 'respectively.\n'
 '\n'
 'more detailed explanations on how to contribute to this project\n'
 '[are available here](\n'
 'https://gitlab.com/ae-group/ae_enaml_app/-/blob/develop/CONTRIBUTING.rst)\n'
 '\n'
 '\n'
 '## namespace portion documentation\n'
 '\n'
 'information on the features and usage of this portion are available at\n'
 '[ReadTheDocs](\n'
 'https://ae.readthedocs.io/en/latest/_autosummary/ae.enaml_app.html\n'
 '"ae_enaml_app documentation").\n'),
    'long_description_content_type': 'text/markdown',
    'name': 'ae_enaml_app',
    'package_data': {       '': [       'img/edit_font_size.png', 'img/open_user_preferences.png', 'img/light_1/edit_font_size.png',
                    'img/light_1/open_user_preferences.png']},
    'packages': ['ae.enaml_app', 'ae.enaml_app.__enamlcache__', 'ae.enaml_app.img', 'ae.enaml_app.img.light_1'],
    'project_urls': {       'Bug Tracker': 'https://gitlab.com/ae-group/ae_enaml_app/-/issues',
        'Documentation': 'https://ae.readthedocs.io/en/latest/_autosummary/ae.enaml_app.html',
        'Repository': 'https://gitlab.com/ae-group/ae_enaml_app',
        'Source': 'https://ae.readthedocs.io/en/latest/_modules/ae/enaml_app.html'},
    'python_requires': '>=3.9',
    'url': 'https://gitlab.com/ae-group/ae_enaml_app',
    'version': '0.3.30',
    'zip_safe': False,
}

if __name__ == "__main__":
    setuptools.setup(**setup_kwargs)
    pass
