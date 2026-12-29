---
title: "Hội tụ epi"
source: content/C17-convex-analysis/06-variational-analysis/07-vrnl-epi.md
source_hash: "0a437316"
translator: agent
reviewed_by: ""
---

Cho $f_k(x) = x^2 - \max(0, 1 - k^2 \lvert x - 1/k \rvert)$ trên $\mathbb{R}$. Số hạng thứ hai tạo ra một cái giếng có độ sâu $1$ và bề rộng $2/k^2$ tại $1/k$. Với $x$ cố định, giếng rời xa $x$, nên $f_k(x) \to x^2$ với mọi $x$, và giá trị nhỏ nhất của giới hạn từng điểm là $0$. Nhưng với $k \ge 2$, ta có $\min f_k = 1/k^2 - 1 \to -1$, đạt tại $1/k \to 0$. Giới hạn từng điểm bỏ mất các giếng. Khái niệm giới hạn thích hợp cho bài toán cực tiểu giữ chúng lại: nó cho giá trị $-1$ tại $0$ (@fig:vrnl-epi).

Trong mục này mọi hàm đều đi từ $\mathbb{R}^n$ vào $(-\infty, +\infty]$, và $\Gamma_0 = \Gamma_0(\mathbb{R}^n)$ là lớp hàm của @def:lcvf-gamma-zero.

## Định nghĩa

::: definition def:vrnl-epi-convergence (Hội tụ epi) {lean="none: Mathlib không có hội tụ epi của các hàm"}
Các hàm $f_k$ hội tụ epi tới $f$, viết là $f_k \xrightarrow{e} f$, nếu với mỗi $x \in \mathbb{R}^n$:

1. $f(x) \le \liminf_k f_k(x_k)$ với mọi dãy $x_k \to x$;
2. có một dãy $x_k \to x$ với $\limsup_k f_k(x_k) \le f(x)$.
:::

Đây là **hội tụ epi**. Dãy trong phần 2 là một dãy khôi phục, và theo phần 1 nó có $f_k(x_k) \to f(x)$. Phần 1 cũng đúng dọc theo các dãy con: nếu $x_{k_j} \to x$, đặt $x_k = x$ với các $k$ khác, và giới hạn dưới theo mọi $k$ không vượt quá giới hạn dưới theo các $k_j$.

Với các giếng ở trên, cho $f(x) = x^2$ với $x \ne 0$ và $f(0) = -1$. Nếu $x_k \to x \ne 0$, thì $x_k$ nằm ngoài các giếng với $k$ lớn và $f_k(x_k) = x_k^2 \to x^2$. Nếu $x_k \to 0$, thì $f_k(x_k) \ge x_k^2 - 1 \to -1$. Dãy $x_k = 1/k$ có $f_k(x_k) = 1/k^2 - 1 \to -1$. Vậy $f_k \xrightarrow{e} f$, và $\min f = -1$ là giới hạn của $\min f_k$.

::: figure fig:vrnl-epi {fig=c17-vrnl-epi width=0.8}
Các hàm $f_k(x) = x^2 - \max(0, 1 - k^2 \lvert x - 1/k \rvert)$ với $k = 2$ và $k = 4$, và giới hạn từng điểm $x^2$ của chúng (nét đứt). Đường mảnh là $f_2$, đường đậm là $f_4$. Các giếng dời về $0$ và hẹp dần. Giới hạn từng điểm có giá trị $0$ tại $0$ (vòng tròn rỗng). Giới hạn epi có giá trị $-1$ tại đó (chấm đặc), là giới hạn của các giá trị nhỏ nhất.
:::

## Giá trị nhỏ nhất

::: theorem thm:vrnl-minima (Sự hội tụ của các giá trị nhỏ nhất) {lean="none: Mathlib không có hội tụ epi của các hàm"}
Cho $f_k \xrightarrow{e} f$ với $f$ chính thường. Cho $\phi \colon [0, \infty) \to \mathbb{R}$ không giảm với $\phi(t) \to \infty$ khi $t \to \infty$, và cho $f_k(x) \ge \phi(\lVert x \rVert)$ với mọi $k$ và $x$.

