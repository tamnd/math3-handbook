---
title: "Dạng Dirichlet"
source: content/D15-randomized-algorithms/11-canonical-paths-matchings/02-canp-dirichlet.md
source_hash: "378e5665"
translator: agent
reviewed_by: ""
---

Trong mục này, $P$ là một ma trận chuyển tối giản trên một tập hữu hạn $S$ với phân phối dừng $\pi$, và
$$
Q(x, y) = \pi(x) P(x, y) \qquad (x, y \in S)
$$
là luồng từ $x$ đến $y$ ở trạng thái dừng, như trong @def:mixt-conductance. Nếu $P$ khả nghịch (@prop:detailed-balance-stationary) thì $Q(x, y) = Q(y, x)$. Với $f : S \to \mathbb{R}$, chúng ta viết $\pi(f) = \sum_x \pi(x) f(x)$ và $\operatorname{Var}_\pi(f) = \pi(f^2) - \pi(f)^2$.

::: definition def:canp-dirichlet-form (Dạng Dirichlet của xích) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, as a quadratic form on functions on a Fintype with Matrix.rowStochastic"}
**Dạng Dirichlet của xích** $P$ với phân phối dừng $\pi$ là ánh xạ gửi $f : S \to \mathbb{R}$ tới
$$
\mathcal{E}(f) = \frac12 \sum_{x, y \in S} Q(x, y) \big(f(x) - f(y)\big)^2 .
$$
:::

