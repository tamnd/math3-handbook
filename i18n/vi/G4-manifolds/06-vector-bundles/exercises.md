---
title: Bài tập
source: content/G4-manifolds/06-vector-bundles/exercises.md
source_hash: "79ab74f9"
translator: agent
reviewed_by: ""
---

::: exercise exr:vbd-ts1-angle {level=1}
Cho $\partial_\theta$ là trường $(-y, x)$ trên $S^1$. Chứng minh rằng $TS^1 \to S^1 \times \mathbb{R}$, $(p, c\,\partial_\theta|_p) \mapsto (p, c)$, là một đẳng cấu giữa các phân thớ vectơ. Viết ánh xạ ngược của nó dưới dạng một ánh xạ vào $S^1 \times \mathbb{R}^2$, với $TS^1 \subseteq S^1 \times \mathbb{R}^2$.
:::

::: exercise exr:vbd-mobius-not-cylinder {level=1}
Bỏ lát cắt không khỏi mặt trụ $E_0$ và khỏi dải Möbius $E_1$.

1. Chứng minh rằng phần còn lại của $E_0$ có hai thành phần liên thông, gồm các điểm có $v > 0$ và các điểm có $v < 0$.
2. Chứng minh rằng phần còn lại của $E_1$ liên thông: nối $[t, 1]$ với $[t, -1]$ bằng một đường đi tránh lát cắt không.
3. Suy ra một lần nữa rằng $E_0$ và $E_1$ không đẳng cấu.
:::

::: exercise exr:vbd-rank-sum {level=1}
Cho $M$ có số chiều $n$. Cho biết hạng của mỗi phân thớ sau, và số chiều của không gian toàn phần của nó: $TM \oplus T^*M$; $\mathrm{Hom}(TM, TM)$; $TM \otimes TM \otimes T^*M$; $\gamma^1_n$ trên $\mathbb{R}P^n$; $\gamma^2(\mathbb{R}^5)$ trên $\mathrm{Gr}(2, \mathbb{R}^5)$; phân thớ pháp của một mặt trong $\mathbb{R}^5$.
:::

::: exercise exr:vbd-frames {level=2}
Trên $M = \mathbb{R}^2 \setminus \{ \mathbf{0} \}$, đặt $X_1 = (x\,\partial/\partial x + y\,\partial/\partial y)/r$ và $X_2 = -y\,\partial/\partial x + x\,\partial/\partial y$, với $r = \sqrt{x^2 + y^2}$.

1. Chứng minh rằng $X_1, X_2$ là một khung toàn cục của $TM$.
2. Cho $\Phi$ là tầm thường hóa của @thm:vbd-frame-trivial ứng với khung này, và $\Psi$ là tầm thường hóa ứng với khung $\partial/\partial x, \partial/\partial y$. Tìm ma trận $g(p)$ với $\Psi \circ \Phi^{-1}(p, \mathbf{c}) = (p, g(p)\mathbf{c})$, và định thức của nó.
3. Số vòng quấn của vòng $\theta \mapsto g(\cos\theta, \sin\theta)$ là bao nhiêu?
:::

::: exercise exr:vbd-tt2 {level=2}
Cho $T^2$ là mặt xuyến tròn xoay @eq:smf-torus với $0 < b < a$.

1. Chứng minh rằng $\mathbf{x}_u$ và $\mathbf{x}_v$, xem như các trường trên $T^2$, xác định tốt và trơn, mặc dù các góc $u$ và $v$ chỉ được xác định sai khác một bội của $2\pi$.
2. Chứng minh rằng chúng là một cơ sở của mỗi mặt phẳng tiếp xúc, nên $T^2$ khả song.
3. Chứng minh rằng mặt xuyến $T^n = S^1 \times \dots \times S^1$ khả song.
:::

::: exercise exr:vbd-tm-cocycle {level=2}
Cho $(U_\alpha, \varphi_\alpha)$ là các bản đồ của một tập bản đồ của $M$, và $g_{\alpha\beta}(p)$ là ma trận Jacobi của $\varphi_\alpha \circ \varphi_\beta^{-1}$ tại $\varphi_\beta(p)$, như trong @ex:vbd-tangent-transition.

1. Chứng minh @eq:vbd-cocycle cho các ma trận này bằng quy tắc dây chuyền, không dùng @thm:vbd-cocycle.
2. Chứng minh rằng $h_{\alpha\beta} = (g_{\alpha\beta}^{-1})^{\mathsf T}$ cũng là một đối chu trình.
3. Chứng minh rằng $\det g_{\alpha\beta}$ là một đối chu trình gồm các ma trận $1 \times 1$. Tính nó cho hai bản đồ chiếu nổi của $S^2$, và chứng minh rằng nó âm trên toàn bộ phần giao.
:::

::: exercise exr:vbd-tautological-rp1 {level=2}
Lấy $n = 1$ trong @eq:vbd-tautological-transition.

