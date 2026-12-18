# Xây dựng Chân dung khách hàng lý tưởng (ICP) và Người ra quyết định

> **Nhóm chuyên môn:** Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng | **Kho độc lập:** `vbc-official/sls-icp-buyer-persona-mapping` | **Giấy phép:** MIT

Phân tích dữ liệu khách hàng hiện hữu để xác định Chân dung khách hàng lý tưởng (ICP) theo tiêu chí doanh nghiệp và lập bản đồ Người ra quyết định (Buyer Persona, Decision Making Unit) cho bán hàng B2B và B2C.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Xây dựng Chân dung khách hàng lý tưởng (ICP) và Người ra quyết định** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp chuẩn bị mở rộng thị trường, ra mắt sản phẩm mới hoặc tỷ lệ chuyển đổi từ Lead sang Deal thắng quá thấp.
- Đội ngũ Sales và Marketing chưa thống nhất tiêu chuẩn khách hàng mục tiêu dẫn đến tốn ngân sách vào các Lead kém chất lượng.
- Cần phân tách rõ vai trò trong hội đồng mua hàng B2B (Người dùng cuối, Người ảnh hưởng, Người duyệt ngân sách, Người chặn) để thiết kế thông điệp tiếp cận riêng.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `sls-icp-buyer-persona-mapping` để thực hiện: Xây dựng Chân dung khách hàng lý tưởng (ICP) và Người ra quyết định."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Xây dựng Chân dung khách hàng lý tưởng (ICP) và Người ra quyết định."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Xây dựng Chân dung khách hàng lý tưởng (ICP) và Người ra quyết định."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Khung phân tích ICP Firmographics & Technographics (quy mô nhân sự, doanh thu, ngành nghề VSIC, hạ tầng công nghệ, dấu hiệu sẵn sàng mua hàng).
- Mô hình Buyer Persona & Decision Making Unit (DMU) theo chuẩn bán hàng B2B phức tạp (Challenger Sale, MEDDIC).
- Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 & Nghị định 356/2025/NĐ-CP khi thu thập, phân loại và lưu trữ thông tin hành vi khách hàng trên hệ thống CRM.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Dữ liệu khách hàng hiện hữu** | Danh sách tối thiểu 20-50 khách hàng có LTV cao, tỷ lệ gia hạn tốt và danh sách 10-20 deal thất bại điển hình. |
| **Đặc điểm sản phẩm & Giá trị cốt lõi** | Bài toán sản phẩm giải quyết được, mức giá trung bình (ACV/AOV), thời gian triển khai và yêu cầu kỹ thuật. |
| **Thông tin thị trường & Ngành mục tiêu** | Phân khúc B2B hoặc B2C, khu vực địa lý, quy mô doanh nghiệp hoặc mức thu nhập/hành vi tiêu dùng. |
| **Phản hồi từ đội Sales & CSKH** | Lý do khách hàng thường đồng ý mua, lý do từ chối phổ biến và các điểm nghẽn trong quá trình thuyết phục. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Dữ liệu khách hàng hiện hữu": "<Danh sách tối thiểu 20-50 khách hàng có LTV cao,>",
  "Đặc điểm sản phẩm & Giá trị cốt lõi": "<Bài toán sản phẩm giải quyết được, mức giá trung>",
  "Thông tin thị trường & Ngành mục tiêu": "<Phân khúc B2B hoặc B2C, khu vực địa lý, quy mô d>",
  "Phản hồi từ đội Sales & CSKH": "<Lý do khách hàng thường đồng ý mua, lý do từ chố>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm toán dữ liệu khách hàng thắng và thua
  - Trích xuất dữ liệu lịch sử 6-12 tháng từ CRM, phân nhóm theo giá trị hợp đồng (ACV), tốc độ chốt đơn (Sales Velocity) và mức độ hài lòng sau bán.
  - Phỏng vấn nhanh đội Sales và CSKH để tìm ra 5 đặc điểm chung của nhóm khách hàng mang lại lợi nhuận cao nhất và ít phàn nàn nhất.

