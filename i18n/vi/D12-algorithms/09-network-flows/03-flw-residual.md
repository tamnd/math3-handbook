---
title: "Mạng thặng dư và đường tăng"
source: content/D12-algorithms/09-network-flows/03-flw-residual.md
source_hash: "4ef56f47"
translator: agent
reviewed_by: ""
---

Một cách tự nhiên để dựng một luồng là cách tham lam: tìm một đường đi từ $s$ tới $t$ có các cung chưa đầy, gửi nhiều nhất mà đường đi cho phép, và lặp lại. Khung bên trái của @fig:flw-residual cho thấy chỗ cách này thất bại. Mạng có năm cung, và cách tham lam trước hết gửi 2 đơn vị dọc theo đường đi $s, a, b, t$. Khi đó mỗi đường đi từ $s$ tới $t$ đều có một cung đầy, và cách tham lam dừng ở giá trị 2. Thế nhưng lát cắt $\{s\}$ có khả năng thông qua 3, và có một luồng có giá trị 3. Cách tham lam đã chọn sai trên cung $ab$, và nó không thể rút lại lựa chọn đó.

Cách chữa là cho phép một đường đi hủy bớt luồng. Gửi một đơn vị ngược lại dọc theo $ab$, từ $b$ tới $a$, bỏ đi một đơn vị trên $ab$. Điều này giải phóng đơn vị tới $a$ để đi dọc theo $at$, trong khi đơn vị tới $b$ từ $s$ tiếp quản tuyến cũ dọc theo $bt$. Mạng thặng dư ghi lại cả hai loại thay đổi.

::: definition def:flw-residual (Mạng thặng dư)
Cho $f$ là một luồng trong $N$. Khả năng thông qua thặng dư của một cặp đỉnh là
$$c_f(u, v) = c(u, v) - f(u, v) + f(v, u).$$
**Mạng thặng dư** $N_f$ có tập đỉnh $V$ và một cung $(u, v)$ cho mỗi cặp có $c_f(u, v) > 0$, với khả năng thông qua $c_f(u, v)$. Một đường tăng của $f$ là một đường đi từ $s$ tới $t$ trong $N_f$, và khả năng thông qua thặng dư $\delta$ của nó là khả năng thông qua thặng dư nhỏ nhất của các cung của nó.
:::

::: lean def:flw-residual
:::

Khả năng thông qua thặng dư có hai phần. Phần $c(u, v) - f(u, v)$ là phần còn trống trên cung $(u, v)$, và $f(v, u)$ là luồng trên cung ngược mà ta có thể hủy. Một cung của $N_f$ là một cung thuận khi $f(u, v) < c(u, v)$, và là một cung nghịch khi nó chỉ ngược chiều một cung có luồng dương. Nếu cả hai cung $(u, v)$ và $(v, u)$ đều có mặt, hai phần cộng lại. Mạng thặng dư có nhiều nhất $2m$ cung, vì mỗi cung $(u, v)$ của $N$ cho nhiều nhất các cặp $(u, v)$ và $(v, u)$.

::: figure fig:flw-residual {fig=d12-flw-residual width=0.95}
Trái: một mạng với luồng có giá trị 2 dọc theo $s, a, b, t$, ghi dưới dạng luồng/khả năng thông qua. Mỗi đường đi từ $s$ tới $t$ có một cung đầy. Phải: mạng thặng dư của nó. Các cung nét đứt $as$, $ba$ và $tb$ chỉ ngược chiều các cung có luồng, và đường đi $s, b, a, t$ có khả năng thông qua thặng dư 1.
:::

Trong khung bên phải của @fig:flw-residual, cung $(s, b)$ còn trống 1 và cung $(b, a)$ có thể hủy 2 đơn vị luồng trên $ab$. Đường đi $s, b, a, t$ là một đường tăng, với $\delta = \min(1, 2, 1) = 1$.

## Tăng luồng

