param(
    [string]$Target = ".",
    [switch]$Force
)

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$argsList = @("$scriptDir\install_skill.py", "--target", $Target)
if ($Force) {
    $argsList += "--force"
}
python @argsList
