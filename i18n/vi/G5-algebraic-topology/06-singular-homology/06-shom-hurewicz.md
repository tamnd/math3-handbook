---
title: "Nhóm cơ bản và H₁"
source: content/G5-algebraic-topology/06-singular-homology/06-shom-hurewicz.md
source_hash: "1b57fdc5"
translator: agent
reviewed_by: ""
---

Một vòng là một ánh xạ $I \to X$ có hai đầu bằng nhau, và một đơn hình kỳ dị $1$ chiều là một ánh xạ $\Delta^1 \to X$. Vậy mỗi vòng là một chu trình $1$ chiều. Mục này chứng minh rằng lớp của chu trình chỉ phụ thuộc vào lớp đường của vòng, và ánh xạ thu được từ $\pi_1$ vào $H_1$ chính là phép abel hóa. Vậy $H_1$ của mỗi không gian liên thông đường suy ra được từ nhóm cơ bản của nó.

## Đường như xích

Ta đồng nhất $\Delta^1$ với $I$ như trong @sec:shom-singular, để mỗi đường $f$ là một đơn hình kỳ dị $1$ chiều với $\partial f = f(1) - f(0)$. Ta viết $c_x$ cho đường hằng tại $x$, $f \cdot g$ cho tích các đường và $\bar{f}$ cho đường đảo ngược, như trong Chương 2. Ta viết $a \sim b$ khi hai xích $1$ chiều sai khác nhau một biên.

::: lemma lem:shom-paths (Đường sai khác một biên) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $f$ và $g$ là các đường trong $X$.

1. Mỗi đường hằng $c_x$ là một biên.
2. Nếu $f \simeq_p g$ thì $f \sim g$.
3. Nếu $f(1) = g(0)$ thì $f \cdot g \sim f + g$.
4. $\bar{f} \sim -f$.
:::

::: proof
Với ý 1, đơn hình kỳ dị $2$ chiều hằng $\kappa$ nhận giá trị $x$ có $\partial \kappa = c_x - c_x + c_x = c_x$.

Với ý 2, cho $F \colon I \times I \to X$ là một đồng luân đường từ $f$ tới $g$. Vậy $F(s, 0) = f(s)$, $F(s, 1) = g(s)$, $F(0, t) = x$ và $F(1, t) = y$. Hãy cắt hình vuông theo đường chéo thành hai tam giác $[(0, 0), (1, 0), (1, 1)]$ và $[(0, 0), (0, 1), (1, 1)]$, rồi hợp các ánh xạ afin này với $F$. Ta được các đơn hình kỳ dị $2$ chiều $\tau_1$ và $\tau_2$. Gọi $d$ là $F$ trên đường chéo. Khi đó
$$ \partial \tau_1 = c_y - d + f , \qquad \partial \tau_2 = g - d + c_x . $$
Vậy $f - g = \partial (\tau_1 - \tau_2) + c_x - c_y$, là một biên theo ý 1.

Với ý 3, định nghĩa $\tau \colon \Delta^2 \to X$ bởi $\tau(t_0, t_1, t_2) = (f \cdot g)(\tfrac12 t_1 + t_2)$. Cạnh $\tau \circ \delta_2$ là $s \mapsto (f \cdot g)(\tfrac12 s) = f(s)$. Cạnh $\tau \circ \delta_0$ là $s \mapsto (f \cdot g)(\tfrac12 + \tfrac12 s) = g(s)$. Cạnh $\tau \circ \delta_1$ là $f \cdot g$ (@fig:shom-hurewicz). Vậy $\partial \tau = g - f \cdot g + f$.

Với ý 4, ý 3 cho $f \cdot \bar{f} \sim f + \bar{f}$. Theo @prop:fgrp-path-laws, $f \cdot \bar{f} \simeq_p c_x$, và $c_x \sim 0$ theo ý 1 và ý 2. Vậy $f + \bar{f} \sim 0$.
:::

::: figure fig:shom-hurewicz {fig=g5-shom-hurewicz width=0.8}
Đơn hình kỳ dị $2$ chiều $\tau$ của @lem:shom-paths, ý 3. Bên trái là tam giác $\Delta^2$, với các đường thẳng mà trên đó $\tau$ là hằng. Mỗi đường thẳng như vậy song song với đoạn thẳng nối $e_1$ với trung điểm của cạnh đối diện. Bên phải là ảnh của nó: các cạnh là $f$, $g$ và $f \cdot g$, nên $\partial \tau = g - f \cdot g + f$.
:::

Ánh xạ $\tau$ của ý 3 là hợp của $f \cdot g$ với một phép chiếu tam giác lên cạnh $[e_0, e_2]$ của nó, phép chiếu này gửi $e_1$ tới trung điểm. Vậy $\tau$ lấp đầy tam giác $f$, $g$, $f \cdot g$ mà không mang thông tin mới nào. Công dụng của nó là nó tồn tại.

## Định lý Hurewicz

