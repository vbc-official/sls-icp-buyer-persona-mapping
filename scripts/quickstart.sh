#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="176"
SKILL_SLUG="sls-icp-buyer-persona-mapping"
REPO_URL="https://github.com/vbc-official/sls-icp-buyer-persona-mapping.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Dữ liệu khách hàng hiện hữu" "Danh sách tối thiểu 20-50 khách hàng có LTV cao, tỷ lệ gia hạn tốt và danh sách 10-20 deal thất bại điển hình."
  printf '  - %s: %s\n' "Đặc điểm sản phẩm & Giá trị cốt lõi" "Bài toán sản phẩm giải quyết được, mức giá trung bình (ACV/AOV), thời gian triển khai và yêu cầu kỹ thuật."
  printf '  - %s: %s\n' "Thông tin thị trường & Ngành mục tiêu" "Phân khúc B2B hoặc B2C, khu vực địa lý, quy mô doanh nghiệp hoặc mức thu nhập/hành vi tiêu dùng."
  printf '  - %s: %s\n' "Phản hồi từ đội Sales & CSKH" "Lý do khách hàng thường đồng ý mua, lý do từ chối phổ biến và các điểm nghẽn trong quá trình thuyết phục."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tiêu chí ICP phân tầng (Tier 1, Tier 2, Anti-ICP) kèm dấu hiệu nhận biết cụ thể."
  printf '%s\n' "2. [ ] Hồ sơ chi tiết 2-4 Buyer Persona trọng tâm kèm nỗi đau, KPI và thông điệp tiếp cận riêng."
  printf '%s\n' "3. [ ] Sơ đồ quyền lực Hội đồng mua hàng (DMU Map) cho quy trình bán hàng B2B."
  printf '%s\n' "4. [ ] Bộ trường dữ liệu chuẩn hóa sẵn sàng cấu hình trên CRM và biểu mẫu thu thập Lead."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
