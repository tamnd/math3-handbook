---
title: Kiểm tra cột mốc
source: content/S21-counting-and-probability/99-back/01-s21-milestone-check.md
source_hash: "8baf0370"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này đánh giá cột mốc của cuốn sách. Bạn đếm được các cách sắp xếp và các cách chọn bằng hoán vị, chỉnh hợp và tổ hợp, khai triển được $(a + b)^n$ bằng định lý nhị thức, và tính được xác suất bằng xác suất có điều kiện, công thức Bayes và phân phối nhị thức. Bài kiểm tra có 15 câu hỏi, một hoặc hai câu cho mỗi chương. Hãy dùng bút chì và giấy, và một máy tính cầm tay cho các số lớn. Hãy viết mỗi xác suất dưới dạng phân số, và cả dưới dạng số thập phân khi phân số không gọn. Phần lớn mọi người cần khoảng 75 phút. Đáp án ở @sec:s21-answers, và mỗi đáp án ghi phần của sách cần đọc lại.

## Phép đếm

1. Một mật khẩu có 6 ký tự. Mỗi ký tự là một trong 26 chữ cái thường hoặc một trong 10 chữ số. Có bao nhiêu mật khẩu? Bao nhiêu mật khẩu trong số đó không có chữ số nào? Bao nhiêu mật khẩu có ít nhất một chữ số?
2. 8 vận động viên chạy có bao nhiêu cách giành giải nhất, giải nhì và giải ba? 6 người có bao nhiêu cách ngồi quanh một cái bàn tròn, khi chỉ thứ tự quanh bàn là quan trọng?
3. Có thể tạo được bao nhiêu xâu khác nhau từ cả sáu chữ cái của từ BANANA?
4. Chọn một ban gồm 4 người từ 7 phụ nữ và 5 nam giới. Có bao nhiêu ban? Bao nhiêu ban có đúng 2 phụ nữ? Bao nhiêu ban có ít nhất một nam giới?
5. Một bộ bài là 5 lá rút từ một cỗ bài 52 lá. Có bao nhiêu bộ có đúng hai lá át? Tìm xác suất được một bộ như vậy.
6. Có bao nhiêu cách chia 10 cái kẹo giống nhau cho 4 em bé? Có bao nhiêu cách, nếu em nào cũng được ít nhất một cái kẹo?

## Tam giác Pascal và định lý nhị thức

7. Viết hàng 6 của tam giác Pascal. Sau đó giải thích bằng một phép đếm các ban vì sao $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$ với $1 \le k \le n - 1$.
8. Một đường đi trên lưới đi từ $(0, 0)$ đến $(5, 3)$ bằng các bước dài một đơn vị sang phải hoặc lên trên. Có bao nhiêu đường đi? Bao nhiêu đường đi trong số đó đi qua điểm $(2, 1)$?
9. Tìm hệ số của $x^3$ trong $(2x - 1)^7$. Sau đó dùng định lý nhị thức để chứng minh rằng $\binom{n}{0} + \binom{n}{1} + \dots + \binom{n}{n} = 2^n$.

## Phần bù và nguyên lý bao hàm và loại trừ

10. Trong các số từ 1 đến 1000, có bao nhiêu số chia hết cho 3, cho 5 hoặc cho 7?

## Xác suất

11. Gieo hai con xúc xắc cân đối. Tìm xác suất để tổng bằng 8, biết rằng ít nhất một con xúc xắc ra mặt 6.
12. Các biến cố $A$ và $B$ độc lập, $P(A) = 0.4$ và $P(B) = 0.5$. Tìm $P(A \cap B)$ và $P(A \cup B)$. Hai biến cố rời nhau có xác suất 0.4 và 0.5 có thể độc lập không? Hãy giải thích.
13. Một bệnh gặp ở 1% số người trong một thị trấn. Một xét nghiệm cho bệnh này dương tính với 90% số người bệnh và với 5% số người khỏe. Một người trong thị trấn có kết quả xét nghiệm dương tính. Tìm xác suất để người đó bị bệnh.
14. Tung một đồng xu cân đối 3 lần, và $X$ là số lần ra mặt ngửa. Cho biết phân phối của $X$, và tìm $E(X)$ và $\operatorname{Var}(X)$. Gieo một con xúc xắc cân đối 60 lần. Tìm số lần ra mặt 6 kỳ vọng.
15. Một bài kiểm tra có 10 câu hỏi, mỗi câu có 4 phương án và một phương án đúng. Một học sinh đoán ngẫu nhiên mỗi câu. Tìm xác suất để có đúng 3 câu đúng, và xác suất để có ít nhất một câu đúng. Tìm số câu đúng kỳ vọng.
