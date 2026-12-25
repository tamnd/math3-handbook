---
title: "Tính toán"
source: content/N20-geometric-measure-theory/08-currents/09-curr-computing.md
source_hash: "33a1037b"
translator: agent
reviewed_by: ""
---

Trên một lưới ô vuông, chuẩn phẳng của một đường cong là một bài toán hữu hạn. Gọi $h = \frac1N$ là cạnh của các ô vuông. Một xích $T$ gán một số nguyên $T_e$ cho mỗi cạnh $e$, và một xích $B$ gán một số $B_s$ cho mỗi ô vuông $s$. Chi phí của $B$ là
$$ h \sum_e |T_e - (\partial B)_e| + h^2 \sum_s |B_s| , \qquad (\partial B)_e = B_{\text{bên trái } e} - B_{\text{bên phải } e} . $$ {#eq:curr-grid-price}
Ở ngoài lưới, $B = 0$. Giá trị nhỏ nhất trên mọi $B$ là một cận trên của chuẩn phẳng của $T$. Nó có thể lớn hơn $\mathbf{F}(T)$, vì các đường cong trên lưới không thể rẽ theo các góc khác.

Chỉ cần xét các số nguyên $B_s$. Cho $B$ là thực và $t \in [0, 1)$, và gọi $B^t_s$ là số nguyên lớn nhất không quá $B_s + t$. Trung bình của $B^t_s$ theo $t$ là $B_s$. Hai giá trị của $B^t_s - B^t_{s'}$ nằm về một phía của mỗi số nguyên, hoặc trùng với nó. Vậy trung bình theo $t$ của $|T_e - (\partial B^t)_e|$ là $|T_e - (\partial B)_e|$, và điều tương tự đúng với $|B^t_s|$. Vậy có một $B^t$ có chi phí không lớn hơn chi phí của $B$.

Một dạng trên lưới cho ta một cận dưới. Cho $w_e$ là các số có $|w_e| \le N$ sao cho tổng của chúng quanh mỗi ô vuông, tính cả dấu, có giá trị tuyệt đối không quá $1$. Khi đó $\sum_e T_e w_e$ không quá $N^2$ nhân với chi phí của mỗi $B$. Đây là @eq:curr-flat-bound trên lưới. Ta đọc $w_e$ như một luồng đi ngang qua $e$ từ ô vuông bên trái sang ô vuông bên phải.

::: algorithm alg:curr-flat-norm (Chuẩn phẳng trên một lưới)
Đầu vào: các số nguyên $T_e$ trên các cạnh của một lưới có các ô vuông cạnh $\frac1N$. Đầu ra: một xích $B$ có chi phí nhỏ nhất, và một dạng $w$ chứng minh điều đó.

1. Dựng một mạng. Các nút là các ô vuông và một nút cho phần bên ngoài. Mỗi cạnh $e$ là một cung từ ô vuông bên trái sang ô vuông bên phải của nó, với luồng từ $-N$ đến $N$ và lợi ích $T_e$ trên mỗi đơn vị. Một cung từ bên ngoài đến mỗi ô vuông có luồng từ $-1$ đến $1$ và lợi ích $0$. Bắt đầu với luồng $0$.
2. Tìm một chu trình gồm các cung còn chỗ cho luồng và có tổng lợi ích dương. Nếu có một chu trình như vậy, gửi quanh nó một luồng lớn nhất còn vừa, rồi lặp lại bước này.
3. Nếu không có, thì có các số $p$ tại các nút với $p(v) \ge p(u) + \text{lợi ích}$ với mỗi cung từ $u$ đến $v$ còn chỗ. Trả về $B_s = p(\text{bên ngoài}) - p(s)$ và luồng $w$.
:::

Lợi ích tăng ít nhất $1$ trong mỗi vòng và bị chặn, nên thuật toán dừng. Ở cuối, đặt $c = T_e - (\partial B)_e = T_e + p(\text{bên trái}) - p(\text{bên phải})$. Nếu $c > 0$ thì cung không còn chỗ, nên $w_e = N$. Nếu $c < 0$ thì $w_e = -N$. Tương tự, luồng vào $s$ là dấu của $B_s$ nếu $B_s \ne 0$. Vậy lợi ích của $w$ là $N^2$ nhân với chi phí của $B$. Theo cận dưới, cả hai đều tối ưu. Bước 2 dùng phương pháp của Bellman và Ford:

```go file=examples/N20/currents/currents.go region=flat
// Improve looks for a cycle of arcs with room and with positive gain, and
// sends as much flow around it as fits. If there is no such cycle, it returns
// false and potentials p with p[v] >= p[u] + gain for each arc with room.
func Improve(a []Arc, nodes int) (p []int, found bool) {
    p = make([]int, nodes)
    last := make([]int, nodes) // the arc into the node, or its reverse
    for round := 0; ; round++ {
        changed := -1
        for k := range a {
            for _, d := range []int{1, -1} {
                u, v := a[k].From, a[k].To
                if d < 0 {
                    u, v = v, u
                }
                if d*a[k].Flow < a[k].Cap && p[u]+d*a[k].Gain > p[v] {
                    p[v], last[v], changed = p[u]+d*a[k].Gain, d*(k+1), v
                }
            }
        }
        if changed < 0 {
            return p, false
        }
        if round == nodes {
            push(a, last, changed)
            return nil, true
        }
    }
}
```

Với $N = 8$ và hai đoạn thẳng đơn vị của @ex:curr-parallel ở khoảng cách $d$, chương trình tìm được các giá trị sau.

| $d$ | $\frac18$ | $\frac14$ | $\frac38$ | $\frac12$ | $\frac58$ | $\frac34$ | $\frac78$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| giá trị nhỏ nhất trên lưới | $\frac38$ | $\frac34$ | $\frac98$ | $\frac32$ | $\frac{15}8$ | $2$ | $2$ |

Đây là các số $\min(3d, 2)$. Lưới không tìm được các cung tròn. Trong @exr:curr-grid-loops, bạn chứng minh một giá trị như vậy bằng tay.

::: check chk:curr-computing
1. Một lưới có $N = 1$. Tính chi phí nhỏ nhất cho biên của một ô vuông, và đưa ra dạng $w$ chứng minh điều đó.
2. Vì sao giá trị nhỏ nhất trên lưới không nhỏ hơn $\mathbf{F}(T)$?
3. Trong bước 3, vì sao $B_s = 0$ với một ô vuông $s$ có luồng $0$ từ bên ngoài?
:::
