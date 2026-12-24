---
title: "Ghi chú"
source: content/D7-extremal-combinatorics/07-sunflowers/notes.md
source_hash: "edea77cb"
translator: agent
reviewed_by: ""
---

## Lịch sử

P. Erdős và R. Rado chứng minh định lý của mình năm 1960 và dùng tên hệ delta [@erdosrado1960]. H. Abbott, D. Hanson và N. Sauer tập hợp các cận dưới có được từ tích và bản sao năm 1972 [@abbott1972]. Giá trị $f_3(3) = 20$ đã có từ trước đó [@abbottgardner1969].

P. Frankl dùng các hệ delta cho những họ có điều kiện về các giao trong thập niên 1970 và 1980, một phần cùng với Z. Füredi [@franklfuredi1985]. Câu hỏi cho mọi tập con của $[n]$ có từ bài báo của Erdős và Szemerédi [@erdosszemeredi1978].

H. Bruhn và O. Schaudt kể lại lịch sử của giả thuyết về họ đóng với phép hợp trước phương pháp entropy [@bruhnschaudt2015]. Bản thảo của J. Gilmer đề ngày 16 tháng 11 năm 2022 [@gilmer2022]. Hai bản thảo có hằng số $\psi$ mà ta trích dẫn, của Chase và Lovett và của Alweiss, Huang và Sellke, xuất hiện trong vòng một tuần sau đó. Bản thứ hai nay đã là một bài báo trên tạp chí [@alweisshuang2024]. Bài này kiểm tra bất đẳng thức một biến, một phần bằng máy tính. Trong một bản thảo năm 2023, R. Boppana đưa ra một chứng minh bằng giải tích, không dùng máy tính [@boppana2023]. Chứng minh của ta cho @lem:sunf-entropy-inequality đếm các không điểm của các đạo hàm theo cùng tinh thần đó.

## Đi tiếp từ đây

Chương 9 dùng phương pháp đa thức để chặn các họ gồm các tập con của $[n]$ không chứa hoa hướng dương có ba cánh hoa (@thm:capm-naslund-sawin). D5 nghiên cứu hàm $h$ và các mã, và P5 cho entropy một vị trí trong lý thuyết độ lệch lớn.

## Sách khác

Jukna trình bày hoa hướng dương cùng với các ứng dụng cho mạch, và ông cũng có một chương về entropy trong tổ hợp [@jukna2011]. Để biết thêm về entropy, xem Cover và Thomas [@coverthomas2006].

Mathlib có hàm `Real.binEntropy` với lôgarit tự nhiên, và `Real.binEntropy_le_log_two` là cận $h \le 1$ theo thang này [@mathlib2026]. Theo như ta tìm được, thư viện này không có cận của Erdős và Rado, cũng không có định lý của Gilmer.
