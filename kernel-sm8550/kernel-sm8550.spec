%undefine        _debugsource_packages
# No debuginfo subpackage, matching the --nodebuginfo that the CI builds pass:
# Copr has no way to pass extra rpmbuild options, so the spec has to say it.
%global debug_package %{nil}
%global KERNEL_VER 7.3.4
%global KERNEL_TAG 7.3.4
%global KERNEL_RPMVER 7.3.4
%global DEVICE_NAME sheng
%global PLATFORM_NAME sm8550
%global V4L2LOOPBACK_VER 0.15.4
%global KERNEL_SUFFIX -dsi-apm-review1

Version:         %{KERNEL_RPMVER}
Release:         24.%{DEVICE_NAME}%{?dist}
ExclusiveArch:   aarch64
Name:            kernel-%{PLATFORM_NAME}
Summary:         Mainline Linux kernel for %{PLATFORM_NAME} devices (U-Boot boot)
License:         GPL-2.0-only
URL:             https://github.com/ianchb/sm8550-mainline

Source0:         %{url}/archive/%{KERNEL_TAG}.tar.gz
Source1:         https://github.com/ianchb/sm8550-mainline/releases/download/%{KERNEL_VER}/sm8550.config
Source2:         extra-sm8550.config
Source5:         https://github.com/umlaeute/v4l2loopback/archive/refs/tags/v%{V4L2LOOPBACK_VER}.tar.gz#/v4l2loopback-%{V4L2LOOPBACK_VER}.tar.gz
Patch0:          0001-media-iris-decode-order-output-and-64-capture-buffers.patch
Patch1:          0002-media-iris-deblocking-filter-controls.patch
Patch2:          0004-media-iris-preserve-timestamps-on-error-buffers.patch
Patch3:          0005-media-i2c-s5kjn1-sheng-rename-sensor-model.patch
Patch4:          0006-drm-msm-dsi-no-defer-error.patch
Patch5:          0007-asoc-cs35l43-no-defer-error.patch
Patch7:          0010-input-nvt-ts-quiet-thp-logs.patch
Patch8:          0011-arm64-dts-qcom-sm8550-fix-swr2-ports.patch
Patch9:          0012-arm64-dts-qcom-sm8550-xiaomi-sheng-dmic-rate.patch
Patch10:         0013-asoc-wcd938x-handle-impedance-failure.patch
Patch11:         0014-soc-qcom-apr-install-callback-before-probe.patch
Patch14:         0020-asoc-wcd938x-test-inject.patch
Patch15:         0021-asoc-wcd938x-test-trigger.patch
Patch16:         0015-clk-core-skip-unused-parent-powerup.patch
Patch18:         0017-clk-core-orphan-reparent.patch
Patch19:         0014b-asoc-qcom-q6apm-install-callback-when-ready.patch
Patch23:         0028-clk-qcom-clk-rcg2-quiet-init-timeout.patch

