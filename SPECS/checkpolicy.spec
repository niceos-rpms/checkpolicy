Name:           checkpolicy
Version:        3.8.1
Release:        1%{?dist}

Summary:        SELinux policy compiler
Summary(ru):    Компилятор политик безопасности SELinux

License:        GPL-2.0-only
URL:            https://github.com/SELinuxProject/selinux/wiki
Source0:        https://github.com/SELinuxProject/selinux/releases/download/%{version}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  bison
BuildRequires:  libsemanage-devel = %{version}

%description
checkpolicy is a tool for compiling SELinux policy sources into the binary
policy format that can be loaded into the Linux kernel. It is required for
developing and managing SELinux security policies.

%description -l ru
checkpolicy — инструмент для компиляции политик SELinux. Он преобразует исходные
файлы политики в бинарный формат, который может быть загружен в ядро Linux. Пакет
необходим для разработки и управления политиками безопасности SELinux.

%prep
%autosetup -p1

%build
%make_build

%install
make DESTDIR="%{buildroot}" LIBDIR="%{_libdir}" SHLIBDIR="%{_lib}" \
     BINDIR="%{_bindir}" SBINDIR="%{_sbindir}" %{?_smp_mflags} install

%files
%{_bindir}/%{name}
%{_bindir}/checkmodule
%{_mandir}/man8/checkpolicy.8*
%{_mandir}/man8/checkmodule.8*

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 3.8.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
