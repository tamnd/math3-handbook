---
title: Bộ ba Pythagore
source: content/T1-elementary-number-theory/09-diophantine/02-dio-pythagoras.md
source_hash: "84c666f7"
translator: agent
reviewed_by: ""
---

::: definition def:dio-pythagorean-triple (Bộ ba Pythagore)
Một bộ ba Pythagore là một bộ ba $(a, b, c)$ gồm các số nguyên dương với $a^2 + b^2 = c^2$. Theo định lý Pythagore, đây là các tam giác vuông có cạnh nguyên.
:::

::: lean def:dio-pythagorean-triple
:::

Nếu $(a, b, c)$ là một bộ ba, thì $(ka, kb, kc)$ cũng vậy với mỗi $k \geq 1$. Ngược lại, nếu $d$ chia hết hai trong ba số $a$, $b$, $c$, thì $d^2$ chia hết bình phương của số thứ ba, nên $d$ chia hết số thứ ba. Vậy ta có thể chia cho ước chung và đưa về trường hợp sau.

::: definition def:dio-primitive (Bộ ba nguyên thủy)
Một bộ ba Pythagore $(a, b, c)$ là một **bộ ba Pythagore nguyên thủy** nếu $\gcd(a, b) = 1$. Khi đó cũng có $\gcd(a, c) = \gcd(b, c) = 1$.
:::

::: lean def:dio-primitive
:::

Trong một bộ ba nguyên thủy, $a$ và $b$ không cùng chẵn. Chúng cũng không cùng lẻ, vì khi đó $a^2 + b^2 \equiv 2 \pmod 4$ sẽ là một số chính phương. Vậy có đúng một cạnh góc vuông chẵn, và $c$ lẻ. Ta viết cạnh góc vuông lẻ trước.

::: theorem thm:dio-pythagorean (Các bộ ba nguyên thủy)
Các bộ ba Pythagore nguyên thủy $(a, b, c)$ với $b$ chẵn chính là
$$
a = m^2 - n^2, \qquad b = 2mn, \qquad c = m^2 + n^2,
$$
trong đó $m > n > 0$ là các số nguyên nguyên tố cùng nhau và khác tính chẵn lẻ. Các cặp $(m, n)$ khác nhau cho các bộ ba khác nhau.
:::

::: proof
Cho $(a, b, c)$ nguyên thủy với $b$ chẵn. Khi đó $c - a$ và $c + a$ chẵn, và
$$
\left(\frac b2\right)^2 = \frac{c + a}{2} \cdot \frac{c - a}{2} .
$$
Đặt $u = (c + a)/2$ và $v = (c - a)/2$. Một ước chung của $u$ và $v$ chia hết $u + v = c$ và $u - v = a$, nên $\gcd(u, v) = 1$. Hai số nguyên dương nguyên tố cùng nhau có tích là một số chính phương thì đều là số chính phương, theo tính duy nhất của phân tích. Vậy $u = m^2$ và $v = n^2$ với $m > n > 0$ và $\gcd(m, n) = 1$. Khi đó $c = m^2 + n^2$, $a = m^2 - n^2$ và $b = 2mn$. Vì $c$ lẻ, $m$ và $n$ khác tính chẵn lẻ.

Ngược lại, cho $m$ và $n$ như đã nêu. Đẳng thức $(m^2 - n^2)^2 + (2mn)^2 = (m^2 + n^2)^2$ cho một bộ ba, và $a$ lẻ. Nếu một số nguyên tố $p$ chia hết $a$ và $c$, thì $p$ lẻ và chia hết $2m^2 = c + a$ và $2n^2 = c - a$, nên $p$ chia hết $m$ và $n$. Điều này không thể xảy ra, nên bộ ba là nguyên thủy. Cuối cùng $m^2 = (c + a)/2$ và $n^2 = (c - a)/2$ khôi phục $m$ và $n$ từ bộ ba.
:::

::: lean thm:dio-pythagorean
:::

Các cặp $(2, 1)$, $(3, 2)$, $(4, 1)$, $(4, 3)$, $(5, 2)$ cho $(3, 4, 5)$, $(5, 12, 13)$, $(15, 8, 17)$, $(7, 24, 25)$ và $(21, 20, 29)$. Cặp $(3, 1)$ bị loại: nó cho $(8, 6, 10)$, gấp đôi $(4, 3, 5)$.

