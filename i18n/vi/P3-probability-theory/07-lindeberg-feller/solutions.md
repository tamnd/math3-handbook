---
title: Lời giải
source: content/P3-probability-theory/07-lindeberg-feller/solutions.md
source_hash: "74d5c498"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lind-arrays
1. Hàm sinh là $x(x + 1)(x + 2)/6 = (2x + 3x^2 + x^3)/6$, nên $\mathbb{P}(K_3 = 1) = \frac13$, $\mathbb{P}(K_3 = 2) = \frac12$ và $\mathbb{P}(K_3 = 3) = \frac16$. Trong $6$ hoán vị, hai $3$-chu trình có một chu trình, ba phép chuyển vị có hai, và hoán vị đồng nhất có ba.
2. $X_{3,k} = (I_k - 1/k)/s_3$ với $k = 1, 2, 3$, trong đó $s_3^2 = 0 + \frac14 + \frac29 = \frac{17}{36}$. Số hạng $X_{3,1}$ bằng $0$, vì luôn có $I_1 = 1$.
3. $\operatorname{Var} Y_k = \mathbb{E} Y_k^2 = k^2 \cdot \frac{1}{k^2} = 1$. Theo cận hợp, xác suất này không vượt quá $\sum_{k > m} 1/k^2 \le \int_m^\infty x^{-2} \, dx = 1/m$.
:::

::: answer chk:lind-condition
1. $L_n(\varepsilon) = \mathbb{E}[Z^2 \mathbf{1}\{\lvert Z \rvert > \varepsilon\}] > 0$ với mọi $n$, nên điều kiện Lindeberg không thỏa mãn. Nhưng $S_n = Z$ có phân phối chuẩn với mỗi $n$, nên $S_n \Rightarrow Z$. Điều kiện Feller cũng không thỏa mãn, vì tỉ phần duy nhất bằng $1$.
2. $\lvert X_{n,k} \rvert = \lvert I_k - 1/k \rvert / s_n \le 1/s_n \le \frac12$ khi $s_n \ge 2$, và tổng chỉ đếm các giá trị lớn hơn $0.5$. Số $n$ nhỏ nhất với $s_n \ge 2$ là $158$. Thật ra $\lvert I_k - 1/k \rvert \le 1 - 1/k$ với $k \ge 2$, nên $L_n(0.5) = 0$ ngay từ $n = 150$.
3. Vì $\lvert X_{n,k} \rvert \le 1/s_n$, ta có $\sum_k \mathbb{E} X_{n,k}^4 \le s_n^{-2} \sum_k \mathbb{E} X_{n,k}^2 = 1/s_n^2 \to 0$.
:::

::: answer chk:lind-theorem
1. Điều kiện Lindeberg làm số hạng $t^2 L_n(\varepsilon)$ của @eq:lind-sum-bound dần tới $0$. Điều kiện Feller $m_n \to 0$ đặt các $x_k$ vào $[0, 1]$ và làm $\sum_k x_k^2 / 2 \to 0$. Đây không phải là một giả thiết thêm, vì phần 2 của @prop:lind-lyapunov-implies suy ra nó từ điều kiện Lindeberg.
2. Với $m = 1$ và $\sigma_1 = 1$, cận là $\lVert f''' \rVert (\varepsilon/6 + 0.27) + \lVert f'' \rVert \, \mathbb{E}[Z^2 \mathbf{1}\{\lvert Z \rvert > \varepsilon\}]$, một số dương. Vế trái bằng $0$. Cận này chỉ có ích khi mọi $\sigma_k$ đều nhỏ.
3. Hàm $g$ là hằng số bên ngoài $[0, 1]$, nên $g'$, $g''$ và $g'''$ phải triệt tiêu tại $0$ và tại $1$ để $g'''$ tồn tại và liên tục. Với $g' = -140 v^3 (1 - v)^3$, thừa số $v^3$ làm $g'$, $g''$ và $g'''$ triệt tiêu tại $0$, và thừa số $(1 - v)^3$ làm điều tương tự tại $1$. Với lũy thừa $1$, $g' = -6v(1 - v)$ và $g''(0) = -6$ từ bên phải, nhưng $g'' = 0$ ở bên trái, nên $g''$ nhảy tại $0$.
:::

