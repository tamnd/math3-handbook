---
title: "Lời giải"
source: content/N6-measure/12-riesz-representation/solutions.md
source_hash: "c192f1db"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rmk-radon
1. $\mu((0, 1]) = 1$, từ điểm $1$. Tập mở $U = (0, 2)$ chứa $(0, 1]$ và có $\mu(U) = 1$.
2. Mỗi tập là hợp của các tập con hữu hạn của nó, là các tập compact, và độ đo của các tập con hữu hạn của một tập vô hạn không bị chặn.
3. Ở bước $\mu(U \setminus E) = \mu(U) - \mu(E)$. Nếu $\mu(E) = \infty$, hiệu này không có nghĩa.
:::

::: answer chk:rmk-cc
1. Không. Nó không bao giờ bằng $0$, nên giá của nó là $\mathbb{R}$, không compact.
2. Cho $f$ bằng $1$ trên $[0, 1]$, bằng $0$ ở ngoài $(-\frac12, \frac32)$ và tuyến tính ở giữa. Giá của nó là $[-\frac12, \frac32]$.
3. $K \subseteq \{f = 1\} \subseteq \operatorname{supp} f$, và $\operatorname{supp} f \subseteq U$ theo định nghĩa của $f \prec U$.
:::

::: answer chk:rmk-functionals
1. Không. Một hàm $f \ge 0$ trong $C_c(\mathbb{R})$ với $f(0) = 0$ và $f(1) = 1$ cho $\Lambda f = -1$.
2. $\Lambda 1 = \int_0^1 2x \, dx + \frac12 = \frac32$ và $\Lambda g = \int_0^1 2x^2 \, dx + \frac14 = \frac{11}{12}$.
3. Cho $\varphi$ bằng $1$ trên $[0, 2]$, bằng $0$ ở ngoài $(-\frac12, \frac52)$ và tuyến tính ở giữa. Khi đó $\Lambda \varphi = \varphi(0) + \varphi(1) + \varphi(2) = 3$, nên $|\Lambda f| \le 3 \lVert f \rVert_X$ khi $\operatorname{supp} f \subseteq [0, 2]$.
:::

::: answer chk:rmk-theorem
1. $\mu((-1, 1)) = 1$: có một hàm $f \prec (-1, 1)$ với $f(0) = 1$. $\mu((0, 1)) = 0$: mỗi $f \prec (0, 1)$ có $f(0) = 0$. Vậy $\mu = \delta_0$ trên các tập này.
2. Cả hai đều không vượt quá $1$, và tại mỗi điểm một trong hai bằng $0$, vì $\operatorname{supp} g \subseteq U \setminus \operatorname{supp} f$.
3. $K_0 = [-1, 1]$, $K_1 = [-\frac12, \frac12]$ và $K_2 = \{0\}$, với các độ đo $2$, $1$, $0$. Các cận là $\frac12 (1 + 0) = \frac12$ và $\frac12 (2 + 1) = \frac32$, và $\Lambda f = 1$ nằm giữa chúng.
:::

::: answer chk:rmk-regularity
1. $U$ là hợp của các tập $[\frac1k, 1 - \frac1k]$ với $k \ge 3$.
2. Nó cho tập compact $[0, 1]$ độ đo $\infty$.
3. $\lVert \mathbf{1}_{U \setminus K} \rVert_\infty = 1$ mỗi khi $\mu(U \setminus K) > 0$, nên cận không trở nên nhỏ.
:::

::: answer chk:rmk-dual
1. $\{|f| \ge \varepsilon\}$ là một khoảng đóng bị chặn hoặc rỗng, nên $f \in C_0(\mathbb{R})$. Hàm $\sin x$ thì không: $\{|\sin x| \ge \frac12\}$ không bị chặn.
2. $\mu = 2 \delta_0$ và $\lVert \Lambda \rVert = \mu(\mathbb{R}) = 2$.
3. $\delta_0$, vì $\frac12 (f(-1/n) + f(1/n)) \to f(0)$ với mọi hàm liên tục $f$.
:::

