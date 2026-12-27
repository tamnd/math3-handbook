---
title: "Bạn đã sẵn sàng chưa?"
source: content/N23-special-functions-asymptotics-approximation/00-front/02-n23-are-you-ready.md
source_hash: "11f1b96b"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này lấy từ N4 Phương trình vi phân thường, N5 Giải tích phức, N6 Độ đo, N8 Giải tích Fourier và N3 Giải tích thực. Bài có 15 câu hỏi. Hãy làm với bút chì và một máy tính bỏ túi đơn giản. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:n23-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn học tới chương cần đến mục đó trong cuốn sách này. Câu 9 cần cho hầu hết các chương. Câu 6 và 7 cần cho Chương 1, câu 8 và 14 cần cho Chương 2, và câu 13 cần cho Chương 3. Câu 8, 10, 11, 12 và 14 cần cho Chương 4, câu 2, 5 và 7 cần cho Chương 5, và câu 5, 7 và 14 cần cho Chương 6. Câu 1, 5 và 6 cần cho Chương 7, câu 4 và 11 cần cho Chương 8, và câu 1, 2, 4 và 7 cần cho Chương 9. Câu 3, 5, 7, 10 và 14 cần cho Chương 10, câu 5, 10, 11 và 12 cần cho Chương 11, và câu 15 cần cho Chương 12 và 13.

## Phương trình vi phân

1. Xét phương trình $x^2 y'' + x y' + (x^2 - \frac19) y = 0$. Điểm 0 là loại điểm nào? Tìm phương trình chỉ số và các nghiệm của nó. Phương pháp Frobenius có cho hai nghiệm độc lập ở dạng chuỗi, không có lôgarit, hay không?
2. Hai nghiệm của $y'' + \frac1x y' + y = 0$ trên $(0, \infty)$ có định thức Wronski bằng 2 tại $x = 1$. Tìm định thức Wronski của chúng với mọi $x > 0$. Cả hai nghiệm và các đạo hàm cấp một của chúng có thể cùng bị chặn khi $x$ tiến tới 0 không?
3. Giải $y' + 2y = e^{-t}$ với $y(0) = 1$ bằng biến đổi Laplace. Bước cuối dùng sự kiện nào về phép biến đổi này?
4. Cho $y$ là một nghiệm thực của $y'' + \left(1 + \frac{1}{4x^2}\right) y = 0$ trên $(0, \infty)$, khác hàm không. Chứng minh rằng $y$ có một không điểm trong mỗi khoảng $(a, a + \pi)$ với $a > 0$.

## Hàm phức

5. Tính $\int_{-\infty}^\infty \frac{\cos x}{x^2 + 1} \, dx$ bằng một thặng dư. Vì sao bạn đưa $e^{iz}$ vào tích phân, chứ không đưa $\cos z$?
6. Tính $\Gamma(\frac14) \, \Gamma(\frac34)$ mà không dùng bảng. Tìm thặng dư của $\Gamma$ tại $-2$.
7. Cho $z^{1/2} = e^{\frac12 \operatorname{Log} z}$ với $z$ ngoài $(-\infty, 0]$. Tìm các giới hạn của $z^{1/2}$ khi $z$ tiến tới $-4$ từ nửa mặt phẳng trên và từ nửa mặt phẳng dưới. Có đúng là $(zw)^{1/2} = z^{1/2} w^{1/2}$ với $z = w = e^{3\pi i/4}$ không?
8. Bạn biết gì về hàm zeta tại điểm 1, và về các không điểm của nó trên đường thẳng $\operatorname{Re} s = 1$? Từ đó suy ra điều gì về $-\frac{\zeta'(s)}{\zeta(s)} - \frac{1}{s - 1}$ ở gần các điểm của đường thẳng này?

## Tích phân Lebesgue

9. Tìm $\lim_{n \to \infty} \int_0^\infty \frac{n \sin(x/n)}{x (1 + x^2)} \, dx$, và nêu tên định lý mà bạn dùng. Cho $f_n$ bằng $n$ trên $(0, \frac1n)$ và bằng 0 ở những chỗ khác. Vì sao không áp dụng được chính định lý ấy cho $\int f_n \, dx$?
10. Cho $f$ và $g$ thuộc $L^1(\mathbb{R})$. Với những $x$ nào thì $(f * g)(x) = \int f(x - y) g(y) \, dy$ tồn tại, và chuẩn của nó trong $L^1$ lớn đến đâu? Điều gì xảy ra với $\int \lvert f(x - h) - f(x) \rvert \, dx$ khi $h$ tiến tới 0?

## Chuỗi Fourier và biến đổi Fourier

11. Cho $a > 0$. Viết biến đổi Fourier của $e^{-ax^2}$, với $\hat f(\xi) = \int f(x) e^{-2\pi i x \xi} \, dx$. Giá trị của nó tại 0 nói điều gì?
12. Cho $f(x) = \max(0, 1 - \lvert x \rvert)$. Viết $f$ thành một tích chập, và tìm $\hat f$ cùng các không điểm của nó. Tính $\int \hat f(\xi) \, d\xi$.
13. Tìm giới hạn của các trung bình của các tổng riêng của $1 - 1 + 1 - 1 + \cdots$, và tổng Abel của chuỗi này. Làm như vậy với $1 - 2 + 3 - 4 + \cdots$, nếu các giới hạn tồn tại.
14. Dùng công thức tổng Poisson để tính $\sum_{n = -\infty}^{\infty} e^{-\pi n^2/100}$ với sai số nhỏ hơn $10^{-100}$ rất nhiều. Biến đổi Fourier của một hàm thuộc $L^1(\mathbb{R})$ có dáng điệu thế nào ở vô cùng?

## Xấp xỉ tốt nhất

15. Chứng minh rằng $p(x) = \frac34 x$ là một xấp xỉ tốt nhất của $x^3$ trên $[-1, 1]$ trong các đa thức thực bậc không quá 2. Sai số lớn nhất là bao nhiêu? Hãy nhìn vào các điểm $-1, -\frac12, \frac12, 1$.