::: answer chk:lind-examples
1. Ở đây $a_k^2 = 1/k$, nên $s_n^2 = H_n \to \infty$ và $\max_k a_k^2 / s_n^2 = 1/H_n \to 0$. Đây là trường hợp $b = -\frac12$ của @ex:lind-weighted-signs, nên $S_n / s_n \Rightarrow Z$.
2. Hỗn hợp này đối xứng, nên $\mathbb{P}(S > 0) = \frac12$, giống như với $Z$. Mọi phân phối đối xứng đều cho $\frac12$ ở đây, nên xác suất này không thể phân biệt hỗn hợp với phân phối chuẩn.
3. $\prod_{k \ge 2} (1 - 1/k^2) = \prod_{k \ge 2} \frac{(k - 1)(k + 1)}{k^2} = \lim_n \frac{1}{2} \cdot \frac{n + 1}{n} = \frac12$.
:::

::: answer chk:lind-multivariate
1. Theo phần 2 của @prop:lind-gaussian-linear với $B = (1, -1)$, $X_1 - X_2 \sim N(0, 1 - 1.6 + 1) = N(0, 0.4)$. Cặp $(X_1, X_2 - cX_1)$ là một vectơ Gauss với hiệp phương sai $\operatorname{Cov}(X_1, X_2 - cX_1) = 0.8 - c$. Với $c = 0.8$ hiệp phương sai này bằng $0$, và @prop:lind-uncorrelated-independent cho tính độc lập.
2. $q = (1, \ldots, 1)/\sqrt{6}$ và $P = I - \frac16 J$, trong đó $J$ có mọi phần tử bằng $1$. Khi đó $Pq = q - q \langle q, q \rangle = 0$.
3. Có. Nếu các $X_j \sim N(\mu_j, \sigma_j^2)$ độc lập, thì $\varphi_X(t) = \prod_j e^{i t_j \mu_j - \sigma_j^2 t_j^2/2}$, đây chính là @eq:lind-gaussian-chf với ma trận đường chéo của các $\sigma_j^2$.
:::

::: answer chk:lind-berry-esseen
1. $3/\sqrt{n} \le 0.01$ đòi hỏi $n \ge 90\,000$. $0.4748/\sqrt{n} \le 0.01$ đòi hỏi $n \ge 2255$.
2. Khi đó $T = \infty$, và công thức nghịch đảo của @prop:chf-density sẽ cần $\varphi$ khả tích. Với một phân phối lưới thì hàm này không khả tích, và phân phối không có hàm mật độ nào cả. Phép làm trơn cho $X + Y$ một hàm đặc trưng triệt tiêu bên ngoài $[-T, T]$.
3. Cận của @thm:lind-berry-esseen là $3 \cdot 2.7333 / 10 = 0.820$, gấp mười lần giá trị đúng. Cận của @prop:berry-esseen là $0.4748 \cdot 0.27333 = 0.1298$, khoảng $1.6$ lần giá trị đúng.
:::

::: answer chk:lind-stable
1. Theo @thm:lind-stable và @exr:lind-cauchy-limit, $S_n / n$ dần tới phân phối có hàm đặc trưng $e^{-\pi \lvert t \rvert / 2}$, tức là phân phối Cauchy với tham số tỉ lệ $\pi/2$. Nó không hội tụ hầu chắc chắn. Với mỗi $k$, $\limsup_n S_n / n$ không phụ thuộc vào $X_1, \ldots, X_k$, nên nó hầu chắc chắn là hằng số theo @thm:indep-kolmogorov-01. Khi đó một giới hạn hầu chắc chắn sẽ là một hằng số $c$, và $S_n / n \Rightarrow \delta_c$, mà đây không phải là một phân phối Cauchy.
2. Theo @prop:chf-sum tổng có hàm đặc trưng $e^{-c_1 \lvert t \rvert^\alpha} e^{-c_2 \lvert t \rvert^\alpha} = e^{-(c_1 + c_2) \lvert t \rvert^\alpha}$, và @prop:chf-vector-uniqueness trong số chiều $1$ xác định phân phối.
3. Có. $1/(1 - it) = \big( (1 - it)^{-1/n} \big)^n$, và $(1 - it)^{-1/n}$ là hàm đặc trưng của phân phối gamma với tham số hình dạng $1/n$ và cường độ $1$. Phép tính của @exr:chf-gamma đúng với mọi tham số hình dạng thực $a > 0$: lấy đạo hàm dưới dấu tích phân cho $\varphi'(t) = ia \varphi(t)/(1 - it)$, nên $\varphi(t) = (1 - it)^{-a}$.
:::

