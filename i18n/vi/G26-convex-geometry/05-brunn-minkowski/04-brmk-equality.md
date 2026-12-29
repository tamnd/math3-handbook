---
title: "Khi nào dấu bằng xảy ra"
source: content/G26-convex-geometry/05-brunn-minkowski/04-brmk-equality.md
source_hash: "23745f9e"
translator: agent
reviewed_by: ""
---

## Các vật thể vị tự

Hai tập $A$ và $A'$ là *vị tự với nhau* nếu $A' = \lambda A + x$ hoặc $A = \lambda A' + x$ với một số $\lambda \ge 0$ và một vectơ $x$. Với các vật thể lồi vị tự với nhau, bất đẳng thức là một đẳng thức. Cho $L = \lambda K + x$ với $\lambda > 0$. Khi đó $(1 - t) K + t \lambda K = ((1 - t) + t \lambda) K$ theo @exr:cbod-dilates. Phép tịnh tiến giữ nguyên thể tích (@prop:omeas-dilation), nên
$$ \operatorname{vol}((1 - t) K + t L)^{1/n} = ((1 - t) + t \lambda) \operatorname{vol}(K)^{1/n} = (1 - t) \operatorname{vol}(K)^{1/n} + t \operatorname{vol}(L)^{1/n} . $$
Trong mục này ta chứng minh điều ngược lại cho các vật thể có điểm trong. Chứng minh không dùng nhát cắt của @thm:brmk-compact. Nó ghép các thiết diện của $K$ và $L$ cắt ra cùng một phần thể tích, rồi áp dụng bất đẳng thức trong $\mathbb{R}^{n-1}$ cho các thiết diện được ghép (@fig:brmk-match). Vậy nó cũng cho một chứng minh thứ hai của bất đẳng thức cho các vật thể lồi, bằng quy nạp theo số chiều: bước quy nạp chỉ cần bất đẳng thức cho các thiết diện, và các thiết diện là những vật thể lồi trong $\mathbb{R}^{n-1}$.

::: figure fig:brmk-match {fig=g26-brmk-match width=0.95}
(a) Một tam giác $K$ với các dây cung ở các độ cao $k(\tau)$; phần của tam giác ở dưới độ cao $k(\tau)$ chiếm phần $\tau = \frac14, \frac12, \frac34$ của diện tích. (b) Hình tương tự cho một ngũ giác $L$. (c) Vật thể $M = \frac12 K + \frac12 L$. Ở độ cao $m(\tau) = \frac12 k(\tau) + \frac12 l(\tau)$, nó chứa một nửa tổng của hai dây cung được ghép. Đoạn đứt nét là phần còn lại của dây cung của $M$ ở độ cao đó.
:::

::: lemma lem:brmk-match (Cắt ra một phần thể tích) {lean="none: Mathlib không có các thiết diện của một vật thể lồi"}
Cho $K \subseteq \mathbb{R}^n$, $n \ge 2$, là một vật thể lồi có điểm trong và $\operatorname{vol}(K) = 1$. Cho $u$ là một vectơ đơn vị, và cho $v$ và $[a, b]$ như trong @thm:brmk-sections. Với $\beta \in [a, b]$, đặt $F(\beta) = \int_a^\beta v(s) \, ds$, thể tích của phần của $K$ có $\langle x, u \rangle \le \beta$.

1. $F$ tăng ngặt từ $F(a) = 0$ đến $F(b) = 1$, và $F' = v$ trên $[a, b]$.
2. Hàm ngược $k : [0, 1] \to [a, b]$ của $F$ liên tục và tăng ngặt, với $k(1) = h_K(u)$. Trên $(0, 1)$, nó khả vi và $k'(\tau) = 1 / v(k(\tau))$ liên tục.
3. $\int_0^1 k(\tau) \, d\tau = \langle c(K), u \rangle$.
:::

::: proof
Theo @thm:brmk-sections, $v$ liên tục trên $[a, b]$ và dương trên $(a, b)$. Trên $[a, b]$, tích phân Lebesgue của $v$ bằng tích phân Riemann của nó (@thm:lint-riemann). Vậy @cor:ftc-continuous cho $F' = v$, và $F(b) = \operatorname{vol}(K) = 1$ theo @eq:brmk-cavalieri. Với $\beta < \beta'$ ta có $F(\beta') - F(\beta) = \int_\beta^{\beta'} v > 0$.