Để tăng luồng $f$ dọc theo một đường đi $P$ của $N_f$ một lượng $0 < \delta' \le \delta$, lần lượt xử lý mỗi cung $(u, v)$ của $P$. Cho $a = \min(\delta', f(v, u))$. Giảm $f(v, u)$ đi $a$ và tăng $f(u, v)$ thêm $\delta' - a$. Như vậy đường đi trước hết hủy luồng trên cung ngược và dùng phần còn trống trên $(u, v)$ cho phần còn lại. Trong cả hai trường hợp, luồng ròng $f(u, v) - f(v, u)$ từ $u$ tới $v$ tăng đúng $\delta'$.

::: proposition prop:flw-augment (Tăng luồng làm tăng giá trị) {lean="none: thư viện này có đường tăng, nhưng không có luồng sau một lần tăng luồng"}
Cho $P$ là một đường tăng của $f$ có khả năng thông qua thặng dư $\delta$, và cho $0 < \delta' \le \delta$. Tăng luồng $f$ dọc theo $P$ một lượng $\delta'$ cho một luồng $f'$ với $|f'| = |f| + \delta'$. Các khả năng thông qua thặng dư của nó là $c_{f'}(u, v) = c_f(u, v) - \delta'$ và $c_{f'}(v, u) = c_f(v, u) + \delta'$ với mỗi cung $(u, v)$ của $P$, và chúng không đổi trên các cặp khác.
:::

