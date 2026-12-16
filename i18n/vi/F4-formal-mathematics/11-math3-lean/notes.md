---
title: Ghi chú
source: content/F4-formal-mathematics/11-math3-lean/notes.md
source_hash: "c7d1662e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các công cụ của chương này còn non trẻ. Lake, hệ thống dựng và trình quản lý gói của Lean 4, là một phần của bản phân phối Lean 4. Trình quản lý phiên bản `elan`, theo chính lời mô tả của nó, là một bản fork của `rustup`, công cụ làm cùng việc đó cho Rust [@elan2026]. Rust có cùng cặp tệp như Lean: một tệp ghim trình biên dịch, và một tệp khóa (lock file) ghim mỗi gói. Lean thêm ngày vào thuộc tính `deprecated` năm 2024, và Mathlib giờ yêu cầu ghi ngày cho mỗi lần đánh dấu lỗi thời và xóa các bí danh cũ sau sáu tháng [@mathlibstyle2026]. Các bản phát hành hằng tháng của Lean và các tag cùng tên của Mathlib làm cho điểm ghim của một dự án chỉ là một dòng trong mỗi tệp của hai tệp [@leanreleases2026].

Các liên kết giữa một văn bản và các khai báo Lean đã có trước math3-lean. Lệnh `\lean` của `leanblueprint` nêu, cho một nút của một bản thiết kế, các khai báo Lean chứng minh nút đó, và công cụ tô màu nút khi chúng đã được chứng minh [@massot2021]. Chương 10 đã dùng những bản thiết kế như vậy. math3-lean đảo ngược chiều: nhãn nằm trong Lean, thuộc tính kiểm tra nó, và văn bản chỉ nêu nhãn [@math3lean2026].

## Đi tiếp từ đây

Mỗi tập của bộ sách, khi có thư viện, được liên kết theo cách của Mục 11.5, nên các con số của @fig:m3l-coverage tăng lên với mỗi bản phát hành của math3-lean. Tập này cũng sẽ có thư viện của nó. Bản thân Mathlib chạy cùng loại bước kiểm tra trên mỗi pull request, ở một quy mô lớn hơn nhiều [@mathlib2026].

## Sách khác

Tệp README của math3-lean giải thích ngắn gọn cách sắp xếp, việc dựng, các bài tập và các bước kiểm tra, và tệp CONTRIBUTING của nó cho các quy tắc cho một chương mới và một tập mới [@math3lean2026]. Hướng dẫn phong cách của Mathlib cho các quy tắc về tên, sự lỗi thời và pull request mà math3-lean tuân theo [@mathlibstyle2026].