1. $\inf f_k \to \inf f$, và $\inf f$ hữu hạn và đạt được.
2. Cho $\varepsilon_k \downarrow 0$ và $f_k(x_k) \le \inf f_k + \varepsilon_k$ với $k$ lớn. Khi đó $(x_k)$ bị chặn, và mỗi điểm giới hạn của nó là một điểm cực tiểu của $f$.
3. Nếu $f$ có đúng một điểm cực tiểu $\bar x$, thì $x_k \to \bar x$ trong phần 2.
:::

::: proof
Đặt $m_k = \inf f_k$ và $m = \inf f < +\infty$. Với $u$ có $f(u) < \infty$, một dãy khôi phục $u_k$ cho $m_k \le f_k(u_k) \to f(u)$, nên $\limsup m_k \le m$. Ngoài ra $m_k \ge \phi(0)$, nên $m_k$ hữu hạn với $k$ lớn. Vậy các điểm $x_k$ như trong phần 2 tồn tại với mọi cách chọn $\varepsilon_k$.

Với phần 2, $\phi(\lVert x_k \rVert) \le m_k + \varepsilon_k$ bị chặn trên với $k$ lớn, và $\phi(t) \to \infty$, nên $(x_k)$ bị chặn. Nếu $x_{k_j} \to \tilde x$, phần 1 của @def:vrnl-epi-convergence dọc theo dãy con cho
$$ f(\tilde x) \le \liminf_j f_{k_j}(x_{k_j}) \le \liminf_j (m_{k_j} + \varepsilon_{k_j}) = \liminf_j m_{k_j} \le \limsup_k m_k \le m . $$
Vậy $f(\tilde x) = m$, giá trị này hữu hạn vì $f$ chính thường, và $\tilde x$ là một điểm cực tiểu của $f$.

Với phần 1, chọn $x_k$ với $f_k(x_k) \le m_k + 1/k$ với $k$ lớn. Theo phần 2, dãy này bị chặn. Lấy một dãy con với $m_{k_j} \to \liminf m_k$, rồi một dãy con của nó mà trên đó $x_{k_j} \to \tilde x$. Cùng chuỗi bất đẳng thức ấy, với ba số hạng đầu viết cho dãy con này, cho $m \le f(\tilde x) \le \liminf_j m_{k_j} = \liminf m_k$, và $\tilde x$ là một điểm cực tiểu của $f$. Cùng với $\limsup m_k \le m$, điều này cho $m_k \to m$. Phần 3 đúng vì một dãy bị chặn có $\bar x$ là điểm giới hạn duy nhất thì hội tụ tới $\bar x$.
:::

Giả thiết về $\phi$ giữ các điểm cực tiểu trong một tập bị chặn. Không có nó, các điểm cực tiểu có thể chạy ra vô cùng. Cho $f_k(x) = \min(x^2, (x - k)^2 - 1)$. Nếu $x_k \to x$, thì $(x_k - k)^2 - 1 > x_k^2$ với $k$ lớn, nên $f_k(x_k) = x_k^2 \to x^2$. Do đó $f_k \xrightarrow{e} x^2$, nhưng $\inf f_k = -1$ tại $x = k$, trong khi $\inf x^2 = 0$.

## Bao Moreau và hàm liên hợp

Với các hàm lồi, hội tụ epi là hội tụ từng điểm của các [[moreau-envelope|bao Moreau]] $M_{\lambda f}$ của @def:prox-moreau-envelope. Ta cần hai bổ đề.

::: lemma lem:vrnl-minorant (Một cận dưới chung) {lean="none: Mathlib không có hội tụ epi của các hàm"}
Cho $f_k, f \in \Gamma_0$ với $f_k \xrightarrow{e} f$. Khi đó có $\alpha, \beta \ge 0$ và $k_0$ với $f_k(u) \ge -\alpha \lVert u \rVert - \beta$ với mọi $u$ và mọi $k \ge k_0$.
:::

::: proof
Cố định $x_0$ với $f(x_0) < \infty$ và một dãy khôi phục $x_k \to x_0$. Trước hết, có $c$ sao cho $f_k \ge c$ trên $\overline{B}(x_0, 2)$ với mọi $k$. Mỗi $f_k$ nửa liên tục dưới và nhận giá trị hữu hạn hoặc $+\infty$, nên nó bị chặn dưới trên hình cầu compact này. Nếu không $c$ nào dùng được, có các $u_j$ trong hình cầu và các chỉ số $k_j \to \infty$ với $f_{k_j}(u_j) < -j$. Một dãy con có $u_j \to u$, và phần 1 của @def:vrnl-epi-convergence dọc theo nó cho $f(u) = -\infty$, điều này sai.

