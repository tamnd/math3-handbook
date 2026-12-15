---
title: Tóm tắt
source: content/F4-formal-mathematics/07-automation/summary.md
source_hash: "cd3b588a"
translator: agent
reviewed_by: ""
---

- Chọn tactic theo dạng của mục tiêu, như ở @fig:auto-opening. Một số tactic nhắm vào một lớp mục tiêu cố định, còn những tactic khác thì tìm kiếm.
- `simp` viết lại bằng tập simp (@def:auto-simp-set) cho tới khi đạt một dạng chuẩn tắc (@def:auto-normal-form). Hãy dùng `simp?` và giữ dòng `simp only` mà nó in ra, trừ ở cuối một nhánh. Định hướng các bổ đề simp từ phức tạp sang đơn giản, và không bao giờ đánh dấu cả hai chiều.
- `norm_num` tính toán với các chữ số và chứng minh tính nguyên tố. `decide` chạy một thủ tục quyết định (@def:auto-decision-procedure) trong nhân và cần một mục tiêu không có biến tự do. `omega` xử lý số học tuyến tính trên `ℕ` và `ℤ`, cùng với phép trừ của `ℕ`, `/` và `%` cho hằng số. `push_cast`, `norm_cast` và `exact_mod_cast` di chuyển các phép ép kiểu.
- `ring` chứng minh một phương trình trong một vành giao hoán bằng cách so sánh các dạng chuẩn tắc (@prop:auto-ring-normal-form). `field_simp` khử các mẫu số mà các giả thiết cho thấy khác không, `linear_combination` chứng minh một phương trình từ một tổ hợp các giả thiết, còn `abel` và `group` làm việc trong các nhóm.
- `linarith` tìm một chứng chỉ (@def:auto-certificate): các hệ số không âm biến các giả thiết thành $0 < 0$. Theo bổ đề Farkas (@thm:auto-farkas), những hệ số như vậy tồn tại mỗi khi một hệ tuyến tính trên một trường sắp thứ tự vô nghiệm, và phép khử của Fourier và Motzkin tìm ra chúng.
- `nlinarith` nhân các giả thiết và gợi ý trước, `positivity` gán cho mỗi nút của cây cú pháp một dấu, `gcongr` so sánh hai biểu thức cùng hình dạng, và `bound` kết hợp chúng.
- `tauto` quyết định logic mệnh đề. `aesop` tìm kiếm trên một cây mục tiêu với các quy tắc an toàn và không an toàn, `grind` kết hợp bao đóng đồng dư với các bộ giải, và `fun_prop` chứng minh tính liên tục và các tính chất tương tự từ cấu trúc của một hàm.
- Không tactic nào quyết định được mọi thứ, và một số không đầy đủ ngay trong lớp của chúng: `omega` thất bại trên một hệ mà `grind` chứng minh được. Hãy đọc các nguyên tử trong thông báo lỗi, đưa cho tactic bổ đề mà nó thiếu, cắt một mục tiêu chậm thành các bước nhỏ hơn, và viết tường minh những bước mà một thay đổi của Mathlib có thể làm hỏng.
