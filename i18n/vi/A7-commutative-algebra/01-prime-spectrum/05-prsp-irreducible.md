---
title: "Tập bất khả quy và điểm tổng quát"
source: content/A7-commutative-algebra/01-prime-spectrum/05-prsp-irreducible.md
source_hash: "937a69d0"
translator: agent
reviewed_by: ""
---

Cho $A = k[x, y]/(xy)$, vành của hai trục tọa độ. Phổ của nó là hợp của hai tập đóng $V(\bar{x})$ và $V(\bar{y})$, tức là trục $y$ và trục $x$. Một đường thẳng không vỡ ra theo cách này, và mục này tìm ra sự khác biệt ấy ở các iđêan nguyên tố.

::: definition def:prsp-irreducible (Không gian bất khả quy và thành phần bất khả quy)
Một không gian tôpô $X$ được gọi là một **không gian tôpô bất khả quy** nếu $X$ khác rỗng và $X$ không là hợp của hai tập con đóng đều khác $X$. Một tập con của $X$ là bất khả quy khi nó bất khả quy với tôpô của một tập con. Một **thành phần bất khả quy** của $X$ là một tập con bất khả quy không nằm trong tập con bất khả quy nào lớn hơn.
:::

::: lean def:prsp-irreducible
:::

Lấy phần bù, ta thấy $X$ bất khả quy đúng khi $X \ne \emptyset$ và hai tập mở khác rỗng bất kỳ của $X$ đều giao nhau. Khi đó mọi tập mở khác rỗng đều trù mật. Một điểm đơn lẻ là bất khả quy. Mặt phẳng $\mathbb{R}^2$ với tôpô thông thường không bất khả quy, vì hai đĩa nhỏ có thể không giao nhau.

Hai sự kiện phục vụ cho cả mục này.

1. Nếu $Y$ bất khả quy thì bao đóng $\overline{Y}$ của nó cũng vậy. Thật vậy, cho $\overline{Y} = F_1 \cup F_2$ với $F_1$ và $F_2$ đóng. Khi đó $Y = (Y \cap F_1) \cup (Y \cap F_2)$, nên $Y$ nằm trong, chẳng hạn, $F_1$, và khi đó $\overline{Y} \subseteq F_1$.
2. Hợp của một xích khác rỗng $(Y_j)$ gồm các tập con bất khả quy là bất khả quy. Cho $\bigcup_j Y_j \subseteq F_1 \cup F_2$ với $F_1$ và $F_2$ đóng. Mỗi $Y_j$ nằm trong $F_1$ hoặc trong $F_2$. Nếu có $Y_k \not\subseteq F_1$, thì mọi $Y_j \supseteq Y_k$ nằm trong $F_2$, và mọi $Y_j \subseteq Y_k$ cũng vậy. Vậy hợp nằm trong $F_1$ hoặc trong $F_2$.

Theo sự kiện 2 và bổ đề Zorn, mỗi tập con bất khả quy nằm trong một thành phần bất khả quy, nên $X$ là hợp của các thành phần của nó. Theo sự kiện 1, mỗi thành phần là đóng.

::: definition def:prsp-generic-point (Điểm tổng quát)
Cho $Z$ là một tập con đóng của một không gian tôpô. Một điểm $z \in Z$ được gọi là một **điểm tổng quát** của $Z$ nếu bao đóng của $\{z\}$ là $Z$.
:::

::: lean def:prsp-generic-point
:::

Theo sự kiện 1, một tập có điểm tổng quát thì bất khả quy. Trong $\mathbb{R}^2$ chỉ các điểm đơn lẻ có điểm tổng quát. Trong một phổ, mọi tập đóng bất khả quy đều có một điểm tổng quát, và chỉ một.

::: theorem thm:prsp-irreducible (Iđêan nguyên tố và tập đóng bất khả quy)
Cho $A$ là một vành. Một tập con đóng $Z$ của $\operatorname{Spec} A$ là bất khả quy đúng khi $Z = V(\mathfrak{p})$ với một iđêan nguyên tố $\mathfrak{p}$. Khi đó $\mathfrak{p} = I(Z)$, và $\mathfrak{p}$ là điểm tổng quát duy nhất của $Z$. Vậy $\mathfrak{p} \mapsto V(\mathfrak{p})$ là một song ánh từ $\operatorname{Spec} A$ đến tập các tập con đóng bất khả quy của $\operatorname{Spec} A$.
:::

