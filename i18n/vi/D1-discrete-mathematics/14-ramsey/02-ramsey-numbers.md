---
title: Số Ramsey
source: content/D1-discrete-mathematics/14-ramsey/02-ramsey-numbers.md
source_hash: "d9a8d66b"
translator: agent
reviewed_by: ""
---

Bài toán bữa tiệc đòi ba người bạn hoặc ba người lạ. Hãy đòi $s$ người đôi một quen nhau hoặc $t$ người đôi một không quen nhau. Liệu luôn có một số người dự tiệc buộc một trong hai điều xảy ra? Chứng minh của @thm:r33 đã xét các đỉnh kề của một đỉnh. Cùng ý tưởng đó, dùng kèm quy nạp, trả lời câu hỏi này.

## Sự tồn tại

Ta nói $K_n$ có tính chất $(s, t)$ nếu mọi cách tô màu các cạnh của nó bằng đỏ và xanh đều có một $K_s$ đỏ hoặc một $K_t$ xanh. Nếu $K_n$ có tính chất $(s, t)$ và $m \ge n$, thì $K_m$ cũng có tính chất đó. Một cách tô màu của $K_m$ tô màu các cạnh giữa $n$ đỉnh bất kỳ của nó, và $n$ đỉnh này chứa $K_s$ đỏ hoặc $K_t$ xanh.

::: lemma lem:ram-split (Phép tách tại một đỉnh)
Cho $s, t \ge 2$. Giả sử $K_a$ có tính chất $(s - 1, t)$ và $K_b$ có tính chất $(s, t - 1)$. Khi đó $K_{a + b}$ có tính chất $(s, t)$.
:::

::: proof
Lấy một cách tô màu các cạnh của $K_{a + b}$ và một đỉnh $v$. Gọi $A$ là tập các đỉnh nối với $v$ bằng một cạnh đỏ, và $B$ là tập các đỉnh nối với $v$ bằng một cạnh xanh. Mỗi đỉnh trong $a + b - 1$ đỉnh còn lại nằm trong đúng một trong hai tập $A$ và $B$, nên $|A| + |B| = a + b - 1$. Khi đó $|A| \ge a$ hoặc $|B| \ge b$, vì nếu không thì $|A| + |B| \le a + b - 2$.

Giả sử $|A| \ge a$. Các cạnh bên trong $A$ chứa một $K_{s-1}$ đỏ hoặc một $K_t$ xanh. Một $K_t$ xanh là điều ta muốn. Một $K_{s-1}$ đỏ bên trong $A$, cùng với $v$, là một $K_s$ đỏ, vì mọi cạnh từ $v$ tới $A$ đều đỏ. Trường hợp $|B| \ge b$ giống hệt khi đổi chỗ hai màu: một $K_{t-1}$ xanh bên trong $B$ và $v$ tạo thành một $K_t$ xanh.
:::

::: lean lem:ram-split
:::

@fig:ramsey-recursion minh họa phép tách. Chứng minh của @thm:r33 chính là bổ đề này với $s = t = 3$ và $a = b = 3$: $K_3$ có tính chất $(2, 3)$, vì một cách tô màu của một tam giác có một cạnh đỏ hoặc là một tam giác xanh.

::: figure fig:ramsey-recursion {fig=d1-ramsey-recursion width=0.85}
Phép tách trong chứng minh của @lem:ram-split. Các cạnh đỏ từ $v$ đi tới tập $A$ và các cạnh xanh đi tới tập $B$. Nếu $A$ chứa một $K_{s-1}$ đỏ, thì $v$ bổ sung nó thành một $K_s$ đỏ. Nếu $B$ chứa một $K_{t-1}$ xanh, thì $v$ bổ sung nó thành một $K_t$ xanh.
:::

::: theorem thm:ramsey-finite (Định lý Ramsey cho hai màu)
Với mọi số nguyên $s, t \ge 1$ có một $n$ sao cho $K_n$ có tính chất $(s, t)$.
:::

::: proof
Ta dùng quy nạp theo $s + t$. Nếu $s = 1$, thì $n = 1$ thỏa mãn: một đỉnh là một $K_1$ đỏ. Nếu $t = 1$, thì $n = 1$ thỏa mãn theo cùng cách. Bây giờ cho $s, t \ge 2$, và giả sử khẳng định đúng với mọi cặp có tổng nhỏ hơn. Khi đó có một $K_a$ có tính chất $(s - 1, t)$ và có một $K_b$ có tính chất $(s, t - 1)$. Theo @lem:ram-split, $K_{a + b}$ có tính chất $(s, t)$.
:::

::: lean thm:ramsey-finite
:::

## Số Ramsey

