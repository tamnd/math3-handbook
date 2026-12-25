---
title: "Tính các trường hợp nhỏ"
source: content/D7-extremal-combinatorics/02-erdos-stone-simonovits/09-esst-computing.md
source_hash: "b2b3f72c"
translator: agent
reviewed_by: ""
---

Theo @prop:esst-density-exists, một giá trị $\operatorname{ex}(m, \mathcal{H})$ cho một cận với mọi $n$ lớn hơn. Số cạnh là số nguyên, nên ta có thể làm tròn xuống sau mỗi bước từ $n - 1$ đến $n$. Điều này làm cho cận tốt hơn.

::: algorithm alg:esst-average (Các cận trên bằng phép lấy trung bình)
Đầu vào: một siêu đồ thị $k$-đều $\mathcal{H}$ có ít nhất một cạnh, và các số nguyên $k \le m \le N$.

1. tính $U_m = \operatorname{ex}(m, \mathcal{H})$ bằng một phép tìm kiếm
2. với $n = m + 1, \dots, N$: đặt $U_n = \left\lfloor \dfrac{n \, U_{n-1}}{n - k} \right\rfloor$
3. trả về $U_m, \dots, U_N$ và số $U_N / \binom{N}{k}$
:::

Khi đó $\operatorname{ex}(n, \mathcal{H}) \le U_n$ với $m \le n \le N$, theo quy nạp cùng với @eq:esst-average. Số cuối cùng là một cận trên của $\pi(\mathcal{H})$.

```go file=examples/D7/density/density.go region=average
bound := []int{ex}
for n := m + 1; n <= last; n++ {
    ex = n * ex / (n - k)
    bound = append(bound, ex)
}
```

::: example ex:esst-chain (Hai dãy cận)
Với $K_4$, bắt đầu từ $\operatorname{ex}(4, K_4) = 5$. Dãy cận là
$$ 5, \quad \left\lfloor \tfrac{5 \cdot 5}{3} \right\rfloor = 8, \quad \left\lfloor \tfrac{6 \cdot 8}{4} \right\rfloor = 12, \quad \left\lfloor \tfrac{7 \cdot 12}{5} \right\rfloor = 16, \quad \left\lfloor \tfrac{8 \cdot 16}{6} \right\rfloor = 21, \quad \left\lfloor \tfrac{9 \cdot 21}{7} \right\rfloor = 27 . $$
Đây là các số $t_3(4), \dots, t_3(9)$, nên ở đây dãy cận cho đúng các giá trị chính xác.

Với $K_4^{(3)}$, bắt đầu từ 3 với $n = 4$. Dãy cận là $3, 7, 14, 24, 38, 57$ với $n = 4, \dots, 9$. Với $n = 5$ và $n = 6$, nó trùng với cách dựng Turán, nên $\operatorname{ex}(6, K_4^{(3)}) = 14$. Với $n = 7$, cách dựng chỉ có 23 cạnh. Một phép tìm kiếm cho thấy 23 là giá trị đúng. Nếu ta bắt đầu lại từ $\operatorname{ex}(7, K_4^{(3)}) = 23$, dãy cận là $23, 36, 54, 77$ với $n = 7, \dots, 10$, và nó trùng với cách dựng khi $n = 8$ và $n = 9$. Với $n = 10$, cách dựng có 75 cạnh.
:::

Dãy cận bắt đầu từ 23 cũng cho một cận của mật độ Turán. Với $N = 1000$, chương trình trả về $U_N/\binom{N}{3} < 0.6260$. Vậy một phép tìm kiếm trên 7 đỉnh, tức là trên 35 bộ ba, cùng với các phép tính trên số nguyên chứng minh $\pi(K_4^{(3)}) < 0.6260$. Số này nhỏ hơn cận $\frac{2}{3}$ của de Caen. Dãy cận bắt đầu từ 3 luôn cho mật độ lớn hơn $\frac{2}{3}$ với mọi $n$ đến 10 000.

## Phép tìm kiếm

