---
title: "Bài tập"
source: content/G25-incidence-geometry-and-buildings/04-projective-fundamental-theorem/exercises.md
source_hash: "ca8f24a0"
translator: agent
reviewed_by: ""
---

::: exercise exr:fprj-frame-five {level=1}
Trong $\mathbf{P}^2(\mathbb{F}_5)$, cho $A_1 = [1 : 1 : 0]$, $A_2 = [0 : 1 : 1]$, $A_3 = [1 : 0 : 1]$ và $A_4 = [1 : 2 : 2]$.

1. Chứng minh rằng bốn điểm này tạo thành một mục tiêu.
2. Tìm một ma trận $A$ biến $[e_1]$, $[e_2]$, $[e_3]$, $[e_1 + e_2 + e_3]$ thành $A_1$, $A_2$, $A_3$, $A_4$ theo thứ tự này.
3. Có bao nhiêu ma trận làm được điều này?
:::

::: exercise exr:fprj-cubes-nine {level=1}
Cho $\varphi[x_1 : x_2 : x_3] = [x_1^3 : x_2^3 : x_3^3]$ trên $\mathbf{P}^2(\mathbb{F}_9)$.

1. $\varphi$ có được xác định tốt không, và có phải là một phép cộng tuyến không? Nó cố định bao nhiêu điểm?
2. Trả lời cùng các câu hỏi này cho $[x_1 : x_2 : x_3] \mapsto [x_1^2 : x_2^2 : x_3^2]$.
:::

::: exercise exr:fprj-frames-three {level=1}
Đếm trực tiếp các mục tiêu có thứ tự của $\mathbf{P}^2(\mathbb{F}_3)$: chọn bốn điểm lần lượt từng điểm một, và đếm số cách chọn cho mỗi điểm. So sánh số của bạn với bảng của @sec:fprj-groups.
:::

::: exercise exr:fprj-orders {level=1}
1. Tính $|\mathrm{P}\Gamma\mathrm{L}_3(\mathbb{F}_8)|$ và $|\mathrm{P}\Gamma\mathrm{L}_3(\mathbb{F}_9)|$.
2. Với những $q \le 9$ nào thì mỗi phép cộng tuyến của $\mathbf{P}^2(\mathbb{F}_q)$ là một phép biến đổi xạ ảnh?
:::

::: exercise exr:fprj-complex {level=2}
1. Cho $f \colon \mathbb{C}^2 \to \mathbb{C}^2$ là một ánh xạ nửa tuyến tính song ánh không tuyến tính, với $f(e_1) = e_1$ và $f(e_2) = e_2$. Chứng minh rằng $f(x) = \sigma(x)$ với một tự đẳng cấu $\sigma \ne 1$ của $\mathbb{C}$.
2. Chứng minh rằng các tự đẳng cấu liên tục của $\mathbb{C}$ là ánh xạ đồng nhất và phép liên hợp phức.
:::

::: exercise exr:fprj-rationals {level=2}
Chứng minh rằng mỗi phép cộng tuyến của $\mathbf{P}^2(\mathbb{Q})$ là $[x] \mapsto [Ax]$ với một ma trận $A \in \mathrm{GL}_3(\mathbb{Q})$, và hai ma trận cho cùng một phép cộng tuyến khi và chỉ khi ma trận này là một bội của ma trận kia.
:::

::: exercise exr:fprj-central-linear {level=2}
Giả sử $\dim V \ge 3$, và cho $\varphi$ là một phép cộng tuyến của $\mathbf{P}(V)$ cố định mỗi điểm của một siêu phẳng $H$, như trong @def:vebl-central. Chứng minh rằng $\varphi = \mathbf{P}(g)$ với một song ánh tuyến tính $g$, kể cả khi $D$ không giao hoán.
:::

::: exercise exr:fprj-affine-two {level=2}
1. Chứng minh rằng mỗi song ánh của $\mathbb{F}_2^2$ là một ánh xạ afin.
2. Chứng minh rằng mỗi song ánh của $\mathbb{F}_2^3$ biến các đường thẳng lên các đường thẳng, và một song ánh đổi chỗ hai điểm và cố định sáu điểm còn lại không phải là một ánh xạ afin. Có bao nhiêu song ánh của $\mathbb{F}_2^3$ là ánh xạ afin?
:::

::: exercise exr:fprj-harmonic-small {level=2}
Với $q = 3$ và $q = 5$, có bao nhiêu song ánh của $\mathbf{P}^1(\mathbb{F}_q)$ biến các hàng điểm điều hòa thành các hàng điểm điều hòa? Hãy nêu lý do mà không dùng máy tính, và so sánh với số tất cả các song ánh.
:::

::: exercise exr:fprj-symplectic {level=2}
Trên một trường $F$, cho $B(x, y) = x_1y_2 - x_2y_1 + x_3y_4 - x_4y_3$ trên $F^4$, và cho $\pi$ là phép đối cực của nó trên $\mathbf{P}^3(F)$.

1. Chứng minh rằng mỗi điểm $P$ nằm trên mặt phẳng đối cực $\pi(P)$ của nó.
2. Chứng minh rằng $\pi(L) = L$ với mỗi đường thẳng $L$ thỏa $P \subseteq L \subseteq \pi(P)$. Khi $F = \mathbb{F}_q$, có bao nhiêu đường thẳng như vậy đi qua $P$?
3. Cho $\pi'$ là một phép đối cực bất kỳ của $\mathbf{P}^3(D)$ sao cho mỗi điểm nằm trên mặt phẳng đối cực của nó. Chứng minh rằng $D$ là một trường và $\pi'$ đến từ một dạng thay phiên.
:::

