---
title: "Dàn phân phối tự do"
source: content/A14-lattices-universal-algebra/02-modular-distributive-lattices/08-mdi-free-distributive.md
source_hash: "e23fc1aa"
translator: agent
reviewed_by: ""
---

Lấy $n$ chữ cái và lập mọi biểu thức mà các phép hội và giao dựng được từ chúng. Trong một dàn phân phối, nhiều biểu thức trong số này chỉ cùng một phần tử, và chỉ còn lại hữu hạn phần tử. Mục này đếm các phần tử đó, với sự trợ giúp của các hàm Boole đơn điệu.

::: definition def:mdi-free-distributive (Dàn phân phối tự do) {lean="none: Mathlib at commit fc4f59e577f has no free distributive lattice; planned for Math3/A14/Ch02ModularDistributive.lean"}
Cho $n \ge 1$. Một **dàn phân phối tự do** trên $n$ phần tử sinh là một dàn phân phối $\operatorname{FD}(n)$ với các phần tử $x_1, \dots, x_n$ có tính chất sau. Cho $D$ là một dàn phân phối, và cho $d_1, \dots, d_n \in D$. Khi đó chỉ có đúng một đồng cấu $h : \operatorname{FD}(n) \to D$ sao cho $h(x_i) = d_i$ với mỗi $i$.
:::

Các đồng cấu trong định nghĩa là các đồng cấu dàn (@def:ltc-homomorphism), và chúng không nhất thiết bảo toàn phần tử nhỏ nhất hay phần tử lớn nhất. Vì lý do này, mô hình dưới đây bỏ đi hai hàm hằng. Vậy $\operatorname{FD}(n)$ có $d(n) - 2$ phần tử chứ không phải $d(n)$, trong đó $d(n)$ là số Dedekind được định nghĩa ở dưới.

Hai dàn phân phối tự do trên $n$ phần tử sinh thì đẳng cấu với nhau. Cho $E$, với các phần tử $y_1, \dots, y_n$, là một dàn phân phối tự do khác. Khi đó có các đồng cấu $h : \operatorname{FD}(n) \to E$ và $k : E \to \operatorname{FD}(n)$ với $h(x_i) = y_i$ và $k(y_i) = x_i$. Cả ánh xạ $k \circ h$ và ánh xạ đồng nhất đều biến mỗi $x_i$ thành $x_i$, nên theo tính duy nhất, $k \circ h$ là ánh xạ đồng nhất. Tương tự, $h \circ k$ là ánh xạ đồng nhất. Còn phải tìm một mô hình.

