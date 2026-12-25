---
title: Bài tập
source: content/G4-manifolds/12-lie-groups/exercises.md
source_hash: "72604282"
translator: agent
reviewed_by: ""
---

::: exercise exr:lgp-so4-dimension {level=1}
Viết ra một cơ sở của $\mathfrak{so}(4)$, không gian các ma trận phản đối xứng cỡ $4 \times 4$, và kết luận rằng $\dim SO(4) = 6$. Tìm số chiều của $U(2)$ và của $SL(2, \mathbb{C})$ như các nhóm Lie thực. Nhóm nào trong ba nhóm này là compact?
:::

::: exercise exr:lgp-so3-commutator {level=1}
Cho $\mathbf{a} = (1, 2, 0)$ và $\mathbf{b} = (0, 1, -1)$. Tính $\hat{\mathbf{a}}\hat{\mathbf{b}} - \hat{\mathbf{b}}\hat{\mathbf{a}}$ như một tích ma trận, và kiểm tra rằng nó bằng $\widehat{\mathbf{a} \times \mathbf{b}}$.
:::

::: exercise exr:lgp-rotation-exp {level=1}
Tính $e^{tJ_2}$ với $J_2 = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ từ chuỗi, dùng $J_2^2 = -I$. Chứng minh rằng $t \mapsto e^{tJ_2}$ là một nhóm con một tham số của $SO(2)$ với hạt nhân $2\pi\mathbb{Z}$.
:::

::: exercise exr:lgp-gl-bracket {level=2}
Trên $\mathrm{GL}_2(\mathbb{R})$ dùng bốn phần tử của ma trận làm tọa độ. Với $A = E_{12}$ và $B = E_{21}$, viết các trường $A^L(g) = gA$ và $B^L(g) = gB$ trong tọa độ, tính $[A^L, B^L]$ bằng @prop:vff-bracket-coordinates, và kiểm tra rằng nó bằng $(AB - BA)^L$. Sau đó làm tương tự với các trường bất biến phải $A^R(g) = Ag$ và $B^R(g) = Bg$, và tìm dấu.
:::

::: exercise exr:lgp-log-rotation {level=2}
Cho $R \in SO(3)$ với $\operatorname{tr} R \ne -1$, và $R \ne I$.

1. Chứng minh rằng $R = R(\mathbf{n}, \theta)$ với $0 < \theta < \pi$, trong đó $\cos\theta = \frac{1}{2}(\operatorname{tr} R - 1)$ và $\hat{\mathbf{n}} = (R - R^{\mathsf{T}})/(2\sin\theta)$. Dùng @eq:lgp-rodrigues.
2. Tìm $\theta$ và $\mathbf{n}$ cho ma trận hoán vị vòng các trục, $e_1 \mapsto e_2 \mapsto e_3 \mapsto e_1$.
:::

::: exercise exr:lgp-det-diagonal {level=2}
Chứng minh @eq:lgp-det-exp mà không dùng @thm:lgp-homomorphism cho một ma trận chéo hóa được $A = P D P^{-1}$, với $D$ chéo trên $\mathbb{C}$. Sau đó mở rộng nó cho mọi $A$, dùng việc các ma trận chéo hóa được trù mật trong $M(n, \mathbb{C})$ và việc cả hai vế đều liên tục.
:::

::: exercise exr:lgp-unitary-sphere {level=2}
Nhóm $U(n)$ tác động lên mặt cầu đơn vị $S^{2n - 1} \subset \mathbb{C}^n$ bởi $A \cdot z = Az$.

1. Chứng minh rằng tác động này bắc cầu và nhóm con ổn định của $e_n$ là một bản sao của $U(n - 1)$.
2. Kiểm tra $\dim U(n) - \dim U(n - 1) = 2n - 1$.
3. Với $n = 2$, chứng minh rằng $SU(2)$ đã tác động bắc cầu lên $S^3$ với các nhóm con ổn định tầm thường, và so sánh với @eq:lgp-su2.
:::

::: exercise exr:lgp-section {level=3}
Cho $s \colon V_I \to S^3$ là ánh xạ của @eq:lgp-section.

1. Tính $s(A)$ cho phép quay $A = R(e_1, \pi/2)$, và so sánh với @thm:lgp-su2-so3, phần 2.
2. Chứng minh rằng $s$ trơn trên tập mở $V_I$ của $SO(3)$.
3. Chứng minh rằng không có ánh xạ liên tục $S \colon SO(3) \to S^3$ nào thỏa $\rho \circ S = \mathrm{id}$. Dùng vòng lặp $\gamma$ và @lem:lgp-lifting.
:::