1. Mô tả hai bản đồ $U_1$ và $U_2$ của $\mathbb{R}P^1$ và chứng minh rằng $U_1 \cap U_2$ có hai thành phần liên thông.
2. Chứng minh rằng $g_{12} = x^1/x^2$ dương trên một thành phần và âm trên thành phần kia.
3. So sánh với @eq:vbd-mobius-cocycle, thông qua vi phôi $h$ của @prop:vbd-tautological-mobius. Thành phần nào tương ứng với $A$ và thành phần nào tương ứng với $B$?
:::

::: exercise exr:vbd-pullback-double {level=2}
Cho $f \colon S^1 \to S^1$ là $f(z) = z^2$. Viết $q = (\cos s, \sin s)$.

1. Chứng minh rằng $\sigma(q) = (q, [2s, 1])$ là một lát cắt xác định tốt của $f^*E_1$, dùng @eq:vbd-mobius-operations.
2. Suy ra $f^*E_1$ tầm thường.
3. Với $f(z) = z^3$, $f^*E_1$ có tầm thường không? Dùng tích dấu của @thm:vbd-line-bundles-circle hoặc một lát cắt.
:::

::: exercise exr:vbd-normal-level-set {level=2}
Cho $F \colon \mathbb{R}^n \to \mathbb{R}^{n - m}$ trơn với giá trị chính quy $c$, và $M = F^{-1}(c)$.

1. Chứng minh rằng các gradient $\nabla F^1, \dots, \nabla F^{n - m}$ là một khung toàn cục của $NM$, nên $NM$ tầm thường.
2. Cho biết khung này với $S^{n-1} \subseteq \mathbb{R}^n$, và với mặt xuyến $(\sqrt{x^2 + y^2} - 2)^2 + z^2 = 1$.
3. Cho $\mathbf{N}(t)$ là vectơ pháp tuyến đơn vị $\mathbf{x}_t \times \mathbf{x}_s / \lvert \mathbf{x}_t \times \mathbf{x}_s \rvert$ của mặt Möbius @eq:vbd-mobius-surface tại $(t, 0)$. Chứng minh rằng $\mathbf{N}(t + 2\pi) = -\mathbf{N}(t)$, và suy ra mặt này không phải là một tập mức chính quy của một hàm $\mathbb{R}^3 \to \mathbb{R}$.
:::

::: exercise exr:vbd-tsn-sum {level=2}
Chứng minh rằng $TS^n \oplus \varepsilon^1 \to S^n \times \mathbb{R}^{n+1}$, $(p, v, c) \mapsto (p, v + cp)$, là một đẳng cấu. Suy ra $TS^n \oplus NS^n$ tầm thường, và $TS^n$ tầm thường ổn định với mỗi $n$. Với những $n$ nào thì bạn biết rằng bản thân $TS^n$ tầm thường?
:::

::: exercise exr:vbd-ts3-quaternion {level=3}
Cho $Y_1(q) = qi$, $Y_2(q) = qj$, $Y_3(q) = qk$ trên $S^3$, với phép nhân bên phải.

1. Viết $Y_1, Y_2, Y_3$ theo tọa độ, và chứng minh rằng chúng là một khung toàn cục của $TS^3$.
2. Chứng minh rằng $Y_m(q) = \sum_l A_{lm}(q) X_l(q)$, trong đó $X_l$ là các trường của @eq:vbd-s3-frame và $A(q)$ là ma trận của ánh xạ $v \mapsto qv\bar{q}$ trên các quaternion thuần ảo, trong cơ sở $i, j, k$.
3. Tính $A(q)$ với $q = \cos\alpha + i\sin\alpha$, và chứng minh rằng nó là một phép quay. Quay quanh trục nào, và một góc bao nhiêu?
:::

::: exercise exr:vbd-tube-curve {level=3}
Cho $\mathbf{c} \colon \mathbb{R} \to \mathbb{R}^3$ là một đường cong trơn có tốc độ đơn vị và chu kỳ $L$, với ảnh $C$ là một đường tròn nhúng. Đặt $T = \mathbf{c}'$.

1. Cho $U$ là nghiệm của $U' = -(U \cdot T')\,T$ với $U(0) \perp T(0)$ và $\lvert U(0) \rvert = 1$. Chứng minh rằng $U(t) \perp T(t)$ và $\lvert U(t) \rvert = 1$ với mọi $t$, và rằng $W = T \times U$ thỏa mãn $W' = -(W \cdot T')\,T$.
2. Chứng minh rằng $U(L) = \cos\alpha \, U(0) + \sin\alpha \, W(0)$ với một góc $\alpha$ nào đó.
3. Đặt $V(t) = \cos(\alpha t/L)\,U(t) - \sin(\alpha t/L)\,W(t)$. Chứng minh rằng $V(L) = V(0)$, và suy ra $V$ và $T \times V$ cho một khung toàn cục của $NC$.
4. Từ @thm:vbd-tubular, suy ra một ống mỏng quanh $C$ vi phôi với $S^1 \times D^2$.
:::

