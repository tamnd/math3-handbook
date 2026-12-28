---
title: "Sự tăng trưởng ở vô cực"
source: content/C17-convex-analysis/02-convex-functions-conjugates/06-lcvf-recession.md
source_hash: "9ce42e9a"
translator: agent
reviewed_by: ""
---

Vì sao $(1 + x^2)^{1/2}$ có giá trị nhỏ nhất còn $e^x$ thì không? Hàm thứ nhất tăng như $\lvert x \rvert$ theo cả hai hướng, còn hàm thứ hai vẫn bị chặn khi $x \to -\infty$. Trong mục này ta đo các độ dốc ở rất xa, đọc chúng từ $f^*$, và nhờ chúng tìm ra các điểm cực tiểu.

## Hàm lùi xa

Với một hàm lồi $f$ và $x \in \operatorname{dom} f$, thương $q(t) = (f(x + t u) - f(x)) / t$ không giảm theo $t > 0$. Thật vậy, với $0 < s < t$, tính lồi cho $f(x + s u) \le (1 - \frac{s}{t}) f(x) + \frac{s}{t} f(x + t u)$, và đây là $q(s) \le q(t)$.

::: theorem thm:lcvf-recession (Hàm lùi xa) {lean="none: phát biểu được để lại cho một lượt làm sau"}
Cho $(X, Y)$ là một cặp đối ngẫu và $f \in \Gamma_0(X)$. Với $u \in X$ và $x \in \operatorname{dom} f$, đặt
$$ f_\infty(u) = \sup_{t > 0} \frac{f(x + t u) - f(x)}{t} = \lim_{t \to \infty} \frac{f(x + t u) - f(x)}{t} . $$ {#eq:lcvf-recession}
Khi đó $f_\infty$ không phụ thuộc vào $x$, trên đồ thị của nó là nón lùi xa của $\operatorname{epi} f$, và $f_\infty = \sigma_{\operatorname{dom} f^*}$.
:::

::: proof
Giới hạn bằng supremum, vì $q$ không giảm. Cố định $x \in \operatorname{dom} f$ và một số thực $r$. Khi đó $f_\infty(u) \le r$ nghĩa là $f(x + t u) \le f(x) + t r$ với mọi $t > 0$. Điều này nói rằng $(x, f(x)) + t (u, r) \in \operatorname{epi} f$ với mọi $t \ge 0$. Tập $\operatorname{epi} f$ khác rỗng, đóng và lồi trong $X \times \mathbb{R}$. Vậy theo @prop:csep-recession, điều này đúng khi và chỉ khi $(u, r)$ thuộc nón lùi xa của $\operatorname{epi} f$, và nón này không phụ thuộc vào điểm $(x, f(x))$. Do đó trên đồ thị của $f_\infty$ là nón này, và $f_\infty$ không phụ thuộc vào $x$.

Bây giờ cho $\sigma = \sigma_{\operatorname{dom} f^*}$. Tập $\operatorname{dom} f^*$ khác rỗng, vì $f^* \in \Gamma_0(Y)$. Với $y \in \operatorname{dom} f^*$, bất đẳng thức Fenchel-Young cho $f(x + t u) \ge \langle x + t u, y \rangle - f^*(y)$. Chia cho $t$ và cho $t \to \infty$, ta được $f_\infty(u) \ge \langle u, y \rangle$, nên $f_\infty \ge \sigma$. Với chiều còn lại, ta dùng $f = f^{**}$:
$$ f(x + t u) = \sup_{y \in \operatorname{dom} f^*} \big( \langle x, y \rangle - f^*(y) + t \langle u, y \rangle \big) \le f(x) + t \sigma(u) . $$
Vậy mỗi thương không vượt quá $\sigma(u)$, và $f_\infty \le \sigma$.
:::

Hàm $f_\infty$ là **hàm lùi xa** của $f$. Theo định lý, nó thuộc $\Gamma_0(X)$ và thuần nhất dương. Một tập mức dưới khác rỗng $S = \{ f \le r \}$ có nón lùi xa $\{ u : f_\infty(u) \le 0 \}$. Thật vậy, với $x \in S$, $f(x + t u) \le r$ với mọi $t > 0$ khi và chỉ khi thương không giảm $q(t)$ không vượt quá $(r - f(x)) / t$ với mọi $t$, tức là khi $f_\infty(u) = \sup q \le 0$. Trên $\mathbb{R}^n$, @prop:csep-recession-rn khi đó cho thấy các tập mức dưới khác rỗng của $f$ bị chặn khi và chỉ khi $f_\infty(u) > 0$ với mọi $u \ne 0$.

::: example ex:lcvf-recession (Ba hàm lùi xa)
**Log-sum-exp.** Cho $f(x) = \log \sum_{i = 1}^n e^{x_i}$ là hàm [[log-sum-exp]], và $m(u) = \max_i u_i$. Khi đó $t m(u) \le f(t u) \le t m(u) + \log n$, nên $f_\infty(u) = m(u)$. Với $n = 2$ và $u = (1, -2)$, các thương $(f(t u) - f(0)) / t$ là $0.3554$, $0.6547$ và $0.8614$ với $t = 1, 2, 5$. Chúng tăng tới $m(u) = 1$. Ở đây $f(0) = \log 2 = 0.6931$. Theo định lý, $\sigma_{\operatorname{dom} f^*} = \max_i u_i = \sigma_\Delta$ với đơn hình $\Delta$ của các vectơ xác suất, nên bao lồi đóng của $\operatorname{dom} f^*$ là $\Delta$ (@prop:csep-support-function).

**Một giá trị tuyệt đối trơn.** Với $f(x) = (1 + x^2)^{1/2}$, ta có $\lvert t u \rvert \le f(t u) \le 1 + \lvert t u \rvert$, nên $f_\infty(u) = \lvert u \rvert = \sigma_{[-1, 1]}(u)$. Thật vậy, $\operatorname{dom} f^* = [-1, 1]$, với $f^*(y) = -(1 - y^2)^{1/2}$ ở đó (@fig:lcvf-recession).

**Một hàm bậc hai không xác định dương.** Cho $f(x) = \frac12 x_1^2 + x_2$ trên $\mathbb{R}^2$. Khi đó $(f(t u) - f(0)) / t = \frac12 t u_1^2 + u_2$, nên $f_\infty(u) = u_2$ nếu $u_1 = 0$ và $+\infty$ trong trường hợp còn lại. Đây là hàm tựa của đường thẳng $\{ y_2 = 1 \} = \operatorname{dom} f^*$. Vì $f_\infty(0, -1) < 0$, $f$ không bị chặn dưới.
:::

::: figure fig:lcvf-recession {fig=c17-lcvf-recession width=0.8}
Đồ thị của $f(x) = (1 + x^2)^{1/2}$ và nón $(0, 1) + \operatorname{epi} f_\infty$, với $f_\infty(u) = \lvert u \rvert$. Nón này nằm trong $\operatorname{epi} f$. Các cạnh của nó song song với các đường tiệm cận $\pm x$ của đồ thị.
:::

## Hàm bức

::: theorem thm:lcvf-coercive (Hàm bức) {lean="none: phát biểu được để lại cho một lượt làm sau"}
Cho $X$ là một không gian định chuẩn và $f \in \Gamma_0(X)$. Các điều sau tương đương.

1. Có $a > 0$ và $b \in \mathbb{R}$ với $f(x) \ge a \lVert x \rVert - b$ với mọi $x$.
2. Mỗi tập mức dưới $\{ f \le r \}$ với $r \in \mathbb{R}$ bị chặn.
3. Hàm liên hợp $f^*$ hữu hạn trên một hình cầu của $X^*$ quanh $0$, và nó liên tục tại $0$ đối với chuẩn của $X^*$.
4. Điểm $0$ thuộc $\operatorname{core} \operatorname{dom} f^*$.
:::

::: proof
(1) kéo theo (2): trên $\{ f \le r \}$ ta có $\lVert x \rVert \le (r + b) / a$.

(2) kéo theo (1). Cố định $x_0 \in \operatorname{dom} f$. Tập $\{ f \le f(x_0) + 1 \}$ bị chặn, nên nó nằm trong hình cầu mở $B(x_0, R)$ với một $R > 0$ nào đó. Cho $\lVert x - x_0 \rVert \ge R$ và $\lambda = R / \lVert x - x_0 \rVert \in (0, 1]$. Điểm $z = (1 - \lambda) x_0 + \lambda x$ có $\lVert z - x_0 \rVert = R$, nên $f(z) > f(x_0) + 1$. Tính lồi cho $f(z) \le (1 - \lambda) f(x_0) + \lambda f(x)$. Kết hợp lại, $\lambda f(x) > \lambda f(x_0) + 1$, tức là $f(x) > f(x_0) + \lVert x - x_0 \rVert / R$. Với $\lVert x - x_0 \rVert < R$, ta dùng một cận dưới afin liên tục $\langle x, y_0 \rangle - c$ của $f$ (@thm:lcvf-affine). Nó cho $f(x) \ge -\lVert y_0 \rVert (\lVert x_0 \rVert + R) - c$. Trong cả hai trường hợp, $f(x) \ge \lVert x \rVert / R - b$ với một $b$ đủ lớn.

(1) kéo theo (3). Với $\lVert y \rVert \le a$ ta được $\langle x, y \rangle - f(x) \le a \lVert x \rVert - a \lVert x \rVert + b = b$, nên $f^* \le b$ trên hình cầu $a B_*$. Ngoài ra $f^* > -\infty$, vì $f$ chính thường. Vậy @thm:lcvf-lipschitz, áp dụng cho $f^*$ trên không gian định chuẩn $X^*$, cho thấy $f^*$ hữu hạn và Lipschitz gần $0$.

(3) kéo theo (1). Theo tính liên tục, có $r > 0$ và $M$ với $f^* \le M$ trên $r B_*$. Theo @thm:lcvf-fenchel-moreau cho cặp đối ngẫu $(X, X^*)$,
$$ f(x) = \sup_{y \in X^*} \big( \langle x, y \rangle - f^*(y) \big) \ge \sup_{\lVert y \rVert \le r} \langle x, y \rangle - M = r \lVert x \rVert - M . $$
Bước cuối dùng một phiếm hàm đạt chuẩn cho $x$ (@thm:hahn-norming).

(3) và (4) tương đương. Nếu (3) đúng, thì $0$ là một điểm trong của $\operatorname{dom} f^*$, và do đó thuộc phần trong đại số. Ngược lại, $f^*$ lồi, chính thường và nửa liên tục dưới đối với $\sigma(X^*, X)$, nên nó nửa liên tục dưới theo chuẩn. Không gian đối ngẫu $X^*$ là một không gian Banach, nên @thm:lcvf-core áp dụng được cho $f^*$ và cho (3).
:::

Không gian $X$ không nhất thiết đầy đủ. Chứng minh chỉ dùng tính đầy đủ của $X^*$, và điều này đúng với mọi không gian định chuẩn $X$. Một hàm có các tính chất của định lý được gọi là [[coercive-function|bức]].

::: proposition prop:lcvf-supercoercive (Tăng trưởng siêu tuyến tính) {lean="none: phát biểu được để lại cho một lượt làm sau"}
Cho $X$ là một không gian định chuẩn và $f \in \Gamma_0(X)$. Khi đó $f(x) / \lVert x \rVert \to \infty$ khi $\lVert x \rVert \to \infty$ khi và chỉ khi $f^*$ bị chặn trên trên mỗi tập bị chặn của $X^*$.
:::

::: proof
Giả sử $f(x) / \lVert x \rVert \to \infty$, và cho $r > 0$. Có một $R$ với $f(x) \ge r \lVert x \rVert$ khi $\lVert x \rVert \ge R$. Trên hình cầu $\lVert x \rVert \le R$, một cận dưới afin cho $f \ge -m$ với một $m \ge 0$ nào đó. Vậy $f(x) \ge r \lVert x \rVert - m - r R$ với mọi $x$, và bước từ (1) đến (3) ở trên cho $f^* \le m + r R$ trên $r B_*$. Ngược lại, cho $f^* \le M_r$ trên $r B_*$ với mỗi $r > 0$. Bước từ (3) đến (1) cho $f(x) \ge 2 r \lVert x \rVert - M_{2r}$. Vậy $f(x) \ge r \lVert x \rVert$ ngay khi $\lVert x \rVert \ge M_{2r} / r$.
:::

Chẳng hạn, $\frac1p \lVert x \rVert^p$ với $p > 1$ có hàm liên hợp $\frac1q \lVert y \rVert_*^q$, bị chặn trên các tập bị chặn, còn chuẩn có hàm liên hợp $\iota_{B_*}$.

## Điểm cực tiểu

::: corollary cor:lcvf-minimizer (Sự tồn tại của một điểm cực tiểu) {lean="none: phát biểu được để lại cho một lượt làm sau"}
Cho $X$ là một không gian Banach phản xạ, và cho $f \in \Gamma_0(X)$ có các tập mức dưới bị chặn. Khi đó $f$ có một điểm cực tiểu.
:::

::: proof
Cho $m = \inf f < +\infty$, và cố định $r > m$. Tập $S = \{ f \le r \}$ khác rỗng, lồi, đóng và bị chặn. Nó đóng yếu theo @prop:lcvf-weak-lsc, và nó nằm trong một hình cầu $\rho \overline{B}_X$, vốn compact yếu theo @thm:wtop-reflexive-ball. Vậy $S$ compact yếu. Với $m < s \le r$, các tập $\{ f \le s \}$ đóng yếu, khác rỗng và nhỏ dần khi $s$ giảm. Theo tính compact của $S$, giao của chúng theo $s > m$ chứa một điểm $x$. Khi đó $f(x) \le s$ với mọi $s > m$. Vì $f$ chính thường, điều này buộc $m > -\infty$ và $f(x) = m$.
:::

Phương pháp trực tiếp của N7 (@prop:wtop-direct-method) giả sử hàm liên tục. Ở đây tính nửa liên tục dưới là đủ, vì với một hàm lồi nó cho tính nửa liên tục dưới yếu (@prop:lcvf-weak-lsc).

Trên $\mathbb{R}$, hàm $e^x$ không thỏa mãn giả thiết. Hàm liên hợp của nó là $y \log y - y$ trên $[0, \infty)$, nên $0$ là một điểm biên của $\operatorname{dom} f^*$, và $f_\infty = \sigma_{[0, \infty)}$ bằng $0$ với $u \le 0$.

::: example ex:lcvf-no-minimizer (Không có điểm cực tiểu trên một không gian Hilbert)
Trên $\ell^2$, cho $f(x) = \sum_n 2^{-n} (x_n - 1)^2$. Tổng này hữu hạn, vì $(x_n - 1)^2 \le 2 x_n^2 + 2$. Là supremum của các tổng riêng lồi liên tục, $f$ thuộc $\Gamma_0(\ell^2)$. Cho $x^{(N)}$ có các tọa độ bằng $1$ với $n \le N$ và bằng $0$ ở các vị trí sau đó. Khi đó $f(x^{(N)}) = 2^{-N}$, bằng $0.000977$ với $N = 10$, nên $\inf f = 0$. Nhưng $f(x) = 0$ buộc $x_n = 1$ với mọi $n$, và do đó $f$ không có điểm cực tiểu.

Theo @cor:lcvf-minimizer, một tập mức dưới nào đó không bị chặn: $f(x^{(N)}) \le 1$ và $\lVert x^{(N)} \rVert = \sqrt N$. Hàm liên hợp cũng cho thấy điều này. Một tọa độ có hàm liên hợp $c_n(s) = s + 2^{n - 2} s^2 = 2^{n - 2} (s + 2^{1 - n})^2 - 2^{-n}$. Tính theo từng tọa độ, với các dãy cắt cụt như trong @sec:lcvf-opening, ta được $f^*(y) = \sum_n c_n(y_n)$, hữu hạn khi và chỉ khi $\sum_n 2^n y_n^2 < \infty$. Hướng $d_n = 2^{-n/2}$ có $t d \notin \operatorname{dom} f^*$ với $t \ne 0$, nên $0 \notin \operatorname{core} \operatorname{dom} f^*$. Thế nhưng $f_\infty(u) = +\infty$ với mỗi $u \ne 0$, nên tiêu chuẩn của $\mathbb{R}^n$ không còn đúng trên $\ell^2$.
:::

::: check chk:lcvf-recession
(a) Tìm hàm lùi xa của $f(x) = \lvert x - 1 \rvert + 2x$ trên $\mathbb{R}$, và xác định xem $f$ có bức hay không. (b) Tìm hàm lùi xa của $f(x) = x_1^2 + x_2^2$ trên $\mathbb{R}^2$, và hàm tựa của $\operatorname{dom} f^*$.
:::
