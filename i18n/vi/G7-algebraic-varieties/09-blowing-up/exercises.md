---
title: "Bài tập"
source: content/G7-algebraic-varieties/09-blowing-up/exercises.md
source_hash: "a3301bad"
translator: agent
reviewed_by: ""
---

Như mọi khi trong cuốn sách này, $k$ là một trường đóng đại số.

::: exercise exr:blw-two-charts {level=1}
Tìm biến đổi ngặt của $xy = x^3 + y^3$ tại gốc tọa độ trong cả hai bản đồ. Bạn thấy nhánh nào trong bản đồ nào?
:::

::: exercise exr:blw-cone-point {level=1}
Tìm nón tiếp xúc của mặt $x^2 + y^2 = z^2 + z^3$ trong $\mathbb{A}^3$ tại gốc tọa độ. Điều gì xảy ra trong đặc số $2$?
:::

::: exercise exr:blw-seven {level=1}
Cần bao nhiêu phép nổ để đường cong $y^2 = x^7$ trở thành trơn trên gốc tọa độ? Tìm $\delta$, và so sánh nó với vành $k[t^2, t^7]$.
:::

::: exercise exr:blw-line-class {level=1}
Cho $p_1, p_2, p_3$ là ba điểm khác nhau trên một đường thẳng $L \subseteq \mathbb{P}^2$, cho $p_4$ là một điểm ngoài $L$, và gọi $M$ là đường thẳng đi qua $p_1$ và $p_4$. Ta nổ bốn điểm này. Tìm lớp của các biến đổi ngặt của $L$ và $M$, các số tự giao của chúng và tích của chúng. Tích này nói gì về hai đường cong?
:::

::: exercise exr:blw-ordinary {level=2}
Cho $p$ là một điểm bội $m \ge 2$ trên một đường cong phẳng không có nhân tử bội. Chứng minh rằng $p$ là một điểm bội $m$ thường khi và chỉ khi biến đổi ngặt có $m$ điểm khác nhau nằm trên $p$. Chứng tỏ rằng khi đó các điểm này trơn, rằng $E$ không tiếp xúc với đường cong tại đó, và rằng $\delta(p) = m(m - 1)/2$.
:::

::: exercise exr:blw-near-34 {level=2}
Cho $f = y^3 - x^4$.

1. Tìm các bội của $f$ tại gốc tọa độ và tại các điểm vô cùng gần của gốc trên đường cong, và tìm $\delta$. So sánh với $k[t^3, t^4]$.
2. Tính các số giao tại gốc tọa độ của $f$ với $y = 0$, với $x = 0$ và với $y^2 = x^3$ bằng @thm:blw-noether.
:::

::: exercise exr:blw-not-affine {level=2}
Gọi $B$ là phép nổ $\mathbb{A}^2$ tại gốc tọa độ. Chứng minh rằng $B$ không afin. Sau đó chứng minh rằng mọi hàm chính quy trên $B$ là $f \circ \sigma$ với một đa thức $f \in k[x, y]$.
:::

::: exercise exr:blw-a6 {level=2}
1. Cho $\operatorname{char} k = 0$. Chứng minh rằng một đường bậc bốn bất khả quy có một điểm kiểu $A_6$ là hữu tỉ, và nó không có điểm kỳ dị nào khác.
2. Cho $\operatorname{char} k \ne 2$. Theo @exr:pcrv-parabola đường bậc bốn $(yz - x^2)^2 = xy^3$ có một điểm kiểu $A_6$ tại $[0 : 0 : 1]$. Tìm bội của các điểm vô cùng gần của nó trên đường cong bằng cách nổ. Sau đó chứng tỏ rằng $[c^2 : c^4 : 1 + c^3]$ với $c \in k$ là các điểm của đường bậc bốn này. Bạn tìm $c$ từ điểm đó như thế nào?
:::

::: exercise exr:blw-conics {level=2}
Gọi $\kappa$ là phép biến đổi Cremona bậc hai. Chứng minh rằng $\kappa$ chuyển các đường conic bất khả quy đi qua ba điểm $p_1, p_2, p_3$ của @prop:blw-cremona thành các đường thẳng không chứa điểm nào trong các điểm này. Ảnh của các đường conic bất khả quy chứa $p_1$ và $p_2$ nhưng không chứa $p_3$ là gì? So sánh với @exr:mrat-cremona-line.
:::

::: exercise exr:blw-quadric {level=3}
Chứng minh @prop:blw-quadric.
:::

::: exercise exr:blw-cone-resolved {level=3}
Cho $F \in k[x, y, z]$ là một dạng trơn bậc $d \ge 1$, và đặt $X = V(F) \subseteq \mathbb{A}^3$. Chứng minh rằng phép nổ $X$ tại $0$ là trơn, và $E$ đẳng cấu với đường cong $V(F) \subseteq \mathbb{P}^2$. Với những $d$ nào thì $X$ trơn tại $0$?
:::

::: exercise exr:blw-hyperelliptic {level=3}
Cho $\operatorname{char} k = 0$, và cho $f \in k[x]$ có bậc $5$ hoặc $6$ và chỉ có nghiệm đơn. Tìm giống hình học của đường cong xạ ảnh cho bởi $y^2 = f(x)$ bằng @thm:blw-genus. So sánh với @ex:cdiv-double-covering.
:::

