#!/usr/bin/env python3
"""Python runner and input validator for sls-icp-buyer-persona-mapping."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "176",
  "slug": "sls-icp-buyer-persona-mapping",
  "title": "Xây dựng Chân dung khách hàng lý tưởng (ICP) và Người ra quyết định",
  "description": "Phân tích dữ liệu khách hàng hiện hữu để xác định Chân dung khách hàng lý tưởng (ICP) theo tiêu chí doanh nghiệp và lập bản đồ Người ra quyết định (Buyer Persona, Decision Making Unit) cho bán hàng B2B và B2C.",
  "category": "Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Dữ liệu khách hàng hiện hữu",
      "detail": "Danh sách tối thiểu 20-50 khách hàng có LTV cao, tỷ lệ gia hạn tốt và danh sách 10-20 deal thất bại điển hình."
    },
    {
      "field": "Đặc điểm sản phẩm & Giá trị cốt lõi",
      "detail": "Bài toán sản phẩm giải quyết được, mức giá trung bình (ACV/AOV), thời gian triển khai và yêu cầu kỹ thuật."
    },
    {
      "field": "Thông tin thị trường & Ngành mục tiêu",
      "detail": "Phân khúc B2B hoặc B2C, khu vực địa lý, quy mô doanh nghiệp hoặc mức thu nhập/hành vi tiêu dùng."
    },
    {
      "field": "Phản hồi từ đội Sales & CSKH",
      "detail": "Lý do khách hàng thường đồng ý mua, lý do từ chối phổ biến và các điểm nghẽn trong quá trình thuyết phục."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm toán dữ liệu khách hàng thắng và thua",
      "actions": [
        "Trích xuất dữ liệu lịch sử 6-12 tháng từ CRM, phân nhóm theo giá trị hợp đồng (ACV), tốc độ chốt đơn (Sales Velocity) và mức độ hài lòng sau bán.",
        "Phỏng vấn nhanh đội Sales và CSKH để tìm ra 5 đặc điểm chung của nhóm khách hàng mang lại lợi nhuận cao nhất và ít phàn nàn nhất."
      ]
    },
    {
      "stepTitle": "Xác định tiêu chí Chân dung khách hàng lý tưởng (ICP)",
      "actions": [
        "Thiết lập bộ tiêu chí định lượng (Firmographics: ngành nghề, doanh thu, số lượng nhân sự, số chi nhánh; B2C: độ tuổi, thu nhập, khu vực).",
        "Xác định dấu hiệu kích hoạt nhu cầu (Buying Triggers) như mở rộng chi nhánh, tuyển dụng vị trí mới, thay đổi quy định pháp lý hoặc nâng cấp hệ thống."
      ]
    },
    {
      "stepTitle": "Lập bản đồ Hội đồng mua hàng (DMU) và Buyer Persona",
      "actions": [
        "Liệt kê đầy đủ các vai trò tham gia quyết định mua: Champion (người ủng hộ), Economic Buyer (người duyệt chi), Technical Buyer (người thẩm định kỹ thuật), End User (người dùng).",
        "Xây dựng hồ sơ chi tiết cho từng Persona gồm: KPI chịu trách nhiệm, nỗi đau (Pain Points), rào cản tâm lý và kênh tiếp nhận thông tin ưu tiên."
      ]
    },
    {
      "stepTitle": "Thiết lập tiêu chí loại trừ (Anti-ICP / Disqualification)",
      "actions": [
        "Liệt kê các dấu hiệu nhận biết khách hàng không phù hợp (ngân sách dưới ngưỡng tối thiểu, thiếu hạ tầng vận hành, kỳ vọng sai lệch về sản phẩm).",
        "Quy định quy tắc ngừng theo đuổi sớm để tiết kiệm thời gian cho đội ngũ Sales."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa tài liệu và đồng bộ lên CRM",
      "actions": [
        "Đóng gói tài liệu ICP & Persona thành bảng tra cứu 1 trang (One-pager) cho Sales và Marketing dùng chung.",
        "Cập nhật các trường dữ liệu phân loại ICP (Tier A, Tier B, Tier C) vào CRM và đào tạo đội ngũ áp dụng."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc 80/20 trong ICP: Tập trung nguồn lực vào nhóm 20% khách hàng tạo ra 80% doanh thu biên và tỷ lệ giữ chân cao nhất.",
    "Công thức điểm phù hợp ICP (ICP Fit Score) = 0.4 x Quy mô & Ngân sách + 0.3 x Mức độ cấp thiết của vấn đề + 0.3 x Khả năng tiếp cận Người duyệt chi.",
    "Quy tắc phân tầng: Tier 1 (khớp >= 80% tiêu chí ICP, ưu tiên tiếp cận 1-1), Tier 2 (khớp 50-79%, nuôi dưỡng tự động), Tier 3 (< 50%, loại trừ hoặc chuyển kênh tự phục vụ)."
  ],
  "pitfalls": [
    "Vẽ chân dung ICP quá rộng kiểu 'tất cả doanh nghiệp vừa và nhỏ tại Việt Nam', khiến thông điệp bán hàng nhạt nhòa và không chạm đúng nỗi đau.",
    "Nhầm lẫn giữa Người sử dụng (User) và Người ra quyết định chi tiền (Economic Buyer), dẫn đến tư vấn rất kỹ tính năng nhưng không chốt được ngân sách.",
    "Xây dựng ICP dựa trên phỏng đoán chủ quan của ban lãnh đạo thay vì đối chiếu với dữ liệu thực tế từ khách hàng đã trả tiền."
  ],
  "checklist": [
    "Bảng tiêu chí ICP phân tầng (Tier 1, Tier 2, Anti-ICP) kèm dấu hiệu nhận biết cụ thể.",
    "Hồ sơ chi tiết 2-4 Buyer Persona trọng tâm kèm nỗi đau, KPI và thông điệp tiếp cận riêng.",
    "Sơ đồ quyền lực Hội đồng mua hàng (DMU Map) cho quy trình bán hàng B2B.",
    "Bộ trường dữ liệu chuẩn hóa sẵn sàng cấu hình trên CRM và biểu mẫu thu thập Lead."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
