---
title: "Lời giải"
source: content/A14-lattices-universal-algebra/02-modular-distributive-lattices/solutions.md
source_hash: "be2862f6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mdi-opening

1. Vì $rs \cdot r^2 = r^{-1}s = r^3s$, nhóm con là $\{1, r^2, rs, r^3s\}$. Nó có chỉ số $2$ trong $D_8$, và một nhóm con có chỉ số $2$ là chuẩn tắc.
2. Ở đây $NM = 12\mathbb{Z} + 18\mathbb{Z} = 6\mathbb{Z}$, nên $NM \cap K = 6\mathbb{Z} \cap 4\mathbb{Z} = 12\mathbb{Z}$. Ngoài ra $M \cap K = 36\mathbb{Z}$, nên $N(M \cap K) = 12\mathbb{Z} + 36\mathbb{Z} = 12\mathbb{Z}$. Hai vế bằng nhau.
:::

::: answer chk:mdi-modular-law

1. Ánh xạ với $0 \mapsto 1$, $1 \mapsto 0$, $a \mapsto b$, $b \mapsto a$ và $c \mapsto c$ là một song ánh của $N_5$ đảo ngược thứ tự. Vậy nó là một đẳng cấu từ $N_5$ lên đối ngẫu của nó.
2. Ba đường thẳng khác nhau qua $0$, chẳng hạn các đường thẳng sinh bởi $(1, 0)$, $(0, 1)$ và $(1, 1)$, cùng với $\{0\}$ và $\mathbb{R}^2$. Hai đường thẳng bất kỳ trong số đó có giao là $\{0\}$ và sinh ra $\mathbb{R}^2$.
:::

::: answer chk:mdi-dedekind

1. Chứng minh cho $o = c \wedge b = 0$, $a \vee 0 = a$, $(a \vee c) \wedge b = b$ và $a \vee c = 1$. Vậy nó cho chính $N_5$: $0 < a < b < 1$ với $c$ ở cạnh ngắn.
2. Dàn có $0$, $1$ và ba phân hoạch có một khối gồm hai điểm. Hai phân hoạch bất kỳ trong ba phân hoạch này có giao là $0$ và hội là $1$. Vậy dàn là $M_3$: môđula và không phân phối.
:::

::: answer chk:mdi-transposition

1. Ước $m$ phủ $n$ khi và chỉ khi $m = np$ với một số nguyên tố $p$. Vậy một xích tối đại từ $1$ đến $n$ nhân thêm một số nguyên tố ở mỗi bước. Độ dài của nó là số thừa số nguyên tố của $n$. Khi đó $h(12) + h(10) = 3 + 2 = 5$ và $h(60) + h(2) = 4 + 1 = 5$.
2. Ở đây $a \wedge b = 0$ và $a \vee b = 1$. Ánh xạ $\varphi$ biến $0 \mapsto a$ và $b \mapsto 1$, còn $\psi$ biến $a \mapsto 0$ và $1 \mapsto b$.
:::

::: answer chk:mdi-birkhoff-criterion

1. Một phần bù $y$ của $x$ thỏa mãn $\gcd(x, y) = 1$ và $\operatorname{lcm}(x, y) = 60$. Phần bù duy nhất của $4$ là $15$, và phần bù duy nhất của $12$ là $5$. Ước $6$ không có phần bù: $\operatorname{lcm}(6, y) = 60$ đòi hỏi $4 \mid y$, và khi đó $\gcd(6, y) \ne 1$.
2. Các nhóm con chuẩn tắc là $1$, $\langle r^2 \rangle$, $\langle r \rangle$, $\langle s, r^2 \rangle$, $\langle rs, r^2 \rangle$ và $D_8$. Hai nhóm con bất kỳ trong ba nhóm con cấp $4$ có giao là $\langle r^2 \rangle$ và hội là $D_8$. Vậy năm nhóm con này lập thành $M_3$.
:::

::: answer chk:mdi-prime-ideals