## Bài tập

::: solution exr:lind-growing-uniform
1. $\operatorname{Var} Y_k = \frac{1}{2k} \int_{-k}^{k} y^2 \, dy = k^2/3$, và $\sum_{k \le n} k^2 / 3 = n(n + 1)(2n + 1)/18$.
2. $s_n^2 \ge 2n^3/18 = n^3/9$, nên $\lvert Y_k \rvert / s_n \le n / s_n \le 3/\sqrt{n} \to 0$ với mọi $k \le n$. Theo phần 4 của @prop:lind-lyapunov-implies, điều kiện Lindeberg thỏa mãn, và @thm:lind-lindeberg-feller cho $S_n / s_n \Rightarrow Z$.
3. Không. Khi đó $\operatorname{Var} Y_k = 4^k/3$, và số hạng cuối có tỉ phần $4^n / \sum_{k \le n} 4^k \to \frac34$, nên điều kiện Feller không thỏa mãn. Như trong @exr:lind-binary-signs, $S_n / 2^n$ có phân phối của $\sum_{j=0}^{n-1} 2^{-j} V_j$ với $V_j$ phân phối đều trên $[-1, 1]$, và phân phối này dần tới phân phối của $W = \sum_{j \ge 0} 2^{-j} V_j$. Vì $\lvert W \rvert \le 2$, giới hạn của $S_n / s_n$ bị chặn, nên nó không phải là phân phối chuẩn.
:::

::: solution exr:lind-cycle-moments
1. $\mathbb{E} I_k = 1/k$ và $\operatorname{Var} I_k = 1/k - 1/k^2$, và các phương sai cộng lại được nhờ tính độc lập. Với $n = 10$, $H_{10} = 7381/2520 = 2.9290$ và $\sum_{k \le 10} 1/k^2 = 1.5498$, nên phương sai bằng $1.3792$.
2. Với $k \le x \le k + 1$, $1/x \le 1/k$, nên $H_n \ge \int_1^{n+1} dx/x = \log(n + 1)$. Với $k - 1 \le x \le k$, $1/x \ge 1/k$, nên $H_n - 1 \le \int_1^n dx/x = \log n$. Vì $H_n - \operatorname{Var} K_n = \sum_{k \le n} 1/k^2 < 2$, ta có $\operatorname{Var} K_n / \log n \to 1$.
:::

::: solution exr:lind-gaussian-linear
1. $(U, V) = BX$ với $B = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$. Khi đó $B \Sigma B^{\mathsf T} = \begin{pmatrix} 3.6 & 0 \\ 0 & 0.4 \end{pmatrix}$, nên $(U, V) \sim N(0, B \Sigma B^{\mathsf T})$.
2. Ma trận này là ma trận đường chéo, nên $U$ và $V$ độc lập theo @prop:lind-uncorrelated-independent. Mỗi biến đối xứng quanh $0$, nên $\mathbb{P}(U > 0, V > 0) = \frac12 \cdot \frac12 = \frac14$.
:::

::: solution exr:lind-records
1. Theo @ex:clt-records, $R_n$ là một tổng các biến chỉ thị độc lập với $\mathbb{P}(I_k = 1) = 1/k$, nên $\mathbb{E} R_n = H_n$ và $\operatorname{Var} R_n = s_n^2 \le H_n$. Với $\varepsilon > 0$, bất đẳng thức Chebyshev (@thm:chebyshev-inequality) cho $\mathbb{P}(\lvert R_n - H_n \rvert > \varepsilon \log n) \le H_n / (\varepsilon^2 (\log n)^2) \to 0$, vì $H_n \le 1 + \log n$. Vậy $(R_n - H_n)/\log n \to 0$ theo xác suất, và $H_n / \log n \to 1$.
2. Với $H_{1000} = 7.4855$ và $s_{1000} = 2.4169$: $1 - \Phi((11.5 - H_n)/s_n) = 0.0484$, và $1 - \Phi((12 - H_n)/s_n) = 0.0309$. Với $\log 1000 = 6.9078$: $1 - \Phi((12 - 6.9078)/2.6283) = 0.0263$.
3. Xấp xỉ thứ nhất là tốt nhất, và nó vẫn nhỏ hơn $14\%$. Phân phối của $R_n$ gần với một phân phối Poisson, có đuôi phải dài hơn phân phối chuẩn. Giá trị chính xác là $\sum_{k \ge 12} \mathbb{P}(K_{1000} = k)$, lấy từ phân phối mà @alg:lind-cycles dựng bằng tích chập của $1000$ phân phối Bernoulli.
:::

