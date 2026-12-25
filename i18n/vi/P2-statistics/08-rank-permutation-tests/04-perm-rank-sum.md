---
title: Kiểm định tổng hạng
source: content/P2-statistics/08-rank-permutation-tests/04-perm-rank-sum.md
source_hash: "a1713031"
translator: agent
reviewed_by: ""
---

Bây giờ có hai mẫu: $X_1, \dots, X_m$ từ một phân phối liên tục $F$ và $Y_1, \dots, Y_n$ từ một phân phối liên tục $G$, tất cả độc lập. Giả thuyết là $H_0 : F = G$. Dưới giả thuyết này, $N = m + n$ giá trị tạo thành một mẫu i.i.d., và theo @thm:perm-ranks-uniform, mọi cách chia các hạng $1, \dots, N$ vào hai nhóm đều có khả năng như nhau.

## Hai dạng của một thống kê

::: definition def:perm-rank-sum (Thống kê tổng hạng)
Xếp hạng $N$ giá trị của mẫu gộp. Thống kê tổng hạng $W$ là tổng các hạng của $Y_1, \dots, Y_n$. Thống kê Mann-Whitney là số cặp trong đó $Y$ lớn hơn,
$$ U = \#\{(i, j) : X_i < Y_j\} . $$
**Kiểm định tổng hạng**, hay kiểm định Wilcoxon-Mann-Whitney, bác bỏ $H_0$ khi $W$ ở xa trung bình $\frac{n(N+1)}{2}$ của nó.
:::

::: lean def:perm-rank-sum
:::

@fig:perm-rank-sum cho thấy các hạng của hai mẫu trên một đường thẳng, và @fig:perm-u-grid cho thấy các cặp mà $U$ đếm.

::: proposition prop:perm-u-pairs (Tổng hạng và các cặp)
Khi không có giá trị nào bằng nhau, $W = U + \frac{n(n+1)}{2}$.
:::

::: proof
Cho $Y_{(j)}$ là giá trị nhỏ thứ $j$ trong các giá trị $Y$. Bên dưới nó trong mẫu gộp có $j - 1$ giá trị của $Y$ và các $X_i$ với $X_i < Y_{(j)}$, nên hạng của nó là $j + \#\{i : X_i < Y_{(j)}\}$. Lấy tổng theo $j$ cho $W = \frac{n(n+1)}{2} + U$.
:::

::: lean prop:perm-u-pairs
:::

Hai dạng đáp ứng những nhu cầu khác nhau. Tổng hạng dễ tính bằng tay. Số đếm $U$ có một ý nghĩa: $\frac{U}{mn}$ là tỉ lệ các cặp có $X < Y$, và vì $E \, 1\{X_i < Y_j\} = P(X < Y)$, nó là một [[unbiased-estimator|ước lượng không chệch]] của $P(X < Y)$. Dưới $H_0$, xác suất này bằng $\frac12$.

::: figure fig:perm-rank-sum {fig=p2-perm-rank-sum width=0.82}
Thời gian chờ xe buýt của Lan (12 giá trị, chấm rỗng) và của Minh (15 giá trị, chấm đặc) trên một đường thẳng, theo đơn vị 10 phút, cùng với các hạng của chúng trong mẫu gộp. Các giá trị của Minh chiếm phần lớn các hạng cao.
:::

::: proposition prop:perm-rank-sum-moments (Trung bình và phương sai của tổng hạng)
Dưới $H_0$, $E W = \frac{n(N+1)}{2}$ và $\operatorname{Var} W = \frac{mn(N+1)}{12}$.
:::

::: proof
Theo @thm:perm-ranks-uniform, mỗi hạng $R_i$ có phân phối đều trên $\{1, \dots, N\}$, với trung bình $\frac{N+1}{2}$ và phương sai $\frac{N^2-1}{12}$. Mọi cặp $R_i, R_j$ với $i \ne j$ có cùng hiệp phương sai $c$. Tổng của cả $N$ hạng là hằng số $\frac{N(N+1)}{2}$, nên
$$ 0 = \operatorname{Var} \sum_{i=1}^N R_i = N \frac{N^2 - 1}{12} + N(N-1) c , $$
và $c = -\frac{N+1}{12}$. Bây giờ $W$ là tổng của $n$ hạng, nên $E W = \frac{n(N+1)}{2}$ và
$$ \operatorname{Var} W = n \frac{N^2-1}{12} - n(n-1) \frac{N+1}{12} = \frac{n(N+1)}{12} \bigl((N - 1) - (n - 1)\bigr) = \frac{mn(N+1)}{12} . $$
:::

::: lean prop:perm-rank-sum-moments
:::

## Phân phối chính xác dưới giả thuyết không

Phân phối của $U$ dưới $H_0$ là một phép đếm. Trong $\binom{N}{n}$ thứ tự đồng khả năng của $m$ chữ $x$ và $n$ chữ $y$, có bao nhiêu thứ tự có đúng $u$ cặp mà một $x$ đứng trước một $y$? Hãy nhìn vào giá trị lớn nhất. Nếu nó là một $y$, nó đứng sau cả $m$ giá trị của $x$ và thêm vào $m$ cặp. Nếu nó là một $x$, nó không thêm cặp nào.

