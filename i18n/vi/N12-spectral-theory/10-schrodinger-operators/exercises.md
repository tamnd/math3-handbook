---
title: "Bài tập"
source: content/N12-spectral-theory/10-schrodinger-operators/exercises.md
source_hash: "097e0be0"
translator: agent
reviewed_by: ""
---

::: exercise exr:schr-commutator {level=1}
Cho $Q = x$ và $P = -i \frac{d}{dx}$ trên $\mathcal{S}(\mathbb{R})$. Chứng minh rằng $a = (Q + iP)/\sqrt 2$ và $a^* = (Q - iP)/\sqrt 2$ trùng với @eq:schr-ladder. Suy ra $[a, a^*] = 1$ và $2 a^* a + 1 = P^2 + Q^2$ mà chỉ dùng $[Q, P] = i$, không lấy đạo hàm.
:::

::: exercise exr:schr-phi-two {level=1}
Tính $\varphi_3 = a^* \varphi_2 / \sqrt 3$ từ @ex:schr-first-hermite, và so sánh với @eq:schr-hermite khi $H_3 = 8x^3 - 12x$. Kiểm tra trực tiếp rằng $a \varphi_2 = \sqrt 2 \, \varphi_1$, $H \varphi_2 = 5 \varphi_2$, $\lVert \varphi_2 \rVert = 1$ và $\langle \varphi_0, \varphi_2 \rangle = 0$.
:::

::: exercise exr:schr-planar-degeneracy {level=1}
Tìm bội của trị riêng $2N + 2$ của $-\Delta + |x|^2$ trên $L^2(\mathbb{R}^2)$, và liệt kê các vectơ riêng $\varphi_{k_1}(x_1) \varphi_{k_2}(x_2)$ với $N = 2$.
:::

::: exercise exr:schr-helium-ion {level=1}
Ion heli He$^+$ có một electron và một hạt nhân có điện tích $2$. Dùng @eq:schr-product, chứng minh trực tiếp rằng $e^{-|x|}$ là nghiệm của $-\Delta f - 2f/|x| = -f$ trên $\mathbb{R}^3 \setminus \{0\}$. Sau đó điều chỉnh phép thế trong phép chứng minh @prop:schr-ground-state để chứng minh $-\Delta - 2/|x| \ge -1$, và so sánh với phép đổi tỉ lệ ở cuối @sec:schr-hydrogen.
:::

::: exercise exr:schr-mehler-trace {level=2}
Chứng minh @prop:schr-mehler-trace. Dùng việc $e^{-t \bar H}$ là toán tử dương với các trị riêng $e^{-(2n+1)t}$ (@def:cst-trace-class), và tính $\int K_t(x, x) \, dx$ từ @eq:schr-mehler.
:::

::: exercise exr:schr-oscillator-n {level=2}
Chứng minh @prop:schr-oscillator-n. Chứng minh rằng các $\varphi_k$ lập thành một cơ sở trực chuẩn của $L^2(\mathbb{R}^n)$, rằng bao đóng của $H$ là toán tử $\sum_k (2|k| + n) \langle \varphi_k, \cdot \rangle \varphi_k$ trên miền xác định tự nhiên của nó, và đếm các $k$ có $|k| = N$.
:::

::: exercise exr:schr-heisenberg {level=2}
Với một vectơ đơn vị $f \in \mathcal{S}(\mathbb{R})$, đặt $\langle x^2 \rangle = \lVert x f \rVert^2$ và $\langle p^2 \rangle = \lVert f' \rVert^2$. Chứng minh rằng trong trạng thái $\varphi_n$ cả hai bằng $n + \frac12$, bằng cách viết $x$ và $\frac{d}{dx}$ qua $a$ và $a^*$. Suy ra rằng $\langle x^2 \rangle \langle p^2 \rangle \ge \frac14$ đúng trong mọi $\varphi_n$, với dấu bằng chỉ khi $n = 0$, và so sánh với @thm:uncp-heisenberg.
:::