::: answer chk:rmk-haar
1. $\int_1^e dx/x = 1$, và $3E = [3, 3e]$ cũng có $\int_3^{3e} dx/x = 1$.
2. Có. Nó là một độ đo Radon (@ex:rmk-radon-examples), và $\#(k + E) = \#E$.
3. $\mu(E) = \int_E dx/|x|$ trên $\mathbb{R} \setminus \{0\}$.
:::

## Bài tập

::: solution exr:rmk-which-radon
Mọi tập mở của $\mathbb{R}$ là $\sigma$-compact, nên theo @thm:rmk-regular một độ đo Borel là một độ đo Radon khi và chỉ khi nó hữu hạn trên các tập compact. (a) Có: $\delta_0(K) + m(K) \le 1 + m(K) < \infty$. (b) Có: một tập compact chứa hữu hạn số nguyên. (c) Không: $\mu([-1, 1]) = 2 \int_0^1 x^{-2} \, dx = \infty$.
:::

::: solution exr:rmk-urysohn-explicit
Hàm bằng $0$ với $x \le -\frac12$ và với $x \ge 2$, và bằng $1$ trên $[0, 1]$. Với $-\frac12 \le x \le 0$, $d(x, \mathbb{R} \setminus V) = x + \frac12$ và $d(x, K) = -x$, nên $f(x) = 2x + 1$. Với $1 \le x \le 2$, $d(x, \mathbb{R} \setminus V) = 2 - x$ và $d(x, K) = x - 1$, nên $f(x) = 2 - x$. Vậy $0 \le f \le 1$, $f = 1$ trên $K$, và $\operatorname{supp} f = [-\frac12, 2]$ compact và nằm trong $(-1, 3)$.
:::

::: solution exr:rmk-not-positive
(a) Dương. (b) Không dương: một hàm $f \ge 0$ có giá trong $(-1, 0)$ và $f \ne 0$ cho một giá trị âm. (c) Không dương: $f(x) = \max(0, 1 - |x|/r)$ cho $r - 1 < 0$ với $r < 1$.
:::

::: solution exr:rmk-sum-measure
Cho $\nu = \mu_1 + c \mu_2$. Nó hữu hạn trên các tập compact, và $\int f \, d\nu = \int f \, d\mu_1 + c \int f \, d\mu_2$, trước hết với các hàm đơn giản, rồi theo định lý hội tụ đơn điệu với $f \ge 0$, rồi với $f \in C_c(X)$ theo tính tuyến tính. Vậy $\nu$ biểu diễn $\Lambda_1 + c \Lambda_2$. Nó chính quy ngoài trên $E$: nếu $\nu(E) < \infty$ và $c > 0$, lấy các tập mở $U_i \supseteq E$ với $\mu_i(U_i) < \mu_i(E) + \varepsilon$, và $U = U_1 \cap U_2$. Khi đó $\nu(U) < \nu(E) + (1 + c) \varepsilon$. Nó chính quy trong trên một tập mở $U$: các tập compact $K_i \subseteq U$ với $\mu_i(K_i)$ gần $\mu_i(U)$, hoặc lớn nếu $\mu_i(U) = \infty$, cho tập compact $K_1 \cup K_2$. Vậy $\nu$ là một độ đo Radon, và nó là độ đo của $\Lambda_1 + c \Lambda_2$ theo tính duy nhất trong @thm:rmk-riesz.
:::

::: solution exr:rmk-compact-space
Mọi tập con đóng của $X$ là compact, nên $C_c(X)$ chứa mọi hàm liên tục, trong đó có $1$. Từ $-\lVert f \rVert_X \le f \le \lVert f \rVert_X$ ta có $|\Lambda f| \le \lVert f \rVert_X \Lambda 1$, với dấu bằng khi $f = 1$. Vậy $\lVert \Lambda \rVert = \Lambda 1$. Cuối cùng $\mu(X) = \int 1 \, d\mu = \Lambda 1$.
:::

