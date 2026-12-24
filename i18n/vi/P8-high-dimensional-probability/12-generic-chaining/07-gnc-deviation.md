---
title: "Ma trận ngẫu nhiên trên một tập"
source: content/P8-high-dimensional-probability/12-generic-chaining/07-gnc-deviation.md
source_hash: "5cb4f0d1"
translator: agent
reviewed_by: ""
---

Một ma trận ngẫu nhiên giữ độ dài của mọi vectơ trong một tập $T$ tốt đến mức nào? Nếu các hàng của một ma trận $A$ cỡ $m \times n$ là đẳng hướng thì $\mathbb{E} \lvert Ax \rvert^2 = m \lvert x \rvert^2$. Vì vậy, ta nghiên cứu quá trình
$$ R_x = \lvert Ax \rvert - \sqrt m \, \lvert x \rvert \qquad (x \in \mathbb{R}^n) . $$ {#eq:gnc-deviation-process}
Quá trình này không tuyến tính theo $x$ và cũng không quy tâm. Nhưng các gia số của quá trình là dưới Gauss, và phương pháp xâu chuỗi tổng quát chỉ cần có vậy. Định lý sau đây lấy từ [@liaw2017].

::: example ex:gnc-deviation (Hai tập trong $\mathbb{R}^{100}$)
Cho $m = 400$, và cho $A$ có các phần tử là các biến Gauss chuẩn tắc độc lập. Trên mặt cầu đơn vị, một mẫu cho $\mathbb{E} \sup_x \lvert R_x \rvert \approx 9.9$, và $\mathbb{E} \sup_x \lvert \langle g, x \rangle \rvert = \mathbb{E} \lvert g \rvert = 9.98$. Trên tập $\{e_1, \ldots, e_n\}$, hai kỳ vọng này là $1.9$ và $2.7$. Với các phần tử $\pm 1$, kỳ vọng trên mặt cầu là $9.8$, còn trên các vectơ tọa độ, kỳ vọng bằng $0$.
:::

@fig:gnc-deviation cho thấy quá trình trên một đường cong, với hai số hàng khác nhau.

::: figure fig:gnc-deviation {fig=p8-gnc-deviation width=1.0 panels=2}
Quá trình $R_x$ trên đường tròn $x = \cos(\theta) \, e_1 + \sin(\theta) \, e_2$ với bốn ma trận ngẫu nhiên có các phần tử $\pm 1$, theo góc $\theta$. (a) $m = 20$ hàng. (b) $m = 2000$ hàng. Các đường cong có cùng cỡ trong cả hai hình. Các đường cong này bằng $0$ tại các bội của $\pi/2$, vì khi đó $x$ là một vectơ tọa độ, sai khác dấu.
:::

::: lemma lem:gnc-increments (Gia số của độ lệch) {lean="none: chuẩn dưới Gauss không có trong Mathlib"}
Cho $A$ là một ma trận $m \times n$ có các hàng $A_1, \ldots, A_m$ độc lập, đẳng hướng và có $\lVert \langle A_i, x \rangle \rVert_{\psi_2} \le K \lvert x \rvert$ với mọi $i$ và $x$. Khi đó
$$ \lVert R_x - R_y \rVert_{\psi_2} \le 50 \, K^2 \, \lvert x - y \rvert \qquad (x, y \in \mathbb{R}^n) . $$ {#eq:gnc-increments}
:::

Ý tưởng: với hai vectơ đơn vị, hiệu các bình phương $\lvert Ax \rvert^2 - \lvert Ay \rvert^2$ là một tổng các biến độc lập có kỳ vọng $0$, và ta chia hiệu này cho $\lvert Ax \rvert + \lvert Ay \rvert$, một số có cỡ $\sqrt m$.

::: proof
Vì $\mathbb{E} \langle A_i, x \rangle^2 = 1$ với một vectơ đơn vị $x$, @prop:sgv-norm cho $K \ge 1$. Áp dụng @thm:rvd-norm cho các biến độc lập $\langle A_i, x \rangle$ rồi áp dụng @thm:sgv-equivalence, ta được
$$ \mathbb{P}( \lvert R_x \rvert \ge t ) \le 2 \exp\Big( - \frac{t^2}{25 K^4} \Big) , \qquad \lVert R_x \rVert_{\psi_2} \le 5 \sqrt3 \, K^2 \qquad (\lvert x \rvert = 1) . $$ {#eq:gnc-one-vector}

*Hai vectơ đơn vị.* Cho $\lvert x \rvert = \lvert y \rvert = 1$, $\delta = \lvert x - y \rvert > 0$, $z = (x - y)/\delta$ và $v = x + y$. Ta chứng tỏ với mỗi $s \ge 0$
$$ \mathbb{P}( \lvert R_x - R_y \rvert \ge s \delta ) \le 4 \exp\Big( - \frac{s^2}{400 K^4} \Big) . $$ {#eq:gnc-unit-tail}
Trước hết, cho $s \ge 2 \sqrt m$. Theo bất đẳng thức tam giác, $\lvert R_x - R_y \rvert = \big\lvert \lvert Ax \rvert - \lvert Ay \rvert \big\rvert \le \delta \lvert Az \rvert$. Nếu $\lvert Az \rvert \ge s$ thì $\lvert Az \rvert - \sqrt m \ge s/2$. Theo @eq:gnc-one-vector, biến cố này có xác suất không vượt quá $2 \exp(-s^2/(100 K^4))$.

Bây giờ cho $s < 2 \sqrt m$. Theo @eq:gnc-one-vector, biến cố $\lvert Ax \rvert < \frac12 \sqrt m$ có xác suất không vượt quá $2 \exp(-m/(100 K^4)) \le 2 \exp(-s^2/(400 K^4))$. Nếu $\lvert Ax \rvert \ge \frac12 \sqrt m$ thì
$$ \lvert R_x - R_y \rvert = \frac{\big\lvert \lvert Ax \rvert^2 - \lvert Ay \rvert^2 \big\rvert}{\lvert Ax \rvert + \lvert Ay \rvert} \le \frac{2 \delta}{\sqrt m} \Big\lvert \sum_{i=1}^m \xi_i \Big\rvert , \qquad \xi_i = \langle A_i, z \rangle \langle A_i, v \rangle . $$
Các biến $\xi_i$ độc lập, và $\mathbb{E} \xi_i = \langle z, v \rangle = ( \lvert x \rvert^2 - \lvert y \rvert^2 )/\delta = 0$. Vì $\lvert v \rvert \le 2$, @lem:sgv-product cho $\lVert \xi_i \rVert_{\psi_1} \le 2K^2$. Nếu $\lvert R_x - R_y \rvert \ge s\delta$ thì $\lvert \sum_i \xi_i \rvert \ge \frac12 s \sqrt m$. Theo @eq:sgv-bernstein-weights với các chuẩn $2K^2$ và các trọng số $1$, biến cố này có xác suất không vượt quá
$$ 2 \exp\Big( - \min\Big( \frac{s^2 m / 4}{16 K^4 m} , \, \frac{s \sqrt m / 2}{4 K^2} \Big) \Big) \le 2 \exp\Big( - \frac{s^2}{64 K^4} \Big) , $$
vì $\sqrt m > s/2$ và $K \ge 1$. Tổng của hai xác suất không vượt quá vế phải của @eq:gnc-unit-tail.

Với $q \ge 0$, ta có $\min(1, 4e^{-q}) \le 2 e^{-q/2}$, vì số $4e^{-q}$ là bình phương của $2e^{-q/2}$. Vậy @eq:gnc-unit-tail cho đuôi $2 \exp(-s^2/(800 K^4))$, và theo @thm:sgv-equivalence
$$ \lVert R_x - R_y \rVert_{\psi_2} \le \sqrt{2400} \, K^2 \delta \le 49 \, K^2 \lvert x - y \rvert . $$ {#eq:gnc-unit-vectors}

*Độ dài khác nhau.* Nếu $y = 0$ thì $R_y = 0$ và @eq:gnc-one-vector cho khẳng định, vì $R_{\lambda x} = \lambda R_x$ với $\lambda \ge 0$. Cũng vì lý do đó, bây giờ ta có thể giả sử $1 = \lvert x \rvert \le \lvert y \rvert$. Đặt $\hat y = y / \lvert y \rvert$ và $\lambda = \lvert y \rvert - 1 \ge 0$. Khi đó $R_x - R_y = (R_x - R_{\hat y}) - \lambda R_{\hat y}$. Khai triển các bình phương, ta thấy $\lvert x - y \rvert^2 = \lambda^2 + \lvert y \rvert \, \lvert x - \hat y \rvert^2 \ge \lambda^2 + \lvert x - \hat y \rvert^2$. Theo @eq:gnc-unit-vectors, @eq:gnc-one-vector và bất đẳng thức Cauchy-Schwarz
$$ \lVert R_x - R_y \rVert_{\psi_2} \le 49 K^2 \lvert x - \hat y \rvert + 5 \sqrt3 \, K^2 \lambda \le \sqrt{49^2 + 75} \, K^2 \lvert x - y \rvert \le 50 K^2 \lvert x - y \rvert . $$
:::

::: theorem thm:gnc-deviation (Bất đẳng thức độ lệch của ma trận) {lean="none: dựa trên thm:gnc-majorizing"}
Cho $A$ là một ma trận như trong @lem:gnc-increments, cho $T \subseteq \mathbb{R}^n$ bị chặn và khác rỗng, và cho $g$ là một vectơ Gauss chuẩn tắc trong $\mathbb{R}^n$. Khi đó
$$ \mathbb{E} \sup_{x \in T} \big\lvert \lvert Ax \rvert - \sqrt m \, \lvert x \rvert \big\rvert \le C K^2 \, \mathbb{E} \sup_{x \in T} \lvert \langle g, x \rangle \rvert . $$ {#eq:gnc-deviation}
Đây là **bất đẳng thức độ lệch của ma trận**. Cho $W$ là kỳ vọng ở vế phải. Với mỗi $u \ge 0$, ngoại trừ một biến cố có xác suất không vượt quá $2e^{-u^2}$, ta có
$$ \sup_{x \in T} \big\lvert \lvert Ax \rvert - \sqrt m \, \lvert x \rvert \big\rvert \le C K^2 \big( W + u \, r(T) \big) . $$ {#eq:gnc-deviation-tail}
Hơn nữa, $\mathbb{E} \sup_{x \in T} \lvert R_x \rvert^2 \le C K^4 W^2$.
:::

::: proof
Đặt $T_* = T \cup \{0\}$, với khoảng cách $d(x, y) = \lvert x - y \rvert$. Các quỹ đạo của $R$ liên tục, nên quá trình là khả li. Theo @lem:gnc-increments, quá trình có gia số dưới Gauss với hằng số $50 K^2$. Vì $R_0 = 0$, ta có $\sup_{x \in T} \lvert R_x \rvert \le \sup_{x, y \in T_*} \lvert R_x - R_y \rvert$.

Các số $\langle g, x \rangle$ tạo thành một quá trình Gauss có mêtric chính tắc $\lvert x - y \rvert$. Theo @thm:gnc-majorizing
$$ c \, \gamma_2(T_*, d) \le \mathbb{E} \sup_{x \in T_*} \langle g, x \rangle \le \mathbb{E} \sup_{x \in T} \lvert \langle g, x \rangle \rvert = W . $$
Vậy @eq:gnc-upper-pairs cho khẳng định thứ nhất với $C = 350/c$. Đường kính của $T_*$ không vượt quá $2 r(T)$. Do đó @cor:gnc-tail cho hai khẳng định còn lại.
:::

Vế phải có giá trị tuyệt đối ở bên trong. Giá trị tuyệt đối này là cần thiết: một tập chỉ có một điểm $x$ có $w(T) = 0$, nhưng $R_x$ khác $0$. Nói chung, $W \le 2 w(T) + \lvert x_0 \rvert$ với mỗi $x_0 \in T$, vì $\sup_x \lvert \langle g, x - x_0 \rangle \rvert \le \sup_{x, y} \langle g, x - y \rangle$.

Ngoại trừ một biến cố có xác suất không vượt quá $2e^{-u^2}$, @eq:gnc-deviation-tail cho lại kết quả của các chương trước với ba tập, sai khác các hằng số.

- Với $T = S^{n-1}$, mọi giá trị kỳ dị của $A$ bằng $\sqrt m$ với sai số không vượt quá $CK^2(\sqrt n + u)$.
- Với $T = \{ (p - q)/\lvert p - q \rvert \}$, trong đó $p \ne q$ thuộc một tập $N$ điểm, ta có $W \le C\sqrt{\log N}$. Kết quả là @cor:cms-few-dimensions cho các ma trận dưới Gauss.
- Nếu $T \subseteq S^{n-1}$ và $\sqrt m > CK^2(W + u)$ thì không có $x \in T$ nào thỏa mãn $Ax = 0$ (@exr:gnc-escape).

## Ma trận hiệp phương sai và hạng hữu hiệu

Bây giờ ta có thể chứng minh cận của Mục 11.4 với hạng hữu hiệu $r(\Sigma) = \operatorname{tr} \Sigma / \lVert \Sigma \rVert$. Tập $T$ là một ellipsoid.

::: theorem thm:gnc-effective-rank (Ma trận hiệp phương sai với hạng hữu hiệu) {lean="none: dựa trên thm:gnc-deviation"}
Cho $X$ là một vectơ ngẫu nhiên trong $\mathbb{R}^n$ với $\Sigma = \mathbb{E} XX^{\mathsf T} \ne 0$ và
$$ \lVert \langle X, x \rangle \rVert_{\psi_2} \le K \, \langle \Sigma x, x \rangle^{1/2} \qquad (x \in \mathbb{R}^n) , $$ {#eq:gnc-relative}
cho $X_1, \ldots, X_N$ là các bản sao độc lập của $X$ và $\Sigma_N = \frac1N \sum_{i \le N} X_i X_i^{\mathsf T}$. Khi đó
$$ \mathbb{E} \lVert \Sigma_N - \Sigma \rVert \le C K^4 \Big( \sqrt{\frac{r(\Sigma)}{N}} + \frac{r(\Sigma)}{N} \Big) \lVert \Sigma \rVert . $$ {#eq:gnc-effective-rank}
:::

::: proof
*Các hàng đẳng hướng.* Cho $p$ là hạng của $\Sigma$. Viết $\Sigma = U \Lambda U^{\mathsf T}$, trong đó $\Lambda$ là một ma trận đường chéo $p \times p$ có các phần tử đường chéo dương và $U$ là một ma trận $n \times p$ với $U^{\mathsf T} U = I$. Với $x \perp U\mathbb{R}^p$, ta có $\mathbb{E} \langle X, x \rangle^2 = 0$. Vậy $X \in U \mathbb{R}^p$ hầu chắc chắn, và $X_i = U \Lambda^{1/2} Z_i$ với $Z_i = \Lambda^{-1/2} U^{\mathsf T} X_i \in \mathbb{R}^p$. Ở đây $\mathbb{E} Z_i Z_i^{\mathsf T} = I$. Với $z \in \mathbb{R}^p$, đặt $x = U \Lambda^{-1/2} z$. Khi đó $\langle Z_i, z \rangle = \langle X_i, x \rangle$ và $\langle \Sigma x, x \rangle = \lvert z \rvert^2$. Vậy @eq:gnc-relative chính là giả thiết của @lem:gnc-increments cho ma trận $A$ cỡ $N \times p$ có các hàng $Z_i$.

*Tập hợp.* Với một vectơ đơn vị $x \in \mathbb{R}^n$, đặt $z = \Lambda^{1/2} U^{\mathsf T} x$. Khi đó $\langle \Sigma_N x, x \rangle = \frac1N \lvert Az \rvert^2$ và $\langle \Sigma x, x \rangle = \lvert z \rvert^2 \le \lVert \Sigma \rVert$. Cho $T$ là tập các điểm $z$ này, và đặt $D = \sup_{z \in T} \big\lvert \lvert Az \rvert - \sqrt N \lvert z \rvert \big\rvert$. Từ $\alpha^2 - \beta^2 = (\alpha - \beta)(\alpha - \beta + 2 \beta)$ với $\alpha = \lvert Az \rvert$ và $\beta = \sqrt N \lvert z \rvert$, ta được
$$ \lVert \Sigma_N - \Sigma \rVert = \sup_{\lvert x \rvert = 1} \big\lvert \langle (\Sigma_N - \Sigma) x, x \rangle \big\rvert \le \frac1N \big( D^2 + 2 \sqrt N \, \lVert \Sigma \rVert^{1/2} D \big) . $$

*Độ rộng.* Viết $r = r(\Sigma)$, và cho $g$ là một vectơ Gauss chuẩn tắc trong $\mathbb{R}^p$. Khi đó $W = \mathbb{E} \lvert U \Lambda^{1/2} g \rvert \le ( \operatorname{tr} \Sigma )^{1/2} = ( r \, \lVert \Sigma \rVert )^{1/2}$. Theo @thm:gnc-deviation, $\mathbb{E} D^2 \le CK^4 r \lVert \Sigma \rVert$ và $\mathbb{E} D \le C K^2 (r \lVert \Sigma \rVert)^{1/2}$. Thay hai cận này vào cận của chuẩn. Hai số hạng không vượt quá $CK^4 \frac rN \lVert \Sigma \rVert$ và $CK^2 \sqrt{\frac rN} \, \lVert \Sigma \rVert$, và $K \ge 1$.
:::

::: check chk:gnc-deviation
1. Chứng minh của @lem:gnc-increments dùng giả thiết $x$ và $y$ có cùng độ dài ở đâu?
2. Cho $\Sigma = I$ trong @thm:gnc-effective-rank. Khi đó $r(\Sigma)$ bằng bao nhiêu, và cần bao nhiêu mẫu để sai số không vượt quá $\frac{1}{10}$?
:::
