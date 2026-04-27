Name:           python3-Markdown
Version:        3.6
Release:        1%{?dist}
Summary:        Python module for converting Markdown to HTML
Summary(ru):    Модуль Python для преобразования Markdown в HTML

License:        BSD-3-Clause
URL:            https://pypi.org/project/Markdown/
Source0:        https://files.pythonhosted.org/packages/source/M/Markdown/Markdown-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

Provides:       python3-markdown

BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel
#BuildRequires: pytest, PyYAML, coverage

%description
Python Markdown is a Python library for converting Markdown text to HTML. It
supports many extensions and customization options, making it a powerful tool
for processing Markdown documents. It is widely used in content management
systems and static site generators.

%description -l ru
Python Markdown — библиотека на Python для преобразования текста в формате
Markdown в HTML. Она поддерживает множество расширений и настраиваемых опций,
что делает её удобным и мощным инструментом для обработки Markdown-документов.
Библиотека широко используется в системах управления контентом и генераторах
статических сайтов.

%prep
%autosetup -n Markdown-%{version}

%build
# RU: Сборка wheel-пакета.
# EN: Build a wheel package.
pip3 wheel -w dist --no-build-isolation --no-deps --no-cache-dir $PWD

%install
# RU: Установка пакета из локального wheel без доступа к сети.
# EN: Install from the local wheel without network access.
pip3 install --no-index --find-links=dist --no-cache-dir --no-user --root=%{buildroot} Markdown
if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%check
# RU: Запуск тестов.
# EN: Run the test suite.
pytest --pyargs markdown

%files
%license LICENSE.md
%doc README.md
%{_bindir}/markdown_py
%{python3_sitelib}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 3.6-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