Patch24:         0029-review-audio-lifetime-and-dsi-errors.patch
Patch25:         0030-clk-qcom-park-dsi-rcgs-before-rate-change.patch
Patch26:         0031-asoc-qcom-q6apm-wait-for-spf-before-registering.patch
Patch27:         0032-input-nvt-ts-quiet-recovery-logs.patch
Patch28:         0033-soc-qcom-apr-restore-service-lookup-on-rebind.patch
Patch29:         0036-asoc-wcd-mbhc-fix-deinit-deadlock.patch
Patch30:         0037-pm-clk-resume-propagate-clock-errors.patch
Patch31:         0038-soundwire-qcom-check-iface-clock-enable.patch
Patch32:         0039-asoc-qcom-q6dsp-lpass-clocks-restore-clocks-after-dsp-restart.patch
Patch33:         0040-asoc-qcom-q6prm-keep-clock-controller-across-dsp-restarts.patch
Patch34:         0041-soundwire-qcom-recover-link-across-audio-dsp-restart.patch
Patch35:         0042-asoc-qcom-q6apm-restore-q6prm-clocks-before-card-bind.patch
Patch36:         0043-misc-fastrpc-initialize-channel-before-registering-device.patch
Patch37:         0044-asoc-codecs-lpass-macro-resync-before-soundwire-enable.patch
Patch38:         0045-pinctrl-qcom-restore-lpass-pins-after-dsp-restart.patch
Patch39:         0046-soc-qcom-drain-dynamic-gpr-ports-before-free.patch
Patch41:         0048-debug-audio-teardown-boundaries.patch
Patch42:         0049-remoteproc-qcom-pas-stop-before-subdevice-teardown.patch
Patch43:         0050-asoc-qcom-q6dsp-reapply-prepared-clocks-before-consumers.patch
Patch44:         0051-asoc-qcom-lpass-va-macro-resync-fsgen-after-dsp-restart.patch
Patch45:         0052-soundwire-qcom-restart-link-on-new-dsp-generation.patch
Patch46:         0053-asoc-qcom-q6prm-mark-dsp-down-on-lpass-ssr.patch
Patch47:         0054-asoc-qcom-q6apm-skip-apm-stop-when-dsp-down.patch
Patch48:         0055-clk-qcom-clk-rcg2-clear-force-enable-bit.patch
Patch49:         0056-media-i2c-s5kjn1-expose-native-analogue-gain-steps.patch
Patch50:         0057-asoc-qcom-avoid-device-lock-in-ssr-notifier.patch
Patch51:         0058-asoc-codecs-serialize-va-fsgen-replay.patch
Patch52:         0059-soundwire-qcom-track-runtime-hclk-reference.patch

BuildRequires:   bc bison dwarves diffutils elfutils-devel findutils git-core hmaccalc hostname make openssl-devel perl-interpreter rsync tar which flex bzip2 xz zstd python3 python3-devel python3-pyyaml rust rust-src bindgen rustfmt clippy opencsd-devel net-tools
BuildRequires:   clang lld llvm ccache patch

Provides:        kernel               = %{version}-%{release}
Provides:        kernel-core          = %{version}-%{release}
Provides:        kernel-modules       = %{version}-%{release}
Provides:        kernel-modules-core  = %{version}-%{release}

%description
Mainline kernel for %{PLATFORM_NAME}, packaged for the sheng device booted via
U-Boot. U-Boot's sysboot reads /boot/extlinux/extlinux.conf from the root
filesystem and loads the uncompressed arm64 Image from /boot/sheng/vmlinuz
with booti. Kernel updates are delivered by dnf without re-flashing a boot
image. Built from a source archive with the commit hash resolved from the
upstream tag (e.g. %{KERNEL_VER}-%{PLATFORM_NAME}-gXXXXXXX%{?KERNEL_SUFFIX}).

%package devel
Summary:        Development files for kernel-%{PLATFORM_NAME}
Requires:       kernel-%{PLATFORM_NAME} = %{version}-%{release}
Provides:       kernel-devel = %{version}-%{release}

%description devel
Prepared kernel build tree for building external modules (v4l2loopback and
other akmods) against this kernel.  Installed at /usr/src/kernels/<uname -r>
with the same layout as Fedora's kernel-devel.

%prep
%setup -q -n sm8550-mainline-%{KERNEL_TAG}
%patch -P0 -P1 -P2 -P3 -P4 -P5 -P7 -P8 -P9 -P10 -P11 -P14 -P15 -P16 -P18 -P19 -P23 -P24 -P25 -P26 -P27 -P28 -P29 -P30 -P31 -P32 -P33 -P34 -P35 -P36 -P37 -P38 -P39 -P41 -P42 -P43 -P44 -P45 -P46 -P47 -P48 -P49 -P50 -P51 -P52 -p1 -F0

# Unpack the out-of-tree v4l2loopback source next to the kernel tree.  Fedora
# keeps out-of-tree modules inside the kernel package (see
# sheng-fedora-packages#7), so it is built here instead of a kmod package.
tar -xzf %{SOURCE5} -C %{_builddir}

# Resolve tag to commit hash without full clone
COMMIT_HASH=$(git ls-remote %{url}.git refs/tags/%{KERNEL_TAG} | awk '{print $1}' | cut -c1-7)
echo "Tag %{KERNEL_TAG} commit: ${COMMIT_HASH}"
LOCALVERSION_FULL="-%{PLATFORM_NAME}-g${COMMIT_HASH}%{?KERNEL_SUFFIX}"
echo "${LOCALVERSION_FULL}" > .lkv_suffix