::: exercise exr:vbd-line-bundles {level=3}
1. Cho $L$ là một phân thớ đường trên một đa tạp $M$ với các tầm thường hóa địa phương có mọi hàm chuyển đều dương. Chứng minh rằng $L$ tầm thường, bằng một phân hoạch đơn vị như trong chứng minh của @thm:vbd-line-bundles-circle.
2. Suy ra $L \otimes L$ tầm thường với mỗi phân thớ đường $L$ trên mỗi đa tạp.
3. Chứng minh rằng $s_1[t] = [t, (\cos\tfrac{t}{2}, \sin\tfrac{t}{2})]$ và $s_2[t] = [t, (-\sin\tfrac{t}{2}, \cos\tfrac{t}{2})]$ là các lát cắt xác định tốt của $E_1 \oplus E_1$, trong đó $[t, (v, w)] = [t + 2\pi, (-v, -w)]$. Suy ra $E_1 \oplus E_1$ tầm thường, mặc dù $E_1$ thì không.
:::

::: exercise exr:vbd-clutching-ts2 {level=3}
Thay bản đồ $\varphi_S$ của $S^2$ bằng $\bar\varphi_S = \rho \circ \varphi_S$, trong đó $\rho(u^1, u^2) = (u^1, -u^2)$.

1. Chứng minh rằng hàm dán của $TS^2$ ứng với các bản đồ $\varphi_N$ và $\bar\varphi_S$ là $\rho \, c_{TS^2}(\theta)$, và đây là phép quay một góc $\pi - 2\theta$.
2. Suy ra số vòng quấn của nó là $-2$, với định thức $1$.
3. Giải thích sự đổi dấu. Chứng minh rằng $w(BA) = -w(A)$ và $w(AB) = w(A)$ với một phép phản xạ hằng $B$.
4. Trong ký hiệu phức, $\bar\varphi_S \circ \varphi_N^{-1}(u) = 1/u$. Hãy xem hàm dán như phép nhân với đạo hàm phức của $1/u$ trên đường tròn $\lvert u \rvert = 1$.
:::

::: exercise exr:vbd-steenrod {level=4 source=steenrod1951}
Hãy đọc các mục đầu của Phần I trong cuốn *The Topology of Fibre Bundles* của Steenrod [@steenrod1951], về các phân thớ tọa độ, và mục của Phần II về các phân thớ trên mặt cầu. Steenrod viết các phép biến đổi tọa độ $g_{ji}$ như thế nào, và ông đòi hỏi chúng thỏa mãn những điều kiện nào? So sánh chúng với @eq:vbd-cocycle. Ông dựng một phân thớ từ các phép biến đổi tọa độ cho trước như thế nào? Ánh xạ đặc trưng của ông cho một phân thớ trên $S^n$ là gì, và nó liên hệ thế nào với hàm dán của @def:vbd-clutching?
:::

::: exercise exr:vbd-milnorstasheff {level=4 source=milnorstasheff1974}
Hãy đọc Mục 2 và 3 trong cuốn *Characteristic Classes* của Milnor và Stasheff [@milnorstasheff1974]. Hai tác giả đưa ra những ví dụ phân thớ vectơ nào đầu tiên? Họ chứng minh phân thớ đường tự nhiên trên $\mathbb{R}P^n$ không tầm thường như thế nào, và chứng minh đó so với @prop:vbd-tautological-nontrivial ra sao? Họ định nghĩa tổng Whitney thông qua tích Descartes và một phân thớ kéo lùi như thế nào, và vì sao định nghĩa này phù hợp với @def:vbd-whitney-sum?
:::

::: exercise exr:vbd-compute {level=2 compute=true}
Gói `examples/G4/bundle` có `Transition`, `CocycleDefect`, `Mul`, `Winding`, `TS2Clutching` và `Rotation`.

1. Chạy `Winding(TS2Clutching(1), n)` với $n = 3, 4, 5, 8$ và $100$. Giải thích mỗi kết quả từ bước góc thật $4\pi/n$. Vì sao $n = 4$ là một trường hợp ranh giới?
2. Tính số vòng quấn của hàm dán của @exr:vbd-clutching-ts2 bằng `Winding`, dùng `Mul`.
3. Viết vòng $\theta \mapsto R_1(\theta) \, \operatorname{diag}(1, -1) \, R_1(\theta)^{-1}$. `Winding` trả về gì, và vì sao?
:::

::: exercise exr:vbd-lean {level=2 lean=true}
Trong Mathlib, `Bundle.Trivial B F` là phân thớ tích $B \times F$, xem như một phân thớ trên $B$ với thớ $F$. Lớp `VectorBundle ℝ F E` nói rằng một phân thớ `E` có các thớ trong không gian định chuẩn $F$ là một phân thớ vectơ tôpô. Chứng minh rằng phân thớ tích là một phân thớ vectơ.

```lean
example (B F : Type*) [TopologicalSpace B] [NormedAddCommGroup F] [NormedSpace ℝ F] :
    VectorBundle ℝ F (Bundle.Trivial B F) := by
  sorry
```
:::

::: lean exr:vbd-lean
:::
