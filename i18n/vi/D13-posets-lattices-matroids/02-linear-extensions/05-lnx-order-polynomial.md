---
title: "Đa thức thứ tự"
source: content/D13-posets-lattices-matroids/02-linear-extensions/05-lnx-order-polynomial.md
source_hash: "d3db2f17"
translator: agent
reviewed_by: ""
---

Một mở rộng tuyến tính đặt các phần tử vào $n$ chỗ khác nhau. Nếu ta cho phép nhiều phần tử cùng ở một chỗ, ta được các ánh xạ bảo toàn thứ tự vào một xích. Số các ánh xạ đó là một đa thức theo độ dài của xích, và hệ số cao nhất của nó là $e(P)$ chia cho $n!$.

Với $m \ge 0$, gọi $[m]$ là xích $1 < 2 < \dots < m$, với $[0] = \varnothing$. Một ánh xạ $f : P \to [m]$ là *bảo toàn thứ tự* khi $x \le y$ kéo theo $f(x) \le f(y)$. Hai phần tử so sánh được có thể có cùng một giá trị.

::: definition def:lnx-order-polynomial (Đa thức thứ tự) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. Với $m \ge 0$, $\Omega(P, m)$ là số ánh xạ bảo toàn thứ tự từ $P$ vào $[m]$. Xem như một hàm của $m$, nó là **đa thức thứ tự** của $P$.
:::

@thm:lnx-order-polynomial biện minh cho tên gọi. Trước hết là ba ví dụ. Với một phản xích có $n$ phần tử, mỗi ánh xạ đều bảo toàn thứ tự, nên $\Omega(P, m) = m^n$. Với một xích $x_1 < \dots < x_n$, một ánh xạ bảo toàn thứ tự là một dãy $f(x_1) \le \dots \le f(x_n)$ gồm các giá trị trong $[m]$. Một dãy như vậy là một đa tập có kích thước $n$ lấy từ $m$ giá trị, nên $\Omega(P, m) = \binom{m + n - 1}{n}$.

