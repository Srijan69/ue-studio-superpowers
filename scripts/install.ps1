# Usage: .\scripts\install.ps1 [-Target "C:\path\to\skills"] [-Force]
param(
  [string]$Target = "",
  [switch]$Force
)

$ErrorActionPreference = "Stop"
$Src = Join-Path (Split-Path -Parent $PSScriptRoot) "skills"
if ([string]::IsNullOrWhiteSpace($Target)) {
  $CodexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $env:USERPROFILE ".codex" }
  $Target = Join-Path $CodexHome "skills"
}

$skills = @(Get-ChildItem -LiteralPath $Src -Directory)
$Target = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Target)
$folder = [System.IO.DirectoryInfo]::new($Target)
$Target = $folder.FullName
$separator = [System.IO.Path]::DirectorySeparatorChar
$prefix = $Target.TrimEnd($separator) + $separator
$sourcePrefix = $Src + $separator
$comparison = [System.StringComparison]::OrdinalIgnoreCase
if (!$folder.Parent -or $prefix.StartsWith($sourcePrefix, $comparison) -or $sourcePrefix.StartsWith($prefix, $comparison)) {
  throw "Choose a target outside the source tree and its parents."
}
$folder.Create()
# A junction in the target path could resolve back to the repository.
for ($parent = $folder; $parent; $parent = $parent.Parent) {
  if ($parent.Attributes -band [System.IO.FileAttributes]::ReparsePoint) {
    throw "Use the physical target path instead of a link: $parent"
  }
}

$conflict = $false
foreach ($skill in $skills) {
  $dest = Join-Path $Target $skill.Name
  if (Test-Path -LiteralPath $dest) {
    $item = Get-Item -LiteralPath $dest -Force
    if (!$item.PSIsContainer -or ($item.Attributes -band [System.IO.FileAttributes]::ReparsePoint)) {
      throw "Refusing to replace a link or file: $dest"
    }
    Write-Warning "Replacement would remove local changes in $dest"
    $conflict = $true
  }
}
if ($conflict -and !$Force) {
  throw "No skills changed. Back up local changes and rerun with -Force to replace these folders."
}

foreach ($skill in $skills) {
  $dest = Join-Path $Target $skill.Name
  if ($Force -and (Test-Path -LiteralPath $dest)) {
    Remove-Item -LiteralPath $dest -Recurse -Force
  }
  Copy-Item -LiteralPath $skill.FullName -Destination $dest -Recurse
}

Write-Host "Installed $($skills.Count) skills into: $Target"
Write-Host "Restart your agent, then copy templates/AGENTS.md (or templates/CLAUDE.md) into your Unreal project."