1. Trong một xích, $a \vee b$ là $a$ hoặc $b$, nên mỗi lọc thực sự đều nguyên tố. Các lọc nguyên tố là $\{1, 2\}$ và $\{2\}$.
2. Không. $\operatorname{lcm}(4, 3) = 12$ nằm trong $\mathord{\uparrow} 6$, nhưng cả $4$ và $3$ đều không là bội của $6$.
:::

::: answer chk:mdi-representation

1. Với $100 = 2^2 5^2$, các phần tử bất khả quy đối với hội là các lũy thừa nguyên tố $2, 4, 5, 25$, như trong @ex:mdi-seventy-two. Chúng lập thành hai xích $2 < 4$ và $5 < 25$. Một tập dưới lấy một đoạn đầu của mỗi xích, nên có $3 \cdot 3 = 9$ tập dưới, bằng số ước của $100$.
2. Theo @prop:mdi-two-element, chúng tương ứng với các lọc nguyên tố. Theo @ex:mdi-n5-prime, các lọc nguyên tố là $\mathord{\uparrow} a = \{a, b, 1\}$ và $\mathord{\uparrow} c = \{c, 1\}$. Vậy có hai đồng cấu, $\chi_{\mathord{\uparrow} a}$ và $\chi_{\mathord{\uparrow} c}$.
:::

::: answer chk:mdi-free-distributive

1. Các phần tử là $x \wedge y < x, y < x \vee y$, và dàn là hình vuông $\mathbf{2} \times \mathbf{2}$.
2. $U(m) = \{\{1, 2\}, \{2, 3\}, \{1, 3\}, \{1, 2, 3\}\}$, nên $m = p_{\{1,2\}} \vee p_{\{2,3\}} \vee p_{\{1,3\}} \vee p_{\{1,2,3\}}$. Số hạng cuối cùng nằm dưới các số hạng khác.
:::

::: answer chk:mdi-next

1. $M_3$ là môđula và được sinh bởi ba nguyên tử của nó, nên nó là một ảnh đồng cấu của dàn môđula tự do trên ba phần tử sinh. Một ảnh đồng cấu của một dàn phân phối là phân phối (@exr:mdi-closure), và $M_3$ không phân phối (@sec:mdi-modular-law).
2. $d(9) - 2 = 286386577668298411128469151667598498812364$.
:::

## Bài tập

::: solution exr:mdi-chain
Trong một xích, hội là phần tử lớn hơn và giao là phần tử nhỏ hơn, nên xích là một dàn. Cả hai vế của @eq:mdi-d1 đối xứng theo $y$ và $z$, nên cho $y \le z$. Khi đó $x \wedge (y \vee z) = x \wedge z$, và $(x \wedge y) \vee (x \wedge z) = x \wedge z$, vì $x \wedge y \le x \wedge z$.
:::

::: solution exr:mdi-divisors
Cho $n = p_1^{e_1} \cdots p_k^{e_k}$. Một ước $a = p_1^{\alpha_1} \cdots p_k^{\alpha_k}$ ứng với bộ $(\alpha_1, \dots, \alpha_k)$ với $0 \le \alpha_i \le e_i$. Các số mũ của $\operatorname{lcm}(a, b)$ là các số mũ lớn hơn, và các số mũ của $\gcd(a, b)$ là các số mũ nhỏ hơn. Vậy ánh xạ này là một đẳng cấu lên tích của các xích $\{0, \dots, e_i\}$. Theo @exr:mdi-chain, mỗi xích là phân phối. Tích là phân phối theo quy nạp theo $k$, dùng @exr:mdi-closure cho tích của hai dàn.
:::

::: solution exr:mdi-identity
Cho $L$ là môđula. Vì $x \wedge z \le z$, luật môđula với $x \wedge z$ ở vị trí của $x$ chính là đồng nhất thức. Ngược lại, giả sử đồng nhất thức đúng, và cho $x \le z$. Khi đó $x \wedge z = x$, và đồng nhất thức trở thành $x \vee (y \wedge z) = (x \vee y) \wedge z$. Mathlib phát biểu tiêu chuẩn này dưới tên `isModularLattice_iff_inf_sup_inf_assoc`, với cùng đồng nhất thức.
:::