::: exercise exr:lgp-right-invariant {level=3}
Trong nhóm afin với @eq:lgp-affine, tìm các trường bất biến phải $v^R(g) = d(R_g)_e v$ với $v_1 = \partial/\partial a$ và $v_2 = \partial/\partial b$ tại $(1, 0)$, trong đó $R_g(h) = hg$. Tính móc Lie của chúng và so sánh với $[E_1, E_2] = E_2$ của @sec:lgp-lie-algebra. Sau đó chứng minh rằng với mọi nhóm Lie, phép nghịch đảo $\iota(g) = g^{-1}$ biến $v^L$ thành $-v^R$, và kết luận rằng $[v^R, w^R] = -[v, w]^R$.
:::

::: exercise exr:lgp-gl2-not-onto {level=3}
1. Chứng minh rằng $-I$ là một hàm mũ trong $\mathrm{GL}_2(\mathbb{R})$, dù nó không là hàm mũ của bất kỳ ma trận thực $2 \times 2$ nào có trị riêng thực.
2. Cho $g = \begin{pmatrix} -1 & 1 \\ 0 & -1 \end{pmatrix}$. Chứng minh rằng nếu $e^X = g$, thì $X$ giao hoán với $g$, và do đó $X = aI + bE$ với $E$ của @eq:lgp-sl2-brackets.
3. Kết luận rằng $g$ không là hàm mũ của bất kỳ ma trận thực nào, dù $\det g = 1$.
:::

::: exercise exr:lgp-so4 {level=3}
Đồng nhất $\mathbb{R}^4$ với $\mathbb{H}$, và với các quaternion đơn vị $p$ và $q$ đặt $F_{(p, q)}(x) = p x \bar{q}$.

1. Chứng minh rằng $(p, q) \mapsto F_{(p, q)}$ là một đồng cấu nhóm Lie $S^3 \times S^3 \to SO(4)$.
2. Tìm hạt nhân của nó.
3. Chứng minh rằng đạo hàm của nó tại $(1, 1)$ là một đẳng cấu $\mathfrak{su}(2) \oplus \mathfrak{su}(2) \to \mathfrak{so}(4)$. Dùng $\dim SO(4) = 6$.
:::

::: exercise exr:lgp-closed-real {level=3}
Cho $H$ là một nhóm con đóng của $(\mathbb{R}, +)$.

1. Chứng minh rằng $\{ x : tx \in H \text{ với mọi } t \}$ là $\{0\}$ hoặc $\mathbb{R}$, như @eq:lgp-closed-algebra gợi ý.
2. Trong trường hợp thứ nhất, chứng minh như trong Bước 2 của chứng minh @thm:lgp-closed-subgroup rằng $H \cap (-\varepsilon, \varepsilon) = \{0\}$ với một $\varepsilon > 0$ nào đó, và kết luận rằng $H = c\mathbb{Z}$ với một $c \ge 0$ nào đó.
3. Suy ra rằng các nhóm con đóng của $S^1$ là $S^1$ và các nhóm cyclic hữu hạn.
:::

::: exercise exr:lgp-lie1888 {level=4 source=lie1888}
Lie nghiên cứu các nhóm biến đổi qua các phần tử sinh vô cùng bé của chúng [@lie1888]. Cho $SL(2, \mathbb{R})$ tác động lên đường thẳng, tại những nơi tác động được xác định, bởi $x \mapsto \frac{ax + b}{cx + d}$.

1. Chứng minh rằng các phần tử sinh của các nhóm con một tham số $e^{tE}$, $e^{tH}$ và $e^{tF}$ là $\partial/\partial x$, $2x \, \partial/\partial x$ và $-x^2 \, \partial/\partial x$.
2. Tính các móc Lie của chúng và so sánh với @eq:lgp-sl2-brackets. Giải thích dấu bằng @sec:lgp-actions.
3. Lie đã chứng minh rằng một đại số Lie hữu hạn chiều gồm các trường trên đường thẳng có số chiều địa phương không quá $3$. Chứng minh rằng $\partial/\partial x$, $x\,\partial/\partial x$, $x^2\,\partial/\partial x$ và $x^3\,\partial/\partial x$ sinh ra một không gian không đóng đối với móc Lie.
:::

::: exercise exr:lgp-vonneumann1929 {level=4 source=vonneumann1929}
Von Neumann đã chứng minh rằng mỗi nhóm ma trận đóng là một nhóm Lie [@vonneumann1929]. Một bước trong phương pháp của ông là: các nhóm một tham số liên tục gồm các ma trận là các hàm mũ.