Chọn $k_0$ với $\lVert x_k - x_0 \rVert \le 1$ và $f_k(x_k) \le M = f(x_0) + 1$ với $k \ge k_0$. Cho $k \ge k_0$ và $t = \lVert u - x_k \rVert \ge 1$. Điểm $s = x_k + (u - x_k)/t$ thuộc $\overline{B}(x_0, 2)$, và $s = (1 - 1/t) x_k + (1/t) u$. Tính lồi cho $f_k(s) \le (1 - 1/t) f_k(x_k) + (1/t) f_k(u)$, nên
$$ f_k(u) \ge t f_k(s) - (t - 1) f_k(x_k) \ge - t (\lvert c \rvert + \lvert M \rvert) \ge - (\lvert c \rvert + \lvert M \rvert)(\lVert u \rVert + \lVert x_0 \rVert + 1) . $$
Với $t < 1$, ta có $f_k(u) \ge c$. Vậy $\alpha = \lvert c \rvert + \lvert M \rvert$ và $\beta = \alpha (\lVert x_0 \rVert + 1) + \lvert c \rvert$ dùng được.
:::

::: lemma lem:vrnl-envelope-limit (Các bao Moreau tăng tới hàm) {lean="none: Mathlib không có bao Moreau của một hàm lồi"}
Cho $f \in \Gamma_0$ và $x \in \mathbb{R}^n$. Khi đó $M_{\lambda f}(x)$ tăng tới $f(x)$ khi $\lambda \downarrow 0$.
:::

::: proof
Với $u$ cố định, giá trị $f(u) + \lVert u - x \rVert^2 / (2 \lambda)$ tăng khi $\lambda$ giảm, và $u = x$ cho $M_{\lambda f}(x) \le f(x)$. Cho $s$ là giới hạn khi $\lambda \downarrow 0$. Nếu $s = \infty$ thì đã xong, nên giả sử $s < \infty$. Theo @thm:lcvf-fenchel-moreau, $f = f^{**}$, nên $f^*$ không bằng $+\infty$ khắp nơi, và có $a, b$ cho $f(u) \ge \langle a, u \rangle + b$ với mọi $u$. Cho $\lambda_j \downarrow 0$ và $p_j = \operatorname{prox}_{\lambda_j f}(x)$. Khi đó
$$ \frac{\lVert p_j - x \rVert^2}{2 \lambda_j} \le s - b - \langle a, p_j \rangle \le s - b + \lVert a \rVert (\lVert x \rVert + \lVert p_j - x \rVert) . $$
Khi $\lambda_j \to 0$, điều này buộc $p_j \to x$. Tính nửa liên tục dưới cho $f(x) \le \liminf f(p_j) \le \liminf M_{\lambda_j f}(x) = s$.
:::

::: theorem thm:vrnl-envelopes (Hội tụ epi và bao Moreau) {lean="none: Mathlib không có hội tụ epi của các hàm"}
Cho $f_k, f \in \Gamma_0$. Khi đó $f_k \xrightarrow{e} f$ khi và chỉ khi $M_{\lambda f_k}(x) \to M_{\lambda f}(x)$ với mọi $\lambda > 0$ và mọi $x$.
:::

::: proof
Cho $f_k \xrightarrow{e} f$, và cố định $\lambda$ và $x$. Với mỗi $u$, một dãy khôi phục $u_k$ cho $M_{\lambda f_k}(x) \le f_k(u_k) + \lVert u_k - x \rVert^2/(2 \lambda) \to f(u) + \lVert u - x \rVert^2/(2 \lambda)$. Lấy cận dưới đúng theo $u$, ta được $\limsup_k M_{\lambda f_k}(x) \le M_{\lambda f}(x) < \infty$. Đặt $p_k = \operatorname{prox}_{\lambda f_k}(x)$. Theo @lem:vrnl-minorant, với $k \ge k_0$,
$$ M_{\lambda f_k}(x) = f_k(p_k) + \frac{\lVert p_k - x \rVert^2}{2 \lambda} \ge - \alpha \lVert p_k \rVert - \beta + \frac{\lVert p_k - x \rVert^2}{2 \lambda} , $$
nên $(p_k)$ bị chặn. Lấy một dãy con mà trên đó $M_{\lambda f_k}(x)$ dần tới giới hạn dưới của nó và $p_k \to p$. Phần 1 của @def:vrnl-epi-convergence cho $\liminf_k M_{\lambda f_k}(x) \ge f(p) + \lVert p - x \rVert^2 / (2 \lambda) \ge M_{\lambda f}(x)$.