Theo @thm:continuous-inverse, hàm ngược $k$ liên tục và tăng ngặt. Mỗi $\tau \in (0, 1)$ bằng $F(\beta)$ với một $\beta \in (a, b)$ nào đó, và tại đó $F'(\beta) = v(\beta) > 0$. Vậy @thm:inverse-derivative cho $k'(\tau) = 1/v(k(\tau))$, một hàm liên tục của $\tau$. Ngoài ra $k(1) = b$ là giá trị lớn nhất của $\langle x, u \rangle$ trên $K$, và giá trị này bằng $h_K(u)$ (@def:cbod-support-function).

Để chứng minh phần 3, ta dùng @thm:substitution với phép đổi biến $\tau = F(s)$. Vì $k(F(s)) = s$ và $F' = v$, nên
$$ \int_0^1 k(\tau) \, d\tau = \int_a^b k(F(s)) \, F'(s) \, ds = \int_a^b s \, v(s) \, ds = \langle c(K), u \rangle $$
theo @eq:brmk-centroid-height, vì $\operatorname{vol}(K) = 1$.
:::

## Trường hợp dấu bằng xảy ra

::: theorem thm:brmk-equality (Dấu bằng trong bất đẳng thức Brunn-Minkowski) {lean="none: Mathlib không có bất đẳng thức Brunn-Minkowski"}
Cho $K$ và $L$ là các vật thể lồi trong $\mathbb{R}^n$ có điểm trong, và cho $0 < t < 1$. Khi đó
$$ \operatorname{vol}((1 - t) K + t L)^{1/n} = (1 - t) \operatorname{vol}(K)^{1/n} + t \operatorname{vol}(L)^{1/n} $$
khi và chỉ khi $L = \lambda K + x$ với một số $\lambda > 0$ và một vectơ $x$.
:::

Kế hoạch của chứng minh có bốn bước.

1. Co giãn $K$ và $L$ để chúng có thể tích $1$, và dời trọng tâm của chúng về $0$.
2. Theo một hướng $u$, ghép các thiết diện của $K$ và $L$ cắt ra cùng một thể tích, như trong @lem:brmk-match.
3. Bất đẳng thức trong $\mathbb{R}^{n-1}$ và @lem:brmk-means cho $\operatorname{vol}(M) \ge 1$ với $M = (1 - t) K + t L$. Dấu bằng buộc các thiết diện được ghép phải có thể tích bằng nhau.
4. Khi đó hai ánh xạ ghép bằng nhau, nên $h_K(u) = h_L(u)$ với mọi $u$, và $K = L$.

::: proof
Ta đã chứng minh chiều "nếu" ở trên. Khi $n = 1$, mọi đoạn compact đều vị tự với nhau. Cho $n \ge 2$, và giả sử dấu bằng xảy ra.

*Bước 1.* Đặt $\alpha = \operatorname{vol}(K)^{1/n}$, $\beta = \operatorname{vol}(L)^{1/n}$, $K' = K/\alpha$, $L' = L/\beta$, $\sigma = (1 - t)\alpha + t\beta$ và $t' = t\beta/\sigma \in (0, 1)$. Khi đó $(1 - t) K + t L = \sigma ((1 - t') K' + t' L')$, nên $\operatorname{vol}((1 - t') K' + t' L') = \sigma^{-n} \sigma^n = 1$. Nếu ta chứng minh được $L'$ là một ảnh tịnh tiến $K' + y$, thì $L = \beta L' = (\beta/\alpha) K + \beta y$. Vậy ta có thể giả sử $\operatorname{vol}(K) = \operatorname{vol}(L) = \operatorname{vol}(M) = 1$. Một phép tịnh tiến $K$ hay $L$ chỉ tịnh tiến $M$. Vậy ta cũng có thể giả sử $c(K) = c(L) = 0$.

*Bước 2.* Cố định một vectơ đơn vị $u$. Gọi $v_K$, $v_L$ và $v_M$ là các hàm thiết diện của $K$, $L$ và $M$, và gọi $k$ và $l$ là các ánh xạ của @lem:brmk-match cho $K$ và $L$. Đặt $m = (1 - t) k + t l$. Nếu $y \in K(k(\tau))$ và $y' \in L(l(\tau))$, thì $(1 - t)(y, k(\tau)) + t(y', l(\tau))$ nằm trong $M$, nên
$$ (1 - t) K(k(\tau)) + t L(l(\tau)) \subseteq M(m(\tau)) . $$
Với $0 < \tau < 1$, đặt $p = n - 1$, $x(\tau) = v_K(k(\tau))^{1/p} > 0$ và $y(\tau) = v_L(l(\tau))^{1/p} > 0$. Dạng 2 của @cor:brmk-measurable trong $\mathbb{R}^{n-1}$ cho $v_M(m(\tau)) \ge ((1 - t) x + t y)^p$. Theo @lem:brmk-match, $m' = (1 - t)/x^p + t/y^p$ trên $(0, 1)$.

