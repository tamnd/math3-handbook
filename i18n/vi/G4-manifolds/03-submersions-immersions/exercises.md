---
title: Bài tập
source: content/G4-manifolds/03-submersions-immersions/exercises.md
source_hash: "398b3a63"
translator: agent
reviewed_by: ""
---

::: exercise exr:sie-rank-square {level=1}
Cho $F \colon \mathbb{C} \to \mathbb{C}$, $F(z) = z^2$, xem như một ánh xạ của $\mathbb{R}^2$. Tìm ma trận Jacobi của $F$ tại $z = x + iy$ và hạng của $F$ tại mỗi điểm. Chứng minh rằng $F$ là một vi phôi địa phương trên $\mathbb{C} \setminus \{0\}$, và $0$ là giá trị tới hạn duy nhất của nó. Mỗi tập mức $F^{-1}(w)$ có bao nhiêu điểm?
:::

::: exercise exr:sie-torus-critical {level=1}
Cho $h$ là hàm độ cao trên mặt xuyến dựng đứng của @ex:sie-torus-height. Bằng cách giải phương trình $(2 + \cos v)\sin u = c$ trong hình vuông các góc, chứng minh rằng $h^{-1}(0)$ là hợp của hai đường tròn và $h^{-1}(2)$ là một đường tròn. Với những giá trị $c$ nào thì tập mức không phải là một đa tạp con nhúng?
:::

::: exercise exr:sie-sl2 {level=1}
Viết một ma trận $2 \times 2$ dưới dạng $(a, b, c, d) \in \mathbb{R}^4$. Bằng cách tính gradient của $ad - bc$, chứng minh rằng $SL(2, \mathbb{R}) = \{ ad - bc = 1 \}$ là một đa tạp con nhúng đóng của $\mathbb{R}^4$ có số chiều $3$. Tìm không gian tiếp xúc của nó tại $I$ và tại $\begin{pmatrix} 2 & 0 \\ 0 & 1/2 \end{pmatrix}$. $SL(2, \mathbb{R})$ có compact không?
:::

::: exercise exr:sie-curve-immersion {level=1}
Cho $c(t) = (t^3 - t, t^2)$. Trên mỗi khoảng $\mathbb{R}$, $(-1, \infty)$ và $(-1, 1)$, hãy xác định và giải thích $c$ có là một phép dìm, một phép dìm đơn ánh hay một phép nhúng trơn hay không. Làm tương tự với $t \mapsto (t^3, t^2)$ trên $\mathbb{R}$.
:::

::: exercise exr:sie-eight-not-submanifold {level=2}
Chứng minh rằng hình số tám $E$ của @prop:sie-figure-eight không phải là một đa tạp con nhúng của $\mathbb{R}^2$ với bất kỳ số chiều nào. Dùng các đường cong $\beta$ và $\tilde\beta$ của @sec:sie-immersed và @prop:sie-tangent-subspace, như trong chứng minh cho mặt nón ở @sec:sie-level-sets. Chứng minh rằng $E \setminus \{(0, 0)\}$ là một đa tạp con nhúng.
:::

::: exercise exr:sie-tangent-on {level=2}
Cho $A \in O(n)$. Chứng minh rằng $T_A O(n) = \{ AB : B^{\mathsf{T}} = -B \}$ theo hai cách: từ hạt nhân của $dF_A$ trong @prop:sie-orthogonal-group, và từ các đường cong $t \mapsto A\,\gamma(t)$ với $\gamma$ là các đường cong trong $O(n)$ đi qua $I$. Tìm $T_A O(2)$ với phép đối xứng $A = \operatorname{diag}(1, -1)$.
:::

::: exercise exr:sie-graph-saddle {level=2}
Cho $S = \{ (x, y, z) : z = xy \}$. Hãy cho một bản đồ lát cắt của $S$ phủ toàn bộ $S$. Chứng minh thêm rằng $S$ là một tập mức chính quy của $F(x, y, z) = z - xy$. Tìm $T_pS$ tại $p = (1, 2, 2)$ theo cả hai cách, bằng @prop:sie-tangent-subspace và bằng @eq:sie-kernel, và kiểm tra rằng hai kết quả trùng nhau.
:::

::: exercise exr:sie-cone {level=2}
Cho $C = \{ x^2 + y^2 = z^2 \}$ và $C_+ = C \cap \{ z \ge 0 \}$.

