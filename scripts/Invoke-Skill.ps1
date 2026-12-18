<#
.SYNOPSIS
PowerShell runner for standalone skill repository doc-meeting-agenda-decision-minutes.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/doc-meeting-agenda-decision-minutes'
)

$ErrorActionPreference = 'Stop'
$SkillId = '413'
$SkillSlug = 'doc-meeting-agenda-decision-minutes'
$RepoUrl = 'https://github.com/vbc-official/doc-meeting-agenda-decision-minutes.git'

$RequiredInputs = @(
    @{ Field = 'Meeting Type & Goal'; Detail = 'Meeting title, date, duration, attendees, and the primary decision or outcome required.' },
    @{ Field = 'Topics or Raw Notes'; Detail = 'Proposed agenda topics with owners, or raw notes/transcript to synthesize into minutes.' },
    @{ Field = 'Pre-Read Links'; Detail = 'Documents, dashboards, or PRs attendees should review before joining.' },
    @{ Field = 'Distribution Channel'; Detail = 'Where minutes will be posted (Confluence, Notion, Slack, email).' }
)
$Checklist = @(
    'Time-boxed Agenda with Goal, Pre-Reads, and `[Decide/Discuss/Inform]` tags (when preparing) OR Decision-Oriented Minutes (when summarizing).',
    'Decisions section placed at the top of minutes.',
    'Every Action Item has 1 named Owner, 1 concrete Deliverable, and 1 Due Date.',
    'Open Questions / Parking Lot logged for follow-up.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Running Focused Meeting Agendas and Decision-Oriented Minutes'
            Category = 'Technical & Business Writing'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