::: definition def:mdi-monotone (Hàm Boole đơn điệu) {lean="none: Mathlib at commit fc4f59e577f has Monotone for functions on Fin n → Bool, not a named class of Boolean functions; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Một hàm Boole $f : \{0, 1\}^n \to \{0, 1\}$ (@def:bool-function) là một **hàm Boole đơn điệu** khi $u \le v$ theo mọi tọa độ kéo theo $f(u) \le f(v)$.
:::

Các hàm đơn điệu của $n$ biến, với thứ tự và các phép toán lấy tại từng điểm, lập thành một dàn phân phối. Thật vậy, $\{0, 1\}$ là một dàn phân phối, và các luật đúng tại từng điểm. Một hàm đơn điệu là hàm hằng trừ khi $f(0, \dots, 0) = 0$ và $f(1, \dots, 1) = 1$. Cho $A_n$ là tập các hàm đơn điệu không phải hàm hằng. Nó là một dàn con, và nó chứa các phép chiếu $p_i(u) = u_i$. Với một tập khác rỗng $S \subseteq \{1, \dots, n\}$, cho $p_S$ là giao của các $p_i$ với $i \in S$. Vậy $p_S(u) = 1$ khi và chỉ khi $u_i = 1$ với mọi $i \in S$. Cho $1_S$ là điểm có $1$ ở các vị trí của $S$ và $0$ ở các vị trí còn lại. Với $f \in A_n$ đặt
$$ U(f) = \{S \ne \varnothing : f(1_S) = 1\} . $$
Vì $f$ đơn điệu, $S \in U(f)$ và $S \subseteq T$ kéo theo $T \in U(f)$.

::: proposition prop:mdi-free-distributive (Dàn phân phối tự do) {lean="none: Mathlib at commit fc4f59e577f has no free distributive lattice; planned for Math3/A14/Ch02ModularDistributive.lean"}
Dàn $A_n$ với các phép chiếu $p_1, \dots, p_n$ là một dàn phân phối tự do trên $n$ phần tử sinh. Vậy số phần tử của $\operatorname{FD}(n)$ bằng số hàm Boole đơn điệu của $n$ biến, không kể hai hàm hằng.
:::

::: proof
Trước hết, mỗi $f \in A_n$ là hội của các $p_S$ với $S \in U(f)$. Tập $U(f)$ khác rỗng, vì nó chứa $\{1, \dots, n\}$. Nếu $f(u) = 1$, cho $S$ là tập các vị trí mà tại đó $u_i = 1$. Khi đó $S \ne \varnothing$, vì $f(0, \dots, 0) = 0$, nên $S \in U(f)$ và $p_S(u) = 1$. Nếu $p_S(u) = 1$ với ít nhất một $S \in U(f)$, thì $1_S \le u$, nên $f(u) \ge f(1_S) = 1$.

Bây giờ cho $D$ là một dàn phân phối với các phần tử $d_1, \dots, d_n$. Cho $d_S$ là giao của các $d_i$ với $i \in S$, và định nghĩa
$$ h(f) = \bigvee_{S \in U(f)} d_S . $$
Khi đó $h(p_i) = d_i$, vì $U(p_i)$ là tập các $S$ với $i \in S$, và $d_S \le d_i$ với mọi $S$ như vậy. Vì $U(f \vee g) = U(f) \cup U(g)$, ta có $h(f \vee g) = h(f) \vee h(g)$. Vì $U(f \wedge g) = U(f) \cap U(g)$, luật phân phối, áp dụng cho các hội hữu hạn, cho
$$ h(f) \wedge h(g) = \bigvee_{S \in U(f), \, T \in U(g)} d_S \wedge d_T = \bigvee_{S \in U(f), \, T \in U(g)} d_{S \cup T} . $$
Mỗi $S \cup T$ nằm trong $U(f) \cap U(g)$, và mỗi $R \in U(f) \cap U(g)$ xuất hiện dưới dạng $R \cup R$. Vậy vế phải là $h(f \wedge g)$, và $h$ là một đồng cấu. Cho $k$ là một đồng cấu bất kỳ với $k(p_i) = d_i$. Khi đó $k(p_S) = d_S$, và theo đoạn thứ nhất, $k(f) = \bigvee_{S \in U(f)} k(p_S) = h(f)$. Vậy $h$ là duy nhất.
:::

Vậy dàn phân phối tự do là hữu hạn. *Số Dedekind* $d(n)$ là số tất cả các hàm Boole đơn điệu của $n$ biến, kể cả hai hàm hằng. Các giá trị đầu tiên là
$$ d(0), \dots, d(4) = 2, 3, 6, 20, 168 , $$
và $\operatorname{FD}(n)$, không kể các hàm hằng, có $d(n) - 2 = 1, 4, 18, 166$ phần tử với $n = 1, \dots, 4$. Gói tìm các số này bằng cách thử tất cả $2^{2^n}$ hàm Boole.

```go file=examples/A14/lattices/monotone.go region=monotone
var out []uint64
for f := range uint64(1) << (1 << n) {
    if IsMonotoneBool(n, f) {
        out = append(out, f)
    }
}
return out
```

::: example ex:mdi-free-three (Ba phần tử sinh)
Với $n = 3$, viết $x$, $y$, $z$ cho các phép chiếu và $xy$ cho $x \wedge y$. Xếp $18$ phần tử của $\operatorname{FD}(3)$ theo số điểm mà tại đó chúng nhận giá trị $1$. Có $1$ phần tử với một điểm như vậy, là $xyz$. Có $3$ phần tử với hai điểm, chẳng hạn $xy$, và $3$ phần tử với ba điểm, chẳng hạn $x(y \vee z)$. Có $4$ phần tử với bốn điểm, cụ thể là $x$, $y$, $z$ và trung vị $m = xy \vee yz \vee zx = (x \vee y)(y \vee z)(z \vee x)$. Cuối cùng là $3$ phần tử với năm điểm, chẳng hạn $x \vee yz$, $3$ phần tử với sáu điểm, chẳng hạn $x \vee y$, và $1$ phần tử với bảy điểm, là $x \vee y \vee z$. @fig:mdi-free3 vẽ dàn này.
:::

::: figure fig:mdi-free3 {fig=a14-mdi-free3 width=0.83}
Dàn phân phối tự do trên ba phần tử sinh $x$, $y$, $z$, với $18$ phần tử. Viết liền nhau nghĩa là lấy giao, và $m$ là trung vị $xy \vee yz \vee zx$. Các hàng lần lượt chứa các phần tử có $1$ đến $7$ điểm nhận giá trị $1$.
:::

::: check chk:mdi-free-distributive

1. Liệt kê bốn phần tử của $\operatorname{FD}(2)$, và vẽ dàn đó.
2. Viết trung vị $m$ dưới dạng $\bigvee_{S \in U(m)} p_S$, và liệt kê $U(m)$.
:::
