---
title: "Bài tập"
source: content/A7-commutative-algebra/13-groebner-bases/exercises.md
source_hash: "51e84e2e"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $k$ là một trường và $P = k[x_1, \dots, x_n]$, với $x_1 > \dots > x_n$ và $x > y > z$ trong mọi thứ tự, trừ khi đề bài cho một thứ tự khác của các biến.

::: exercise exr:grob-order-quadrics {level=1}
Viết sáu đơn thức bậc $2$ theo $x, y, z$ từ lớn nhất đến nhỏ nhất theo lex, grlex và grevlex. Hai danh sách nào trong ba danh sách trùng nhau, và những đơn thức nào đổi chỗ trong danh sách thứ ba?
:::

::: exercise exr:grob-two-remainders {level=1}
Làm việc với grlex. Hãy viết ra mọi bước của phép chia $x^2y + xy^2 + y^2$ cho $xy - 1$ và $y^2 - 1$, với cả hai thứ tự của danh sách. Sau đó chia $x^2y^2$ cho cùng hai đa thức ấy, với cả hai thứ tự. Tìm một phần tử của $(xy - 1, y^2 - 1)$ từ hai phần dư của $x^2y^2$.
:::

::: exercise exr:grob-leading {level=1}
Cho $I = (y - x^2, z - x^3)$. Tìm các hạng tử cao nhất của hai phần tử sinh theo lex và theo grlex với $x > y > z$, và theo lex với $z > y > x$. Trong những trường hợp nào chúng sinh ra $\operatorname{in}(I)$?
:::

::: exercise exr:grob-well-ordered {level=2}
1. Cho $>$ là một thứ tự toàn phần trên các đơn thức của $P$ có tính chất 1 của @def:grob-monomial-order. Chứng minh rằng $>$ là một thứ tự tốt đúng khi $x^\alpha \ge 1$ với mọi đơn thức $x^\alpha$.
2. Trong $k[x, y]$, đặt $x^ay^b > x^cy^d$ khi $a + b\sqrt{2} > c + d\sqrt{2}$. Chứng minh rằng đây là một thứ tự đơn thức. Đơn thức $y$ nằm ở đâu giữa các lũy thừa của $x$?
:::

::: exercise exr:grob-unique-remainder {level=2}
Cố định một thứ tự đơn thức và một iđêan $I$ của $P$, và cho $W$ là không gian con trên $k$ sinh bởi các đơn thức chuẩn.

1. Chứng minh rằng $P = I \oplus W$, và phần dư modulo $I$ là phép chiếu của $P$ lên $W$. Vậy nó $k$-tuyến tính theo $f$. Chứng minh thêm rằng $fg$ và tích các phần dư của $f$ và $g$ có cùng phần dư.
2. Cho $G$ là một tập hữu hạn các phần tử khác không của $I$. Giả sử mọi $f \in I$ có phần dư $0$ khi chia cho $G$, với một thứ tự nào đó của $G$, có thể phụ thuộc vào $f$. Chứng minh rằng $G$ là một cơ sở Gröbner của $I$.
:::

::: exercise exr:grob-s-pair {level=2}
Tính S-đa thức của $xy - 1$ và $y^2 - 1$ theo lex, và phần dư của nó khi chia cho hai đa thức ấy. Vì sao điều này cho thấy chúng không phải là một cơ sở Gröbner của iđêan mà chúng sinh ra? Với những $a, b \in k$ nào thì $\{xy - a, y^2 - b\}$ là một cơ sở Gröbner?
:::

::: exercise exr:grob-reduced-example {level=2}
Cho $I = (xy - 1, y^2 - 1)$ trong $k[x, y]$ với lex. Chứng minh rằng cơ sở Gröbner rút gọn là $\{x - y, y^2 - 1\}$. Tìm $\dim_k k[x, y]/I$, và phần dư modulo $I$ của $x^2y + xy^2 + y^2$, của $x + y + 1$ và của $2x + 1$.
:::

::: exercise exr:grob-node {level=2}
Cho $I = (x - t^2 + 1,\ y - t^3 + t)$ trong $k[t, x, y]$. Tìm cơ sở Gröbner rút gọn theo lex với $t > x > y$, và suy ra rằng $I \cap k[x, y] = (x^3 + x^2 - y^2)$. Hai giá trị nào của $t$ cho điểm nút của đường cong $y^2 = x^3 + x^2$, nếu $2 \ne 0$ trong $k$?
:::

