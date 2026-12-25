---
title: "Phân tích trơn"
source: content/N13-harmonic-analysis/05-littlewood-paley/03-hlp-decomposition.md
source_hash: "a74106b7"
translator: agent
reviewed_by: ""
---

Bây giờ ta chia một hàm trên $\mathbb{R}^n$ thành các mảnh, mỗi mảnh cho một quãng tám của các tần số. Một phép cắt sắc $1_{\{2^j \le |\xi| < 2^{j+1}\}}$ có một nhân giảm chậm, và ở số chiều cao hơn nó thậm chí không bị chặn trên $L^p$ với $p \ne 2$ (Chương 12). Vì vậy ta cắt bằng các hàm trơn chồng lên nhau.

Cho $\eta(s) = e^{-1/s}$ với $s > 0$ và $\eta(s) = 0$ với $s \le 0$. Ta cố định hàm Schwartz $\Phi$ trên $\mathbb{R}^n$ có biến đổi
$$ \hat\Phi(\xi) = \frac{\eta(2 - |\xi|)}{\eta(2 - |\xi|) + \eta(|\xi| - 1)} , \qquad \text{và} \quad \hat\psi(\xi) = \hat\Phi(\xi) - \hat\Phi(2\xi) . $$ {#eq:hlp-cutoff}
Vậy $\hat\Phi$ trơn và xuyên tâm với các giá trị trong $[0, 1]$. Nó bằng $1$ với $|\xi| \le 1$ và bằng $0$ với $|\xi| \ge 2$, còn $\hat\psi \ge 0$ bằng $0$ ở ngoài $\frac12 \le |\xi| \le 2$. Cả $\Phi$ và $\psi$ đều thực và chẵn. Ta chỉ dùng những tính chất này, nên mọi cách chọn khác có các tính chất đó cho cùng các định lý với những hằng số khác.

::: definition def:hlp-pieces (Các mảnh) {lean="none: Mathlib has no Littlewood-Paley decomposition"}
Với $f \in L^p(\mathbb{R}^n)$, $1 \le p \le \infty$ và $j \in \mathbb{Z}$ đặt
$$ \Delta_j f = f * \psi_{2^{-j}} , \qquad \Delta_{<j} f = f * \Phi_{2^{1-j}} . $$ {#eq:hlp-pieces}
Họ $(\Delta_j f)_{j \in \mathbb{Z}}$ là **phân tích Littlewood-Paley** của $f$.
:::

Ký hiệu của $\Delta_j$ là $\hat\psi(2^{-j} \xi)$, và nó sống trong $2^{j-1} \le |\xi| \le 2^{j+1}$. Ký hiệu của $\Delta_{<j}$ là $\hat\Phi(2^{1-j} \xi)$. Nó bằng $1$ với $|\xi| \le 2^{j-1}$ và bằng $0$ với $|\xi| \ge 2^j$. Tổng theo $i \le k < j$ của các ký hiệu loại thứ nhất rút gọn liên tiếp:
$$ \sum_{k=i}^{j-1} \hat\psi(2^{-k} \xi) = \hat\Phi(2^{1-j} \xi) - \hat\Phi(2^{1-i} \xi) . $$ {#eq:hlp-telescope}
Với $\xi \ne 0$ vế phải tiến tới $1 - 0$ khi $j \to \infty$ và $i \to -\infty$ (@fig:hlp-partition).

::: figure fig:hlp-partition {fig=n13-hlp-partition width=0.95}
Các ký hiệu $\hat\psi(2^{-j} \xi)$ với $j = 0, \dots, 4$ trên thang lôgarit, và ký hiệu của $\Delta_{<0}$ (nét đứt). Tại mỗi điểm $\xi \ne 0$ có nhiều nhất hai trong các ký hiệu này khác $0$, và tổng của mọi ký hiệu là $1$.
:::

Các tích chập với $\psi_t$ và $\Phi_t$ được định nghĩa tại mọi $x$ và là hàm trơn. Các nhân là hàm Schwartz, nên @thm:hmx-majorant cho một hằng số $C$ chỉ phụ thuộc vào $n$ với
$$ |\Delta_j f(x)| + |\Delta_{<j} f(x)| \le C \, Mf(x) \qquad \text{với mọi } j \text{ và } x . $$ {#eq:hlp-pieces-maximal}

::: proposition prop:hlp-decomposition (Tổng của các mảnh) {lean="none: new; Mathlib has no Littlewood-Paley decomposition"}
Cho $f \in L^p(\mathbb{R}^n)$ với $1 \le p \le \infty$.

1. Ta có $\Delta_{<j} f - \Delta_{<i} f = \sum_{k=i}^{j-1} \Delta_k f$ khắp nơi, với $i < j$.
2. Ta có $\Delta_{<j} f \to f$ hầu khắp nơi khi $j \to \infty$, và trong $L^p$ nếu $p < \infty$. Vậy $f = \Delta_{<0} f + \sum_{j \ge 0} \Delta_j f$ hầu khắp nơi.
3. Nếu $p < \infty$, thì $\Delta_{<j} f \to 0$ khắp nơi khi $j \to -\infty$, và trong $L^p$ nếu $1 < p < \infty$. Vậy $f = \sum_{j \in \mathbb{Z}} \Delta_j f$ hầu khắp nơi với $p < \infty$, và trong $L^p$ với $1 < p < \infty$.
:::

::: proof
*Phần 1.* Theo @eq:hlp-telescope và @thm:ftr-inversion, $\Phi_{2^{1-j}} - \Phi_{2^{1-i}} = \sum_k \psi_{2^{-k}}$. Lấy tích chập với $f$.

*Phần 2.* Vì $\int \Phi \, dx = \hat\Phi(0) = 1$ và $|\Phi| \le C P_1$ với nhân Poisson, ta có
$$ |f * \Phi_t(x) - f(x)| \le \int |\Phi_t(x - z)| \, |f(z) - f(x)| \, dz \le C \int P_t(x - z) \, |f(z) - f(x)| \, dz . $$
Chứng minh của phần 2 của @thm:hmx-fatou cho thấy tích phân cuối cùng tiến tới $0$ khi $t \to 0$ tại mỗi điểm Lebesgue của $f$. Với $p < \infty$ bất đẳng thức tích phân Minkowski cho $\lVert f * \Phi_t - f \rVert_p \le \int |\Phi(y)| \, \lVert f(\cdot - ty) - f \rVert_p \, dy$. Vế phải tiến tới $0$ theo @prop:lsp-translation và sự hội tụ bị trội.

*Phần 3.* Bây giờ $t = 2^{1-j} \to \infty$. Theo bất đẳng thức Hölder $|f * \Phi_t(x)| \le \lVert f \rVert_p \lVert \Phi_t \rVert_{p'} = t^{-n/p} \lVert f \rVert_p \lVert \Phi \rVert_{p'} \to 0$. Cho $1 < p < \infty$. Với $g \in C_c(\mathbb{R}^n)$ @cor:hip-young cho $\lVert g * \Phi_t \rVert_p \le \lVert g \rVert_1 \lVert \Phi_t \rVert_p = t^{-n/p'} \lVert g \rVert_1 \lVert \Phi \rVert_p \to 0$. Vì $C_c(\mathbb{R}^n)$ trù mật trong $L^p$ và $\lVert f * \Phi_t \rVert_p \le \lVert \Phi \rVert_1 \lVert f \rVert_p$ với mọi $t$, giới hạn này cũng đúng với mọi $f \in L^p$.
:::

Các giới hạn của phần 3 có thể sai tại các đầu mút. Với $f = 1$ mọi $\Delta_j f$ đều bằng $0$, vì $\int \psi \, dx = \hat\psi(0) = 0$. Vậy với các hàm bị chặn ta cần phần tần số thấp $\Delta_{<0} f$. Với $f \in L^1$ tích phân của mỗi $\Delta_j f$ bằng $0$, nên tổng trên $\mathbb{Z}$ không thể hội tụ tới $f$ trong $L^1$ nếu $\int f \, dx \ne 0$.

::: example ex:hlp-sign (Các mảnh của một bước nhảy)
Cho $n = 1$ và $f = \operatorname{sgn}$. Vì $\int \psi \, dx = 0$,
$$ \Delta_j \operatorname{sgn}(x) = G(2^j x) , \qquad G(x) = \int \operatorname{sgn}(x - y) \psi(y) \, dy = 2 \int_{-\infty}^x \psi(y) \, dy . $$ {#eq:hlp-sign}
Mọi mảnh có cùng hình dạng và cùng cận trên đúng, bằng $0.4149$ với hàm $\psi$ của ta. Hàm $G$ lẻ, và nó là một hàm Schwartz. Vậy $\Delta_j \operatorname{sgn}$ sống ở gần $0$ ở tỉ lệ $2^{-j}$, và tại một điểm cố định $x \ne 0$ các mảnh giảm nhanh hơn mỗi lũy thừa của $2^{-j}$.
:::

Vậy các mảnh cho thấy $f$ không trơn ở đâu. @fig:hlp-pieces cho thấy một hàm có thêm một điểm gãy. Tại đó các mảnh có độ lớn $2^{-j}$.

::: figure fig:hlp-pieces {fig=n13-hlp-pieces width=0.95}
Một hàm có chu kỳ $1$ với một điểm gãy tại $x = \frac14$ và một bước nhảy tại $x = \frac34$ (trái), và các mảnh của nó với $j = 2, \dots, 6$ (phải). Mỗi mảnh nằm trên một dòng riêng, với cùng một tỉ lệ. Từ dòng này sang dòng sau, mảnh tại bước nhảy trở nên hẹp hơn, nhưng độ cao của nó vẫn gần $0.21$.
:::

## Hàm bình phương

Các mảnh không trực giao, nhưng với $p = 2$ điều này không gây khác biệt đáng kể. Tại mỗi $\xi \ne 0$ có nhiều nhất hai ký hiệu khác $0$, và chúng là $s$ và $1 - s$ với $s \in [0, 1]$. Vậy
$$ \frac12 \le \sum_{j \in \mathbb{Z}} \hat\psi(2^{-j} \xi)^2 \le 1 \qquad (\xi \ne 0) . $$ {#eq:hlp-sum-of-squares}

::: definition def:hlp-square-function (Hàm bình phương) {lean="none: Mathlib has no Littlewood-Paley decomposition"}
**Hàm bình phương** của $f \in L^p(\mathbb{R}^n)$, $1 \le p \le \infty$, là $Sf(x) = \big( \sum_{j \in \mathbb{Z}} |\Delta_j f(x)|^2 \big)^{1/2} \in [0, \infty]$.
:::

Nó là một hàm Borel, vì các mảnh liên tục. Theo định lý Plancherel và @eq:hlp-sum-of-squares
$$ \frac12 \lVert f \rVert_2^2 \le \lVert Sf \rVert_2^2 \le \lVert f \rVert_2^2 . $$ {#eq:hlp-l2}

::: theorem thm:hlp-littlewood-paley (Định lý Littlewood-Paley) {lean="none: new; Mathlib has no Littlewood-Paley decomposition"}
Cho $1 < p < \infty$. Hằng số $C$ chỉ phụ thuộc vào $n$.

1. Ta có $\lVert Sf \rVert_p \le C \max(p, p') \lVert f \rVert_p$ với $f \in L^p(\mathbb{R}^n)$, và $|\{Sf > \alpha\}| \le \frac C\alpha \lVert f \rVert_1$ với $f \in L^1(\mathbb{R}^n)$ và $\alpha > 0$.
2. Nếu $f_j \in L^p(\mathbb{R}^n)$ và chỉ có hữu hạn $f_j$ khác $0$, thì
$$ \Big\lVert \sum_j \Delta_j f_j \Big\rVert_p \le C \max(p, p') \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_p . $$ {#eq:hlp-dual}
3. Ta có $\lVert f \rVert_p \le C \max(p, p') \lVert Sf \rVert_p$ với $f \in L^p(\mathbb{R}^n)$.
:::

Đây là **định lý Littlewood-Paley**. Ánh xạ từ $f$ đến danh sách $(\Delta_j f)_j$ là một tích phân kỳ dị duy nhất nhận giá trị trong một không gian Hilbert. Phần 1 là cận của nó, phần 2 là cận của toán tử liên hợp, và phần 3 suy ra vì tổng của các mảnh là $f$.

::: lemma lem:hlp-vector (Một danh sách các nhân) {lean="none: new; Mathlib has no singular integrals"}
Cho $K_1, \dots, K_N \in C^1(\mathbb{R}^n)$ bị chặn và khả tích, và giả sử với $\xi \in \mathbb{R}^n$ và $x \ne 0$
$$ \sum_{i=1}^N |\hat{K_i}(\xi)|^2 \le A^2 , \qquad \Big( \sum_{i=1}^N |\nabla K_i(x)|^2 \Big)^{1/2} \le A \, |x|^{-n-1} . $$ {#eq:hlp-vector-hypothesis}
Khi đó $T f = (f * K_1, \dots, f * K_N)$ thỏa mãn $\lVert \, |Tf| \, \rVert_p \le C A \max(p, p') \lVert f \rVert_p$ với $f \in L^p(\mathbb{R}^n)$, $1 < p < \infty$, và $|\{|Tf| > \alpha\}| \le \frac{CA}{\alpha} \lVert f \rVert_1$ với $f \in L^1(\mathbb{R}^n)$. Ở đây $C$ chỉ phụ thuộc vào $n$, và không phụ thuộc vào $N$.
:::

::: proof
Đặt $\mathcal{H}_1 = \mathbb{C}$, $\mathcal{H}_2 = \mathbb{C}^N$ và $K = (K_1, \dots, K_N)$. Theo định lý Plancherel $\lVert Tf \rVert_2 \le A \lVert f \rVert_2$. Nếu $|x| > 2|y|$, thì $|x - sy| \ge \frac12 |x|$ với $0 \le s \le 1$, và
$$ |K(x - y) - K(x)| \le |y| \sup_{0 \le s \le 1} \Big( \sum_i |\nabla K_i(x - sy)|^2 \Big)^{1/2} \le 2^{n+1} A \, |y| \, |x|^{-n-1} . $$
Tích phân trên $|x| > 2|y|$ không quá $2^n n \omega_n A$ theo @prop:cvar-power-integrable. Nhân $K(-x)$ thỏa mãn cùng các cận. Vậy điều kiện Hörmander đúng cho $K(x - y)$ và $K(y - x)$, và @thm:hcz-vector cho cả hai khẳng định với $f \in L^2 \cap L^p$, hoặc $f \in L^1 \cap L^2$.

Cho $f \in L^p$ với $1 \le p < \infty$, và đặt $f_m = f$ ở nơi $|x| \le m$ và $|f(x)| \le m$, còn $f_m = 0$ ở những chỗ khác. Khi đó $f_m \in L^1 \cap L^\infty$ và $f_m \to f$ trong $L^p$. Theo bất đẳng thức Hölder $Tf_m(x) \to Tf(x)$ với mỗi $x$, vì $K_i \in L^{p'}$. Với $p > 1$ bổ đề Fatou cho cận của $f$. Với $p = 1$ chú ý rằng $1_{\{|Tf| > \alpha\}} \le \liminf_m 1_{\{|Tf_m| > \alpha\}}$, và lại dùng bổ đề Fatou.
:::

::: proof (Chứng minh của @thm:hlp-littlewood-paley)
*Phần 1.* Ta áp dụng bổ đề cho các nhân $\psi_{2^{-j}}$ với $|j| \le J$. Điều kiện thứ nhất là @eq:hlp-sum-of-squares với $A = 1$. Với điều kiện thứ hai, $\nabla \psi_{2^{-j}}(x) = 2^{j(n+1)} (\nabla \psi)(2^j x)$ và $|\nabla \psi(y)| \le c \min(1, |y|^{-n-2})$. Căn bậc hai của một tổng các bình phương không quá tổng đó, nên căn trong @eq:hlp-vector-hypothesis không quá
$$ c \sum_{2^j \le 1/|x|} 2^{j(n+1)} + c \sum_{2^j > 1/|x|} 2^{-j} |x|^{-n-2} \le 4c \, |x|^{-n-1} . $$ {#eq:hlp-gradient-sum}
Vậy các khẳng định đúng cho các tổng hữu hạn $|j| \le J$ với một hằng số không phụ thuộc vào $J$. Khi $J \to \infty$ các tổng tăng tới $(Sf)^2$, và sự hội tụ đơn điệu chứng minh phần 1.

*Phần 2.* Tổng ở vế trái thuộc $L^p$. Cho $h$ là một hàm đơn giản bằng $0$ ở ngoài một tập có độ đo hữu hạn, với $\lVert h \rVert_{p'} \le 1$. Vì $\psi$ chẵn, định lý Fubini cho $\int (\Delta_j f_j) h \, dx = \int f_j \, \Delta_j h \, dx$. Theo bất đẳng thức Cauchy-Schwarz cho tổng theo $j$, bất đẳng thức Hölder và phần 1 với $p'$
$$ \Big| \int \sum_j (\Delta_j f_j) \, h \, dx \Big| \le \int \Big( \sum_j |f_j|^2 \Big)^{1/2} Sh \, dx \le C \max(p, p') \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_p . $$
Bây giờ @lem:hip-converse chứng minh @eq:hlp-dual.

*Phần 3.* Đặt $\tilde\Delta_j = \Delta_{j-1} + \Delta_j + \Delta_{j+1}$. Ký hiệu của $\tilde\Delta_j$ bằng $1$ trên giá của $\hat\psi(2^{-j} \xi)$, vì chỉ ba ký hiệu này khác $0$ ở đó. Vậy $\Delta_j f = \tilde\Delta_j \Delta_j f$. Theo @prop:hlp-decomposition các hàm
$$ f_J = \sum_{|j| \le J} \Delta_j f = \sum_{i=-1}^{1} \, \sum_{|j| \le J} \Delta_{j+i} \Delta_j f $$ {#eq:hlp-reproduce}
hội tụ tới $f$ trong $L^p$ khi $J \to \infty$. Với mỗi $i$ phần 2 chặn tổng ở trong bởi $C \max(p, p') \lVert Sf \rVert_p$. Vậy $\lVert f_J \rVert_p \le 3C \max(p, p') \lVert Sf \rVert_p$, và điều tương tự đúng cho $f$.
:::

@fig:hlp-square so sánh $|f|$ và $Sf$. Ở những chỗ mà các số hạng của $f$ cộng dồn hoặc triệt tiêu nhau, $Sf$ chỉ thấy độ lớn của chúng.

::: figure fig:hlp-square {fig=n13-hlp-square width=0.95}
Các hàm $|f|$ (trái) và $Sf$ (phải) với $f(x) = \cos 2\pi x + \cos 8\pi x + \cos 32\pi x$ trên $[-1, 1]$ và $f = 0$ ở những chỗ khác. Ba tần số nằm trong những quãng tám khác nhau, và $Sf$ không có đỉnh với độ cao $3$ tại $0$. Tỉ số $\lVert Sf \rVert_2 / \lVert f \rVert_2$ là $0.978$. Theo @eq:hlp-l2 nó nằm giữa $0.707$ và $1$.
:::

Pha của các mảnh không quan trọng. Cho $|\varepsilon_j| \le 1$. Dùng phần 2 cho $f_j = \varepsilon_j \tilde\Delta_j f$ rồi dùng phần 1, ta được với mọi $J$
$$ \Big\lVert \sum_{|j| \le J} \varepsilon_j \Delta_j f \Big\rVert_p \le C \max(p, p')^2 \lVert f \rVert_p . $$ {#eq:hlp-signs}
Theo sự hội tụ bị trội, căn bậc hai của $\sum_{|j| > J} |\Delta_j f|^2$ tiến tới $0$ trong $L^p$. Vậy bằng cùng cách đó tổng trên mọi $j \in \mathbb{Z}$ hội tụ trong $L^p$, với cùng cận. Do đó một toán tử nhân mỗi mảnh với một số bị chặn là bị chặn trên $L^p$ với $1 < p < \infty$. Điều này sai với các số đứng trước từng hàm mũ riêng lẻ.

::: check chk:hlp-decomposition
1. Hàm $e^{2\pi i \xi \cdot x}$ xuất hiện trong những mảnh nào với $|\xi| = 2^j$, và trong những mảnh nào với $|\xi| = 3$?
2. Chứng minh rằng $\Delta_i \Delta_j = 0$ với $|i - j| \ge 2$.
3. Phần 3 của định lý sai với $p = \infty$, theo ví dụ $f = 1$. Cho $n = 1$ và $f(x) = |x|^{ib}$ với một số thực $b$. Chứng minh rằng $|\Delta_j f(0)|$ không phụ thuộc vào $j$. Điều gì suy ra cho phần 1 và $p = \infty$?
:::
