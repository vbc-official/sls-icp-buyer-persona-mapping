#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
