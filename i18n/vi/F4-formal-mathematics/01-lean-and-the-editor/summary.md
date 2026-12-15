---
title: Tóm tắt
source: content/F4-formal-mathematics/01-lean-and-the-editor/summary.md
source_hash: "0f3461e7"
translator: agent
reviewed_by: ""
---

- Một trợ lý chứng minh kiểm tra từng bước của một chứng minh viết trong một ngôn ngữ hình thức, cho tới tận các tiên đề, và cho thấy những gì còn phải chứng minh (@def:ide-proof-assistant). Lean 4 là một trợ lý chứng minh và một ngôn ngữ lập trình. elan cài đặt các phiên bản của Lean, bộ công cụ chứa `lean` và `lake`, và Mathlib là thư viện toán học.
- Hãy cài VS Code và tiện ích “Lean 4”, tạo một dự án bằng `lake new ... math`, chạy `lake exe cache get`, và mở thư mục của dự án. Trình soạn thảo web ở `live.lean-lang.org` không cần cài đặt.
- Một tệp Lean được đọc từ trên xuống. `import` đứng đầu. `def`, `theorem` và `example` thêm vào tệp; `#check`, `#eval` và `#print` đặt câu hỏi. Các ký hiệu được gõ bằng một dấu gạch chéo ngược, như `\N` cho `ℕ`.
- Khung infoview cho thấy mục tiêu tại con trỏ: ngữ cảnh gồm các biến và giả thiết, dấu chữ T ngang `⊢`, và đích (@def:ide-goal). Hãy đọc nó sau mỗi dòng. Một dấu chấm `·` bắt đầu chứng minh của một trong nhiều mục tiêu.
- Bốn lỗi hay gặp là không khớp kiểu, định danh không xác định, tactic thất bại và mục tiêu chưa giải xong. Hãy sửa lỗi đầu tiên của một tệp trước, và đọc mục tiêu trong thông báo. Một tactic tự động thất bại không có nghĩa là khẳng định sai, cũng không có nghĩa là nó đúng.
- `sorry` được chấp nhận như một chứng minh bất kỳ, với một cảnh báo tại khai báo chứa nó (@def:ide-sorry). `#print axioms` liệt kê `sorryAx` cho mỗi khai báo phụ thuộc vào một `sorry`, kể cả khi không có cảnh báo (@prop:ide-sorry-warning).
- Một dự án Lake nêu tên các phiên bản của nó trong `lean-toolchain` và `lakefile.toml`, và `lake-manifest.json` ghi lại chính xác các lần commit. `lake build` kiểm tra toàn bộ dự án. Các tên trong Mathlib thay đổi giữa các phiên bản, nên hãy giữ phiên bản cố định và cập nhật có chủ đích.
- Để tìm sự trợ giúp, hãy dùng thông tin khi rê chuột, `#check`, `#help tactic` và `exact?`, rồi đến tài liệu và mã nguồn, rồi đến kênh trò chuyện Zulip với một ví dụ tối thiểu chạy được.
