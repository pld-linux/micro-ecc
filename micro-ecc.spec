Summary:	Small and fast ECDH and ECDSA implementation for 8-bit, 32-bit and 64-bit processors
Summary(pl.UTF-8):	Mała i szybka implementacja ECDH i ECDSA dla procesorów 8-, 32- i 64-bitowych
Name:		micro-ecc
Version:	1.1
Release:	1
License:	BSD
Group:		Libraries
#Source0Download: https://github.com/kmackay/micro-ecc/releases
Source0:	https://github.com/kmackay/micro-ecc/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	532f757a4c1a0fefad22397d07db86db
URL:		https://github.com/kmackay/micro-ecc
BuildRequires:	gcc >= 5:3.2
BuildRequires:	libtool
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Small and fast ECDH and ECDSA implementation for 8-bit, 32-bit and
64-bit processors.

%description -l pl.UTF-8
Mała i szybka implementacja ECDH i ECDSA dla procesorów 8-, 32- i
64-bitowych.

%package devel
Summary:	Header files for uECC library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki uECC
Group:		Development/Libraries
Requires:	%{name} = %{version}-%{release}

%description devel
Header files for uECC library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki uECC.

%package static
Summary:	Static uECC library
Summary(pl.UTF-8):	Statyczna biblioteka uECC
Group:		Development/Libraries
Requires:	%{name}-devel = %{version}-%{release}

%description static
Static uECC library.

%description static -l pl.UTF-8
Statyczna biblioteka uECC.

%prep
%setup -q

%build
libtool --tag=CC --mode=link %{__cc} %{rpmldflags} %{rpmcflags} %{rpmcppflags} -o libmicro-ecc.la uECC.c -rpath %{_libdir}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_libdir},%{_includedir}}

libtool --tag=CC --mode=install install libmicro-ecc.la $RPM_BUILD_ROOT%{_libdir}

cp -p uECC.h $RPM_BUILD_ROOT%{_includedir}

# no external dependencies
%{__rm} $RPM_BUILD_ROOT%{_libdir}/*.la

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc LICENSE.txt README.md
%attr(755,root,root) %{_libdir}/libmicro-ecc.so.*.*.*
%ghost %{_libdir}/libmicro-ecc.so.0

%files devel
%defattr(644,root,root,755)
%{_libdir}/libmicro-ecc.so
%{_includedir}/uECC.h

%files static
%defattr(644,root,root,755)
%{_libdir}/libmicro-ecc.a