cp %{SOURCE1} .config
sed -i '/^CONFIG_LOCALVERSION=/d' .config
sed -i 's/^CONFIG_LOCALVERSION_AUTO=y/CONFIG_LOCALVERSION_AUTO=n/' .config

# Append extra config, then normalize it with olddefconfig.
cat %{SOURCE2} >> .config
# QCOM_APR is tristate; keep the APR/GPR bus modular so q6apm/APR fixes can
# be rebuilt and installed as modules without a full kernel RPM rebuild.
sed -i '/^CONFIG_QCOM_APR=/d' .config
echo 'CONFIG_QCOM_APR=m' >> .config

%build
LOCALVERSION_FULL=$(cat .lkv_suffix)

export CCACHE_DIR="${CCACHE_DIR:-$HOME/.ccache}"
export CCACHE_MAXSIZE="${CCACHE_MAXSIZE:-10G}"
export CCACHE_SLOPPINESS="file_macro,locale,time_macros"
export CCACHE_NOHASHDIR="true"
mkdir -p "$CCACHE_DIR"

make ARCH=arm64 CC="ccache clang" LLVM=1 LOCALVERSION="${LOCALVERSION_FULL}" olddefconfig
# Fail if dependency resolution drops the requested test configuration.
for setting in CONFIG_USBIP_CORE=m CONFIG_USBIP_VHCI_HCD=m CONFIG_USBIP_VHCI_HC_PORTS=8 CONFIG_USBIP_VHCI_NR_HCS=1 CONFIG_QCOM_APR=m CONFIG_QCOM_Q6V5_PAS=m CONFIG_SND_SOC_QDSP6_COMMON=m CONFIG_SND_SOC_QDSP6_APM=m CONFIG_SND_SOC_QDSP6_PRM=m CONFIG_SND_SOC_QDSP6_PRM_LPASS_CLOCKS=m CONFIG_SOUNDWIRE_QCOM=m CONFIG_PINCTRL_LPASS_LPI=m CONFIG_PINCTRL_SM8550_LPASS_LPI=m CONFIG_SND_SOC_LPASS_TX_MACRO=m CONFIG_SND_SOC_LPASS_RX_MACRO=m CONFIG_SND_SOC_LPASS_VA_MACRO=m CONFIG_SND_SOC_LPASS_WSA_MACRO=m CONFIG_SND_SOC_WCD938X=m CONFIG_SND_SOC_WCD938X_SDW=m CONFIG_SND_SOC_WCD_MBHC=m CONFIG_SND_SOC_CS35L43_I2C=m CONFIG_QCOM_FASTRPC=m CONFIG_DEBUG_FS=y CONFIG_DYNAMIC_DEBUG=y CONFIG_FUNCTION_ERROR_INJECTION=y CONFIG_FAULT_INJECTION=y CONFIG_FAULT_INJECTION_DEBUG_FS=y CONFIG_FAIL_FUNCTION=y CONFIG_FAILSLAB=y CONFIG_FAIL_PAGE_ALLOC=y; do
    grep -Fxq "$setting" .config || exit 1
done

make ARCH=arm64 CC="ccache clang" LLVM=1 LOCALVERSION="${LOCALVERSION_FULL}" \
    -j%{?_smp_build_ncpus} Image modules dtbs

# Build v4l2loopback against the kernel tree just built, with the same
# toolchain (the kernel is LLVM/Clang) and the same LOCALVERSION so the
# module vermagic matches.
make -C %{_builddir}/sm8550-mainline-%{KERNEL_TAG} \
    M=%{_builddir}/v4l2loopback-%{V4L2LOOPBACK_VER} \
    ARCH=arm64 CC="ccache clang" LLVM=1 \
    LOCALVERSION="${LOCALVERSION_FULL}" modules

# Save the full kernel version for %%install
echo "%{KERNEL_VER}${LOCALVERSION_FULL}" > %{_topdir}/BUILD/kernel-version