1. Chứng minh rằng $C \setminus \{\mathbf{0}\}$ là một đa tạp con nhúng của $\mathbb{R}^3$ có số chiều $2$.
2. Chứng minh rằng phép chiếu $(x, y, z) \mapsto (x, y)$ là một đồng phôi từ $C_+$ lên $\mathbb{R}^2$, nên $C_+$ là một đa tạp tôpô.
3. Chứng minh rằng $C_+$ không phải là một đa tạp con nhúng. Giả sử nó là một đa tạp con nhúng, lấy mặt phẳng tiếp xúc $P$ của nó tại $\mathbf{0}$, và chiếu $C_+$ xuống một mặt phẳng tọa độ mà trên đó phép chiếu của $P$ là đơn ánh.
:::

::: exercise exr:sie-hopf-fibre {level=2}
Chứng minh rằng $H(1/\sqrt{2}, 1/\sqrt{2}) = (1, 0, 0)$. Tìm thớ của ánh xạ Hopf trên $(1, 0, 0)$, và ảnh của nó qua phép chiếu nổi $(x_1, x_2, x_3, x_4) \mapsto (x_1, x_2, x_3)/(1 - x_4)$. Chứng minh rằng ảnh này nằm trong mặt phẳng $x_1 = x_3$ và không cắt trục $x_3$ tại điểm nào.
:::

::: exercise exr:sie-rank-normal-form {level=3}
Cho $F(x, y) = \big( x + y, (x + y)^2 \big)$ trên $\mathbb{R}^2$. Chứng minh rằng $F$ có hạng không đổi bằng $1$. Theo chứng minh của @thm:sie-rank-theorem, hãy tìm các bản đồ tường minh $\varphi$ và $\psi$ của $\mathbb{R}^2$, mỗi bản đồ xác định trên toàn bộ $\mathbb{R}^2$, sao cho $\psi \circ F \circ \varphi^{-1}(u, v) = (u, 0)$. Mô tả ảnh của $F$ và các tập mức của nó.
:::

::: exercise exr:sie-level-set-chart {level=3}
Cho $f(x, y, z) = x^2 + y^2 + z^2$. Chứng minh rằng $\varphi(x, y, z) = (x, y, f(x, y, z) - 1)$ là một vi phôi từ nửa không gian $\{ z > 0 \}$ lên một tập mở của $\mathbb{R}^3$, và sau khi sắp xếp lại các tọa độ, nó là một bản đồ lát cắt của $S^2$. Tìm $\varphi^{-1}$. Nó cho bản đồ nào của $S^2$, và bản đồ đó so với bản đồ đồ thị của @prop:sie-graph thế nào?
:::

::: exercise exr:sie-dense-not-embedded {level=3}
Cho $L = \gamma(\mathbb{R})$ là đường thẳng trù mật của @prop:sie-dense-line. Chứng minh rằng $L$ không phải là một đa tạp con nhúng của $T^2$ với bất kỳ số chiều nào. Trước hết, chứng minh rằng một đa tạp con nhúng là đóng địa phương: mỗi điểm có một lân cận $U$ mà trong đó $U \cap S$ đóng trong $U$. Sau đó chứng minh rằng một tập trù mật và đóng địa phương là tập mở, và $T^2 \setminus L$ trù mật.
:::

::: exercise exr:sie-hopf-cpn {level=3}
Không gian xạ ảnh phức $\mathbb{C}P^n$ là tập các đường thẳng phức qua $0$ trong $\mathbb{C}^{n+1}$, với các bản đồ $[z] \mapsto (z_0/z_j, \dots, \widehat{z_j/z_j}, \dots, z_n/z_j)$ trên $\{ z_j \ne 0 \}$, giống như $\mathbb{R}P^n$ trong Chương 1. Chứng minh rằng $\pi \colon S^{2n+1} \to \mathbb{C}P^n$, $\pi(z) = [z]$, là một phép ngập toàn ánh có các thớ là các đường tròn $\{ \lambda z : |\lambda| = 1 \}$. Với $n = 1$, hãy liên hệ $\pi$ với ánh xạ Hopf qua @eq:sie-hopf-chart.
:::