::: proof
Cố định một cung $(u, v)$ của $P$ và cho $a = \min(\delta', f(v, u))$. Giá trị mới $f(v, u) - a$ ít nhất là 0 và nhiều nhất bằng giá trị cũ. Với $(u, v)$, nếu $a = \delta'$ thì luồng không đổi. Ngược lại $a = f(v, u)$, và luồng mới là $f(u, v) + \delta' - f(v, u) \le f(u, v) + c_f(u, v) - f(v, u) = c(u, v)$. Vậy điều kiện khả năng thông qua được thỏa mãn.

Với điều kiện bảo toàn, chú ý rằng một đường đi đi qua mỗi đỉnh nhiều nhất một lần, và chỉ các cặp của $P$ và các cặp ngược của chúng thay đổi. Cho $w \ne s, t$ là một đỉnh của $P$. Đường đi vào $w$ dọc theo một cung $(x, w)$ và rời nó dọc theo một cung $(w, y)$. Luồng ròng từ $x$ tới $w$ tăng $\delta'$, làm luồng vào trừ luồng ra của $w$ tăng $\delta'$. Luồng ròng từ $w$ tới $y$ tăng $\delta'$, làm hiệu này giảm $\delta'$. Vậy điều kiện bảo toàn đúng tại $w$. Đỉnh $s$ là đỉnh đầu tiên của $P$, và luồng ra ròng của nó tăng $\delta'$, nên $|f'| = |f| + \delta'$. Các khả năng thông qua thặng dư suy ra từ $c_f(u, v) = c(u, v) - \bigl( f(u, v) - f(v, u) \bigr)$, vì luồng ròng từ $u$ tới $v$ tăng $\delta'$.
:::

@fig:flw-augment cho thấy lần tăng luồng một lượng $\delta = 1$ dọc theo $s, b, a, t$. Luồng trên $ab$ giảm từ 2 xuống 1, và luồng mới có giá trị 3. Nó bằng khả năng thông qua của lát cắt $\{s\}$, nên nó là một luồng cực đại theo @prop:flw-weak-duality.

::: figure fig:flw-augment {fig=d12-flw-augment width=0.95}
Trái: đường tăng $s, b, a, t$ trong mạng thặng dư của @fig:flw-residual. Phải: luồng sau lần tăng luồng một lượng 1. Luồng trên $ab$ giảm từ 2 xuống 1, giá trị là 3, và lát cắt $\{s\}$ cho thấy đây là mức lớn nhất có thể.
:::

## Phương pháp Ford-Fulkerson

**Phương pháp Ford-Fulkerson** tăng luồng một lượng bằng toàn bộ khả năng thông qua thặng dư của một đường đi cho tới khi không còn đường tăng nào [@ford1956]. Nó là một phương pháp hơn là một thuật toán, vì nó để ngỏ việc chọn đường đi nào.

::: algorithm alg:flw-ford-fulkerson (Phương pháp Ford-Fulkerson)
Đầu vào: một mạng luồng $N$ với đỉnh phát $s$ và đỉnh thu $t$.

1. đặt $f(u, v) = 0$ với mọi cặp
2. chừng nào $N_f$ có một đường đi từ $s$ tới $t$:
3. $\quad$ chọn một đường đi $P$ như vậy, và cho $\delta$ là khả năng thông qua thặng dư của nó
4. $\quad$ tăng luồng $f$ dọc theo $P$ một lượng $\delta$
5. trả về $f$
:::

Một phép tìm kiếm từ $s$ trong $N_f$, theo chiều sâu hoặc theo chiều rộng, tìm được một đường đi hoặc báo rằng không có, trong $O(n + m)$ bước. Theo @prop:flw-augment, mỗi bước của vòng lặp giữ $f$ là một luồng và làm tăng giá trị của nó. Với các khả năng thông qua nguyên, điều này chứng minh rằng vòng lặp dừng.

::: proposition prop:flw-ford-fulkerson-integer (Khả năng thông qua nguyên) {lean="none: chứng minh cần phép tăng luồng dọc theo một đường đi, mà thư viện này chưa phát biểu"}
Nếu mọi khả năng thông qua đều là số nguyên, thì @alg:flw-ford-fulkerson dừng. Mọi luồng mà nó tính đều nhận giá trị nguyên. Nếu $f^*$ là luồng mà nó trả về, thì nó thực hiện nhiều nhất $|f^*|$ lần tăng luồng, trong $O((n + m) |f^*|)$ bước.
:::

::: proof
Theo quy nạp trên số lần tăng luồng, luồng nhận giá trị nguyên. Ban đầu là luồng không. Nếu $f$ nguyên, thì mỗi $c_f(u, v)$ là một số nguyên, nên $\delta$ là một số nguyên dương, và luồng sau khi tăng là nguyên. Mỗi lần tăng luồng làm giá trị tăng $\delta \ge 1$. Giá trị bắt đầu từ 0 và không bao giờ vượt quá khả năng thông qua của lát cắt $\{s\}$, theo @prop:flw-weak-duality. Vậy vòng lặp chạy nhiều nhất $|f^*|$ lần, và mỗi lượt mất $O(n + m)$ bước.
:::

Hàm Go `FordFulkerson` tìm đường đi bằng tìm kiếm theo chiều sâu. Phương thức đệ quy `augment` tìm một đường đi từ `u` tới `t` trong số các đỉnh chưa thăm, và mang theo trong `limit` khả năng thông qua thặng dư nhỏ nhất tìm được cho tới lúc đó. Khi tới `t`, các lời gọi trả về lượng đó và đẩy nó dọc theo mỗi cung của đường đi trên đường quay về.

```go file=examples/D12/flow/fordfulkerson.go region=ford-fulkerson
if u == t {
    return limit
}
seen[u] = true
for _, i := range g.Out[u] {
    a := g.Arcs[i]
    if r := a.Cap - a.Flow; r > 0 && !seen[a.To] { // an arc of the residual network
        if d := g.augment(a.To, t, min(limit, r), seen); d > 0 {
            g.push(i, d) // the flow on the reverse arc falls by d
            return d
        }
    }
}
return 0
```

Trong Go, các cung nghịch của $N_f$ có sẵn mà không tốn gì. Một cung có luồng $x$ có một cung cặp đôi với khả năng thông qua 0 và luồng $-x$, nên cung cặp đôi có khả năng thông qua thặng dư $x$. Nếu cả $(u, v)$ và $(v, u)$ đều là cung của mạng, chương trình giữ hai cặp, và khả năng thông qua thặng dư của hai cung từ $u$ tới $v$ cộng lại bằng $c_f(u, v)$.

::: check chk:flw-residual
1. Vẽ mạng thặng dư của luồng của @fig:flw-opening. Có đường đi nào từ $s$ tới $t$ không?
2. Bắt đầu từ luồng không trong mạng của @fig:flw-residual. Tăng luồng dọc theo $s, a, t$ rồi dọc theo $s, b, t$. Giá trị bây giờ là bao nhiêu, và có đường tăng thứ ba không?
3. Tại sao khả năng thông qua thặng dư của $(u, v)$ không bao giờ âm?
:::
