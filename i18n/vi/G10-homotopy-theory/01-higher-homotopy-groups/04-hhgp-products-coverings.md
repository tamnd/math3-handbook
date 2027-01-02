---
title: "Tích và phép phủ"
source: content/G10-homotopy-theory/01-higher-homotopy-groups/04-hhgp-products-coverings.md
source_hash: "45cc31f9"
translator: agent
reviewed_by: ""
---

Mặt xuyến là $S^1 \times S^1$, và đường thẳng $\mathbb{R}$ phủ mỗi thừa số. Một ánh xạ từ một hình lập phương vào mặt xuyến là một cặp ánh xạ vào các đường tròn. Một ánh xạ từ một hình lập phương vào một đường tròn nâng được lên đường thẳng, mà đường thẳng thì co rút được. Vậy ta chờ đợi $\pi_n(T^2) = 0$ với $n \ge 2$. Mục này chứng minh hai sự kiện đứng sau điều đó: các nhóm đồng luân biến tích thành tích, và một phép phủ không làm thay đổi $\pi_n$ với $n \ge 2$.

## Tích

Cho $(X_\alpha, x_\alpha)$ là một họ các không gian, mỗi không gian có một điểm chọn trước, cho $X = \prod_\alpha X_\alpha$ mang tôpô tích và điểm $x = (x_\alpha)$, và cho $p_\alpha \colon X \to X_\alpha$ là các phép chiếu.

::: proposition prop:hhgp-product (Tích) {lean="none: math3-lean chưa gắn với nhãn này; Bài tập exr:hhgp-lean-product dựng ánh xạ này trong Lean"}
Với $n \ge 1$, ánh xạ $a \mapsto (p_{\alpha *} a)_\alpha$ là một đẳng cấu $\pi_n(X, x) \to \prod_\alpha \pi_n(X_\alpha, x_\alpha)$. Với $n = 0$, nó là một song ánh.
:::

::: proof
Ánh xạ này là một đồng cấu theo @prop:hhgp-induced. Theo @thm:spq-product-universal, một ánh xạ $f \colon I^n \to X$ liên tục khi và chỉ khi mỗi $p_\alpha \circ f$ liên tục, và điều tương tự đúng cho một đồng luân $I^n \times I \to X$. Vậy một ánh xạ từ hình lập phương vào $X$ là một họ các ánh xạ từ hình lập phương vào các $X_\alpha$, và một đồng luân là một họ các đồng luân. Toàn ánh: với các lớp $[f_\alpha]$, ánh xạ $f = (f_\alpha)$ liên tục, và nó gửi $\partial I^n$ thành $x$. Đơn ánh: nếu mỗi $p_\alpha \circ f$ đồng luân với ánh xạ hằng qua một đồng luân $F_\alpha$, thì $(F_\alpha)$ là một đồng luân từ $f$ đến ánh xạ hằng. Với $n = 0$, cùng lập luận đó với các đường chỉ ra rằng các thành phần liên thông đường của $X$ là các tích của các thành phần liên thông đường.
:::

Với $n = 1$, đây là @prop:fgrp-product.

## Phép phủ

::: proposition prop:hhgp-covering (Phép phủ) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$ là một ánh xạ phủ. Với $n \ge 2$, $p_* \colon \pi_n(\tilde{X}, \tilde{x}_0) \to \pi_n(X, x_0)$ là một đẳng cấu.
:::

::: proof
Hình lập phương $I^n$ lồi, nên nó đơn liên và liên thông đường địa phương. Biên $\partial I^n$ của nó đồng phôi với $S^{n-1}$ qua phép chiếu xuyên tâm từ tâm, nên nó liên thông với $n \ge 2$. Thớ $p^{-1}(x_0)$ là rời rạc.

Toàn ánh: cho $f \colon (I^n, \partial I^n) \to (X, x_0)$. Theo @cor:covr-simply-connected-lift, $f$ có một ánh xạ nâng $\tilde{f}$ với $\tilde{f}(0) = \tilde{x}_0$. Ánh xạ $\tilde{f}$ gửi tập liên thông $\partial I^n$ vào thớ rời rạc, nên $\tilde{f}(\partial I^n) = \tilde{x}_0$. Vậy $\tilde{f}$ là một ánh xạ từ hình lập phương, và $p_*[\tilde{f}] = [f]$.

Đơn ánh: giả sử $p \circ \tilde{f} \simeq c$ qua một đồng luân $F$ giữa các ánh xạ từ hình lập phương. Theo @thm:covr-homotopy-lifting, $F$ có một ánh xạ nâng $\tilde{F}$ với $\tilde{F}_0 = \tilde{f}$. Trên tập liên thông $\partial I^n \times I$, ánh xạ nâng nhận giá trị trong thớ, nên nó là hằng với giá trị $\tilde{x}_0$. Ánh xạ $\tilde{F}_1$ nâng ánh xạ hằng, nên nó là hằng trên tập liên thông $I^n$, với giá trị $\tilde{x}_0$. Vậy $\tilde{F}$ là một đồng luân giữa các ánh xạ từ hình lập phương, từ $\tilde{f}$ đến $c$.
:::

