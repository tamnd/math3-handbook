---
title: "Bài tập"
source: content/G7-algebraic-varieties/07-bezout-theorem/exercises.md
source_hash: "be8e8feb"
translator: agent
reviewed_by: ""
---


Như mọi khi trong cuốn sách này, $k$ là một trường đóng đại số.

::: exercise exr:bzt-parabola-circle {level=1}
Tìm mọi điểm chung của các đường conic $yz = x^2$ và $x^2 + y^2 = z^2$ cùng với các số giao của chúng, trong mọi đặc số.
:::

::: exercise exr:bzt-contact {level=1}
Cho $1 \le m < n$. Tính $i_0(y, y - x^n)$ và $i_0(y - x^m, y - x^n)$.
:::

::: exercise exr:bzt-quartics {level=1}
Hai đường bậc bốn không có thành phần chung. Chúng có thể có ít nhất bao nhiêu và nhiều nhất bao nhiêu điểm chung khác nhau? Cho một ví dụ có đúng $4$ điểm chung.
:::

::: exercise exr:bzt-veronese {level=1}
Cho $V \subset \mathbb{P}^5$ là mặt Veronese, ảnh của $\mathbb{P}^2$ dưới các đơn thức bậc $2$. Chứng tỏ rằng $P_V(m) = (2m + 1)(m + 1)$, và tìm $\deg V$.
:::

::: exercise exr:bzt-two-cusps {level=2}
Tính $i_0(y^2 - x^3, y^3 - x^2)$. Sau đó tìm mọi điểm chung khác của hai đường bậc ba xạ ảnh, cùng với các số giao của chúng, trong mọi đặc số.
:::

::: exercise exr:bzt-one-double-point {level=2}
Cho $\operatorname{char} k \ne 2$, và cho $F$ là một đường cong bậc $d \ge 3$ có đúng một điểm kỳ dị $p$.

1. Chứng minh rằng $F$ bất khả quy nếu $p$ là một điểm nút hoặc một điểm lùi.
2. Chứng tỏ bằng các ví dụ rằng điều này sai với $d = 2$, và với một điểm tự tiếp xúc khi $d = 3$.
:::

::: exercise exr:bzt-quartic-three {level=2}
1. Chứng tỏ mà không dùng @prop:bzt-singular-bound rằng một đường bậc bốn bất khả quy có nhiều nhất ba điểm kỳ dị. Dùng một đường conic đi qua năm điểm.
2. Cho $\operatorname{char} k \ne 2$. Chứng tỏ rằng $x^2y^2 + y^2z^2 + z^2x^2$ bất khả quy, và tìm các điểm kỳ dị của nó.
:::

::: exercise exr:bzt-tangent-conic {level=2}
1. Cho $\operatorname{char} k \ne 2, 3$. Chứng tỏ rằng đường conic $yz = x^2$ và đường bậc ba $y^3 + z^3 = 2x^3$ gặp nhau tại ba điểm, mỗi điểm với số giao $2$.
2. Cho $F$ là một đường bậc ba trơn trong đặc số bất kỳ, và cho đường conic $Q$ gặp $F$ tại ba điểm khác nhau $p_1, p_2, p_3$, mỗi điểm với số giao $2$. Tiếp tuyến của $F$ tại $p_i$ gặp $F$ tại $p_i$ và tại một điểm nữa $r_i$, với $r_i = p_i$ trong trường hợp điểm uốn. Chứng minh rằng có một đường thẳng gặp $F$ tại đúng $r_1, r_2, r_3$, đếm cả bội.
:::

::: exercise exr:bzt-reducible-bound {level=2}
Cho $F$ là một đường cong bậc $d$ không có nhân tử bội, và cho $c$ là số thành phần của nó. Chứng minh
$$ \sum_{p} \tfrac{1}{2}m_p(m_p - 1) \le \tfrac{1}{2}(d - 1)(d - 2) + c - 1 , \qquad m_p = m_p(F) . $$
Với những đường cong nào thì vế trái bằng $\frac{1}{2}d(d - 1)$?
:::

::: exercise exr:bzt-multiplicities {level=3}
Bài tập này chứng minh @prop:bzt-multiplicities. Cho $f, g \in P = k[x, y]$ có bội $m, n \ge 1$ tại gốc tọa độ, với các phần thấp nhất $f_m$ và $g_n$. Cho $M = (x, y) \subset P$ và $I = (f, g)$.

1. Chứng tỏ rằng dãy sau là khớp, và không gian cuối cùng có số chiều ít nhất $mn$:
$$ P/M^n \times P/M^m \xrightarrow{\ (a, b) \,\mapsto\, af + bg\ } P/M^{m + n} \longrightarrow P/(I + M^{m + n}) \longrightarrow 0 . $$
2. Chứng tỏ rằng ánh xạ thứ nhất là đơn ánh khi và chỉ khi $f_m$ và $g_n$ không có nhân tử chung. Suy ra rằng $i_0(f, g) > mn$ nếu có một tiếp tuyến chung.
3. Cho không có tiếp tuyến chung nào. Chứng tỏ rằng mọi dạng bậc $t \ge m + n - 1$ là $af_m + bg_n$ với $a, b$ là các dạng hoặc $0$. Suy ra rằng $M^{m + n - 1}\mathcal{O} \subseteq I\mathcal{O}$ với vành địa phương $\mathcal{O}$ tại gốc tọa độ, và rằng $i_0(f, g) = mn$.
:::

::: exercise exr:bzt-residual {level=3}
Hai đường cong $F$ và $G$ bậc $n$ gặp nhau tại $n^2$ điểm khác nhau. Đúng $mn$ điểm trong số đó nằm trên một đường cong bất khả quy $E$ bậc $m$, trong đó $1 \le m < n$. Chứng minh rằng $n(n - m)$ điểm còn lại nằm trên một đường cong bậc $n - m$.
:::