Ngược lại, giả sử các bao Moreau hội tụ. Cho $x_k \to x$. Với mỗi $\lambda$, $M_{\lambda f_k}(x) \le f_k(x_k) + \lVert x_k - x \rVert^2/(2 \lambda)$, nên $\liminf_k f_k(x_k) \ge M_{\lambda f}(x)$. Theo @lem:vrnl-envelope-limit, $\liminf_k f_k(x_k) \ge f(x)$.

Với phần 2, cho $f(x) < \infty$; trong trường hợp khác, $x_k = x$ dùng được. Đặt $p_k^\lambda = \operatorname{prox}_{\lambda f_k}(x)$. Khi đó $f_k(p_k^\lambda) \le M_{\lambda f_k}(x)$, và điểm $p_k^\lambda$ trong bao Moreau với $2 \lambda$ cho
$$ M_{2 \lambda f_k}(x) \le f_k(p_k^\lambda) + \frac{\lVert p_k^\lambda - x \rVert^2}{4 \lambda} = M_{\lambda f_k}(x) - \frac{\lVert p_k^\lambda - x \rVert^2}{4 \lambda} . $$
Khi $k \to \infty$, $\limsup_k f_k(p_k^\lambda) \le M_{\lambda f}(x) \le f(x)$ và $\limsup_k \lVert p_k^\lambda - x \rVert^2 \le 4 \lambda (f(x) - M_{2 \lambda f}(x))$. Cận cuối cùng dần tới $0$ khi $\lambda \downarrow 0$, theo @lem:vrnl-envelope-limit. Đặt $\lambda_j = 1/j$ và chọn $K_1 < K_2 < \cdots$ với $f_k(p_k^{\lambda_j}) \le f(x) + 1/j$ và $\lVert p_k^{\lambda_j} - x \rVert^2 \le 4 \lambda_j (f(x) - M_{2 \lambda_j f}(x)) + 1/j$ với $k \ge K_j$. Đặt $x_k = p_k^{\lambda_j}$ với $K_j \le k < K_{j+1}$, và $x_k = x$ với $k < K_1$. Khi đó $x_k \to x$ và $\limsup_k f_k(x_k) \le f(x)$.
:::

