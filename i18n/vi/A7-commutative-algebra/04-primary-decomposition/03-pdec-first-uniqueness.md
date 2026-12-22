---
title: "Định lý duy nhất thứ nhất"
source: content/A7-commutative-algebra/04-primary-decomposition/03-pdec-first-uniqueness.md
source_hash: "fc78355e"
translator: agent
reviewed_by: ""
---

Một phân tích có thể chứa phần thừa. Iđêan $(x^2, xy)$ cũng bằng $(x) \cap (x^2, y) \cap (x, y)^2$, và mảnh thứ ba không thêm gì. Trước hết ta bỏ phần thừa, rồi chứng minh rằng phần còn lại có các căn được xác định bởi iđêan.

## Phân tích tối tiểu

::: definition def:pdec-minimal-decomposition (Phân tích nguyên sơ tối tiểu)
Cho $I$ là một iđêan của một vành $A$. Một phân tích nguyên sơ của $I$ là một biểu diễn $I = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ trong đó mỗi $\mathfrak{q}_i$ là nguyên sơ. Nó là một **phân tích nguyên sơ tối tiểu** nếu

1. các căn $\operatorname{rad}(\mathfrak{q}_1), \dots, \operatorname{rad}(\mathfrak{q}_r)$ đôi một khác nhau, và
2. không $\mathfrak{q}_i$ nào chứa giao $\bigcap_{j \neq i} \mathfrak{q}_j$ của các iđêan còn lại, giao này bằng $A$ khi $r = 1$.
:::

::: lean def:pdec-minimal-decomposition
:::

Mọi phân tích nguyên sơ đều có thể làm cho tối tiểu. Theo @lem:pdec-intersection, các mảnh có cùng một căn giao nhau thành một iđêan nguyên sơ có cùng căn đó, nên ta thay chúng bằng giao của chúng. Sau đó, chừng nào còn một mảnh chứa giao của các mảnh khác, ta bỏ mảnh đó đi. Ở mỗi bước giao vẫn là $I$, và các căn vẫn đôi một khác nhau. Cùng với A4, @thm:noeth-lasker-noether, điều này cho ta:

::: proposition prop:pdec-minimal-exists (Phân tích tối tiểu tồn tại)
Trong một vành Noether, mọi iđêan $I \neq A$ đều có một phân tích nguyên sơ tối tiểu.
:::

::: lean prop:pdec-minimal-exists
:::

Vậy $(x^2, xy) = (x) \cap (x^2, y)$ là tối tiểu: các căn $(x)$ và $(x, y)$ khác nhau, $x \notin (x^2, y)$, và $y \notin (x)$. Trong $\mathbb{Z}$, phân tích $(360) = (8) \cap (9) \cap (5)$ của A4, @sec:noeth-primary là tối tiểu. Tổng quát hơn, theo A4, @prop:noeth-primary-z, các iđêan nguyên sơ khác không của $\mathbb{Z}$ là các $(p^e)$ với $p$ nguyên tố và $e \ge 1$. Một giao hữu hạn của các iđêan như vậy với các $p$ khác nhau được sinh bởi tích của các $p^e$. Vậy phân tích tối tiểu của $(n)$ với $n \ge 2$ chính là sự phân tích thành thừa số $n = p_1^{e_1} \cdots p_r^{e_r}$ dưới một dạng khác. @exr:pdec-integers làm trường hợp $n = 12$.

## Các căn được xác định

Các thương $(I : x)$ của @eq:pdec-colon nhận ra các căn. Trong một phân tích, căn của thương cho $x$ là giao của các $\mathfrak{p}_i$ với $x \notin \mathfrak{q}_i$.

::: theorem thm:pdec-first-uniqueness (Định lý duy nhất thứ nhất)
Cho $I = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ là một phân tích nguyên sơ tối tiểu, với $\mathfrak{p}_i = \operatorname{rad}(\mathfrak{q}_i)$. Khi đó $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ đúng là các iđêan nguyên tố nằm trong số các iđêan $\operatorname{rad}(I : x)$ với $x \in A$. Vậy tập $\{\mathfrak{p}_1, \dots, \mathfrak{p}_r\}$, và số $r$, chỉ phụ thuộc vào $I$.
:::

