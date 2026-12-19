Summary:	GTK2 cairo theme
Name:		murrine
Version:	0.98.2
Release:	18
License:	GPLv2
Group:		Graphical desktop/GNOME
Url:		https://gitlab.gnome.org/Archive/murrine
Source0:	ftp://ftp.gnome.org/pub/GNOME/sources/%name/%{name}-%{version}.tar.xz
Patch0:		https://src.fedoraproject.org/rpms/gtk-murrine-engine/raw/rawhide/f/gtk-murrine-engine_possible-wnck-applet-crash.patch
Patch1:		murrine-c99.patch

BuildSystem:	autotools
BuildOption:	--enable-animation
BuildOption:	--enable-animationrtl

BuildRequires:	automake
BuildRequires:	gnu-config
BuildRequires:	intltool
BuildRequires:	pkgconfig(gtk+-x11-2.0)
BuildRequires:	pkgconfig(pixman-1)
# Incorrectly named previous package was following library packaging rules,
# but a plugin is hardly a library
Obsoletes:	%{_lib}%{name} < 0.98.2-12

%description
The Murrine engine is a cairo-based GTK2 theming tool.  It's very fast compared
to clearlooks-cairo.  Murrine includes animations and a unique style.

%prep -a
# automake 1.13+ rejects these prehistoric names
sed -i -e 's/^AM_CONFIG_HEADER/AC_CONFIG_HEADERS/' configure.ac
sed -i -e 's/^INCLUDES =/AM_CPPFLAGS =/' Makefile.am
# needed with -Wl,--no-undefined (was previously forced via LDFLAGS=-lm)
sed -i -e 's/\$(pixman_LIBS)/\$(pixman_LIBS) -lm/' Makefile.am Makefile.in
# out-of-tree autotools conf never updates these from gnu-config
cp -f /usr/bin/config.sub /usr/bin/config.guess .

%files
%doc AUTHORS ChangeLog
%{_datadir}/gtk-engines/murrine.xml
%{_libdir}/gtk-2.0/*/engines/libmurrine.so