## Các điểm hữu tỉ trên đường tròn

Chia $a^2 + b^2 = c^2$ cho $c^2$ ta được một điểm $(a/c, b/c)$ có tọa độ hữu tỉ trên đường tròn đơn vị $x^2 + y^2 = 1$. Vậy các bộ ba tương ứng với các điểm hữu tỉ của đường tròn. Có thể tìm các điểm này bằng hình học. Đường tròn có điểm hữu tỉ $(-1, 0)$. Một đường thẳng qua điểm đó với hệ số góc hữu tỉ $t$ cắt đường tròn tại thêm một điểm nữa, và điểm đó là hữu tỉ (@fig:dio-rational-circle).

::: figure fig:dio-rational-circle {fig=t1-dio-rational-circle width=0.45}
Đường thẳng qua $(-1, 0)$ với hệ số góc $t = 1/2$ cắt lại đường tròn đơn vị tại $(3/5, 4/5)$. Điểm này cho bộ ba $(3, 4, 5)$.
:::

::: proposition prop:dio-rational-circle (Các điểm hữu tỉ của đường tròn)
Các điểm của $x^2 + y^2 = 1$ có tọa độ hữu tỉ là $(-1, 0)$ và
$$
\left( \frac{1 - t^2}{1 + t^2}, \frac{2t}{1 + t^2} \right), \qquad t \in \mathbb{Q} .
$$
:::

::: proof
Thay $y = t(x + 1)$ vào $x^2 + y^2 = 1$. Khi đó $x^2 - 1 + t^2 (x + 1)^2 = 0$, tức là $(x + 1)\bigl((1 + t^2) x - (1 - t^2)\bigr) = 0$. Nghiệm $x = -1$ là điểm đã biết, và nghiệm kia là $x = (1 - t^2)/(1 + t^2)$, với $y = t(x + 1) = 2t/(1 + t^2)$. Chúng hữu tỉ nếu $t$ hữu tỉ. Ngược lại, nếu $(x, y) \neq (-1, 0)$ là một điểm hữu tỉ, thì $x \neq -1$, và hệ số góc $t = y/(x + 1)$ là hữu tỉ và dẫn trở lại $(x, y)$.
:::

Với $t = n/m$, điểm đó là $\bigl((m^2 - n^2)/(m^2 + n^2), 2mn/(m^2 + n^2)\bigr)$, lại là công thức của @thm:dio-pythagorean. Chứng minh hình học có hiệu lực với mọi conic có một điểm hữu tỉ, như @sec:dio-conics chỉ ra.

## Một bảng của người Babylon

Danh sách bộ ba Pythagore cổ nhất được biết là tấm bảng đất sét Plimpton 322, hiện ở Đại học Columbia. Nó được viết ở thành phố Larsa, miền nam Iraq, vào khoảng năm 1800 TCN [@robson2002]. Mười lăm hàng của nó cho cạnh ngắn $s$ và đường chéo $d$ của các tam giác vuông, với các cạnh viết bằng chữ số hệ lục thập phân. Một vài mục bị chép sai, và @fig:dio-plimpton cho thấy các hàng với các mục này đã được sửa.

::: figure fig:dio-plimpton {fig=t1-dio-plimpton width=0.95}
Các hàng của Plimpton 322 bằng chữ số hiện đại: cạnh ngắn $s$, đường chéo $d$, và cạnh dài $l$, cạnh này không có trên tấm bảng. Các mục có tô màu là các chỗ sửa lỗi sao chép, theo [@robson2002].
:::

Các bộ ba không nhỏ: hàng 4 là $(12709, 13500, 18541)$. Chúng không thể có được bằng cách thử. Mỗi hàng đến từ một số $x$ và nghịch đảo của nó, với $s/l = (x - 1/x)/2$ và $d/l = (x + 1/x)/2$ [@robson2002]. Với $x = m/n$, đây là các công thức của @thm:dio-pythagorean chia cho $2mn$. Các giá trị của $x$ giảm từ $12/5$ ở hàng đầu đến $9/5$ ở hàng cuối. Robson lập luận rằng tấm bảng là một danh sách bài toán của một giáo viên, không phải một lý thuyết về các bộ ba [@robson2002].