::: exercise exr:fprj-seven {level=2}
Trên $\mathbb{F}_7$, cho $B(x, y) = x^{\mathsf{T}}Gy$ với
$$ G = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$

1. Chứng minh rằng $U \mapsto U^{\perp}$ là một phép đối xạ của $\mathbf{P}^2(\mathbb{F}_7)$.
2. Phép đối xạ này có phải là một phép đối cực không?
3. Có bao nhiêu điểm $P$ nằm trên ảnh $P^{\perp}$ của chính điểm đó?
:::

::: exercise exr:fprj-polarities-two {level=2 compute=true}
Dùng `Polarities` và `SymmetricInvertible` của `examples/G25/collineations`.

1. Đếm các phép đối cực của $\mathbf{P}^2(\mathbb{F}_2)$.
2. Đếm các ma trận $3 \times 3$ đối xứng khả nghịch trên $\mathbb{F}_2$, và dùng @thm:fprj-birkhoff-von-neumann để giải thích vì sao hai số này bằng nhau.
3. Mỗi phép đối cực có bao nhiêu điểm tuyệt đối, và các điểm này nằm như thế nào?
:::

::: exercise exr:fprj-lean-map {level=2 lean=true}
Mathlib viết `Projectivization K V` cho tập các điểm của $\mathbf{P}(V)$, trong đó các vô hướng tác động từ bên trái. Với một ánh xạ tuyến tính đơn ánh `f`, ánh xạ trên các điểm là `Projectivization.map f hf`. Hãy chứng minh trong Lean rằng một song ánh tuyến tính cho một ánh xạ đơn ánh trên các điểm.

```lean
import Mathlib

open Projectivization

theorem map_injective_of_equiv {K V W : Type*} [DivisionRing K]
    [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]
    (f : V ≃ₗ[K] W) :
    Function.Injective (map (f : V →ₗ[K] W) f.injective) := by
  sorry
```

Lấy hai điểm bằng `induction p using ind`, và dùng `map_mk` và `mk_eq_mk_iff`. Một cách ngắn hơn đi qua `Projectivization.map_injective`.
:::

::: exercise exr:fprj-translations {level=3}
Cho $F$ là một trường và $a, b \in F^{\times}$. Cho $t_a$ là ánh xạ $x \mapsto x + a$ của $\mathbf{P}^1(F)$, với $t_a(\infty) = \infty$.

1. Chứng minh rằng $t_a$ và $t_b$ liên hợp trong $\mathrm{PGL}_2(F)$.
2. Chứng minh rằng chúng liên hợp trong ảnh của $\mathrm{SL}_2(F)$ khi và chỉ khi $b/a$ là một bình phương trong $F$.
3. Trên $\mathbb{F}_5$, những $t_b$ nào liên hợp với $t_1$ trong ảnh của $\mathrm{SL}_2(\mathbb{F}_5)$?
:::

::: exercise exr:fprj-quaternion-automorphisms {level=3}
Cho $\mathbb{H}$ là các quaternion.

1. Chứng minh rằng mỗi tự đẳng cấu $\tau$ của $\mathbb{H}$ là ánh xạ đồng nhất trên $\mathbb{R}$, và nó biến $i$ và $j$ thành hai quaternion $u$, $v$ với $u^2 = v^2 = -1$ và $uv = -vu$.
2. Chứng minh rằng $\tau$ là tự đẳng cấu trong.
3. Suy ra rằng mỗi phép cộng tuyến của $\mathbf{P}^2(\mathbb{H})$ thuộc $\mathrm{PGL}_3(\mathbb{H})$, và mô tả các phép cộng tuyến cố định mỗi điểm của mục tiêu chuẩn.
:::

::: exercise exr:fprj-staudt-two {level=3}
1. Chứng minh rằng phát biểu của @thm:fprj-von-staudt sai với $F = F' = \mathbb{F}_8$.
2. Cho $F$ là một trường bất kỳ có đặc số $2$. Với những $F$ nào thì phát biểu này đúng?
:::

::: exercise exr:fprj-polarity-plane {level=3}
1. Cho $\pi$ là một phép đối cực của $\mathbf{P}^2(D)$. Chứng minh rằng $D$ có một phản tự đẳng cấu $\sigma$ với $\sigma^2 = 1$.
2. Tìm một phép đối cực của $\mathbf{P}^2(\mathbb{H})$ không có điểm tuyệt đối.
3. Tìm một phản tự đẳng cấu $\sigma$ của $\mathbb{H}$ với $\sigma^2 = 1$ khác $\alpha \mapsto \bar\alpha$.
:::

## Cùng trao đổi

- Một phép cộng tuyến chỉ bảo toàn các đường thẳng, nhưng nó đi kèm một ánh xạ trên các vô hướng. Ở đâu trong chứng minh của @thm:fprj-fundamental thì các tổng xuất hiện, và ở đâu thì các tích xuất hiện?
- Trên một đường thẳng, von Staudt dùng các hàng điểm điều hòa thay cho các đường thẳng. Bạn sẽ thử cấu trúc nào khác trên một đường thẳng?
- Một phép đối cực là một đối tượng hình học, và một dạng là đại số. Trên $\mathbb{F}_2$, đối tượng nào trong hai đối tượng này dễ đếm hơn?
- *Dạy lại cho người khác.* Vẽ hai điểm $A$, $B$ và một đường thẳng song song với $AB$ trên giấy. Hãy để người nghe tìm trung điểm của $A$ và $B$ chỉ bằng một cây thước, nhờ tứ đỉnh của @fig:fprj-harmonic.
- Dự án: Mở rộng chương trình cho $\mathbf{P}^3(\mathbb{F}_2)$, và đếm các phép đối cực của nó. Phân loại các phép đối cực này theo loại dạng mà @thm:fprj-birkhoff-von-neumann cho.