::: proof
Một phần tử $a$ thỏa $ax \in I$ đúng khi $ax \in \mathfrak{q}_i$ với mọi $i$. Vậy $(I : x) = \bigcap_i (\mathfrak{q}_i : x)$. Căn của một giao hữu hạn là giao của các căn, và @lem:pdec-colon-primary cho căn của mỗi $(\mathfrak{q}_i : x)$. Do đó
$$ \operatorname{rad}(I : x) = \bigcap_{i \,:\, x \notin \mathfrak{q}_i} \mathfrak{p}_i . $$ {#eq:pdec-radical-colon}
Ở đây một giao rỗng được hiểu là $A$.

Giả sử $\operatorname{rad}(I : x) = \mathfrak{p}$ là nguyên tố. Khi đó $\mathfrak{p} \neq A$, nên giao trong @eq:pdec-radical-colon lấy trên một tập $T \neq \emptyset$. Nếu $\mathfrak{p}$ không chứa $\mathfrak{p}_i$ nào với $i \in T$, ta có thể chọn $a_i \in \mathfrak{p}_i \setminus \mathfrak{p}$ với mỗi $i \in T$. Tích của chúng nằm trong mọi $\mathfrak{p}_i$ với $i \in T$, do đó nằm trong $\mathfrak{p}$, và điều này mâu thuẫn với tính nguyên tố của $\mathfrak{p}$. Vậy $\mathfrak{p} \supseteq \mathfrak{p}_i$ với một $i \in T$ nào đó. Ngoài ra $\mathfrak{p} \subseteq \mathfrak{p}_i$, nên $\mathfrak{p} = \mathfrak{p}_i$.

Ngược lại, cố định $i$. Theo phần 2 của @def:pdec-minimal-decomposition, có một $x_i \in \bigcap_{j \neq i} \mathfrak{q}_j$ với $x_i \notin \mathfrak{q}_i$. Trong @eq:pdec-radical-colon chỉ còn lại chỉ số $i$, nên $\operatorname{rad}(I : x_i) = \mathfrak{p}_i$.
:::

::: lean thm:pdec-first-uniqueness
:::

@exr:pdec-first-uniqueness viết ra các bước. Chứng minh không dùng điều kiện dây chuyền nào. Tính tối tiểu là cần thiết: trong phân tích thừa ở trên, căn $(x, y)$ xuất hiện hai lần.

Điều này thực hiện lời hứa của A4, @sec:noeth-primary. Bản thân các mảnh không nhất thiết được xác định, như @eq:pdec-opening-a cho thấy. Các iđêan nguyên tố $\mathfrak{p}_i$ được gọi là các iđêan nguyên tố *thuộc về* $I$. Trên một vành Noether, @sec:pdec-associated tìm ra chúng như các iđêan nguyên tố liên kết của môđun $A/I$.

::: example ex:pdec-colon-xy (Các thương của $(x^2, xy)$)
Cho $I = (x^2, xy)$ trong $k[x, y]$. Với một đơn thức $m = x^a y^b$, thương là
$$ (I : m) = \begin{cases} I & \text{nếu } a = b = 0, \\ (x) & \text{nếu } a = 0, \ b \ge 1, \\ (x, y) & \text{nếu } a = 1, \ b = 0, \\ A & \text{nếu } a \ge 2 \text{ hoặc } a, b \ge 1 . \end{cases} $$
Các căn là $(x)$, $(x)$, $(x, y)$ và $A$. Các iđêan nguyên tố trong số đó là $(x)$ và $(x, y)$, các căn của @eq:pdec-opening. @fig:pdec-colon cho thấy các thương ứng với các đơn thức bậc không quá $3$.
:::

::: figure fig:pdec-colon {fig=a7-pdec-colon width=0.7}
Đơn thức $x^a y^b$ nằm tại $(a, b)$, được tô màu theo căn của $(I : x^a y^b)$ với $I = (x^2, xy)$. Căn $(x)$ xuất hiện trên trục đứng, còn $(x, y)$ xuất hiện tại điểm $x$, chính là phần tử $x_i$ trong chứng minh ứng với thành phần $(x^2, y)$. Mọi đơn thức khác đều nằm trong $I$ và cho $A$.
:::

Trong $\mathbb{Z}$, lấy $I = (12) = (4) \cap (3)$. Khi đó $\operatorname{rad}(12 : 3) = \operatorname{rad}(4) = (2)$ và $\operatorname{rad}(12 : 4) = (3)$, còn $\operatorname{rad}(12 : 1) = (6)$ không nguyên tố.

## Thương cho đơn thức

Với một iđêan đơn thức, các thương cho đơn thức là các iđêan đơn thức, và chúng dễ tính. Cho $I = (g_1, \dots, g_s)$ là một iđêan đơn thức của $k[x_1, \dots, x_n]$ (A4, @def:noeth-monomial-ideal) và $m$ là một đơn thức. Một đơn thức $u$ thỏa $um \in I$ đúng khi có một $g_j$ chia hết $um$, theo A4, @lem:noeth-monomial-membership. Điều đó xảy ra khi $g_j / \gcd(g_j, m)$ chia hết $u$. Theo phần 2 của cùng bổ đề đó, một đa thức $f$ nằm trong $(I : m)$ đúng khi mọi hạng tử của nó nằm trong đó. Vậy
$$ (I : m) = \left( \frac{g_1}{\gcd(g_1, m)}, \dots, \frac{g_s}{\gcd(g_s, m)} \right) . $$ {#eq:pdec-monomial-colon}

::: algorithm alg:pdec-colon (Thương cho một đơn thức)
Đầu vào: các vectơ số mũ của các phần tử sinh $g_1, \dots, g_s$ của một iđêan đơn thức $I$, và của một đơn thức $m$. Đầu ra: các phần tử sinh tối tiểu của $(I : m)$.

1. Với mỗi $j$, lập $h_j = g_j / \gcd(g_j, m)$. Số mũ của $x_i$ trong $h_j$ là số lớn hơn trong hai số $0$ và hiệu của số mũ của $x_i$ trong $g_j$ trừ số mũ trong $m$.
2. Bỏ mỗi $h_j$ chia hết cho một $h_l$ khác, giữ một bản cho các phần tử bằng nhau, như trong A4, @alg:noeth-minimal-generators.
3. Trả về phần còn lại. Phần tử sinh duy nhất $1$ có nghĩa là $m \in I$ và $(I : m) = A$.
:::

```go file=examples/A7/primdec/primdec.go region=colon
q := make([]Mono, len(I))
for j, g := range I {
    h := make(Mono, len(g))
    for i := range g {
        h[i] = max(g[i]-m[i], 0) // the exponent of x_i in g / gcd(g, m)
    }
    q[j] = h
}
return Minimalize(q) // a generator 1 means that m lies in I and (I : m) = (1)
```

Phép thử của gói dùng @thm:pdec-first-uniqueness làm một phép kiểm tra. Nó giữ lại các iđêan nguyên tố trong số các $\operatorname{rad}(I : m)$ với các đơn thức $m$ chia hết bội chung nhỏ nhất của các phần tử sinh. Đó là các iđêan nguyên tố của phân tích trong @sec:pdec-computing, và @exr:pdec-monomial-witness chứng tỏ rằng các $m$ này là đủ.

::: check chk:pdec-first-uniqueness
1. Có phải $(12) = (4) \cap (6)$ là một phân tích nguyên sơ trong $\mathbb{Z}$ không?
2. Tìm $((x^3, y) : x^2)$ và căn của nó.
3. Làm cho $(x) \cap (x^2, y) \cap (x^2, y + x)$ trở thành tối tiểu.
:::
