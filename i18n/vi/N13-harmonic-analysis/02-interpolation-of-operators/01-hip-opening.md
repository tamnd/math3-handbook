---
title: "Hai cận cho mọi cận ở giữa"
source: content/N13-harmonic-analysis/02-interpolation-of-operators/01-hip-opening.md
source_hash: "0a154e74"
translator: agent
reviewed_by: ""
---

Cho $(X, \mu)$ và $(Y, \nu)$ là các không gian độ đo. Một toán tử $T$ đưa các hàm đo được trên $X$ vào các hàm đo được trên $Y$.

::: definition def:hip-type (Kiểu của một toán tử) {lean="none: Mathlib has no name for operators of type p, q on a class of functions"}
Cho $D$ là một không gian tuyến tính các hàm đo được trên $X$, cho $T$ là một ánh xạ từ $D$ vào tập các hàm đo được trên $Y$, và cho $1 \le p, q \le \infty$.

1. Toán tử $T$ có kiểu $(p, q)$ nếu có một hằng số $M$ sao cho $\lVert Tf \rVert_q \le M \lVert f \rVert_p$ với mọi $f \in D \cap L^p(\mu)$. Số $M$ nhỏ nhất như vậy là chuẩn của $T$ từ $L^p$ đến $L^q$.
2. Toán tử $T$ có kiểu yếu $(p, q)$ với hằng số $M$ nếu $\lVert Tf \rVert_{q,\infty} \le M \lVert f \rVert_p$ với mọi $f \in D \cap L^p(\mu)$. Với $q = \infty$ điều này nghĩa là kiểu $(p, \infty)$, nên ta đặt $\lVert \cdot \rVert_{\infty,\infty} = \lVert \cdot \rVert_\infty$.
3. Biểu đồ kiểu của $T$ là tập các điểm $(\frac1p, \frac1q)$ trong hình vuông $[0, 1]^2$ mà với chúng $T$ có kiểu $(p, q)$.
:::

Bất đẳng thức Markov cho $\alpha \, \nu\{ |g| > \alpha \}^{1/q} \le \lVert g \rVert_q$, nên một toán tử có kiểu $(p, q)$ thì có kiểu yếu $(p, q)$ với cùng hằng số. Một cận có kiểu yếu là một [[weak-type-inequality|bất đẳng thức kiểu yếu]]. Với $0 < \theta < 1$, đoạn thẳng từ $(\frac{1}{p_0}, \frac{1}{q_0})$ đến $(\frac{1}{p_1}, \frac{1}{q_1})$ chứa điểm $(\frac{1}{p}, \frac{1}{q})$ với
$$ \frac1p = \frac{1 - \theta}{p_0} + \frac{\theta}{p_1} , \qquad \frac1q = \frac{1 - \theta}{q_0} + \frac{\theta}{q_1} . $$ {#eq:hip-theta}

Nếu $f$ thuộc $L^{p_0}(\mu)$ và thuộc $L^{p_1}(\mu)$, thì với $p$ như trong @eq:hip-theta
$$ \lVert f \rVert_p \le \lVert f \rVert_{p_0}^{1 - \theta} \lVert f \rVert_{p_1}^{\theta} , $$ {#eq:hip-log-convex}
nên $\log \lVert f \rVert_p$ là một hàm lồi của $\frac1p$. @exr:hip-log-convex yêu cầu hai chứng minh.

## Hai ví dụ

::: example ex:hip-convolution-diagram (Tích chập)
Cho $g \in L^1(\mathbb{R}^n)$ và $Tf = f * g$. Theo @prop:lsp-young-convolution, $T$ có kiểu $(p, p)$ với chuẩn không quá $\lVert g \rVert_1$, khi $1 \le p \le \infty$. Vậy biểu đồ kiểu chứa đường chéo từ $(0, 0)$ đến $(1, 1)$. Nếu $g$ còn bị chặn, thì $\lVert f * g \rVert_\infty \le \lVert g \rVert_\infty \lVert f \rVert_1$ bổ sung góc $(1, 0)$, và @cor:hip-young bổ sung tam giác giữa ba điểm này.
:::

Gọi $L^{p_0}(\mu) + L^{p_1}(\mu)$ là không gian các tổng $g + h$ với $g \in L^{p_0}(\mu)$ và $h \in L^{p_1}(\mu)$. Ví dụ thứ hai là biến đổi Fourier, được định nghĩa trên $L^1(\mathbb{R}^n) + L^2(\mathbb{R}^n)$ (N8, Mục 6.7). Biểu đồ kiểu của nó chứa $(1, 0)$ và $(\frac12, \frac12)$ với hằng số $1$. Theo N8, không điểm nào ở ngoài đường thẳng $\frac1p + \frac1q = 1$ thuộc biểu đồ. Theo các hàm chirp của @eq:plch-chirp, nhân với các hàm Gauss theo những biến khác, không điểm nào với $p > 2$ thuộc biểu đồ.

Ta có thể cắt $f \in L^{4/3}(\mathbb{R}^n)$ ở một độ cao $A > 0$ thành $g = f 1_{\{|f| > A\}}$ và $h = f - g$. Trên $\{ |f| > A \}$ ta có $|f| \le A^{-1/3} |f|^{4/3}$, và trên phần còn lại $|f|^2 \le A^{2/3} |f|^{4/3}$. Vậy
$$ \lVert \hat g \rVert_\infty \le \lVert g \rVert_1 \le A^{-1/3} \lVert f \rVert_{4/3}^{4/3} , \qquad \lVert \hat h \rVert_2^2 = \lVert h \rVert_2^2 \le A^{2/3} \lVert f \rVert_{4/3}^{4/3} . $$
Không một số $A$ riêng lẻ nào chứng tỏ được rằng $\hat f$ thuộc $L^4$. Có hai cách để đi tiếp.

- Cho $A$ phụ thuộc vào độ cao mà ở đó ta xét $\hat f$. Đây là phương pháp Marcinkiewicz (@sec:hip-marcinkiewicz). Nó không cần tính tuyến tính và cũng không cần các cận mạnh, nhưng hằng số của nó lớn hơn mức cần thiết.
- Nối $f$ với các hàm thuộc $L^1$ và thuộc $L^2$ bằng một đường $f_z$ giải tích theo $z$, và dùng nguyên lý cực đại. Đây là phương pháp Thorin (@sec:hip-riesz-thorin). Nó cần một toán tử tuyến tính và các vô hướng phức, và ở đây nó cho hằng số $1$.

::: check chk:hip-opening
1. Một toán tử có kiểu $(2, 6)$ và có kiểu $(4, 4)$. Trung điểm của đoạn thẳng ứng với $p$ và $q$ nào?
2. Hàm $f$ có $\lVert f \rVert_1 = 4$ và $\lVert f \rVert_2 = 1$. Khi đó @eq:hip-log-convex nói gì về $\lVert f \rVert_{4/3}$?
:::