::: proof
Theo @eq:prsp-closure-point, $V(\mathfrak{p})$ là bao đóng của điểm $\mathfrak{p}$, nên theo sự kiện 1 nó bất khả quy, và $\mathfrak{p}$ là một điểm tổng quát của nó.

Ngược lại, cho $Z$ là một tập đóng bất khả quy, và đặt $P = I(Z)$. Khi đó $P \neq A$, vì $Z \neq \emptyset$. Cho $fg \in P$. Mọi điểm của $Z$ đều chứa $fg$, nên $Z \subseteq V(fg) = V(f) \cup V(g)$ theo @prop:prsp-closed-sets. Vậy $Z$ là hợp của các tập đóng $Z \cap V(f)$ và $Z \cap V(g)$. Vì $Z$ bất khả quy, một trong hai tập ấy là $Z$, chẳng hạn $Z \subseteq V(f)$. Khi đó $f$ triệt tiêu trên $Z$, nên $f \in P$. Do đó $P$ là nguyên tố. Vì $Z$ đóng, $Z = V(I(Z)) = V(P)$ theo @thm:prsp-correspondence.

Nếu $\mathfrak{q}$ là một điểm tổng quát của $Z = V(\mathfrak{p})$, thì $V(\mathfrak{q}) = V(\mathfrak{p})$. Cả hai đều là iđêan căn, nên $\mathfrak{q} = \mathfrak{p}$ theo @thm:prsp-correspondence. Điều này chứng minh tính duy nhất và $\mathfrak{p} = I(Z)$, và song ánh suy ra từ đó.
:::

::: lean thm:prsp-irreducible
:::

Vậy một điểm của $\operatorname{Spec} A$ cũng chính là một tập đóng bất khả quy. Điểm $(p)$ của $\operatorname{Spec}\mathbb{Z}[x]$ đại diện cho thớ trên $p$, điểm $(x^2 + 1)$ cho đường cong, và $(0)$ cho toàn bộ mặt.

## Iđêan nguyên tố tối tiểu

Một iđêan nguyên tố $\mathfrak{p}$ của $A$ được gọi là một **iđêan nguyên tố tối tiểu** nếu không có iđêan nguyên tố nào của $A$ nằm thực sự trong $\mathfrak{p}$. Tổng quát hơn, một iđêan nguyên tố là tối tiểu trên một iđêan $I$ nếu nó chứa $I$ và không có iđêan nguyên tố nhỏ hơn nào chứa $I$. Các iđêan nguyên tố tối tiểu trên $I$ là các iđêan nguyên tố tối tiểu của $A/I$, được đọc ngược lại trong $A$.

::: proposition prop:prsp-minimal-exist (Mọi iđêan nguyên tố đều chứa một iđêan nguyên tố tối tiểu)
Cho $I$ là một iđêan của $A$ và $\mathfrak{p}$ là một iđêan nguyên tố chứa $I$. Khi đó $\mathfrak{p}$ chứa một iđêan nguyên tố tối tiểu trên $I$. Đặc biệt, mọi iđêan nguyên tố của $A$ đều chứa một iđêan nguyên tố tối tiểu của $A$.
:::

::: proof
Gọi $\Sigma$ là tập các iđêan nguyên tố $\mathfrak{q}$ với $I \subseteq \mathfrak{q} \subseteq \mathfrak{p}$, sắp thứ tự theo bao hàm ngược. Nó chứa $\mathfrak{p}$. Cho $(\mathfrak{q}_j)$ là một xích khác rỗng trong $\Sigma$, và đặt $\mathfrak{q} = \bigcap_j \mathfrak{q}_j$. Nó chứa $I$ và không chứa $1$. Cho $ab \in \mathfrak{q}$ với $a \notin \mathfrak{q}$, chẳng hạn $a \notin \mathfrak{q}_k$. Khi đó $b \in \mathfrak{q}_k$, nên $b$ nằm trong mỗi $\mathfrak{q}_j \supseteq \mathfrak{q}_k$. Mỗi $\mathfrak{q}_j \subseteq \mathfrak{q}_k$ không chứa $a$, nên nó chứa $b$. Do đó $b \in \mathfrak{q}$, và $\mathfrak{q}$ là nguyên tố. Nó là một cận của xích trong $\Sigma$. Theo bổ đề Zorn, $\Sigma$ có một phần tử tối đại theo thứ tự ngược, đó là một iđêan nguyên tố tối tiểu trên $I$ nằm trong $\mathfrak{p}$.
:::

::: lean prop:prsp-minimal-exist
:::