Bao Moreau của một hàm và bao Moreau của hàm liên hợp của nó liên hệ với nhau qua một đẳng thức. Cho $f \in \Gamma_0$ và $\lambda > 0$. Theo @thm:lcvf-inf-conv-conjugate, bao Moreau $M_{\lambda f} = f \mathbin{\square} \frac{1}{2 \lambda} \lVert \cdot \rVert^2$ có hàm liên hợp $f^* + \frac{\lambda}{2} \lVert \cdot \rVert^2$. Nó hữu hạn và lồi, do đó liên tục, nên @thm:lcvf-fenchel-moreau cho $M_{\lambda f} = (f^* + \frac{\lambda}{2} \lVert \cdot \rVert^2)^*$. Với $\langle x, y \rangle - \frac{\lambda}{2} \lVert y \rVert^2 = \frac{1}{2 \lambda} \lVert x \rVert^2 - \frac{\lambda}{2} \lVert y - x/\lambda \rVert^2$, điều này trở thành
$$ M_{\lambda f}(x) + M_{\lambda^{-1} f^*}(x / \lambda) = \frac{\lVert x \rVert^2}{2 \lambda} . $$ {#eq:vrnl-moreau-identity}
Với $\lambda = 1$, các gradient của hai bao Moreau cho phân tích $x = \operatorname{prox}_f(x) + \operatorname{prox}_{f^*}(x)$ của @prop:prox-moreau-decomposition.

::: corollary cor:vrnl-wijsman (Định lý Wijsman) {lean="none: Mathlib không có hội tụ epi của các hàm"}
Cho $f_k, f \in \Gamma_0$. Khi đó $f_k \xrightarrow{e} f$ khi và chỉ khi $f_k^* \xrightarrow{e} f^*$.
:::

::: proof
Theo @thm:lcvf-fenchel-moreau, các hàm liên hợp thuộc $\Gamma_0$. Theo @eq:vrnl-moreau-identity, $M_{\lambda f_k}(x) \to M_{\lambda f}(x)$ với mọi $x$ khi và chỉ khi $M_{\mu f_k^*}(z) \to M_{\mu f^*}(z)$ với mọi $z$, trong đó $\mu = 1/\lambda$ và $z = x/\lambda$. Khi $\lambda$ chạy qua $(0, \infty)$, $\mu$ cũng vậy. Bây giờ áp dụng @thm:vrnl-envelopes cho cả hai phía.
:::

Burke và Hoheisel cho biết rằng hội tụ epi của các hàm lồi bắt nguồn từ R. A. Wijsman, người đã gọi nó là hội tụ infimum (infimal convergence), và họ ghi công hệ quả trên cho ông [@burkehoheisel2013].

## Các ví dụ

Cho $f_k(x) = k \lvert x \rvert$ trên $\mathbb{R}$. Khi đó $f_k \xrightarrow{e} \iota_{\{ 0 \}}$: với $x_k \to x \ne 0$, các giá trị dần tới $\infty$, và $x_k = 0$ khôi phục giá trị $0$. Các hàm liên hợp là $f_k^* = \iota_{[-k, k]}$, chúng hội tụ tới $0 = \iota_{\{ 0 \}}^*$ tại từng điểm và cũng hội tụ epi. Các bao Moreau là các hàm Huber: $M_{\lambda f_k}(v) = v^2/(2 \lambda)$ với $\lvert v \rvert \le \lambda k$ và bằng $k \lvert v \rvert - \lambda k^2 / 2$ trong trường hợp khác, theo @prop:prox-huber. Chúng dần tới $v^2/(2 \lambda) = M_{\lambda \iota_{\{ 0 \}}}(v)$.

Cho $f_k(x) = \lvert x \rvert / k$. Khi đó $f_k \to 0$ cả theo nghĩa từng điểm lẫn theo nghĩa hội tụ epi, và các hàm liên hợp $\iota_{[-1/k, 1/k]}$ hội tụ epi tới $\iota_{\{ 0 \}} = 0^*$. Ở đây các vai trò đổi cho nhau.

Cho $f_k(x) = k \lvert x - 1/k \rvert$. Tại $0$ các giá trị bằng $1$, và tại $x \ne 0$ chúng dần tới $\infty$, nên giới hạn từng điểm là $1 + \iota_{\{ 0 \}}$. Dãy khôi phục $x_k = 1/k$ cho $f_k(x_k) = 0$, và giới hạn epi là $\iota_{\{ 0 \}}$. Các hàm liên hợp là $f_k^*(y) = y/k + \iota_{[-k, k]}(y)$, chúng dần tới $0 = \iota_{\{ 0 \}}^*$, đúng như @cor:vrnl-wijsman dự đoán. Giới hạn từng điểm có hàm liên hợp $-1$, nên phép lấy giới hạn từng điểm không giao hoán với phép lấy liên hợp.

Định lý Wijsman cần tính lồi. Cho $f(x) = \min((x - 1)^2, (x + 1)^2)$, và cho $g$ bằng $0$ trên $[-1, 1]$ và bằng $(\lvert x \rvert - 1)^2$ ở ngoài đoạn đó. Theo @cor:lcvf-closed-hull, $g = f^{**}$, nên $g^* = f^{***} = f^*$. Dãy hằng $f_k = f$ có $f_k^* \xrightarrow{e} g^*$, nhưng $f_k \xrightarrow{e} f \ne g$.

::: check chk:vrnl-epi
1. Tìm giới hạn epi của $f_k(x) = (x - k)^2$ trên $\mathbb{R}$. Hàm này có chính thường không?
2. Cho $f_k(x) = x^2 + \sin(k x)$. Tìm giới hạn từng điểm, nếu nó tồn tại, và giới hạn epi.
3. Kiểm tra @eq:vrnl-moreau-identity với $f = \iota_{\{ 0 \}}$ trên $\mathbb{R}$.
:::