::: solution exr:lind-cycles-lyapunov
1. $\lvert I_k - 1/k \rvert \le 1$, nên $\mathbb{E} \lvert I_k - 1/k \rvert^3 \le \mathbb{E}(I_k - 1/k)^2 = v_k$, và $\rho_n \le s_n^2 / s_n^3 = 1/s_n \to 0$.
2. Với $p = 1/k$ và $q = 1 - p$, $\mathbb{E} \lvert I_k - p \rvert^3 = p q^3 + q p^3 = pq(1 - 2pq) = v_k - 2 v_k^2$. Vậy $\rho_n s_n = 1 - 2 \sum_k v_k^2 / s_n^2 \to 1$, vì $\sum_k v_k^2 \le \sum_k 1/k^2 < 2$. Với $n = 10$, $1/s_n = 0.8515$ so với $\rho_n = 0.5592$, và với $n = 10^5$, $1/s_n = 0.3094$ so với $\rho_n = 0.2903$. Các tích $\rho_n s_n$ là $0.657$ và $0.938$.
:::

::: solution exr:lind-binary-signs
1. $s_n^2 = (4^{n+1} - 4)/3$, nên tỉ phần cuối cùng là $4^n / s_n^2 = 3 \cdot 4^n / (4^{n+1} - 4) \to \frac34$.
2. Với $j = n - k$, $S_n / 2^n = \sum_{j=0}^{n-1} 2^{-j} \varepsilon_{n-j}$, và các dấu $\varepsilon_{n-j}$ là các dấu cân đối độc lập. Hàm đặc trưng là $\prod_{j=0}^{n-1} \cos(t/2^j)$. Áp dụng $\sin 2u = 2 \sin u \cos u$ $n$ lần cho $\sin 2t = 2^n \sin(t/2^{n-1}) \prod_{j=0}^{n-1} \cos(t/2^j)$. Khi $n \to \infty$, $2^n \sin(t/2^{n-1}) \to 2t$, nên tích dần tới $\sin(2t)/(2t)$, hàm đặc trưng của phân phối đều trên $[-2, 2]$ (@prop:chf-table và @prop:chf-basic). Theo @thm:chf-levy-continuity, $S_n / 2^n$ dần tới phân phối này theo phân phối.
3. $s_n / 2^n \to \sqrt{4/3} = 2/\sqrt{3}$. Theo @prop:clt-affine, $S_n / s_n$ dần tới phân phối của $(\sqrt{3}/2) U$ với $U$ phân phối đều trên $[-2, 2]$, tức là phân phối đều trên $[-\sqrt{3}, \sqrt{3}]$. Phương sai của nó bằng $1$, đúng như phải có.
:::

::: solution exr:lind-chi-squared
1. $\mathbb{E} e^{s Z_1^2} = \frac{1}{\sqrt{2\pi}} \int e^{-(1 - 2s) z^2/2} \, dz = (1 - 2s)^{-1/2}$, nhờ phép đổi biến $y = \sqrt{1 - 2s} \, z$.
2. Theo @thm:mgf-sum-independent, $\lvert Z \rvert^2$ có hàm sinh mômen $(1 - 2s)^{-k/2}$ với $s < \frac12$. Phân phối $\operatorname{Gamma}(\frac{k}{2}, \frac12)$ có $\int_0^\infty e^{sx} f(x) \, dx = (\frac12)^{k/2} / (\frac12 - s)^{k/2} = (1 - 2s)^{-k/2}$, nhờ phép đổi biến $y = (\frac12 - s) x$ trong tích phân gamma. Cả hai đều hữu hạn gần $0$, nên @thm:mgf-uniqueness cho $\lvert Z \rvert^2 \sim \chi^2(k)$.
3. $\lvert QZ \rvert^2 = \langle Z, Q^{\mathsf T} Q Z \rangle = \lvert Z \rvert^2$. Ngoài ra $QZ \sim N(0, Q Q^{\mathsf T}) = N(0, I)$ theo @prop:lind-gaussian-linear, nên $QZ$ có phân phối của $Z$, và $\lvert QZ \rvert^2$ có phân phối của $\lvert Z \rvert^2$.
:::

