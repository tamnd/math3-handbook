---
title: "Đa thức phụ trợ"
source: content/T8-diophantine-approximation/09-subspace-theorem/04-dsub-index.md
source_hash: "e195a651"
translator: agent
reviewed_by: ""
---

Trong cả mục này, $L_1, \dots, L_n$ là các dạng độc lập với hệ số đại số thực, $K$ là trường của các hệ số, $d = [K : \mathbb{Q}]$, $c \in \mathbb{R}^n$ với $\sum c_i = 0$ và $\lvert c_i\rvert \leq 1$, và $0 < \delta \leq 1$.

## Chỉ số dọc theo các siêu phẳng

Đặt $X_h = (X_{h1}, \dots, X_{hn})$ với $h = 1, \dots, m$, và cho $P$ là một đa thức theo cả $mn$ biến. Nó *thuần nhất theo từng khối với bậc $r = (r_1, \dots, r_m)$* (multihomogeneous) nếu nó thuần nhất bậc $r_h$ theo mỗi khối $X_h$. Cho $S_h \subset \mathbb{R}^n$ là các siêu phẳng qua $0$, và $w_h \notin S_h$. Khai triển
$$ P(s_1 + t_1w_1, \dots, s_m + t_mw_m) = \sum_jF_j(s)\,t_1^{j_1}\cdots t_m^{j_m} \qquad (s_h \in S_h) . $$ {#eq:dsub-expansion}

::: definition def:dsub-index-planes (Chỉ số dọc theo các siêu phẳng) {lean="none: Mathlib has no index of a polynomial"}
*Chỉ số* của $P \neq 0$ dọc theo $S = S_1 \times \dots \times S_m$ là trọng số nhỏ nhất $j_1/r_1 + \dots + j_m/r_m$ của một $j$ với $F_j \neq 0$ trên $S$.
:::

Chỉ số không phụ thuộc vào các $w_h$: việc thay $w_h$ bằng $aw_h + s'_h$ với $a \neq 0$ và $s'_h \in S_h$ biến khai triển thành các hạng tử $F_j(s + ts')\,(at)^j$. Với $n = 2$, các siêu phẳng là các đường thẳng, và chỉ số này là chỉ số của Chương 8 tại một điểm hữu tỉ (@def:drot-index).

## Phép đếm

Ta viết $P$ theo các dạng. Các tích $\prod_h\prod_iL_i(X_h)^{j_{hi}}$ với $\sum_ij_{hi} = r_h$ là một cơ sở của các đa thức thuần nhất theo từng khối với bậc $r$, nên
$$ P = \sum_Ja_J\prod_{h=1}^m\prod_{i=1}^nL_i(X_h)^{j_{hi}} , \qquad J = (j_{hi}) . $$ {#eq:dsub-in-forms}
Cho $Q_1, \dots, Q_m > 1$, đặt $E_h = r_h\log Q_h$, $\Lambda = \min_hE_h$, và giả sử $\beta_h = E_h/\Lambda \leq \rho$ với mọi $h$. Đặt $\beta = \sum\beta_h$, nên $\beta \geq m$, và
$$ T_i(J) = \sum_{h=1}^m\beta_h\Bigl(\frac{j_{hi}}{r_h} - \frac1n\Bigr) . $$
Nếu $\lvert L_i(x_h)\rvert \leq Q_h^{c_i}$ với mọi $h$ và $i$, thì tích các dạng trong hạng tử của $J$ tại $(x_1, \dots, x_m)$ có giá trị tuyệt đối không quá $\prod_hQ_h^{\sum_ic_ij_{hi}} = \exp(\Lambda\sum_ic_iT_i(J))$, vì $\sum_ic_i = 0$. Chỉ có ít $J$ có $\lvert T_i(J)\rvert$ lớn, và bất đẳng thức Chebyshev đủ để chứng tỏ điều đó.

Lấy $J$ ngẫu nhiên, với phân phối đều trên mọi $J$, nên các khối độc lập. Với $i$ cố định, kỳ vọng của $j_{hi}$ là $r_h/n$ theo tính đối xứng, nên $Y_h = \beta_h(j_{hi}/r_h - \frac1n)$ có kỳ vọng $0$. Các giá trị của nó nằm trong một khoảng có độ dài $\beta_h$, cách điểm giữa không quá $\beta_h/2$, nên phương sai của nó không quá $\beta_h^2/4$. Vì $T_i = \sum_hY_h$, phương sai của $T_i$ không quá $\frac14\sum\beta_h^2 \leq \frac14\rho\beta$. Với $\beta \geq m$, ta được với mỗi dạng $L_i$
$$ \operatorname{P}(\lvert T_i(J)\rvert > \varepsilon\beta) \leq \frac{\rho\beta}{4\varepsilon^2\beta^2} \leq \frac\rho{4\varepsilon^2m} . $$ {#eq:dsub-count}
Bất đẳng thức Hoeffding [@hoeffding1963], trường hợp tổng quát của cận trong @lem:drot-counting, cho một tỉ lệ nhỏ theo hàm mũ, nhưng ta không cần đến nó.

## Đa thức

::: proposition prop:dsub-polynomial (Đa thức phụ trợ) {lean="none: Mathlib has no Siegel lemma over a number field"}
Cho $\varepsilon > 0$ và $nd\rho \leq 2\varepsilon^2m$. Có một số $C \geq 1$ chỉ phụ thuộc vào các dạng, và một đa thức $P \neq 0$ có hệ số nguyên, thuần nhất theo từng khối với bậc $r$, sao cho

1. ta có $a_J = 0$ với mỗi $J$ có $\lvert T_i(J)\rvert > \varepsilon\beta$ với một $i$ nào đó;
2. ta có $H(P) \leq C^{r_1 + \dots + r_m}$ và $\lvert a_J\rvert \leq C^{r_1 + \dots + r_m}$ với mọi $J$.
:::

::: proof
Các ẩn là các hệ số của $P$, mỗi đơn thức một ẩn. Số ẩn là $N = \prod_h\binom{r_h + n - 1}{n - 1}$, cũng là số các $J$, và $N \leq 2^{n(r_1 + \dots + r_m)}$. Các điều kiện là $a_J = 0$ với các $J$ xấu. Theo @eq:dsub-count, có không quá $\rho N/(4\varepsilon^2m)$ điều kiện với mỗi dạng trong $n$ dạng, nên có tất cả không quá $N/(2d)$ điều kiện.

Gọi $\mu_{ki}$ là các phần tử của $M^{-1}$, và $b \geq 1$ là một số nguyên sao cho mọi $b\mu_{ki}$ là số nguyên đại số. Hệ số $a_J$ là hệ số của $\prod Y_{hi}^{j_{hi}}$ trong $P$ tại $X_{hk} = \sum_i\mu_{ki}Y_{hi}$. Một đơn thức của $P$ trở thành một tích của $\sum r_h$ tổng, mỗi tổng có $n$ hạng tử. Vậy $b^{\sum r_h}a_J$ là một dạng tuyến tính theo các hệ số của $P$. Các hệ số của dạng này thuộc vành các số nguyên của $K$, và các liên hợp của chúng không quá $A^{\sum r_h}$, trong đó $A = nb\max\lvert\sigma(\mu_{ki})\rvert$ lấy trên mọi liên hợp $\sigma$.

Hệ có $N$ ẩn và $M' \leq N/(2d)$ phương trình, nên $dM' \leq N/2$ và $dM'/(N - dM') \leq 1$. Bổ đề Siegel trên $K$ (@cor:dgsc-siegel-number-field) cho các hệ số nguyên, không đồng thời bằng $0$, với $H(P) \leq c_KNA^{\sum r_h} \leq (c_K2^nA)^{\sum r_h}$. Cũng khai triển này chặn mỗi $\lvert a_J\rvert$ bởi $N\,(n\max\lvert\mu_{ki}\rvert)^{\sum r_h}H(P)$. Lấy $C$ là số lớn hơn trong hai hằng số.
:::

## Sự triệt tiêu trên các mặt phẳng

::: lemma lem:dsub-vanishing (Đa thức triệt tiêu trên các mặt phẳng) {lean="none: Mathlib has no index of a polynomial"}
Cho $\varepsilon = \delta/(4n)$, cho $P$ như trong @prop:dsub-polynomial, và $\theta = \delta m/(8\rho)$. Với mỗi $h$, cho $\lambda_{n-1}(Q_h) \leq Q_h^{-\delta}$ đối với vật lồi $\Pi_c(Q_h)$, và gọi $S_h$ là không gian sinh bởi các vectơ $v_{h1}, \dots, v_{h,n-1}$ đạt $n - 1$ cực tiểu đầu tiên. Có một số $C'$, chỉ phụ thuộc vào các dạng và $\delta$, sao cho nếu $C' < Q_1 \leq Q_h$ với mọi $h$, thì $P$ có chỉ số ít nhất là $\theta$ dọc theo $S_1 \times \dots \times S_m$.
:::

::: proof
Với mỗi $h$, chọn một vectơ $w_h \notin S_h$ của cơ sở chính tắc. Đặt $X_h = \sum_ky_{hk}v_{hk} + t_hw_h$ trong @eq:dsub-expansion. Kết quả $G(y, t)$ có hệ số nguyên, và hệ số của $t^j$ là $F_j$ theo các tọa độ $y$. Ta chứng tỏ rằng mỗi hệ số của $G$ tại $t^j$ có trọng số nhỏ hơn $\theta$ đều có giá trị tuyệt đối nhỏ hơn $1$, nên nó bằng $0$.

Viết $L_i(X_h) = Q_h^{c_i}(\sum_ky_{hk}u_{hik} + t_hz_{hi})$. Khi đó $\lvert u_{hik}\rvert \leq Q_h^{-\delta}$ theo cách chọn các $v_{hk}$, và $\lvert z_{hi}\rvert \leq A'Q_h$ với một hằng số $A'$, vì $\lvert c_i\rvert \leq 1$. Khai triển tích các dạng trong hạng tử của $J$ trong @eq:dsub-in-forms. Hệ số của tích này tại $y^\mu t^j$ có giá trị tuyệt đối không quá
$$ (nA')^{\sum r_h}\exp\Bigl(\Lambda\sum_ic_iT_i(J)\Bigr)\prod_hQ_h^{-\delta r_h}\prod_hQ_h^{2j_h} . $$
Ba thừa số sau thừa số đầu tiên lần lượt không quá $e^{\Lambda n\varepsilon\beta}$, $e^{-\Lambda\delta\beta}$ và $e^{2\Lambda\rho\theta}$, vì $a_J \neq 0$ chỉ với các $J$ tốt, $\sum_hE_h = \Lambda\beta$, và $\sum_hj_hE_h/r_h \leq \rho\Lambda\sum j_h/r_h < \rho\Lambda\theta$. Ở đây $n\varepsilon\beta = \frac{\delta\beta}4$ và $2\rho\theta = \frac{\delta m}4 \leq \frac{\delta\beta}4$. Vậy tích không quá $e^{-\Lambda\delta\beta/2} = \prod_hQ_h^{-\delta r_h/2}$.

Có $N \leq 2^{n\sum r_h}$ hạng tử, và $\lvert a_J\rvert \leq C^{\sum r_h}$. Vậy hệ số của $G$ có giá trị tuyệt đối không quá $(2^nCnA')^{\sum r_h}\,Q_1^{-\delta\sum r_h/2}$. Cận này nhỏ hơn $1$ với $Q_1 > C' = (2^nCnA')^{2/\delta}$.
:::

::: check chk:dsub-index
1. Với $n = 2$, $m = 1$ và $L_1 = x_1$, $L_2 = x_2$, những $J$ nào là xấu với $\varepsilon = \frac14$ và $r_1 = 8$?
2. Vì sao có thể chặn hệ số của $G$ bằng một lũy thừa của $Q_1$, không cần các $Q_h$ khác?
3. Chứng minh của @lem:dsub-vanishing dùng $\lambda_{n-1}(Q_h) \leq Q_h^{-\delta}$, chứ không chỉ $\lambda_1(Q_h) \leq Q_h^{-\delta}$, ở chỗ nào?
:::