Chứng minh tính đơn ánh vẫn đúng với $n = 1$, nên $p_*$ là đơn ánh trên $\pi_1$. Nó không nhất thiết là toàn ánh, vì $\partial I^1$ gồm hai điểm.

::: example ex:hhgp-circle-torus-rp (Đường tròn, mặt xuyến và các không gian xạ ảnh)
1. Ánh xạ $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$ là một phép phủ $\mathbb{R} \to S^1$, và $\mathbb{R}$ co rút được. Vậy $\pi_n(S^1) \cong \pi_n(\mathbb{R}) = 0$ với $n \ge 2$, theo @prop:hhgp-covering và @prop:hhgp-homotopy-invariance.
2. Theo @prop:hhgp-product, $\pi_n(T^2) \cong \pi_n(S^1) \times \pi_n(S^1) = 0$ với $n \ge 2$. Điều tương tự đúng cho mặt xuyến $T^k$ với mỗi số chiều $k$.
3. Với $m \ge 2$, ánh xạ thương $S^m \to \mathbb{R}P^m$ là một phép phủ (@cor:covr-rpn). Vậy $\pi_n(\mathbb{R}P^m) \cong \pi_n(S^m)$ với $n \ge 2$. Đặc biệt $\pi_n(\mathbb{R}P^m) = 0$ với $2 \le n < m$, theo @prop:hhgp-spheres.
:::

## Tác động của nhóm cơ bản

Một phép phủ cũng cho thấy $\pi_1$ tác động như thế nào. Với một ánh xạ bảo toàn điểm gốc $g \colon (I^n, \partial I^n) \to (S^n, y)$, ta viết $\deg [g]$ cho bậc của ánh xạ $\hat{g} \colon S^n \to S^n$ với $\hat{g} \circ \varphi_n = g$, như trong Mục 1.2, tại một điểm gốc $y$ bất kỳ.

::: example ex:hhgp-rp2-action (Mặt phẳng xạ ảnh không phải là không gian abel)
Cho $p \colon S^2 \to \mathbb{R}P^2$ là ánh xạ thương, $\sigma$ là ánh xạ xuyên tâm đối, và $x_0 = p(s_0)$. Cho $\lambda$ là một đường trong $S^2$ từ $s_0$ đến $- s_0$. Khi đó $\gamma = p \circ \lambda$ là một vòng tại $x_0$ sinh ra $\pi_1(\mathbb{R}P^2) \cong \mathbb{Z}/2$, theo @cor:covr-rpn.

Cho $f \colon (I^2, \partial I^2) \to (S^2, s_0)$. Vì $p \circ \sigma = p$, @eq:hhgp-drag cho $p \circ (\lambda (\sigma \circ f)) = \gamma (p \circ f)$. Vậy
$$ \gamma \cdot p_*[f] = p_*[\lambda (\sigma \circ f)] . $$
Đồng luân $\Phi^{\lambda, \sigma \circ f}$ của @eq:hhgp-standard-drag là một đồng luân tự do từ $\sigma \circ f$ đến $\lambda(\sigma \circ f)$, nên hai ánh xạ này có cùng bậc theo phần 2 của @thm:cell-degree-properties. Theo @prop:cell-antipodal, ánh xạ xuyên tâm đối của $S^2$ có bậc $-1$, nên $\deg [\lambda(\sigma \circ f)] = - \deg [f]$.

Vậy qua đẳng cấu $p_*$, phần tử sinh của $\pi_1$ đổi dấu của bậc. Theo @prop:hhgp-spheres, có một lớp của $\pi_2(S^2)$ có bậc $1$, và nó được gửi thành một lớp có bậc $-1$. Vậy tác động không phải là ánh xạ đồng nhất, và $\mathbb{R}P^2$ không phải là một không gian abel. Cùng lập luận đó đúng cho $\mathbb{R}P^m$ với $m$ chẵn, vì khi đó ánh xạ xuyên tâm đối của $S^m$ có bậc $-1$.
:::

Ví dụ tiếp theo có một môđun tự do ở chỗ mà $\mathbb{R}P^2$ có một dấu.

