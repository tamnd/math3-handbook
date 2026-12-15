---
title: Lời giải
source: content/P1-probability/07-joint-distributions/solutions.md
source_hash: "a1245103"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:jd-random-vectors
1. $F_{X,Y}(3.5, 2) = \mathbb{P}(X \le 3) \, \mathbb{P}(Y \le 2) = \frac{3 \cdot 2}{36} = \frac16$. Công thức hình chữ nhật cho $\mathbb{P}(2 < X \le 4, \ 1 < Y \le 3) = \frac{4 \cdot 3 - 2 \cdot 3 - 4 \cdot 1 + 2 \cdot 1}{36} = \frac{4}{36} = \frac19$.
2. $\{X \le x, X \le y\} = \{X \le \min(x, y)\}$, nên $F_{X,Y}(x, y) = F_X(\min(x, y))$.
3. $F_X(x) = 1 - e^{-x}$ và $F_Y(y) = 1 - e^{-2y}$ với $x, y \ge 0$. Khi đó $\mathbb{P}(X \le 1, Y > 1) = F_X(1) - F(1, 1) = (1 - e^{-1}) e^{-2} \approx 0.086$.
:::

::: answer chk:jd-joint-densities
1. $\mathbb{P}(X = Y) = p(0, 0) + p(1, 1) + p(2, 2) = \frac18 + \frac28 + \frac18 = \frac12$, và $\mathbb{P}(Y - X = 1) = p(0, 1) + p(1, 2) + p(2, 3) = \frac12$.
2. $\int_0^1 \int_0^2 xy \, dy \, dx = \frac12 \cdot 2 = 1$, nên $c = 1$. Khi đó $f_X(x) = \int_0^2 xy \, dy = 2x$ trên $[0, 1]$ và $f_Y(y) = \int_0^1 xy \, dx = \frac{y}{2}$ trên $[0, 2]$.
3. Mật độ bằng 2 trên tam giác $0 < x < y < 1$. Phần có $y > 2x$ là tam giác với các đỉnh $(0, 0)$, $(0, 1)$ và $(\frac12, 1)$, có diện tích $\frac14$. Vậy $\mathbb{P}(Y > 2X) = 2 \cdot \frac14 = \frac12$.
4. $\mathbb{P}(\max(X, Y) = k) = \frac{2k - 1}{36}$, nên $\mathbb{E}[\max(X, Y)] = \frac{1 + 6 + 15 + 28 + 45 + 66}{36} = \frac{161}{36} \approx 4.47$.
:::

::: answer chk:jd-independence
1. Ô $(0, 2)$: $p(0, 2) = 0$, nhưng $\mathbb{P}(X = 0) \, \mathbb{P}(Y = 2) = \frac14 \cdot \frac38 > 0$.
2. Có: $6 e^{-2x - 3y} = 2e^{-2x} \cdot 3 e^{-3y}$, một tích của hai mật độ, chính là các mật độ biên.
3. Không. Nếu $X + Y > 1.8$ thì $X > 0.8$ và $Y > 0.8$, nên $|X - Y| < 0.2$. Vậy $\mathbb{P}(X + Y > 1.8, \ X - Y > 0.2) = 0$, nhưng cả hai biến cố đều có xác suất dương.
:::

::: answer chk:jd-sums
1. $\mathbb{P}(X + Y = s)$ lần lượt bằng $\frac19$, $\frac29$, $\frac39$, $\frac29$, $\frac19$ với $s = 0, 1, 2, 3, 4$.
2. Tổng số cuộc gọi có phân phối $\operatorname{Poisson}(3)$ theo @thm:jd-poisson-sum, nên xác suất là $e^{-3} \approx 0.050$.
3. Mật độ của tổng là $s$ trên $[0, 1]$, nên $\mathbb{P}(U_1 + U_2 \le 0.5) = \int_0^{0.5} s \, ds = \frac18$. Tam giác $u_1 + u_2 \le 0.5$ trong hình vuông đơn vị có diện tích $\frac12 \cdot 0.5^2 = \frac18$.
:::

::: answer chk:jd-covariance
1. $\operatorname{Var}(2X - Y) = 4 \cdot 4 + 9 = 25$, và $\operatorname{Cov}(X + Y, X - Y) = \operatorname{Var}(X) - \operatorname{Var}(Y) = -5$.
2. $\operatorname{Cov}(X, -3X + 5) = -3 \operatorname{Var}(X)$ và $\sigma(-3X + 5) = 3 \sigma(X)$, nên $\rho = -1$.
3. $T = 10 - H$, nên $\operatorname{Cov}(H, T) = -\operatorname{Var}(H) = -2.5$ và $\rho(H, T) = -1$.
:::

