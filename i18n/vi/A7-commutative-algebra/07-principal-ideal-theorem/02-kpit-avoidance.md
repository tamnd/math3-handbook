---
title: "Tránh nguyên tố và độ cao"
source: content/A7-commutative-algebra/07-principal-ideal-theorem/02-kpit-avoidance.md
source_hash: "bab0c632"
translator: agent
reviewed_by: ""
---

Các vành là giao hoán và có đơn vị $1$. Các chứng minh trong chương này thường cần một phần tử của một iđêan nằm ngoài hữu hạn iđêan nguyên tố. **Bổ đề tránh nguyên tố** cho biết khi nào có một phần tử như vậy.

::: proposition prop:kpit-avoidance (Tránh nguyên tố)
Cho $\mathfrak{p}_1, \dots, \mathfrak{p}_n$ là các iđêan nguyên tố của một vành $A$, và $I$ là một iđêan với $I \subseteq \mathfrak{p}_1 \cup \dots \cup \mathfrak{p}_n$. Khi đó $I \subseteq \mathfrak{p}_i$ với một $i$ nào đó. Một cách tương đương, nếu $I \not\subseteq \mathfrak{p}_i$ với mọi $i$, thì có một $a \in I$ không nằm trong $\mathfrak{p}_i$ nào.
:::

::: proof
Ta chứng minh dạng thứ hai bằng quy nạp theo $n$. Với $n = 1$ không có gì phải chứng minh. Cho $n \ge 2$, và giả sử $I \not\subseteq \mathfrak{p}_i$ với mọi $i$. Áp dụng giả thiết quy nạp cho $n - 1$ iđêan nguyên tố khác $\mathfrak{p}_i$, ta có $a_i \in I$ không nằm trong $\mathfrak{p}_j$ nào với $j \neq i$. Nếu có một $a_i$ cũng nằm ngoài $\mathfrak{p}_i$ thì ta xong. Trái lại $a_i \in \mathfrak{p}_i$ với mọi $i$. Đặt
$$ a = a_1 + a_2 a_3 \cdots a_n \in I . $$
Tích $a_2 \cdots a_n$ nằm ngoài iđêan nguyên tố $\mathfrak{p}_1$, vì không thừa số nào nằm trong nó, còn $a_1 \in \mathfrak{p}_1$. Vậy $a \notin \mathfrak{p}_1$. Với $j \ge 2$, tích nằm trong $\mathfrak{p}_j$ còn $a_1$ thì không, nên $a \notin \mathfrak{p}_j$.
:::

::: lean prop:kpit-avoidance
:::

Chứng minh dùng việc các $\mathfrak{p}_i$ là nguyên tố. Với các iđêan không nguyên tố, khẳng định sai (@exr:kpit-avoidance-fails). @fig:kpit-avoidance minh họa hai trường hợp.

::: figure fig:kpit-avoidance {fig=a7-kpit-avoidance width=0.75}
Tránh nguyên tố. Một iđêan $I$ nằm trong hợp của ba iđêan nguyên tố thì nằm trong một trong số chúng. Trong (a), $I$ không nằm trong iđêan nào trong ba iđêan, nên nó không nằm trong hợp của chúng: một phần tử $a$ nào đó của $I$ tránh được tất cả. Trong (b), $I$ nằm trong $\mathfrak{p}_2$.
:::

## Độ cao của một iđêan

Chương 1 đã định nghĩa độ cao của một iđêan nguyên tố là cận trên đúng của độ dài các xích iđêan nguyên tố kết thúc tại nó (@def:prsp-height, @fig:kpit-height). Ta mở rộng định nghĩa này cho mọi iđêan.

::: figure fig:kpit-height {fig=a7-kpit-height width=0.6}
Độ cao của một iđêan nguyên tố $\mathfrak{p}$. Một xích $\mathfrak{p}_0 \subsetneq \mathfrak{p}_1 \subsetneq \mathfrak{p}_2 = \mathfrak{p}$ kết thúc tại $\mathfrak{p}$ có độ dài $2$, tức số bước. Xích $\mathfrak{p}_0' \subsetneq \mathfrak{p}$ bên trái có độ dài $1$. Độ cao là độ dài lớn nhất như vậy.
:::

