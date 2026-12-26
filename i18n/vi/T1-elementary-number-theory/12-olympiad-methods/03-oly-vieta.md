---
title: Bước nhảy Vi-ét
source: content/T1-elementary-number-theory/12-olympiad-methods/03-oly-vieta.md
source_hash: "91f55dd0"
translator: agent
reviewed_by: ""
---

Phần mở đầu của chương đã biến một nghiệm của một phương trình thành một nghiệm nhỏ hơn bằng cách thay một nghiệm của một phương trình bậc hai bằng nghiệm còn lại. Hai nghiệm của $x^2 - sx + q = 0$ có tổng $s$ và tích $q$, nên một nghiệm cho ta nghiệm kia mà không cần giải phương trình.

::: definition def:oly-vieta-jump (Bước nhảy Vi-ét)
Cho $F(x, y) = x^2 - B(y) x + C(y)$, trong đó $B$ và $C$ là các đa thức với hệ số nguyên. Nếu $(x, y)$ là một nghiệm nguyên của $F(x, y) = 0$, thì
$$
x' = B(y) - x, \qquad \text{and} \qquad x' = C(y)/x \ \text{ if } x \neq 0 ,
$$
là nghiệm còn lại, và $(x', y)$ lại là một nghiệm nguyên. Bước đi từ $(x, y)$ tới $(x', y)$, hay cùng bước đó theo $y$, là một bước nhảy Vi-ét. Một phép xuống thang (@prop:dio-descent) dùng các bước nhảy như vậy được gọi là phương pháp **bước nhảy Vi-ét**.
:::

::: lean def:oly-vieta-jump
:::

Dạng thứ nhất của $x'$ cho thấy nó là một số nguyên. Dạng thứ hai chặn độ lớn và dấu của nó. Sau đây là bài toán ở phần mở đầu.

::: proposition prop:oly-imo1988 (IMO 1988, Bài 6)
Nếu $a$ và $b$ là các số nguyên dương và $k = (a^2 + b^2)/(ab + 1)$ là một số nguyên, thì $k$ là một số chính phương.
:::

::: proof
Giả sử $k$ không là số chính phương. Trong các nghiệm nguyên dương của $x^2 + y^2 = k(xy + 1)$, trong đó có $(a, b)$, chọn một nghiệm có $x + y$ nhỏ nhất, và do tính đối xứng, giả sử $x \geq y$. Nghiệm còn lại của $t^2 - ky \cdot t + (y^2 - k) = 0$ là
$$
x' = ky - x = \frac{y^2 - k}{x} .
$$
Nó khác 0, vì $y^2 \neq k$. Nếu $x' < 0$, thì $x'^2 + y^2 = k(x'y + 1) \leq 0$, điều này sai. Vậy $x' \geq 1$, và $x' < y^2/x \leq x$. Khi đó $(x', y)$ là một nghiệm nguyên dương với $x' + y < x + y$, trái với cách chọn $(x, y)$.
:::

Engel kể rằng không ai trong sáu thành viên của ban ra đề Úc giải được bài toán này, và có mười một học sinh đạt lời giải trọn vẹn tại kỳ thi [@engel1998]. Cùng phép xuống thang đó, xuất phát từ một nghiệm với thương $k = m^2$, kết thúc tại $(m, 0)$ hoặc $(0, m)$, như @fig:oly-vieta-descent cho thấy. Đọc ngược lại, mọi nghiệm đều đến từ $x_0 = 0$, $x_1 = m$ và $x_{i+1} = m^2 x_i - x_{i-1}$.

::: figure fig:oly-vieta-descent {fig=t1-oly-vieta-descent width=0.55}
Phép xuống thang cho $x^2 - kxy + y^2 = k$ với $k = 4$ và $k = 9$, trên thang lôgarit. Mỗi bước nhảy thay phần tử lớn hơn bằng nghiệm còn lại, nên đường đi cắt đường chéo $x = y$ ở mỗi bước. Với $k = 4$ nó đi từ $(21728, 5822)$ xuống $(8, 2)$, và với $k = 9$ từ $(18957, 2133)$ tới $(3, 27)$. Thêm một bước nhảy nữa cho một phần tử bằng 0.
:::

## Bộ ba Markov

Năm 1879 Markov nghiên cứu phương trình
$$
x^2 + y^2 + z^2 = 3xyz
$$
trong công trình của ông về dạng toàn phương [@markov1879; @markov1880]. Một nghiệm nguyên dương là một **bộ ba Markov**, và các phần tử của nó là các số Markov. Với $x$ và $y$ cố định, phương trình là một phương trình bậc hai theo $z$ với tổng hai nghiệm là $3xy$, nên $z \mapsto 3xy - z$ là một bước nhảy Vi-ét, và tương tự cho $x$ và $y$. Từ $(1, 1, 1)$ các bước nhảy cho $(1, 1, 2)$, rồi $(1, 2, 5)$, rồi $(1, 5, 13)$ và $(2, 5, 29)$.

::: theorem thm:oly-markov-tree (Cây Markov)
Viết một bộ ba Markov dưới dạng $x \leq y \leq z$. Nếu nó không là $(1, 1, 1)$ hay $(1, 1, 2)$, thì $x < y < z$, và bước nhảy $z \mapsto 3xy - z$ cho một bộ ba Markov có phần tử lớn nhất là $y < z$. Vậy mọi bộ ba Markov đều đến từ $(1, 1, 1)$ qua một chuỗi các bước nhảy Vi-ét.
:::