::: definition def:shom-hurewicz (Đồng cấu Hurewicz) {lean="none: Mathlib không có đồng cấu Hurewicz"}
Cho $x_0 \in X$. **Đồng cấu Hurewicz** là ánh xạ $h \colon \pi_1(X, x_0) \to H_1(X)$, $h[f] = [f]$, gửi lớp đường của một vòng tới lớp đồng điều của vòng đó, xem như một chu trình $1$ chiều.
:::

Ánh xạ này được định nghĩa tốt theo @lem:shom-paths, ý 2, và nó là một đồng cấu theo ý 3: $h([f][g]) = [f \cdot g] = [f] + [g]$. Nhóm $H_1(X)$ là abel. Vậy theo @prop:hom-abelianization, $h$ phân tích qua abel hóa $\pi_1(X, x_0)^{\mathrm{ab}} = \pi_1(X, x_0) / [\pi_1, \pi_1]$.

::: theorem thm:shom-hurewicz (Hurewicz) {lean="none: Mathlib không có định lý Hurewicz"}
Cho $X$ liên thông đường và $x_0 \in X$. Khi đó $h \colon \pi_1(X, x_0) \to H_1(X)$ là toàn ánh, và hạt nhân của nó là nhóm con hoán tử. Vậy $h$ cảm sinh một đẳng cấu
$$ \pi_1(X, x_0)^{\mathrm{ab}} \cong H_1(X) . $$
:::

::: proof
Với mỗi điểm $x$, chọn một đường $\gamma_x$ từ $x_0$ tới $x$, với $\gamma_{x_0} = c_{x_0}$. Mở rộng tuyến tính $x \mapsto \gamma_x$ thành một đồng cấu $\Gamma \colon C_0(X) \to C_1(X)$. Với một đường $\sigma$ từ $x$ tới $y$, đặt
$$ \langle \sigma \rangle = \gamma_x \cdot \sigma \cdot \bar{\gamma}_y , $$
một vòng tại $x_0$. Theo @lem:shom-paths, ý 3 và ý 4, $h[\langle \sigma \rangle] = [\sigma + \gamma_x - \gamma_y] = [\sigma - \Gamma(\partial \sigma)]$.

Ánh xạ $h$ là toàn ánh. Cho $z = \sum_k m_k \sigma_k$ là một chu trình $1$ chiều. Khi đó
$$ h \Big( \prod_k [\langle \sigma_k \rangle]^{m_k} \Big) = \Big[ \sum_k m_k \sigma_k - \Gamma \Big( \partial \sum_k m_k \sigma_k \Big) \Big] = [z - \Gamma(\partial z)] = [z] , $$
vì $\partial z = 0$.

Hạt nhân nằm trong nhóm con hoán tử. Gọi $A = \pi_1(X, x_0)^{\mathrm{ab}}$, viết theo lối cộng, và gọi $q \colon \pi_1(X, x_0) \to A$ là ánh xạ thương. Định nghĩa một đồng cấu $\Phi \colon C_1(X) \to A$ trên cơ sở bởi $\Phi(\sigma) = q[\langle \sigma \rangle]$. Cho $\tau$ là một đơn hình kỳ dị $2$ chiều với các đỉnh $x = \tau(e_0)$, $y = \tau(e_1)$ và $z = \tau(e_2)$, và các cạnh $\sigma_0 = \tau \circ \delta_0$, $\sigma_1 = \tau \circ \delta_1$, $\sigma_2 = \tau \circ \delta_2$. Khi đó
$$ \langle \sigma_2 \rangle \cdot \langle \sigma_0 \rangle \cdot \overline{\langle \sigma_1 \rangle} \simeq_p \gamma_x \cdot (\sigma_2 \cdot \sigma_0 \cdot \bar{\sigma}_1) \cdot \bar{\gamma}_x $$
theo @prop:fgrp-path-laws, vì các đường $\bar{\gamma}_y \cdot \gamma_y$ và $\bar{\gamma}_z \cdot \gamma_z$ triệt tiêu. Vòng $\sigma_2 \cdot \sigma_0 \cdot \bar{\sigma}_1$ là ảnh qua $\tau$ của một vòng trong $\Delta^2$ chạy quanh biên của nó. Vòng này đồng luân đường với vòng hằng theo @prop:htpy-convex, vì $\Delta^2$ lồi. Vậy $\Phi(\sigma_2) + \Phi(\sigma_0) - \Phi(\sigma_1) = 0$, tức là $\Phi(\partial \tau) = 0$. Vậy $\Phi$ triệt tiêu trên $B_1(X)$.

Giờ cho $f$ là một vòng tại $x_0$ với $h[f] = 0$. Khi đó chu trình $f$ là một biên, nên $\Phi(f) = 0$. Nhưng $\langle f \rangle = c_{x_0} \cdot f \cdot c_{x_0} \simeq_p f$, nên $\Phi(f) = q[f]$. Do đó $q[f] = 0$, và $[f]$ nằm trong nhóm con hoán tử.

