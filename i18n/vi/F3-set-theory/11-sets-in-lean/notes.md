---
title: Ghi chú
source: content/F3-set-theory/11-sets-in-lean/notes.md
source_hash: "921fd09f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lean là một công cụ chứng minh định lý và một ngôn ngữ lập trình, mà phiên bản thứ tư của nó được Leonardo de Moura và Sebastian Ullrich mô tả năm 2021 [@demoura2021]. Mathlib, thư viện toán học của nó, được cộng đồng của nó mô tả năm 2020 [@mathlib2020]. Các tiền tập hợp và mô hình `ZFSet` của Mục 11.5 nằm trong hai tệp của Mathlib do Mario Carneiro viết. Dòng bản quyền của chúng ghi năm 2018, và chúng đến từ phiên bản Lean 3 của thư viện.

Thư viện lõi của Lean chứng minh luật bài trung từ tiên đề chọn, bằng một lập luận mà mã nguồn của nó gọi là định lý Diaconescu. Chứng minh cũng dùng các tiên đề ngoại diên cho mệnh đề và cho hàm, như Mục 11.4 nói.

Dự án Flypitch của Jesse Michael Han và Floris van Doorn đưa ra một chứng minh hình thức, trong Lean, cho tính độc lập của giả thuyết continuum [@han2020]. Han bắt đầu dự án tại Đại học Pittsburgh vào tháng 8 năm 2018. Chứng minh rằng ZFC không chứng minh được giả thuyết continuum hoàn thành vào tháng 4 năm 2019, và chứng minh cho cả hai chiều vào tháng 9 năm 2019. Nó dùng các mô hình giá trị Boole, với forcing Cohen cho việc giả thuyết continuum không đúng và một forcing đóng dưới các dãy đếm được cho chính giả thuyết.

## Đi tiếp từ đây

F4 nghiên cứu lý thuyết kiểu nằm dưới Lean: hạng thức, kiểu, vũ trụ và các quy tắc của nhân. Chương này đã dùng các vũ trụ và các thương của lý thuyết đó mà không dùng các quy tắc của nó. F9 chứng minh tính độc lập của giả thuyết continuum trên giấy, bằng forcing, điều mà Flypitch đã làm trong Lean.

## Sách khác

Bài báo về Mathlib [@mathlib2020] giải thích thiết kế của thư viện, với các lớp kiểu và các quy ước đặt tên của nó. Bài báo về Lean 4 [@demoura2021] mô tả hệ thống. Các tệp Mathlib `Mathlib/SetTheory/ZFC/PSet.lean` và `Mathlib/SetTheory/ZFC/Basic.lean` là nguồn cho Mục 11.5, và các chú thích của chúng giải thích phép dựng.