P4 Chương 4 đã gặp tổng này trong @eq:mixt-dirichlet, tại đó nó cũng bằng $\langle (I - P) f, f \rangle_\pi$. Đây là dạng Dirichlet của một xích, không phải dạng Dirichlet của một bài toán biên. Nó đo $f$ thay đổi bao nhiêu dọc theo một bước của xích ở trạng thái dừng. Phương sai có cùng hình dạng, với các cặp lần rút độc lập từ $\pi$ thay cho các bước:
$$
\operatorname{Var}_\pi(f) = \frac12 \sum_{x, y \in S} \pi(x) \pi(y) \big(f(x) - f(y)\big)^2 .
$$ {#eq:canp-variance}
Để thấy điều này, hãy khai triển bình phương: mỗi số hạng $f(x)^2$ và $f(y)^2$ cho $\pi(f^2)$, và các số hạng chéo cho $-2\pi(f)^2$. Cả hai vế không đổi nếu chúng ta cộng một hằng số vào $f$, và cả hai vế bằng $0$ khi $f$ là hằng.

::: proposition prop:canp-variational (Khe phổ là một giá trị nhỏ nhất) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, from Matrix.IsHermitian.eigenvalues and the Rayleigh quotient"}
Cho $P$ tối giản và khả nghịch trên một tập hữu hạn $S$ với $|S| \ge 2$, và cho $\gamma = 1 - \lambda_2$ là khe phổ của nó (@def:mixt-spectral-gap). Khi đó
$$
\gamma = \min \Big\{ \frac{\mathcal{E}(f)}{\operatorname{Var}_\pi(f)} : f : S \to \mathbb{R} \text{ không là hằng} \Big\} .
$$
:::

::: proof
Cho $N = |S|$, và cho $D$ là ma trận đường chéo với các phần tử $\sqrt{\pi(x)}$. Ma trận $A = D P D^{-1}$ là đối xứng theo điều kiện cân bằng chi tiết, như trong @eq:mixt-symmetrized. Theo định lý phổ (@thm:spectral-real), nó có các trị riêng thực $\lambda_1 \ge \dots \ge \lambda_N$ và một cơ sở trực chuẩn $q_1, \dots, q_N$ gồm các vectơ riêng. Đây là các trị riêng của $P$, vì $A$ và $P$ đồng dạng. Vectơ $q_1$ với các phần tử $\sqrt{\pi(x)}$ thỏa mãn $A q_1 = q_1$, và $\lambda_1 = 1$ là trị riêng đơn theo @lem:mixt-eigenvalues-range.

Cho $f$ không là hằng, và cho $g = f - \pi(f)$. Khi đó $\mathcal{E}(g) = \mathcal{E}(f)$, $\operatorname{Var}_\pi(g) = \operatorname{Var}_\pi(f) = \pi(g^2)$ và $\pi(g) = 0$. Đặt $h = Dg$, vectơ với các phần tử $\sqrt{\pi(x)} \, g(x)$. Khi đó $h^{\mathsf T} q_1 = \pi(g) = 0$ và $h^{\mathsf T} h = \pi(g^2)$. Theo @eq:mixt-dirichlet,
$$
\mathcal{E}(g) = \langle (I - P) g, g \rangle_\pi = h^{\mathsf T} (I - A) h .
$$
Vậy tỉ số của mệnh đề là thương Rayleigh của $I - A$ tại $h$ (@thm:rayleigh), lấy trên các vectơ $h \ne 0$ trực giao với $q_1$. Viết $h = \sum_{j \ge 2} c_j q_j$. Khi đó
$$
h^{\mathsf T} (I - A) h = \sum_{j = 2}^{N} (1 - \lambda_j) c_j^2
    \ge (1 - \lambda_2) \sum_{j = 2}^{N} c_j^2 = \gamma \, h^{\mathsf T} h .
$$
Vậy tỉ số ít nhất là $\gamma$ với mọi $f$ không là hằng. Với $f = D^{-1} q_2$, vectơ $h$ là $q_2$, và tỉ số bằng $1 - \lambda_2 = \gamma$. Hàm $f$ này không là hằng, vì $q_2$ trực giao với $q_1$.
:::

Vậy một cận dưới của khe phổ là một cận trên của phương sai theo dạng Dirichlet, $\operatorname{Var}_\pi(f) \le C \, \mathcal{E}(f)$ với mọi $f$, với $\gamma \ge 1/C$. @sec:canp-paths chứng minh các bất đẳng thức loại này bằng các lộ trình.

## Từ khe phổ đến thời gian trộn

Với thời gian trộn, chúng ta cần khe phổ tuyệt đối $\gamma_*$, và một trị riêng gần $-1$ có thể làm cho nó nhỏ. Tính lười loại bỏ vấn đề này. Cho $P$ lười (@def:mixt-lazy), tối giản và khả nghịch. Khi đó $P(x, x) > 0$, nên $P$ không tuần hoàn, và theo @lem:mixt-eigenvalues-range không trị riêng nào của $P$ là âm. Vậy $\gamma_* = \gamma$ và $t_{\mathrm{rel}} = 1/\gamma$. Cho $\pi_{\min} = \min_x \pi(x)$. Với $0 < \varepsilon < \frac12$, @thm:mixt-spectral-bounds với lôgarit tự nhiên cho
$$
t_{\mathrm{mix}}(\varepsilon) \le \Big\lceil \frac{1}{\gamma} \ln \frac{1}{\varepsilon \, \pi_{\min}} \Big\rceil .
$$ {#eq:canp-lazy-mixing}
Nếu $P$ khả nghịch nhưng không lười, chúng ta chạy phiên bản lười $\frac12 (P + I)$ của nó thay cho $P$. Phiên bản này có cùng phân phối dừng, các luồng của nó là $\frac12 Q$, nên dạng Dirichlet của nó là $\frac12 \mathcal{E}$, và theo @prop:canp-variational khe phổ của nó là $\frac12 \gamma$. Mọi xích từ @sec:canp-monomer-dimer trở đi đều lười ngay từ đầu.

::: example ex:canp-c4 (Bước ngẫu nhiên trên hình vuông)
Lấy bước ngẫu nhiên lười trên chu trình $C_4$ với các đỉnh $0, 1, 2, 3$: ở lại với xác suất $\frac12$, và đi tới mỗi láng giềng với xác suất $\frac14$. Khi đó $\pi(x) = \frac14$ và $Q(x, y) = \frac{1}{16}$ với các láng giềng $x, y$. Mỗi cạnh xuất hiện hai lần trong tổng của @def:canp-dirichlet-form, nên
$$
\mathcal{E}(f) = \frac{1}{16} \sum_{xy \text{ là một cạnh}} \big(f(x) - f(y)\big)^2 .
$$
Với $f = (1, 0, -1, 0)$, mỗi cạnh trong $4$ cạnh cho $1$, nên $\mathcal{E}(f) = \frac14$, trong khi $\pi(f) = 0$ và $\operatorname{Var}_\pi(f) = \frac12$. Tỉ số là $\frac12$. Với hàm đan dấu $f = (1, -1, 1, -1)$, mỗi cạnh cho $4$, nên $\mathcal{E}(f) = 1 = \operatorname{Var}_\pi(f)$, và tỉ số là $1$. Các trị riêng của xích này là $1, \frac12, \frac12, 0$ (@prop:mixt-eigenvalues), nên $\gamma = \frac12$, và hàm $f$ thứ nhất đạt giá trị nhỏ nhất của @prop:canp-variational. Phép thử `TestDirichletExamples` kiểm tra các số này bằng các phân số chính xác.
:::

::: pitfall pit:canp-not-lazy (Một khe phổ lớn là chưa đủ)
Bước ngẫu nhiên trên $C_4$ luôn đi tới một láng giềng ngẫu nhiên có các trị riêng $1, 0, 0, -1$. Khe phổ của nó là $\gamma = 1$, nhưng $\gamma_* = 0$, và bước ngẫu nhiên này không bao giờ trộn: nó đổi tính chẵn lẻ của vị trí của nó ở mọi bước. @prop:canp-variational chặn $\gamma$, không chặn $\gamma_*$. Vậy một cận của thời gian trộn từ dạng Dirichlet cần một xích lười, hoặc ít nhất một cận của trị riêng nhỏ nhất.
:::

::: check chk:canp-dirichlet

1. Với bước ngẫu nhiên lười trên $C_4$, hãy tìm $\mathcal{E}(f)$ và $\operatorname{Var}_\pi(f)$ với $f = (1, 1, 0, 0)$, và kiểm tra rằng tỉ số của chúng ít nhất là $\frac12$.
2. Một xích lười khả nghịch có $\gamma = \frac{1}{100}$ và $\pi_{\min} = 2^{-20}$. @eq:canp-lazy-mixing cho gì về $t_{\mathrm{mix}}(\frac14)$?
:::