::: exercise exr:grob-quotient {level=2}
Cho $I$ là một iđêan của $P$ và cho $f \in P$ khác không. Chứng minh rằng $(I : f) = \{g/f : g \in I \cap (f)\}$, và rằng $h_1/f, \dots, h_s/f$ sinh ra $(I : f)$ nếu $h_1, \dots, h_s$ sinh ra $I \cap (f)$. Tính $(I : x)$ và $(I : y)$ với $I = (x^2, xy)$ trong $k[x, y]$.
:::

::: exercise exr:grob-division {level=3}
Trong @thm:grob-division, các thương không duy nhất. Cho $f_1, \dots, f_s$ khác không. Chứng minh rằng với mọi $f \in P$, có đúng một cách chọn $q_1, \dots, q_s, r$ với $f = \sum_i q_i f_i + r$ và hai tính chất sau. Không hạng tử nào của $r$ chia hết cho bất kỳ $\mathrm{LM}(f_i)$ nào. Với mọi $j < i$, không hạng tử nào của $q_i\,\mathrm{LM}(f_i)$ chia hết cho $\mathrm{LM}(f_j)$. Suy ra rằng các thương và phần dư khi chia cho một danh sách cố định là $k$-tuyến tính theo $f$.
:::

::: exercise exr:grob-criterion {level=3}
Cho $g_1, \dots, g_s \in P$ khác không, và cho $L_{ij}$ là bội chung nhỏ nhất của $\mathrm{LM}(g_i)$ và $\mathrm{LM}(g_j)$. Gọi cặp $(i, j)$ là *tốt* nếu $S(g_i, g_j) = \sum_l a_l g_l$ với $\mathrm{LM}(a_l g_l) < L_{ij}$ mỗi khi $a_l \ne 0$.

1. Chứng minh rằng một cặp là tốt nếu $S(g_i, g_j)$ có một biểu diễn chuẩn. Chứng minh rằng $\{g_1, \dots, g_s\}$ là một cơ sở Gröbner của $(g_1, \dots, g_s)$ nếu mọi cặp đều tốt.
2. Giả sử $\mathrm{LM}(g_l)$ chia hết $L_{ij}$, và các cặp $(i, l)$ và $(l, j)$ là tốt. Chứng minh rằng $(i, j)$ là tốt. Với năm đa thức $g_1, \dots, g_5$ của @fig:grob-buchberger, hãy tìm năm cặp không cần kiểm tra.
:::

