Summary:	Command-line client for MPD
Name:	mpc
Version:	0.36
Release:	1
License:	GPL-2.0-or-later
Group:	Sound
Url:		https://www.musicpd.org/
Source0:	http://www.musicpd.org/download/mpc/0/%{name}-%{version}.tar.xz
Source100:	mpc.rpmlintrc
BuildRequires:	meson
BuildRequires:	ninja
BuildRequires:	rsync
BuildRequires:	libmpdclient-devel >= 2.20
BuildRequires:	python3dist(sphinx)

%description
A command line tool to interface MPD. Scriptable!
Features:
* Bash tab completion.
* Can pipe output of other commands into mpc.

%files
%doc README.rst AUTHORS COPYING
%{_sysconfdir}/bash_completion.d/%{name}
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1*

#-----------------------------------------------------------------------------

%prep
%autosetup -p1

# Fix FSF address
sed -i 's/51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA/31 Milk Street, # 960789, Boston, MA 02196, USA/g' COPYING


%build
%meson
%meson_build


%install
%meson_install

mkdir -p %{buildroot}%{_sysconfdir}/bash_completion.d
cp contrib/mpc-completion.bash %{buildroot}%{_sysconfdir}/bash_completion.d/%{name}

rm -rf %{buildroot}%{_docdir}/%{name}/