*Bước 3.* Theo @lem:brmk-means, $(1 - t) x + t y \ge x^{1 - t} y^t$ và $(1 - t) x^{-p} + t y^{-p} \ge x^{-p(1 - t)} y^{-pt}$. Nhân lũy thừa bậc $p$ của bất đẳng thức thứ nhất với bất đẳng thức thứ hai:
$$ \Phi = \big( (1 - t) x + t y \big)^p \big( (1 - t) x^{-p} + t y^{-p} \big) \ge 1 , $$ {#eq:brmk-phi}
và $\Phi = 1$ chỉ khi $x = y$. Hàm $\Phi$ liên tục trên $(0, 1)$. Cho $0 < \delta < \frac12$. Hàm $m$ có đạo hàm liên tục trên $[\delta, 1 - \delta]$. Hàm $v_M$ liên tục trên đoạn $[a_M, b_M]$ của $M$, và đoạn này chứa mọi $m(\tau)$ với $0 < \tau < 1$. Theo @eq:brmk-cavalieri, @thm:lint-riemann và @thm:substitution,
$$ 1 = \operatorname{vol}(M) \ge \int_{m(\delta)}^{m(1 - \delta)} v_M(s) \, ds = \int_\delta^{1 - \delta} v_M(m(\tau)) \, m'(\tau) \, d\tau \ge \int_\delta^{1 - \delta} \Phi(\tau) \, d\tau . $$
Vậy $\int_{\delta_0}^{1 - \delta_0} (\Phi - 1) \le 2\delta$ với $0 < \delta < \delta_0$. Hàm dưới dấu tích phân liên tục và không âm, nên $\Phi = 1$ trên $[\delta_0, 1 - \delta_0]$. Điều này đúng với mọi $\delta_0$, nên $x = y$ trên $(0, 1)$.

*Bước 4.* Bây giờ $k' = 1/x^p = 1/y^p = l'$ trên $(0, 1)$. Vậy $k - l$ là hằng số trên $(0, 1)$ theo @cor:mvt-same-derivative, và cũng là hằng số trên $[0, 1]$ vì $k$ và $l$ liên tục. Phần 3 của @lem:brmk-match cho $\int_0^1 (k - l) = \langle c(K) - c(L), u \rangle = 0$. Vậy $k = l$, và $h_K(u) = k(1) = l(1) = h_L(u)$. Điều này đúng với mọi vectơ đơn vị $u$, và các hàm tựa là thuần nhất dương. Vậy $h_K = h_L$, và $K = L$ theo @thm:cbod-support.
:::

Nếu không co giãn, bước 1 nói rằng $L$ là một ảnh tịnh tiến của $(\operatorname{vol}(L)/\operatorname{vol}(K))^{1/n} K$. Chứng minh này cũng cho chính bất đẳng thức cho các vật thể lồi có điểm trong, vì bước 3 chứng minh $\operatorname{vol}(M) \ge 1$ mà không cần giả thiết dấu bằng. Đây là một chứng minh bằng quy nạp theo số chiều: bước 2 chỉ cần bất đẳng thức cho các thiết diện, và các thiết diện là những vật thể lồi trong $\mathbb{R}^{n-1}$. Chứng minh của @thm:brmk-compact chuyển qua giới hạn, và một giới hạn có thể biến các bất đẳng thức ngặt thành một đẳng thức. Vậy chứng minh đó không cho biết khi nào dấu bằng xảy ra.

Nếu cả hai vật thể đều không có điểm trong, dấu bằng có thể xảy ra mà hai vật thể không vị tự với nhau. Một tam giác và một đoạn thẳng trong mặt phẳng $x_3 = 0$ của $\mathbb{R}^3$ cho $0 = 0 + 0$. Phát biểu đầy đủ cho các vật thể lồi là Định lý 3.4.2 trong bài giảng của Hug và Weil [@hugweil2011, Theorem 3.4.2]. Định lý này nói rằng dấu bằng xảy ra khi và chỉ khi $K$ và $L$ vị tự với nhau hoặc nằm trong hai siêu phẳng song song. Ở đây một điểm vị tự với mọi vật thể, với $\lambda = 0$. Chứng minh của chúng tôi theo chứng minh ở đó.

::: check chk:brmk-equality

1. Tính hai vế của dạng 2 với $K = [0, 1]^2$, $L = [0, 2]^2$ và $t = \frac12$.
2. Tìm $k(\tau)$ cho $K = [0, 1]^n$ và $u = e_n$, rồi kiểm tra phần 3 của @lem:brmk-match.
3. Chứng minh dùng giả thiết $K$ và $L$ có điểm trong ở đâu?
:::