::: solution exr:mdi-chain-three
Viết $F_1 = \{1, 2\}$ và $F_2 = \{2\}$. Khi đó $\sigma(0) = \varnothing$, $\sigma(1) = \{F_1\}$ và $\sigma(2) = \{F_1, F_2\}$. Vậy ảnh là xích $\varnothing \subset \{F_1\} \subset \{F_1, F_2\}$, và tập con $\{F_2\}$ không nằm trong ảnh. Điều này phù hợp với @prop:mdi-finite-birkhoff: $J(\mathbf{3}) = \{1, 2\}$ là một xích, và các tập dưới của nó là $\varnothing$, $\{1\}$ và $\{1, 2\}$.
:::

::: solution exr:mdi-closure
Một dàn con có cùng các phép hội và giao, nên @eq:mdi-d1 vẫn đúng. Cho $f : D \to E$ là một đồng cấu lên $E$. Mọi $u, v, w \in E$ đều có dạng $f(x), f(y), f(z)$, và áp dụng $f$ vào @eq:mdi-d1 cho luật với $u, v, w$. Trong một tích, các phép toán tác động theo từng tọa độ, nên luật đúng theo từng tọa độ. Với các dàn môđula, các lập luận như vậy vẫn dùng được. Trong ảnh, nếu $f(x) \le f(z)$, hãy thay $x$ bằng $x \wedge z$; phần tử này có cùng ảnh và nằm dưới $z$.
:::

::: solution exr:mdi-sub-s3
Các nhóm con là $1$, ba nhóm con cấp $2$ sinh bởi các phép chuyển vị, $A_3$ cấp $3$, và $S_3$. Hai nhóm con khác nhau có cấp nguyên tố có giao là $1$. Cho $H$ là nhóm con mà hai nhóm con như vậy sinh ra. Nó chứa hai nhóm con khác nhau có cấp nguyên tố, nên nó có ít nhất $3$ phần tử. Một trong hai nhóm con đó có cấp $2$, nên $H$ có một phần tử cấp $2$. Cấp của $H$ chia hết $6$ và ít nhất là $3$. Nó không là $3$, vì một nhóm cấp $3$ không có phần tử cấp $2$. Vậy cấp lớn hơn $3$, tức là bằng $6$; vậy $H = S_3$. Vậy dàn gồm $1$, rồi bốn phần tử đứng cạnh nhau, rồi $S_3$. Mỗi xích có độ dài nhiều nhất là $2$, còn $N_5$ có một xích độ dài $3$. Vậy không có ngũ giác, và theo @thm:mdi-dedekind, dàn là môđula. Dàn không phân phối: với $T_1$, $T_2$, $T_3$ là các nhóm con cấp $2$, ta có $T_1 \wedge (T_2 \vee T_3) = T_1$, còn $(T_1 \wedge T_2) \vee (T_1 \wedge T_3) = 1$.
:::

::: solution exr:mdi-partitions
Mỗi khối của $a$ nằm trong một khối của $b$, nên $a < b$. Trong $a \vee c$, khối của $1$ chứa $2$, do $a$, và chứa $3$, do $c$, còn khối của $2$ chứa $4$, do $c$. Vậy $a \vee c$ là phân hoạch có một khối. Phân hoạch $b \vee c$ cũng vậy, vì nó nằm trên phân hoạch đó. Các phần giao của các khối của $a$ và $c$ là $\{1\}$, $\{2\}$, $\{3\}$ và $\{4\}$, và các phần giao của các khối của $b$ và $c$ cũng vậy. Vậy $a \wedge c$ và $b \wedge c$ là phân hoạch nhỏ nhất. Cùng với phân hoạch nhỏ nhất và phân hoạch lớn nhất, các phần tử này cho một dàn con đẳng cấu với $N_5$. Theo @thm:mdi-dedekind, dàn không là môđula.
:::

