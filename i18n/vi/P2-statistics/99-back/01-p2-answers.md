---
title: Đáp án bài kiểm tra
source: content/P2-statistics/99-back/01-p2-answers.md
source_hash: "b745f027"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:p2-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của P1, A1, A2, N1 hay N2 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Số mặt ngửa có phân phối nhị thức với $n = 10$ và $p = \frac12$. Vậy $P(7 \text{ mặt ngửa}) = \binom{10}{7} 2^{-10} = \frac{120}{1024} \approx 0.117$. Ít nhất 9 mặt ngửa nghĩa là 9 hoặc 10 mặt ngửa, nên xác suất là $(10 + 1)/1024 = \frac{11}{1024} \approx 0.0107$. (P1, Mục 5.1.)
2. $\operatorname{Var}(X + Y) = 4 + 9 + 2(-1) = 11$. $\operatorname{Var}(2X - Y) = 4 \cdot 4 + 9 - 2 \cdot 2 \cdot (-1) = 29$. (P1, Mục 7.5.)
3. Khi biết $N$, $H$ có phân phối nhị thức với $N$ phép thử và $p = \frac12$, nên $E(H \mid N) = N/2$ và $\operatorname{Var}(H \mid N) = N/4$. Quy tắc tháp cho $E H = E N / 2 = 3.5/2 = 1.75$. Công thức phương sai có điều kiện cho $\operatorname{Var} H = E(N/4) + \operatorname{Var}(N/2) = \frac{3.5}{4} + \frac14 \cdot \frac{35}{12} = \frac{77}{48} \approx 1.60$. (P1, Mục 8.3 và 8.4.)
4. $Z = (X - 10)/2$ có phân phối chuẩn tắc. Vậy $P(X > 13) = P(Z > 1.5) = 1 - 0.9332 = 0.0668$. $P(X \le c) = \Phi((c - 10)/2) = 0.975$ cho $(c - 10)/2 = 1.96$, nên $c = 13.92$. (P1, Mục 6.3.)
5. Hàm mật độ có dạng $\frac{\lambda^\alpha}{\Gamma(\alpha)} x^{\alpha - 1} e^{-\lambda x}$ với $\alpha = 3$ và $\lambda = 2$, vì $2^3/\Gamma(3) = 8/2 = 4$. Vậy $X$ có phân phối gamma với tham số hình dạng 3 và tham số cường độ 2. Khi đó $E X = \alpha/\lambda = \frac32$ và $\operatorname{Var} X = \alpha/\lambda^2 = \frac34$. (P1, Mục 6.4.)
6. Với $X$ và $Y$ độc lập, hàm sinh mômen của $X + Y$ là tích $\exp(\lambda(e^t - 1)) \exp(\mu(e^t - 1)) = \exp((\lambda + \mu)(e^t - 1))$. Đây là hàm sinh mômen của phân phối Poisson với kỳ vọng $\lambda + \mu$. Một hàm sinh mômen hữu hạn gần 0 xác định phân phối, nên $X + Y$ có phân phối này. (P1, Mục 9.4 và 9.5.)
7. Số lần mặt sáu $S$ có kỳ vọng $600 \cdot \frac16 = 100$ và phương sai $600 \cdot \frac16 \cdot \frac56 = \frac{250}{3}$, nên độ lệch chuẩn của nó xấp xỉ 9.13. Với hiệu chỉnh liên tục, $P(S \ge 115) \approx P(Z \ge (114.5 - 100)/9.13) = P(Z \ge 1.59) = 1 - 0.9441 \approx 0.056$. (P1, Mục 11.3 và 11.7.)
8. $P(X > x) = P(-2 \ln U > x) = P(U < e^{-x/2}) = e^{-x/2}$. Vậy $X$ có phân phối mũ với kỳ vọng 2. Đây cũng là phân phối gamma với tham số hình dạng 1 và tham số tỉ lệ $\frac12$, mà Chương 2 gọi là phân phối khi bình phương với 2 bậc tự do. (P1, Mục 3.6 và 6.2.)
9. Đa thức đặc trưng là $(2 - x)^2 - 1 = (x - 1)(x - 3)$, nên các trị riêng là 3 và 1. Các vectơ riêng đơn vị là $\frac{1}{\sqrt 2}(1, 1)$ cho 3 và $\frac{1}{\sqrt 2}(1, -1)$ cho 1, và chúng trực giao. Cả hai trị riêng đều dương, nên $A$ xác định dương. (A1, Mục 12.2 và 12.4.)
10. $P^\top = (u u^\top)^\top = u u^\top = P$, và $P^2 = u (u^\top u) u^\top = P$ vì $u^\top u = 1$. $P$ là ma trận có mọi phần tử bằng $\frac13$. Vết của nó là 1 và hạng của nó là 1, vì các cột của nó bằng nhau. $I - P$ có vết $3 - 1 = 2$ và hạng 2. $Px$ thay mỗi phần tử bằng trung bình 3, nên $Px = (3, 3, 3)$ và $(I - P)x = (-2, -1, 3)$. (A1, Mục 10.4.)
11. Ở đây $n = 4$, $\sum x_i = 6$, $\sum x_i^2 = 14$, $\sum y_i = 12$ và $\sum x_i y_i = 23$. Các phương trình chuẩn là $4a + 6b = 12$ và $6a + 14b = 23$. Phương trình thứ nhất cho $a = 3 - 1.5b$, rồi phương trình thứ hai cho $5b = 5$. Vậy $b = 1$, $a = 1.5$, và đường thẳng là $y = 1.5 + x$. Các phần dư là $-0.5$, $0.5$, $0.5$ và $-0.5$, và tổng của chúng bằng 0. (A1, Mục 11.2 và 11.3.)
12. $S$ có các trị riêng 9 và 1, với các vectơ riêng đơn vị $\frac{1}{\sqrt 2}(1, 1)$ và $\frac{1}{\sqrt 2}(1, -1)$. Căn bậc hai dương giữ nguyên các vectơ riêng và lấy các căn bậc hai dương 3 và 1 của các trị riêng. Vậy $R = 3 \cdot \frac12 \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} + 1 \cdot \frac12 \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Kiểm tra: $R^2 = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$. (A2, Mục 9.6.)
13. Gradient là $(2x + y - 3, x + 2y)$. Nó bằng không khi $x = -2y$ và $-4y + y = 3$, nên điểm tới hạn duy nhất là $(2, -1)$. Ma trận Hesse là $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, xác định dương theo câu 9. Vậy $(2, -1)$ là một điểm cực tiểu, với $f(2, -1) = -3$. (N2, Mục 7.1 và 7.3.)
14. Trong tọa độ cực $dx \, dy = r \, dr \, d\theta$, nên tích phân bằng $\int_0^{2\pi} \int_0^\infty e^{-r^2/2} r \, dr \, d\theta = 2\pi \left[ -e^{-r^2/2} \right]_0^\infty = 2\pi$. Theo định lý Fubini, tích phân trên mặt phẳng bằng $\left( \int_{-\infty}^{\infty} e^{-x^2/2} \, dx \right)^2$. Vậy $\int_{-\infty}^{\infty} e^{-x^2/2} \, dx = \sqrt{2\pi}$. (N2, Mục 11.3 và 11.6.)
15. $\ell'(p) = \frac{7}{p} - \frac{13}{1 - p}$, bằng không khi $7(1 - p) = 13p$, tức là tại $p = \frac{7}{20} = 0.35$. $\ell''(p) = -\frac{7}{p^2} - \frac{13}{(1 - p)^2} < 0$ với mọi $p$, nên điểm này cho giá trị lớn nhất. Tại $p = 0.35$, $\ell''(p) = -\frac{20}{0.35 \cdot 0.65} \approx -87.9$. Chương 4 gọi hàm này là một hàm log hợp lý. (N1, Mục 8.4 và 9.4.)