%install
KERNEL_RELEASE=$(cat %{_topdir}/BUILD/kernel-version)
LOCALVERSION_FULL=$(cat .lkv_suffix)

# 1. Install modules
make ARCH=arm64 CC="ccache clang" LLVM=1 LOCALVERSION="${LOCALVERSION_FULL}" \
    INSTALL_MOD_PATH=%{buildroot} modules_install
rm -rf %{buildroot}/lib/modules/*/build
rm -rf %{buildroot}/lib/modules/*/source
# UsrMerge
mkdir -p %{buildroot}/usr
mv %{buildroot}/lib %{buildroot}/usr/

# 1b. Install the out-of-tree v4l2loopback module in extra/ so depmod in
#     %%posttrans indexes it together with the in-tree modules.  The kernel
#     compresses all modules, so compress this one the same way.
install -Dm644 %{_builddir}/v4l2loopback-%{V4L2LOOPBACK_VER}/v4l2loopback.ko \
    %{buildroot}/usr/lib/modules/${KERNEL_RELEASE}/extra/v4l2loopback.ko
zstd -q --rm %{buildroot}/usr/lib/modules/${KERNEL_RELEASE}/extra/v4l2loopback.ko

# 2. Install the uncompressed arm64 Image. %%posttrans copies it to
#    /boot/sheng/vmlinuz for U-Boot; duplicate images are not shipped.
install -Dm644 arch/arm64/boot/Image %{buildroot}/boot/vmlinuz-${KERNEL_RELEASE}

# 3. Install device tree
install -Dm644 arch/arm64/boot/dts/qcom/sm8550-xiaomi-%{DEVICE_NAME}.dtb \
    %{buildroot}/boot/sm8550-xiaomi-%{DEVICE_NAME}-${KERNEL_RELEASE}.dtb
install -Dm644 arch/arm64/boot/dts/qcom/sm8550-xiaomi-%{DEVICE_NAME}.dtb \
    %{buildroot}/usr/lib/modules/${KERNEL_RELEASE}/dtb/qcom/sm8550-xiaomi-%{DEVICE_NAME}.dtb

# External module build tree (same layout as Fedora's kernel-devel):
# akmods need the prepared headers, the built host tools and Module.symvers.
DEVELROOT=%{buildroot}%{_usrsrc}/kernels/${KERNEL_RELEASE}
mkdir -p "${DEVELROOT}"
for f in Makefile Kbuild Kconfig .config Module.symvers System.map; do
    if [ -e "$f" ]; then
        cp -a "$f" "${DEVELROOT}/"
    fi
done
mkdir -p "${DEVELROOT}/arch/arm64"
for f in arch/arm64/Makefile arch/arm64/Kbuild; do
    if [ -e "$f" ]; then
        cp -a "$f" "${DEVELROOT}/arch/arm64/"
    fi
done
cp -a arch/arm64/include "${DEVELROOT}/arch/arm64/"
cp -a include scripts "${DEVELROOT}/"

%files
%license COPYING
/boot/sm8550-xiaomi-%{DEVICE_NAME}-*.dtb
/boot/vmlinuz-*
/usr/lib/modules/*

%files devel
%{_usrsrc}/kernels/*

%posttrans
set -e

# Resolve the newly installed kernel release: the modules directory this
# package just wrote under /usr/lib/modules is the newest one.
KERNEL_RELEASE=$(ls -dt /usr/lib/modules/*/ 2>/dev/null | head -1 | sed 's#/$##; s#.*/##')
if [ -z "$KERNEL_RELEASE" ]; then
    echo "CRITICAL: no kernel modules directory found" >&2
    exit 1
fi
echo "kernel-%{PLATFORM_NAME}: configuring U-Boot boot for ${KERNEL_RELEASE}"

# 1. Module dependency database. ext4/UFS are built in, so the kernel mounts
#    root directly and no initramfs is generated (no-initramfs direct boot).
depmod -a "${KERNEL_RELEASE}"

# 2. Keep version-less copies under /boot/sheng so extlinux never has to
#    change when the kernel version changes.
mkdir -p /boot/sheng
cp -f "/boot/vmlinuz-${KERNEL_RELEASE}" /boot/sheng/vmlinuz
cp -f "/boot/sm8550-xiaomi-%{DEVICE_NAME}-${KERNEL_RELEASE}.dtb" \
    /boot/sheng/sheng.dtb