::: proof
Nếu $x = y$, thì $z^2 = x^2(3z - 2)$, nên $x \mid z$. Với $z = xw$ ta được $w^2 = 3xw - 2$, nên $w \mid 2$. Khi đó $w = 1$ cho $(1, 1, 1)$ và $w = 2$ cho $(1, 1, 2)$. Nếu $x < y = z$, thì $x^2 = y^2(3x - 2) \geq y^2$, điều này sai. Vậy $x < y < z$.

Các nghiệm của $f(t) = t^2 - 3xy \cdot t + x^2 + y^2$ là $z$ và $z' = 3xy - z = (x^2 + y^2)/z > 0$. Ta có $f(y) = x^2 - y^2(3x - 2) \leq x^2 - y^2 < 0$, nên $y$ nằm ngặt giữa hai nghiệm: $z' < y < z$. Bộ ba mới $x, z', y$ có phần tử lớn nhất là $y$. Lặp lại, phần tử lớn nhất giảm cho tới khi ta đến $(1, 1, 2)$ hoặc $(1, 1, 1)$, và $(1, 1, 2)$ nhảy tới $(1, 1, 1)$. Đảo ngược chuỗi ta chứng minh được khẳng định cuối.
:::

Từ $x < y < z$, các bước nhảy của $x$ và của $y$ cho $3yz - x > z$ và $3xz - y > z$. Vậy mỗi bộ ba khác ba bộ ba đầu tiên có một láng giềng nhỏ hơn và hai láng giềng lớn hơn, và các bộ ba tạo thành cây của @fig:oly-markov-tree. Các số Markov nhỏ hơn 1000 là 1, 2, 5, 13, 29, 34, 89, 169, 194, 233, 433, 610 và 985. Nhánh $(1, 5, 13), (1, 13, 34), \dots$ gồm các số Fibonacci, và nhánh $(2, 5, 29), (2, 29, 169), \dots$ gồm các số Pell.

::: figure fig:oly-markov-tree {fig=t1-oly-markov-tree width=1.0}
Cây Markov tới độ sâu 5. Sau $(1, 1, 1)$, $(1, 1, 2)$ và $(1, 2, 5)$, mỗi bộ ba $(x, y, z)$ có hai con $(x, z, 3xz - y)$ và $(y, z, 3yz - x)$. Nhánh thấp nhất giữ $x = 1$ và chứa các số Fibonacci có chỉ số lẻ.
:::

Năm 1913 Frobenius đặt giả thuyết rằng mỗi số Markov là phần tử lớn nhất của chỉ một bộ ba. Giả thuyết duy nhất này đến nay vẫn còn mở [@aigner2013]. @alg:oly-markov liệt kê cây bằng các bước nhảy, và phép kiểm thử so sánh nó với một phép tìm kiếm mọi bộ ba tới 200.

::: algorithm alg:oly-markov (Các bộ ba Markov tới một cận)
1. cho một cận $L$; bắt đầu một hàng đợi với $(1, 1, 1)$
2. khi hàng đợi chưa rỗng, lấy một bộ ba $(x, y, z)$ ra khỏi nó
3. | với mỗi bước nhảy tới $(3yz - x, y, z)$, $(x, 3xz - y, z)$, $(x, y, 3xy - z)$
4. | | sắp xếp bộ ba mới; nếu phần tử lớn nhất của nó không vượt quá $L$ và nó là mới, thêm nó vào hàng đợi
5. trả về các bộ ba đã gặp
:::

```go file=examples/T1/olympiad/olympiad.go region=markov
// Triple is a solution x <= y <= z of x^2 + y^2 + z^2 = 3xyz.
type Triple [3]int64

// Markov returns the Markov triples with largest entry at most limit. It
// starts at (1, 1, 1) and jumps each entry to its other root:
// z -> 3xy - z, and likewise for x and y. A jump that makes the largest
// entry larger leads to a child in the tree.
func Markov(limit int64) []Triple {
    sorted := func(x, y, z int64) Triple {
        t := Triple{x, y, z}
        slices.Sort(t[:])
        return t
    }
    seen := map[Triple]bool{{1, 1, 1}: true}
    queue := []Triple{{1, 1, 1}}
    for len(queue) > 0 {
        t := queue[0]
        queue = queue[1:]
        x, y, z := t[0], t[1], t[2]
        for _, u := range []Triple{
            sorted(3*y*z-x, y, z), sorted(x, 3*x*z-y, z), sorted(x, y, 3*x*y-z),
        } {
            if u[2] <= limit && !seen[u] {
                seen[u] = true
                queue = append(queue, u)
            }
        }
    }
    out := make([]Triple, 0, len(seen))
    for t := range seen {
        out = append(out, t)
    }
    slices.SortFunc(out, func(s, t Triple) int {
        return cmp.Or(cmp.Compare(s[2], t[2]), cmp.Compare(s[1], t[1]), cmp.Compare(s[0], t[0]))
    })
    return out
}
```

::: check chk:oly-vieta
1. Kiểm tra rằng $(27, 240)$ thỏa $x^2 + y^2 = k(xy + 1)$ với một số nguyên $k$, rồi nhảy xuống tới một phần tử bằng 0.
2. Tìm các con của $(5, 29, 433)$ trong cây Markov.
3. Chứng minh rằng một bộ ba Markov $(x, y, z)$ với $x \leq y \leq z$ có $\gcd(x, y) = 1$.
:::