::: answer chk:jd-change-of-variables
1. $\mathbb{P}(R \le r) = \frac{\pi r^2}{\pi} = r^2$ với $0 \le r \le 1$, nên $R$ có mật độ $2r$ trên $[0, 1]$.
2. $\mathbb{P}(R > 2) = e^{-2} \approx 0.135$. Góc độc lập với $R$ và có phân phối đều, nên $\mathbb{P}(Y > 0, R \le 1) = \frac12 (1 - e^{-1/2}) \approx 0.197$.
3. Dây cung $2 |\sin(\Delta / 2)|$ dài hơn 1 khi $|\sin(\Delta/2)| > \frac12$. Góc $\Delta / 2$ có phân phối đều trên $[0, \pi)$, và điều kiện đúng trên $(\frac{\pi}{6}, \frac{5\pi}{6})$. Vậy xác suất là $\frac23$.
:::

::: answer chk:jd-bivariate-normal
1. $\operatorname{Var}(X + Y) = 1 + 1 + 2 \cdot 0.6 = 3.2$, và $X + Y \sim \mathcal{N}(0, 3.2)$. Vậy $\mathbb{P}(X + Y > 2) = 1 - \Phi(2 / \sqrt{3.2}) \approx 1 - \Phi(1.12) \approx 0.13$.
2. $\operatorname{Cov}(X, Y - aX) = \rho - a$, nên $a = \rho$. Có, theo phần 3 của @prop:jd-bivariate-normal.
3. Theo đường $y = -x$. Tỉ số các bán trục là $\sqrt{(1 - \rho)/(1 + \rho)} = \sqrt{1.3 / 0.7} \approx 1.36$.
:::

## Bài tập

::: solution exr:jd-table-marginals
1. $X$ nhận các giá trị $0, 1, 2$ với các xác suất $0.3$, $0.5$, $0.2$, và $Y$ nhận các giá trị $0, 1$ với các xác suất $0.4$, $0.6$.
2. Không: $p(0, 0) = 0.1$, nhưng $\mathbb{P}(X = 0) \, \mathbb{P}(Y = 0) = 0.12$.
3. $\mathbb{P}(X > Y) = p(1, 0) + p(2, 0) + p(2, 1) = 0.4$. Tiếp theo $\mathbb{E}[XY] = 1 \cdot 0.3 + 2 \cdot 0.1 = 0.5$, $\mathbb{E}[X] = 0.9$ và $\mathbb{E}[Y] = 0.6$, nên $\operatorname{Cov}(X, Y) = 0.5 - 0.54 = -0.04$.
:::

::: solution exr:jd-cdf-rectangle
1. $F_X(x) = F(x, 1) = \frac12 x(x + 1)$ với $0 \le x \le 1$.
2. $F(1, 1) - F(\frac12, 1) - F(1, \frac12) + F(\frac12, \frac12) = 1 - \frac38 - \frac38 + \frac18 = \frac38$.
3. $F = \frac12 (x^2 y + x y^2)$, nên $\frac{\partial F}{\partial x} = xy + \frac12 y^2$ và $\frac{\partial^2 F}{\partial x \, \partial y} = x + y$, chính là mật độ của @ex:jd-x-plus-y.
:::

::: solution exr:jd-factor-check
1. $f_X(x) = e^{-x}$ và $f_Y(y) = e^{-y}$; $f = f_X f_Y$, nên chúng độc lập.
2. $f_X(x) = \int_x^1 8xy \, dy = 4x(1 - x^2)$ và $f_Y(y) = \int_0^y 8xy \, dx = 4y^3$ trên $(0, 1)$. Tích của chúng dương khi $x > y$, nơi $f = 0$, nên chúng phụ thuộc nhau (@pit:jd-region-not-product).
3. $f_X(x) = \frac14 \int_{-1}^1 (1 + xy) \, dy = \frac12$ trên $[-1, 1]$, và $f_Y = \frac12$ cũng vậy. Tích bằng $\frac14 \ne f$, nên chúng phụ thuộc nhau.
:::