::: definition def:kpit-ideal-height (Độ cao của một iđêan)
Cho $I$ là một iđêan của một vành $A$. **Độ cao của một iđêan** $I$ là
$$ \operatorname{ht}(I) = \inf \{ \operatorname{ht}(\mathfrak{p}) : \mathfrak{p} \text{ nguyên tố}, \ I \subseteq \mathfrak{p} \} , $$
một số $0, 1, 2, \dots$ hoặc $\infty$. Với $I = A$ tập này rỗng, và $\operatorname{ht}(A) = \infty$.
:::

::: lean def:kpit-ideal-height
:::

Nếu $\mathfrak{p} \subseteq \mathfrak{q}$ là các iđêan nguyên tố và $\mathfrak{p} \neq \mathfrak{q}$, thì một xích kết thúc tại $\mathfrak{p}$ kéo dài được bằng $\mathfrak{q}$, nên $\operatorname{ht}(\mathfrak{p}) \le \operatorname{ht}(\mathfrak{q})$. Do đó với một iđêan nguyên tố $I$, định nghĩa cho đúng độ cao của @def:prsp-height. Theo @prop:prsp-minimal-exist, mọi iđêan nguyên tố chứa $I$ đều chứa một iđêan nguyên tố tối tiểu trên $I$. Vậy có thể lấy cận dưới đúng trên các iđêan nguyên tố tối tiểu của $I$. Với một iđêan thực sự, cận dưới đúng là giá trị nhỏ nhất, vì một tập khác rỗng các giá trị $0, 1, \dots, \infty$ có phần tử bé nhất. Trong một vành Noether chỉ có hữu hạn iđêan nguyên tố tối tiểu trên $I$ (@thm:prsp-components và các nhận xét sau nó).

::: example ex:kpit-two-components (Hai thành phần)
Trong $P = k[x, y, z]$ trên một trường $k$, iđêan $I = (xy, xz)$ bằng $(x) \cap (y, z)$. Theo @cor:nlst-polynomial-dimension và @prop:nlst-catenary, các iđêan nguyên tố tối tiểu của nó là $(x)$, có độ cao $1$, và $(y, z)$, có độ cao $2$. Vậy $\operatorname{ht}(I) = 1$. Tập không điểm gồm một mặt phẳng và một đường thẳng, và độ cao nhìn thấy thành phần lớn hơn.
:::

Với các iđêan đơn thức của $k[x_1, \dots, x_n]$, ta đọc ngay được các iđêan nguyên tố tối tiểu. Một iđêan nguyên tố chứa một đơn thức thì chứa một trong các biến của đơn thức đó. Vậy một iđêan nguyên tố $\mathfrak{p} \supseteq I$ chứa iđêan nguyên tố $(T)$, trong đó $T$ là tập các biến nằm trong $\mathfrak{p}$, và $T$ có biến chung với mọi phần tử sinh. Do đó các iđêan nguyên tố tối tiểu của $I$ là các iđêan $(T)$ với các tập $T$ nhỏ nhất như vậy. Iđêan $(T)$ là nguyên tố, và vành thương của nó là một vành đa thức theo $n - |T|$ biến. Vậy $\operatorname{ht}((T)) = n - (n - |T|) = |T|$ theo @eq:nlst-height-dim.

::: algorithm alg:kpit-monomial-height (Các iđêan nguyên tố tối tiểu của một iđêan đơn thức)
Đầu vào: các đơn thức $m_1, \dots, m_r$ của $k[x_1, \dots, x_n]$. Đầu ra: các iđêan nguyên tố tối tiểu của $I = (m_1, \dots, m_r)$, và $\operatorname{ht}(I)$.

1. Duyệt các tập biến $T$ theo thứ tự cỡ tăng dần. Giữ lại $T$ khi nó chứa một biến của mỗi $m_j$ và không có tập nào đã giữ nằm trong nó.
2. Trả về các iđêan nguyên tố $(T)$ ứng với các tập đã giữ, và cỡ nhỏ nhất của một tập đã giữ làm $\operatorname{ht}(I)$.

