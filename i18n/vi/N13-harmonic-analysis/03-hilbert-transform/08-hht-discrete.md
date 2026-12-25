---
title: "Biến đổi Hilbert rời rạc"
source: content/N13-harmonic-analysis/03-hilbert-transform/08-hht-discrete.md
source_hash: "79be99cc"
translator: agent
reviewed_by: ""
---

Còn lại gì của $H$ nếu ta thay đường thẳng bởi các số nguyên? Nhân $\frac{1}{x - y}$ trở thành ma trận vô hạn $\frac{1}{i - j}$, với các số $0$ trên đường chéo.

::: definition def:hht-discrete (Biến đổi Hilbert rời rạc)
Cho $1 \le p < \infty$. **Biến đổi Hilbert rời rạc** của $a \in \ell^p(\mathbb{Z})$ là dãy
$$ (H_d a)_n = \sum_{m \ne n} \frac{a_m}{n - m} \qquad (n \in \mathbb{Z}) . $$ {#eq:hht-discrete}
:::

::: lean def:hht-discrete
:::

Chuỗi hội tụ tuyệt đối theo bất đẳng thức Hölder, vì $\sum_{k \ge 1} k^{-p'} < \infty$ với $p' > 1$. Ở đây không có thừa số $\frac1\pi$, nên ta chờ đợi chuẩn $\pi$ trên $\ell^2$.

::: theorem thm:hht-discrete (Chuẩn trên các dãy) {lean="none: new; Mathlib has no discrete Hilbert transform"}
Toán tử $H_d$ bị chặn trên $\ell^2(\mathbb{Z})$ với chuẩn $\pi$, và $\lVert H_d a \rVert_2 < \pi \lVert a \rVert_2$ với mỗi $a \ne 0$. Vậy với mọi $a, b \in \ell^2(\mathbb{Z})$
$$ \Big| \sum_{n} \sum_{m \ne n} \frac{a_m \overline{b_n}}{n - m} \Big| \le \pi \lVert a \rVert_2 \lVert b \rVert_2 , $$ {#eq:hht-hilbert-inequality}
trong đó tổng bên trong được lấy trước. Các ma trận con góc $\big( \frac{1}{i - j} \big)_{1 \le i, j \le N}$ có chuẩn nhỏ hơn $\pi$, và các chuẩn này không giảm theo $N$ và tiến tới $\pi$.
:::

::: proof
Cho $h$ là hàm trên $\mathbb{T}$ với $h(x) = i \pi (1 - 2x)$ khi $0 < x < 1$. Khi đó $c_0(h) = 0$, và với $k \ne 0$ tích phân từng phần cho
$$ c_k(h) = i \pi \int_0^1 (1 - 2x) e^{-2 \pi i k x} \, dx = i \pi \cdot \frac{2}{2 \pi i k} = \frac1k . $$
Với một dãy hữu hạn $a$ đặt $f = \sum_m a_m e_m$. Khi đó $c_n(hf) = \sum_m a_m c_{n - m}(h) = (H_d a)_n$. Vậy đẳng thức Parseval cho
$$ \lVert H_d a \rVert_2^2 = \int_0^1 \pi^2 (1 - 2x)^2 |f(x)|^2 \, dx . $$ {#eq:hht-discrete-symbol}
Cả hai vế của $c_n(hf) = (H_d a)_n$ liên tục theo $a \in \ell^2$ với mỗi $n$, nên công thức đúng với mọi $a \in \ell^2(\mathbb{Z})$. Vì $|1 - 2x| < 1$ trên $(0, 1)$, vế phải nhỏ hơn $\pi^2 \lVert a \rVert_2^2$ với $a \ne 0$. Nếu $f$ bằng $\delta^{-1/2}$ trên $(0, \delta)$ và bằng $0$ ở những chỗ khác, thì $\lVert a \rVert_2 = 1$ và $\lVert H_d a \rVert_2 \ge \pi (1 - 2 \delta)$. Vậy chuẩn là $\pi$. Bất đẳng thức Cauchy-Schwarz cho @eq:hht-hilbert-inequality.

Ma trận con góc cỡ $N$ là $H_d$ trên các dãy triệt tiêu ở ngoài $\{1, \dots, N\}$, rồi đến phép chiếu lên các dãy này. Vậy chuẩn $s_N$ của nó đạt được, nên $s_N < \pi$, và $s_N \le s_{N+1}$. Với $\varepsilon > 0$ có các dãy hữu hạn $a$ và $b$ có chuẩn $1$ với $| \langle H_d a, b \rangle | > \pi - \varepsilon$, vì các dãy hữu hạn trù mật. Ta tịnh tiến cả hai vào $\{1, \dots, N\}$ với một $N$ nào đó. Toán tử $H_d$ giao hoán với các phép tịnh tiến, nên $s_N > \pi - \varepsilon$.
:::

::: example ex:hht-sections (Các ma trận con góc)
Với $N = 2$ ma trận là $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, có chuẩn $1$. Với $N = 4, 10, 40$ các chuẩn là $1.803$, $2.484$ và $2.939$. Giới hạn là $3.1416$, và @fig:hht-discrete cho thấy các chuẩn tiến tới nó rất chậm. Ma trận $\frac{1}{i + j - 1}$, $i, j \ge 1$, của @thm:bop-hilbert-inequality có cùng cận $\pi$. Các phần tử của nó dương, và cận suy ra từ độ lớn của chúng. Ở đây các dấu là cần thiết. Ma trận $\frac{1}{|i - j|}$, $i \ne j$, không bị chặn: với $a_i = N^{-1/2}$, $1 \le i \le N$, dạng $\sum a_i a_j / |i - j|$ của nó là $2 \sum_{k=1}^{N-1} \frac{N - k}{N k}$, và dạng này tiến tới $\infty$ như $2 \log N$.
:::

::: figure fig:hht-discrete {fig=n13-hht-discrete width=0.75}
Chuẩn của các ma trận con góc của $\frac{1}{i - j}$ với $N = 2, 4, 8, \dots, 256$. Thang đo của $N$ là thang lôgarit. Đường nét đứt là giới hạn $\pi$.
:::

## Các dãy trong những không gian khác

Để chuyển cận của @thm:hht-riesz sang cho dãy, ta biến một dãy thành một hàm bậc thang và so sánh hai biến đổi.

::: corollary cor:hht-discrete-lp (Các cận trên $\ell^p$) {lean="none: Mathlib has no discrete Hilbert transform"}
Cho $1 < p < \infty$ và $a \in \ell^p(\mathbb{Z})$. Khi đó $\lVert H_d a \rVert_p \le \big( \pi N_p + 2 (1 - \gamma) \big) \lVert a \rVert_p$, trong đó $\gamma = 0.5772\ldots$ là hằng số Euler.
:::

::: proof
Theo tính trù mật ta có thể lấy một dãy hữu hạn $a$. Cho $f = a_m$ trên $[m, m + 1)$ với mỗi $m \in \mathbb{Z}$, nên $\lVert f \rVert_p = \lVert a \rVert_p$. Đặt $\kappa_n = \pi \int_n^{n+1} Hf \, dx$. Theo bất đẳng thức Hölder $|\kappa_n| \le \pi \big( \int_n^{n+1} |Hf|^p \, dx \big)^{1/p}$, nên $\lVert \kappa \rVert_p \le \pi N_p \lVert a \rVert_p$. Theo công thức cho biến đổi của một khối, $\kappa_n = \sum_m a_m k(n - m)$ với
$$ k(n) = \int_n^{n+1} \log \Big| \frac{x}{x - 1} \Big| \, dx = \int_0^1 \int_0^1 \frac{dx \, dy}{n + x - y} \quad (n \ge 1) , \qquad k(0) = 0 , \quad k(-n) = -k(n) . $$
Trung bình của $n + x - y$ là $n$ và $\frac1t$ lồi, nên $k(n) \ge \frac1n$ với $n \ge 1$. Với $G(t) = t \log t$ và $G(0) = 0$ ta có $k(n) = G(n+1) - 2 G(n) + G(n-1)$. Vậy
$$ \sum_{n=1}^N \Big( k(n) - \frac1n \Big) = G(N+1) - G(N) - \sum_{n=1}^N \frac1n \longrightarrow 1 - \gamma , $$
vì $G(N+1) - G(N) - \log N \to 1$. Vậy $d(n) = k(n) - \frac1n$, với $d(0) = 0$ và $d(-n) = -d(n)$, thỏa mãn $\sum_n |d(n)| = 2 (1 - \gamma) = 0.8456$. Vì $H_d a = \kappa - d * a$, và $\lVert d * a \rVert_p \le \lVert d \rVert_1 \lVert a \rVert_p$, ta được khẳng định.
:::

Số hạng thứ hai là không cần thiết. Bañuelos và Kwaśnicki đã chứng minh rằng chuẩn của $H_d$ trên $\ell^p(\mathbb{Z})$ đúng bằng $\pi N_p$ [@banueloskwasnicki2019].

::: check chk:hht-discrete
1. Cho $a_0 = 1$ và $a_n = 0$ với $n \ne 0$. Tìm $H_d a$ và chuẩn của nó trong $\ell^2$, và so sánh với @eq:hht-discrete-symbol.
2. Có phải $H_d^2 = -\pi^2 I$ không?
3. Toán tử $H_d$ có bị chặn trên $\ell^1(\mathbb{Z})$ không?
:::
