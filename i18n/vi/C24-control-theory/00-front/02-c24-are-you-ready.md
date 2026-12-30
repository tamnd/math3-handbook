---
title: Bạn đã sẵn sàng chưa?
source: content/C24-control-theory/00-front/02-c24-are-you-ready.md
source_hash: "637ccd72"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ N4 Phương trình vi phân thường, A2 Đại số tuyến tính nâng cao, C4 Tối ưu hóa, N6 Độ đo và P3 Lý thuyết xác suất, và từ các cuốn sách đứng sau chúng. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối sách, trong @sec:c24-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 11 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới mục của cuốn sách này cần đến nó. Câu 1 cần cho các Mục 1.4 và 2.2, Câu 2 cần cho các Mục 1.2 và 2.2, và Câu 3 cần cho các Mục 4.7 và 5.2. Câu 4 cần cho các Mục 2.8, 4.4 và 6.4, Câu 5 cần cho các Mục 2.2, 2.3 và 3.2, và Câu 6 cần cho các Mục 2.5 và 4.2. Câu 7 cần cho các Mục 3.7, 6.5 và 7.2.

Câu 8 và 9 cần cho các Mục 2.2, 2.7, 9.2 và 9.4. Câu 10 cần cho các Mục 1.2 và 1.3, Câu 11 cần cho các Mục 2.2, 3.3 và 12.3, và Câu 12 cần cho các Mục 9.3 và 9.4. Câu 13 và 14 cần cho các Mục 7.2 và 7.3, và Câu 15 cần cho Mục 12.2. Bạn có thể đọc Phần I mà không cần Câu 12 đến 15.

## Phương trình vi phân tuyến tính

1. Tính $e^{A t}$ với $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ và với $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$. Với ma trận thứ hai, mọi nghiệm của $x' = A x$ có dần tới 0 không?
2. Viết nghiệm của $x' = A x + B u(t)$ với $x(0) = x^0$ bằng phương pháp biến thiên hằng số. Sau đó giải $x' = -x + u(t)$ với $x(0) = 0$, trong đó $u = 1$ trên $[0, 1]$ và $u = 0$ khi $t > 1$.
3. Cho $x_1' = x_2$ và $x_2' = -x_1^3 - x_2$. Chỉ ra rằng $V = x_1^4 / 4 + x_2^2 / 2$ không tăng dọc theo các nghiệm. Vì sao mỗi nghiệm dần tới 0, mặc dù $V' = 0$ trên một đường thẳng và phép tuyến tính hóa tại 0 có trị riêng 0?
4. Tìm ma trận đối xứng $P$ với $A^T P + P A = -I$ cho $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$. $P$ có xác định dương không, và điều này cho bạn biết gì về $A$?

## Đại số tuyến tính

5. Cho $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$. Viết $A^3$ dưới dạng $\alpha A + \beta I$. Vì sao với mỗi vectơ $b$, các vectơ $b, A b, A^2 b, \dots$ sinh ra cùng một không gian với $b$ và $A b$?
6. Viết ma trận $C$ cỡ $3 \times 3$ có các số một ở ngay trên đường chéo và hàng cuối $(-4, -3, -2)$. Kiểm tra rằng đa thức đặc trưng của nó là $s^3 + 2 s^2 + 3 s + 4$, và $e_3$, $C e_3$ và $C^2 e_3$ tạo thành một cơ sở của $\mathbb{R}^3$.
7. Cho $S = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Tìm một ma trận trực giao $Q$ và một ma trận chéo $\Lambda$ với $S = Q \Lambda Q^T$. Giá trị nhỏ nhất của $x^T S x$ trên đường tròn đơn vị là bao nhiêu, và nó đạt được ở đâu?

## Tính lồi và tối ưu hóa

8. Cho $C$ là tam giác với các đỉnh $(0, 0)$, $(2, 0)$ và $(0, 2)$, và cho $y = (2, 2)$. Tìm điểm của $C$ gần $y$ nhất. Sau đó tìm một vectơ $a$ và một số $\beta$ sao cho $\langle a, x \rangle < \beta < \langle a, y \rangle$ với mọi $x \in C$.
9. Cực tiểu hóa $u_1^2 + u_2^2$ với điều kiện $u_1 + 2 u_2 = 5$ bằng một nhân tử Lagrange. Tổng quát hơn, cho $M$ là một ma trận cỡ $1 \times m$ với $M M^T > 0$. Vectơ $u$ nào làm cực tiểu $|u|^2$ với điều kiện $M u = d$, và giá trị nhỏ nhất là bao nhiêu?

## Giải tích

10. Với một hàm liên tục $x$ trên $[0, 1]$, đặt $(T x)(t) = 1 + \int_0^t s \, x(s) \, ds$. Chỉ ra rằng $T$ là một ánh xạ co của $C[0, 1]$ với chuẩn $\max |x|$. Hàm nào là điểm bất động của nó?
11. Trong $L^2(0, 1)$, tìm hàm $a + b t$ gần $t^2$ nhất. Vì sao sai số trực giao với $1$ và với $t$? Khoảng cách từ $t^2$ tới không gian sinh bởi $1$ và $t$ là bao nhiêu?
12. Cho $f = 1$ trên $[0, 1/2]$ và $f = 0$ trên $(1/2, 1]$. Với những $t \in (0, 1)$ nào thì $\frac{1}{2 h} \int_{t - h}^{t + h} |f(s) - f(t)| \, ds$ dần tới 0 khi $h \to 0$? Các $t$ này là các điểm Lebesgue của $f$. Giới hạn tại $t = 1/2$ là bao nhiêu?

## Xác suất

13. Cho $X_1$ và $X_2$ độc lập, có trung bình 0 và phương sai 1. Tìm ma trận hiệp phương sai của $Y = (X_1, X_1 + X_2)$ và của $Z = (X_1, 2 X_1)$. Tìm một vectơ $a \ne 0$ sao cho $a^T Z$ là hằng số.
14. Cho $X$ và $V$ là hai số ngẫu nhiên chuẩn độc lập, có trung bình 0 và phương sai 1, và cho $Y = X + V$. Tìm $E[X \mid Y]$ và sai số bình phương trung bình $E[(X - E[X \mid Y])^2]$.

## Khai triển theo các hàm sin

15. Khai triển $f(x) = x (\pi - x)$ trên $[0, \pi]$ theo các hàm $\sin k x$. Chuyển động nào của sợi dây $y_{t t} = y_{x x}$ trên $[0, \pi]$, với hai đầu cố định, bắt đầu từ trạng thái đứng yên với hình dạng $f$?
