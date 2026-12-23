---
title: "Bài tập"
source: content/A9-lie-algebras/09-dynkin-classification/exercises.md
source_hash: "baea1051"
translator: agent
reviewed_by: ""
---


Trừ khi một bài tập nói khác, $\Phi$ là một hệ nghiệm trong không gian euclid $E$ với cơ sở nghiệm $\alpha_1, \dots, \alpha_n$ và ma trận Cartan $C$. Các đỉnh được đánh số như trong @fig:dynk-opening.

::: exercise exr:dynk-b3-c3 {level=1}
Viết ra các ma trận Cartan của $B_3$ và $C_3$ từ các cơ sở nghiệm của @prop:rsys-classical. Kiểm tra rằng mỗi ma trận là chuyển vị của ma trận kia, và giải thích điều này bằng hệ nghiệm đối ngẫu.
:::

::: exercise exr:dynk-det-an {level=1}
Tính định thức của ma trận Cartan của $A_n$ với $n = 1, 2, 3, 4$ bằng các phép biến đổi hàng hoặc các khai triển, mà không dùng phép truy hồi của @prop:dynk-det. So sánh với $n + 1$.
:::

::: exercise exr:dynk-rank-two-dim {level=1}
Chứng tỏ rằng các đại số Lie đơn có hạng $2$ trên $\mathbb{C}$ có các số chiều $8$, $10$ và $14$. Số chiều của đại số nửa đơn có hạng $2$ mà không đơn là bao nhiêu?
:::

::: exercise exr:dynk-delete {level=1}
Với mỗi đỉnh của sơ đồ $E_8$ hãy xóa đỉnh ấy và các cạnh của nó. Viết ra các kiểu của các thành phần còn lại.
:::

::: exercise exr:dynk-connected {level=2}
Cho một chứng minh thứ hai của khẳng định thứ nhất của @prop:dynk-connected mà không dùng @prop:rsys-irreducible-base.

1. Cho sơ đồ liên thông. Chứng tỏ rằng $\alpha_1 + \dots + \alpha_n$ là một nghiệm.
2. Kết luận rằng $\Phi$ bất khả quy.
3. Cho sơ đồ là hợp của hai phần khác rỗng không có cạnh nào giữa chúng. Chứng tỏ rằng $\Phi$ khả quy.
:::

::: exercise exr:dynk-rules {level=2}
Chứng minh lại các quy tắc 3 và 4 của @lem:dynk-admissible-rules bằng phương pháp một vectơ, và tìm một quy tắc cho cả một xích. Cho $U$ là một tập chấp nhận được.

1. Chứng tỏ rằng tổng $x$ của các đỉnh của một chu trình sẽ thỏa mãn $(x, x) \leq 0$. Điều này cho quy tắc 3.
2. Cho $v_1, \dots, v_k$ là một xích gồm các cạnh đơn, và cho $u_1, \dots, u_l$ là các đỉnh ở ngoài được nối với nó, $u_j$ bằng $m_j$ cạnh. Tính $(x, x)$ với $x = 2\sum_i v_i + \sum_j \sqrt{m_j}\,u_j$, và kết luận rằng $m_1 + \dots + m_l \leq 3$.
3. Giải thích vì sao phần 2 chứa quy tắc 4, và nó thay thế quy tắc 5 trong chứng minh của @thm:dynk-diagrams như thế nào.
:::

::: exercise exr:dynk-highest-g2 {level=2}
Chứng tỏ rằng nghiệm cao nhất của $G_2$ là $3\alpha_1 + 2\alpha_2$ với $\alpha_1$ ngắn. Chỉ dùng ma trận Cartan và @prop:dynk-highest. Nghiệm nào cao nhất trong các nghiệm ngắn?
:::

::: exercise exr:dynk-so6 {level=2}
Cho $V = \mathbb{C}^4$, và cho $\mathfrak{sl}_4$ tác động lên [[exterior-power|lũy thừa ngoài]] bậc hai $\Lambda^2V$ (@def:wedge-exterior-power) bằng $x(v \wedge w) = xv \wedge w + v \wedge xw$.

1. Chứng tỏ rằng $\omega \wedge \omega' = B(\omega, \omega')\,e_1 \wedge e_2 \wedge e_3 \wedge e_4$ định nghĩa một dạng song tuyến tính đối xứng $B$ trên $\Lambda^2V$, và $B$ không suy biến.
2. Chứng tỏ rằng $B(x\omega, \omega') + B(\omega, x\omega') = 0$ với mọi $x \in \mathfrak{sl}_4$.
3. Kết luận rằng $\mathfrak{sl}_4 \cong \mathfrak{so}_6$.
:::