::: solution exr:rmk-haar-positive-reals
Cho $f = 0$ ở ngoài $[a, b] \subseteq (0, \infty)$. Phép đổi biến $x = e^t$, $dx/x = dt$, của tích phân Riemann cho
$$ \int_0^\infty f(cx) \, \frac{dx}{x} = \int_{\mathbb{R}} f(c e^t) \, dt = \int_{\mathbb{R}} f(e^{t + \log c}) \, dt = \int_{\mathbb{R}} f(e^u) \, du = \int_0^\infty f(x) \, \frac{dx}{x} , $$
với $u = t + \log c$. Độ đo Lebesgue không bất biến: $m([1, 2]) = 1$, nhưng $m(2 \cdot [1, 2]) = m([2, 4]) = 2$.
:::

::: solution exr:rmk-weak-riemann
Cho $f$ Lipschitz với hằng số $L$. Với $\nu_n$, mỗi ô cho nhiều nhất $\int_{(k-1)/n}^{k/n} L (x - \frac{k-1}{n}) \, dx = \frac{L}{2n^2}$, nên sai số nhiều nhất là $\frac{L}{2n}$. Với $\rho_n$, khoảng cách tới trung điểm cho $\frac{L}{4n^2}$ mỗi ô và $\frac{L}{4n}$ tổng cộng. Các giới hạn yếu suy ra như trong chứng minh của @prop:rmk-riemann-sums. Với $f(x) = x^2$,
$$ \int f \, d\nu_n = \frac{(n - 1)(2n - 1)}{6 n^2} = \frac13 - \frac1{2n} + \frac1{6n^2} , \qquad \int f \, d\rho_n = \frac1{n^3} \sum_{k=1}^{n} \Big( k - \frac12 \Big)^2 = \frac13 - \frac1{12 n^2} . $$
Các sai số là $\frac1{2n} - \frac1{6n^2}$ và $\frac1{12 n^2}$.
:::

::: solution exr:rmk-dirac-limit
Với một hàm liên tục bị chặn $f$, $\int f \, d\delta_{1/n} = f(1/n) \to f(0)$. Nếu $f \in C_c(\mathbb{R})$, thì $f(n) = 0$ với $n$ lớn. Giả sử $\delta_n$ hội tụ yếu tới một độ đo Radon hữu hạn $\mu$. Khi đó $\int f \, d\mu = 0$ với mọi $f \in C_c(\mathbb{R})$, nên $\mu = 0$ theo tính duy nhất trong @thm:rmk-riesz. Nhưng $f = 1$ cho $\mu(\mathbb{R}) = \lim_n 1 = 1$.
:::

::: solution exr:rmk-cc-dense-l1
Vì $m(\mathbb{Q}) = 0$, ta có $f = 0$ hầu khắp nơi theo $m$, nhưng với $\delta_0$ thì giá trị $f(0) = 1$ được tính. Cho $g(x) = \max(0, 1 - |x|/r)$. Khi đó $\int |f - g| \, d\mu = |1 - g(0)| + \int |f - g| \, dm = 0 + \int g \, dm = r$. Lấy $r < \varepsilon$.
:::

::: solution exr:rmk-cc-not-dense-linf
Giả sử $d = \lVert \mathbf{1}_{[0, \infty)} - g \rVert_\infty < \frac12$. Tập $A$ các $x > 0$ với $|1 - g(x)| \le d$ đóng trong $(0, \infty)$, vì $g$ liên tục, và phần bù của nó trong $(0, \infty)$ là một tập có độ đo không, nên $A$ trù mật. Vậy $A = (0, \infty)$, và $|1 - g(0)| \le d$ theo tính liên tục. Tương tự $|g(0)| \le d$. Khi đó $1 \le |1 - g(0)| + |g(0)| \le 2d < 1$, vô lý. Nói riêng điều này đúng với mỗi $g \in C_c(\mathbb{R})$.
:::

::: solution exr:rmk-dual-signed
$\nu = \delta_0 - \delta_1$, với $\nu^+ = \delta_0$ và $\nu^- = \delta_1$, nên $|\nu| = \delta_0 + \delta_1$ và $|\nu|(\mathbb{R}) = 2$. $|\nu|$ này là một độ đo Radon theo @thm:rmk-regular. Vì $|\Lambda f| \le 2 \lVert f \rVert_X$, $\lVert \Lambda \rVert \le 2$. Hàm $f(x) = \max(0, 1 - 2|x|) - \max(0, 1 - 2|x - 1|)$ có $\lVert f \rVert_X = 1$ và $\Lambda f = 2$. Vậy $\lVert \Lambda \rVert = 2 = |\nu|(\mathbb{R})$.
:::