::: exercise exr:bzt-segre {level=3}
Cho $\Sigma_{a, b} \subset \mathbb{P}^{(a + 1)(b + 1) - 1}$ là đa tạp Segre, ảnh của $\mathbb{P}^a \times \mathbb{P}^b$. Tìm đa thức Hilbert của nó, và chứng tỏ rằng $\deg \Sigma_{1, n} = n + 1$. Tính $\deg \Sigma_{a, b}$.
:::

::: exercise exr:bzt-flex-line {level=3}
Cho $p$ và $q$ là hai điểm uốn khác nhau của một đường bậc ba trơn $F$, trong đặc số bất kỳ. Chứng minh rằng đường thẳng đi qua $p$ và $q$ gặp $F$ tại một điểm thứ ba, khác $p$ và $q$, và điểm này cũng là một điểm uốn.
:::

::: exercise exr:bzt-dual-degree {level=3}
Cho $\operatorname{char} k = 0$, và cho $F$ là một đường cong trơn bậc $d \ge 2$. Chứng minh rằng đường cong đối ngẫu của nó có bậc $d(d - 1)$. *Gợi ý:* với $a \in \mathbb{P}^2$ các tiếp tuyến đi qua $a$ ứng với các không điểm của $F_a = a_0F_x + a_1F_y + a_2F_z$. Dùng @exr:tspc-biduality để loại trừ các đường thẳng tiếp xúc tại hai điểm.
:::

::: exercise exr:bzt-plucker {level=4 source=brieskornknorrer1986}
Cho $\operatorname{char} k = 0$, và cho $F$ là một đường cong bất khả quy bậc $d \ge 2$. Các điểm kỳ dị của nó là $\delta$ điểm nút và $\kappa$ điểm lùi. Sau đây là các công thức Plücker.

1. Chứng minh rằng đường cong đối ngẫu có bậc $d(d - 1) - 2\delta - 3\kappa$.
2. Giả sử mỗi tiếp tuyến tại một điểm nút $p$ có số giao $3$ với $F$ tại $p$. Chứng minh rằng số các điểm uốn, đếm như trong @cor:bzt-flexes, là $3d(d - 2) - 6\delta - 8\kappa$.
3. Cho $C$ là một đường bậc bốn trơn sao cho không đường thẳng nào có tiếp xúc cấp $4$. Bạn được dùng rằng các điểm kỳ dị của $C^*$ là một điểm nút cho mỗi đường thẳng tiếp xúc tại hai điểm, và một điểm lùi cho tiếp tuyến tại mỗi điểm uốn. Chứng minh rằng có đúng $28$ đường thẳng tiếp xúc tại hai điểm.
:::

::: exercise exr:bzt-cayley-bacharach {level=4 source=eisenbudgreenharris1996}
Cho các đường cong $F$ và $G$ bậc $d, e$ gặp nhau tại một tập $\Gamma$ gồm đúng $de$ điểm khác nhau, và cho $s = d + e - 3 \ge 0$.

1. Chứng minh rằng mọi dạng bậc $s$ triệt tiêu tại mọi điểm của $\Gamma$ trừ một điểm cũng triệt tiêu tại điểm còn lại đó.
2. Cho $\Gamma = \Gamma' \cup \Gamma''$ với các tập rời nhau, và $0 \le h \le s$. Chứng minh rằng hai số sau bằng nhau. Số thứ nhất là số chiều của không gian các dạng bậc $h$ triệt tiêu trên $\Gamma'$, modulo những dạng triệt tiêu trên $\Gamma$. Số thứ hai là $|\Gamma''|$ trừ đi số điều kiện độc lập mà $\Gamma''$ đặt lên các dạng bậc $s - h$.
3. Suy ra @thm:bzt-cayley-bacharach.
:::

::: exercise exr:bzt-compute {level=2 compute=true}
Lấy nhiều cặp ngẫu nhiên các đường bậc ba $y^2z + c(x, y)$ trên $\mathbb{F}_{101}$, trong đó $c$ là một dạng bậc $3$ có hệ số của $x^3$ khác không. Mọi đường cong này có một điểm lùi tại $[0 : 0 : 1]$ với tiếp tuyến $y = 0$. Tính các số giao ở đó bằng @alg:bzt-number. Những giá trị nào xuất hiện, và giá trị nào thường gặp nhất? Chứng minh điều bạn thấy.
:::

::: exercise exr:bzt-lean {level=2 lean=true}
Chứng minh trong Lean rằng kết thức của hai đa thức trên một trường bằng $0$ khi và chỉ khi chúng có một nhân tử chung bậc dương. Một trong hai đa thức phải khác $0$.

```lean
import Mathlib.RingTheory.Polynomial.Resultant.Basic

open Polynomial

example {k : Type*} [Field k] {f g : k[X]} (hf : f ≠ 0) :
    f.resultant g = 0 ↔ ∃ h : k[X], 0 < h.degree ∧ h ∣ f ∧ h ∣ g := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao hai đường tròn không bao giờ gặp nhau tại bốn điểm thực, và hai điểm còn lại ở đâu.
- Thảo luận với nhóm của bạn: bạn sẽ từ bỏ điều chỉnh nào trước tiên trong bốn điều chỉnh của @sec:bzt-opening, và khi đó định lý sẽ nói gì?
- Dạy lại ý chính bằng lời của bạn: làm thế nào một vành phân bậc duy nhất biết được tổng của mọi số giao?
- Dự án: viết một chương trình vẽ hai đường bậc ba ngẫu nhiên và một đường bậc ba thứ ba đi qua tám điểm chung của chúng. Hãy quan sát điểm thứ chín.