::: exercise exr:dynk-serre-sl3 {level=2}
Chứng tỏ rằng $e_1 = E_{12}$, $e_2 = E_{23}$, $f_1 = E_{21}$, $f_2 = E_{32}$ và $h_i = [e_i, f_i]$ thỏa mãn các hệ thức Serre của $A_2$ trong $\mathfrak{sl}_3$, và chúng sinh ra $\mathfrak{sl}_3$.
:::

::: exercise exr:dynk-serre-so5 {level=2}
Cho $e_1, e_2$ là các vectơ nghiệm của $\mathfrak{so}_5$ ứng với các nghiệm đơn $\alpha_1 = \varepsilon_1 - \varepsilon_2$ và $\alpha_2 = \varepsilon_2$ của $B_2$. Hãy xác định bằng các nghiệm và không dùng ma trận xem những phần tử nào sau đây là $0$: $[e_1, [e_1, e_2]]$, $[e_2, [e_2, e_1]]$, $[e_2, [e_2, [e_2, e_1]]]$. Tìm các số $[h_1, e_2]/e_2$ và $[h_2, e_1]/e_1$, và so sánh với @ex:dynk-serre-sp4.
:::

::: exercise exr:dynk-diagrams {level=3}
Chứng minh @thm:dynk-diagrams theo một cách thứ hai, không dùng các góc @eq:dynk-arm-angle. Cho $U$ là một tập chấp nhận được có đồ thị liên thông.

1. Dùng phần 2 của @exr:dynk-rules để chứng tỏ rằng đồ thị là một xích có nhiều nhất một cạnh kép, hoặc một cặp đỉnh với một cạnh ba, hoặc một cây $T_{p,q,r}$.
2. Với mỗi cây trong các cây $T_{3,3,3}$, $T_{4,4,2}$ và $T_{6,3,2}$ tìm một tổ hợp của các đỉnh có các hệ số dương và độ dài $0$.
3. Làm tương tự với xích gồm năm đỉnh có cạnh kép giữa đỉnh thứ ba và đỉnh thứ tư.
4. Kết luận rằng chỉ còn lại các đồ thị của chín kiểu, và tìm các mũi tên.
:::

::: exercise exr:dynk-cartan-determines {level=3}
Chứng minh @thm:dynk-cartan-determines theo một cách thứ hai, bằng các phép phản xạ. Cho $f$ là ánh xạ tuyến tính với $f(\alpha_i) = \alpha'_i$, và cho $s_i$ và $s'_i$ là các phép phản xạ của $\alpha_i$ và $\alpha'_i$. Chứng tỏ $f \circ s_i = s'_i \circ f$, rồi $f(\Phi) = \Phi'$ bằng phần 3 của @prop:rsys-add-simple, và sau đó rằng $f$ giữ nguyên mọi phép ghép cặp.
:::

::: exercise exr:dynk-f4 {level=3}
Cho $\Phi_l$ là tập gồm $24$ vectơ dài trong phần 1 của @prop:dynk-exceptional-roots, và $\Phi_s$ là tập gồm $24$ vectơ ngắn. Cho $T$ là ánh xạ tuyến tính của $\mathbb{R}^4$ với $T(x) = \tfrac12(x_1 + x_2, x_1 - x_2, x_3 + x_4, x_3 - x_4)$.

1. Chứng tỏ rằng $T$ nhân mọi độ dài với $1/\sqrt2$, rằng $T(\Phi_l) = \Phi_s$ và rằng $2T(\Phi_s) = \Phi_l$.
2. Dùng $T$ để chứng tỏ rằng $\Phi_l \cup \Phi_s$ là một hệ nghiệm. Bạn chỉ phải kiểm tra bằng tay các phép phản xạ của các nghiệm dài.
3. Chứng tỏ rằng nó bất khả quy, và tìm kiểu của nó bằng cách đếm.
:::

::: exercise exr:dynk-e8 {level=3}
Trong $\mathbb{R}^9$, cho $E$ là không gian gồm các vectơ có tổng tọa độ $0$, cho $h = \tfrac13(1, \dots, 1)$ và
$$ \Psi = \{\varepsilon_i - \varepsilon_j : i \neq j\} \cup \{\pm(h - \varepsilon_i - \varepsilon_j - \varepsilon_k) : i < j < k\} . $$