::: solution exr:rmk-support
Một điểm $x$ không thuộc $S$ khi và chỉ khi có một tập mở $U \ni x$ với $\mu(U) = 0$. Vậy $X \setminus S$ là hợp $W$ của các tập mở có độ đo $0$, và nó mở. Một tập compact $K \subseteq W$ được phủ bởi hữu hạn tập mở có độ đo $0$, nên $\mu(K) = 0$. Tính chính quy trong trên $W$ cho $\mu(W) = 0$. Với $m$ trên $\mathbb{R}$, mọi tập mở khác rỗng có độ đo dương, nên $S = \mathbb{R}$. Với $\delta_x$, $S = \{x\}$. Với $\mu_n$ trên $[0, 1]$, $S = \{\frac1n, \frac2n, \dots, 1\}$.
:::

::: solution exr:rmk-lusin
Bước 1. Cho $0 \le f < 1$, với $f = 0$ ở ngoài một tập compact $C$. Cho $s_0 = 0$ và $s_k = \lfloor 2^k f \rfloor / 2^k$. Khi đó $s_k - s_{k-1}$ chỉ nhận các giá trị $0$ và $2^{-k}$, nên nó là $2^{-k} \mathbf{1}_{T_k}$ với một tập Borel $T_k \subseteq C$, và $f = \sum_k 2^{-k} \mathbf{1}_{T_k}$, vì $0 \le f - s_k < 2^{-k}$. Theo @thm:rmk-urysohn-lch có một tập mở $V \supseteq C$ có bao đóng compact. @prop:rmk-inner-finite và tính chính quy ngoài cho các tập compact $C_k$ và các tập mở $V_k$ với $C_k \subseteq T_k \subseteq V_k \subseteq V$ và $\mu(V_k \setminus C_k) < 2^{-k} \varepsilon$. Lấy $h_k$ với $C_k \prec h_k \prec V_k$, và cho $g = \sum_k 2^{-k} h_k$. Chuỗi hội tụ đều, nên $g$ liên tục, và $g = 0$ ở ngoài $V$, nên $g \in C_c(X)$. Ở ngoài $V_k \setminus C_k$ ta có $h_k = \mathbf{1}_{T_k}$. Vậy $g = f$ ở ngoài $\bigcup_k (V_k \setminus C_k)$, một tập có độ đo nhỏ hơn $\varepsilon$.

Bước 2. Cho $f = 0$ ở ngoài $A$ với $\mu(A) < \infty$. Các tập $A \cap \{|f| > M\}$ giảm về $\varnothing$ khi $M \to \infty$, nên một trong chúng có độ đo nhỏ hơn $\varepsilon/3$. Theo @prop:rmk-inner-finite có một tập compact $C \subseteq A$ với $\mu(A \setminus C) < \varepsilon/3$. Cho $f_1 = f \mathbf{1}_{C \cap \{|f| \le M\}}$, hàm này bằng $f$ ở ngoài một tập có độ đo nhỏ hơn $2 \varepsilon/3$. Áp dụng bước 1 với $\varepsilon/6$ cho $f_1^+/(2M)$ và $f_1^-/(2M)$, các hàm nhận giá trị trong $[0, \frac12]$. Điều này cho $g^+$ và $g^-$, và $g = 2M (g^+ - g^-)$ bằng $f_1$ ở ngoài một tập có độ đo nhỏ hơn $\varepsilon/3$.
:::

::: solution exr:rmk-weak-cdf
Cố định $x$ và $h > 0$. Cho $g$ bằng $1$ trên $(-\infty, x]$, bằng $0$ trên $[x + h, \infty)$ và tuyến tính ở giữa, và cho $G(y) = g(y + h)$. Cả hai đều liên tục và bị chặn, và $G \le \mathbf{1}_{(-\infty, x]} \le g$. Vậy
$$ \begin{aligned} F(x - h) &\le \int G \, d\mu = \lim_n \int G \, d\mu_n \le \liminf_n F_n(x) \\ &\le \limsup_n F_n(x) \le \lim_n \int g \, d\mu_n = \int g \, d\mu \le F(x + h) . \end{aligned} $$
Cho $h \to 0$. Nếu $F$ liên tục tại $x$, cả hai đầu đều dần tới $F(x)$.
:::

