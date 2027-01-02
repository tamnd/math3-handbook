---
title: Lời giải
source: content/G10-homotopy-theory/01-higher-homotopy-groups/solutions.md
source_hash: "1b2dbc4c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hhgp-opening
1. Nhóm $H_3(S^2)$ bằng $0$, nên mỗi đồng cấu vào nó bằng $0$. Đồng điều ở bậc $3$ không thể thấy ánh xạ, mặc dù $\eta$ là toàn ánh.
2. Điểm $(z, w) \in S^3$ nằm trên $[0 : 1]$ khi và chỉ khi $z = 0$. Khi đó $|w| = 1$, nên thớ là $\{ (0, \lambda) : |\lambda| = 1 \}$. Trên $[1 : 1]$ ta cần $z = w$, và $|z|^2 + |w|^2 = 1$ cho $|z| = 1/\sqrt{2}$. Vậy thớ là $\{ (\lambda, \lambda) : |\lambda| = 1/\sqrt{2} \}$.
3. Áp dụng @cor:cell-spheres-homotopy với $k = 2$ và $n = 3$. Vì $2 < 3$, mỗi ánh xạ $S^2 \to S^3$ đồng luân không.
:::

::: answer chk:hhgp-groups
1. Ánh xạ $f + g$ dùng $f$ trên $[0, \frac12]$ và $g$ trên $[\frac12, 1]$. Trong $(f + g) + h$, ánh xạ $f + g$ chạy trên $[0, \frac12]$ với tốc độ gấp đôi. Vậy $f$ chạy trên $[0, \frac14]$, $g$ trên $[\frac14, \frac12]$ và $h$ trên $[\frac12, 1]$.
2. Chứng minh trượt hai nửa qua nhau theo một tọa độ thứ hai. Với $n = 1$, hình lập phương $I^1$ không có tọa độ thứ hai, nên không có chỗ cho phép trượt.
3. Theo phần 1 của @prop:hhgp-abelian, $f(1 - s_1, s_2)$ đại diện cho nghịch đảo của $[f]$ đối với $+_1$. Cùng chứng minh đó, với hai tọa độ đổi chỗ cho nhau, chỉ ra rằng $f(s_1, 1 - s_2)$ đại diện cho nghịch đảo đối với $+_2$. Theo phần 2, hai tổng cho cùng một nhóm, và trong một nhóm mỗi phần tử có một nghịch đảo. Vậy hai lớp bằng nhau.
:::

::: answer chk:hhgp-basepoint
1. Cho $F(s, t) = f(s)$. Trên $\partial I^n$ nó bằng $x_0 = \gamma(1 - t)$. Vậy @lem:hhgp-track cho $[F_1] = [\gamma F_0]$, tức là $[f] = [\gamma f]$.
2. Phần tử sinh tác động bởi $k \mapsto -k$, nên các quỹ đạo là $\{ 0 \}$ và các tập $\{ k, -k \}$ với $k \ge 1$. Theo phần 2 của @prop:hhgp-free-classes, các lớp tự do tương ứng với các quỹ đạo. Vậy có một lớp tự do với mỗi $k \ge 0$, và có một song ánh giữa các lớp tự do và $\mathbb{N}$.
3. Phần 1 đúng với mỗi đồng luân, và điểm gốc có thể di chuyển dọc theo đồng luân đó. Phép đổi điểm gốc $\beta_\gamma$ dọc theo vết bù lại cho điều này. Vậy chứng minh không bao giờ cần một nghịch đảo đồng luân bảo toàn điểm gốc.
:::

::: answer chk:hhgp-products-coverings
1. Theo @prop:hhgp-product, $\pi_n(S^1 \times S^2) \cong \pi_n(S^1) \times \pi_n(S^2)$. Theo @ex:hhgp-circle-torus-rp, $\pi_n(S^1) = 0$ với $n \ge 2$. Vậy $\pi_n(S^1 \times S^2) \cong \pi_n(S^2)$.
2. Theo @prop:hhgp-covering, $\pi_n(L(m, r)) \cong \pi_n(S^3)$ với $n \ge 2$. Với $n = 2$, @prop:hhgp-spheres cho $\pi_2(S^3) = 0$, nên $\pi_2(L(m, r)) = 0$. Với $n = 3$, cùng mệnh đề đó cho $\pi_3(L(m, r)) \cong \pi_3(S^3)$.
3. Ánh xạ $D$ là một đồng cấu với $D(e_k) = t^k$. Vậy $D(e_2 - 3 e_{-1}) = t^2 - 3 t^{-1}$, và $a = e_0 + e_1$ có $D(a) = 1 + t$.
:::

::: answer chk:hhgp-relative
1. Với $n = 1$, mặt $I^0$ là điểm $0$, và $J^0$ là điểm $1$. Vậy một ánh xạ giữa các bộ ba là một đường $f$ với $f(0) \in A$ và $f(1) = x_0$. Một đồng luân giữa các bộ ba giữ $f_t(1) = x_0$ và cho $f_t(0)$ di chuyển trong $A$.
2. Mục 1.4 cho $\pi_1(S^1) \cong \mathbb{Z}$ và $\pi_k(S^1) = 0$ với $k \ge 2$, và $\pi_k(D^2) = 0$ với mọi $k$. Đường tròn liên thông đường, nên theo tính khớp tại $\pi_1(D^2, S^1)$, mỗi lớp ở đó bằng $j_*[g]$ với $[g] \in \pi_1(D^2) = 0$. Vậy $\pi_1(D^2, S^1)$ có một phần tử. Với $n \ge 2$, các số hạng $\pi_n(D^2)$ và $\pi_{n-1}(D^2)$ bằng $0$, nên $\partial \colon \pi_n(D^2, S^1) \to \pi_{n-1}(S^1)$ là song ánh. Vậy $\pi_2(D^2, S^1) \cong \mathbb{Z}$, và $\pi_n(D^2, S^1) = 0$ với $n \ge 3$.
3. Mỗi ánh xạ giữa các bộ ba $f \colon (I^n, \partial I^n, J^{n-1}) \to (X, X, x_0)$ là một ánh xạ vào $A = X$. Đồng luân hằng là một đồng luân tương đối với $\partial I^n$ đến một ánh xạ vào $A$. Vậy @prop:hhgp-compression-criterion nói rằng $[f]$ là điểm gốc.
:::

::: answer chk:hhgp-loops
1. Cho $G(s)$ là vòng $t \mapsto F(t, s)$. Khi đó $[G] \in \pi_1(\Omega X)$ tương ứng với $[F]$.
2. Tổng trên $\pi_n(\Omega X)$ dùng tọa độ thứ nhất $s_1$ của $G$. Trong $F(t, s)$, đây là tọa độ thứ hai của $I^{n+1}$, nên nó cho tổng $+_2$. Nhóm $\pi_{n+1}(X)$ dùng $+_1$. Phần 2 của @prop:hhgp-abelian, với $n + 1 \ge 2$, nói rằng $+_1$ và $+_2$ cho cùng một nhóm. Với $n = 0$, hệ quả chỉ khẳng định một song ánh, nên nó không cần tổng.
3. Trong $\Sigma X$, tập $\partial I \times X \cup I \times \{ x_0 \}$ trở thành một điểm. Phần còn lại là đoạn $I \times \{ x_1 \}$ với hai đầu mút được dán vào điểm đó, nên $\Sigma X$ là một đường tròn. Trong $S X$, hai đoạn $\{ x_0 \} \times [-1, 1]$ và $\{ x_1 \} \times [-1, 1]$ được nối với nhau ở cả hai đầu, nên $S X$ cũng là một đường tròn.
:::

