---
title: "Ghi chú"
source: content/F9-forcing/12-forcing-proof-assistant/notes.md
source_hash: "a8b90d4e"
translator: agent
reviewed_by: ""
---

## Lịch sử

*Giá trị Boole.* Tháng 9 năm 1965, Robert Solovay kể với Dana Scott ý tưởng của mình là gán giá trị Boole cho các câu của ngôn ngữ forcing. Scott thấy rằng đại số cần dùng là đại số các tập mở chính quy. Sau đó cả hai phát triển forcing với các giá trị, mỗi người làm việc độc lập, và Scott giảng về đề tài này ở Los Angeles năm 1967 [@kanamori2008]. Cùng năm đó, ông công bố một chứng minh cho tính độc lập của CH với các giá trị như vậy, viết cho một vòng bạn đọc rộng hơn [@scott1967]. Petr Vopěnka và nhóm seminar của ông ở Praha có một phương pháp tương tự, là lý thuyết các ∇-mô hình [@vopenka1967]. Phương pháp này có ít ảnh hưởng hơn, một phần vì hệ hình thức phức tạp của nó [@kanamori2008]. Cuốn sách của John Bell là tài liệu chuẩn về các mô hình này từ năm 1977 [@bell2005].

*Tập hợp như cây.* Năm 1978, Peter Aczel diễn giải một lý thuyết tập hợp kiến thiết trong lý thuyết kiểu của Per Martin-Löf, với các tập là các cây [@aczel1978]. Benjamin Werner làm điều đó cho ZFC và lý thuyết kiểu của Coq năm 1997, và ông so sánh các vũ trụ với các bản số không đạt tới được [@werner1997]. Mario Carneiro thực hiện phép so sánh này cho lý thuyết kiểu của Lean [@carneiro2019].

*Máy.* Lawrence Paulson dựng vũ trụ xây dựng được trong Isabelle/ZF [@paulson2003]. Jesse Han và Floris van Doorn trước hết công bố việc không chứng minh được CH trong Lean 3 [@han2019], rồi công bố tính độc lập [@han2020]. Trong Isabelle/ZF, các định lý forcing có vào năm 2020 [@gunther2020], và các mô hình có CH và không có CH xuất hiện sau đó [@gunther2022; @gunther2024]. Bản thân Lean do Leonardo de Moura khởi đầu [@demoura2015]. Lean 4 là một thiết kế mới [@demoura2021], và Mathlib được viết cho phiên bản này [@mathlib2026].

## Đi tiếp từ đây

Không có chương nào sau đó của cuốn này dùng chương này. Cuốn F4 nói nhiều hơn về các trợ lý chứng minh và các lý thuyết kiểu của chúng. Cuốn F10 nói về các tập biến đổi trên một không gian hoặc trên một phạm trù. Cột mốc của cuốn này, tính độc lập của CH, nằm trong Mục 6.4.

## Sách khác

Cuốn sách [@bell2005] có mọi tiên đề của ZFC với giá trị Boole, và nhiều chứng minh độc lập ở dạng này. Cuốn sách [@jech2003, Chapter 14] giới thiệu forcing với giá trị Boole bên cạnh các bộ lọc generic. Bài hướng dẫn [@chow2009] giải thích ý tưởng về các giá trị cho những người đọc chưa biết lý thuyết tập hợp. Về hai dự án, hãy đọc các bài báo [@han2020] và [@gunther2024].
