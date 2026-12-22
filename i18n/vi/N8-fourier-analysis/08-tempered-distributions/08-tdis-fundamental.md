---
title: "Nghiệm cơ bản"
source: content/N8-fourier-analysis/08-tempered-distributions/08-tdis-fundamental.md
source_hash: "2a533186"
translator: agent
reviewed_by: ""
---

Cho $L = \sum_{|\alpha| \le m} a_\alpha \partial^\alpha$ là một toán tử vi phân với hệ số hằng trên $\mathbb{R}^n$, và $P(\xi) = \sum_\alpha a_\alpha (2\pi i \xi)^\alpha$. Trong N7, một nghiệm cơ bản của $L$ (@def:lcvx-fundamental) là một phân bố $E$ với $LE = \delta$, và khi đó $u = E * f$ giải $Lu = f$ với $f \in C_c^\infty(\mathbb{R}^n)$. Với $E$ ôn hòa, @prop:tdis-rules và $\hat \delta = 1$ biến phương trình thành
$$ P(\xi) \, \hat E = 1 . $$ {#eq:tdis-division}
Vậy ta phải chia cho một đa thức. Nếu $1/P$ khả tích địa phương và $(1 + |\xi|^2)^{-m} / P$ khả tích với một $m$ nào đó, thì $1/P$ là một phân bố ôn hòa, và $\hat E = 1/P$ là một nghiệm. Nếu $1/P$ không khả tích gần một không điểm của $P$, thì cần làm thêm.

## Toán tử $1 - \Delta$

Với $L = 1 - \Delta$ ta có $P(\xi) = 1 + 4\pi^2 |\xi|^2 \ge 1$, nên phép chia an toàn. Chương 5 đã giải $u - u'' = f$ trên đường thẳng với nhân $\frac12 e^{-|x|}$ và báo trước nhân cho $\mathbb{R}^3$.

::: proposition prop:tdis-helmholtz (Nhân của $1 - \Delta$ trong không gian) {lean="none: Mathlib has no kernel of the operator 1 minus the Laplacian"}
1. Cho $a > 0$. Hàm $E_a(x) = \frac{e^{-a|x|}}{4\pi |x|}$ trên $\mathbb{R}^3$ khả tích, với $\hat E_a(\xi) = \frac{1}{a^2 + 4\pi^2 |\xi|^2}$. Nó là $E \in \mathcal{S}'(\mathbb{R}^3)$ duy nhất với $a^2 E - \Delta E = \delta$.
2. Cho $f \in \mathcal{S}(\mathbb{R}^3)$. Phân bố $u \in \mathcal{S}'(\mathbb{R}^3)$ duy nhất với $u - \Delta u = f$ là hàm
$$ u(x) = \int_{\mathbb{R}^3} \frac{e^{-|x - y|}}{4\pi |x - y|} \, f(y) \, dy , $$ {#eq:tdis-helmholtz}
và $u \in \mathcal{S}(\mathbb{R}^3)$.
:::

::: proof
Phần 1. Trong tọa độ cực $\int E_a = \int_0^\infty r e^{-ar} \, dr = a^{-2}$, và đây là khẳng định với $\xi = 0$. Cho $\rho = |\xi| > 0$. Với trục cực dọc theo $\xi$, tích phân của $e^{-2\pi i x \cdot \xi}$ trên mặt cầu $|x| = r$ là
$$ 2\pi r^2 \int_0^\pi e^{-2\pi i r \rho \cos \theta} \sin \theta \, d\theta = 4\pi r^2 \, \frac{\sin 2\pi r \rho}{2\pi r \rho} . $$
Do đó $\hat E_a(\xi) = \frac{1}{2\pi\rho} \int_0^\infty e^{-ar} \sin(2\pi \rho r) \, dr = \frac{1}{2\pi \rho} \cdot \frac{2\pi \rho}{a^2 + 4\pi^2 \rho^2}$. Vậy $(a^2 + 4\pi^2 |\xi|^2) \hat E_a = 1$, tức là $a^2 E_a - \Delta E_a = \delta$ sau phép biến đổi ngược. Hàm $(a^2 + 4\pi^2|\xi|^2)^{-1}$ là hàm tăng ôn hòa. Vậy mọi nghiệm $E$ thỏa mãn $\hat E = (a^2 + 4\pi^2|\xi|^2)^{-1}$, và $E = E_a$ theo @thm:tdis-isomorphism.

Phần 2. Theo cùng cách đó, $u - \Delta u = f$ đúng khi và chỉ khi $\hat u = (1 + 4\pi^2 |\xi|^2)^{-1} \hat f$. Hàm này nằm trong $\mathcal{S}(\mathbb{R}^3)$, nên $u$ cũng vậy. Theo định lý tích chập (@thm:ftr-convolution), nó là biến đổi của $E_1 * f$.
:::

Tại $|x| = 1$ nhân $E_1$ là $0.0293$. Thừa số $e^{-|x|}$ làm nó giảm nhanh hơn nhiều so với $\frac{1}{4\pi|x|}$, hàm có giá trị $0.0796$ tại đó (@fig:tdis-helmholtz).

::: figure fig:tdis-helmholtz {fig=n8-tdis-helmholtz width=0.85}
Các nhân $\frac{e^{-r}}{4\pi r}$ của $1 - \Delta$ (nét liền) và $\frac{1}{4\pi r}$ của $-\Delta$ (nét đứt) trên $\mathbb{R}^3$, dưới dạng hàm của $r = |x|$. Cả hai có cùng kỳ dị tại $0$. Tại $r = 1$ giá trị của chúng là $0.0293$ và $0.0796$.
:::

## Toán tử Laplace

Bây giờ cho $a \to 0$. Trên $\mathbb{R}^3$ các hàm $\frac{1}{4\pi|x|}$ và $\frac{1}{4\pi^2|\xi|^2}$ khả tích địa phương, vì $r^{-1}$ và $r^{-2}$ khả tích gần $0$ đối với $r^2 \, dr$. Chúng chặn trên $E_a$ và $\hat E_a$. Theo định lý hội tụ bị trội, $E_a \to \frac{1}{4\pi|x|}$ và $\hat E_a \to \frac{1}{4\pi^2|\xi|^2}$ trong $\mathcal{S}'(\mathbb{R}^3)$. Phép biến đổi liên tục yếu-sao (@thm:tdis-isomorphism), nên
$$ \widehat{\frac{1}{4\pi |x|}} = \frac{1}{4\pi^2 |\xi|^2} , \qquad -\Delta \, \frac{1}{4\pi|x|} = \delta \quad \text{trên } \mathbb{R}^3 . $$ {#eq:tdis-newton}
Đây là nghiệm cơ bản mà N7 tìm ra bằng định lý Gauss (@thm:lcvx-fundamental-laplace). N7 viết nó cho $\Delta$, dưới dạng $\Delta \big( -\frac{1}{4\pi|x|} \big) = \delta$.

Phương pháp này có hai giới hạn. Trên $\mathbb{R}^2$ và trên $\mathbb{R}$, hàm $\frac{1}{4\pi^2|\xi|^2}$ không khả tích gần $0$, nên nó không phải là một phân bố theo @eq:tdis-function. Các nghiệm cơ bản có tồn tại, là $-\frac{1}{2\pi} \log |x|$ và $-\frac12 |x|$ cho $-\Delta$, nhưng phép chia không cho ra chúng. Ngoài ra, $4\pi^2|\xi|^2$ triệt tiêu tại $0$, nên nghiệm trên $\mathbb{R}^3$ không duy nhất. @exr:tdis-liouville chứng tỏ rằng hai nghiệm ôn hòa khác nhau một đa thức.

## Một phân bố ôn hòa là gì

Mọi ví dụ của ta đến từ các hàm bằng phép lấy đạo hàm. Delta trên $\mathbb{R}$ là đạo hàm cấp hai của $\max(x, 0)$, và $\operatorname{pv} \frac1x$ là đạo hàm cấp hai của hàm liên tục $x \log|x| - x$. Đây là trường hợp tổng quát.

::: theorem thm:tdis-structure (Cấu trúc của phân bố ôn hòa) {lean="none: Mathlib has no structure theorem for tempered distributions"}
Một phân bố $T$ trên $\mathbb{R}^n$ là ôn hòa khi và chỉ khi $T = \partial^\alpha g$ với một đa chỉ số $\alpha$ nào đó và một hàm liên tục $g$ nào đó trên $\mathbb{R}^n$ có $|g(x)| \le C(1 + |x|^2)^m$ với $C$ và $m$ nào đó.
:::

Một chiều là @prop:tdis-examples cùng với @prop:tdis-operations. Chiều kia là một định lý của Schwartz, chứng minh trong [@schwartz1950, Chapter VII]; @exr:tdis-schwartz-structure dẫn tới một chứng minh trên đường thẳng.

::: check chk:tdis-fundamental
1. Dùng @prop:tdis-helmholtz để tính $\int_{\mathbb{R}^3} \frac{e^{-|x|}}{4\pi|x|} \, dx$ mà không lấy tích phân.
2. $\frac{1}{|\xi|^2}$ có khả tích địa phương trên $\mathbb{R}^4$ không?
3. Cho $a > 0$. Vì sao @eq:tdis-division cho $-u'' - a^2 u = \delta$ trên $\mathbb{R}$ không cho $\hat u$ dưới dạng một hàm?
:::