::: definition def:ramsey-number (Số Ramsey)
Cho $s, t \ge 1$. **Số Ramsey** $R(s, t)$ là số $n$ nhỏ nhất sao cho mọi cách tô màu các cạnh của $K_n$ bằng đỏ và xanh đều có một $K_s$ đỏ hoặc một $K_t$ xanh.
:::

::: lean def:ramsey-number
:::

Theo @thm:ramsey-finite, một số $n$ như vậy tồn tại, nên số nhỏ nhất cũng tồn tại. Để chứng minh $R(s, t) \le n$, bạn chỉ ra rằng mọi cách tô màu của $K_n$ đều có một $K_s$ đỏ hoặc một $K_t$ xanh. Để chứng minh $R(s, t) > n$, bạn đưa ra một cách tô màu của $K_n$ không có cả hai thứ đó. Theo @thm:r33 và @ex:ram-k5, $R(3, 3) = 6$.

Theo ngôn ngữ đồ thị, $R(s, t)$ là số $n$ nhỏ nhất sao cho mọi đồ thị trên $n$ đỉnh đều có một clique cỡ $s$ hoặc một tập độc lập cỡ $t$.

::: proposition prop:ram-small (Các giá trị đầu tiên)
Cho $s, t \ge 1$.

1. $R(s, t) = R(t, s)$.
2. $R(1, t) = 1$ và $R(2, t) = t$.
:::

::: proof
1. Đổi chỗ hai màu trong mọi cách tô màu. Một $K_s$ đỏ hoặc một $K_t$ xanh trở thành một $K_s$ xanh hoặc một $K_t$ đỏ.
2. Một đỉnh đơn lẻ là một $K_1$ đỏ, nên $R(1, t) = 1$. Với $R(2, t)$, tô màu các cạnh của $K_t$. Nếu có cạnh nào đỏ, nó là một $K_2$ đỏ. Nếu không có cạnh nào đỏ, toàn bộ $K_t$ là một $K_t$ xanh. Vậy $R(2, t) \le t$. Với $t \ge 2$, cách tô màu $K_{t-1}$ với mọi cạnh xanh không có $K_2$ đỏ và không có $K_t$ xanh, nên $R(2, t) > t - 1$. Với $t = 1$, $R(2, 1) = 1$ theo phần 1.
:::

::: lean prop:ram-small
:::

## Một cận trên