::: solution exr:rmk-riesz1909
Với $a < t < b$ các hàm dốc $h_{t, n}$ của @eq:bv-riesz-ramp giảm về $\mathbf{1}_{[a, t]}$ khi $n \to \infty$, và $0 \le h_{t, n} \le 1$, trong đó hàm hằng bằng một khả tích vì $\mu([a, b]) < \infty$. Theo định lý hội tụ bị trội, $\alpha(t) = \lim_n \Lambda h_{t, n} = \lim_n \int h_{t, n} \, d\mu = \mu([a, t])$. Ngoài ra $\alpha(b) = \Lambda 1 = \mu([a, b])$. Vì $\alpha(a) = 0$, một khối lượng điểm tại $a$ hiện ra như một bước nhảy của $\alpha$ tại $a$ từ bên phải: $\lim_{t \downarrow a} \alpha(t) = \mu(\{a\})$, theo @thm:salg-continuity.
:::

::: solution exr:rmk-haar1933
Giả sử $k$ bản tịnh tiến của $V_N$ phủ $[0, a]$. Hợp của chúng là một tập mở chứa $[0, a]$, nên nó chứa $[-\eta, a + \eta]$ với một $\eta > 0$ nào đó, và $k/N \ge a + 2\eta > a$. Vậy $k \ge \lfloor aN \rfloor + 1$. Ngược lại, cho $k = \lfloor aN \rfloor + 1$, nên $k/N > a$. Với $\eta > 0$ nhỏ, các bản tịnh tiến theo $-\eta + j (\frac1N - \eta)$, $j = 0, \dots, k - 1$, chồng lên nhau và phủ $(-\eta, k/N - k \eta)$, khoảng này chứa $[0, a]$. Cho $K$ là hợp của các khoảng đóng rời nhau $[a_i, b_i]$, $i = 1, \dots, q$. Khi $1/N$ nhỏ hơn mọi khe hở giữa chúng, một bản tịnh tiến của $V_N$ gặp nhiều nhất một trong chúng. Vậy $(K : V_N) = \sum_i (\lfloor (b_i - a_i) N \rfloor + 1)$, và
$$ \frac{(K : V_N)}{([0, 1] : V_N)} = \frac{\sum_i (\lfloor (b_i - a_i) N \rfloor + 1)}{N + 1} \to \sum_i (b_i - a_i) = m(K) . $$
:::

::: solution exr:rmk-compute
Chương trình Go cho các cận $0.375$ và $2.875$ với $k = 2$, và $1.49890137$ và $2.50036621$ với $k = 12$. Chúng là $\frac32 (1 - 3h)$ và $\frac32 (1 + h) + 1$. Các hàm lều đối xứng qua $\frac32$, nên $\int x \, t_h(x) \, dx = \frac32 \int t_h \, dx$, và $t_h(1) = 0$ trong khi $T_h(1) = 1$. Các giới hạn là $\mu((1, 2)) = \int_1^2 x \, dx = \frac32$ và $\mu([1, 2]) = \frac32 + 1 = \frac52$. Khối lượng điểm tại $1$ nằm trong $[1, 2]$ nhưng không nằm trong $(1, 2)$. Với $\Lambda f = f(1)$ các cận là $0$ và $1$ với mọi $h$: độ đo là $\delta_1$.
:::

::: solution exr:rmk-lean
Một độ đo Dirac là hữu hạn, nên nó hữu hạn trên các tập compact.

```lean
import Mathlib.MeasureTheory.Integral.RieszMarkovKakutani.Real

open MeasureTheory

#check @RealRMK.rieszMeasure
#check @RealRMK.integral_rieszMeasure

example {X : Type*} [TopologicalSpace X] [MeasurableSpace X] (x : X) :
    IsFiniteMeasureOnCompacts (Measure.dirac x) :=
  ⟨fun K _ => measure_lt_top (Measure.dirac x) K⟩
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
