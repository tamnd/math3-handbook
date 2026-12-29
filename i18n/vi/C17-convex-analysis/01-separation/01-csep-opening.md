---
title: "Hai tập đóng mà không phiếm hàm nào tách được"
source: content/C17-convex-analysis/01-separation/01-csep-opening.md
source_hash: "4e651cc7"
translator: agent
reviewed_by: ""
---

Trong một không gian Hilbert, hai tập lồi đóng rời nhau không nhất thiết có một phiếm hàm tách chúng, như @fig:csep-two-sets cho thấy.

## Hai tập

Cho $e_1, e_2, \dots$ là các vectơ đơn vị của $\ell^2$. Ghép các tọa độ thành từng cặp, để các tọa độ $2n - 1$ và $2n$ lập thành mặt phẳng $n$. Đặt
$$ X = \{ x \in \ell^2 : x_{2n} = 0 \text{ với mỗi } n \} , \qquad Y = \{ y \in \ell^2 : y_{2n} = 2^{-n} y_{2n-1} \text{ với mỗi } n \} , $$ {#eq:csep-opening-sets}
và cho $c = \sum_{n \ge 1} 2^{-n} e_{2n}$. Khi đó $c \in \ell^2$, vì $\lVert c \rVert^2 = \sum_n 4^{-n} = \frac13$.

Các tập $X$ và $Y$ là các không gian con đóng của $\ell^2$, vì mỗi điều kiện $x_{2n} = 0$ hoặc $y_{2n} - 2^{-n} y_{2n-1} = 0$ nói rằng một phiếm hàm tuyến tính liên tục triệt tiêu. Vậy $X - c$ đóng và lồi.

Các tập $X - c$ và $Y$ rời nhau. Giả sử $x - c = y$ với $x \in X$ và $y \in Y$. Trong mặt phẳng $n$, điều này nói rằng $x_{2n-1} = y_{2n-1}$ và $-2^{-n} = y_{2n} = 2^{-n} y_{2n-1}$. Vậy $y_{2n-1} = -1$ với mỗi $n$, trái với $y \in \ell^2$. Trong mặt phẳng $n$, hai đường thẳng cắt nhau tại $(-1, -2^{-n})$, nhưng các điểm này gộp lại không lập thành một vectơ của $\ell^2$.

## Không phiếm hàm nào tách chúng

Cho $f \in (\ell^2)^*$ và $\alpha \in \mathbb{R}$ sao cho
$$ f(x - c) \le \alpha \le f(y) \qquad (x \in X , \ y \in Y) . $$
Ta chứng minh rằng $f = 0$, nên không siêu phẳng đóng nào tách hai tập, ngay cả theo nghĩa không ngặt. Các bất đẳng thức ngược chiều cho cùng kết quả, với $-f$ thay cho $f$.

1. Phiếm hàm $f$ bị chặn dưới trên không gian con $Y$. Nếu $f(y) \ne 0$ với một $y \in Y$ nào đó, thì $f(t y) = t f(y)$ nhận mọi giá trị thực khi $t$ chạy trên $\mathbb{R}$. Vậy $f = 0$ trên $Y$.
2. Theo cùng cách đó, $f(x) \le \alpha + f(c)$ với mỗi $x$ trong không gian con $X$, và do đó $f = 0$ trên $X$.
3. Vectơ $e_{2n-1}$ thuộc $X$. Vectơ $2^n e_{2n-1} + e_{2n}$ thuộc $Y$, và do đó $e_{2n} = (2^n e_{2n-1} + e_{2n}) - 2^n e_{2n-1}$ thuộc $X + Y$.
4. Vậy $f$ triệt tiêu trên mỗi $e_k$, và do đó trên các dãy hữu hạn $c_{00}$. Chúng trù mật trong $\ell^2$, và $f$ liên tục. Vậy $f = 0$.

Khoảng cách giữa hai tập này thậm chí không dương. Cố định $N$, và cho
$$ x = -\sum_{k \le N} e_{2k-1} , \qquad y = -\sum_{k \le N} \bigl( e_{2k-1} + 2^{-k} e_{2k} \bigr) . $$
Khi đó $x \in X$, $y \in Y$, và $x - c - y = -\sum_{k > N} 2^{-k} e_{2k}$. Vậy
$$ \lVert x - c - y \rVert = \Bigl( \sum_{k > N} 4^{-k} \Bigr)^{1/2} = \frac{2^{-N}}{\sqrt 3} . $$ {#eq:csep-opening-gap}
Hàm `Gap` tính tổng này, và nó trả về $2.886751 \cdot 10^{-1}$, $1.804220 \cdot 10^{-2}$ và $5.638186 \cdot 10^{-4}$ với $N = 1, 5, 10$.

```go file=examples/C17/separation/separation.go region=gap
s := 0.0
for k := terms; k > n; k-- { // the planes k > N: x - c - y = -2^{-k} e_{2k}
    t := math.Ldexp(1, -k)
    s += t * t
}
return math.Sqrt(s)
```

Các cặp điểm gần nhau đi ra vô cực: $\lVert x \rVert = \sqrt N$. Vậy tập hiệu $(X - c) - Y$ là lồi, nó không chứa $0$, và $0$ nằm trong bao đóng của nó. Không thể tách ngặt $0$ khỏi tập này, và @sec:csep-recession giải thích vì sao nó không đóng.

## Các mảnh hữu hạn

Cắt ví dụ sau mặt phẳng $N$. Cho $X_N$ và $Y_N$ là các phần của $X$ và $Y$ trong $2N$ tọa độ đầu tiên. Trong mặt phẳng $k$, đường thẳng của $Y$ được sinh bởi vectơ đơn vị
$$ u_k = \frac{e_{2k-1} + 2^{-k} e_{2k}}{\sqrt{1 + 4^{-k}}} , $$
vectơ này tạo góc $\arctan 2^{-k}$ với đường thẳng của $X$. Cho $c_N$ là vectơ giữ lại $2N$ tọa độ đầu tiên của $c$. Trong $\mathbb{R}^{2N}$, các mảnh $X_N - c_N$ và $Y_N$ cắt nhau, tại điểm có các tọa độ $-1$ và $-2^{-k}$ trong mặt phẳng $k$. Ngoài ra $X_N + Y_N = \mathbb{R}^{2N}$, nên không phiếm hàm khác không nào triệt tiêu trên cả hai không gian con. Bảng dưới đây đo xem $Y_N$ tới gần $X_N$ đến mức nào, và một phiếm hàm triệt tiêu trên $X$ phải trả giá bao nhiêu cho điều đó.

Hàm `Opening` tính góc này, tức là góc nhỏ nhất giữa một vectơ đơn vị của $Y_N$ và không gian con $X_N$. Nó cũng tính chuẩn nhỏ nhất của một phiếm hàm triệt tiêu trên $X$ và nhận giá trị $1$ tại $u_N$. Theo @prop:hahn-distance, chuẩn này là $1 / \operatorname{dist}(u_N, X_N)$.

```go file=examples/C17/separation/separation.go region=opening
bx := basisX(n)
res := make([][]float64, n) // the parts of u_1, ..., u_N orthogonal to X_N
for k := 1; k <= n; k++ {
    res[k-1] = residual(unitY(n, k), bx)
}
// dist(y, X_N)^2 = c^T G c for y = sum c_k u_k, |c| = 1, G the Gram matrix
g := make([][]float64, n)
for i := range g {
    g[i] = make([]float64, n)
    for j := range g[i] {
        g[i][j] = dot(res[i], res[j])
    }
}
sinAngle := math.Sqrt(minEigen(g))
// the least norm of f with f = 0 on X_N and f(u_N) = 1
norm := 1 / math.Sqrt(dot(res[n-1], res[n-1]))
```

Với $N = 1, 2, 6, 12$, kết quả như sau.

| $N$ | góc | chuẩn | chuẩn$/2^N$ |
| --- | --- | --- | --- |
| $1$ | $4.636476 \cdot 10^{-1}$ | $2.236068$ | $1.118034$ |
| $2$ | $2.449787 \cdot 10^{-1}$ | $4.123106$ | $1.030776$ |
| $6$ | $1.562373 \cdot 10^{-2}$ | $64.00781$ | $1.000122$ |
| $12$ | $2.441406 \cdot 10^{-4}$ | $4096.000$ | $1.000000$ |

Góc là $\arctan 2^{-N}$, và chuẩn là $\sqrt{1 + 4^N}$. Phần của $u_N$ trực giao với $X_N$ là một bội của $e_{2N}$, nên nó trực giao với cả $X$, và $\operatorname{dist}(u_N, X) = \operatorname{dist}(u_N, X_N)$. Vậy một $f$ bị chặn triệt tiêu trên $X$ có $\lvert f(u_N) \rvert \le \lVert f \rVert / \sqrt{1 + 4^N}$. Nó ngày càng ít nhận ra các mặt phẳng ở xa của $Y$, và không phiếm hàm bị chặn nào vừa triệt tiêu trên $X$ vừa bằng $1$ tại mỗi $u_N$.

## Giả thiết đúng

Trong $\mathbb{R}^n$, hai tập lồi khác rỗng rời nhau bất kỳ được tách bởi một siêu phẳng (@prop:cvxs-disjoint-separation). Trong vô hạn chiều, điều này cần nhiều hơn, và ba loại giả thiết là đủ.

1. Một trong hai tập có một điểm trong (@thm:csep-separation), hoặc có một điểm thuộc phần trong đại số của nó (@thm:csep-core-separation).
2. Một tập là compact và tập kia đóng (@thm:csep-separation).
3. Hiệu của hai tập là đóng (@sec:csep-recession, sau @thm:csep-dieudonne).

Trong ví dụ này, không giả thiết nào đúng. Các không gian con $X$ và $Y$ không có điểm trong, các hình cầu đóng của chúng không compact (@cor:nsp-compact-ball), và $(X - c) - Y$ không đóng.

::: check chk:csep-opening
1. Chứng minh rằng vectơ $(1, \frac12, 1, \frac14, 1, \frac18, \dots)$ không thuộc $\ell^2$, và tìm vectơ của $Y$ có $y_1 = y_3 = 1$ và $y_k = 0$ với $k \ne 1, 2, 3, 4$.
2. Tìm $x \in X$ và $y \in Y$ sao cho $\lVert x - c - y \rVert < 10^{-3}$.
3. Các không gian con đóng $X$ và $Y$ có cắt nhau tại một điểm khác $0$ không? $X + Y$ có đóng không?
:::