::: corollary cor:prsp-minimal-components (Iđêan nguyên tố tối tiểu và thành phần bất khả quy)
Các thành phần bất khả quy của $\operatorname{Spec} A$ là các tập $V(\mathfrak{p})$ với các iđêan nguyên tố tối tiểu $\mathfrak{p}$ của $A$, và các điểm tổng quát của chúng là các iđêan nguyên tố tối tiểu. Tương tự, các thành phần bất khả quy của $V(I)$ là các tập $V(\mathfrak{p})$ với các iđêan nguyên tố $\mathfrak{p}$ tối tiểu trên $I$.
:::

::: proof
Các thành phần là đóng và bất khả quy, nên theo @thm:prsp-irreducible mỗi thành phần có dạng $V(\mathfrak{p})$ với một iđêan nguyên tố $\mathfrak{p}$. Vì $V(\mathfrak{p}) \subseteq V(\mathfrak{q})$ đúng khi $\mathfrak{q} \subseteq \mathfrak{p}$, tập $V(\mathfrak{p})$ là tối đại trong các tập đóng bất khả quy đúng khi $\mathfrak{p}$ là tối tiểu. Mỗi tập bất khả quy nằm trong bao đóng của nó, vốn bất khả quy. Vậy các tập bất khả quy tối đại là các tập đóng bất khả quy tối đại. Với $V(I)$, áp dụng điều này cho $A/I$ cùng với @prop:prsp-functorial.
:::

::: lean cor:prsp-minimal-components
:::

Vì mọi iđêan nguyên tố đều chứa một iđêan nguyên tố tối tiểu, @cor:prsp-radical-primes cho $\operatorname{nil}(A) = \bigcap \mathfrak{p}$ lấy trên các iđêan nguyên tố tối tiểu $\mathfrak{p}$.

::: example ex:prsp-axes (Hai trục tọa độ)
Cho $A = k[x, y]/(xy)$. Các iđêan nguyên tố của nó là ảnh của các iđêan nguyên tố của $k[x, y]$ chứa $xy$, tức là các iđêan nguyên tố chứa $x$ hoặc $y$. Mọi iđêan nguyên tố như vậy đều chứa $(x)$ hoặc $(y)$, và cả hai đều nguyên tố. Vậy các iđêan nguyên tố tối tiểu của $A$ là $(\bar{x})$ và $(\bar{y})$. Các thành phần của $\operatorname{Spec} A$ là $V(\bar{x})$, trục $y$, và $V(\bar{y})$, trục $x$, với các điểm tổng quát $(\bar{x})$ và $(\bar{y})$ (@fig:prsp-axes). Căn lũy linh là $(x) \cap (y) = (xy)$ theo môđun $(xy)$, tức là $0$, nên $A$ rút gọn.
:::

::: figure fig:prsp-axes {fig=a7-prsp-axes width=0.85}
$\operatorname{Spec} k[x, y]/(xy)$, được vẽ qua các điểm thực của nó. Nó có hai thành phần bất khả quy, trục $y$ là $V(\bar{x})$ và trục $x$ là $V(\bar{y})$, với các điểm tổng quát $(\bar{x})$ và $(\bar{y})$, được vẽ như các đám mây dọc theo các đường thẳng. Chúng gặp nhau tại điểm đóng $(\bar{x}, \bar{y})$.
:::

Cùng phương pháp này áp dụng được cho mọi iđêan sinh bởi các đơn thức. Cho $I = (xy, xz)$ trong $k[x, y, z]$. Một iđêan nguyên tố chứa $xy$ và $xz$ đúng khi nó chứa $x$, hoặc chứa $y$ và $z$. Vậy các iđêan nguyên tố tối tiểu trên $I$ là $(x)$ và $(y, z)$, một mặt phẳng và một đường thẳng, và $\operatorname{rad}(I) = (x) \cap (y, z) = (xy, xz)$.

## Iđêan nguyên tố tối tiểu của một iđêan đơn thức

Cho $I$ sinh bởi các đơn thức $m_1, \dots, m_r$ trong $k[x_1, \dots, x_n]$, không đơn thức nào bằng $1$. Giá của $m_j$ là tập các biến xuất hiện trong nó. Với một tập biến $T$, iđêan $(x_i : i \in T)$ là nguyên tố, vì thương theo nó là một vành đa thức theo các biến còn lại, một miền nguyên.

