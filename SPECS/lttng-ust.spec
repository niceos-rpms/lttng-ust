%bcond_without numactl
%bcond_without tests

Name:           lttng-ust
Version:        2.14.0
Release:        1%{?dist}
Summary:        LTTng Userspace Tracer library
Summary(ru):    Библиотека пользовательского трассировщика LTTng

License:        LGPL-2.1-only AND MIT AND GPL-2.0-only AND BSD-3-Clause AND BSD-2-Clause
URL:            https://lttng.org
Source0:        https://lttng.org/files/lttng-ust/%{name}-%{version}.tar.bz2
Patch0:         https://src.fedoraproject.org/rpms/lttng-ust/raw/rawhide/f/lttng-gen-tp-shebang.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gnupg2
BuildRequires:  libtool
BuildRequires:  libuuid-devel
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  userspace-rcu-devel >= 0.12.0
# BuildRequires:  systemtap-sdt-devel

%if %{with numactl}
BuildRequires:  numactl-devel
%endif

%description
This library may be used by user-space applications to generate tracepoints
using LTTng.

%description -l ru
Библиотека используется пользовательскими приложениями для генерации tracepoint’ов
с помощью LTTng.

%package        devel
Summary:        Development files for %{name}
Summary(ru):    Файлы разработки для %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       userspace-rcu-devel%{?_isa}
Requires:       systemtap-sdt-devel%{?_isa}

%description -n %{name}-devel
Headers, pkg-config files and development symlinks for %{name}.

%description -l ru -n %{name}-devel
Заголовки, pkg-config и dev-ссылки для %{name}.

%package        -n python3-lttngust
Summary:        Python bindings for %{name}
Summary(ru):    Python-привязки для %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n python3-lttngust
Python bindings used to instrument applications that use %{name}'s Python
logging backend.

%description -l ru -n python3-lttngust
Python-привязки для инструментирования приложений, использующих Python-логгинг-бэкенд
%{name}.

%prep
%autosetup -p1

%build
# RU: Перегенерируем autotools для применения патча и получения актуальных скриптов сборки.
# EN: Regenerate autotools to apply the patch and refresh build scripts.
autoreconf -vif

%ifarch armv7hl
export CPPFLAGS="-DUATOMIC_NO_LINK_ERROR"
%endif

%configure \
    --docdir=%{_docdir}/%{name} \
    --disable-static \
    --enable-python-agent \
    --with-sdt \
%if %{with numactl}
    --enable-numa
%else
    --disable-numa
%endif

%make_build V=1

%install
%make_install
rm -f %{buildroot}%{_libdir}/*.la

%check
%if %{with tests}
%make_build check
%endif

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%{_libdir}/*.so.*
%{_mandir}/man3/do_tracepoint.3*
%{_mandir}/man3/lttng-ust*.3*
%{_mandir}/man3/lttng_ust_*.3*
%{_mandir}/man3/tracef.3*
%{_mandir}/man3/tracelog.3*
%{_mandir}/man3/tracepoint.3*
%{_mandir}/man3/tracepoint_enabled.3*

%dir %{_docdir}/%{name}
%doc %{_docdir}/%{name}/ChangeLog
%doc %{_docdir}/%{name}/java-agent.md
%doc %{_docdir}/%{name}/python-agent.md
%doc %{_docdir}/%{name}/README.md
%license %{_docdir}/%{name}/LICENSE

%files devel
%doc %{_docdir}/%{name}/examples
%{_bindir}/lttng-gen-tp
%{_mandir}/man1/lttng-gen-tp.1*
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig/lttng-ust*.pc

%files -n python3-lttngust
%{python3_sitelib}

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 2.14.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