::: answer chk:hhgp-h-spaces
1. Ta được $(f \odot g)(t) = e^{2 \pi i t} e^{-2 \pi i t} = 1$, vòng hằng tại điểm gốc. Vậy @cor:hhgp-h-space-sum cho $[f] + [g] = 0$, và $[g] = -[f]$. Điều này khớp với $g(t) = f(1 - t)$.
2. Phép toán $\circ = +$ có phần tử đơn vị $0$. Phép toán $\max$ không có phần tử đơn vị, vì không có số nguyên $e$ nào thỏa mãn $\max(a, e) = a$ với mọi $a \in \mathbb{Z}$. Luật đổi chỗ cũng không đúng: với $a = d = 1$ và $b = c = 0$, vế trái của @eq:hhgp-eh-interchange là $\max(1, 0) + \max(0, 1) = 2$, và vế phải là $\max(1, 1) = 1$.
3. Theo @ex:hhgp-rp2-action, không gian $\mathbb{R}P^2$ không phải là không gian abel. Theo @prop:hhgp-h-space-action, một H-không gian liên thông đường là không gian abel. Đẳng cấu $\pi_n(S^2) \cong \pi_n(\mathbb{R}P^2)$ không nói gì về tác động của $\pi_1(\mathbb{R}P^2)$, vì $S^2$ đơn liên.
:::

::: answer chk:hhgp-whitehead-product
1. Trường hợp $k = l = 1$ của @prop:hhgp-smash-spheres cho một phép đồng phôi $S^1 \wedge S^1 \to S^2$. Theo @def:hhgp-smash, tập $S^1 \vee S^1$ đi đến một điểm, điểm gốc của $S^1 \wedge S^1$.
2. Theo @ex:hhgp-hopf-ab, $H(g_{2,3}) = 2 \cdot 3 = 6$, và $H(\eta) = 1$. Vì $H$ là một đồng cấu, $H(g_{2,3} + \eta) = 6 + 1 = 7$.
3. Chứng minh cần $y x = x y$, và @thm:cup-commutative cho $y x = (-1)^{n^2} x y$. Đại lượng này bằng $x y$ chỉ với $n$ chẵn. Với $n$ lẻ ta được $(x + y)^2 = x y + y x = 0$, và phần 1 của @prop:cup-hopf-basic nói rằng $H(f) = 0$ với mọi $f$.
:::

::: answer chk:hhgp-computing
1. Sắp thứ tự các cạnh của lục giác là $[v, v + 1]$ với $v = 0, \ldots, 4$ và $[0, 5]$. Khi đó các chu trình là $c_{\mathcal{K}} = \sum_{v=0}^{4} [v, v + 1] - [0, 5]$ và $c_{\mathcal{L}} = [0, 1] + [1, 2] - [0, 2]$. Trên $\tau = [0, 1]$ có $[0, 1]$ và $[3, 4]$, mỗi cạnh với $\varepsilon_\sigma = 1$ và hoán vị đồng nhất, nên bậc là $1 \cdot (1 + 1) = 2$. Trên $[1, 2]$ có $[1, 2]$ và $[4, 5]$, với cùng kết quả. Trên $\tau = [0, 2]$, với $\varepsilon_\tau = -1$, có $[2, 3]$ và $[0, 5]$. Cạnh $[2, 3]$ có $\varepsilon_\sigma = 1$, và $f(2) = w_1$, $f(3) = w_0$, nên dấu của nó là $-1$. Cạnh $[0, 5]$ có $\varepsilon_\sigma = -1$ và dấu $1$. Công thức cho $(-1)(-1 - 1) = 2$. Vậy bậc bằng $2$ tại mỗi cạnh.
2. Phép gấp không gửi đỉnh nào thành $-e_0$. Vậy không có đơn hình cao nhất nào được gửi lên một đơn hình $\tau$ chứa $-e_0$, tổng @eq:hhgp-simplicial-degree tại một $\tau$ như vậy là rỗng, và nó cho $0$. Công thức cho cùng một số $\deg |f|$ tại mọi $\tau$. Vậy nó cho $0$ tại mọi đơn hình cao nhất, và trên một đơn hình có nghịch ảnh, các dấu triệt tiêu nhau.
3. Điểm $(z, w)$ nằm trên $[c : 1]$ khi và chỉ khi $z^2 = c w^2$, tức là $z = \zeta w$ với $\zeta^2 = c$. Có hai giá trị của $\zeta$, và mỗi giá trị cho một đường tròn $\{ (\zeta \lambda, \lambda) : |\lambda| = s \}$ với $s^2 (1 + |c|) = 1$. Hai đường tròn này rời nhau, nên thớ có hai thành phần. Khi $\lambda$ đi quanh một lần, cả $z = \zeta \lambda$ và $w = \lambda$ đều đi quanh một lần. Vậy mỗi thành phần quấn một lần theo mỗi hướng.
:::

## Bài tập

::: solution exr:hhgp-contractible
1. Ánh xạ $X \to \{ x_0 \}$ là một tương đương đồng luân. Theo phần 2 của @prop:hhgp-homotopy-invariance, nó cảm sinh một song ánh $\pi_n(X, x_0) \to \pi_n(\{ x_0 \}, x_0)$ với mỗi $n \ge 0$. Một điểm có một ánh xạ $I^n \to \{ x_0 \}$ và một thành phần liên thông đường. Vậy mỗi $\pi_n(X, x_0)$ có một phần tử.
2. Cho $H(s, t) = (1 - t) f(s) + t x_0$. Nó nằm trong $C$, vì $C$ lồi, và nó liên tục. Với $s \in \partial I^n$ ta có $f(s) = x_0$, nên $H(s, t) = x_0$. Ngoài ra $H_0 = f$, và $H_1$ là ánh xạ hằng.
3. Cho $i \colon S^{m-1} \to \mathbb{R}^m \setminus \{ 0 \}$ là phép nhúng và $r(x) = x / |x|$. Khi đó $r \circ i = \mathrm{id}$, và $H(x, t) = (1 - t) x + t x / |x|$ là một đồng luân từ $\mathrm{id}$ đến $i \circ r$. Nó không bao giờ nhận giá trị $0$, vì nó là một bội dương của $x$. Vậy $i$ là một tương đương đồng luân, như trong @prop:htpy-punctured-space. Theo phần 2 của @prop:hhgp-homotopy-invariance, $i_*$ là một đẳng cấu với $n \ge 1$. Nếu $n < m - 1$, phần 1 của @prop:hhgp-spheres nói rằng $\pi_n(S^{m-1}, x_0)$ có một phần tử. Mệnh đề dùng $s_0$, nhưng mặt cầu liên thông đường, nên @prop:hhgp-change-basepoint chuyển kết quả sang $x_0$.
:::

::: solution exr:hhgp-retract
1. Ta có $r \circ i = \mathrm{id}_A$, nên $r_* \circ i_* = \mathrm{id}$ theo phần 3 của @prop:hhgp-induced. Một ánh xạ có nghịch đảo trái thì đơn ánh, và một ánh xạ có nghịch đảo phải thì toàn ánh. Vậy $i_*$ đơn ánh và $r_*$ toàn ánh.
2. Với $n \ge 2$, các nhóm là abel. Cho $\Theta(z) = (r_* z, z - i_* r_* z)$. Vì $r_*(z - i_* r_* z) = r_* z - r_* z = 0$, đây là một đồng cấu $\pi_n(X, x_0) \to \pi_n(A, x_0) \oplus \ker r_*$. Cho $\Theta'(a, k) = i_* a + k$. Khi đó $\Theta \Theta'(a, k) = (a + r_* k, i_* a + k - i_* a) = (a, k)$, vì $r_* k = 0$. Ngoài ra $\Theta' \Theta(z) = i_* r_* z + z - i_* r_* z = z$. Vậy $\Theta$ là một đẳng cấu.
3. Giả sử rằng $r \colon D^{m+1} \to S^m$ là một phép co rút, và lấy $x_0 = s_0$. Theo phần 1, $r_* \colon \pi_m(D^{m+1}, s_0) \to \pi_m(S^m, s_0)$ là toàn ánh. Hình cầu đóng lồi, nên $\pi_m(D^{m+1}, s_0)$ có một phần tử theo @exr:hhgp-contractible. Nhưng $\deg$ gửi $\pi_m(S^m, s_0)$ lên $\mathbb{Z}$ theo phần 2 của @prop:hhgp-spheres, nên nhóm này vô hạn. Đây là một mâu thuẫn.
:::