1. Chứng tỏ rằng $\Psi$ có $240$ phần tử và là một hệ nghiệm. Mô tả nó như tập mọi vectơ có độ dài $\sqrt2$ trong một tập đóng với phép cộng.
2. Chứng tỏ rằng $\varepsilon_i - \varepsilon_{i+1}$ với $1 \leq i \leq 7$ và $h - \varepsilon_1 - \varepsilon_2 - \varepsilon_3$ tạo thành một cơ sở nghiệm có sơ đồ $E_8$.
3. Kết luận rằng $\Psi$ đẳng cấu với tập gồm $240$ vectơ trong phần 2 của @prop:dynk-exceptional-roots.
:::

::: exercise exr:dynk-octonions {level=4 source=baez2002}
Cho $\mathbb{O}$ là không gian các bộ bốn $(a, b, u, w)$ với $a, b \in \mathbb{C}$ và $u, w \in \mathbb{C}^3$, với phép nhân
$$ (a, b, u, w)(a', b', u', w') = (aa' + u \cdot w', \ bb' + w \cdot u', \ au' + b'u - w \times w', \ a'w + bw' + u \times u') . $$
Đây là các octonion trên $\mathbb{C}$. Cho $p = (1, 0, 0, 0)$ và $m = (0, 1, 0, 0)$, nên $p + m$ là phần tử đơn vị.

1. Với $A \in \mathfrak{sl}_3$ và $x, y \in \mathbb{C}^3$ chứng tỏ rằng các ánh xạ sau là phép suy dẫn: $D_A(a, b, u, w) = (0, 0, Au, -A^\mathsf{T}w)$, $D_x(a, b, u, w) = (-x \cdot w, x \cdot w, (a - b)x, x \times u)$ và $D^y(a, b, u, w) = (-y \cdot u, y \cdot u, y \times w, (a - b)y)$.
2. Chứng tỏ rằng mọi phép suy dẫn của $\mathbb{O}$ là một tổng $D_A + D_x + D^y$. Vậy $\operatorname{Der}(\mathbb{O})$ có số chiều $14$.
3. Chứng tỏ rằng $\operatorname{Der}(\mathbb{O})$ là một đại số đơn thuộc kiểu $G_2$.
:::

::: exercise exr:dynk-gabriel {level=4 source=gabriel1972}
Cho $f \colon V_1 \to V_2$ và $g \colon V_2 \to V_3$ là một biểu diễn của quiver $1 \to 2 \to 3$ trên một trường $k$, với các không gian hữu hạn chiều.

1. Chứng tỏ rằng nó là một tổng trực tiếp của các bản sao của sáu biểu diễn trong @ex:dynk-quiver-a3.
2. Chứng tỏ rằng sáu biểu diễn này không phân tích được và các vectơ số chiều của chúng là các nghiệm dương của $A_3$.
3. Làm tương tự với quiver $1 \to 2 \leftarrow 3$.
:::

::: exercise exr:dynk-compute {level=2 compute=true}
Viết một chương trình liệt kê mọi ma trận liên thông kiểu hữu hạn có hạng nhiều nhất là $4$, với các phần tử $0$, $-1$, $-2$ hoặc $-3$ ngoài đường chéo (@alg:dynk-posdef). Kiểm tra rằng có $1$, $5$, $15$ và $88$ ma trận, và $1$, $3$, $3$ và $5$ sai khác một phép đánh số lại. Với mỗi kiểu so sánh số các ma trận của nó với $n!$ chia cho số các phép đối xứng của sơ đồ.
:::

::: exercise exr:dynk-lean {level=2 lean=true}
Trong Mathlib lớp `RootPairing.EmbeddedG2` nói rằng một phép ghép cặp nghiệm tinh thể học và thu gọn chứa hai nghiệm có phép ghép cặp $-3$. Chứng minh trong Lean rằng một phép ghép cặp nghiệm bất khả quy có tính chất này có mười hai nghiệm. Dùng `RootPairing.EmbeddedG2.card_index_eq_twelve`.

```lean
import Mathlib

example (ι R M N : Type*) [CommRing R] [CharZero R] [IsDomain R] [Finite ι]
    [AddCommGroup M] [Module R M] [AddCommGroup N] [Module R N]
    (P : RootPairing ι R M N) [P.EmbeddedG2] [P.IsIrreducible] :
    Nat.card ι = 12 := by
  sorry
```
:::