::: exercise exr:schr-harmonic-dimension {level=2}
Cho một chứng minh thứ hai của $\dim h_\ell = 2\ell + 1$. Viết $p \in P_\ell$ thành $p = \sum_{k=0}^{\ell} x_3^k p_k(x_1, x_2)$ với $p_k$ thuần nhất bậc $\ell - k$ theo hai biến. Chứng minh rằng $\Delta p = 0$ khi và chỉ khi $(k + 2)(k + 1) p_{k+2} = -(\partial_1^2 + \partial_2^2) p_k$ với mọi $k$, nên $p$ được xác định bởi cách chọn tự do $p_0$ và $p_1$.
:::

::: exercise exr:schr-ground-state {level=2}
Cho $\ell \ge 0$ và $\kappa = 1/(2(\ell + 1))$. Với $u \in C_c^\infty(0, \infty)$ thực, viết $u = r^{\ell + 1} e^{-\kappa r} v$, và chứng minh rằng
$$ \int_0^\infty \Big( u'^2 + \Big( \frac{\ell(\ell + 1)}{r^2} - \frac1r \Big) u^2 \Big) \, dr = \int_0^\infty r^{2\ell + 2} e^{-2\kappa r} v'^2 \, dr - \kappa^2 \int_0^\infty u^2 \, dr . $$
Suy ra rằng đáy của $\tau_\ell$ trên các hàm này là $-1/(4(\ell + 1)^2)$, và dùng @prop:schr-radial-reduction để cho một chứng minh thứ hai của cận trong @prop:schr-ground-state với $f$ thuộc không gian sinh bởi các $r^{-1} u(r) Y(\omega)$.
:::

::: exercise exr:schr-laguerre {level=3}
Các đa thức Laguerre là $L_k^{(\alpha)}(s) = \sum_{j=0}^{k} (-1)^j \binom{k + \alpha}{k - j} \frac{s^j}{j!}$, và chúng là nghiệm của $s y'' + (\alpha + 1 - s) y' + k y = 0$.

1. Chứng minh rằng $v_{n\ell}(r)$ là một bội của $L_{n - \ell - 1}^{(2\ell + 1)}(r/n)$.
2. Viết ra $u_{20}$, $u_{21}$, $u_{30}$, $u_{31}$ và $u_{32}$, chuẩn hóa trong $L^2(0, \infty)$, và kiểm tra $\langle u_{20}, u_{30} \rangle = 0$.
3. Tìm các không điểm của $u_{30}$ và $u_{31}$ trong $(0, \infty)$, và so sánh với @fig:schr-hydrogen.
:::

::: exercise exr:schr-mean-values {level=3}
Cho $\ell = n - 1$, nên $u_{n, n-1} = r^n e^{-r/(2n)}$.

1. Tính $\langle r \rangle = n(2n + 1)$ và $\langle 1/r \rangle = 1/(2n^2)$ trong trạng thái này, và so sánh giá trị thứ hai với @cor:schr-no-positive.
2. Tính $\langle r^2 \rangle$ và chứng minh rằng độ phân tán tương đối $\sqrt{\langle r^2 \rangle - \langle r \rangle^2} / \langle r \rangle$ dần tới $0$ khi $n \to \infty$. Theo cơ học cổ điển, trạng thái này giống quỹ đạo nào?
:::

::: exercise exr:schr-oscillator-virial {level=3}
Thế $|x|^2$ không thuộc $L^2 + L^\infty$, nên @thm:schr-virial không áp dụng được cho $H = -\Delta + |x|^2$ trên $L^2(\mathbb{R}^n)$. Cho $A = x \cdot \nabla + \frac n2$ trên $\mathcal{S}(\mathbb{R}^n)$.

1. Chứng minh $[-\Delta, A] = -2\Delta$ và $[|x|^2, A] = -2|x|^2$ trên $\mathcal{S}(\mathbb{R}^n)$.
2. Cho $\psi$ là một vectơ riêng của bao đóng của $H$. Chứng minh rằng $\psi \in \mathcal{S}(\mathbb{R}^n)$ và $\langle \psi, [H, A] \psi \rangle = 0$, và suy ra $\lVert \nabla \psi \rVert^2 = \lVert |x| \psi \rVert^2$: động năng và thế năng bằng nhau trong mọi trạng thái riêng.
3. Suy ra cùng kết quả đó từ hàm $E(s) = s^2 T + s^{-2} \langle \psi, |x|^2 \psi \rangle$ của @fig:schr-virial.
:::

::: exercise exr:schr-planar-oscillator {level=3}
Cho $H = -\Delta + |x|^2$ trên $L^2(\mathbb{R}^2)$, trong tọa độ cực $x = (r \cos\theta, r \sin\theta)$, với $\Delta = \partial_r^2 + \frac1r \partial_r + \frac{1}{r^2} \partial_\theta^2$.

1. Với $m \in \mathbb{Z}$ và $k \ge 0$, chứng minh rằng $f = e^{im\theta} r^{|m|} L_k^{(|m|)}(r^2) e^{-r^2/2}$, với các đa thức Laguerre của @exr:schr-laguerre, thỏa mãn $H f = 2(2k + |m| + 1) f$.
2. Suy ra lại bội $N + 1$ của $2N + 2$ (@exr:schr-planar-degeneracy), và tìm xem những $m$ nào xuất hiện với mỗi $N$.
3. Chứng minh rằng $-i \partial_\theta$, tức là mômen động lượng, giao hoán với $H$ trên $\mathcal{S}(\mathbb{R}^2)$, và rằng các $f$ này là các vectơ riêng chung.
:::

::: exercise exr:schr-explicit-bound {level=3}
1. Cho $V \in L^2(\mathbb{R}^3)$ là hàm thực. Dùng @eq:schr-explicit-bound với $V_2 = 0$ và $\alpha$ tốt nhất để chứng minh $-\Delta + V \ge -4 \lVert V \rVert_2^4/(27\pi^2)$.
2. Cho $V_Z = -Z/|x|$ với $|x| < 1$ và $V_Z = 0$ ở những chỗ khác. Chứng minh rằng phần 1 cho $-\Delta + V_Z \ge -64 Z^4/27$, còn $V_Z \ge -Z/|x|$ và @eq:schr-stability cho $-\Delta + V_Z \ge -Z^2/4$.
3. Với những $Z$ nào thì cận ở phần 1 là cận tốt hơn? Giải thích vì sao nó phải thua khi $Z$ lớn.
:::

::: exercise exr:schr-schrodinger1926a {level=4 source=schrodinger1926a}
Schrödinger [@schrodinger1926a] tìm ra các mức của hiđrô bằng cách giải phương trình xuyên tâm bằng các tích phân Laplace.

1. Cho $\psi$ trơn mà tại đó $\int (|\nabla \psi|^2 - |\psi|^2/|x|) \, dx$ dừng với ràng buộc $\int |\psi|^2 \, dx = 1$, với một nhân tử Lagrange $E$. Chứng minh rằng $\psi$ thỏa mãn $-\Delta \psi - \psi/|x| = E \psi$ ở ngoài $0$. Đây là cách Schrödinger viết phương trình của mình lần đầu tiên.
2. Với $z = 2\kappa r$, chứng minh rằng $v$ của Bước 2 trong phép chứng minh @thm:schr-hydrogen là nghiệm của phương trình Kummer $z w'' + (b - z) w' - a w = 0$ với $b = 2\ell + 2$ và $a = \ell + 1 - 1/(2\kappa)$.
3. Cho $0 < a < b$ và $w(z) = \int_0^1 e^{zt} t^{a-1} (1 - t)^{b - a - 1} \, dt$. Chứng minh rằng $w$ là nghiệm của phương trình Kummer, rằng $w(0) \ne 0$, và rằng $w(z) e^{-z} z^{b - a} \to \Gamma(b - a)$ khi $z \to \infty$.
4. Suy ra rằng với $\kappa > 1/(2\ell + 2)$, nghiệm $u = C u_0$ của phép chứng minh @thm:schr-hydrogen tăng như $e^{\kappa r} r^{-1/(2\kappa)}$, nên không có vectơ riêng nào với $\ell$ này có trị riêng $-\kappa^2$. Trở lại các đơn vị vật lý của Schrödinger và chứng minh rằng các mức là $-m e^4/(2\hbar^2 n^2)$.
:::

::: exercise exr:schr-pauli1926 {level=4 source=pauli1926}
Pauli [@pauli1926] giải hiđrô bằng vectơ Runge-Lenz, trong cơ học ma trận, cùng thời gian với Schrödinger. Cho $L = x \times p$.

1. Trong cơ học cổ điển, với $H = |p|^2 - 1/|x|$ và các phương trình Hamilton $\dot x = 2p$, $\dot p = -x/|x|^3$, chứng minh rằng $A = 2 p \times L - x/|x|$ không đổi dọc theo mọi quỹ đạo, và rằng $|A|^2 = 4 H |L|^2 + 1$.
2. Trong cơ học lượng tử, với $p = -i\nabla$ và $A = p \times L - L \times p - x/|x|$, Pauli tìm ra các hệ thức $[H, A_j] = 0$, $A \cdot L = L \cdot A = 0$, $[L_j, A_k] = i \epsilon_{jkl} A_l$, $[A_j, A_k] = -4i H \epsilon_{jkl} L_l$ và $|A|^2 = 4H(|L|^2 + 1) + 1$. Hãy công nhận chúng. Trên một không gian riêng của $H$ với trị riêng $E < 0$, cho $M = A/(2\sqrt{-E})$, $K = (L + M)/2$ và $N = (L - M)/2$. Chứng minh rằng $K$ và $N$ thỏa mãn các hệ thức giao hoán của mômen động lượng, giao hoán với nhau, và có $|K|^2 = |N|^2$ và $4|K|^2 + 1 = -1/(4E)$.
3. Dùng việc $|K|^2 = j(j + 1)$ với $2j \in \{0, 1, 2, \ldots\}$ trên một không gian bất khả quy có số chiều $2j + 1$ để được $E = -1/(4n^2)$ với $n = 2j + 1$. Giả sử không gian riêng là bất khả quy dưới tác động chung của $K$ và $N$. Chứng minh rằng số chiều của nó là $n^2$, và rằng $L = K + N$ tách nó thành các giá trị $\ell = 0, \ldots, n - 1$, như trong @thm:schr-hydrogen.
:::

::: exercise exr:schr-compute-radial {level=2 compute=true}
Dùng `RadialEigenvalues` của `examples/N12/schrodinger`, tính bốn trị riêng thấp nhất của các toán tử xuyên tâm với $\ell = 0, 1, 2, 3$ trên $(0, 200)$ với bước $0.01$, và so sánh chúng với $-1/(4n^2)$, $n = k + \ell + 1$. Những giá trị nào lệch hơn $10^{-6}$, và vì sao? Cần $R$ lớn bao nhiêu cho mức $n = 7$?
:::

::: exercise exr:schr-lean-hermite {level=2 lean=true}
Hàm `Polynomial.hermite n` của Mathlib là đa thức Hermite $He_n$ của lý thuyết xác suất, với $He_{n+1} = x He_n - He_n'$ (`Polynomial.hermite_succ`). Chứng minh trong Lean với Mathlib rằng `hermite 3 = X ^ 3 - 3 * X` trên $\mathbb{Z}$. Sau đó chứng minh bằng tay rằng $H_n(x) = 2^{n/2} He_n(\sqrt2 \, x)$ với $n = 3$, trong đó $H_3 = 8x^3 - 12x$.
:::

## Cùng trao đổi

- Dao động tử và hiđrô được giải một cách chính xác, và hầu như không có gì khác được giải như vậy. Điều gì làm chúng đặc biệt: cái thang, đối xứng ẩn của @exr:schr-pauli1926, hay một điều khác?
- Phổ của hiđrô có được từ các vạch của một quang phổ kế, rất lâu trước khi có toán tử. Một thí nghiệm thấy được những phần nào của @thm:schr-hydrogen, và không thấy được những phần nào, chẳng hạn bội $n^2$?
- Dự án: sửa `RadialMatrix` để tính các mức của thế bị chắn $-e^{-r/D}/r$ với $D = 10, 20, 50$, và quan sát các mức có $n$ lớn rời khỏi phổ khi $D$ giảm. So sánh với @thm:mmax-coulomb-infinite, định lý này cần sự giảm chậm của $-1/r$.
