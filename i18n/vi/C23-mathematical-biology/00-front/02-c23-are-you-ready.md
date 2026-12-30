---
title: Bạn đã sẵn sàng chưa?
source: content/C23-mathematical-biology/00-front/02-c23-are-you-ready.md
source_hash: "c19f8e45"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ N4 Phương trình vi phân thường, N9 Phương trình đạo hàm riêng, N10 Hệ động lực và P4 Quá trình ngẫu nhiên, và từ A2 và P3 đứng sau chúng. Bài có 15 câu hỏi. Hãy làm bằng bút chì, không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án ở cuối sách, trong @sec:c23-answers, và mỗi đáp án ghi tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 11 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của nó ghi tên trước khi bạn đến chương của cuốn sách này cần đến kỹ năng đó. Các câu 1 đến 5 thuộc N4. Câu 1 cần cho các Chương 1 và 4, và Câu 2 cho các Chương 2, 8 và 12. Câu 3 cần cho các Chương 2 và 8, Câu 4 cho các Chương 2, 4 và 7, và Câu 5 cho các Chương 9 và 10.

Các câu 6 và 7 thuộc N10, cho các Chương 1 và 8. Câu 8 thuộc A2, cho các Chương 3 và 4. Các câu 9 đến 11 thuộc N9, và Phần IV cần chúng. Các câu 12 đến 14 thuộc P4, và Câu 15 thuộc P3. Câu 12 cần cho các Chương 5 và 6, Câu 13 cho các Chương 1, 5 và 7, Câu 14 cho các Chương 3 và 4, và Câu 15 cho các Chương 5 và 7.

## Phương trình vi phân

1. Cho $x' = x(1 - x)(x - \frac14)$. Hãy tìm các điểm cân bằng và nói điểm nào trong số đó hút các nghiệm ở gần. Điều gì xảy ra khi $t$ lớn nếu $x(0) = 0.2$, và nếu $x(0) = 0.3$?
2. Cho $x' = x(2 - x - y)$ và $y' = y(x - 1)$. Hãy tìm điểm cân bằng với $x > 0$ và $y > 0$, và ma trận của hệ tuyến tính tại đó. Điểm cân bằng có ổn định tiệm cận không? Các nghiệm ở gần có quay quanh nó không?
3. Hãy nhân các vế phải của hệ trong Câu 2 với $1/(xy)$. Độ phân kỳ của trường mới nói gì về các quỹ đạo khép kín trong miền $x > 0$, $y > 0$?
4. Cho $x' = y$ và $y' = -x - y$, và cho $V(x, y) = x^2 + y^2$. Hãy tính đạo hàm của $V$ dọc theo một nghiệm. Nó bằng 0 tại một số điểm khác gốc tọa độ. Định lý nào vẫn cho thấy mọi nghiệm dần tới gốc tọa độ?
5. Với những số $\lambda$ nào thì $-u'' = \lambda u$ trên $[0, L]$ với $u(0) = u(L) = 0$ có một nghiệm $u \ne 0$? Giá trị nhỏ nhất của $\int_0^L (u')^2 \, dx \big/ \int_0^L u^2 \, dx$ trên mọi $u \in C^1[0, L]$ với $u(0) = u(L) = 0$ và $u \ne 0$ là bao nhiêu?

## Hệ động lực và ma trận

6. Cho $f_a(x) = ax(1 - x)$ trên $[0, 1]$. Với $a = 2.5$, hãy tìm các điểm bất động và nói điểm nào trong số đó hút. Điều gì xảy ra với điểm bất động $1 - 1/a$ khi $a$ tăng qua 3?
7. Cho $x' = \mu x - y - x(x^2 + y^2)$ và $y' = x + \mu y - y(x^2 + y^2)$. Hãy viết hệ trong tọa độ cực. Với những $\mu$ nào có một quỹ đạo khép kín, và nó có hút không? Sự thay đổi tại $\mu = 0$ có tên là gì?
8. Cho $A$ là ma trận với các hàng $(1, 2)$ và $(1, 0)$. Hãy tìm các trị riêng của nó, và tìm các vectơ dương $w$ và $v$ với $Aw = 2w$ và $v^{\mathsf T}A = 2v^{\mathsf T}$. Giới hạn của $2^{-t}A^t x$ với một vectơ $x = (x_1, x_2)$ là gì, khi số nguyên $t$ tăng ra vô cùng?

## Phương trình đạo hàm riêng

9. Cho $D > 0$. Hàm $e^{-x^2/(4D)}$ là điểm xuất phát của một nghiệm của $u_t = Du_{xx}$ trên $\mathbb{R}$. Hãy tìm nghiệm này. Rồi tìm một nghiệm của $u_t = Du_{xx} + ru$ với cùng điểm xuất phát.
10. Cho $u$ và $v$ liên tục trên $[0, 1] \times [0, T]$. Cả hai thỏa mãn $u_t = u_{xx}$ với $0 < x < 1$ và $0 < t \le T$, và cả hai bằng 0 tại $x = 0$ và tại $x = 1$. Tại $t = 0$, chúng khác nhau nhiều nhất $\delta$. Về sau chúng có thể cách nhau bao xa? Nguyên lý nào cho câu trả lời?
11. Hãy viết một công thức với nhân nhiệt cho nghiệm của $u_t = u_{xx} + f(x, t)$ trên $\mathbb{R}$ với $u(x, 0) = 0$. Hãy kiểm tra nó với $f = 1$.

## Quá trình ngẫu nhiên

12. Trong một quá trình phân nhánh, một cá thể có 0, 1 hoặc 2 con với các xác suất $\frac14$, $\frac14$ và $\frac12$. Hãy tìm số con trung bình. Hãy tìm xác suất để dòng của một cá thể bị tuyệt chủng.
13. Hai đồng hồ reo sau các thời gian độc lập có phân phối mũ với các cường độ $a$ và $b$. Hãy tìm phân phối của thời điểm reo đầu tiên, và xác suất để đồng hồ thứ nhất reo trước. Một quần thể gồm $n$ cá thể tăng lên $n + 1$ với cường độ $\lambda n$. Cỡ trung bình của nó tại thời điểm $t$ là bao nhiêu, nếu nó bắt đầu với một cá thể?
14. Một bóng đèn được thay khi nó hỏng. Các tuổi thọ độc lập, có phân phối đều trên $[0, 2]$, tính theo năm. Trung bình có khoảng bao nhiêu bóng đèn hỏng giữa năm thứ 100 và năm thứ 101? Với những phân phối nào của tuổi thọ thì loại câu trả lời này không còn đúng?
15. Một trò chơi công bằng thay đổi vốn của bạn thêm $+1$ hoặc $-1$. Bạn bắt đầu với 3 và dừng tại 0 hoặc tại 10. Hãy tìm xác suất để bạn dừng tại 10. Bây giờ, cho bước $+1$ có xác suất $p \ne \frac12$. Khi đó xác suất ấy là bao nhiêu?
