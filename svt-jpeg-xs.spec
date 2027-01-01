%global tag %{version}

%global commit0 9aa028585eebeaafb7fbef04fd447f38c8c93f50
%global date 20260918
%global shortcommit0 %(c=%{commit0}; echo ${c:0:7})

Name:           svt-jpeg-xs
Version:        0.10.0%{!?tag:~%{date}git%{shortcommit0}}
Release:        2%{?dist}
Summary:        Intel SVT implementation of ISO/IEC 21122 protocol
License:        BSD-2-Clause-Patent
URL:            https://github.com/OpenVisualCloud/SVT-JPEG-XS
ExclusiveArch:  x86_64 aarch64

%if 0%{?tag:1}
Source0:        %{url}/archive/v%{version}/SVT-JPEG-XS-v%{version}.tar.gz
%else
Source0:        %{url}/archive/%{commit0}.tar.gz#/SVT-JPEG-XS-%{shortcommit0}.tar.gz
%endif

# Use the system cpuinfo and GoogleTest:
Patch0:         %{name}-unbundle.patch

BuildRequires:  cmake >= 3.16
BuildRequires:  gcc-c++ >= 9.4.0
BuildRequires:  gtest-devel
%ifarch x86_64
BuildRequires:  cpuinfo-devel
BuildRequires:  nasm >= 2.14
%endif

%description
Intel Scalable Video Technology implementation of ISO/IEC 21122 protocol.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package        tools
Summary:        Intel JPEG-XS Library tools and samples
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    tools
Tools and samples for the Intel Scalable Video Technology implementation of
the ISO/IEC 21122 protocol.

%prep
%if 0%{?tag:1}
%autosetup -p1 -n SVT-JPEG-XS-%{version}
%else
%autosetup -p1 -n SVT-JPEG-XS-%{commit0}
%endif

rm -r third_party

%build
%cmake -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%check
%ctest

%files
%license LICENSE.md
%doc README.md
%{_libdir}/*.so.*

%files devel
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig/SvtJpegxs.pc

%files tools
%{_bindir}/SvtJpegxsDecApp
%{_bindir}/SvtJpegxsEncApp
%{_bindir}/SvtJpegxsSampleDecoder
%{_bindir}/SvtJpegxsSampleEncoder

%changelog
* Fri Jan 01 2027 Simone Caronni <negativo17@gmail.com> - 0.10.0-2
- Use system cpuinfo and GoogleTest.
- Run unit tests.

* Wed Dec 30 2026 Simone Caronni <negativo17@gmail.com> - 0.10.0-1
- Update to 0.10.0.
- Switch to NASM.
- Enable aarch64.

* Fri Sep 18 2026 Simone Caronni <negativo17@gmail.com> - 0.10.0~20260918git9aa0285-1
- Update to latest snapshot.

* Mon Feb 16 2026 Simone Caronni <negativo17@gmail.com> - 0.9.0-1
- First build.