::: solution exr:jd-exponential-sum
1. $f_{X+Y}(s) = \int_0^s \lambda e^{-\lambda x} \lambda e^{-\lambda (s - x)} \, dx = \lambda^2 e^{-\lambda s} \int_0^s dx = \lambda^2 s e^{-\lambda s}$ với $s > 0$.
2. Tổng $S_n$ của $n$ biến đầu tiên độc lập với $X_{n+1}$ theo @prop:jd-functions-independent. Nếu $S_n$ có mật độ đã nêu thì $f_{S_{n+1}}(s) = \int_0^s \frac{\lambda^n x^{n-1} e^{-\lambda x}}{(n-1)!} \lambda e^{-\lambda (s - x)} dx = \frac{\lambda^{n+1} e^{-\lambda s}}{(n-1)!} \cdot \frac{s^n}{n}$, đây là công thức cho $n + 1$.
3. Với $\lambda = 1$, $\mathbb{P}(X + Y > 3) = \int_3^\infty s e^{-s} \, ds = (1 + 3) e^{-3} \approx 0.199$.
:::

::: solution exr:jd-indicator-covariance
1. Mọi thứ tự của các quả bóng đều đồng khả năng, nên quả bóng ở lần rút thứ $i$ là mỗi quả bóng với xác suất $\frac1N$. Cặp bóng ở các lần rút thứ $i$ và thứ $j$ là mỗi cặp có thứ tự với xác suất $\frac{1}{N(N-1)}$. Hãy đếm các quả bóng đỏ và các cặp có thứ tự gồm hai bóng đỏ.
2. $\operatorname{Cov}(I_i, I_j) = \frac{K(K-1)}{N(N-1)} - \frac{K^2}{N^2} = -\frac{p(1 - p)}{N - 1}$. Một quả bóng đỏ ở lần rút thứ $i$ để lại ít bóng đỏ hơn cho lần rút thứ $j$.
3. $\operatorname{Var}\big( \sum_i I_i \big) = np(1-p) - n(n-1) \frac{p(1-p)}{N-1} = np(1 - p) \frac{N - n}{N - 1}$.
:::

::: solution exr:jd-min-max
1. $\mathbb{E}[m] = \int_0^1 x \cdot 2(1 - x) \, dx = \frac13$ và $\mathbb{E}[M] = \int_0^1 y \cdot 2y \, dy = \frac23$.
2. $\{m, M\} = \{U, V\}$, nên $mM = UV$ và $\mathbb{E}[mM] = \mathbb{E}[U] \, \mathbb{E}[V] = \frac14$. Vậy $\operatorname{Cov}(m, M) = \frac14 - \frac29 = \frac{1}{36}$.
3. $\mathbb{E}[m^2] = \int_0^1 x^2 \cdot 2(1 - x) \, dx = \frac16$, nên $\operatorname{Var}(m) = \frac16 - \frac19 = \frac{1}{18}$. Tương tự $\operatorname{Var}(M) = \frac12 - \frac49 = \frac{1}{18}$. Vậy $\rho(m, M) = \frac{1/36}{1/18} = \frac12$.
:::

::: solution exr:jd-binomial-sum
1. Với $q = 1 - p$, $\mathbb{P}(X + Y = j) = \sum_k \binom{m}{k} p^k q^{m-k} \binom{n}{j-k} p^{j-k} q^{n-j+k} = p^j q^{m+n-j} \sum_k \binom{m}{k} \binom{n}{j-k} = \binom{m+n}{j} p^j q^{m+n-j}$.
2. Một nhóm $j$ người có $k$ phụ nữ và $j - k$ nam giới với một giá trị $k$ nào đó, và có $\binom{m}{k} \binom{n}{j-k}$ nhóm như vậy.
3. Cho $X$ đếm số lần thành công trong $m$ phép thử đầu của $m + n$ phép thử độc lập và $Y$ đếm trong $n$ phép thử cuối. Chúng độc lập theo @prop:jd-functions-independent, và $X + Y$ đếm tất cả các lần thành công.
:::

::: solution exr:jd-lean-covariance
```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} {X Y : Ω → ℝ}
    (h : IndepFun X Y μ) (hX : MemLp X 2 μ) (hY : MemLp Y 2 μ) :
    cov[X, Y; μ] = 0 := by
  exact h.covariance_eq_zero hX hY
```

`MemLp X 2 μ` nói rằng $X$ đo được, sai khác một tập có độ đo không, và $\mathbb{E}[X^2] < \infty$: đó là mômen bậc hai hữu hạn của @prop:jd-covariance-rules.
:::