::: example ex:hhgp-wedge-pi2 (Nhóm thứ hai của một đường tròn với một mặt cầu)
Cho $X = S^1 \vee S^2$, với điểm nêm $x_0$. Cho $\tilde{X}$ là đường thẳng thực với một bản sao $S^2_k$ của $S^2$ gắn tại mỗi số nguyên $k$ theo điểm gốc của nó. Ánh xạ $p \colon \tilde{X} \to X$ bằng $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$ trên đường thẳng và bằng ánh xạ đồng nhất từ mỗi $S^2_k$ đến $S^2$ là một phép phủ. Lấy một cung nhỏ của $S^1$ quanh $x_0$ và một chỏm nhỏ của $S^2$ quanh $x_0$. Hợp của chúng được phủ đều. Nghịch ảnh của nó là hợp của các tập rời nhau, mỗi tập ứng với một $k$, gồm một khoảng nhỏ quanh $k$ và chỏm trong $S^2_k$. Vậy $p_* \colon \pi_2(\tilde{X}, 0) \to \pi_2(X, x_0)$ là một đẳng cấu theo @prop:hhgp-covering.

Cho $r_k \colon \tilde{X} \to S^2$ gửi $S^2_k$ lên $S^2$ bằng ánh xạ đồng nhất và gửi phần còn lại thành điểm gốc. Nó liên tục theo @lem:cw-topology, với cấu trúc tế bào có các số nguyên là các ô $0$ chiều. Với $a = [f] \in \pi_2(\tilde{X}, 0)$, đặt
$$ D(a) = \sum_{k \in \mathbb{Z}} \deg [r_k \circ f] \, t^k . $$
Ảnh của $f$ là compact, nên theo @thm:cw-compact-finite nó chỉ gặp hữu hạn ô. Nếu nó không gặp ô $2$ chiều mở của $S^2_k$, thì $r_k \circ f$ là hằng. Vậy tổng là hữu hạn, và $D \colon \pi_2(\tilde{X}, 0) \to \mathbb{Z}[t, t^{-1}]$ là một đồng cấu theo @prop:hhgp-induced và @prop:hhgp-spheres.

Cho $\tau \colon \tilde{X} \to \tilde{X}$ là phép tịnh tiến $x \mapsto x + 1$ trên đường thẳng và là ánh xạ đồng nhất $S^2_k \to S^2_{k+1}$, và cho $\sigma_k$ là đường $u \mapsto k u$ trên đường thẳng từ $0$ đến $k$. Đặt $T a = \beta_{\sigma_1} \tau_* a$. Vì $p \circ \tau = p$, công thức kéo cho $p_*(T a) = \gamma \cdot p_* a$ với vòng $\gamma = p \circ \sigma_1$, là vòng sinh ra $\pi_1(X) \cong \mathbb{Z}$. Đường $r_k \circ \sigma_1$ là hằng và $r_k \circ \tau = r_{k-1}$, nên $\deg [r_k \circ (\sigma_1 (\tau \circ f))] = \deg [r_{k-1} \circ f]$. Vậy
$$ D(T a) = t \, D(a) . $$
Cho $i_k \colon (I^2, \partial I^2) \to (\tilde{X}, k)$ là $\varphi_2$ nối tiếp bởi phép nhúng của $S^2_k$, và cho $e_k = \beta_{\sigma_k} [i_k]$. Tương tự, $D(e_k) = t^k$, vì $r_j \circ i_k$ có bậc $1$ khi $j = k$ và là hằng khi $j \ne k$. Vậy $D$ là toàn ánh.

Với phần tử sinh của $\pi_1(X)$ tác động như $t$, nhóm $\pi_2(X)$ là một môđun trên $\mathbb{Z}[t, t^{-1}]$. Khi đó $D \circ (p_*)^{-1}$ là một ánh xạ môđun từ $\pi_2(S^1 \vee S^2)$ lên môđun tự do trên một phần tử sinh. Trong Mục 3.5, kết quả về tổng nêm các mặt cầu chỉ ra rằng ánh xạ này là một đẳng cấu. Ngay từ bây giờ, $\mathbb{Z}[t, t^{-1}]$ không hữu hạn sinh như một nhóm abel, nên $\pi_2(S^1 \vee S^2)$ cũng không hữu hạn sinh, mặc dù $S^1 \vee S^2$ là một phức CW hữu hạn.
:::

::: check chk:hhgp-products-coverings
1. Tính $\pi_n(S^1 \times S^2)$ với $n \ge 2$ theo $\pi_n(S^2)$.
2. Không gian thấu kính $L(m, r)$ được phủ bởi $S^3$ (@prop:covr-lens). Tìm $\pi_2(L(m, r))$, và chỉ ra rằng $\pi_3(L(m, r)) \cong \pi_3(S^3)$.
3. Trong @ex:hhgp-wedge-pi2, tìm $D(e_2 - 3 e_{-1})$, và một lớp $a$ với $D(a) = 1 + t$.
:::