::: solution exr:mdi-prime-m3
Bản thân dàn $M_3$ là một trường hợp của khẳng định tổng quát, nên ta chứng minh khẳng định đó. Cho $P$ là một iđêan nguyên tố của $L$. Khi đó $0 \in P$, vì $P$ là một tập dưới khác rỗng, và $1 \notin P$, vì $P$ là thực sự. Vì $a \wedge b = 0$ nằm trong $P$, iđêan $P$ chứa $a$ hoặc $b$. Tương tự, nó chứa $a$ hoặc $c$, và nó chứa $b$ hoặc $c$. Vậy $P$ chứa hai trong ba phần tử $a$, $b$, $c$, chẳng hạn $a$ và $b$. Khi đó $a \vee b = 1$ nằm trong $P$, vì $P$ đóng đối với phép hội. Điều này sai, nên $L$ không có iđêan nguyên tố nào. Ví dụ, $\operatorname{Sub}(S_3)$ của @exr:mdi-sub-s3 không có iđêan nguyên tố nào.
:::

::: solution exr:mdi-boolean
Theo @prop:mdi-cancellation, mỗi phần tử chỉ có đúng một phần bù, nên $a \mapsto a'$ là một ánh xạ. Ta kiểm tra các tiên đề của @def:bool-algebra. Ta có $0 \ne 1$. Các luật giao hoán đúng trong mọi dàn. Hai luật phân phối đúng theo @prop:mdi-distributive-dual. Vì $0$ và $1$ là phần tử nhỏ nhất và phần tử lớn nhất, $a \vee 0 = a$ và $a \wedge 1 = a$. Cuối cùng, $a \vee a' = 1$ và $a \wedge a' = 0$ nói rằng $a'$ là một phần bù của $a$.
:::

::: solution exr:mdi-median
Theo luật phân phối thứ hai, $(x \vee y) \wedge (y \vee z) = y \vee (x \wedge z)$. Theo @eq:mdi-d1,
$$ \begin{aligned} (y \vee (x \wedge z)) \wedge (z \vee x) &= (y \wedge (z \vee x)) \vee (x \wedge z) \\ &= (y \wedge z) \vee (y \wedge x) \vee (x \wedge z) , \end{aligned} $$
vì $x \wedge z \le z \vee x$. Khi đó $m(x, x, y) = x \vee (x \wedge y) \vee (y \wedge x) = x$ theo luật hấp thụ.
:::

::: solution exr:mdi-count
Hàm `CountLattices` của gói thực hiện phép đếm. Với $n \ge 2$, nó liệt kê các tập sắp thứ tự có $n - 2$ phần tử nằm giữa một phần tử nhỏ nhất mới và một phần tử lớn nhất mới. Nó giữ lại một đại diện của mỗi lớp đẳng cấu bằng một mã chính tắc, và nó thử mỗi ứng viên như dưới đây.

```go file=examples/A14/lattices/modular.go region=count
p := withBounds(k, below)
t, ok := p.Tables()
if !ok {
    return
}
c := canonical(k, below)
if seen[c] {
    return
}
seen[c] = true
all++
if t.IsModular() {
    modular++
}
if t.IsDistributive() {
    distributive++
}
```

Số các dàn là $1, 1, 1, 2, 5, 15, 53, 222$. Trong số đó, $1, 1, 1, 2, 4, 8, 16, 34$ dàn là môđula và $1, 1, 1, 2, 3, 5, 8, 15$ dàn là phân phối. Có năm dàn với $5$ phần tử. Đó là xích, hình vuông $\mathbf{2} \times \mathbf{2}$ thêm một phần tử nhỏ nhất mới, hình vuông thêm một phần tử lớn nhất mới, $N_5$ và $M_3$. Mọi dàn trừ $N_5$ đều là môđula, và ba dàn đầu tiên là phân phối.
:::