::: exercise exr:grob-reduced {level=3}
1. Cho $G$ là một cơ sở Gröbner của $I$. Trước hết, bỏ một phần tử $g$ chừng nào $\mathrm{LM}(g)$ còn chia hết cho $\mathrm{LM}(g')$ với một $g' \in G$ khác. Sau đó, thay lần lượt từng phần tử bằng phần dư của nó khi chia cho các phần tử còn lại, và làm cho chúng monic. Chứng minh rằng kết quả là cơ sở Gröbner rút gọn.
2. Quyết định xem $(y - x^2, z - x^3)$ và $(x^2 - y, xy - z)$ có bằng nhau trong $k[x, y, z]$ hay không.
3. Cho $K$ là một trường chứa $k$, và cho $IK$ là iđêan của $K[x_1, \dots, x_n]$ sinh bởi $I$. Chứng minh rằng $I$ và $IK$ có cùng cơ sở Gröbner rút gọn, và $IK \cap P = I$.
:::

::: exercise exr:grob-elimination {level=3}
Cho $0 < l < n$. Một thứ tự đơn thức trên $P$ có *tính chất khử* đối với $l$ nếu mọi đơn thức chứa một trong các biến $x_1, \dots, x_l$ lớn hơn mọi đơn thức theo $x_{l + 1}, \dots, x_n$.

1. Chứng minh rằng @thm:grob-elimination đúng với một thứ tự như vậy và với $l$ này.
2. So sánh trước hết bậc toàn phần theo $x_1, \dots, x_l$, và khi bằng nhau thì dùng grevlex. Chứng minh rằng đây là một thứ tự đơn thức có tính chất khử đối với $l$.
3. Iđêan $(y - x^2, z - x^3)$ có cơ sở Gröbner rút gọn $\{x^2 - y, xy - z, y^2 - xz\}$ theo grevlex với $x > y > z$. Hãy chứng minh điều này. So sánh các phần tử của nó nằm trong $k[y, z]$ với iđêan $I_1$.
:::

::: exercise exr:grob-finite {level=3}
Cho $G$ là một cơ sở Gröbner của một iđêan $I \ne P$.

1. Chứng minh rằng $P/I$ có số chiều hữu hạn trên $k$ đúng khi với mỗi $i$, có một lũy thừa của $x_i$ là đơn thức cao nhất của một phần tử của $G$.
2. Trong trường hợp này, chứng minh rằng $I$ có không quá $\dim_k P/I$ không điểm trong $\overline{k}^n$. Với $m$ điểm khác nhau, hãy tìm các đa thức trên $\overline{k}$ bằng $1$ tại một điểm trong số đó và bằng $0$ tại các điểm còn lại.
3. Tìm các không điểm của $(x^3 - y^2, xy^2 - x)$ trong $\overline{k}^2$, và so sánh số không điểm với số chiều $8$ từ @fig:grob-staircase. Giả sử $6 \ne 0$ trong $k$.
:::

::: exercise exr:grob-buchberger-thesis {level=4 source=buchberger1965}
Hãy đọc Mục 5 và 6 của luận án Buchberger. Các mục này đi từ mọi tích của các đơn thức đến các cặp phần tử sinh như thế nào, và những cặp nào có thể bỏ qua?

1. Chứng minh quy tắc của ông: nếu $\mathrm{LM}(f)$ và $\mathrm{LM}(g)$ không có biến chung, thì $S(f, g)$ có một biểu diễn chuẩn theo $f$ và $g$.
2. Ví dụ đầu tiên của luận án là iđêan $(x^2 - 2y + x,\ xz - z,\ z^2 - 2z + y)$ của $\mathbb{Q}[x, y, z]$, với tên khác cho các biến. Hãy chạy thuật toán theo grlex, và liệt kê các cặp mà quy tắc bỏ qua. Tìm cơ sở Gröbner rút gọn và một cơ sở của $\mathbb{Q}[x, y, z]/I$.
:::

::: exercise exr:grob-mayr-meyer {level=4 source=mayrmeyer1982}
1. Với $n \ge 2$ và $d \ge 2$, cho $I = (x_1 - x_2^d,\ x_2 - x_3^d,\ \dots,\ x_{n - 1} - x_n^d)$. Tìm các cơ sở Gröbner rút gọn theo lex và theo grevlex, và bậc lớn nhất trong mỗi cơ sở.
2. Bậc trong phần 1 là hàm mũ theo $n$. Hãy đọc xem Mayr và Meyer buộc các bậc phải là hàm mũ kép theo $n$ như thế nào. So sánh cận dưới của họ với cận trên @eq:nlst-hermann.
:::

::: exercise exr:grob-compute {level=2 compute=true}
Viết một chương trình cho thuật toán Buchberger với hệ số hữu tỉ. Tính cơ sở Gröbner rút gọn của $(y - x^2, z - x^3)$ theo lex với $x > y > z$, và so sánh nó với @eq:grob-cubic-lex. Sau đó tính cơ sở ấy theo lex với $z > y > x$. Giải thích sự khác nhau về kích thước.
:::

::: exercise exr:grob-lean {level=2 lean=true}
Chứng minh @thm:grob-division trong Lean với Mathlib. Ở đó `m.degree f` là số mũ của $\mathrm{LM}(f)$ với thứ tự đơn thức `m`, và nó bằng $0$ với $f = 0$. Ký hiệu `≼[m]` so sánh các số mũ theo thứ tự `m`, còn `≤` trên các số mũ có nghĩa là đơn thức này chia hết đơn thức kia.

```lean
import Mathlib

open scoped MonomialOrder

example (F σ : Type*) [Field F] (m : MonomialOrder σ) (s : ℕ)
    (b : Fin s → MvPolynomial σ F) (hb : ∀ i, b i ≠ 0) (f : MvPolynomial σ F) :
    ∃ (q : Fin s → MvPolynomial σ F) (r : MvPolynomial σ F),
      f = ∑ i, q i * b i + r ∧
      (∀ i, m.degree (b i * q i) ≼[m] m.degree f) ∧
      ∀ c ∈ r.support, ∀ i, ¬ m.degree (b i) ≤ c := by
  sorry
```
:::

::: lean exr:grob-lean
:::
