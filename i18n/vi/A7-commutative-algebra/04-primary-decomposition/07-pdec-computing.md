---
title: "Tính các phân tích"
source: content/A7-commutative-algebra/04-primary-decomposition/07-pdec-computing.md
source_hash: "26d91b5e"
translator: agent
reviewed_by: ""
---

Với các iđêan đơn thức của $k[x_1, \dots, x_n]$, ta có thể tìm một phân tích bằng tay, hoặc bằng một chương trình ngắn. Một đồng nhất thức làm toàn bộ công việc.

## Tách một phần tử sinh

::: proposition prop:pdec-monomial (Tách một đơn thức)
Cho $I$ là một iđêan đơn thức của $k[x_1, \dots, x_n]$, và $u$, $v$ là các đơn thức không có biến chung. Viết $(I, u)$ cho iđêan $I + (u)$. Khi đó
$$ (I, uv) = (I, u) \cap (I, v) . $$ {#eq:pdec-split}
:::

::: proof
Tích $uv$ nằm trong cả hai iđêan ở vế phải, điều này cho một chiều bao hàm. Cả ba iđêan đều là iđêan đơn thức. Theo A4, @lem:noeth-monomial-membership, một đa thức nằm trong một iđêan đơn thức đúng khi mọi hạng tử của nó nằm trong đó. Vậy chỉ cần xét một đơn thức $w$ nằm trong cả hai iđêan ở vế phải. Nếu $w \in I$ thì xong. Trái lại, theo phần 1 của cùng bổ đề đó, $u$ chia hết $w$ và $v$ chia hết $w$. Vì $u$ và $v$ không có biến chung, $uv$ chia hết $w$, và $w \in (I, uv)$.
:::

::: lean prop:pdec-monomial
:::

@exr:pdec-monomial yêu cầu bạn viết chi tiết. Để dùng đồng nhất thức này, lấy một phần tử sinh tối tiểu $m$ của $I$ có từ hai biến trở lên. Viết $m = uv$, với $u = x_i^{a}$ là lũy thừa đầy đủ của một biến của $m$. Khi đó $I = (I, u) \cap (I, v)$, và cả hai iđêan mới đều lớn hơn $I$, vì $u$ và $v$ là ước thực sự của $m$. Lặp lại với mỗi iđêan mới. Mọi phần tử sinh xuất hiện đều chia hết bội chung nhỏ nhất $L$ của các phần tử sinh của $I$, và mỗi bước đưa thêm ít nhất một ước của $L$ vào iđêan. Vậy một nhánh có số bước không vượt quá số ước của $L$. Mỗi bước tạo ra hai iđêan, nên toàn bộ quá trình dừng. Quá trình kết thúc với các iđêan sinh bởi các lũy thừa của biến.

::: lemma lem:pdec-monomial-pieces (Iđêan sinh bởi các lũy thừa của biến)
Trong $A = k[x_1, \dots, x_n]$, cho $\mathfrak{q} = (x_{i_1}^{a_1}, \dots, x_{i_s}^{a_s})$ với các biến đôi một khác nhau và mọi $a_j \ge 1$.

1. Iđêan $\mathfrak{q}$ là nguyên sơ, với căn $\mathfrak{p} = (x_{i_1}, \dots, x_{i_s})$.
2. Nếu $J_1, \dots, J_t$ là các iđêan đơn thức và không $J_l$ nào nằm trong $\mathfrak{q}$ thì $J_1 \cap \dots \cap J_t$ không nằm trong $\mathfrak{q}$.
:::

::: proof
Một đơn thức nằm trong $\mathfrak{q}$ đúng khi số mũ của nó theo một $x_{i_j}$ nào đó ít nhất là $a_j$. Với phần 2, chọn các đơn thức $w_l \in J_l$ nằm ngoài $\mathfrak{q}$. Bội chung nhỏ nhất của chúng nằm trong mọi $J_l$. Số mũ của nó theo $x_{i_j}$ là số mũ lớn nhất của $x_{i_j}$ trong các $w_l$, số này nhỏ hơn $a_j$. Vậy nó nằm ngoài $\mathfrak{q}$.

Với phần 1, căn chứa mỗi $x_{i_j}$, và $\mathfrak{p}$ là nguyên tố, nên $\operatorname{rad}(\mathfrak{q}) = \mathfrak{p}$. Cho $B$ là vành đa thức theo các biến còn lại. Mọi $f$ đều có dạng $f_0 + f_1$ với $f_0 \in B$ và $f_1 \in \mathfrak{p}$. Lớp của $f_1$ lũy linh modulo $\mathfrak{q}$, vì $\mathfrak{p}^N \subseteq \mathfrak{q}$ khi $N$ đủ lớn. Các đơn thức nằm ngoài $\mathfrak{q}$ theo các biến của $\mathfrak{p}$ lập thành một cơ sở của $A/\mathfrak{q}$ như một $B$-môđun. Vậy $A/\mathfrak{q}$ tự do trên miền nguyên $B$, và nếu $f_0 \neq 0$ thì $f_0 g \in \mathfrak{q}$ buộc $g \in \mathfrak{q}$. Bây giờ cho $f \notin \mathfrak{p}$, nên $f_0 \neq 0$, và cho $fg \in \mathfrak{q}$. Khi đó $f_0 g \equiv -f_1 g$, nên $f_0^N g \equiv (-f_1)^N g \equiv 0$ modulo $\mathfrak{q}$, và $g \in \mathfrak{q}$. Vậy mọi ước của không modulo $\mathfrak{q}$ đều nằm trong $\mathfrak{p}$ và lũy linh.
:::

::: lean lem:pdec-monomial-pieces
:::

Các mảnh tại các lá không nhất thiết tối tiểu. Một lá có thể chứa một lá khác, và nhiều lá có thể có chung một căn. Vì vậy ta dọn dẹp, như trong @sec:pdec-first-uniqueness.

::: algorithm alg:pdec-monomial (Một phân tích tối tiểu bằng cách tách)
Đầu vào: các vectơ số mũ của các phần tử sinh của một iđêan đơn thức $I$ với $I \neq 0$ và $I \neq A$, của $A = k[x_1, \dots, x_n]$. Đầu ra: một phân tích nguyên sơ tối tiểu của $I$, cùng với căn của mỗi thành phần.

1. Đặt các phần tử sinh tối tiểu của $I$ vào một danh sách các iđêan cần tách.
2. Lấy một iđêan $J$ khỏi danh sách. Nếu mỗi phần tử sinh tối tiểu của $J$ là lũy thừa của một biến, giữ $J$ làm một lá.
3. Trái lại, cho $m$ là một phần tử sinh tối tiểu có từ hai biến trở lên, $x_i$ là biến đầu tiên của nó, $u = x_i^{a}$ là lũy thừa đầy đủ của $x_i$ trong nó, và $v = m/u$. Đặt các phần tử sinh tối tiểu của $(J, u)$ và của $(J, v)$ vào danh sách. Quay lại bước 2 chừng nào danh sách còn khác rỗng.
4. Bỏ mỗi lá chứa một lá khác, giữ một bản cho các lá bằng nhau.
5. Nhóm các lá theo các biến xuất hiện trong chúng, và lấy giao của mỗi nhóm. Mỗi giao là một thành phần, với căn sinh bởi các biến đó.
:::

```go file=examples/A7/primdec/primdec.go region=monomial
todo := [][]Mono{Minimalize(I)}
var pieces [][]Mono
for len(todo) > 0 {
    J := todo[len(todo)-1]
    todo = todo[:len(todo)-1]
    k := slices.IndexFunc(J, func(g Mono) bool { return len(support([]Mono{g})) >= 2 })
    if k < 0 {
        pieces = append(pieces, J) // only powers of variables: J is a leaf
        continue
    }
    m := J[k]
    i := support([]Mono{m})[0] // the first variable of m
    u := make(Mono, len(m))    // u = x_i^{m_i}
    u[i] = m[i]
    v := slices.Clone(m) // v = m / u, prime to u
    v[i] = 0
    todo = append(todo, with(J, u), with(J, v)) // J = (J, u) ∩ (J, v)
}
```

Đầu ra là một phân tích nguyên sơ tối tiểu. Các lá giao nhau bằng $I$ theo @eq:pdec-split, và bước 4 không làm đổi giao. Các lá là nguyên sơ theo phần 1 của @lem:pdec-monomial-pieces, nên mỗi nhóm giao nhau thành một iđêan nguyên sơ theo @lem:pdec-intersection, và các căn đôi một khác nhau. Giả sử một thành phần chứa giao của các thành phần khác. Khi đó mọi lá $\mathfrak{q}$ trong nhóm của nó sẽ chứa một giao của các lá thuộc các nhóm khác. Theo phần 2 của @lem:pdec-monomial-pieces, $\mathfrak{q}$ sẽ chứa một trong các lá đó, điều mà bước 4 đã loại trừ.

::: algorithm alg:pdec-associated (Iđêan nguyên tố liên kết từ phân tích)
Đầu vào: một iđêan đơn thức $I$ với $I \neq 0$ và $I \neq A$. Đầu ra: các iđêan nguyên tố liên kết của $A/I$, mỗi iđêan được đánh dấu là cô lập hay nhúng.

1. Chạy @alg:pdec-monomial và liệt kê các căn của các thành phần.
2. Đánh dấu một căn là nhúng khi nó chứa thực sự một căn khác trong danh sách, và là cô lập trong trường hợp còn lại.
:::

```go file=examples/A7/primdec/primdec.go region=associated
comps := Decompose(I)
ass := make([]Prime, len(comps))
for j, c := range comps {
    ass[j].Vars = c.Prime // the radical of a component: these depend only on I
    for _, d := range comps {
        if len(d.Prime) < len(c.Prime) && subset(d.Prime, c.Prime) {
            ass[j].Embedded = true // it strictly contains another associated prime
        }
    }
}
return ass
```

Theo @prop:pdec-ass-decomposition, danh sách này là $\operatorname{Ass}(A/I)$, và theo @prop:pdec-isolated-minimal, các iđêan cô lập là các iđêan nguyên tố tối tiểu của $I$, tức là đầu ra của @alg:prsp-components.

## Ba ví dụ

::: example ex:pdec-three-examples (Ba iđêan đơn thức)
1. Xét $I = (x^2, xy)$. Phần tử sinh $xy$ tách thành $u = x$, $v = y$, cho $(x^2, xy, x) = (x)$ và $(x^2, xy, y) = (x^2, y)$. Cả hai đều là lá, với các căn $(x)$ và $(x, y)$. Đây là @eq:pdec-opening, và $\operatorname{Ass}(A/I) = \{(x), (x, y)\}$ với $(x, y)$ là nhúng.
2. Xét $I = (x^2, xy, y^3)$. Cùng phép tách đó cho các lá $(x, y^3)$ và $(x^2, y)$. Chúng có chung căn $(x, y)$, nên bước 5 lấy giao của chúng, và kết quả chính là $I$. Vậy $I$ là nguyên sơ, đúng như @prop:pdec-maximal-radical dự đoán. Hai lá là bất khả quy, nên $I$ là giao của hai iđêan bất khả quy nhưng chỉ có một thành phần nguyên sơ.
3. Xét $I = (xy, xz, yz)$ trong $k[x, y, z]$. Phép tách $xy$ cho $(x, yz)$ và $(y, xz)$. Hai iđêan này lại tách thành $(x, y)$, $(x, z)$, $(x, y)$ và $(y, z)$ (@fig:pdec-tree). Bước 4 bỏ bản thứ hai của $(x, y)$, và
$$ (xy, xz, yz) = (x, y) \cap (x, z) \cap (y, z) . $$ {#eq:pdec-three-lines}
Cả ba iđêan nguyên tố đều cô lập. Tập không điểm là hợp của ba trục tọa độ (@fig:pdec-three-lines).
:::

::: figure fig:pdec-tree {fig=a7-pdec-tree width=0.85}
Cây tách của $(xy, xz, yz)$. Một nút $J$ có phần tử sinh $uv$ tách thành các nút con $(J, u)$ và $(J, v)$, mỗi nút đã bỏ các phần tử sinh thừa. Bốn lá được sinh bởi các biến, và lá $(x, y)$ xuất hiện hai lần.
:::

::: figure fig:pdec-three-lines {fig=a7-pdec-three-lines width=0.55}
Tập không điểm của $(xy, xz, yz)$ trong $\mathbb{R}^3$: ba trục tọa độ. Mỗi trục là tập không điểm của một thành phần của @eq:pdec-three-lines, chẳng hạn trục $z$ là tập không điểm của $(x, y)$.
:::

@fig:pdec-staircase cho thấy phép tách của $(x^2, xy)$ trên các cầu thang, cùng với lựa chọn khác $(x, y)^2$ tại gốc tọa độ.

::: figure fig:pdec-staircase {fig=a7-pdec-staircase width=0.95}
Các cầu thang trong $k[x, y]$, với đơn thức $x^a y^b$ tại $(a, b)$ và các đơn thức của mỗi iđêan được tô bóng. Từ trái sang phải: $(x)$, $(x^2, y)$, $(x, y)^2$, và $(x^2, xy)$. Vùng cuối cùng là phần chung của vùng thứ nhất với vùng thứ hai, và cũng là phần chung của vùng thứ nhất với vùng thứ ba.
:::

## Ngoài đơn thức

Với một iđêan không phải đơn thức, @eq:pdec-split có thể sai. Với $I = (x + y)$, $u = x$ và $v = y$, vế trái là $(x + y, x^2)$ còn vế phải là $(x, y)$. Vậy một phân tích cần thêm công cụ. Chương 13 tính giao và phép khử của các iđêan của $k[x_1, \dots, x_n]$ bằng cơ sở Gröbner. Các thương iđêan suy ra từ đó, vì với $f \neq 0$, $(I : f) = \{g : fg \in I \cap (f)\}$ là iđêan $I \cap (f)$ chia cho $f$. Các thuật toán cho phân tích đầy đủ được xây dựng trên các bước này, và chúng vượt ra ngoài phạm vi quyển sách.

::: check chk:pdec-computing
1. Tách $(x^2 y, y^2)$ bằng @alg:pdec-monomial.
2. Tìm $\operatorname{Ass}(k[x, y]/(x^2 y, y^2))$ và đánh dấu các iđêan nguyên tố nhúng.
3. Vì sao @eq:pdec-split sai khi $u = x$ và $v = x$?
:::