sync

# 3. extlinux.conf is written only when absent: an upgrade must never clobber
#    a boot entry the user may have hand-tuned. root= is taken verbatim from
#    the "/" entry of /etc/fstab; PARTLABEL=/UUID=/LABEL=/dev/... are all
#    valid kernel root= values, with a fallback to the established default.
if [ ! -f /boot/extlinux/extlinux.conf ]; then
    mkdir -p /boot/extlinux
    ROOT_SPEC=$(awk '!/^[[:space:]]*#/ && $2 == "/" { print $1; exit }' /etc/fstab 2>/dev/null || true)
    if [ -z "$ROOT_SPEC" ]; then
        ROOT_SPEC="PARTLABEL=linux"
        echo "kernel-%{PLATFORM_NAME}: no root entry in /etc/fstab, falling back to root=$ROOT_SPEC" >&2
    fi

    cat > /boot/extlinux/extlinux.conf <<EOF
timeout 3
default sheng

label sheng
	menu label Fedora (sheng)
	kernel ../sheng/vmlinuz
	fdt ../sheng/sheng.dtb
	append root=$ROOT_SPEC rootwait rw console=tty0 systemd.gpt_auto=no cryptomgr.notests systemd.show_status=auto loglevel=3 udmabuf.size_limit_mb=256
EOF
    echo "kernel-%{PLATFORM_NAME}: created /boot/extlinux/extlinux.conf (root=$ROOT_SPEC)"
else
    echo "kernel-%{PLATFORM_NAME}: extlinux.conf already present, left unchanged"
fi

echo "SUCCESS: U-Boot boot files synced for ${KERNEL_RELEASE}"

%changelog
* Sun Dec 27 2026 Yong Zhang <zy349931@163.com> - 7.3.4-24
- Fix LPASS SSR unregister lock ordering and serialize VA fsgen replay.
- Track SoundWire runtime iface clock ownership across failed replay.
- Review fixes only; this revision has not been built or device-tested.

* Sat Dec 26 2026 Yong Zhang <zy349931@163.com> - 7.3.4-24.sheng
- Recovery9 candidate: drain dynamic GPR ports before releasing graph state.
- Check audio buffers and indices while holding the graph lock.
- Roll back only clocks newly enabled by a failing PM clock resume.
- Add disabled-by-default teardown diagnostics; device validation pending.

* Wed Dec 23 2026 Yong Zhang <zy349931@163.com> - 7.3.4-18.sheng
- Retry SPF readiness from cancellable delayed work without blocking GPR probe.
- Register APM audio components and children only after a ready response.
- Drain initialization work before removal and unwind partial registration.
- Keep SPF query errors and timeout diagnostics visible.

* Wed Dec 23 2026 Yong Zhang <zy349931@163.com> - 7.3.4-17.sheng
- Cache DSI RCG configuration until the programmed parent PLL is running.
- Protect the parent clock rates while a DSI link is prepared.
- Remove the early PLL enable from the runtime reparenting test path.

* Tue Dec 22 2026 Yong Zhang <zy349931@163.com> - 7.3.4-16.sheng
- Test the reviewed APR/q6apm lifetime and DSI error-path changes on 7.3.4.
- Keep SPF timeout diagnostics and propagate failed state queries.
- Preserve the v2.9/v2.10 rate path and reject partial optional clock groups.
- Enable modular USB/IP VHCI with eight ports and one controller.

* Mon Dec 14 2026 Yong Zhang <zy349931@163.com> - 7.3.4-62.sheng
- Refresh the upstream patch set: runtime DSI link-clock reparenting,
  q6apm/APR callback handling, clk fixes, swr2 port fixes and the final
  wcd938x impedance handling.  Drop the superseded pixel-clock and old
  q6apm patches, and use the real author name for the s5kjn1 patch.

* Sun Dec 13 2026 Sheng Packaging <packaging@sheng.local> - 7.3.4-14.sheng
- Fix the swr2 SoundWire port tables, set the VA macro DMIC sample rate,
  quiet the wcd938x impedance message, and stop logging the expected
  q6apm SPF state timeout.