Để tìm $\operatorname{ex}(m, \mathcal{H})$, ta nhìn vào các cạnh *không* có mặt. Liệt kê mọi bản sao của $\mathcal{H}$ trong siêu đồ thị đầy đủ trên $m$ đỉnh. Một siêu đồ thị không chứa $\mathcal{H}$ khi và chỉ khi tập các cạnh còn thiếu của nó giao với mọi bản sao. Vậy $\operatorname{ex}(m, \mathcal{H}) = \binom{m}{k} - \tau$, trong đó $\tau$ là kích thước nhỏ nhất của một họ các tập $k$ phần tử giao với mọi bản sao. Với $K_4^{(3)}$ và $m = 7$, có 35 bản sao, mỗi bản sao có 4 bộ ba, và $\tau = 12$.

Phép tìm kiếm lấy một bản sao chưa bị giao, và thử xóa từng cạnh của nó. Sau khi thử một cạnh, nó giữ cạnh này trong phần còn lại của vòng lặp, nên nó không xét tập cạnh còn thiếu nào hai lần. Một cận dưới cắt bớt phép tìm kiếm. Giả sử có $j$ bản sao chưa bị giao, và không cạnh nào còn được phép xóa là cạnh chung của hai bản sao trong số đó. Khi đó phải xóa thêm ít nhất $j$ cạnh.

```go file=examples/D7/density/density.go region=search
var search func(gone, kept uint64)
search = func(gone, kept uint64) {
    var copyLeft, taken uint64 // a copy that is not met; the union of disjoint ones
    disjoint, least := 0, 65
    for _, c := range copies {
        if c&gone != 0 {
            continue
        }
        free := c &^ kept
        if n := bits.OnesCount64(free); n < least {
            copyLeft, least = free, n
        }
        if free&taken == 0 {
            taken |= free
            disjoint++
        }
    }
    if missing := bits.OnesCount64(gone); disjoint == 0 {
        best = min(best, missing)
        return
    } else if least == 0 || missing+disjoint >= best {
        return
    }
    for s := copyLeft; s != 0; s &= s - 1 {
        e := s & -s
        search(gone|e, kept)
        kept |= e
    }
}
search(0, 0)
```

Chương trình liệt kê cách dựng Turán trong cùng một cách biểu diễn, trong đó mỗi cạnh là một tập các bit.

```go file=examples/D7/density/density.go region=turan
class := func(v int) int { return v % 3 }
h := Hypergraph{N: n, K: 3}
for x := 0; x < n; x++ {
    for y := x + 1; y < n; y++ {
        for z := y + 1; z < n; z++ {
            var size [3]int
            size[class(x)]++
            size[class(y)]++
            size[class(z)]++
            edge := size[0] == 1 && size[1] == 1
            for i := 0; i < 3; i++ {
                edge = edge || size[i] == 2 && size[(i+1)%3] == 1
            }
            if edge {
                h.Edges = append(h.Edges, 1<<x|1<<y|1<<z)
            }
        }
    }
}
```

Bảng sau tập hợp các giá trị mà chương trình tìm được. Các phép thử so sánh chúng với văn bản, và kiểm tra rằng cách dựng Turán không có $K_4^{(3)}$ với $n \le 12$.

| Siêu đồ thị | $n$ | Các giá trị của $\operatorname{ex}(n, \mathcal{H})$ |
| --- | --- | --- |
| $K_3$ | 3 đến 8 | 2, 4, 6, 9, 12, 16 |
| $K_4$ | 4 đến 7 | 5, 8, 12, 16 |
| $C_4$ | 4 đến 7 | 4, 6, 7, 9 |
| $K_{2,2,2}$ | 6, 7 | 13, 17 |
| $K_4^{(3)}$ | 4 đến 7 | 3, 7, 14, 23 |

::: pitfall pit:esst-rounding (Làm tròn xuống ở mỗi bước)
Ta phải làm tròn ở mỗi bước, không phải ở cuối. Với $K_4^{(3)}$, đi từ $n = 4$ đến $n = 7$ mà không làm tròn cho $\frac{3}{4} \cdot 35 = 26.25$, tức là 26. Khi làm tròn ở mỗi bước, ta được 24.
:::

::: check chk:esst-computing
1. Tính dãy cận cho $K_3$ từ $\operatorname{ex}(3, K_3) = 2$ đến $n = 7$. So sánh nó với $\lfloor n^2/4 \rfloor$.
2. Nếu tập các cạnh còn thiếu giao với mọi bản sao, vì sao ta được một siêu đồ thị không chứa $\mathcal{H}$?
3. Với $K_{2,2,2}$ trên 6 đỉnh, có bao nhiêu bản sao trong $K_6$, và $\tau$ là bao nhiêu?
:::
