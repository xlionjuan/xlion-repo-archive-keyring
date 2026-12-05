%global _docdir_fmt %{name}
Name:           xlion-repo-archive-keyring
Version:        %{keyring_version}
Release:        1
Summary:        XLion repo archive keyring
License:        AGPL-3.0-only
URL:            https://github.com/xlionjuan/xlion-repo-archive-keyring
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

%description
This package contains the public signing keys for XLion repositories.

%prep
%setup -q

%build

%install
install -d -m 755 %{buildroot}%{_datadir}/pki/rpm-gpg
cat pubkeys/*.asc > %{buildroot}%{_datadir}/pki/rpm-gpg/RPM-GPG-KEY-xlion
chmod 644 %{buildroot}%{_datadir}/pki/rpm-gpg/RPM-GPG-KEY-xlion

%files
%license LICENSE
%dir %{_datadir}/pki
%dir %{_datadir}/pki/rpm-gpg
%{_datadir}/pki/rpm-gpg/RPM-GPG-KEY-xlion
