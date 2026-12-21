---
title: Bạn đã sẵn sàng chưa?
source: content/D5-coding-theory/00-front/02-d5-are-you-ready.md
source_hash: "f405f352"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ A1 Đại số tuyến tính, A2 Đại số tuyến tính nâng cao, A4 Vành, A5 Lý thuyết Galois, D1 Toán rời rạc và D2 Tổ hợp. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy vi tính. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:d5-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 12 cần cho Chương 1, còn các câu 1 đến 4 và 14 cần cho Chương 2. Các câu 8 đến 11 và 15 cần cho Chương 5, còn các câu 5 đến 7 cần cho Chương 6. Thuật toán Euclid của câu 6 trở lại ở Chương 8. Câu 13 cần cho Chương 11 và 12.

Trong một từ như 1101001, mỗi chữ số là một thành phần của một vectơ trên $\mathbb{F}_2$, và mọi tổng đều lấy theo modulo 2.

## Đại số tuyến tính trên trường có hai phần tử

1. Tìm hạng trên $\mathbb{F}_2$ của ma trận $3 \times 7$ có các hàng 1101001, 0110101 và 1011100.
2. Tìm số chiều của không gian null của ma trận ở câu 1. Không gian null có bao nhiêu vectơ?
3. Tìm tích vô hướng của 1101001 và 0111011 trong $\mathbb{F}_2^7$.
4. Một không gian con $U$ của $\mathbb{F}_2^7$ có số chiều 3. Có bao nhiêu phiếm hàm tuyến tính trên $\mathbb{F}_2^7$ bằng không trên toàn bộ $U$?

## Đa thức trên trường có hai phần tử

5. Chia $x^7 - 1$ cho $x^3 + x + 1$ trên $\mathbb{F}_2$. Cho biết thương và số dư.
6. Tìm ước chung lớn nhất của $a = x^4 + x^3 + x^2 + 1$ và $b = x^3 + 1$ trên $\mathbb{F}_2$ bằng thuật toán Euclid. Viết nó thành $sa + tb$ với các đa thức $s$ và $t$.
7. Dùng định lý phần dư Trung Hoa để viết $\mathbb{F}_2[x]/(x^3 - 1)$ thành một tích của hai trường. Có bao nhiêu phần tử $e$ của vành này thỏa mãn $e^2 = e$, và có bao nhiêu phần tử khả nghịch?
8. Chứng minh rằng $x^3 + x + 1$ bất khả quy trên $\mathbb{F}_2$. Đa thức $x^4 + x^2 + 1$ cũng không có nghiệm trong $\mathbb{F}_2$. Nó có bất khả quy không?

## Trường hữu hạn

9. Cấp của một phần tử sinh $g$ của nhóm nhân $\mathbb{F}_{16}^\times$ là bao nhiêu? Nhóm này có bao nhiêu phần tử sinh, và cấp của $g^6$ là bao nhiêu?
10. $\mathbb{F}_{64}$ có những trường con nào?
11. Dựng $\mathbb{F}_9$ dưới dạng $\mathbb{F}_3(i)$ với $i^2 = -1$. Tìm ảnh của $a + bi$, với $a, b \in \mathbb{F}_3$, qua ánh xạ Frobenius $x \mapsto x^3$. Ánh xạ này cố định những phần tử nào?

## Đồ thị và phép đếm

12. Các đỉnh của đồ thị lập phương $Q_3$ là các từ độ dài 3 trên $\{0, 1\}$, và hai từ kề nhau khi chúng khác nhau ở một vị trí. Tìm khoảng cách từ 000 đến 110. Có bao nhiêu đường đi ngắn nhất nối chúng, và khoảng cách lớn nhất giữa hai đỉnh là bao nhiêu?
13. Trong một đồ thị hai phía, mỗi đỉnh trong 12 đỉnh bên trái có bậc 3 và mỗi đỉnh bên phải có bậc 4. Đồ thị có bao nhiêu cạnh, và có bao nhiêu đỉnh bên phải?
14. $\mathbb{F}_2^4$ có bao nhiêu không gian con số chiều 2?
15. Có bao nhiêu đa thức bất khả quy bậc 4 trên $\mathbb{F}_2$? Hãy liệt kê chúng.
