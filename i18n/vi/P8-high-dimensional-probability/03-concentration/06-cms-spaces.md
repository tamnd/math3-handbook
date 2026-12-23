---
title: "Các không gian khác"
source: content/P8-high-dimensional-probability/03-concentration/06-cms-spaces.md
source_hash: "1f7f4201"
translator: agent
reviewed_by: ""
---

Hai phương pháp khác cho sự tập trung trên nhiều không gian hơn: tính độc lập, và các ánh xạ Lipschitz từ không gian Gauss.

## Hình lập phương của các dấu

Trên $\{-1, 1\}^n$, khoảng cách Hamming $d_H(x, y)$ là số tọa độ mà tại đó $x$ và $y$ khác nhau. Cho $X = (\varepsilon_1, \ldots, \varepsilon_n)$ là một vectơ gồm các dấu ngẫu nhiên độc lập, tức là một điểm ngẫu nhiên có phân phối đều trên hình lập phương.

::: proposition prop:cms-cube (Hình lập phương với khoảng cách Hamming) {lean="none: Mathlib có khoảng cách Hamming, nhưng không có cận này"}
Cho $f : \{-1, 1\}^n \to \mathbb{R}$ là $1$-Lipschitz đối với $d_H$. Khi đó với mọi $s \ge 0$
$$ \mathbb{P}\big( f(X) - \mathbb{E} f(X) \ge s \big) \le e^{-s^2/(2n)} . $$ {#eq:cms-cube}
Nếu $A \subseteq \{-1, 1\}^n$ có ít nhất một nửa số điểm thì
$$ \mathbb{P}\big( d_H(X, A) \ge s \big) \le \exp\Big( -\frac{(s - \sqrt{2n\log2})^2}{2n} \Big) \qquad (s \ge \sqrt{2n\log2}) . $$ {#eq:cms-cube-sets}
:::

::: proof
Nếu $x$ và $y$ chỉ khác nhau ở tọa độ thứ $k$ thì $\lvert f(x) - f(y) \rvert \le 1$. Vậy khi $s > 0$, @eq:cms-cube là phần 2 của @prop:mart-azuma với $c_k = 1$, và khi $s = 0$ thì @eq:cms-cube là tầm thường. Với các tập, lấy $f(x) = d_H(x, A)$ và $\kappa = \mathbb{E} f(X)$, như trong @sec:cms-isoperimetry. Đuôi dưới cho $\frac12 \le \mathbb{P}(f(X) - \kappa \le -\kappa) \le e^{-\kappa^2/(2n)}$, nên $\kappa \le \sqrt{2n\log2}$. Đuôi trên cho @eq:cms-cube-sets.
:::

Khoảng cách giữa hai điểm điển hình gần bằng $\frac n2$. Nhưng với mọi tập có một nửa số điểm, gần như mọi điểm đều cách tập đó một khoảng có cỡ không quá $\sqrt n$. Hàm $f(x) = \frac12 \sum x_i$ có độ lệch chuẩn $\frac12 \sqrt n$, nên cỡ này là đúng. @exr:mart-mcdiarmid cải thiện số mũ thành $2s^2/n$.

Khoảng cách Euclid trên hình lập phương là $\lvert x - y \rvert = 2 \sqrt{d_H(x, y)}$. Một hàm $1$-Lipschitz đối với khoảng cách này là $2$-Lipschitz đối với $d_H$, nên @eq:cms-cube cho phép các dao động cỡ $\sqrt n$. Trong không gian Gauss, các dao động bị chặn. Chương 4 tìm hiểu khi nào các dao động bị chặn trên hình lập phương.

## Ảnh của không gian Gauss

Một ánh xạ Lipschitz không thể phá hủy sự tập trung, vì nó đưa các điểm gần nhau đến các điểm gần nhau.

::: proposition prop:cms-lipschitz-image (Ảnh Lipschitz) {lean="none: dùng hàm tập trung"}
1. Cho $(T, d, \mu)$ và $(T', d', \mu')$ là hai không gian mêtric với các độ đo xác suất, cho $F : T \to T'$ là $L$-Lipschitz với $L > 0$, và cho $\mu'$ là ảnh của $\mu$ qua $F$. Khi đó các hàm tập trung thỏa mãn $\alpha'(t) \le \alpha(t/L)$.
2. Phân phối đều trên $[0, 1]^n$ là ảnh của $\gamma^n$ qua một ánh xạ $\frac1{\sqrt{2\pi}}$-Lipschitz. Nếu $U$ có phân phối này và $f : [0, 1]^n \to \mathbb{R}$ là $1$-Lipschitz thì $\mathbb{P}(f(U) - \mathbb{E} f(U) \ge t) \le e^{-4t^2/\pi}$ với $t \ge 0$.
3. Phân phối đều trên hình cầu đơn vị của $\mathbb{R}^n$ là ảnh của $\gamma^n$ qua một ánh xạ $\sqrt{e/n}$-Lipschitz. Nếu $U$ có phân phối này và $f$ là $1$-Lipschitz trên hình cầu thì $\mathbb{P}(f(U) - \mathbb{E} f(U) \ge t) \le \exp\big( -\frac{2nt^2}{e\pi^2} \big)$ với $t \ge 0$.
:::

::: proof
1. Cho $\mu'(A) \ge \frac12$ và đặt $D = F^{-1}(A)$, nên $\mu(D) \ge \frac12$. Nếu $x \in D_{t/L}$ thì có một $y \in D$ với $d(x, y) < t/L$. Khi đó $d'(F(x), F(y)) < t$, nên $F(x) \in A_t$. Vậy $\mu'(A_t) \ge \mu(D_{t/L}) \ge 1 - \alpha(t/L)$.

2. Nếu $g_i$ có phân phối $N(0, 1)$ thì $\Phi(g_i)$ có phân phối đều trên $[0, 1]$, vì $\Phi$ liên tục và tăng. Ánh xạ $F(x) = (\Phi(x_1), \ldots, \Phi(x_n))$ đưa $\gamma^n$ thành phân phối đều. Vì $\Phi' \le \frac1{\sqrt{2\pi}}$, ta có $\lvert F(x) - F(y) \rvert^2 = \sum (\Phi(x_i) - \Phi(y_i))^2 \le \frac1{2\pi} \lvert x - y \rvert^2$. Bây giờ áp dụng @thm:cms-gauss cho $f \circ F$ với $L^2 = \frac1{2\pi}$.

3. Ta co giãn mỗi tia sao cho độ dài có đúng phân phối cần thiết. Đặt $w(r) = \mathbb{P}(\lvert g \rvert \le r)^{1/n}$ và $F(x) = w(\lvert x \rvert) \frac{x}{\lvert x \rvert}$ với $x \ne 0$, cùng với $F(0) = 0$. Khi đó $\mathbb{P}(w(\lvert g \rvert) \le \rho) = \rho^n$ với $0 \le \rho < 1$, và hướng của $F(g)$ có phân phối đều và độc lập với độ dài. Vậy $F(g)$ có phân phối đều trong hình cầu, như trong @alg:rvd-sphere. Phần 4 của @exr:cms-extension-constant chứng minh rằng $F$ là $\sqrt{e/n}$-Lipschitz. Áp dụng @thm:cms-gauss với $L^2 = \frac en$.
:::

Hình lập phương $[0, 1]^n$ có đường kính $\sqrt n$, và các hàm Lipschitz trên nó có dao động bị chặn. Hình cầu có đường kính $2$, và ở đó các dao động có cỡ $1/\sqrt n$, như trên mặt cầu.

::: remark rem:cms-orthogonal (Nhóm trực giao)
Gọi $SO(n)$ là nhóm các ma trận trực giao cỡ $n \times n$ có định thức $1$, với khoảng cách $\lvert U - V \rvert = \big( \sum_{i,j} (u_{ij} - v_{ij})^2 \big)^{1/2}$. Nhóm này compact, nên có duy nhất một độ đo Haar với tổng khối lượng $1$ (@thm:rmk-haar). Nếu $U$ có phân phối này và $f : SO(n) \to \mathbb{R}$ là $1$-Lipschitz thì $\mathbb{P}(\lvert f(U) - \mathbb{E} f(U) \rvert \ge t) \le 2e^{-cnt^2}$ với mọi $t \ge 0$. Chứng minh dùng độ cong của nhóm và có trong [@ledoux2001, Chương 2]; xem thêm [@vershynin2018, Mục 5.2]. Phát biểu này sai với toàn bộ nhóm $O(n)$: ở đó định thức là một hàm $1$-Lipschitz, và nhận mỗi giá trị $1$ và $-1$ với xác suất $\frac12$.
:::

::: check chk:cms-spaces
1. @prop:cms-lipschitz-image cho cận nào đối với phân phối đều trên $[0, a]^n$?
2. Tìm một hàm chứng tỏ rằng với $t$ nhỏ cố định, cận cho hình lập phương $[0, 1]^n$ không thể tiến tới $0$ khi $n \to \infty$.
3. Cho $U, V \in O(n)$ có định thức lần lượt là $1$ và $-1$. Chứng minh $\lvert U - V \rvert \ge 2$. Vì sao định thức là một hàm $1$-Lipschitz trên $O(n)$?
:::