Với $2 + 1$, trong đó $a < b$ và $c$ đứng riêng, cặp $f(a) \le f(b)$ có $\binom{m + 1}{2}$ cách chọn, và $f(c)$ có $m$ cách chọn. Vậy
$$ \Omega(2 + 1, m) = m \binom{m + 1}{2} = \frac{m^2 (m + 1)}{2} = \frac{m^3 + m^2}{2} . $$ {#eq:lnx-omega-two-one}
Với $m = 2$, giá trị này là $6$, và @fig:lnx-order-maps cho thấy sáu ánh xạ đó.

::: figure fig:lnx-order-maps {fig=d13-lnx-order-maps width=0.85}
Sáu ánh xạ bảo toàn thứ tự từ $2 + 1$ vào xích $1 < 2$. Trong mỗi khung, hàng dưới là giá trị $1$ và hàng trên là giá trị $2$. Phần tử $b$ không bao giờ nằm dưới $a$, và $c$ có thể nhận giá trị nào cũng được.
:::

::: theorem thm:lnx-order-polynomial (Đa thức thứ tự) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn có $n \ge 1$ phần tử. Với $1 \le k \le n$, gọi $c_k$ là số ánh xạ bảo toàn thứ tự từ $P$ lên $[k]$. Khi đó với mọi $m \ge 0$,
$$ \Omega(P, m) = \sum_{k=1}^{n} c_k \binom{m}{k} . $$ {#eq:lnx-omega-sum}
Ở đây $c_n = e(P)$. Do đó $\Omega(P, m)$ là một đa thức bậc $n$ theo $m$, với hệ số cao nhất là $e(P) / n!$.
:::

::: proof
Cho $f : P \to [m]$ là một ánh xạ bảo toàn thứ tự, và gọi $S = f(P)$ là tập giá trị của nó. Tập này có $k$ phần tử, với $1 \le k \le n$, vì $P$ khác rỗng. Gọi $s_1 < \dots < s_k$ là các phần tử của $S$, và đặt $g(x) = i$ khi $f(x) = s_i$. Khi đó $g$ là một ánh xạ bảo toàn thứ tự từ $P$ lên $[k]$. Ngược lại, một tập $S$ gồm $k$ giá trị và một ánh xạ bảo toàn thứ tự $g$ lên $[k]$ cho $f(x) = s_{g(x)}$, và $f$ bảo toàn thứ tự. Hai ánh xạ này là ngược của nhau. Có $\binom{m}{k}$ tập $S$ có $k$ phần tử, nên số ánh xạ có $k$ giá trị là $c_k \binom{m}{k}$. Tổng theo $k$ là @eq:lnx-omega-sum.

Bây giờ cho $g$ là một ánh xạ bảo toàn thứ tự từ $P$ lên $[n]$. Nó là một song ánh, vì $P$ và $[n]$ đều có $n$ phần tử. Nếu $x < y$, thì $g(x) \le g(y)$ và $g(x) \ne g(y)$, nên $g(x) < g(y)$. Vậy danh sách $g^{-1}(1), \dots, g^{-1}(n)$ là một mở rộng tuyến tính của $P$ (@def:lnx-extension). Ngược lại, một mở rộng tuyến tính $L$ cho song ánh $g = r_L$ lên $[n]$, và $r_L$ bảo toàn thứ tự. Vậy $c_n = e(P)$.

Cuối cùng, $\binom{m}{k} = m (m - 1) \cdots (m - k + 1) / k!$ là một đa thức bậc $k$ theo $m$, với hệ số cao nhất là $1/k!$. Trong @eq:lnx-omega-sum, chỉ hạng tử với $k = n$ có bậc $n$. Hệ số của $m^n$ trong hạng tử đó là $c_n / n! = e(P)/n!$, và số này khác $0$.
:::

Vậy một đa thức đếm các ánh xạ vào các xích cũng đếm các mở rộng tuyến tính:
$$ e(P) = n! \lim_{m \to \infty} \frac{\Omega(P, m)}{m^n} . $$
Với $2 + 1$, @eq:lnx-omega-two-one có hệ số cao nhất là $1/2$, và $3! \cdot 1/2 = 3 = e(2 + 1)$. Ngoài ra $c_1 = 1$, và $c_2 = 4$, vì bốn khung của @fig:lnx-order-maps có cả hai giá trị. Công thức cho $\Omega(2 + 1, 3) = 3 + 4 \cdot 3 + 3 \cdot 1 = 18$, và @eq:lnx-omega-two-one cũng cho $9 \cdot 4/2 = 18$.

Đa thức còn có giá trị tại những số $m$ không đếm gì cả, chẳng hạn $m = -1$. Với $2 + 1$, @eq:lnx-omega-two-one cho $\Omega(2 + 1, -1) = 0$ và $\Omega(2 + 1, -2) = -2$. Chương 6 giải thích các giá trị này bằng hàm Möbius.

Để tính $\Omega(P, m)$, hãy để ý rằng một ánh xạ bảo toàn thứ tự $f$ được xác định bởi các tập $D_k = \{x : f(x) \le k\}$ với $k = 1, \dots, m$. Mỗi $D_k$ là một tập dưới, và $D_1 \subseteq D_2 \subseteq \dots \subseteq D_m = P$. Ngược lại, mỗi dãy tập dưới như vậy đến từ đúng một ánh xạ: $f(x)$ là số $k$ nhỏ nhất với $x \in D_k$. Vậy $\Omega(P, m)$ là số các dãy tập dưới này. Hàm `Order` của `examples/D13/linext` đếm chúng từng bước một, với `c[d]` là số dãy kết thúc tại tập dưới $d$:

```go file=examples/D13/linext/linext.go region=order
for range m - 1 {
    next := make(map[uint64]*big.Int, len(downs))
    for _, d := range downs {
        s := new(big.Int)
        for _, e := range downs {
            if e&^d == 0 {
                s.Add(s, c[e])
            }
        }
        next[d] = s
    }
    c = next
}
```

Ở đây `e&^d == 0` nói rằng tập dưới `e` là một tập con của `d`. Trước vòng lặp, `c[d]` bằng $1$ với mỗi tập dưới $d$: một dãy có độ dài $1$ chỉ gồm một tập dưới. Chương trình cho $\Omega(2 + 1, m) = 1, 6, 18, 40, 75$ với $m = 1, \dots, 5$, đúng như @eq:lnx-omega-two-one.

::: check chk:lnx-order-polynomial

1. Chỉ ra rằng $\Omega(2 + 2, m) = \binom{m + 1}{2}^2$, và đọc $e(2 + 2)$ từ hệ số cao nhất.
2. Vì sao $\Omega(P, 1) = 1$ với mọi tập sắp thứ tự hữu hạn $P$?
3. Dùng @eq:lnx-omega-sum để chỉ ra rằng $c_1 = 1$ với mọi tập sắp thứ tự khác rỗng.
:::
