<#
.SYNOPSIS
PowerShell runner for standalone skill repository sls-icp-buyer-persona-mapping.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sls-icp-buyer-persona-mapping'
)

$ErrorActionPreference = 'Stop'
$SkillId = '176'
$SkillSlug = 'sls-icp-buyer-persona-mapping'
$RepoUrl = 'https://github.com/vbc-official/sls-icp-buyer-persona-mapping.git'

$RequiredInputs = @(
    @{ Field = 'Dữ liệu khách hàng hiện hữu'; Detail = 'Danh sách tối thiểu 20-50 khách hàng có LTV cao, tỷ lệ gia hạn tốt và danh sách 10-20 deal thất bại điển hình.' },
    @{ Field = 'Đặc điểm sản phẩm & Giá trị cốt lõi'; Detail = 'Bài toán sản phẩm giải quyết được, mức giá trung bình (ACV/AOV), thời gian triển khai và yêu cầu kỹ thuật.' },
    @{ Field = 'Thông tin thị trường & Ngành mục tiêu'; Detail = 'Phân khúc B2B hoặc B2C, khu vực địa lý, quy mô doanh nghiệp hoặc mức thu nhập/hành vi tiêu dùng.' },
    @{ Field = 'Phản hồi từ đội Sales & CSKH'; Detail = 'Lý do khách hàng thường đồng ý mua, lý do từ chối phổ biến và các điểm nghẽn trong quá trình thuyết phục.' }
)
$Checklist = @(
    'Bảng tiêu chí ICP phân tầng (Tier 1, Tier 2, Anti-ICP) kèm dấu hiệu nhận biết cụ thể.',
    'Hồ sơ chi tiết 2-4 Buyer Persona trọng tâm kèm nỗi đau, KPI và thông điệp tiếp cận riêng.',
    'Sơ đồ quyền lực Hội đồng mua hàng (DMU Map) cho quy trình bán hàng B2B.',
    'Bộ trường dữ liệu chuẩn hóa sẵn sàng cấu hình trên CRM và biểu mẫu thu thập Lead.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Xây dựng Chân dung khách hàng lý tưởng (ICP) và Người ra quyết định'
            Category = 'Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng'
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
