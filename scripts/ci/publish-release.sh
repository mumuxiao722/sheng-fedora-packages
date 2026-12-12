#!/usr/bin/env bash
set -euo pipefail

# Rolling kernel release for the non-ESP U-Boot setup.  This fork publishes
# kernel-sm8550 only; the device packages come from
# GhfunNiHe/sheng-fedora-packages.
tag=${1:?Usage: publish-release.sh TAG ARTIFACTS}
artifacts=${2:?An artifacts directory is required}
repo=${GITHUB_REPOSITORY:?GITHUB_REPOSITORY is required}
sha=${GITHUB_SHA:?GITHUB_SHA is required}
run_id=${GITHUB_RUN_ID:?GITHUB_RUN_ID is required}
attempt=${GITHUB_RUN_ATTEMPT:?GITHUB_RUN_ATTEMPT is required}
server=${GITHUB_SERVER_URL:-https://github.com}
: "${GH_TOKEN:?GH_TOKEN is required}"

case "$tag" in fedora-44-kernel|fedora-45-kernel|fedora-rawhide-kernel) ;; *) exit 1 ;; esac

files=()
declare -A names=()
while IFS= read -r -d '' path; do
    name=${path##*/}
    [[ $name == kernel-*.rpm ]] || continue
    [[ -z ${names[$name]+x} ]] || { echo "Duplicate artifact: $name" >&2; exit 1; }
    names[$name]=1
    files+=("$path")
done < <(find "$artifacts" -type f -print0 | sort -z)
((${#files[@]})) || { echo "No kernel RPMs under $artifacts" >&2; exit 1; }

version=${tag#fedora-}
version=${version%-kernel}

release=$(gh release view "$tag" --repo "$repo" --json assets,body 2>/dev/null) || {
    gh release create "$tag" --repo "$repo" --target "$sha" \
        --title "U-Boot Kernel (Fedora $version, without ESP partition)" \
        --latest=false \
        --notes "Kernel for the non-ESP U-Boot setup: \`/boot/extlinux\` on the rootfs (\`PARTLABEL=userdata\`). Device packages are published by [GhfunNiHe/sheng-fedora-packages](https://github.com/GhfunNiHe/sheng-fedora-packages). Do not use with the ESP U-Boot image (\`part number scsi 0 esp\`)."
    release=$(gh release view "$tag" --repo "$repo" --json assets,body)
}

previous=$(jq -r \
    '.body | capture("<!-- sheng-ci:kernel:start (?<record>[^\\n]*) -->").record' <<< "$release")
if [[ -n $previous ]]; then
    previous_run=$(jq -r '.run_id' <<< "$previous")
    previous_attempt=$(jq -r '.run_attempt' <<< "$previous")
    if ((run_id < previous_run || (run_id == previous_run && attempt <= previous_attempt))); then
        echo "Skipping kernel: this release already has this run or a newer run."
        exit 0
    fi
fi

current_sha=$(gh api "repos/$repo/git/ref/tags/$tag" --jq '.object.sha')
comparison=identical
if [[ $current_sha != "$sha" ]]; then
    comparison=$(gh api "repos/$repo/compare/$current_sha...$sha" --jq '.status')
    case "$comparison" in
        ahead|behind) ;;
        *) echo "Source $sha diverges from $tag" >&2; exit 1 ;;
    esac
fi

# Use the actual basenames as the download links, without asset labels.
gh release upload "$tag" "${files[@]}" --repo "$repo" --clobber

# Only kernel-sm8550 belongs here; drop superseded kernels and any asset an
# older publish script left behind.
while IFS= read -r old; do
    [[ -z ${names[$old]+x} ]] || continue
    gh release delete-asset "$tag" "$old" --repo "$repo" --yes
done < <(jq -r '.assets[].name' <<< "$release")

if [[ $comparison == ahead ]]; then
    gh api --method PATCH "repos/$repo/git/refs/tags/$tag" -f sha="$sha" -F force=true >/dev/null
fi

record=$(jq -cn --arg sha "$sha" --argjson run "$run_id" --argjson attempt "$attempt" \
    '{sha: $sha, run_id: $run, run_attempt: $attempt}')
section=$(cat <<EOF
<!-- sheng-ci:kernel:start $record -->
### Kernel

- Source: [\`$sha\`]($server/$repo/commit/$sha)
- Build: [run $run_id, attempt $attempt]($server/$repo/actions/runs/$run_id/attempts/$attempt)
<!-- sheng-ci:kernel:end -->
EOF
)
notes=$(mktemp)
trap 'rm -f "$notes"' EXIT
jq -r --arg section "$section" '
    .body as $body |
    "<!-- sheng-ci:kernel:start [^\\n]* -->.*?<!-- sheng-ci:kernel:end -->" as $pattern |
    if $body | test($pattern; "m") then $body | sub($pattern; $section; "m")
    else $body + "\n\n" + $section + "\n" end
' <<< "$release" > "$notes"
gh release edit "$tag" --repo "$repo" --notes-file "$notes" --latest=false
echo "Published ${#files[@]} kernel files to $repo@$tag"