::: exercise exr:blw-dual-cubic {level=3}
Cho $\operatorname{char} k = 0$, cho $C = V(F)$ là một đường bậc ba trơn, và gọi $C^*$ là đường cong đối ngẫu của nó (@def:tspc-dual). Chứng minh rằng $C \to C^*$, $p \mapsto T_pC$ là một phép giải kỳ dị của $C^*$, và các điểm kỳ dị của $C^*$ là chín điểm lùi. Theo @exr:bzt-dual-degree bậc của $C^*$ là $6$. Chứng minh lại điều này bằng phép giải kỳ dị. Kiểm tra công thức giống. *Gợi ý:* gần một điểm $p$ đường cong là $v = au^2 + bu^3 + \cdots$ trong các tọa độ afin thích hợp.
:::

::: exercise exr:blw-total {level=3}
Cho $p$ là một điểm trơn của một mặt $S$, và cho $f \in \mathcal{O}_{S, p}$ nằm trong $\mathfrak{m}_p^m$ nhưng không nằm trong $\mathfrak{m}_p^{m + 1}$. Chứng minh rằng gần mỗi điểm $q \in E$ ta có $f \circ \sigma = e^mf'$, trong đó $e$ là một phương trình của $E$ và $f'$ là một hàm chính quy không triệt tiêu trên toàn bộ $E$. Vậy biến đổi toàn phần chứa $E$ với bội $m$. Sau đó, với phép nổ $\mathbb{P}^2$ tại các điểm, chứng tỏ rằng tích của lớp của một biến đổi toàn phần với lớp của $E_i$ là $0$.
:::

::: exercise exr:blw-noether-ordinary {level=4 source=noether1871}
Cho $\operatorname{char} k = 0$. Cho một đường cong phẳng bất khả quy. Chứng minh rằng hữu hạn phép biến đổi Cremona bậc hai, mỗi phép trong các tọa độ thích hợp, chuyển nó thành một đường cong chỉ có các điểm bội thường. *Gợi ý:* cho $p$ là một điểm bội không phải là điểm bội thường. Đặt $p$ tại $[0 : 0 : 1]$, và chọn các đường thẳng tọa độ tổng quát nhất có thể. Sau đó nghiên cứu tổng của $\delta$ trên các điểm không phải là điểm bội thường.
:::

::: exercise exr:blw-double-points {level=4 source=duval1934}
Cho $\operatorname{char} k \ne 2$. Ta nổ các điểm kỳ dị của một mặt trong $\mathbb{A}^3$ cho đến khi mặt đó trơn, rồi vẽ một sơ đồ. Mỗi đường cong ngoại lệ là một chấm, và hai chấm được nối bằng một cạnh nếu hai đường cong đó cắt nhau.

1. Với mặt $xy = z^{n + 1}$, $n \ge 1$, chứng minh rằng sơ đồ là một xích gồm $n$ chấm, và mọi đường cong ngoại lệ đều đẳng cấu với $\mathbb{P}^1$.
2. Với mặt $x^2 + yz(y + z) = 0$ chứng minh rằng sơ đồ có bốn chấm, một trong số đó được nối với ba chấm kia.
:::

::: exercise exr:blw-compute {level=2 compute=true}
Cho $\operatorname{char} k = 0$. Với $1 \le a, b \le 7$, hãy tính giống hình học của các đường cong $y^a = x^b + 1$ bằng @alg:blw-genus. So sánh kết quả với công thức Riemann và Hurwitz (@thm:cdiv-hurwitz) cho hàm $x$, và tìm một công thức theo $a$, $b$ và $\gcd(a, b)$.
:::

::: exercise exr:blw-lean {level=2 lean=true}
Chứng minh trong Lean hai bước của phép tính cho điểm nút: phép chia cho $x^2$ trong bản đồ thứ nhất, và phương trình của hệ số góc tại một điểm có $x \ne 0$.

```lean
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

example {R : Type*} [CommRing R] (x s : R) :
    (x * s) ^ 2 - x ^ 3 - x ^ 2 = x ^ 2 * (s ^ 2 - x - 1) := by
  sorry

example {k : Type*} [Field k] {x y : k} (hx : x ≠ 0) :
    y ^ 2 = x ^ 3 + x ^ 2 ↔ (y / x) ^ 2 = x + 1 := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao hai đường cong có tiếp tuyến khác nhau tại một điểm thì không có điểm chung nào trên $E$ sau phép nổ.
- Thảo luận với nhóm của bạn: một điểm lùi và một điểm trơn trông giống nhau sau một phép nổ. Thông tin về điểm lùi đã đi đâu?
- Dạy lại ý chính bằng lời của bạn: các bội của các điểm vô cùng gần cho cả số giao lẫn giống như thế nào?
- Dự án: vẽ đường cong thực $y^2 = x^3 + tx^2$ và biến đổi ngặt của nó với nhiều giá trị của $t$. Mô tả điều xảy ra gần $E$ khi $t$ đi qua $0$.
