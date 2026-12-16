---
title: Đa thức từ những lần tung đồng xu
source: content/P1-probability/10-laws-of-large-numbers/06-lln-bernstein.md
source_hash: "01d35c42"
translator: agent
reviewed_by: ""
---

Trong Chương 14 của N1, ta đã gặp đa thức Bernstein của một hàm $f$ trên $[0, 1]$ (@def:bernstein-polynomial),
$$ B_n f(x) = \sum_{k=0}^n f\!\left(\frac kn\right) \binom nk x^k (1 - x)^{n-k} , $$
và ta đã chứng minh rằng $B_n f \to f$ đều với mọi $f$ liên tục (@thm:weierstrass-approximation). Sergei Bernstein tìm ra các đa thức này năm 1912, và ông tìm ra chúng nhờ xác suất [@bernstein1912]. Chứng minh của ông chính là luật yếu số lớn, dùng cho mọi đồng xu cùng lúc. Trong mục này, ta đọc lại chứng minh của N1 bằng ngôn ngữ này.

Cố định $x \in [0, 1]$, và tung $n$ lần một đồng xu ra mặt ngửa với xác suất $x$. Cho $S_n$ là số mặt ngửa. Khi đó $S_n$ có phân phối nhị thức với các tham số $n$ và $x$ (@def:binomial), nên $\mathbb{P}(S_n = k) = \binom nk x^k (1 - x)^{n-k}$. Theo @thm:lotus,
$$ B_n f(x) = \mathbb{E}\Big[ f\Big( \frac{S_n}{n} \Big) \Big] . $$ {#eq:lln-bernstein-mean}
Vậy $B_n f(x)$ là kỳ vọng của $f$ tại tần suất mặt ngửa. Theo luật yếu, tần suất $\frac{S_n}{n}$ gần $x$ với xác suất cao. Một hàm liên tục $f$ thay đổi ít gần $x$, nên $f(\frac{S_n}{n})$ gần $f(x)$ với xác suất cao, và kỳ vọng của nó cũng vậy. Việc duy nhất cần làm là làm cho các cận không phụ thuộc vào $x$.

::: proposition prop:bernstein-polynomials (Đa thức Bernstein qua luật yếu)
Cho $f$ liên tục trên $[0, 1]$, với $|f| \le M$. Cho $\varepsilon > 0$, và cho $\delta > 0$ sao cho $|f(s) - f(t)| \le \varepsilon$ mỗi khi $|s - t| < \delta$. Khi đó với mọi $n \ge 1$ và mọi $x \in [0, 1]$,
$$ |B_n f(x) - f(x)| \le \varepsilon + \frac{M}{2n\delta^2} . $$
Vậy $B_n f \to f$ đều trên $[0, 1]$.
:::

::: proof
Một số $\delta$ như vậy tồn tại theo @thm:heine-cantor, vì $f$ liên tục trên một đoạn đóng và bị chặn (@def:uniformly-continuous). Cố định $x$, và cho $A$ là biến cố $\{|\frac{S_n}{n} - x| \ge \delta\}$. Tần suất $\frac{S_n}{n}$ có kỳ vọng $x$ và phương sai $\frac{x(1 - x)}{n} \le \frac{1}{4n}$, nên bất đẳng thức Chebyshev cho
$$ \mathbb{P}(A) \le \frac{x(1 - x)}{n\delta^2} \le \frac{1}{4n\delta^2} . $$
Cận này không phụ thuộc vào $x$. Theo @eq:lln-bernstein-mean và tính đơn điệu của kỳ vọng,
$$ |B_n f(x) - f(x)| = \Big| \mathbb{E}\Big[ f\Big(\frac{S_n}{n}\Big) - f(x) \Big] \Big| \le \mathbb{E}\Big[ \Big| f\Big(\frac{S_n}{n}\Big) - f(x) \Big| \Big] . $$
Tách kỳ vọng cuối cùng trên $A$ và trên phần bù của nó. Ngoài $A$, hàm dưới dấu tích phân không vượt quá $\varepsilon$. Trên $A$, nó không vượt quá $2M$. Vậy
$$ |B_n f(x) - f(x)| \le \varepsilon + 2M \, \mathbb{P}(A) \le \varepsilon + \frac{2M}{4n\delta^2} = \varepsilon + \frac{M}{2n\delta^2} . $$
Với một $\varepsilon$ cho trước, vế phải nhỏ hơn $2\varepsilon$ với mọi $n > \frac{M}{2\varepsilon\delta^2}$, cho mọi $x$ cùng lúc.
:::

::: lean prop:bernstein-polynomials
:::

Chứng minh này chính là chứng minh của N1, từng dòng một. Tổng thứ ba của @lem:fs-bernstein-moments là phương sai của $\frac{S_n}{n}$, và bước tách các chỉ số $k$ chính là bất đẳng thức Chebyshev. Xác suất cho ta lý do vì sao các tổng ấy hoạt động: $B_n f(x)$ là một trung bình của $f$ gần $x$, với các trọng số của một phân phối nhị thức. @fig:lln-bernstein cho thấy các đa thức và các trọng số.

::: figure fig:lln-bernstein {fig=p1-bernstein width=1}
(a) Hàm $f(x) = \sin(2\pi x)$ (màu xám) và các đa thức Bernstein của nó với $n = 5$ (chấm), $20$ (nét đứt) và $100$ (nét liền). Các sai số lớn nhất là $0.54$, $0.18$ và $0.039$, nằm giữa $x = 0.27$ và $x = 0.3$, và tại các điểm đối xứng. (b) Các trọng số $\binom nk x^k (1 - x)^{n-k}$ tại $x = 0.3$, theo $\frac kn$, với $n = 20$ (cột) và $n = 100$ (chấm). Trọng số bên ngoài $[0.2, 0.4]$ giảm từ $0.22$ xuống $0.021$.
:::

::: example ex:lln-bernstein-sine (Nhanh đến đâu với một hàm trơn)
Với $f(x) = \sin(2\pi x)$, ta có thể lấy $M = 1$, và $|f'| \le 2\pi$, nên $\delta = \frac{\varepsilon}{2\pi}$ dùng được. Khi đó cận của @prop:bernstein-polynomials là $\varepsilon + \frac{2\pi^2}{n\varepsilon^2}$. Lựa chọn tốt nhất $\varepsilon = (4\pi^2/n)^{1/3}$ cho cận $\frac32 (4\pi^2/n)^{1/3}$, cỡ $n^{-1/3}$. Với $n = 100$, nó vào khoảng $1.10$. Sai số thật với $n = 100$ là $0.039$. Cận này đúng, nhưng thô.

Một ước lượng tốt hơn dùng khai triển Taylor của $f$ tại $x$ (@thm:taylor-lagrange):
$$ f\Big(\frac{S_n}{n}\Big) = f(x) + f'(x) \Big( \frac{S_n}{n} - x \Big) + \frac12 f''(\xi) \Big( \frac{S_n}{n} - x \Big)^2 $$
với một $\xi$ nào đó nằm giữa $x$ và $\frac{S_n}{n}$. Lấy kỳ vọng. Số hạng ở giữa có kỳ vọng 0, và số hạng cuối có kỳ vọng xấp xỉ $\frac12 f''(x) \frac{x(1 - x)}{n}$. Tại $x = \frac14$, giá trị này là $\frac12 (-4\pi^2) \frac{3}{16n} \approx -\frac{3.70}{n}$. Với $n = 100$, dự đoán là $-0.037$, và giá trị tính được là $B_{100} f(\frac14) - 1 = -0.036$.
:::

Bất đẳng thức Hoeffding cải thiện số hạng đuôi. Tần suất $\frac{S_n}{n}$ là trung bình của $n$ biến độc lập với giá trị trong $[0, 1]$, nên @thm:hoeffding cho $\mathbb{P}(A) \le 2e^{-2n\delta^2}$. Cận của @prop:bernstein-polynomials trở thành $\varepsilon + 4M e^{-2n\delta^2}$. Với $\delta$ cố định, số hạng đuôi bây giờ giảm theo hàm mũ của $n$, và độ lớn của sai số chủ yếu phụ thuộc vào $\varepsilon$, tức là vào độ trơn của $f$.

::: pitfall pit:lln-bernstein-interpolate (Đa thức Bernstein không nội suy)
$B_n f$ không nội suy $f$: nói chung $B_n f(\frac kn) \ne f(\frac kn)$. Nó chỉ trùng với $f$ tại hai đầu mút, vì $S_n = 0$ khi $x = 0$ và $S_n = n$ khi $x = 1$. Ngoài ra, $B_n$ không giữ nguyên các đa thức: $B_n f \ne f$ với $f(x) = x^2$ (@ex:fs-bernstein-small). Đa thức Bernstein là một công cụ để chứng minh. Để tìm đa thức tốt nhất với một bậc cho trước, giải tích số có những phương pháp tốt hơn.
:::

::: check chk:lln-bernstein
1. Hãy dùng @eq:lln-bernstein-mean và $\operatorname{Var}(\frac{S_n}{n}) = \frac{x(1 - x)}{n}$ để tìm $B_n f$ với $f(x) = x^2$.
2. Cho $f$ liên tục và $f \ge 0$ trên $[0, 1]$. Vì sao $B_n f \ge 0$ trên $[0, 1]$?
3. Với $f(x) = |x - \frac12|$, hãy biểu diễn $B_n f(\frac12) - f(\frac12)$ theo $S_n$. Hãy dùng bất đẳng thức Jensen để chứng minh rằng nó không vượt quá $\frac{1}{2\sqrt n}$.
:::