::: solution exr:lind-sqrt-array
1. $\operatorname{Var} Y_k = k \cdot \frac1k = 1$, nên $s_n^2 = n$ và mọi tỉ phần đều bằng $1/n$. Số hạng $Y_k / \sqrt{n}$ có môđun vượt quá $\varepsilon$ khi và chỉ khi nó khác $0$ và $k > \varepsilon^2 n$, và khi đó nó đóng góp toàn bộ phương sai $1/n$ của nó. Vậy $L_n(\varepsilon) = \#\{k \le n : k > \varepsilon^2 n\}/n \to 1 - \varepsilon^2$.
2. Điều kiện Feller thỏa mãn và điều kiện Lindeberg không thỏa mãn, nên theo phần 2 của @thm:lind-lindeberg-feller, $S_n / \sqrt{n}$ không dần tới $N(0, 1)$.
3. Đặt $z_k = -\frac1k (1 - \cos(t\sqrt{k/n}))$, sao cho $\varphi_{Y_k/\sqrt{n}}(t) = 1 + z_k$. Vì $1 - \cos x \le x^2/2$, ta có $\lvert z_k \rvert \le t^2/(2n)$. Như trong phần 2 của chứng minh @thm:lind-lindeberg-feller, $\lvert \prod_k (1 + z_k) - e^{\sum_k z_k} \rvert \le \sum_k \lvert z_k \rvert^2 \le t^4/(4n) \to 0$. Tổng $-\sum_k z_k = \frac1n \sum_k \frac{n}{k} (1 - \cos(t \sqrt{k/n}))$ là một tổng Riemann của hàm liên tục bị chặn $(1 - \cos t\sqrt{u})/u$ trên $(0, 1]$, nên nó dần tới tích phân. Với $u = v^2/t^2$, tích phân bằng $2 \int_0^t (1 - \cos v)/v \, dv$. Về mặt số, giới hạn là $e^{-0.4796} = 0.6190$ tại $t = 1$ và $e^{-1.6948} = 0.1836$ tại $t = 2$, so với $0.6065$ và $0.1353$ của phân phối chuẩn.
:::

::: solution exr:lind-vector-lindeberg
1. Đặt $v_n = \sum_k \langle a, C_{n,k} a \rangle$, phương sai của $\langle a, \sum_k X_{n,k} \rangle$. Khi đó $v_n \to v = \langle a, \Sigma a \rangle > 0$. Vì $\lvert \langle a, x \rangle \rvert \le \lvert a \rvert \lvert x \rvert$,
$$ \frac{1}{v_n} \sum_k \mathbb{E}\big[ \langle a, X_{n,k} \rangle^2 \mathbf{1}\{\lvert \langle a, X_{n,k} \rangle \rvert > \varepsilon \sqrt{v_n}\} \big] \le \frac{\lvert a \rvert^2}{v_n} \sum_k \mathbb{E}\big[ \lvert X_{n,k} \rvert^2 \mathbf{1}\{\lvert X_{n,k} \rvert > \varepsilon \sqrt{v_n} / \lvert a \rvert\} \big] , $$
và vế phải dần tới $0$, vì $\varepsilon \sqrt{v_n}/\lvert a \rvert$ luôn lớn hơn một số dương cố định khi $n$ lớn.
2. Theo phần 1 và @thm:lind-lindeberg-feller, $\langle a, S_n \rangle / \sqrt{v_n} \Rightarrow Z$, và theo @prop:clt-affine, $\langle a, S_n \rangle \Rightarrow N(0, v)$. Nếu $v = 0$, thì $\mathbb{E} \langle a, S_n \rangle^2 = v_n \to 0$, và bất đẳng thức Chebyshev cho $\langle a, S_n \rangle \to 0$ theo xác suất, nên cũng theo phân phối. Trong cả hai trường hợp $\langle a, S_n \rangle \Rightarrow \langle a, W \rangle$ với $W \sim N(0, \Sigma)$, và @thm:chf-cramer-wold cho $S_n \Rightarrow W$.
:::