::: solution exr:hhgp-sphere-classes
1. Theo phần 2 của @lem:hhgp-cube-sphere, $[g] = 0$ khi và chỉ khi $g$ đồng luân với ánh xạ hằng, tương đối với $s_0$. Giả sử rằng $g$ mở rộng được lên $D^{n+1}$. Theo @prop:htpy-nullhomotopic-extends, $g$ đồng luân với một ánh xạ hằng. Khi đó theo @lem:hhgp-based-null, nó đồng luân với ánh xạ hằng có giá trị $x_0$, tương đối với $s_0$. Vậy $[g] = 0$. Ngược lại, nếu $[g] = 0$ thì $g$ đồng luân không, và nó mở rộng được lên $D^{n+1}$ theo @prop:htpy-nullhomotopic-extends.
2. Nhắc lại rằng $\varphi_n(s) = (-\cos \pi |v|, -\sin(\pi |v|) \, v / |v|)$, với $u = 2 s - \mathbb{1}$ và $v = (\| u \|_\infty / |u|) \, u$. Phép đổi $s_1 \mapsto 1 - s_1$ đổi $u_1$ thành $-u_1$ và giữ nguyên $\| u \|_\infty$ và $|u|$. Vậy nó đổi $v_1$ thành $-v_1$ và giữ nguyên $|v|$. Trong $\varphi_n(s)$, tọa độ $v_1$ chỉ xuất hiện trong $y_2$. Vậy $\varphi_n(1 - s_1, s_2, \ldots, s_n) = \rho(\varphi_n(s))$. Tại $u = 0$, cả hai vế đều bằng $(-1, 0, \ldots, 0)$. Do đó $g \circ \rho \circ \varphi_n$ là ánh xạ $\bar{f}$ với $f = g \circ \varphi_n$. Ngoài ra $\rho(s_0) = s_0$, nên $g \circ \rho$ bảo toàn điểm gốc. Theo phần 1 của @prop:hhgp-abelian, $[g \circ \rho] = [\bar{f}] = -[f] = -[g]$.
3. Lớp $\iota_n$ là $[\mathrm{id}]$, và $\deg \iota_n = 1$. Vì $\deg$ là một đồng cấu (@prop:hhgp-spheres), $\deg(-\iota_n) = -1$. Theo phần 2 với $g = \mathrm{id}$, $-\iota_n = [\rho]$. Ánh xạ $\rho$ là phép đối xứng qua siêu phẳng $y_2 = 0$, nên nó có bậc $-1$ theo phần 6 của @thm:cell-degree-properties. Cả hai cách đều cho $-1$.
:::

::: solution exr:hhgp-disc-sequence
Hình cầu đóng lồi, nên $\pi_i(D^n, x_0)$ có một phần tử với mỗi $i \ge 0$ theo @exr:hhgp-contractible.