::: solution exr:mdi-lean
Phát biểu thứ nhất là `sup_inf_assoc_of_le`. Với phát biểu thứ hai, luật môđula $(x \vee y) \wedge z = x \vee (y \wedge z)$ với $x \le z$ suy ra từ luật phân phối `inf_sup_right` và từ $x \wedge z = x$. Mathlib đã có instance này, dưới tên `DistribLattice.instIsModularLattice`, nên `inferInstance` cũng chứng minh được phát biểu thứ hai. Lời giải đã được kiểm tra với Lean 4.36.0 và Mathlib tại commit fc4f59e577f.

```lean
import Mathlib.Order.ModularLattice

example {α : Type*} [Lattice α] [IsModularLattice α] {x z : α} (y : α) (h : x ≤ z) :
    (x ⊔ y) ⊓ z = x ⊔ y ⊓ z :=
  sup_inf_assoc_of_le y h

example {α : Type*} [DistribLattice α] : IsModularLattice α :=
  ⟨fun {x} y {z} h => by rw [inf_sup_right, inf_eq_left.2 h]⟩
```
:::

::: solution exr:mdi-height-modular
Nếu $a < b$, một xích dài nhất từ $0$ đến $a$, tiếp theo là $b$, là một xích từ $0$ đến $b$, nên $h(a) < h(b)$. Giả sử $L$ không môđula. Theo @thm:mdi-dedekind, nó có một dàn con $o < a < b < i$ với một phần tử thứ năm $c$ như trong $N_5$. Khi đó @eq:mdi-height cho $h(a) + h(c) = h(i) + h(o)$ và $h(b) + h(c) = h(i) + h(o)$. Vậy $h(a) = h(b)$, điều này sai.
:::

::: solution exr:mdi-ideal-modular
Cho $I \subseteq K$ và $J$ là các iđêan. Theo @eq:mdi-modular-inequality trong $\mathcal{I}(L)$, $I \vee (J \cap K) \subseteq (I \vee J) \cap K$. Ngược lại, cho $x \in (I \vee J) \cap K$. Theo @eq:ltc-ideal-join, $x \le i \vee j$ với $i \in I$ và $j \in J$. Đặt $k = i \vee x$; phần tử này nằm trong $K$, vì $i \in I \subseteq K$. Khi đó $x \le (i \vee j) \wedge k$, và vì $i \le k$, luật môđula trong $L$ cho $(i \vee j) \wedge k = i \vee (j \wedge k)$. Ở đây $j \wedge k \in J \cap K$, vì cả hai iđêan đều là tập dưới. Vậy $x \in I \vee (J \cap K)$.
:::

::: solution exr:mdi-prime-embedding
Nếu $F$ có giao khác rỗng với $I$, với một phần tử chung $a$, và có giao khác rỗng với $J$, với một phần tử chung $b$, thì $a \wedge b$ nằm trong $F$ và trong $I \cap J$. Vậy $\varphi(I \cap J) = \varphi(I) \cap \varphi(J)$; bao hàm kia đúng vì $\varphi$ bảo toàn thứ tự. Nếu $F$ có giao khác rỗng với $I \vee J$, với một phần tử chung $x$, thì theo @eq:ltc-ideal-join, $x \le i \vee j$, nên $i \vee j \in F$. Vì $F$ nguyên tố, $i \in F$ hoặc $j \in F$. Vậy $\varphi(I \vee J) \subseteq \varphi(I) \cup \varphi(J)$. Ngược lại, $I$ và $J$ nằm trong $I \vee J$, nên một lọc có giao khác rỗng với $I$ hoặc với $J$ thì có giao khác rỗng với $I \vee J$. Vậy $\varphi(I \vee J) = \varphi(I) \cup \varphi(J)$.