Nếu có $m_j = 1$ thì $I$ là cả vành, không tập nào được giữ, và độ cao là $\infty$. Thuật toán thử cả $2^n$ tập, nên nó chỉ hợp với một số biến $n$ nhỏ.
:::

```go file=examples/A7/height/height.go region=monomial-height
supp := make([]uint, len(gens)) // the variables of each generator, as a bit mask
for g, e := range gens {
    for i, a := range e {
        if a > 0 {
            supp[g] |= 1 << i
        }
    }
}
masks := make([]uint, 0, 1<<n)
for s := uint(0); s < 1<<n; s++ {
    masks = append(masks, s)
}
sort.SliceStable(masks, func(i, j int) bool { return bits.OnesCount(masks[i]) < bits.OnesCount(masks[j]) })
var found []uint
for _, s := range masks { // the sets of variables by size
    covers := true
    for _, g := range supp {
        if g&s == 0 { // the prime of s does not contain this generator
            covers = false
            break
        }
    }
    minimal := true
    for _, t := range found {
        if t&s == t { // a smaller prime lies inside
            minimal = false
            break
        }
    }
    if covers && minimal {
        found = append(found, s)
    }
}
```

Các phép kiểm thử trong `examples/A7/height/height_test.go` tìm ra các iđêan nguyên tố tối tiểu $(x)$ và $(y, z)$ của @ex:kpit-two-components, và độ cao $2$ của $(xy, yz, xz)$.

## Độ cao và chiều

Bất đẳng thức của @prop:prsp-height-dim đúng cho mọi iđêan.

::: proposition prop:kpit-height-dim (Độ cao và chiều)
Với mọi iđêan thực sự $I$ của một vành $A$,
$$ \operatorname{ht}(I) + \dim A/I \le \dim A . $$ {#eq:kpit-height-dim}
:::

::: proof
Một xích $\mathfrak{q}_0 \subsetneq \dots \subsetneq \mathfrak{q}_s$ các iđêan nguyên tố của $A/I$ đến từ một xích $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_s$ các iđêan nguyên tố của $A$ chứa $I$. Khi đó $\dim A/\mathfrak{p}_0 \ge s$ và $\operatorname{ht}(I) \le \operatorname{ht}(\mathfrak{p}_0)$. Theo @prop:prsp-height-dim, $\operatorname{ht}(I) + s \le \operatorname{ht}(\mathfrak{p}_0) + \dim A/\mathfrak{p}_0 \le \dim A$. Lấy cận trên đúng trên mọi xích.
:::

::: lean prop:kpit-height-dim
:::

Trong một miền afin $A$ trên một trường, đẳng thức xảy ra. Thật vậy, @eq:nlst-height-dim cho $\operatorname{ht}(\mathfrak{p}) = \dim A - \dim A/\mathfrak{p}$ với mọi iđêan nguyên tố. Mọi xích iđêan nguyên tố của $A/I$ bắt đầu tại một iđêan nguyên tố chứa một iđêan nguyên tố tối tiểu $\mathfrak{p}$ của $I$. Vậy $\dim A/I$ là giá trị lớn nhất của $\dim A/\mathfrak{p}$, và $\operatorname{ht}(I)$ là giá trị nhỏ nhất của $\operatorname{ht}(\mathfrak{p})$, trên các $\mathfrak{p}$ này. Trong các vành khác, bất đẳng thức có thể ngặt. Trong $A = k[x, y, z]/(xy, xz)$, iđêan tối đại $\mathfrak{m} = (x - 1, y, z)$ nằm trên đường thẳng của @ex:kpit-two-components và không nằm trên mặt phẳng. Vậy $\operatorname{ht}(\mathfrak{m}) = 1$ và $\dim A/\mathfrak{m} = 0$, trong khi $\dim A = 2$.

::: check chk:kpit-avoidance
1. Trong $k[x, y]$, tìm một phần tử của $(x, y)$ không nằm trong iđêan nguyên tố nào trong số $(x)$, $(y)$ và $(x + y)$.
2. Tìm độ cao của iđêan $(x^2, xy)$ của $k[x, y]$.
:::