::: theorem thm:ramsey-upper-bound (Các cận trên cho số Ramsey)
Cho $s, t \ge 2$. Khi đó
$$ R(s, t) \le R(s - 1, t) + R(s, t - 1) , $$ {#eq:ram-recursion}
và với mọi $s, t \ge 1$,
$$ R(s, t) \le \binom{s + t - 2}{s - 1} . $$ {#eq:ram-binomial}
:::

::: proof
Với @eq:ram-recursion, đặt $a = R(s - 1, t)$ và $b = R(s, t - 1)$. Khi đó $K_a$ có tính chất $(s - 1, t)$ và $K_b$ có tính chất $(s, t - 1)$. Theo @lem:ram-split, $K_{a + b}$ có tính chất $(s, t)$, nên $R(s, t) \le a + b$.

Với @eq:ram-binomial ta dùng quy nạp theo $s + t$. Nếu $s = 1$, vế phải là $\binom{t - 1}{0} = 1 = R(1, t)$. Nếu $t = 1$, nó là $\binom{s - 1}{s - 1} = 1 = R(s, 1)$. Với $s, t \ge 2$, @eq:ram-recursion, giả thiết quy nạp và quy tắc Pascal cho
$$ R(s, t) \le \binom{s + t - 3}{s - 2} + \binom{s + t - 3}{s - 1} = \binom{s + t - 2}{s - 1} . $$
:::

::: lean thm:ramsey-upper-bound
:::

Hệ thức truy hồi cho $R(3, 4) \le R(2, 4) + R(3, 3) = 4 + 6 = 10$ và $R(4, 4) \le 10 + 10 = 20$. Các giá trị thật là $R(3, 4) = 9$ và $R(4, 4) = 18$. Một lập luận về tính chẵn lẻ làm hệ thức truy hồi tốt hơn một đơn vị khi cả hai số hạng ở vế phải đều chẵn (@exr:ram-r34).

Với $s = t = k$, cận @eq:ram-binomial là hệ số nhị thức trung tâm $\binom{2k - 2}{k - 1}$. Nó nhỏ hơn $4^{k-1}$, vì tổng cả hàng $2k - 2$ của tam giác Pascal bằng $2^{2k-2}$ (@cor:bin-row-sum). Vậy
$$ R(k, k) < 4^{k - 1} . $$ {#eq:ram-four-k}

## Các giá trị đã biết

@fig:ramsey-table tập hợp những gì đã biết với $s$ và $t$ nhỏ. Mỗi giá trị chính xác cần hai chứng minh: một cách tô màu cho cận dưới, và một lập luận rằng mọi cách tô màu lớn hơn đều thất bại. Với $R(4, 5) = 25$, phần thứ hai là một cuộc tìm kiếm lớn bằng máy tính [@radziszowski2026].

::: figure fig:ramsey-table {fig=d1-ramsey-table width=0.9}
Các số Ramsey $R(s, t)$ đã biết với $3 \le s \le t$. Một số đơn lẻ là giá trị chính xác, một khoảng cho các cận tốt nhất đã biết, và một dấu hỏi đánh dấu một giá trị chưa biết. Các số màu xám là các cận nhị thức của @eq:ram-binomial, chúng tăng nhanh hơn nhiều so với các giá trị thật.
:::

Máy tính có thể tìm các cách tô màu tốt bằng quay lui. Nó tô màu các cạnh lần lượt từng cạnh một, theo một thứ tự cố định. Sau mỗi bước, nó kiểm tra xem cạnh mới có hoàn thành một $K_s$ đỏ hoặc một $K_t$ xanh hay không, và nếu có thì nó thử màu kia hoặc quay lại.

::: algorithm alg:ramsey-search (Tìm kiếm quay lui một cách tô màu)
Đầu vào: các số nguyên $n$, $s$ và $t$. Đầu ra: một cách tô màu các cạnh của $K_n$ không có $K_s$ đỏ và không có $K_t$ xanh, hoặc câu trả lời rằng không có cách tô màu nào như vậy.

1. Liệt kê các cạnh $\{i, j\}$ với $i < j$ theo thứ tự của $j$, và với cùng $j$ thì theo thứ tự của $i$.
2. Đi qua danh sách. Cho cạnh hiện tại màu đỏ, và kiểm tra các tập đỉnh chứa cạnh này và chỉ chứa các cạnh đã được tô màu. Nếu một trong số chúng là một $K_s$ đỏ, đổi màu thành xanh và kiểm tra xem có $K_t$ xanh không.
3. Nếu cả hai màu đều thất bại, quay lại cạnh trước đó. Nếu nó đỏ, đổi nó thành xanh và kiểm tra lại. Nếu nó xanh, lùi thêm một cạnh nữa. Nếu bạn lùi qua khỏi cạnh đầu tiên, báo rằng không có cách tô màu nào.
4. Nếu mọi cạnh đều đã được tô màu, báo cách tô màu đó.
:::

::: lean alg:ramsey-search
:::

Hàm Go `Search` trong `examples/D1/ramsey` cài đặt @alg:ramsey-search. Khi nó tô màu cạnh $\{i, j\}$, các cạnh đã tô màu tại $j$ là các cạnh từ các đỉnh $0, \dots, i - 1$. Vậy một clique mới màu $c$ đi qua $\{i, j\}$ gồm $i$, $j$ và một clique màu $c$ trong số các đỉnh kề chung $w < i$ của $i$ và $j$ theo màu đó:

```go file=examples/D1/ramsey/ramsey.go region=search
size := [2]int{s, t} // the forbidden clique size of each color
var place func(e int) bool
place = func(e int) bool {
    if e == len(edges) {
        return true // all edges are colored
    }
    i, j := edges[e][0], edges[e][1]
    for _, c := range []int{Red, Blue} {
        col[i][j], col[j][i] = c, c
        if !closes(col, i, j, c, size[c]) && place(e+1) {
            return true
        }
    }
    return false // both colors fail: go back
}
```

Trên $K_5$ với $s = t = 3$, cuộc tìm kiếm tìm ra một cách tô màu giống cách tô màu của @ex:ram-k5, và trên $K_6$ nó chứng minh rằng không có cách tô màu nào như vậy. Trên $K_8$ với $s = 3$ và $t = 4$, nó tìm ra một cách tô màu trong chưa tới một giây, điều đó cho thấy $R(3, 4) > 8$. Cùng cuộc tìm kiếm đó cho $R(4, 4)$ trên $K_{17}$ không kết thúc trong vòng năm phút trên máy chủ của chúng tôi, và @exr:ram-search dùng một cách xây dựng thay vào đó.

::: check chk:ram-numbers
1. Dùng @eq:ram-recursion và @prop:ram-small để chặn trên $R(3, 5)$ và $R(4, 5)$.
2. Tính cận @eq:ram-binomial cho $R(5, 5)$ và so sánh nó với @fig:ramsey-table.
3. Giải thích theo ngôn ngữ đồ thị vì sao $R(s, t) = R(t, s)$.
:::