Một iđêan nguyên tố $\mathfrak{p}$ chứa $m_j$ đúng khi nó chứa một biến thuộc giá của $m_j$. Vậy nếu $\mathfrak{p} \supseteq I$, thì tập $T$ các biến nằm trong $\mathfrak{p}$ giao mọi giá, và $(x_i : i \in T) \subseteq \mathfrak{p}$. Do đó các iđêan nguyên tố tối tiểu trên $I$ là các iđêan $(x_i : i \in T)$ với các tập $T$ giao mọi giá và tối tiểu với tính chất này. Các tập này là các phủ đỉnh tối tiểu của siêu đồ thị có các cạnh là các giá.

::: algorithm alg:prsp-components (Các iđêan nguyên tố tối tiểu của một iđêan đơn thức)
Đầu vào: các vectơ số mũ của các đơn thức $m_1, \dots, m_r$ theo $n$ biến. Đầu ra: các iđêan nguyên tố tối tiểu trên $I = (m_1, \dots, m_r)$, dưới dạng các tập biến $T$.

1. Nếu có $m_j$ bằng $1$, không trả về iđêan nguyên tố nào, vì $I = (1)$.
2. Tính giá của mỗi $m_j$.
3. Duyệt các tập con $T$ của $\{1, \dots, n\}$ theo thứ tự kích thước. Giữ lại $T$ khi nó giao mọi giá và không chứa tập nào đã giữ trước đó.
4. Trả về các tập đã giữ.
:::

Một phủ nhỏ hơn nằm trong $T$ sẽ đến sớm hơn, nên các tập được giữ là các phủ tối tiểu. Lượt chạy kiểm tra $2^n$ tập con, phù hợp với $n$ nhỏ. Chương trình lưu các tập biến dưới dạng mặt nạ bit.

```go file=examples/A7/spec/spec.go region=components
var supports []uint
for _, m := range gens {
    var s uint // the variables that occur in the generator m
    for i, e := range m {
        if e > 0 {
            s |= 1 << i
        }
    }
    if s == 0 {
        return nil // a generator 1: the ideal is the whole ring
    }
    supports = append(supports, s)
}
var kept []uint
for size := 0; size <= n; size++ {
    for S := uint(0); S < 1<<n; S++ {
        if bits.OnesCount(S) != size {
            continue
        }
        covers := true // (x_i : i in S) contains every generator
        for _, s := range supports {
            if s&S == 0 {
                covers = false
                break
            }
        }
        smaller := false // S contains a cover found before, so its prime is not minimal
        for _, T := range kept {
            if T&S == T {
                smaller = true
                break
            }
        }
        if covers && !smaller {
            kept = append(kept, S)
        }
    }
}
```

Các phép kiểm thử kiểm tra $(xy, xz)$, $(xy)$, $(x^2, xy)$ và $(xy, yz, xz)$. Iđêan cuối có ba iđêan nguyên tố tối tiểu $(x, y)$, $(x, z)$ và $(y, z)$, là ba trục tọa độ của không gian.

@fig:prsp-spec-plane gom các điểm của $\operatorname{Spec} k[x, y]$ với một trường đóng đại số $k$: các điểm đóng, các điểm tổng quát của các đường cong bất khả quy, và điểm tổng quát $(0)$ của mặt phẳng. Chương 6 chứng minh rằng không có điểm nào khác.

::: figure fig:prsp-spec-plane {fig=a7-prsp-spec-plane width=0.85}
$\operatorname{Spec} k[x, y]$ với một trường đóng đại số $k$. Các điểm đóng $(x - a, y - b)$ là các điểm của mặt phẳng. Mỗi đường cong bất khả quy $f = 0$ có một điểm tổng quát $(f)$, được vẽ như một đám mây dọc theo nó. Điểm tổng quát $(0)$ của mặt phẳng không nằm trong tập đóng thực sự nào.
:::

::: pitfall
Các hình vẽ thực có thể gây hiểu lầm. Trong $\mathbb{R}[x, y]$ tập $V(x^2 + y^2)$ là bất khả quy, với điểm tổng quát $(x^2 + y^2)$, nhưng điểm thực duy nhất của nó là gốc tọa độ. Nó còn chứa các điểm đóng như $(x - 1, y^2 + 1)$. Và $V(x^2 + y^2 + 1)$ không có điểm thực nào, nhưng nó không rỗng.
:::

::: check chk:prsp-irreducible
1. $\operatorname{Spec}\mathbb{Z}/12$ có bất khả quy không? Tìm các thành phần của nó.
2. Tìm các iđêan nguyên tố tối tiểu trên $(x^2 y, x y^3)$ trong $k[x, y]$.
3. Tìm điểm tổng quát của $V(y - x^2)$ trong $\operatorname{Spec}\mathbb{C}[x, y]$, và một điểm đóng của nó.
:::