1. Với $i \ge 2$, dãy chứa $\pi_i(D^n) \to \pi_i(D^n, S^{n-1}) \xrightarrow{\partial} \pi_{i-1}(S^{n-1}) \to \pi_{i-1}(D^n)$, và hai đầu có một phần tử. Tính khớp tại $\pi_{i-1}(S^{n-1})$ nói rằng mỗi phần tử nằm trong ảnh của $\partial$. Tính khớp tại $\pi_i(D^n, S^{n-1})$ nói rằng chỉ có điểm gốc đi đến điểm gốc. Ánh xạ $\partial$ là một đồng cấu, vì tổng dùng $s_1$ và $\partial$ hạn chế lên mặt $s_i = 0$. Vậy $\partial$ là một đẳng cấu.
2. Hình cầu đóng liên thông đường và gặp $S^{n-1}$. Cho $n \ge 2$ và $1 \le i \le n - 1$. Với $i = 1$, mặt cầu $S^{n-1}$ liên thông đường, nên theo tính khớp tại $\pi_1(D^n, S^{n-1})$, mỗi lớp bằng $j_*[g]$ với $[g] \in \pi_1(D^n)$. Vậy tập này có một phần tử. Với $2 \le i \le n - 1$, phần 1 cho $\pi_i(D^n, S^{n-1}) \cong \pi_{i-1}(S^{n-1})$. Nhóm này có một phần tử theo phần 1 của @prop:hhgp-spheres, vì $i - 1 < n - 1$, và theo @prop:hhgp-change-basepoint với điểm gốc $x_0$. Với $n = 1$, điều kiện cho các cặp $0$-liên thông chỉ đòi hỏi mỗi thành phần liên thông đường gặp $A$. Vậy cặp là $(n-1)$-liên thông. Nó không $n$-liên thông. Với $n \ge 2$, phần 1 cho $\pi_n(D^n, S^{n-1}) \cong \pi_{n-1}(S^{n-1})$, và bậc gửi nhóm này lên $\mathbb{Z}$. Với $n = 1$, phần 3 chỉ ra rằng $\pi_1(D^1, S^0, 1)$ có hai phần tử.
3. Một phần tử là lớp của một đường $f$ trong $[-1, 1]$ với $f(0) \in \{ -1, 1 \}$ và $f(1) = 1$. Ánh xạ $\partial [f]$ là thành phần của $f(0)$. Đoạn thẳng liên thông đường, nên theo tính khớp tại $\pi_0(S^0)$, cả hai điểm của $S^0$ đều có dạng $\partial [f]$. Vậy có ít nhất hai lớp. Cho $f$ và $f'$ bắt đầu tại cùng một điểm $p$. Đồng luân $(1 - u) f + u f'$ nằm trong $[-1, 1]$, giữ điểm đầu tại $p$ và điểm cuối tại $1$. Vậy $[f] = [f']$, và có đúng hai lớp.
:::

::: solution exr:hhgp-wedge-summand
1. Cho $\Psi(z) = (r_{X*} z, r_{Y*} z)$. Ta có $r_X \circ i_X = \mathrm{id}_X$, và $r_X \circ i_Y$ là ánh xạ hằng tại $x_0$, ánh xạ này cảm sinh $0$. Tương tự với $r_Y$. Vậy $\Psi \Phi(a, b) = (a, b)$. Các nhóm là abel với $n \ge 2$, nên $\Phi$ là một đồng cấu, và $\Psi \Phi = \mathrm{id}$ chỉ ra rằng $\Phi$ đơn ánh. Mỗi $z$ bằng $\Phi \Psi z + (z - \Phi \Psi z)$, và $\Psi(z - \Phi \Psi z) = 0$. Nếu $\Phi(w) \in \ker \Psi$ thì $w = \Psi \Phi(w) = 0$. Vậy $\pi_n(X \vee Y) = \operatorname{im} \Phi \oplus \ker \Psi$.
2. Với $n = 1$, chứng minh dùng việc $i_{X*} a$ và $i_{Y*} b$ giao hoán với nhau, và điều này có thể không đúng. Theo @prop:svk-wedge, $\pi_1(S^1 \vee S^1)$ là nhóm tự do trên các lớp $a$ và $b$ của hai đường tròn. Ở đây $\Phi(k, l) = a^k b^l$. Khi đó $\Phi(1, 1) = a b$, nhưng $\Phi(0, 1) \Phi(1, 0) = b a$, và $a b \ne b a$ theo @prop:svk-reduced-words. Vậy $\Phi$ không phải là một đồng cấu. Ảnh $\{ a^k b^l \}$ của nó thậm chí không phải là một nhóm con: nó chứa $b$ và $a$, nhưng không chứa từ rút gọn $b a$.
:::

::: solution exr:hhgp-compute-link
*Phần 1.* Điểm $(z, w)$ nằm trên $[c : 1]$ khi và chỉ khi $z^2 = c w^3$ với $w \ne 0$. Đặt $r = |z|$ và $s = |w|$. Khi đó $r^2 = |c| s^3$ và $r^2 + s^2 = 1$. Hàm $s \mapsto |c| s^3 + s^2$ tăng ngặt từ $0$ đến $|c| + 1$ trên $[0, 1]$, nên có đúng một $s \in (0, 1)$ với $|c| s^3 = 1 - s^2$. Vậy thớ nằm trên một mặt xuyến $|z| = r$, $|w| = s$. Viết $z = r e^{i \alpha}$, $w = s e^{i \beta}$ và $\theta = \arg c$. Điều kiện là $2 \alpha - 3 \beta \equiv \theta \pmod{2 \pi}$. Chọn $\alpha_0$ với $2 \alpha_0 = \theta$, và cho $\alpha(t) = \alpha_0 + 6 \pi t$ và $\beta(t) = 4 \pi t$ với $t \in [0, 1]$. Đường cong này thỏa mãn điều kiện, nó đóng, và $z$ đi quanh $3$ lần trong khi $w$ đi quanh $2$ lần. Nó đi qua mỗi điểm của thớ. Với một nghiệm $(\alpha, \beta)$, điều kiện $\beta(t) \equiv \beta$ cho hai giá trị của $t$ theo modulo $1$, hai giá trị này sai khác nhau $\frac12$. Chúng cho các giá trị của $\alpha(t)$ sai khác nhau $3 \pi$. Mỗi giá trị đó thỏa mãn $2 \alpha(t) \equiv 2 \alpha$, nên một trong hai giá trị cho $\alpha(t) \equiv \alpha \pmod{2 \pi}$. Đường cong không có điểm kép trên $[0, 1)$, vì $t - t' \in \frac12 \mathbb{Z}$ và $t - t' \in \frac13 \mathbb{Z}$ cho $t = t'$. Vậy thớ là một đường cong đóng.

*Phần 2.* Trong một tệp kiểm thử của gói `degrees`, hãy gọi `FibreLink(2, 3, 1i, -2, 1000)`, lời gọi này lấy $c_1 = i$, $c_2 = -2$ và $1000$ đỉnh trên mỗi đường cong. Chương trình cho `crossings = -6` và tích phân Gauss `gauss = -6.000291`, với `err == nil`. Dấu của số móc nối phụ thuộc vào định hướng của hai đường cong, và $|\operatorname{lk}| = 6$. Theo @ex:hhgp-hopf-ab, $H(g_{2,3}) = 2 \cdot 3 = 6$. Vậy các giá trị tuyệt đối khớp nhau. Sách không chứng minh rằng bất biến Hopf là một số móc nối. Phép tính này khớp với khẳng định đó cho một ánh xạ.
:::

::: solution exr:hhgp-relative-action
*Phép kéo là một ánh xạ giữa các bộ ba.* Ta có $m(s) \le 1$, và $m(s) = 1$ trên $J^{n-1}$. Trên mặt $I^{n-1}$ ta có $s_n = 0$, nên $m(s) = 2 \| s' - c' \|_\infty$. Đặt $\sigma(s) = (c' + 2(s' - c'), 2 s_n)$. Tại nơi $m(s) \le \frac12$, điểm $\sigma(s)$ nằm trong $I^n$. Tại nơi $m(s) = \frac12$, nó nằm trong $J^{n-1}$, vì hoặc một tọa độ của $c' + 2(s' - c')$ bằng $0$ hoặc $1$, hoặc $2 s_n = 1$. Ở đó cả hai dòng đều cho $x_0 = \gamma(1)$, nên $\gamma f$ liên tục. Trên $J^{n-1}$, giá trị là $\gamma(0) = x_0$. Trên mặt, $\sigma$ gửi các điểm với $m(s) \le \frac12$ vào mặt, nơi $f$ nhận giá trị trong $A$. Các điểm còn lại của mặt đi đến $\gamma$, và $\gamma$ nằm trong $A$. Vậy $\gamma f$ là một ánh xạ giữa các bộ ba.

*Một bổ đề về vết cho trường hợp tương đối.* Cho $F \colon I^n \times I \to X$ gửi $I^{n-1} \times I$ vào $A$, với $F(s, t) = \gamma(1 - t)$ với $s \in J^{n-1}$. Ta khẳng định $[F_1] = [\gamma F_0]$ trong $\pi_n(X, A, x_0)$. Hãy chép lại chứng minh của @lem:hhgp-track với $m$ của ta, với $\sigma(s)$ thay cho $c + 2(s - c)$, và với $\sigma_\mu(s) = (c' + (s' - c')/\mu, s_n / \mu)$ thay cho $c + (s - c)/\mu$. Chứng minh dùng ba sự kiện, và chúng đúng ở đây. Thứ nhất, $m = 1$ trên $J^{n-1}$. Thứ hai, $\sigma$ và $\sigma_\mu$ gửi các điểm với $m(s) = \frac12$, hoặc $m(s) = \mu$, vào $J^{n-1}$. Thứ ba, chúng gửi mặt vào mặt. Vậy $H$ và $K$ là các đồng luân giữa các bộ ba. Trên $J^{n-1}$ chúng nhận giá trị $x_0$. Trên mặt chúng nhận giá trị trong $A$, vì $F$ gửi mặt vào $A$ và $\gamma$ nằm trong $A$.

*Phép kéo chuẩn trong trường hợp tương đối.* Cho $\lambda$ là một đường trong $A$ kết thúc tại $x$, và cho $f$ là một ánh xạ giữa các bộ ba vào $(X, A, x)$. Cho $\Phi^{\lambda, f}(s, t)$ là $f(\sigma_\mu(s))$ tại nơi $m(s) \le \mu$, và là $\lambda(3 - 2 m(s) - t)$ tại nơi $m(s) \ge \mu$, với $\mu = 1 - \frac{t}{2}$. Như trong Mục 1.3, cả hai dòng đều cho $x$ tại $m(s) = \mu$. Giá trị trên $J^{n-1}$ là $\lambda(1 - t)$, mặt đi vào $A$, và đồng luân chạy từ $f$ đến $\lambda f$.

1. Bây giờ các chứng minh của các phần 1 đến 4 của @prop:hhgp-change-basepoint chuyển sang được, với bổ đề về vết cho trường hợp tương đối thay cho @lem:hhgp-track. Trong phần 1, các đồng luân của $\gamma$ nằm trong $A$. Trong phần 2, tổng dùng $s_1$, đây là một trong các tọa độ của $s'$ vì $n \ge 2$. Trên đường $s_1 = \frac12$, cả hai phần của $\Phi^{\gamma, f} + \Phi^{\gamma, g}$ nhận các giá trị của chúng trên $J^{n-1}$, tức là $\gamma(1 - t)$. Vậy $\gamma \cdot [f] = [\gamma f]$ được định nghĩa tốt, nó là một đồng cấu, và $(\gamma \cdot \delta) \cdot a = \gamma \cdot (\delta \cdot a)$. Vòng hằng tác động như ánh xạ đồng nhất, nên mỗi $\gamma$ tác động bởi một tự đẳng cấu với nghịch đảo $\bar{\gamma}$.
2. Trên mặt $s_n = 0$ ta có $m(s) = 2 \| s' - c' \|_\infty$ và $\sigma(s) = (c' + 2(s' - c'), 0)$. Vậy hạn chế của $\gamma f$ lên mặt là ánh xạ @eq:hhgp-drag trong $I^{n-1}$, dựng từ hạn chế của $f$. Vậy $\partial (\gamma \cdot a) = \gamma \cdot \partial a$. Tiếp theo, cho $b = [g] \in \pi_n(X, x_0)$, và cho $G$ là phép kéo chuẩn tuyệt đối @eq:hhgp-standard-drag cho $\gamma$ và $g$. Trên $\partial I^n$ nó nhận giá trị $\gamma(1 - t)$, giá trị này nằm trong $A$. Vậy $G$ thỏa mãn các điều kiện của bổ đề về vết cho trường hợp tương đối. Bổ đề cho $[G_1] = [\gamma^{\mathrm{rel}} g]$ trong $\pi_n(X, A, x_0)$, trong đó $\gamma^{\mathrm{rel}} g$ là phép kéo tương đối. Ở đây $G_1$ là phép kéo tuyệt đối của $g$, và nó đại diện cho $i_* \gamma \cdot b$. Vậy $j_*(i_* \gamma \cdot b) = \gamma \cdot j_* b$.
:::

::: solution exr:hhgp-relative-pi1
1. Vì $A$ liên thông đường, $\pi_0(A)$ có một phần tử. Theo tính khớp tại $\pi_1(X, A, x_0)$, mỗi lớp bằng $j_*[g]$, nên $j_*$ là toàn ánh. Cho $a$ là một vòng trong $A$ tại $x_0$, và giả sử rằng $\gamma \simeq_p a \cdot \gamma'$. Cho $G(t, u) = (a \cdot \gamma')(\frac{u}{2} + (1 - \frac{u}{2}) t)$. Khi đó $G_0 = a \cdot \gamma'$ và $G_1 = \gamma'$. Ngoài ra $G(0, u) = a(u) \in A$ và $G(1, u) = x_0$. Vậy $G$ là một đồng luân giữa các bộ ba, và $j_*[\gamma] = j_*[a \cdot \gamma'] = j_*[\gamma']$. Ngược lại, cho $F \colon I \times I \to X$ là một đồng luân giữa các bộ ba từ $\gamma$ đến $\gamma'$. Đặt $a(u) = F(0, u)$. Nó là một vòng trong $A$, vì $a(0) = \gamma(0) = x_0$ và $a(1) = \gamma'(0) = x_0$. Trong hình vuông, cạnh dưới $t \mapsto (t, 0)$ đồng luân tương đối với hai đầu mút với đường đi lên theo cạnh trái, dọc theo cạnh trên và đi xuống theo cạnh phải. Đồng luân đường thẳng làm điều này, vì hình vuông lồi. Hợp với $F$. Điều này cho $\gamma \simeq_p a \cdot (\gamma' \cdot c)$, vì $F(1, u) = x_0$. Theo @prop:fgrp-path-laws, $[\gamma] = [a][\gamma'] \in K [\gamma']$.
2. Theo @prop:svk-wedge, $\pi_1(X)$ là nhóm tự do trên các lớp $a$ và $b$ của hai đường tròn, và $K$ là nhóm con $\langle a \rangle$ gồm các lũy thừa của $a$. Giả sử rằng một luật nhóm làm cho $j_*$ là một đồng cấu. Phần tử đơn vị của nó là $j_*(1)$, nên hạt nhân của nó là $j_*^{-1}(j_*(1))$. Theo phần 1, tập này là $K \cdot 1 = K$. Một hạt nhân là một nhóm con chuẩn tắc. Nhưng $b a b^{-1}$ là một từ rút gọn không phải là một lũy thừa của $a$, nên $b a b^{-1} \notin K$ theo @prop:svk-reduced-words. Đây là một mâu thuẫn.
:::

::: solution exr:hhgp-group-abelian
1. Ánh xạ $F(s, t) = \gamma(1 - t) f(s)$ liên tục, vì phép nhân của $G$ liên tục. Với $s \in \partial I^n$ ta có $f(s) = e$, nên $F(s, t) = \gamma(1 - t)$. Ngoài ra $F_0 = \gamma(1) f = f$ và $F_1 = \gamma(0) f = f$. Vậy @lem:hhgp-track cho $[f] = [\gamma f] = \gamma \cdot [f]$.
2. Phép tịnh tiến trái $L_g(x) = g x$ là một ánh xạ bảo toàn điểm gốc $(G, e) \to (G, g)$, và $L_{g^{-1}}$ là nghịch đảo của nó. Theo phần 3 của @prop:hhgp-induced, $(L_{g^{-1}})_* (L_g)_* = \mathrm{id}$ và $(L_g)_* (L_{g^{-1}})_* = \mathrm{id}$. Vậy $(L_g)_*$ là một đẳng cấu $\pi_n(G, e) \to \pi_n(G, g)$. Điều này không cần một đường từ $e$ đến $g$.
3. Cho $x, y \in G_0$, với các đường $\alpha$ từ $e$ đến $x$ và $\beta$ từ $e$ đến $y$. Khi đó $t \mapsto \alpha(t) \beta(t)^{-1}$ là một đường từ $e$ đến $x y^{-1}$, nên $G_0$ là một nhóm con. Với $g \in G$, đường $t \mapsto g \alpha(t) g^{-1}$ chạy từ $e$ đến $g x g^{-1}$, nên $G_0$ chuẩn tắc. Phép đồng phôi $L_g$ gửi các thành phần liên thông đường lên các thành phần liên thông đường, và nó gửi $G_0$ thành thành phần của $g$. Vậy các thành phần liên thông đường là các lớp ghép $g G_0$. Vậy $\pi_0(G)$ là tập $G / G_0$, và nó là một nhóm vì $G_0$ chuẩn tắc.
:::

::: solution exr:hhgp-lean-product
Một ánh xạ từ hình lập phương vào $X \times Y$ là một cặp ánh xạ từ hình lập phương. Ta hợp với `ContinuousMap.fst` và `ContinuousMap.snd` theo một chiều, và ghép cặp bằng `ContinuousMap.prodMk` theo chiều kia. Phép hợp tôn trọng đồng luân tương đối với biên nhờ `HomotopicRel.comp_continuousMap`. Phép ghép cặp tôn trọng nó nhờ `HomotopyRel.prod`. Hai ánh xạ hợp đã là ánh xạ đồng nhất ngay trên các đại diện, nên `GenLoop.ext` chứng minh cả hai luật nghịch đảo.

```lean
import Mathlib.Topology.Homotopy.HomotopyGroup
import Mathlib.Topology.Homotopy.Product

open scoped Topology Topology.Homotopy

variable {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] {x : X} {y : Y}

def genLoopFst (n : ℕ) (p : Ω^ (Fin n) (X × Y) (x, y)) : Ω^ (Fin n) X x :=
  ⟨ContinuousMap.fst.comp p.val, fun t ht => by
    show (p.val t).1 = x
    rw [p.2 t ht]⟩

def genLoopSnd (n : ℕ) (p : Ω^ (Fin n) (X × Y) (x, y)) : Ω^ (Fin n) Y y :=
  ⟨ContinuousMap.snd.comp p.val, fun t ht => by
    show (p.val t).2 = y
    rw [p.2 t ht]⟩

def genLoopPair (n : ℕ) (p : Ω^ (Fin n) X x) (q : Ω^ (Fin n) Y y) :
    Ω^ (Fin n) (X × Y) (x, y) :=
  ⟨p.val.prodMk q.val, fun t ht => by
    show (p.val t, q.val t) = (x, y)
    rw [p.2 t ht, q.2 t ht]⟩

def piFst (n : ℕ) : π_ n (X × Y) (x, y) → π_ n X x :=
  Quotient.map (genLoopFst n) fun _ _ h =>
    ContinuousMap.HomotopicRel.comp_continuousMap h ContinuousMap.fst

def piSnd (n : ℕ) : π_ n (X × Y) (x, y) → π_ n Y y :=
  Quotient.map (genLoopSnd n) fun _ _ h =>
    ContinuousMap.HomotopicRel.comp_continuousMap h ContinuousMap.snd

def piPair (n : ℕ) : π_ n X x → π_ n Y y → π_ n (X × Y) (x, y) :=
  Quotient.map₂ (genLoopPair n) fun _ _ h₁ _ _ h₂ => by
    obtain ⟨F⟩ := h₁
    obtain ⟨G⟩ := h₂
    exact Nonempty.intro (F.prod G)

def piProdEquiv (n : ℕ) : π_ n (X × Y) (x, y) ≃ π_ n X x × π_ n Y y where
  toFun a := (piFst n a, piSnd n a)
  invFun b := piPair n b.1 b.2
  left_inv a := by
    induction a using Quotient.inductionOn with
    | h p => exact congrArg (Quotient.mk _) (GenLoop.ext _ _ fun t => rfl)
  right_inv b := by
    obtain ⟨b₁, b₂⟩ := b
    induction b₁ using Quotient.inductionOn with
    | h p =>
      induction b₂ using Quotient.inductionOn with
      | h q =>
        exact Prod.ext (congrArg (Quotient.mk _) (GenLoop.ext _ _ fun t => rfl))
          (congrArg (Quotient.mk _) (GenLoop.ext _ _ fun t => rfl))

example (n : ℕ) : Nonempty (π_ n (X × Y) (x, y) ≃ π_ n X x × π_ n Y y) :=
  ⟨piProdEquiv n⟩
```
:::

::: solution exr:hhgp-wedge-action
1. Cho $\tilde{X}$ các ô của @ex:hhgp-wedge-pi2: các số nguyên làm các ô $0$ chiều, các đoạn đơn vị làm các ô $1$ chiều và một ô $2$ chiều trong mỗi $S^2_k$. Đường thẳng $\mathbb{R}$ là một phức con co rút được, và $\tilde{X} / \mathbb{R}$ là tổng nêm $\bigvee_k S^2_k$. Theo @prop:cw-quotient-contractible, ánh xạ thương $Q$ là một tương đương đồng luân, nên $Q_*$ là một đẳng cấu trên $\pi_2$ theo @prop:hhgp-homotopy-invariance. Cho $r'_k$ co mọi mặt cầu của tổng nêm trừ $S^2_k$. Khi đó $r_k = r'_k \circ Q$. Đặt $D'(b) = \sum_k \deg[r'_k \circ b] \, t^k$, sao cho $D = D' \circ Q_*$. Theo sự kiện từ Mục 3.5, $\pi_2(\bigvee_k S^2_k)$ là nhóm abel tự do trên các lớp $[j_k]$ của các phép nhúng. Vì $D'[j_k] = t^k$, ánh xạ $D'$ gửi một cơ sở thành một cơ sở, nên nó là một đẳng cấu. Vậy $D$ là một đẳng cấu, và $D \circ (p_*)^{-1}$ cũng vậy theo @prop:hhgp-covering. Trong ví dụ, $p_* e_0 = \iota$ và $p_*(T a) = \gamma \cdot p_* a$, nên $p_*(T^k e_0) = \gamma^k \cdot \iota$ với mọi $k \in \mathbb{Z}$. Ngoài ra $D(T^k e_0) = t^k$. Vậy $D (p_*)^{-1}$ gửi $\gamma^k \cdot \iota$ thành $t^k$. Các lũy thừa $t^k$ là một cơ sở của $\mathbb{Z}[t, t^{-1}]$, nên các lớp $\gamma^k \cdot \iota$ là một cơ sở của $\pi_2(X)$.
2. Cho $P = D (p_*)^{-1}(a)$. Theo phần 1, $D (p_*)^{-1}(\gamma^k \cdot a) = t^k P$. Giả sử $t^k P = P$ với $P \ne 0$. Lũy thừa thấp nhất của $t$ trong $t^k P$ lớn hơn lũy thừa thấp nhất trong $P$ đúng $k$. Vậy $k = 0$. Với $a = \iota$ ta có $P = 1 \ne 0$, nên $\gamma \cdot \iota \ne \iota$, và $X$ không phải là không gian abel.
3. Ví dụ và các phần 1 và 2 chỉ dùng các ô, bậc trên $\pi_n(S^n)$ từ @prop:hhgp-spheres, phép kéo và sự kiện từ Mục 3.5. Tất cả những điều này đều đúng với $S^n$ thay cho $S^2$, với $n \ge 2$. Vậy $\pi_n(S^1 \vee S^n)$ là nhóm abel tự do trên các lớp $\gamma^k \cdot \iota$, và tác động là tự do ngoài $0$.
:::

::: solution exr:hhgp-whitehead-action
Kế hoạch là chứng minh công thức cho một không gian phổ dụng rồi chuyển nó sang mọi $X$ nhờ tính tự nhiên. Trong $X_u = S^1 \vee S^n$, ta nâng ánh xạ $W$ lên phép phủ của @exr:hhgp-wedge-action, nơi ánh xạ $D$ đếm các bậc, và $D$ đơn ánh theo bài tập đó.

*Trường hợp phổ dụng.* Cho $f_u = \varphi_1$ vào $S^1$ và $g_u = \varphi_n$ vào $S^n$, nên $\gamma = [f_u]$ và $\iota = [g_u]$. Cho $\tilde{X}$, $p$, $r_k$, $T$, $e_0$ và $D$ như trong @ex:hhgp-wedge-pi2, với $S^n_k$ thay cho $S^2_k$ (phần 3 của @exr:hhgp-wedge-action). Viết các điểm của $\partial I^{n+1}$ dưới dạng $(a, b)$ với $a \in I$ và $b \in I^n$. Định nghĩa $L \colon \partial I^{n+1} \to \tilde{X}$ bởi ba quy tắc:

1. $L(a, b) = a - 1$ trên đường thẳng, tại nơi $b \in \partial I^n$;
2. $L(1, b) = g_u(b)$ trong $S^n_0$;
3. $L(0, b) = g_u(b)$ trong $S^n_{-1}$.

Tại nơi các quy tắc gặp nhau, $b \in \partial I^n$, và cả hai quy tắc cho điểm $0$ hoặc $-1$ của đường thẳng. Vậy $L$ liên tục. Ngoài ra $p \circ L = W_{f_u, g_u}$, vì $p(a - 1) = \varphi_1(a)$, và $L(\mathbb{1}) = 0$. Vậy $[\gamma, \iota] = p_*[L \circ \chi_{n+1}]$.

*Các bậc.* Ánh xạ $r_k \circ L$ là hằng với $k \ne 0, -1$. Cho $\zeta = r_0 \circ L$. Nó là $\varphi_n(b)$ trên mặt $a = 1$ và là $s_0$ ở những nơi khác. Cho $\rho(a, b) = (1 - a, b)$. Khi đó $r_{-1} \circ L = \zeta \circ \rho$. Cho $d = \deg(\zeta \circ \chi_{n+1})$. Nó chỉ phụ thuộc vào $n$. Ta chỉ ra $d = \pm 1$. Trong các tọa độ $u = 2 s - \mathbb{1}$, cho $C$ là tập các $u \in \partial I^{n+1}$ với $u_1 \le \max_{i \ge 2} |u_i|$. Nó là $\partial I^{n+1}$ bỏ đi mặt mở $a = 1$. Nó là một hợp các mặt đóng, nên nó là một phức con của cấu trúc ô của $\partial I^{n+1}$ cho bởi các mặt mở của hình lập phương. Nó co rút được: cho $N(v) = v / \| v \|_\infty$, và di chuyển $u$ theo $N((1 - \lambda) u - \lambda e_1)$ với $\lambda \in I$. Vectơ $v = (1 - \lambda) u - \lambda e_1$ khác $0$, vì $e_1 \notin C$. Ta có $v_1 \le (1 - \lambda) u_1 \le (1 - \lambda) \max_{i \ge 2} |u_i| = \max_{i \ge 2} |v_i|$. Vậy $v$ thỏa mãn điều kiện của $C$, và $N(v)$ cũng vậy. Đường bắt đầu tại $u$ và kết thúc tại $-e_1$. Ánh xạ $\zeta$ là hằng trên $C$, nên $\zeta = h \circ q$, trong đó $q \colon \partial I^{n+1} \to \partial I^{n+1} / C$ là ánh xạ thương. Ánh xạ $h$ liên tục, vì $q$ là một ánh xạ thương. Nó gửi điểm $q(C)$ thành $s_0$, và trên mặt mở nó là $\varphi_n$. Theo phần 1 của @lem:hhgp-cube-sphere, $\varphi_n$ gửi phần trong của $I^n$ một cách song ánh lên $S^n \setminus \{ s_0 \}$. Vậy $h$ là một song ánh. Miền xác định của nó compact và $S^n$ là Hausdorff, nên $h$ là một phép đồng phôi. Theo @prop:cw-quotient-contractible, $q$ là một tương đương đồng luân. Vậy $\zeta \circ \chi_{n+1}$ là một tương đương đồng luân, và $d = \pm 1$ theo phần 4 của @thm:cell-degree-properties.

Ánh xạ $\kappa_{n+1}$ giao hoán với phép đổi dấu của $u_1$. Vậy $\chi_{n+1}^{-1} \rho \chi_{n+1} = R_{n+1}^{-1} r R_{n+1}$, trong đó $r$ đổi dấu của tọa độ thứ nhất. Đây là một phép đối xứng qua một siêu phẳng đi qua $0$, nên nó có bậc $-1$ theo phần 6 của @thm:cell-degree-properties. Theo phần 1 của định lý đó, $\deg(\zeta \rho \chi_{n+1}) = \deg(\zeta \chi_{n+1} \circ \chi_{n+1}^{-1} \rho \chi_{n+1}) = -d$. Vậy
$$ D[L \circ \chi_{n+1}] = d - d \, t^{-1} . $$
Vì $D(T a) = t D(a)$, ta có $D(T^{-1} e_0) = t^{-1}$, nên $D(d (e_0 - T^{-1} e_0)) = d - d t^{-1}$. Ánh xạ $D$ đơn ánh, nên $[L \circ \chi_{n+1}] = d (e_0 - T^{-1} e_0)$. Áp dụng $p_*$, với $p_* e_0 = \iota$ và $p_* T^{-1} e_0 = \gamma^{-1} \cdot \iota$:
$$ [\gamma, \iota] = d \, (\iota - \gamma^{-1} \cdot \iota) . $$

*Tính tự nhiên.* Cho $\alpha = [f] \in \pi_1(X, x_0)$ và $\beta = [g] \in \pi_n(X, x_0)$. Theo phần 1 của @lem:hhgp-cube-sphere, có các ánh xạ bảo toàn điểm gốc $f' \colon S^1 \to X$ và $g' \colon S^n \to X$ với $f = f' \circ \varphi_1$ và $g = g' \circ \varphi_n$. Cho $F = f' \vee g'$. Khi đó $F \circ f_u = f$, $F \circ g_u = g$ và $F \circ W_{f_u, g_u} = W_{f, g}$. Vậy $F_*[\gamma, \iota] = [\alpha, \beta]$ và $F_* \iota = \beta$. Theo @eq:hhgp-drag, $F \circ (\bar{f}_u \, g_u) = \bar{f} \, g$, nên $F_*(\gamma^{-1} \cdot \iota) = \alpha^{-1} \cdot \beta$. Vì $F_*$ là một đồng cấu, $[\alpha, \beta] = d (\beta - \alpha^{-1} \cdot \beta)$. Áp dụng điều này cho $\alpha^{-1}$ thay cho $\alpha$. Điều này cho $[\alpha^{-1}, \beta] = d (\beta - \alpha \cdot \beta)$.

*Trường hợp $n = 1$.* Mục 1.8 cho $[\alpha, \beta] = \alpha^{-1} \beta^{-1} \alpha \beta$. Tác động là phép liên hợp, nên $\alpha^{-1} \cdot \beta = \alpha^{-1} \beta \alpha$. Khi đó $(\alpha^{-1} \cdot \beta)^{-1} \beta = \alpha^{-1} \beta^{-1} \alpha \beta$. Vậy công thức đúng với $n = 1$ với $d = 1$, khi viết theo luật nhóm của $\pi_1$.
:::

::: solution exr:hhgp-whitehead-h-space
Cho $\alpha = [f]$ và $\beta = [g]$. Cho $f_1 = \mu(\cdot, x_0) \circ f$ và $g_1 = \mu(x_0, \cdot) \circ g$. Các ánh xạ $\mu(\cdot, x_0)$ và $\mu(x_0, \cdot)$ đồng luân với ánh xạ đồng nhất tương đối với $x_0$. Vậy $[f_1] = \alpha$ và $[g_1] = \beta$ theo phần 2 của @prop:hhgp-induced. Ánh xạ $G(a, b) = \mu(f(a), g(b))$ được định nghĩa trên toàn bộ $I^{k+l}$. Với $a \in \partial I^k$ nó bằng $\mu(x_0, g(b)) = g_1(b)$, và với $b \in \partial I^l$ nó bằng $f_1(a)$. Vậy hạn chế của $G$ lên $\partial I^{k+l}$ là $W_{f_1, g_1}$. Vì tích Whitehead chỉ phụ thuộc vào các lớp, $[\alpha, \beta]$ là lớp của $W_{f_1, g_1} \circ \chi_{k+l} = G \circ \kappa_{k+l}^{-1} \circ R_{k+l}$ trên $S^{k+l-1}$. Vế phải được định nghĩa trên toàn bộ $D^{k+l}$, nên ánh xạ mở rộng được lên hình cầu đóng. Theo @prop:htpy-nullhomotopic-extends, nó đồng luân không, và theo @lem:hhgp-based-null, nó đồng luân với ánh xạ hằng tương đối với $s_0$. Theo phần 2 của @lem:hhgp-cube-sphere, $[\alpha, \beta] = 0$.
:::

::: solution exr:hhgp-wedge-s2
Có hai sự kiện giúp ích. Thứ nhất, với một ánh xạ bảo toàn điểm gốc $\psi$ ta có $\psi \circ W_{f, g} = W_{\psi f, \psi g}$, nên $\psi_*[\alpha, \beta] = [\psi_* \alpha, \psi_* \beta]$. Thứ hai, $[\alpha, 0] = 0$ và $[0, \beta] = 0$. Với $[\alpha, 0]$, lấy ánh xạ hằng $c$ cho lớp $0$. Khi đó $W_{f, c}(a, b) = f(a)$ trên toàn bộ $\partial I^{k+l}$, nên nó mở rộng thành ánh xạ $(a, b) \mapsto f(a)$ trên $I^{k+l}$. Khi đó phần cuối của lời giải của @exr:hhgp-whitehead-h-space cho $[\alpha, 0] = 0$. Trường hợp $[0, \beta]$ cũng như vậy.

1. Các ánh xạ $r_{1*}$, $r_{2*}$ và $\nabla_*$ là các đồng cấu theo @prop:hhgp-induced, và $H \colon \pi_3(S^2) \to \mathbb{Z}$ là một đồng cấu theo @prop:hhgp-hopf-homomorphism với $n = 2$. Vậy $\Lambda$ là một đồng cấu.
2. Ta có $r_1 i_1 = \mathrm{id}$, trong khi $r_2 i_1$ là hằng, và $\nabla i_1 = \mathrm{id}$. Một ánh xạ hằng cảm sinh $0$, và $H(0) = 0$. Cùng với $H(\eta) = 1$, điều này cho $\Lambda(i_{1*}[\eta]) = (1, 0, 1)$. Tương tự, $\Lambda(i_{2*}[\eta]) = (0, 1, 1)$. Với $w$, sự kiện thứ nhất cho $r_{1*} w = [\iota_2, 0] = 0$, $r_{2*} w = [0, \iota_2] = 0$ và $\nabla_* w = [\iota_2, \iota_2]$. Theo @prop:hhgp-whitehead-hopf, $H([\iota_2, \iota_2]) = \pm 2$. Vậy $\Lambda(w) = (0, 0, \pm 2)$.
3. Cho $\Psi(x, y, z) = x \, i_{1*}[\eta] + y \, i_{2*}[\eta] + z \, w$. Nó là một đồng cấu $\mathbb{Z}^3 \to \pi_3(S^2 \vee S^2)$. Ánh xạ hợp $\Lambda \circ \Psi$ có ma trận với các hàng $(1, 0, 1)$, $(0, 1, 1)$ và $(0, 0, \pm 2)$, có định thức $\pm 2 \ne 0$. Vậy $\Lambda \circ \Psi$ đơn ánh, và khi đó $\Psi$ đơn ánh. Ảnh của nó là một nhóm con đẳng cấu với $\mathbb{Z}^3$, với ba lớp làm cơ sở.
:::

::: solution exr:hhgp-moore-loops
1. Tọa độ thứ hai của $*$ là $r + s$, và nó liên tục. Với tọa độ thứ nhất, xét $E((\gamma, r), (\delta, s), t) = \varepsilon(t)$ trên $\Omega' X \times \Omega' X \times [0, \infty)$. Trên tập đóng $t \le r$ nó là $\gamma(t)$, và trên tập đóng $t \ge r$ nó là $\delta(t - r)$. Tại $t = r$ cả hai đều cho $x_0$. Không gian $[0, \infty)$ là Hausdorff compact địa phương, nên phép lấy giá trị liên tục theo @thm:fsp-evaluation, và cả hai mảnh đều liên tục. Theo @thm:tmap-pasting, $E$ liên tục. Theo phần 1 của @thm:fsp-exponential-law, $((\gamma, r), (\delta, s)) \mapsto \varepsilon$ liên tục. Ngoài ra $\varepsilon(0) = x_0$, và $\varepsilon(t) = x_0$ với $t \ge r + s$. Cả hai cách đặt ngoặc của $(\gamma, r) * (\delta, s) * (\varepsilon', u)$ đều cho độ dài $r + s + u$ và đường $\gamma(t)$ với $t \le r$, $\delta(t - r)$ với $r \le t \le r + s$ và $\varepsilon'(t - r - s)$ với $t \ge r + s$. Vậy $*$ có tính kết hợp. Tích $(c, 0) * (\delta, s)$ bằng $(\delta, s)$. Tích $(\gamma, r) * (c, 0)$ là $\gamma(t)$ với $t \le r$ và $x_0 = \gamma(t)$ với $t \ge r$, nên nó bằng $(\gamma, r)$.
2. Cho $i(\gamma) = (\tilde{\gamma}, 1)$ với $\tilde{\gamma}(t) = \gamma(\min(t, 1))$, và cho $j(\gamma, r)(t) = \gamma(r t)$ với $t \in I$. Cả hai đều liên tục nhờ phép lấy giá trị và phần 1 của @thm:fsp-exponential-law, như trong phần 1. Ta có $j \circ i = \mathrm{id}$. Với ánh xạ hợp còn lại, cho $\rho_u = (1 - u) r + u$ với $u \in I$. Cho $a(r, u, t) = \min(r t / \rho_u, r)$ nếu $\rho_u > 0$, và $a = 0$ nếu $\rho_u = 0$. Hàm $a$ liên tục tại nơi $\rho_u > 0$. Ngoài ra $\rho_u = 0$ chỉ xảy ra khi $r = u = 0$, và $0 \le a \le r$, nên $a$ cũng liên tục tại đó. Đặt $H_u(\gamma, r) = (\gamma \circ a(r, u, \cdot), \rho_u)$. Nó nằm trong $\Omega' X$: $a = 0$ tại $t = 0$, và $a = r$ với $t \ge \rho_u$, mà $\gamma(r) = x_0$. Nó liên tục nhờ phép lấy giá trị và luật mũ. Tại $u = 0$, đường là $\gamma(\min(t, r)) = \gamma(t)$, nên $H_0 = \mathrm{id}$. Tại $u = 1$, nó là $(\gamma(r \min(t, 1)), 1) = i(j(\gamma, r))$. Vậy $i \circ j \simeq \mathrm{id}$, và $i$ là một tương đương đồng luân.
:::

::: solution exr:hhgp-whitehead-odd
1. Trong mỗi trường hợp, phép nhân liên tục, và điểm gốc $s_0 = e_1$ là số $1$, một phần tử đơn vị hai phía. Vậy $\mu(x, s_0) = x = \mu(s_0, x)$, và các đồng luân hằng chỉ ra rằng ta có các H-không gian. Còn phải thấy rằng mặt cầu đóng đối với phép nhân. Với $S^1$, đây là $|z w| = |z| |w|$ với các số phức. Với $S^3$, với các quaternion đơn vị, $|q r|^2 = q r \overline{q r} = q r \bar{r} \bar{q} = |q|^2 |r|^2$. Với $S^7$, octonion $(1, 0)$ là $e_1$, và công thức cho $(1, 0)(b_1, b_2) = (b_1, b_2)$ và $(a_1, a_2)(1, 0) = (a_1, a_2)$. Phép nhân là một đa thức theo các tọa độ, nên nó liên tục, và $|z w| = |z| |w|$ theo [@hatcher2002, Example 4.47].
2. Theo @exr:hhgp-whitehead-h-space với $\alpha = \beta = \iota_n$.
3. Giả sử rằng $(S^n, x_0, \mu)$ là một H-không gian với $n \ge 2$ chẵn. Chọn một phép quay $A$ với $A s_0 = x_0$, và đặt $\mu'(x, y) = A^{-1} \mu(A x, A y)$. Khi đó $(S^n, s_0, \mu')$ là một H-không gian. Theo @exr:hhgp-whitehead-h-space, $[\iota_n, \iota_n] = 0$, nên $H([\iota_n, \iota_n]) = H(0) = 0$. Điều này mâu thuẫn với @prop:hhgp-whitehead-hopf, mệnh đề cho giá trị $\pm 2$.
:::

::: solution exr:hhgp-wedge-orbits
1. Theo @exr:hhgp-wedge-action, đẳng cấu $D (p_*)^{-1}$ biến tác động của $\gamma^k$ thành phép nhân với $t^k$. Vậy các quỹ đạo là $\{ 0 \}$ và các tập $\{ t^k P : k \in \mathbb{Z} \}$ với $P \ne 0$.
2. Mỗi $P \ne 0$ bằng $t^m q$ với đúng một $m \in \mathbb{Z}$ và một $q \in \mathbb{Z}[t]$ với $q(0) \ne 0$: $m$ là lũy thừa thấp nhất của $t$ trong $P$. Vậy mỗi quỹ đạo khác $\{ 0 \}$ chứa đúng một $q$ như vậy. Mặt cầu $S^n$ là một phức CW với ô $0$ chiều $s_0$, và $X$ liên thông đường. Theo các phần 2 và 3 của @prop:hhgp-free-classes, có một song ánh giữa $[S^n, X]$ và các quỹ đạo của $\pi_1(X)$ trên $\pi_n(X)$. Vậy có một song ánh giữa $[S^n, X]$ và hợp của $\{ 0 \}$ với tập các đa thức $q$ này.
:::