* Sun Dec 13 2026 Sheng Packaging <packaging@sheng.local> - 7.3.4-13.sheng
- Log the normal THP capture/stylus mode switches with NVT_LOG instead of
  NVT_ERR, so they no longer show up as boot errors.

* Sun Dec 13 2026 Sheng Packaging <packaging@sheng.local> - 7.3.4-12.sheng
- Append -probe-fixes1 to the kernel release string via KERNEL_SUFFIX.

* Sun Dec 13 2026 Sheng Packaging <packaging@sheng.local> - 7.3.4-11.sheng
- Keep the dispcc pixel clock enabled while its RCG is reprogrammed,
  silencing the pclk "rcg didn't update its configuration" warnings.

* Sun Dec 13 2026 Sheng Packaging <packaging@sheng.local> - 7.3.4-10.sheng
- Append -probe-fixes to the kernel release so the image, device tree,
  modules and development files can coexist with earlier 7.3.4 builds.

* Sun Dec 13 2026 Sheng Packaging <packaging@sheng.local> - 7.3.4-9.sheng
- Do not park the dispcc MDP RCG at probe, silencing the spurious
  "RCG did not turn on" message at boot.

* Sun Dec 13 2026 Sheng Packaging <packaging@sheng.local> - 7.3.4-7.sheng
- Silence -EPROBE_DEFER error logs from the DSI PHY and cs35l43 until the
  two patches land in sm8550-mainline (PR #20).

* Sun Dec 13 2026 Sheng Packaging <packaging@sheng.local> - 7.3.4-6.sheng
- Merge the U-Boot rootfs extlinux boot flow with v4l2loopback, the
  kernel-devel subpackage and the sheng camera sensor patch.

* Sun Dec 13 2026 Sheng Packaging <packaging@sheng.local> - 7.3.4-5.sheng
- Build v4l2loopback against this kernel and ship it in extra/, so the
  camera bridge no longer needs an akmod or a separate kmod package.

* Fri Dec 11 2026 Sheng Packaging <packaging@sheng.local> - 7.3.4-4.sheng
- Activate SELinux through CONFIG_LSM so Fedora can relabel and enforce it.
- Publish Plymouth variants of the single-boot and dual-boot boot images.

* Fri Dec 11 2026 Sheng Packaging <packaging@sheng.local> - 7.3.4-3.sheng
- Adapt phxinyang's Iris decode-order and deblocking patches to 7.3.4.
- Preserve timestamps on error buffers with Xilin Wu's Iris patch.

* Fri Dec 11 2026 Sheng Packaging <packaging@sheng.local> - 7.3.4-2.sheng
- Update to upstream 7.3.4 while retaining the U-Boot boot flow.
- Keep the Netfilter module overrides and drop the local zswap overrides.

* Sun Oct 25 2026 Sheng Packaging <packaging@sheng.local> - 7.3.0-1.sheng
- Rebase to 7.3.0
- Switch to the U-Boot boot flow: drop the Android boot.img and UEFI UKI
  generation (mkbootimg, ukify.conf, 99-sheng-generic.conf, dracut/ukify
  dependencies and the whole %pre cleanup) and sync vmlinuz + DTB to the ESP
  with an extlinux.conf that U-Boot's sysboot reads (no-initramfs direct boot)
- Ship only vmlinuz + DTB in /boot (drop the duplicate Image-*, the unused
  Image.gz-* and the debugging System.map-*/config-*)
- Keep only the current kernel on the ESP: no vmlinuz.prev fallback and no
  extra extlinux menu entry

* Sun Oct 18 2026 Sheng Packaging <packaging@sheng.local> - 7.2.6-5.sheng
- Drop the optional sheng DTS patch logic and its patch file

* Sat Oct 17 2026 Sheng Packaging <packaging@sheng.local> - 7.2.6-4.sheng
- License: GPLv2 -> GPL-2.0-only (SPDX; upstream sm8550-mainline carries the
  kernel's GPL-2.0 COPYING)
- Ship the upstream license text (%license COPYING)
