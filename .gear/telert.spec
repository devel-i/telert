Name: telert
Version: 0.2.6
Release: alt1

Summary: Alerts for Your Terminal.
License: MIT
Group: Terminals
BuildArch: noarch

Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-setuptools >= 61.0.0

%description
Telert is a lightweight utility for multi-channel notifications for alerting
when terminal commands or Python code completes. It also extends this
notification capability to easily monitor processes, log files, and HTTP
endpoints uptime.

%prep
%setup -q

%build
%pyproject_build

%install
%pyproject_install

%files
%doc LICENSE README.*
%_bindir/%name
%python3_sitelibdir/*


%changelog
* Wed Aug 27 2025 Vladislav Eliseev <general@altlinux.org> 0.2.6-alt1
- Initial build for Sisyphus
