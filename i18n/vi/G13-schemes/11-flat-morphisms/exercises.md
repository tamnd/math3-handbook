---
title: "Bài tập"
source: content/G13-schemes/11-flat-morphisms/exercises.md
source_hash: "d00cdc6b"
translator: agent
reviewed_by: ""
---

::: exercise exr:flm-integers {level=1}
Trong các vành $\mathbb{Z}[x]/(2x)$, $\mathbb{Z}[x]/(2x - 1)$ và $\mathbb{Z}[x]/(x^2 - 2)$, những vành nào phẳng trên $\mathbb{Z}$? Những vành nào là phẳng trung thành?
:::

::: exercise exr:flm-two-points {level=1}
Tìm giới hạn phẳng khi $t \to 0$ của hai điểm $0$ và $t$ trên đường thẳng afin trên $k$, và của $n$ điểm $0, t, 2t, \dots, (n - 1)t$ với $k = \mathbb{Q}$.
:::

::: exercise exr:flm-fibre-dimensions {level=1}
Tính số chiều của các thớ trên các điểm đóng của $\mathbb{A}^2$ với các cấu xạ $(x, y) \mapsto (x, xy)$ và $(x, y) \mapsto (x^2, xy)$ từ $\mathbb{A}^2$ đến $\mathbb{A}^2$ trên một trường đóng đại số. Các cấu xạ này có phẳng không?
:::

::: exercise exr:flm-nodal-polynomial {level=1}
Cho $F \in k[w, x, y]$ là một dạng bậc $d \ge 1$ với $F(1, 0, 0) = 0$, và cho $I = (z^2, xz, yz, F) \subseteq k[w, x, y, z]$. Tính đa thức Hilbert của $I$ mà không dùng một họ phẳng: trước hết hãy đếm các bội của $z$. So sánh với @eq:flm-cubic-limit.
:::

::: exercise exr:flm-closed-open {level=2}
1. Cho $i : Z \to X$ là một phép nhúng đóng phẳng và có trình bày hữu hạn. Chứng minh rằng $i(Z)$ là mở trong $X$. So sánh $I$ và $I^2$ cho iđêan của một mảnh afin.
2. Dùng vành $\prod_{n \ge 1}\mathbb{F}_2$ của @exr:flt-not-projective, chứng minh rằng một phép nhúng đóng phẳng không nhất thiết là mở.
:::

::: exercise exr:flm-node {level=2}
Cho $k$ là một trường bất kỳ và $A = k[x, y]/(y^2 - x^2(x + 1))$. Chứng minh rằng $x \mapsto s^2 - 1$, $y \mapsto s^3 - s$ xác định một đồng cấu đơn ánh hữu hạn $A \to k[s]$, và nó không phẳng.
:::

::: exercise exr:flm-three-points {level=2}
Tìm các giới hạn phẳng khi $t \to 0$ trong mặt phẳng afin.

1. Ba điểm $(0, 0)$, $(t, 0)$, $(0, t)$.
2. Ba điểm $(0, 0)$, $(t, t^2)$, $(-t, t^2)$, với $\operatorname{char} k \neq 2$.

Hai giới hạn này có đẳng cấu với nhau như các lược đồ không?
:::

::: exercise exr:flm-generic-fibre {level=2}
Cho $f : X \to S$ là một cấu xạ phẳng kiểu hữu hạn, với $X \neq \varnothing$ và $S$ bất khả quy. Chứng minh rằng $f(X)$ chứa điểm tổng quát của $S$. Ta có cần “kiểu hữu hạn” không? Cho một ví dụ chứng tỏ rằng ta cần “phẳng”.
:::

::: exercise exr:flm-squares {level=2}
Cho $f : \mathbb{A}^2_k \to \mathbb{A}^2_k$, $(x, y) \mapsto (x^2, y^2)$, trên một trường $k$ bất kỳ.

1. Chứng minh rằng $f$ là phẳng, và $k[x, y]$ là tự do hạng $4$ trên $k[x^2, y^2]$.
2. Mô tả thớ trên gốc tọa độ. Cấu xạ $f$ trơn ở đâu? Phân biệt trường hợp $\operatorname{char} k = 2$.
:::