::: exercise exr:sie-compact-no-submersion {level=3}
Cho $M$ compact, khác rỗng và $N$ liên thông, với $\dim M = \dim N$, và cho $F \colon M \to N$ là một phép dìm. Chứng minh rằng $F$ là toàn ánh, $N$ compact, và mỗi thớ $F^{-1}(q)$ là hữu hạn. Suy ra không có phép dìm nào từ $S^2$ vào $\mathbb{R}^2$, và không có phép dìm nào từ $T^2$ vào $S^1 \times \mathbb{R}$.
:::

::: exercise exr:sie-hopf {level=4 source=hopf1931}
Hopf đã chứng minh rằng hai thớ bất kỳ của $H$ móc vào nhau. Làm việc trong hình chiếu nổi của @fig:sie-hopf. Cho $D$ là đĩa đơn vị mở của mặt phẳng $x_3 = 0$, có biên là thớ trên $N$.

1. Chứng minh rằng thớ trên cực nam cắt $D$ đúng một lần, tại gốc tọa độ.
2. Cho $q$ khác $N$ và khác cực nam, và cho $\varphi_N(q) = a$. Thớ trên $q$ là $t \mapsto e^{it}(a, 1)/\sqrt{1 + |a|^2}$. Chứng minh rằng nó cắt mặt phẳng $x_3 = 0$ tại $t = \pm\pi/2$, và đúng một trong hai điểm này nằm trong $D$.
3. Số móc nối của hai đường tròn rời nhau trong $\mathbb{R}^3$ đếm có dấu các điểm mà một đường cắt qua một mặt có biên là đường kia. Chứng minh rằng giao điểm ở phần 2 là giao hoành, và suy ra thớ trên $q$ và thớ trên $N$ có số móc nối $\pm 1$.
:::

::: exercise exr:sie-whitney {level=4 source=whitney1944b}
Cái ô Whitney là ánh xạ $W(x, y) = (x^2, xy, y)$ từ $\mathbb{R}^2$ vào $\mathbb{R}^3$.

1. Chứng minh rằng $W$ là một phép dìm tại mọi điểm trừ gốc tọa độ.
2. Chứng minh rằng ảnh của $W$ là tập $\{ (X, Y, Z) : Y^2 = XZ^2, X \ge 0 \}$.
3. Chứng minh rằng $W(p) = W(p')$ với $p \ne p'$ chỉ xảy ra khi $p = (x, 0)$ và $p' = (-x, 0)$, nên ảnh tự cắt dọc theo nửa trục $X > 0$.
4. Whitney đã chứng minh rằng một ánh xạ từ một mặt vào $\mathbb{R}^3$ có thể thay đổi một lượng nhỏ sao cho, gần mỗi điểm mà nó không phải là phép dìm, nó có dạng này trong các bản đồ thích hợp. Vì sao không có thay đổi nhỏ nào xóa được một điểm như vậy? Hãy xét số điểm kép gần nó.
:::

::: exercise exr:sie-compute {level=2 compute=true}
Dùng gói `examples/G4/rank`.

1. Dùng `RankAt` cho tham số hóa $X$ của @eq:sie-upright-torus tại $1000$ điểm ngẫu nhiên của hình vuông các góc, với $h = 10^{-5}$ và $\tau = 10^{-6}$. Chứng minh bằng tay rằng các giá trị kỳ dị của $dX$ là $2 + \cos v$ và $1$, và so sánh với `SingularValues`.
2. Chạy `Critical` trên `TorusHeight` với các lưới có $n = 20$, $50$ và $200$ điểm trên mỗi cạnh. Danh sách các điểm tới hạn có phụ thuộc vào $n$ không?
3. Thêm số hạng $0.3\cos u$ vào hàm độ cao, $\hat{h}(u, v) = (2 + \cos v)\sin u + 0.3\cos u$. `Critical` tìm được bao nhiêu điểm tới hạn, và các giá trị tới hạn là gì?
:::

::: exercise exr:sie-lean {level=2 lean=true}
Mathlib chứng minh rằng mặt cầu đơn vị của một không gian tích trong thực $E$ có số chiều $n + 1$ là một đa tạp trơn có số chiều $n$, với các bản đồ chiếu nổi. Chứng minh rằng phép bao hàm của mặt cầu vào $E$ là trơn.

```lean
open Metric Module in
open scoped Manifold ContDiff in
example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {n : ℕ}
    [Fact (finrank ℝ E = n + 1)] :
    ContMDiff (𝓡 n) 𝓘(ℝ, E) ∞ ((↑) : sphere (0 : E) 1 → E) := by
  sorry
```
:::

::: lean exr:sie-lean
:::