### Bước 2: Xác định tiêu chí Chân dung khách hàng lý tưởng (ICP)
  - Thiết lập bộ tiêu chí định lượng (Firmographics: ngành nghề, doanh thu, số lượng nhân sự, số chi nhánh; B2C: độ tuổi, thu nhập, khu vực).
  - Xác định dấu hiệu kích hoạt nhu cầu (Buying Triggers) như mở rộng chi nhánh, tuyển dụng vị trí mới, thay đổi quy định pháp lý hoặc nâng cấp hệ thống.

### Bước 3: Lập bản đồ Hội đồng mua hàng (DMU) và Buyer Persona
  - Liệt kê đầy đủ các vai trò tham gia quyết định mua: Champion (người ủng hộ), Economic Buyer (người duyệt chi), Technical Buyer (người thẩm định kỹ thuật), End User (người dùng).
  - Xây dựng hồ sơ chi tiết cho từng Persona gồm: KPI chịu trách nhiệm, nỗi đau (Pain Points), rào cản tâm lý và kênh tiếp nhận thông tin ưu tiên.

### Bước 4: Thiết lập tiêu chí loại trừ (Anti-ICP / Disqualification)
  - Liệt kê các dấu hiệu nhận biết khách hàng không phù hợp (ngân sách dưới ngưỡng tối thiểu, thiếu hạ tầng vận hành, kỳ vọng sai lệch về sản phẩm).
  - Quy định quy tắc ngừng theo đuổi sớm để tiết kiệm thời gian cho đội ngũ Sales.

### Bước 5: Chuẩn hóa tài liệu và đồng bộ lên CRM
  - Đóng gói tài liệu ICP & Persona thành bảng tra cứu 1 trang (One-pager) cho Sales và Marketing dùng chung.
  - Cập nhật các trường dữ liệu phân loại ICP (Tier A, Tier B, Tier C) vào CRM và đào tạo đội ngũ áp dụng.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc 80/20 trong ICP: Tập trung nguồn lực vào nhóm 20% khách hàng tạo ra 80% doanh thu biên và tỷ lệ giữ chân cao nhất.
- Công thức điểm phù hợp ICP (ICP Fit Score) = 0.4 x Quy mô & Ngân sách + 0.3 x Mức độ cấp thiết của vấn đề + 0.3 x Khả năng tiếp cận Người duyệt chi.
- Quy tắc phân tầng: Tier 1 (khớp >= 80% tiêu chí ICP, ưu tiên tiếp cận 1-1), Tier 2 (khớp 50-79%, nuôi dưỡng tự động), Tier 3 (< 50%, loại trừ hoặc chuyển kênh tự phục vụ).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Vẽ chân dung ICP quá rộng kiểu 'tất cả doanh nghiệp vừa và nhỏ tại Việt Nam', khiến thông điệp bán hàng nhạt nhòa và không chạm đúng nỗi đau.
- [!] Nhầm lẫn giữa Người sử dụng (User) và Người ra quyết định chi tiền (Economic Buyer), dẫn đến tư vấn rất kỹ tính năng nhưng không chốt được ngân sách.
- [!] Xây dựng ICP dựa trên phỏng đoán chủ quan của ban lãnh đạo thay vì đối chiếu với dữ liệu thực tế từ khách hàng đã trả tiền.

### Checklist đầu ra bắt buộc
- [ ] Bảng tiêu chí ICP phân tầng (Tier 1, Tier 2, Anti-ICP) kèm dấu hiệu nhận biết cụ thể.
- [ ] Hồ sơ chi tiết 2-4 Buyer Persona trọng tâm kèm nỗi đau, KPI và thông điệp tiếp cận riêng.
- [ ] Sơ đồ quyền lực Hội đồng mua hàng (DMU Map) cho quy trình bán hàng B2B.
- [ ] Bộ trường dữ liệu chuẩn hóa sẵn sàng cấu hình trên CRM và biểu mẫu thu thập Lead.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/sls-icp-buyer-persona-mapping.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\sls-icp-buyer-persona-mapping` (Windows) hoặc `~/.gemini/config/plugins/sls-icp-buyer-persona-mapping` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/sls-icp-buyer-persona-mapping/` vào `.agents/skills/sls-icp-buyer-persona-mapping` hoặc `.claude/skills/sls-icp-buyer-persona-mapping`.

### Cấu trúc tệp trong Repository
```text
sls-icp-buyer-persona-mapping/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/sls-icp-buyer-persona-mapping/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