::: algorithm alg:perm-rank-sum-null (Phân phối chính xác của $U$ dưới giả thuyết không)
1. Cho $c(i, j, u)$ là số thứ tự của $i$ chữ $x$ và $j$ chữ $y$ có $u$ cặp $x$ đứng trước $y$. Đặt $c(i, 0, 0) = c(0, j, 0) = 1$.
2. Với $i = 1, \dots, m$ và $j = 1, \dots, n$, đặt $c(i, j, u) = c(i, j-1, u-i) + c(i-1, j, u)$, trong đó một số hạng bằng 0 khi $u$ của nó nằm ngoài phạm vi.
3. Trả về $P(U = u) = c(m, n, u) / \binom{N}{n}$ với $u = 0, \dots, mn$.
:::

```go file=examples/P2/rank/rank.go region=rank-sum-null
// c[i][j][u] counts the orders of i x's and j y's with u pairs x < y.
// The largest value is a y, which beats all i x's, or an x, which beats none.
c := make([][][]float64, m+1)
for i := range c {
    c[i] = make([][]float64, n+1)
    for j := range c[i] {
        c[i][j] = make([]float64, i*j+1)
        if i == 0 || j == 0 {
            c[i][j][0] = 1
            continue
        }
        for u := range c[i][j] {
            if u >= i {
                c[i][j][u] += c[i][j-1][u-i]
            }
            if u < len(c[i-1][j]) {
                c[i][j][u] += c[i-1][j][u]
            }
        }
    }
}
total := 0.0
for _, v := range c[m][n] {
    total += v
}
p := c[m][n]
for u := range p {
    p[u] /= total
}
return p
```

Mann và Whitney đưa ra công thức truy hồi này và các bảng của phân phối cho các mẫu có cỡ đến 8 [@mann1947].

::: example ex:perm-bus-rank-sum (Thời gian chờ xe buýt)
Chương 9 đã so sánh thời gian chờ xe buýt của Lan, $m = 12$ giá trị, và của Minh, $n = 15$ giá trị (@ex:boot-two-sample). Không có giá trị nào bằng nhau trong 27 giá trị. Các hạng của Minh có tổng $W = 252$, và $U = 132$ trong 180 cặp có thời gian chờ của Lan ngắn hơn, nên $\frac{U}{mn} = 0.733$ ước lượng $P(X < Y)$. Dưới $H_0$, $E W = 210$ và $\operatorname{Var} W = \frac{12 \cdot 15 \cdot 28}{12} = 420$, tức độ lệch chuẩn 20.49. Phân phối chính xác của @alg:perm-rank-sum-null cho giá trị p hai phía $2 P(U \ge 132) = 0.041$. Xấp xỉ chuẩn với hiệu chỉnh liên tục cho $z = \frac{251.5 - 210}{20.49} = 2.03$ và giá trị p 0.043.
:::

Kiểm định tổng hạng chỉ dùng thứ tự của các giá trị, nên lần chờ lâu 6.39 của Minh chỉ được tính là hạng cao nhất và không hơn. Các kiểm định của Chương 9 trên dữ liệu này, dựa trên trung bình, cho các giá trị p 0.051 và 0.088.

::: figure fig:perm-u-grid {fig=p2-perm-u-grid width=0.68}
Lưới $12 \times 15$ các cặp $(x_i, y_j)$ của thời gian chờ xe buýt, với cả hai mẫu đã được sắp xếp. Một ô được tô khi $x_i < y_j$; 132 trong 180 ô được tô. Dưới $H_0$, khoảng một nửa số ô sẽ được tô.
:::

## Các giá trị bằng nhau

Dữ liệu đã làm tròn có các giá trị bằng nhau. Hãy gán cho các giá trị bằng nhau hạng trung bình của chúng (@def:perm-rank) và tính một cặp bằng nhau là một nửa trong $U$. Dưới $H_0$, các giá trị gộp vẫn hoán đổi được, nên mọi cách chia các hạng trung bình đã cho vào hai nhóm đều có khả năng như nhau. Khi đó kiểm định chính xác đếm các cách chia các hạng trung bình, điều mà một chương trình làm trực tiếp được, và mức của nó vẫn chính xác. Chỉ công thức của phương sai thay đổi: mỗi nhóm $t$ giá trị bằng nhau làm giảm $\operatorname{Var} W$ một lượng $\frac{mn(t^3 - t)}{12 N(N-1)}$.

::: pitfall pit:perm-rank-sum-shape (Kiểm định tổng hạng không phải là kiểm định trung vị)
Kiểm định tổng hạng phát hiện $P(X < Y) \ne \frac12$. Khi $F$ và $G$ chỉ khác nhau một phép tịnh tiến, đây là một sự khác biệt về trung vị. Khi hình dạng của chúng khác nhau, hai phân phối có cùng trung vị có thể có $P(X < Y)$ ở xa $\frac12$, và hai phân phối có trung vị khác nhau có thể có $P(X < Y) = \frac12$. Hãy nói rõ kiểm định trả lời câu hỏi nào trước khi đọc giá trị p của nó như một phát biểu về trung vị.
:::

::: check chk:perm-rank-sum
1. Các mẫu $x = (3.1, 5.4)$ và $y = (2.0, 4.2, 6.6)$. Tìm $W$ và $U$, và kiểm tra @prop:perm-u-pairs.
2. Với $m = n = 10$, tìm trung bình và độ lệch chuẩn của $W$ dưới $H_0$.
3. Có bao nhiêu thứ tự của 2 chữ $x$ và 2 chữ $y$ có $U = 2$?
:::