::: solution exr:lind-gaussian-density
1. $Z$ có hàm mật độ $(2\pi)^{-d/2} e^{-\lvert z \rvert^2/2}$. Ánh xạ $z \mapsto \mu + Az$ khả nghịch với định thức Jacobi $\lvert \det A \rvert = \sqrt{\det \Sigma}$. Theo @thm:linear-change-volume, $X$ có hàm mật độ $(2\pi)^{-d/2} e^{-\lvert A^{-1}(x - \mu) \rvert^2 / 2} / \sqrt{\det \Sigma}$, và $\lvert A^{-1} y \rvert^2 = \langle y, (A A^{\mathsf T})^{-1} y \rangle = \langle y, \Sigma^{-1} y \rangle$.
2. Với $\Sigma = \begin{pmatrix} \sigma_1^2 & \rho \sigma_1 \sigma_2 \\ \rho \sigma_1 \sigma_2 & \sigma_2^2 \end{pmatrix}$, $\det \Sigma = \sigma_1^2 \sigma_2^2 (1 - \rho^2)$, và $\langle y, \Sigma^{-1} y \rangle = \frac{1}{1 - \rho^2} \big( \frac{y_1^2}{\sigma_1^2} - \frac{2\rho y_1 y_2}{\sigma_1 \sigma_2} + \frac{y_2^2}{\sigma_2^2} \big)$, điều này cho hàm mật độ của @def:bivariate-normal.
3. Với $\Sigma = Q \Lambda Q^{\mathsf T}$ và $w = Q^{\mathsf T} y$, $\langle y, \Sigma^{-1} y \rangle = \sum_j w_j^2 / \lambda_j$, nên các tập mức là các elip có các trục dọc theo các vectơ riêng và các bán trục $\sqrt{c \lambda_j}$. Với ví dụ, các vectơ riêng là $(1, 1)/\sqrt{2}$ và $(1, -1)/\sqrt{2}$, với các trị riêng $1.8$ và $0.2$. Trục dài gấp $3$ lần trục ngắn.
:::

::: solution exr:lind-sample-mean
1. Vectơ $(X_1, \ldots, X_n) \sim N(\mu \mathbf{1}, \sigma^2 I)$ theo câu trả lời của @chk:lind-multivariate, và vectơ trong câu hỏi là ảnh của nó qua một ánh xạ tuyến tính. Phần 2 của @prop:lind-gaussian-linear áp dụng được.
2. $\operatorname{Cov}(\bar X, X_i) = \sigma^2/n$ và $\operatorname{Var} \bar X = \sigma^2/n$, nên $\operatorname{Cov}(\bar X, X_i - \bar X) = 0$. Theo dạng hai nhóm của @prop:lind-uncorrelated-independent, $\bar X$ độc lập với vectơ $(X_i - \bar X)_i$, và do đó độc lập với phương sai mẫu, vốn là một hàm của vectơ này.
3. Đặt $Z_i = (X_i - \mu)/\sigma$, khi đó $Z \sim N(0, I)$, và đặt $q = (1, \ldots, 1)/\sqrt{n}$. Khi đó các $(X_i - \bar X)/\sigma$ là các tọa độ của $PZ$ với $P = I - q q^{\mathsf T}$, và $\sum_i (X_i - \bar X)^2 / \sigma^2 = \lvert PZ \rvert^2 \sim \chi^2(n - 1)$, theo đoạn cuối của chứng minh @prop:lind-pearson.
:::

::: solution exr:lind-berry-esseen-bounded
1. $\rho = \mathbb{E} \lvert X - \mu \rvert^3 \le M \, \mathbb{E}(X - \mu)^2 = M \sigma^2$, nên $\rho/\sigma^3 \le M/\sigma$.
2. Ở đây $\rho/\sigma^3 = 0.82/0.3 = 2.7333$, nên $3\rho/\sigma^3 = 8.2$. Cận $8.2/\sqrt{n} \le 0.01$ đòi hỏi $n \ge 820^2 = 672\,400$. Cận $0.4748 \cdot 2.7333/\sqrt{n} = 1.2978/\sqrt{n} \le 0.01$ đòi hỏi $n \ge 16\,843$.
3. $0.842/\sqrt{n} \le 0.01$ khi $n \ge 84.2^2$, tức là khoảng $n = 7100$.
:::

