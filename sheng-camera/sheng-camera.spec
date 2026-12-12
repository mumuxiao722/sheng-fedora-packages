%global debug_package %{nil}

Name:           sheng-camera
Version:        0.1.0
Release:        1%{?dist}
Summary:        libcamera to v4l2loopback bridge for the Xiaomi Pad 6S Pro
License:        MIT
URL:            https://github.com/mumuxiao722/sheng-fedora-packages
Source0:        sheng-camera.c
Source1:        Makefile
Source2:        72-sheng-camera.rules
Source3:        sheng-camera@.service
Source4:        sheng-camera.conf
Source5:        50-sheng-camera.conf
ExclusiveArch:  aarch64

BuildRequires:  gcc make
BuildRequires:  pkgconfig(gstreamer-1.0) pkgconfig(gstreamer-app-1.0)
BuildRequires:  pkgconfig(gstreamer-video-1.0) pkgconfig(glib-2.0)
BuildRequires:  systemd-rpm-macros

Requires:       libcamera-gstreamer
Requires:       gstreamer1-plugins-base
Requires:       gstreamer1-plugins-good
# v4l2loopback is not packaged by this repository yet; accept either form.
Requires:       (akmod-v4l2loopback or kmod-v4l2loopback)

%description
On-demand bridge between libcamera and v4l2loopback for the Xiaomi Pad
6S Pro (sheng).  The program publishes Sheng Front and Sheng Rear Main
as ordinary V4L2 devices for applications that do not use the camera
portal, starting the sensor only while a reader is attached.

%prep
mkdir -p %{name}-%{version}
cp %{SOURCE0} %{name}-%{version}/sheng-camera.c
cp %{SOURCE1} %{name}-%{version}/Makefile

%build
make -C %{name}-%{version} CFLAGS="%{optflags}"

%install
install -Dm755 %{name}-%{version}/sheng-camera %{buildroot}%{_libexecdir}/sheng-camera
install -Dm644 %{SOURCE2} %{buildroot}%{_udevrulesdir}/72-sheng-camera.rules
install -Dm644 %{SOURCE3} %{buildroot}%{_unitdir}/sheng-camera@.service
install -Dm644 %{SOURCE4} %{buildroot}%{_prefix}/lib/modprobe.d/sheng-camera.conf
install -Dm644 %{SOURCE5} %{buildroot}%{_sysconfdir}/wireplumber/wireplumber.conf.d/50-sheng-camera.conf

%post
udevadm control --reload-rules >/dev/null 2>&1 || :
systemctl daemon-reload >/dev/null 2>&1 || :

%postun
udevadm control --reload-rules >/dev/null 2>&1 || :
systemctl daemon-reload >/dev/null 2>&1 || :

%files
%{_libexecdir}/sheng-camera
%{_udevrulesdir}/72-sheng-camera.rules
%{_unitdir}/sheng-camera@.service
%{_prefix}/lib/modprobe.d/sheng-camera.conf
%{_sysconfdir}/wireplumber/wireplumber.conf.d/50-sheng-camera.conf
