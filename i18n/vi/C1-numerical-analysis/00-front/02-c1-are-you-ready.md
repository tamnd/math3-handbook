---
title: Bạn đã sẵn sàng chưa?
source: content/C1-numerical-analysis/00-front/02-c1-are-you-ready.md
source_hash: "62514d90"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ N1 Giải tích, N2 Giải tích nhiều biến, A1 Đại số tuyến tính và A2 Đại số tuyến tính nâng cao. Bài có 15 câu hỏi. Hãy làm với bút chì và một máy tính bỏ túi, không dùng chương trình. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:c1-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1 và 2 cần từ Chương 1 trở đi. Câu 3 và 4 cần cho Chương 2, câu 5 cho Chương 6, và câu 6 cho Chương 3 và 4. Câu 7 và 8 cần cho Chương 10 đến 12. Câu 9 và 10 cần cho Chương 2, 7 và 8, câu 11 đến 13 cho Chương 7 đến 9, câu 14 cho Chương 8 và 9, và câu 15 cho Chương 5.

## Một biến

1. Viết đa thức Taylor bậc 3 của $e^x$ tại $0$, và dạng Lagrange của phần dư. Dùng phần dư để chặn $\lvert e^x - (1 + x + x^2/2 + x^3/6) \rvert$ với $0 \le x \le 1/2$.
2. Dùng định lý giá trị trung bình để chứng minh rằng $\lvert \sin a - \sin b \rvert \le \lvert a - b \rvert$ với mọi số thực $a$ và $b$.
3. Cho $g(x) = \cos x$. Chứng tỏ rằng $g$ ánh xạ khoảng $[0, 1]$ vào chính nó và rằng $\lvert g'(x) \rvert \le \sin 1 < 1$ trên đó. Khi đó định lý ánh xạ co của N1 nói gì về dãy $x_{n+1} = \cos x_n$ với $x_0 = 1$?
4. Thực hiện hai bước của phương pháp Newton cho $x^2 - 2 = 0$ từ $x_0 = 1$. Viết $x_2$ dưới dạng phân số, và so sánh nó với $\sqrt{2} \approx 1.414214$.
5. Dùng công thức hình thang với hai khoảng con để xấp xỉ $\int_0^1 x^2 \, dx$. So sánh sai số với cận $(b - a) h^2 M_2 / 12$, trong đó $M_2$ chặn $\lvert f'' \rvert$.
6. Tìm $\max_{0 \le x \le 1} \lvert x - x^2 \rvert$. Sau đó chứng tỏ rằng $x^n \to 0$ đều trên $[0, 1/2]$ nhưng không đều trên $[0, 1)$.
7. Tính hai phép lặp Picard đầu tiên $y_1$ và $y_2$ cho $y' = y$, $y(0) = 1$, bắt đầu từ $y_0(t) = 1$. Sau đó chứng tỏ rằng $f(t, y) = \sin y$ thỏa mãn một điều kiện Lipschitz theo $y$ với hằng số 1.
8. Thực hiện hai bước của phương pháp Euler với $h = 0.25$ cho $y' = -2y$, $y(0) = 1$. So sánh kết quả với giá trị đúng $y(0.5) = e^{-1}$.

## Nhiều biến và ma trận

9. Cho $A$ là ma trận có các hàng $(1, 2)$ và $(-3, 4)$. Tìm $\lVert A \rVert_1$ và $\lVert A \rVert_\infty$, các chuẩn của $A$ như một ánh xạ của $\mathbb{R}^2$ với chuẩn 1 và với chuẩn max.
10. Cho $F(x, y) = (x^2 + y^2 - 4,\ xy - 1)$. Viết ma trận Jacobi của $F$, và tính nó cùng định thức của nó tại $(2, 1)$.
11. Tìm phân tích LU của ma trận có các hàng $(2, 1, 1)$, $(4, 3, 3)$ và $(8, 7, 9)$, không đổi chỗ hàng.
12. Tìm thừa số Cholesky $L$ của ma trận có các hàng $(4, 2)$ và $(2, 5)$, sao cho $A = LL^{\mathsf{T}}$.
13. Các ma trận đối xứng $B$ có các hàng $(2, 1)$, $(1, 2)$ và $C$ có các hàng $(1, 0.999)$, $(0.999, 1)$ là xác định dương. Tìm các số điều kiện $\kappa_2$ của chúng. Với ma trận nào thì một thay đổi nhỏ trong $\mathbf{b}$ có thể gây ra một thay đổi tương đối lớn trong nghiệm của $B\mathbf{x} = \mathbf{b}$ hoặc $C\mathbf{x} = \mathbf{b}$?
14. Dùng định lý Gershgorin để chứng tỏ rằng mọi trị riêng của ma trận có các hàng $(4, 1, 0)$, $(1, 4, 1)$ và $(0, 1, 4)$ nằm trong khoảng $[2, 6]$. Vì sao điều này chứng minh rằng ma trận khả nghịch và xác định dương? Tìm bán kính phổ của ma trận có các hàng $(0, 1/2)$ và $(1/2, 0)$, và cho biết điều gì xảy ra với các lũy thừa của nó.
15. Tính biến đổi Fourier rời rạc của A2 cho vectơ $x = (1, 2, 1, 0)$ có độ dài 4, và kiểm tra rằng $\lVert X \rVert = \lVert x \rVert$.