::: solution exr:jd-bertrand-sim
1. Với hạt giống $(2026, 7)$, phép kiểm thử của gói in ra bảng của @sec:jd-change-of-variables.
2. Một hàm mô hình lấy một điểm trong hình tròn bằng phương pháp loại bỏ, như trong mô hình trung điểm, và một góc $\varphi$ có phân phối đều trong $[0, \pi)$. Khoảng cách từ dây cung đến tâm là $|x \sin \varphi - y \cos \varphi|$. Với $10^6$ dây cung và hạt giống $(2026, 11)$, tần suất dây cung dài là $0.6081$.
3. Dây cung dài khi $R |\sin \Phi| < \frac12$. Với $R \le \frac12$, điều này luôn đúng. Với $R = r > \frac12$, nó có xác suất $\frac{2}{\pi} \arcsin \frac{1}{2r}$. Với mật độ $2r$ của $R$ và một phép tích phân từng phần,
$$ \frac14 + \int_{1/2}^1 2r \cdot \frac{2}{\pi} \arcsin \frac{1}{2r} \, dr = \frac13 + \frac{\sqrt3}{2\pi} \approx 0.6090 . $$
Kết quả mô phỏng nằm trong phạm vi 2 độ lệch chuẩn, mỗi độ lệch chuẩn bằng $0.0005$, quanh giá trị này. Mỗi mô hình mới cho một câu trả lời mới.
:::

::: hint exr:jd-convolution-general
1. $\mathbb{P}(S \le t) = \int_{-\infty}^{\infty} \int_{-\infty}^{t - x} f(x, y) \, dy \, dx$. Đặt $y = s - x$ trong tích phân bên trong và đổi thứ tự.
2. Với $s \le 1$, hàm dưới dấu tích phân $f(x, s - x) = s$ khác 0 khi $0 \le x \le s$; với $s \ge 1$, khi $s - 1 \le x \le 1$.
3. $\mathbb{E}[S] = \frac76$, và cũng bằng $\mathbb{E}[X] + \mathbb{E}[Y] = 2 \cdot \frac{7}{12}$.
:::

::: hint exr:jd-uncorrelated-dependent
1. $\mathbb{E}[XY] = \frac12 \mathbb{E}[\sin 2\Theta] = 0$, nhưng $X^2 + Y^2 = 1$.
2. Nếu $X = a + bI$ và $Y = c + dJ$ với các biến chỉ thị $I$, $J$ thì $\operatorname{Cov}(I, J) = 0$ cho $\mathbb{P}(I = 1, J = 1) = \mathbb{P}(I = 1) \, \mathbb{P}(J = 1)$. Ba ô còn lại suy ra bằng phép trừ.
3. Lấy $(X, Y)$ có phân phối đều trên bốn điểm $(\pm 1, 0)$ và $(0, \pm 1)$.
:::

::: hint exr:jd-ratio-cauchy
1. $X = R \cos \Theta$ và $Y = R \sin \Theta$.
2. Hàm tang có chu kỳ $\pi$, nên $\tan \Theta$ có phân phối của $\tan$ của một góc có phân phối đều trong $(-\frac{\pi}{2}, \frac{\pi}{2})$. Khi đó $\mathbb{P}(\tan \Theta \le t) = \frac12 + \frac{1}{\pi} \arctan t$.
3. $X$ thường gần 0, nên tỉ số thường lớn.
:::

::: hint exr:jd-ellipse-probability
1. Phần 3 của @prop:jd-bivariate-normal cho $(X, W)$ phân phối của $(Z_1, Z_2)$.
2. Dùng @eq:jd-complete-square.
3. Miền là $X^2 + W^2 \le c$; dùng @ex:jd-polar-normal.
4. $c = -2 \log(1 - q)$ với xác suất $q$: $0.58$, $1.39$, $2.77$ và $5.99$.
:::

::: hint exr:jd-bertrand
1. Với $\ell \in [0, 2]$: trong mô hình hai đầu mút $\mathbb{P}(L \le \ell) = \frac{2}{\pi} \arcsin \frac{\ell}{2}$; trong mô hình bán kính $1 - \sqrt{1 - \ell^2/4}$; trong mô hình trung điểm $\ell^2 / 4$. Tại $\ell = \sqrt 3$, các công thức này bằng $\frac23$, $\frac12$ và $\frac34$, và xác suất của một dây cung dài là $1 - \frac23 = \frac13$, $1 - \frac12 = \frac12$ và $1 - \frac34 = \frac14$.
2. Jaynes đòi hỏi câu trả lời không thay đổi khi đường tròn được quay, co giãn hoặc dịch chuyển một chút so với các cọng rơm. Chỉ mô hình bán kính, với câu trả lời $\frac12$, thỏa mãn điều này, và thí nghiệm với cọng rơm của ông phù hợp với nó [@jaynes1973].
3. Đếm các dây cung dài, và so sánh tỉ lệ với $\frac13$, $\frac12$ và $\frac14$ bằng độ lệch chuẩn $\sqrt{p(1-p)/n}$.
:::