::: exercise exr:flm-degree {level=3}
Cho $f : X \to S$ là hữu hạn và phẳng, và cho $S$ là liên thông và Noether địa phương.

1. Chứng minh rằng $f_\ast\mathcal{O}_X$ là tự do địa phương, và $\deg f = \dim_{\kappa(s)}\Gamma(X_s, \mathcal{O}_{X_s})$ không phụ thuộc vào $s$.
2. Chứng minh rằng $f$ là toàn ánh nếu $X \neq \varnothing$, và $f$ là một đẳng cấu nếu $\deg f = 1$.
:::

::: exercise exr:flm-sequence {level=3}
Cho $A$, $B$, $M$ và $\mathfrak{m}$ như trong @lem:flm-slicing, và $b_1, \dots, b_r \in \mathfrak{n}$. Một dãy là *chính quy* trên một môđun $M'$ nếu $b_{i + 1}$ là đơn ánh trên $M'/(b_1, \dots, b_i)M'$ với $0 \le i < r$.

1. Cho dãy là chính quy trên $M/\mathfrak{m}M$. Chứng minh rằng nó chính quy trên $M$, và $M/(b_1, \dots, b_r)M$ phẳng trên $A$.
2. Ngược lại, cho dãy là chính quy trên $M$, và cho $M/(b_1, \dots, b_i)M$ phẳng trên $A$ với mọi $i$. Chứng minh rằng dãy là chính quy trên $M/\mathfrak{m}M$.
:::

::: exercise exr:flm-quotient {level=3}
Cho $\operatorname{char} k \neq 2$, và cho $R$ là vành của mọi $F \in k[x, y]$ với $F(-x, -y) = F(x, y)$.

1. Chứng minh rằng $R = k[x^2, xy, y^2]$, và $\operatorname{Spec} k[x, y] \to \operatorname{Spec} R$ là hữu hạn và không phẳng.
2. Chứng minh rằng nó phẳng ở bên ngoài một điểm.
:::

::: exercise exr:flm-isomorphism {level=3}
1. Cho $A \to B$ là phẳng trung thành và $q : \operatorname{Spec} B \to \operatorname{Spec} A$. Cho $Z \subseteq \operatorname{Spec} A$ là một tập sao cho $q^{-1}(Z) = V(J)$ là đóng. Chứng minh rằng $Z$ là đóng. Hãy dùng các iđêan nguyên tố tối tiểu trên $I = J \cap A$, và tính đi xuống.
2. Cho $K/k$ là một mở rộng trường bất kỳ và $f : X \to Y$ là một cấu xạ của các lược đồ trên $k$ sao cho $f_K : X_K \to Y_K$ là một đẳng cấu. Chứng minh rằng $f$ là một đẳng cấu.
:::

::: exercise exr:flm-finite {level=3}
Cho $A \to A'$ là phẳng trung thành.

1. Cho $B$ là một $A$-đại số sao cho $B \otimes_A A'$ là một $A'$-đại số hữu hạn. Chứng minh rằng $B$ là một $A$-đại số hữu hạn. Vậy tính chất “hữu hạn” hạ xuống được với các cấu xạ của các lược đồ afin.
2. Chứng minh rằng tính chất “tự do” không hạ xuống được: tìm $A \to A'$ và một $A$-môđun hữu hạn sinh $M$ không tự do, với $M \otimes_A A'$ tự do.
:::

::: exercise exr:flm-real-forms {level=3}
Cho $Y$ là một dạng của lược đồ $\mathbb{P}^1_{\mathbb{R}}$ đối với mở rộng $\mathbb{C}$. Cố định một đẳng cấu $Y_{\mathbb{C}} \cong \mathbb{P}^1_{\mathbb{C}}$.

1. Chứng minh rằng phép liên hợp của $Y_{\mathbb{C}}$ trở thành $v \mapsto M\bar{v}$ trên $\mathbb{P}^1_{\mathbb{C}}$ với $M \in \operatorname{GL}_2(\mathbb{C})$ và $M\overline{M} = \lambda \cdot 1$, và $\lambda$ là số thực. Chứng minh rằng ta có thể lấy $\lambda = \pm 1$.
2. Chứng minh rằng $Y \cong \mathbb{P}^1_{\mathbb{R}}$ với $\lambda = 1$.
3. Chứng minh rằng $Y$ đẳng cấu với đường conic $Q$ của @ex:flm-conic khi $\lambda = -1$. Vậy có đúng hai dạng.
:::