Với tính đơn ánh, cho $I \ne J$, chẳng hạn $a \in I$ và $a \notin J$. Khi đó $\mathord{\uparrow} a$ rời nhau với $J$, vì $J$ là một tập dưới. Theo @thm:mdi-prime-ideal, có một iđêan nguyên tố $P \supseteq J$ với $a \notin P$. Theo @lem:mdi-prime-complement, phần bù của nó là một lọc nguyên tố. Lọc này chứa $a$ và rời nhau với $J$, nên nó nằm trong $\varphi(I)$ và không nằm trong $\varphi(J)$. Vậy $\mathcal{I}(L)$ đẳng cấu với một dàn con của một dàn các tập, và theo @exr:mdi-closure, nó là phân phối.

Nếu $L$ hữu hạn, ta không cần tiên đề chọn. Cho $a \in I$ và $a \notin J$. Theo @prop:mdi-finite-birkhoff, $a$ là hội của các phần tử bất khả quy đối với hội nằm dưới nó, với $a$ là phần tử nhỏ nhất khi không có phần tử nào như vậy. Nếu mọi phần tử đó đều nằm trong $J$, thì $a$ sẽ nằm trong $J$. Vậy có một phần tử bất khả quy đối với hội $j \le a$ không nằm trong $J$. Theo chứng minh của @prop:mdi-finite-birkhoff, lọc $\mathord{\uparrow} j$ là nguyên tố. Nó chứa $a \in I$, và nó rời nhau với $J$, vì $J$ là một tập dưới và $j \notin J$.
:::

::: solution exr:mdi-families
Các giá trị tại các điểm $1_S$ xác định một hàm Boole, và $f(1_\varnothing) = 0$; vậy $U(f)$ xác định $f$. Mỗi thành viên của $U(f)$ chứa một thành viên tối tiểu, và $U(f)$ là một tập trên. Vậy $U(f)$ là tập các tập khác rỗng chứa một thành viên của $M(f)$, và $M(f)$ xác định $f$. Họ $M(f)$ khác rỗng, các thành viên của nó khác rỗng, và không thành viên nào nằm trong một thành viên khác. Ngược lại, với một họ $\mathcal{M}$ như vậy, cho $f(1_S) = 1$ khi và chỉ khi $S$ chứa một thành viên của $\mathcal{M}$. Khi đó $f$ đơn điệu, $f(1_\varnothing) = 0$ và $f(1_{\{1, \dots, n\}}) = 1$, và $M(f) = \mathcal{M}$.

Với $n = 2$, các họ là $\{1\}$, $\{2\}$, $\{1, 2\}$ và cặp gồm $\{1\}$ và $\{2\}$. Với $n = 3$, có $7$ họ có một thành viên. Có $9$ họ có hai thành viên. Trong số đó, $3$ họ là các cặp điểm và $3$ họ là các cặp tập hai phần tử. Mỗi họ trong $3$ họ còn lại gồm một điểm và tập gồm hai điểm kia. Cuối cùng là $2$ họ có ba thành viên: ba điểm, và ba tập hai phần tử. Tổng cộng là $18$.
:::

::: hint exr:mdi-two-chains
Stanley nhắc lại rằng chứng minh của Birkhoff chỉ dùng luật môđula cho hai đồng nhất thức [@stanley1972, p. 203]. Với $a_1 \ge \dots \ge a_r$ trong một xích và $b_1 \le \dots \le b_r$ trong xích kia, hai đồng nhất thức đó là
$$ \begin{aligned} (a_1 \wedge b_1) \vee \dots \vee (a_r \wedge b_r) &= a_1 \wedge (b_1 \vee a_2) \wedge \dots \\ &\quad \wedge (b_{r-1} \vee a_r) \wedge b_r , \\ (b_1 \vee a_1) \wedge \dots \wedge (b_r \vee a_r) &= b_1 \vee (a_1 \wedge b_2) \vee \dots \\ &\quad \vee (a_{r-1} \wedge b_r) \vee a_r . \end{aligned} $$
Chứng minh chúng bằng quy nạp theo $r$. Sau đó làm theo chứng minh trong cuốn sách *Lattice Theory* của Birkhoff, các trang 65-66, mà Stanley dẫn.
:::