::: solution exr:lind-one-sided-pareto
1. Đặt $m = \mathbb{E} X$ và $s = t/n^{1/\alpha}$. Khi đó $\psi(s) - 1 = e^{-ism} \big( \mathbb{E} e^{isX} - 1 - ism \big) + \big( e^{-ism}(1 + ism) - 1 \big)$. Biểu thức trong ngoặc cuối có môđun không vượt quá $C s^2$, và $n s^2 = t^2 n^{1 - 2/\alpha} \to 0$. Với biểu thức thứ nhất, $\mathbb{E} e^{isX} - 1 - ism = \int_1^\infty (e^{isx} - 1 - isx) \alpha x^{-\alpha - 1} \, dx$, và phép đổi biến $x = n^{1/\alpha} y$ cho $n(\mathbb{E} e^{isX} - 1 - ism) = \int_{n^{-1/\alpha}}^\infty (e^{ity} - 1 - ity) \alpha y^{-\alpha - 1} \, dy$. Tích phân này dần tới tích phân trên $(0, \infty)$, và tích phân đó hội tụ: gần $0$ hàm dưới dấu tích phân không vượt quá $\alpha t^2 y^{1 - \alpha}/2$, và gần $\infty$ không vượt quá $\alpha (2 + \lvert t \rvert y) y^{-\alpha - 1}$, với $1 < \alpha < 2$. Ngoài ra $e^{-ism} \to 1$.
2. $\Gamma(-\frac32) = \frac{4}{3}\sqrt{\pi}$, nên $\alpha \Gamma(-\alpha) = 2\sqrt{\pi}$. Với $\cos(3\pi/4) = -\sqrt{2}/2$ và $\sin(3\pi/4) = \sqrt{2}/2$, tích phân bằng $2\sqrt{\pi} \cdot \frac{\sqrt{2}}{2} \lvert t \rvert^{3/2} (-1 - i \operatorname{sgn} t) = -\sqrt{2\pi} \lvert t \rvert^{3/2} (1 + i \operatorname{sgn} t)$.
3. Đặt $z = \psi(s) - 1$ và gọi $L$ là giới hạn của $nz$. Khi đó $\operatorname{Re} z \le 0$, nên $\lvert e^z \rvert \le 1$, và $\lvert e^z - 1 - z \rvert \le \lvert z \rvert^2$ khi $\lvert z \rvert$ nhỏ. Theo @lem:chf-power-gap, $\lvert \psi(s)^n - e^{nz} \rvert \le n \lvert z \rvert^2 = (n \lvert z \rvert)^2 / n \to 0$, và $e^{nz} \to e^L$. Giới hạn $e^L$ liên tục tại $0$, nên @thm:chf-levy-continuity cho sự hội tụ theo phân phối. Phần thực của $L$ là $\alpha \Gamma(-\alpha) \cos(\pi\alpha/2) \lvert t \rvert^\alpha = -\Gamma(1 - \alpha) \cos(\pi\alpha/2) \lvert t \rvert^\alpha = -c_\alpha \lvert t \rvert^\alpha$, vì $\Gamma(1 - \alpha) = -\alpha \Gamma(-\alpha)$. Với $\alpha = 3/2$ đại lượng này bằng $-\sqrt{2\pi} \lvert t \rvert^{3/2}$, như trong phần 2.
:::

::: solution exr:lind-cauchy-limit
1. Trên $[\delta, T]$, tích phân từng phần cho $\int_\delta^T \frac{1 - \cos u}{u^2} \, du = \Big[ -\frac{1 - \cos u}{u} \Big]_\delta^T + \int_\delta^T \frac{\sin u}{u} \, du$. Số hạng trong ngoặc dần tới $0$ khi $\delta \to 0$ và $T \to \infty$, và tích phân cuối dần tới $\pi/2$ theo @lem:chf-sine-integral.
2. Theo @thm:lind-stable, $S_n / n$ dần tới phân phối có hàm đặc trưng $e^{-\pi \lvert t \rvert / 2}$. Theo @prop:chf-table và phần 4 của @prop:chf-basic, đây là phân phối của $\frac{\pi}{2} C$ với $C$ có phân phối Cauchy chuẩn tắc. Các tứ phân vị của $C$ là $\pm 1$, vì $\mathbb{P}(C \le 1) = \frac12 + \frac{1}{\pi} \arctan 1 = \frac34$. Vậy các tứ phân vị của giới hạn là $\pm \pi/2 = \pm 1.5708$.
3. Giá trị giới hạn là $e^{-\pi/2} = 0.2079$. Giá trị mô phỏng $0.2058$ sai khác $0.002$, nhỏ hơn sai số của phép mô phỏng.
:::