Nhóm con hoán tử nằm trong hạt nhân, vì $H_1(X)$ là abel. Vậy hạt nhân là nhóm con hoán tử, và $h$ cảm sinh một đẳng cấu $A \cong H_1(X)$ theo @prop:hom-abelianization. Nghịch đảo của nó là ánh xạ mà $\Phi$ cảm sinh trên $H_1(X)$.
:::

Nếu $X$ không liên thông đường, @lem:shom-components cho $H_1(X)$ là tổng trực tiếp các $H_1$ của các thành phần liên thông đường, và định lý áp dụng được cho từng thành phần.

## Các không gian quen thuộc

Định lý Hurewicz cho $H_1$ của mỗi không gian mà ta biết nhóm cơ bản. Cùng với @thm:shom-h0, nó cho hai nhóm đồng điều đầu tiên.

::: corollary cor:shom-h1-examples (Đồng điều thứ nhất của các không gian quen thuộc) {lean="none: chứng minh cần định lý Hurewicz, mà Mathlib không có"}
Các không gian sau có các nhóm đồng điều thứ nhất như sau.

1. Đường tròn: $H_1(S^1) \cong \mathbb{Z}$, và mặt cầu $S^n$ với $n \ge 2$: $H_1(S^n) = 0$.
2. Bó $k$ đường tròn: $\mathbb{Z}^k$.
3. Mặt xuyến $T^2$: $\mathbb{Z}^2$, và mặt $M_g$: $\mathbb{Z}^{2g}$.
4. Mặt phẳng xạ ảnh $\mathbb{R}P^2$: $\mathbb{Z}/2$, và mặt $N_h$: $\mathbb{Z}^{h-1} \oplus \mathbb{Z}/2$, nên chai Klein $K = N_2$ có $\mathbb{Z} \oplus \mathbb{Z}/2$.
5. Không gian xạ ảnh $\mathbb{R}P^n$ với $n \ge 2$: $\mathbb{Z}/2$, và không gian thấu kính $L(m, r)$: $\mathbb{Z}/m$.
:::

::: proof
Mỗi không gian đều liên thông đường. Ý 1 suy ra từ @thm:fgrp-circle và @prop:fgrp-sphere. Với ý 2, @prop:svk-wedge cho nhóm tự do trên $k$ chữ cái, mà abel hóa của nó là $\mathbb{Z}^k$. Ý 3 và ý 4 là @cor:svk-abelianization-distinguishes, hệ quả này tính abel hóa của các nhóm trong @prop:svk-surfaces. Chai Klein là $N_2$ theo @prop:cw-klein-rp2. Với ý 5, các nhóm $\mathbb{Z}/2$ và $\mathbb{Z}/m$ của @cor:covr-rpn và @prop:covr-lens đều abel.
:::

Các nhóm này khớp với các nhóm đơn hình $H^\Delta_1$ của @prop:shom-torus, @prop:shom-rp2 và @prop:shom-klein. Đây là một ví dụ đầu tiên của phép so sánh ở @sec:shom-comparison. Định lý Hurewicz không nói gì về $H_2$. Với mặt xuyến, @prop:shom-torus đã tìm được một chu trình $2$ chiều của phức Delta, và @sec:shom-comparison phát biểu rằng nó cho $H_2(T^2) \cong \mathbb{Z}$.

Với đường tròn, đẳng cấu gửi vòng $\omega_1$ đi quanh một lần tới một phần tử sinh của $H_1(S^1)$. Một ánh xạ $f \colon S^1 \to S^1$ tác động trên $H_1(S^1) \cong \mathbb{Z}$ như phép nhân với một số nguyên, gọi là bậc của $f$. Theo tính tự nhiên của $h$, suy ra từ định nghĩa của nó, số nguyên này là số $n$ với $f_*[\omega_1] = [\omega_n]$ trong $\pi_1(S^1)$, với một ánh xạ $f$ giữ cố định điểm gốc. Chương 7 định nghĩa bậc của một ánh xạ $S^n \to S^n$ theo cùng cách, từ $H_n(S^n) \cong \mathbb{Z}$.

Định lý cũng cho thấy đồng điều đánh mất những gì. Hình số tám có nhóm cơ bản là một nhóm tự do hạng $2$, không abel, và $H_1$ chỉ giữ lại $\mathbb{Z}^2$. Một không gian có nhóm cơ bản hoàn hảo, tức là bằng nhóm con hoán tử của chính nó, có $H_1 = 0$. Poincaré đã dựng một đa tạp đóng $3$ chiều có tính chất này vào năm 1904. Nhóm cơ bản của nó có $120$ phần tử, và đồng điều của nó giống đồng điều của $S^3$.

::: check chk:shom-hurewicz
1. Hãy dùng @lem:shom-paths để chứng minh rằng $(f \cdot g) \cdot k \sim f + g + k$ với các đường $f$, $g$, $k$ có các đầu khớp nhau.
2. Cho $a$ và $b$ là hai vòng của hình số tám. Hãy tìm $h(a b a^{-1} b^{-1})$ và $h(a^2 b^{-1})$.
3. Không gian nào trong @cor:shom-h1-examples có $H_1 \cong \mathbb{Z}/7$?
:::
