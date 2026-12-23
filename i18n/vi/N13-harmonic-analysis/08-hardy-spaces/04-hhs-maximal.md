---
title: "Hàm cực đại quyết định"
source: content/N13-harmonic-analysis/08-hardy-spaces/04-hhs-maximal.md
source_hash: "93200aa8"
translator: agent
reviewed_by: ""
---

Làm sao thấy được $f \in L^1(\mathbb{R}^n)$ thuộc $H^1$ nếu không có nguyên tử nào cho trước? @lem:hhs-dyadic dùng các trung bình $|f_R|$, trong đó $f$ có thể tự khử. Với toàn bộ $\mathbb{R}^n$ ta lấy các trung bình với hàm trọng trơn ở mọi tỉ lệ.

Cho $L = 3n + 2$. Với $\varphi \in C^\infty(\mathbb{R}^n)$ cho
$$ \lVert \varphi \rVert_{(L)} = \max_{|\gamma| \le L} \sup_x \, (1 + |x|)^L \, |\partial^\gamma \varphi(x)| . $$ {#eq:hhs-weight-size}
Số này hữu hạn với mỗi hàm Schwartz.

::: definition def:hhs-grand (Hàm cực đại lớn) {lean="none: Mathlib has no maximal functions over families of kernels"}
Với $f \in L^1(\mathbb{R}^n)$ **hàm cực đại lớn** là
$$ \mathcal{G} f(x) = \sup \{ |f * \varphi_t(x)| : t > 0, \; \varphi \in C^\infty(\mathbb{R}^n), \; \lVert \varphi \rVert_{(L)} \le 1 \} . $$ {#eq:hhs-grand}
Với một hàm $\Phi \in C^\infty(\mathbb{R}^n)$ có $\lVert \Phi \rVert_{(L)} < \infty$ và $\int \Phi \, dx = 1$, cho $M_\Phi f(x) = \sup_{t > 0} |f * \Phi_t(x)|$.
:::

Mỗi $f * \varphi_t$ liên tục, vì $f \in L^1$ và $\varphi_t$ bị chặn và liên tục đều. Vậy $\{\mathcal{G} f > \alpha\}$ là một hợp của các tập mở, và $\mathcal{G} f$ là một hàm Borel. Điều này cũng đúng với $M_\Phi f$. Theo @thm:hmx-majorant, cả hai không quá $C Mf$. Vì $f * \Phi_t \to f$ trong $L^1$ khi $t \to 0$, có một dãy hội tụ hầu khắp nơi, và
$$ |f| \le M_\Phi f \le \lVert \Phi \rVert_{(L)} \, \mathcal{G} f \qquad \text{hầu khắp nơi.} $$ {#eq:hhs-below}

::: theorem thm:hhs-maximal (Các hàm cực đại và $H^1$) {lean="none: new; Mathlib has no Hardy spaces of functions on the space"}
Cho $f \in L^1(\mathbb{R}^n)$, và cho $\Phi$ như trong @def:hhs-grand. Các điều sau tương đương.

1. $f \in H^1(\mathbb{R}^n)$.
2. $M_\Phi f \in L^1(\mathbb{R}^n)$.
3. $\mathcal{G} f \in L^1(\mathbb{R}^n)$.

Các số $\lVert f \rVert_{H^1}$, $\lVert M_\Phi f \rVert_1$ và $\lVert \mathcal{G} f \rVert_1$ tương đương, với các hằng số chỉ phụ thuộc vào $n$ và $\Phi$.
:::

Vậy một nhân $\Phi$ là đủ, và mọi $\Phi$ cho cùng một không gian. Ta chứng minh $1 \Rightarrow 3$, $2 \Rightarrow 3$ và $3 \Rightarrow 1$, còn $3 \Rightarrow 2$ là @eq:hhs-below. Trong mục này $C$ chỉ phụ thuộc vào $n$ và $\Phi$.

::: proof
*$1 \Rightarrow 3$.* Cho $a$ là một nguyên tử trên $Q$ có tâm $z$, và cho $\lVert \varphi \rVert_{(L)} \le 1$. Vì $\lVert \varphi \rVert_1 \le C$, ta có $|a * \varphi_t| \le \frac{C}{|Q|}$. Cho $x \notin Q^*$. Mỗi điểm $w$ trên một đoạn từ $x - z$ tới $x - y$ với $y \in Q$ có $|w| \ge \frac12 |x - z|$, và $|\nabla \varphi_t(w)| \le C t^{-n-1} (1 + |w| / t)^{-n-1} \le C |w|^{-n-1}$. Vì $\int a = 0$,
$$ |a * \varphi_t(x)| = \Big| \int_Q a(y) \big( \varphi_t(x - y) - \varphi_t(x - z) \big) \, dy \Big| \le C \, \frac{\ell(Q)}{|x - z|^{n+1}} . $$ {#eq:hhs-atom-grand}
Ta lấy tích phân cận thứ nhất trên $Q^*$ và cận thứ hai ở ngoài, và được $\lVert \mathcal{G} a \rVert_1 \le C$. Nếu $f = \sum_j c_j a_j$ trong $L^1$, thì $f * \varphi_t = \sum_j c_j \, a_j * \varphi_t$ tại mỗi điểm. Vậy $\mathcal{G} f \le \sum_j |c_j| \, \mathcal{G} a_j$ và $\lVert \mathcal{G} f \rVert_1 \le C \sum_j |c_j|$.
:::

## Từ một nhân tới mọi nhân

::: lemma lem:hhs-one-kernel (Một nhân kiểm soát mọi nhân) {lean="none: new; Mathlib has no maximal functions over families of kernels"}
Cho $f \in L^1(\mathbb{R}^n)$. Với mỗi $x \in \mathbb{R}^n$
$$ \mathcal{G} f(x) \le C \, \big( M \big( (M_\Phi f)^{1/2} \big)(x) \big)^2 . $$ {#eq:hhs-one-kernel}
:::

Nếu $M_\Phi f \in L^1$, thì $(M_\Phi f)^{1/2} \in L^2$, và $M$ bị chặn trên $L^2$. Vậy theo @prop:ldiff-maximal-lp bổ đề cho $\lVert \mathcal{G} f \rVert_1 \le C \lVert M_\Phi f \rVert_1$, tức là $2 \Rightarrow 3$.

Ý tưởng là viết mỗi $\varphi$ thành tổng của các tích chập với $\Phi$ ở những tỉ lệ nhỏ, cùng với các hàm trọng giảm nhanh.

::: proof
Cho $N = 2n + 1$.

*Bước 1: một phân tích của $\varphi$.* Cho $\lVert \varphi \rVert_{(L)} < \infty$. Ta chứng minh rằng có các hàm $\eta^k$ sao cho
$$ \varphi = \sum_{k=0}^\infty \eta^k * \Phi_{2^{-k}} , \qquad |\eta^k(x)| \le C \, \lVert \varphi \rVert_{(L)} \, 2^{-kN} (1 + |x|)^{-N} , $$ {#eq:hhs-kernel-sum}
trong đó chuỗi hội tụ đều. Vì $(1 + |x|)^N |\Phi|$ khả tích, $\hat\Phi$ có các đạo hàm liên tục và bị chặn tới cấp $N$. Ngoài ra $\hat\Phi(0) = 1$, nên $|\hat\Phi| \ge \frac12$ trên một hình cầu $|\xi| \le \rho$ nào đó. Cho $\psi_0 \in C_c^\infty$ bằng $1$ với $|\xi| \le \frac\rho2$ và bằng $0$ với $|\xi| \ge \rho$, và cho $\psi_k(\xi) = \psi_0(2^{-k} \xi) - \psi_0(2^{1-k} \xi)$ với $k \ge 1$. Khi đó $\sum_k \psi_k = 1$. Định nghĩa $\eta^k$ bởi $\widehat{\eta^k}(\xi) = \psi_k(\xi) \, \hat\varphi(\xi) / \hat\Phi(2^{-k} \xi)$.

Trên giá của $\psi_k$ mẫu số ít nhất bằng $\frac12$, và $\psi_k$ và $\hat\Phi(2^{-k} \xi)$ có các đạo hàm bị chặn đều theo $k$. Với $|\gamma| \le N$ và $|\beta| \le L$, hàm $\partial^\beta (x^\gamma \varphi)$ không quá $C \lVert \varphi \rVert_{(L)} (1 + |x|)^{N - L}$. Hàm này khả tích, vì $L - N = n + 1$. Vậy $|\partial^\gamma \hat\varphi(\xi)| \le C \lVert \varphi \rVert_{(L)} (1 + |\xi|)^{-L}$. Với $k \ge 1$ ta có $|\xi| \ge \frac14 \rho \, 2^k$ trên giá của $\psi_k$, và độ đo của giá không quá $C 2^{kn}$. Do đó $\int |\partial^\gamma \widehat{\eta^k}| \, d\xi \le C \lVert \varphi \rVert_{(L)} 2^{-k(L-n)} \le C \lVert \varphi \rVert_{(L)} 2^{-kN}$ với mọi $|\gamma| \le N$. Theo công thức nghịch đảo Fourier, điều này chặn $|x^\gamma \eta^k(x)|$, và ta có cận trong @eq:hhs-kernel-sum. Vậy chuỗi hội tụ đều và hội tụ trong $L^1$. Tổng của nó có biến đổi $\sum_k \psi_k \hat\varphi = \hat\varphi$, nên tổng là $\varphi$.

*Bước 2: một đại lượng hữu hạn.* Với $x$ và $t > 0$ cố định, cho
$$ \Lambda = \sup_{y \in \mathbb{R}^n, \, k \ge 0} |f * \Phi_{2^{-k} t}(x - y)| \, 2^{-kN} \, \Big( 1 + \frac{|y|}{t} \Big)^{-N} . $$
Vì $|f * \Phi_{2^{-k} t}| \le C (2^{-k} t)^{-n} \lVert f \rVert_1$ và $N > n$, $\Lambda$ hữu hạn. Cho $h = (M_\Phi f)^{1/2}$. Vì $M_\Phi f \le C Mf$, $h$ khả tích địa phương theo @thm:ldiff-maximal-inequality và @prop:hmx-kolmogorov. Ta viết $w_k = f * \Phi_{2^{-k} t}$. Ta tách riêng một nửa số mũ, và với mọi $y$ và $k$ ta được
$$ |w_k(x - y)| \, 2^{-kN} \Big( 1 + \frac{|y|}{t} \Big)^{-N} \le \Lambda^{1/2} \; h(x - y) \; 2^{-kN/2} \Big( 1 + \frac{|y|}{t} \Big)^{-N/2} . $$ {#eq:hhs-half}

*Bước 3: một cận của $\Lambda$ bởi chính nó.* Ta dùng @eq:hhs-kernel-sum cho $\varphi = \Phi$ ở tỉ lệ $2^{-j} t$ và tại điểm $x - y$. Với phép thế $u = y + v$ trong tích chập,
$$ |w_j(x - y)| \le C \sum_{k=0}^\infty 2^{-kN} \int \frac{2^{jn}}{t^n} \Big( 1 + \frac{2^j |u - y|}{t} \Big)^{-N} |w_{j+k}(x - u)| \, du . $$
Ta nhân với $2^{-jN} (1 + |y| / t)^{-N}$. Vì $(1 + |y| / t)(1 + 2^j |u - y| / t) \ge 1 + |u| / t$, @eq:hhs-half với $j + k$ và $u$ cho
$$ |w_j(x - y)| \, 2^{-jN} \Big( 1 + \frac{|y|}{t} \Big)^{-N} \le C \Lambda^{1/2} \sum_{k=0}^\infty 2^{jn - (j + k)N/2} \int t^{-n} \Big( 1 + \frac{|u|}{t} \Big)^{-N/2} h(x - u) \, du . $$
Vì $\frac N2 > n$, các lũy thừa của $2$ có tổng không quá $C$, đều theo $j$. Hàm $(1 + |u|)^{-N/2}$ xuyên tâm, giảm và khả tích. Vậy theo @thm:hmx-majorant tích phân không quá $C \, Mh(x)$. Lấy cận trên đúng theo $y$ và $j$, ta được $\Lambda \le C \Lambda^{1/2} Mh(x)$. Vì $\Lambda < \infty$, ta có thể chia, và $\Lambda \le C (Mh(x))^2$.

*Bước 4: mọi nhân.* Cho $\lVert \varphi \rVert_{(L)} \le 1$. Ta dùng @eq:hhs-kernel-sum cho $\varphi$ ở tỉ lệ $t$ và tại điểm $x$. Cũng bằng cách đó, với $j = 0$ và $y = 0$, $|f * \varphi_t(x)| \le C \Lambda^{1/2} Mh(x) \le C (Mh(x))^2$.
:::

## Cắt một hàm thành các nguyên tử

Để có $3 \Rightarrow 1$, ta phỏng theo chứng minh của @lem:hhs-dyadic. Các tập mở $O_k = \{\mathcal{G} f > 2^k\}$ không có sẵn các hình lập phương. Vậy ta chia chúng thành các hình lập phương, và dùng các hàm trơn thay cho các hàm chỉ thị của các hình lập phương.

::: lemma lem:hhs-whitney (Các hình lập phương Whitney) {lean="none: Mathlib has no decomposition into Whitney cubes"}
Cho $O \subset \mathbb{R}^n$ là tập mở, khác rỗng và khác $\mathbb{R}^n$. Có các hình lập phương nhị phân rời nhau $Q_1, Q_2, \dots$ có hợp là $O$ và có các tính chất sau. Cho $d_j$ là đường kính của $Q_j$ và $\ell_j$ là cạnh của nó.

1. Với $x \in \frac54 Q_j$, khoảng cách từ $x$ tới $\mathbb{R}^n \setminus O$ nằm giữa $3 d_j$ và $12 d_j$. Mỗi $x \in O$ nằm trong không quá $C_n$ hình lập phương trong số các $\frac54 Q_j$.
2. Có các hàm $\eta_j \in C_c^\infty(\frac54 Q_j)$ với $0 \le \eta_j \le 1$, $\sum_j \eta_j = 1$ trên $O$, $\int \eta_j \ge \frac{1}{C_n} |Q_j|$ và $|\partial^\gamma \eta_j| \le C_{n, \gamma} \, \ell_j^{-|\gamma|}$.
:::

::: proof
*Phần 1.* Cho $E = \mathbb{R}^n \setminus O$. Ta lấy các hình lập phương nhị phân tối đại $Q$ trong $O$ có $\operatorname{dist}(Q, E) \ge 4 \operatorname{diam} Q$. Mỗi $x \in O$ nằm trong một hình lập phương nhỏ loại này, và đường kính của các hình lập phương như vậy tại $x$ không quá $\frac14 \operatorname{dist}(x, E)$. Vậy các hình lập phương tối đại tồn tại, rời nhau và có hợp là $O$. Cha $Q'$ của $Q_j$ có đường kính $2 d_j$ và có $\operatorname{dist}(Q', E) < 8 d_j$. Vậy mỗi điểm của $Q'$ cách $E$ một khoảng nhỏ hơn $10 d_j$. Một điểm $x \in \frac54 Q_j$ cách $Q_j$ không quá $\frac18 d_j$, và khoảng cách $D$ từ nó tới $E$ nằm giữa $(4 - \frac18) d_j$ và $(10 + \frac18) d_j$.

Nếu $x \in \frac54 Q_j$, thì $\frac{D}{12} \le d_j \le \frac D3$. Vậy $Q_j$ nằm trong hình cầu bán kính $D$ quanh $x$, và $|Q_j| \ge c_n D^n$. Các $Q_j$ rời nhau, nên có không quá $C_n$ hình lập phương như vậy.

*Phần 2.* Cho $\theta \in C_c^\infty$ với $0 \le \theta \le 1$ bằng $1$ trên hình lập phương $q$ có tâm $0$ và cạnh $1$, và bằng $0$ ở ngoài $\frac65 q$. Cho $\theta_j(x) = \theta((x - z_j) / \ell_j)$ với $z_j$ là tâm của $Q_j$, và $\eta_j = \theta_j / \sum_i \theta_i$ trên $O$. Theo phần 1, $1 \le \sum_i \theta_i \le C_n$ trên $O$. Nếu $\frac54 Q_i$ và $\frac54 Q_j$ gặp nhau, thì $d_i \le 4 d_j$ và $d_j \le 4 d_i$. Vậy mọi số hạng có các đạo hàm với cận $C \ell_j^{-|\gamma|}$ trên $\frac54 Q_j$, và thương cũng có cận như thế. Trên $Q_j$ ta có $\eta_j \ge \frac{1}{C_n}$.
:::

::: proof (Chứng minh của @thm:hhs-maximal)
*$3 \Rightarrow 1$.* Cho $\mathcal{G} f \in L^1$. Với $k \in \mathbb{Z}$, tập $O_k = \{\mathcal{G} f > 2^k\}$ là mở và có $|O_k| \le 2^{-k} \lVert \mathcal{G} f \rVert_1 < \infty$. Nếu $O_k$ khác rỗng, cho $Q_{k,j}$ và $\eta_{k,j}$ là các hình lập phương và các hàm của nó từ @lem:hhs-whitney (@fig:hhs-levels).

*Các trung bình.* Cho $\eta = \eta_{k,j}$, và cho $\zeta$ là $1$ hoặc là một hàm $\eta_{k-1,i}$. Khi đó
$$ \Big| \frac{\int f \eta \zeta \, dx}{\int \eta \, dx} \Big| \le C \, 2^k . $$ {#eq:hhs-means}
Để thấy điều này, chọn $x_0 \notin O_k$ cách $Q_{k,j}$ không quá $12 d$, trong đó $d$ là đường kính của $Q_{k,j}$ và $\ell$ là cạnh của nó. Thương là $f * \varphi_\ell(x_0)$ với $\varphi(v) = \ell^n \, (\eta \zeta)(x_0 - \ell v) / \int \eta$. Hàm $\varphi$ này bằng $0$ ở ngoài một hình cầu có bán kính chỉ phụ thuộc vào $n$. Nếu $\frac54 Q_{k,j}$ và $\frac54 Q_{k-1,i}$ gặp nhau tại $x$, thì $O_k \subseteq O_{k-1}$ cho
$$ 3 d \le \operatorname{dist}(x, \mathbb{R}^n \setminus O_k) \le \operatorname{dist}(x, \mathbb{R}^n \setminus O_{k-1}) \le 12 \operatorname{diam} Q_{k-1,i} . $$ {#eq:hhs-sizes}
Vậy $\ell \le 4 \ell(Q_{k-1,i})$, và các đạo hàm của $\zeta$ cũng không quá $C \ell^{-|\gamma|}$. Do đó $\lVert \varphi \rVert_{(L)} \le C$, và thương không quá $C \mathcal{G} f(x_0) \le C 2^k$.

*Các phần tốt.* Cho $c_{k,j} = \int f \eta_{k,j} / \int \eta_{k,j}$ và $b_{k,j} = (f - c_{k,j}) \eta_{k,j}$, nên $\int b_{k,j} = 0$. Cho
$$ g_k = f - \sum_j b_{k,j} = f \, 1_{\mathbb{R}^n \setminus O_k} + \sum_j c_{k,j} \, \eta_{k,j} . $$ {#eq:hhs-good}
Theo @eq:hhs-below và @eq:hhs-means, $|g_k| \le C 2^k$ hầu khắp nơi. Nếu $O_k$ rỗng thì $g_k = f$. Vậy $g_k \to 0$ đều khi $k \to -\infty$. Các $O_k$ giảm dần và $|O_k| \to 0$ khi $k \to \infty$, nên $g_k \to f$ hầu khắp nơi. Do đó $f = \sum_{k \in \mathbb{Z}} (g_{k+1} - g_k)$ hầu khắp nơi.

*Chia các hiệu.* Ta có $g_{k+1} - g_k = \sum_j b_{k,j} - \sum_i b_{k+1,i}$. Một mảnh $b_{k+1,i}$ có thể gặp nhiều hình lập phương ở mức $k$. Vì $\sum_j \eta_{k,j} = 1$ trên $O_{k+1}$, mảnh này là $\sum_j b_{k+1,i} \eta_{k,j}$. Các số hạng này không nhất thiết có tích phân $0$, nên ta hiệu chỉnh chúng bằng các số
$$ c_{k,j,i} = \frac{\int b_{k+1,i} \, \eta_{k,j} \, dx}{\int \eta_{k+1,i} \, dx} , \qquad \sum_j c_{k,j,i} = \frac{\int b_{k+1,i} \, dx}{\int \eta_{k+1,i} \, dx} = 0 . $$
Cho
$$ A_{k,j} = b_{k,j} - \sum_i \big( b_{k+1,i} \, \eta_{k,j} - c_{k,j,i} \, \eta_{k+1,i} \big) . $$ {#eq:hhs-pieces}
Vì $\sum_j |c_{k,j,i}| \int \eta_{k+1,i} \le \int |b_{k+1,i}|$ và $\sum_i \int |b_{k+1,i}| \, dx \le \int_{O_{k+1}} |f| \, dx + C 2^k |O_{k+1}| < \infty$, chuỗi kép theo $i$ và $j$ hội tụ tuyệt đối trong $L^1$. Vậy $\int A_{k,j} = 0$, các số hạng hiệu chỉnh khử nhau trong tổng theo $j$ do $\sum_j c_{k,j,i} = 0$, và $\sum_j A_{k,j} = g_{k+1} - g_k$.

*Giá và độ lớn.* Số $c_{k,j,i}$ bằng $0$ nếu $\frac54 Q_{k,j}$ và $\frac54 Q_{k+1,i}$ không gặp nhau. Nếu chúng gặp nhau, @eq:hhs-sizes cho thấy cạnh của $Q_{k+1,i}$ không quá $4$ lần cạnh của $Q_{k,j}$. Vậy $A_{k,j} = 0$ ở ngoài $12 Q_{k,j}$. Trong $A_{k,j}$, mọi số hạng có $f$ ở trong $O_{k+1}$ khử nhau:
$$ A_{k,j} = f \, 1_{\mathbb{R}^n \setminus O_{k+1}} \, \eta_{k,j} - c_{k,j} \, \eta_{k,j} + \sum_i \big( c_{k+1,i} \, \eta_{k,j} + c_{k,j,i} \big) \, \eta_{k+1,i} . $$
Ở ngoài $O_{k+1}$ ta có $|f| \le C 2^{k+1}$. Theo @eq:hhs-means ở mức $k + 1$, $|c_{k+1,i}| \le C 2^k$ và $|c_{k,j,i}| \le C 2^k$. Vậy $|A_{k,j}| \le C 2^k$.

*Tổng.* Do đó $A_{k,j}$ là $C 2^k |Q_{k,j}|$ nhân với một nguyên tử trên $12 Q_{k,j}$. Tổng các hệ số là
$$ C \sum_{k \in \mathbb{Z}} 2^k \sum_j |Q_{k,j}| = C \sum_{k \in \mathbb{Z}} 2^k |O_k| = C \int \sum_{k \, : \, 2^k < \mathcal{G} f(x)} 2^k \, dx \le 2C \, \lVert \mathcal{G} f \rVert_1 . $$
Vậy chuỗi của tất cả các $A_{k,j}$ hội tụ trong $L^1$. Tổng của nó là $f$, và $\lVert f \rVert_{H^1} \le C \lVert \mathcal{G} f \rVert_1$.
:::

::: figure fig:hhs-levels {fig=n13-hhs-levels width=0.95}
Một hàm $f$ trên mặt phẳng, và các tập mà ở đó một hàm cực đại của $f$ lớn hơn $2^k$ và lớn hơn $2^{k+1}$ với $k = -3$. Một tập hữu hạn các nhân trơn thay cho mọi $\varphi_t$ trong @eq:hhs-grand. Các hình vuông là các hình vuông nhị phân tối đại có $\operatorname{dist}(Q, E) \ge \operatorname{diam} Q$, trong đó $E$ là phần bù, và có cạnh ít nhất bằng $\frac{1}{16}$. Với thừa số $4$ của chứng minh, chúng sẽ quá nhỏ để nhìn thấy.
:::

::: check chk:hhs-maximal
1. Hàm $\mathcal{G} f(x)$ giảm nhanh đến mức nào với $f = 1_{[0, 1]} - 1_{[1, 2]}$ khi $|x| \to \infty$?
2. Chứng minh của @lem:hhs-one-kernel dùng $f \in L^1$ ở đâu?
3. Vì sao ta cần các số $c_{k,j,i}$ trong @eq:hhs-pieces?
:::
