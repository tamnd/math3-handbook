---
title: Bạn đã sẵn sàng chưa?
source: content/F5-computability/00-front/02-f5-are-you-ready.md
source_hash: "23179200"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ F1 Chứng minh và F2 Logic. Bài có 15 câu hỏi. Hãy làm bằng bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:f5-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Các câu 1 đến 5 cần từ Chương 1 trở đi. Các câu 6 và 7 cần cho các Chương 1 và 14. Các câu 8 đến 10 cần cho các Chương 7 đến 9. Các câu 11 đến 15 cần cho các Chương 9, 10 và 13, và các câu 12 và 13 cũng cần cho các Chương 1 và 3.

## Quy nạp, đệ quy và đếm

1. Chứng minh bằng quy nạp rằng $1 + 2 + \cdots + n = \frac{n(n + 1)}{2}$ với mọi $n \ge 1$.
2. Định nghĩa $f \colon \mathbb{N} \to \mathbb{N}$ bởi $f(0) = 1$ và $f(n + 1) = 2f(n) + 1$. Tính $f(0), \ldots, f(4)$, đoán một dạng đóng cho $f(n)$, và chứng minh nó.
3. Hàm ghép cặp Cantor là $\pi(m, n) = T(m + n) + n$, trong đó $T(d) = \frac{d(d + 1)}{2}$. Tính $\pi(2, 3)$. Tìm cặp $(m, n)$ với $\pi(m, n) = 12$.
4. Chứng minh rằng tập các dãy vô hạn gồm các số không và số một là không đếm được.
5. Chứng minh rằng tập các xâu hữu hạn trên bảng chữ cái $\{a, b\}$ là đếm được.

## Logic mệnh đề

6. Viết bảng chân trị của $(p \to q) \wedge (q \to p)$. Công thức đúng với những phép gán chân trị nào?
7. Viết $(p \wedge q) \to r$ ở dạng chuẩn hội. Tập các mệnh đề tuyển $\{p \vee q, \ \neg p, \ \neg q\}$ có thỏa được không?

## Logic bậc nhất

8. Trong ngôn ngữ có một ký hiệu quan hệ hai ngôi $R$, hãy viết một câu nói rằng $R$ là một thứ tự tuyến tính ngặt không có phần tử lớn nhất. Cho một cấu trúc là mô hình của câu đó, và một thứ tự tuyến tính ngặt không phải là mô hình.
9. Phát biểu định lý đầy đủ của Gödel. Giả sử một máy có thể liệt kê các tiên đề của một lý thuyết $T$. Vì sao khi đó một máy có thể liệt kê các câu $\sigma$ với $T \models \sigma$?
10. Một chương trình nhận một cây hữu hạn các công thức và phải quyết định cây đó có là một phép suy dẫn đúng hay không. Nó phải kiểm tra gì tại mỗi nút, và vì sao nó luôn dừng?

## Số học và mã hóa

11. Dùng các tiên đề $x + 0 = x$ và $x + S(y) = S(x + y)$ của số học Robinson để chứng minh $\bar{2} + \bar{2} = \bar{4}$ trong $\mathsf{Q}$, trong đó $\bar{n}$ là số hạng số $S(S(\cdots S(0)))$ với $n$ ký hiệu $S$.
12. Công thức $\exists z < S(y) \; (x \cdot z = y)$ có bị chặn không? Nó nói gì về $x$ và $y$ trong $\mathbb{N}$? Công thức $\exists y \, (y + y = x)$ có bị chặn không, và trong $\mathbb{N}$ nó có tương đương với một công thức bị chặn không?
13. Trong phép đánh số Gödel của F2, các ký hiệu $\bot$, $\neg$ và $\wedge$ có các số 1, 2 và 3, và xâu $s_1 \cdots s_k$ có số $p_1^{\# s_1 + 1} \cdots p_k^{\# s_k + 1}$, trong đó $p_i$ là số nguyên tố thứ $i$. Xâu nào có số $5400$? Nó có phải là một công thức không?
14. Hàm $\beta$ của Gödel gửi $(c, d, i)$ tới số dư của $c$ khi chia cho $1 + (i + 1)d$. Tìm $c$ và $d$ với $\beta(c, d, 0) = 1$ và $\beta(c, d, 1) = 2$.
15. Phát biểu định lý bất toàn thứ nhất của Gödel theo dạng của F2. Giả thiết “một tập tiên đề quyết định được” đòi hỏi điều gì, và vì sao không thể bỏ nó đi?