::: exercise exr:flm-miracle {level=4 source=matsumura1986}
Một vành địa phương Noether $B$ được gọi là *Cohen-Macaulay* nếu có một hệ tham số của $B$ là một dãy chính quy trên $B$. Bạn có thể dùng sự kiện rằng khi đó mọi hệ tham số đều là một dãy chính quy. Cho $(A, \mathfrak{m}) \to (B, \mathfrak{n})$ là một đồng cấu địa phương của các vành địa phương Noether, với $A$ chính quy, $B$ là Cohen-Macaulay và $\dim B = \dim A + \dim B/\mathfrak{m}B$.

1. Chứng minh rằng một hệ sinh tối tiểu $x_1, \dots, x_d$ của $\mathfrak{m}$ được ánh xạ đến một phần của một hệ tham số của $B$.
2. Chứng minh rằng $B$ phẳng trên $A$. Dùng quy nạp theo $d$ và @exr:flt-local-criterion.
3. Cho $X$ và $S$ là các lược đồ trơn bất khả quy kiểu hữu hạn trên một trường $k$. Cho $f : X \to S$ là một cấu xạ sao cho mọi thớ khác rỗng có số chiều $\dim X - \dim S$. Chứng minh rằng $f$ là phẳng.
:::

::: exercise exr:flm-random {level=2 compute=true}
1. Lấy hai dạng tuyến tính theo $w, x, y, z$ với các hệ số ngẫu nhiên trong $\mathbb{Q}[t]$ có bậc $1$. Tính giới hạn phẳng tại $t = 0$ và hàm Hilbert của nó. Những đa thức Hilbert nào xuất hiện? Làm như vậy với một đường conic, được cho bởi một dạng tuyến tính và một dạng bậc hai.
2. Chọn các dạng sao cho chúng trở nên phụ thuộc khi $t = 0$. Khi đó việc đặt $t = 0$ trong các phương trình cho một câu trả lời sai. Chương trình cho kết quả gì?
:::

::: exercise exr:flm-lean {level=2 lean=true}
Chứng minh trong Lean rằng một môđun phẳng vẫn là phẳng sau một phép đổi cơ sở, và dùng điều này cho hai bước $A \to B \to C$.

```lean
import Mathlib

open TensorProduct

example (A B C M : Type*) [CommRing A] [CommRing B] [CommRing C] [Algebra A B] [Algebra B C]
    [AddCommGroup M] [Module A M] [Module.Flat A M] : Module.Flat C (C ⊗[B] (B ⊗[A] M)) := by
  sorry
```
:::

::: lean exr:flm-lean
:::

## Cùng trao đổi

1. “Một họ phẳng là một họ không có điều bất ngờ.” Tính phẳng cấm những điều bất ngờ nào, và cho phép những điều nào? Dùng $xy = t$, $tx = 1$ và phép nổ.
2. Giới hạn của các đường bậc ba xoắn có một điểm nhớ được một phương. Hãy giải thích cho một người bạn vì sao giới hạn của các phương trình thấy được nhiều hơn giới hạn của các điểm.
3. Một bó được dán từ các mảnh, và một không gian vectơ thực được tìm thấy trong một không gian vectơ phức nhờ một ánh xạ nửa tuyến tính. Theo nghĩa nào thì hai việc này là như nhau?

Dự án: chọn hai đường cong trong $\mathbb{P}^3$ chuyển động và gặp nhau tại $t = 0$, chẳng hạn một đường thẳng và một đường conic. Dùng chương trình để tìm giới hạn phẳng với vài cách gặp nhau. Các điểm nhúng nằm ở đâu? So sánh đa thức Hilbert của giới hạn với đa thức Hilbert của đường cong rút gọn, và giải thích sự khác nhau bằng số điểm mà tại đó các đường cong gặp nhau.