::: solution exr:lind-lindeberg-1922
Lindeberg so sánh hàm phân phối của tổng với hàm phân phối chuẩn thông qua một hàm trơn, như trong @cor:lind-replacement-clt, và ông thay từng số hạng một bằng các biến chuẩn. Cận của ông cho một lần thay có bậc ba theo độ lớn của số hạng, như trong chứng minh của @thm:lind-replacement. Cần ba đạo hàm vì số hạng bị thay và số hạng chuẩn có cùng hai mômen đầu tiên. Khai triển Taylor phải đi tới bậc ba thì phần dư mới nhỏ so với phương sai của số hạng, và phép cắt cụt tại $\varepsilon$ biến mômen bậc ba thành $\varepsilon$ nhân với phương sai.
:::

::: solution exr:lind-feller-1936
Feller đòi hỏi mỗi số hạng nhỏ theo xác suất, đều theo hàng, cùng với giới hạn chuẩn, và ông chứng minh rằng khi đó điều kiện Lindeberg thỏa mãn. Chứng minh của @thm:lind-lindeberg-feller làm điều tương tự bằng hàm đặc trưng. Giới hạn chuẩn cho $\sum_k \mathbb{E}[1 - \cos tX_{n,k}] \to t^2/2$. Trên các giá trị của $X_{n,k}$ không vượt quá $\varepsilon$, $1 - \cos y \le y^2/2$, và các giá trị lớn hơn $\varepsilon$ đóng góp tổng cộng không quá $2/\varepsilon^2$, theo bất đẳng thức Chebyshev. Điều này buộc $\limsup_n L_n(\varepsilon) \le 4/(t^2 \varepsilon^2)$. Lấy $t$ lớn là xong chứng minh. Ta dùng phần thực vì $1 - \cos$ lớn hơn hoặc bằng $0$, nên không có sự triệt tiêu nào che được một số hạng lớn.
:::

::: solution exr:lind-cycle-distance
1. Chương trình của @ex:lind-cycles-clt cho $d_n = 0.18195$, $0.13141$, $0.10574$ và $0.08946$ với $n = 10, 10^2, 10^3, 10^4$.
2. $d_n \sqrt{n}$ lần lượt là $0.575$, $1.314$, $3.344$ và $8.946$, và nó tăng không bị chặn. $d_n s_n$ lần lượt là $0.2137$, $0.2477$, $0.2556$ và $0.2553$, và nó ở gần $0.26$. Vậy $d_n$ giảm như $1/s_n$, tức là như $1/\sqrt{\log n}$. Tốc độ được quyết định bởi độ phân tán $s_n$ của tổng, chứ không bởi số $n$ các số hạng.
3. $d_n / \rho_n$ lần lượt là $0.3254$, $0.3007$, $0.2873$ và $0.2773$, thấp hơn nhiều so với $3$. Với các phân phối khác nhau định lý cần một hằng số lớn hơn, nhưng tỉ số này gần với giá trị $0.31$ của phân phối nhị thức.
:::

::: solution exr:lind-lean
Mômen bậc hai bằng $1$ vì $X_0^2 = 1$ tại mọi điểm:

```lean
open MeasureTheory ProbabilityTheory Filter
open scoped Real Topology

example {Ω Ω' : Type*} {mΩ : MeasurableSpace Ω} {mΩ' : MeasurableSpace Ω'}
    {P : Measure Ω} [IsProbabilityMeasure P] {P' : Measure Ω'} [IsProbabilityMeasure P']
    {X : ℕ → Ω → ℝ} {Y : Ω' → ℝ} (hY : HasLaw Y (gaussianReal 0 1) P')
    (hsign : ∀ i ω, X i ω = 1 ∨ X i ω = -1) (h0 : P[X 0] = 0)
    (hindep : iIndepFun X P) (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    TendstoInDistribution (fun (n : ℕ) ω ↦ (√n)⁻¹ * ∑ k ∈ Finset.range n, X k ω) atTop Y
      (fun _ ↦ P) P' := by
  have h1 : P[X 0 ^ 2] = 1 := by
    have h : X 0 ^ 2 = fun _ ↦ (1 : ℝ) := by
      funext ω
      rcases hsign 0 ω with h | h <;> simp [h]
    rw [h]
    simp
  exact tendstoInDistribution_inv_sqrt_mul_sum hY h0 h1 hindep hident
```
:::