1. Cho $\gamma \colon \mathbb{R} \to \mathrm{GL}_n(\mathbb{R})$ là một đồng cấu liên tục. Chứng minh rằng $\gamma(t)$ nằm trong miền xác định của $\log$ khi $t$ nhỏ.
2. Chứng minh rằng $\log\gamma(t/2) = \frac{1}{2}\log\gamma(t)$ khi $t$ nhỏ, và sau đó $\log\gamma(rt) = r \log\gamma(t)$ với các số hữu tỉ nhị phân $r \in [0, 1]$.
3. Kết luận rằng $\gamma(t) = e^{tA}$ với một $A$ nào đó, và do đó $\gamma$ trơn.
:::

::: exercise exr:lgp-hamilton1844 {level=4 source=hamilton1844}
Hamilton tìm ra các quaternion vào năm 1843 [@hamilton1844].

1. Chứng minh rằng $q \bar{q} = |q|^2$ và $q^{-1} = \bar{q}/|q|^2$ với $q \ne 0$, nên $\mathbb{H}$ là một đại số chia.
2. Suy ra đẳng thức Euler cho tích của hai tổng bốn bình phương từ $|pq| = |p| \, |q|$.
3. Chứng minh rằng một quaternion $q$ với $q^2 = -1$ là một quaternion đơn vị thuần ảo, và do đó các căn bậc hai của $-1$ lập thành một mặt cầu $S^2$.
:::

::: exercise exr:lgp-rodrigues1840 {level=4 source=rodrigues1840}
Rodrigues tìm ra phép hợp các phép quay theo các nửa góc [@rodrigues1840]. Với $R(\mathbf{n}, \theta)$ trong đó $|\theta| < \pi$, đặt $\mathbf{r} = \tan\frac{\theta}{2} \, \mathbf{n}$.

1. Chứng minh rằng $q = \cos\frac{\theta}{2}(1 + \mathbf{r})$ là một quaternion đơn vị với $\rho(q) = R(\mathbf{n}, \theta)$.
2. Với hai phép quay có các vectơ $\mathbf{r}_1$ và $\mathbf{r}_2$, chứng minh bằng @eq:lgp-pure-product rằng phép hợp $R_2 R_1$ có vectơ
$$ \mathbf{r} = \frac{\mathbf{r}_1 + \mathbf{r}_2 + \mathbf{r}_2 \times \mathbf{r}_1}{1 - \mathbf{r}_1 \cdot \mathbf{r}_2} , $$
khi $\mathbf{r}_1 \cdot \mathbf{r}_2 \ne 1$.
3. Hợp phép quay góc $\pi/2$ quanh $e_1$ rồi phép quay góc đó quanh $e_2$.
:::

::: exercise exr:lgp-compute {level=2 compute=true}
Dùng `Exp`, `Rodrigues`, `RotationOf` và `Det` của gói `examples/G4/liegroup`.

1. Với $\mathbf{w} = (1, 2, 2)$, tính `Exp` của $\hat{\mathbf{w}}$ và so sánh với `Rodrigues`. Sau đó làm tương tự với $t\mathbf{w}$ cho $t = 10, 100, 1000$, và cho biết sai số tăng như thế nào.
2. Với ma trận $\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix} \in \mathfrak{su}(2)$, viết như một ma trận thực cỡ $4 \times 4$, tính `Exp` của $t$ nhân với nó, và tìm $t > 0$ nhỏ nhất cho giá trị $-I$ và số nhỏ nhất như vậy cho giá trị $I$.
3. Kiểm tra $\det e^A = e^{\operatorname{tr} A}$ cho một ma trận ngẫu nhiên cỡ $5 \times 5$ với các phần tử trong $[-2, 2]$, và kiểm tra rằng `RotationOf` cho cùng một ma trận với $q$ và $-q$.
:::

::: exercise exr:lgp-lean {level=2 lean=true}
Trong Mathlib, đường tròn đơn vị `Circle` là một nhóm Lie, một thể hiện của `LieGroup (𝓡 1) ω Circle`, trong đó `ω` đòi hỏi các phép toán giải tích. Chứng minh ba phát biểu dưới đây: chính thể hiện đó, rằng phép nghịch đảo là giải tích, và rằng mỗi phép tịnh tiến trái là giải tích. Dùng `contMDiff_inv` và `ContMDiff.mul`.

```lean
import Mathlib.Geometry.Manifold.Instances.Sphere
open scoped Manifold ContDiff

example : LieGroup (𝓡 1) ω Circle := by
  sorry

example : ContMDiff (𝓡 1) (𝓡 1) ω (fun z : Circle => z⁻¹) := by
  sorry

example (w : Circle) : ContMDiff (𝓡 1) (𝓡 1) ω (fun z : Circle => w * z) := by
  sorry
```
:::

::: lean exr:lgp-lean
:::