## Cây các bộ ba nguyên thủy

Mỗi bộ ba nguyên thủy $(a, b, c)$ với $a$ lẻ, khác $(3, 4, 5)$, có một cha, và do đó các bộ ba này tạo thành một cây. B. Berggren mô tả cây này năm 1934 [@berggren1934]. Ba ánh xạ
$$
\begin{aligned} A(a, b, c) &= (a - 2b + 2c,\ 2a - b + 2c,\ 2a - 2b + 3c), \\ B(a, b, c) &= (a + 2b + 2c,\ 2a + b + 2c,\ 2a + 2b + 3c), \\ C(a, b, c) &= (-a + 2b + 2c,\ -2a + b + 2c,\ -2a + 2b + 3c) \end{aligned}
$$
biến một bộ ba nguyên thủy với $a$ lẻ thành một bộ ba khác có cạnh huyền lớn hơn. @fig:dio-berggren-tree cho thấy ba tầng đầu tiên. Mỗi ánh xạ bảo toàn $a^2 + b^2 - c^2$. Với một bộ ba nguyên thủy với $a$ lẻ khác $(3, 4, 5)$, có đúng một trong ba ánh xạ ngược cho các thành phần dương, và nó làm giảm $c$. @exr:dio-berggren chứng minh rằng mọi bộ ba nguyên thủy với $a$ lẻ xuất hiện đúng một lần trong cây.

::: figure fig:dio-berggren-tree {fig=t1-dio-berggren-tree width=0.95}
Ba tầng đầu tiên của cây các bộ ba Pythagore nguyên thủy. Các ánh xạ $A$, $B$ và $C$ biến mỗi bộ ba thành ba con của nó, từ trái sang phải. Cạnh góc vuông lẻ đứng trước trong mọi bộ ba.
:::

::: algorithm alg:dio-triples (Các bộ ba nguyên thủy theo cây)
1. cho một cận $M$
2. đặt $(3, 4, 5)$ vào một ngăn xếp
3. khi ngăn xếp chưa rỗng
4. | lấy một bộ ba $(a, b, c)$ ra khỏi ngăn xếp
5. | nếu $c \leq M$
6. | | xuất ra bộ ba đó
7. | | đặt $A(a, b, c)$, $B(a, b, c)$ và $C(a, b, c)$ vào ngăn xếp
:::

Hàm Go `Triples` làm theo thuật toán và sắp xếp kết quả theo $c$. Các phép kiểm thử của nó so sánh nó với @thm:dio-pythagorean với $c \leq 10^4$:

```go file=examples/T1/dio/dio.go region=triples
// Triples returns every primitive Pythagorean triple (a, b, c) with a odd and
// c <= max. It starts at (3, 4, 5) and applies the three maps of Berggren's
// tree. Each map sends a primitive triple with a odd to another one with a
// larger c, and every such triple other than (3, 4, 5) has exactly one
// parent, so each triple appears once.
func Triples(max int64) []Triple {
    var out []Triple
    stack := []Triple{{3, 4, 5}}
    for len(stack) > 0 {
        t := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if t.C > max {
            continue
        }
        out = append(out, t)
        a, b, c := t.A, t.B, t.C
        stack = append(stack,
            Triple{a - 2*b + 2*c, 2*a - b + 2*c, 2*a - 2*b + 3*c},
            Triple{a + 2*b + 2*c, 2*a + b + 2*c, 2*a + 2*b + 3*c},
            Triple{-a + 2*b + 2*c, -2*a + b + 2*c, -2*a + 2*b + 3*c})
    }
    sort.Slice(out, func(i, j int) bool {
        if out[i].C != out[j].C {
            return out[i].C < out[j].C
        }
        return out[i].A < out[j].A
    })
    return out
}
```

::: check chk:dio-pythagoras
1. Cặp $(m, n)$ nào cho bộ ba $(20, 21, 29)$?
2. Liệt kê các bộ ba nguyên thủy với $c < 50$.
3. Giá trị nào của $t$ trong @prop:dio-rational-circle cho điểm $(5/13, 12/13)$?
:::
