---
title: Khi thứ tự quan trọng
source: content/N6-measure/07-fubini-tonelli/05-fub-counterexamples.md
source_hash: "69f4c369"
translator: agent
reviewed_by: ""
---

Mỗi điều kiện của hai định lý đều cần thiết. Mục này đưa ra ba ví dụ mà hai tích phân lặp khác nhau. Trong hai ví dụ đầu, $f$ có cả hai dấu và không khả tích. Trong ví dụ thứ ba, $f \ge 0$ nhưng một độ đo không σ-hữu hạn.

## Một chuỗi kép

Cho $a_{mn} = 1$ khi $m = n$, $a_{mn} = -1$ khi $m = n + 1$, và $a_{mn} = 0$ trong các trường hợp còn lại, với $m, n \ge 1$, như trong @fig:fub-double-series.

::: figure fig:fub-double-series {fig=n6-fub-double-series width=0.55}
Góc $m, n \le 5$ của bảng $a_{mn}$: $1$ trên đường chéo, $-1$ ở ô ngay dưới nó, $0$ ở các chỗ khác. Các tổng hàng ở bên phải là $1, 0, 0, 0, 0$. Các tổng cột ở dưới cùng đều bằng $0$; cột $5$ còn chứa số $-1$ ở hàng $6$.
:::

::: proposition prop:fub-double-series
Với bảng này,
$$ \sum_{m=1}^{\infty} \sum_{n=1}^{\infty} a_{mn} = 1, \qquad \sum_{n=1}^{\infty} \sum_{m=1}^{\infty} a_{mn} = 0 . $$
:::

::: proof
Hàng $1$ chỉ chứa $a_{11} = 1$. Hàng $m \ge 2$ chứa $a_{m, m-1} = -1$ và $a_{mm} = 1$, với tổng $0$. Vậy các tổng hàng cộng lại bằng $1$. Cột $n$ chứa $a_{nn} = 1$ và $a_{n+1, n} = -1$, với tổng $0$.
:::

Đây là một tích phân theo độ đo đếm trên $\mathbb{N} \times \mathbb{N}$, một độ đo σ-hữu hạn. Định lý Tonelli không áp dụng được, vì các số hạng có cả hai dấu. Định lý Fubini không áp dụng được, vì $\sum_{m, n} |a_{mn}| = \infty$.

::: algorithm alg:fub-double-series (Tổng của một bảng kép theo hàng và theo cột)
1. cho một bảng $a$, một số $M$ hàng và cột và một ngưỡng cắt $K$
2. với $i = 1, \dots, M$
3. | đặt $r_i = \sum_{j \le K} a_{ij}$, tổng của hàng $i$, và $c_i = \sum_{j \le K} a_{ji}$, tổng của cột $i$
4. trả về $\sum_{i \le M} r_i$ và $\sum_{i \le M} c_i$
:::

Gói Go tính bằng phân số chính xác:

```go file=examples/N6/fubini/fubini.go region=series
byRows, byCols = new(big.Rat), new(big.Rat)
for i := 1; i <= M; i++ {
    row, col := new(big.Rat), new(big.Rat)
    for j := 1; j <= K; j++ {
        row.Add(row, a(i, j)) // row i, column j
        col.Add(col, a(j, i)) // row j, column i
    }
    byRows.Add(byRows, row)
    byCols.Add(byCols, col)
}
return byRows, byCols
```

Với $K = M + 1$ mỗi hàng và mỗi cột đều đầy đủ, và kết quả là $1$ và $0$ với mọi $M$. Với $K = M$ cả hai tổng đều lấy trên cùng một hình vuông, và cả hai đều bằng $1$: một tổng hữu hạn có thể lấy theo thứ tự nào cũng được. Sự khác nhau đến từ khối lượng chạy ra vô cùng dọc theo đường chéo, như trong Chương 6.

## Một hàm trên hình vuông đơn vị

::: proposition prop:fub-bad-function
Cho $f(x, y) = \dfrac{x^2 - y^2}{(x^2 + y^2)^2}$ trên $(0, 1]^2$. Khi đó
$$ \int_0^1 \Big( \int_0^1 f(x, y) \, dy \Big) dx = \frac{\pi}{4}, \qquad \int_0^1 \Big( \int_0^1 f(x, y) \, dx \Big) dy = -\frac{\pi}{4} , $$
và $\int |f| \, dm_2 = \infty$.
:::

::: proof
Với $x > 0$ cố định, $\frac{\partial}{\partial y} \frac{y}{x^2 + y^2} = f(x, y)$, nên $\int_0^1 f(x, y) \, dy = \frac{1}{1 + x^2}$, và tích phân của nó theo $x$ là $\arctan 1 = \frac{\pi}{4}$. Vì $f(y, x) = -f(x, y)$, thứ tự kia cho $-\frac{\pi}{4}$. Trên tập mà $0 < y < \frac{x}{2}$ ta có $x^2 - y^2 \ge \frac34 x^2$ và $x^2 + y^2 \le \frac54 x^2$, nên $f \ge \frac{12}{25 x^2}$. Khi đó định lý Tonelli cho
$$ \int |f| \ge \int_0^1 \frac{x}{2} \cdot \frac{12}{25 x^2} \, dx = \frac{6}{25} \int_0^1 \frac{dx}{x} = \infty . $$
:::

@fig:fub-bad-function cho thấy lý do. Gần gốc tọa độ $|f|$ lớn: với $y$ gần $0$, $f(x, y)$ gần $\frac{1}{x^2}$, và với $x$ gần $0$ nó gần $-\frac{1}{y^2}$. Nó dương ở dưới đường chéo và âm ở trên đường chéo. Hai thứ tự triệt tiêu các phần này theo những cách khác nhau.

::: figure fig:fub-bad-function {fig=n6-fub-bad-function width=0.95}
Trái: các đường mức $f = c$ với $c = \pm 1, \pm 2, \pm 4, \pm 8$ trên hình vuông đơn vị, với $f > 0$ ở dưới đường chéo và $f < 0$ ở trên nó. Phải: các tích phân bên trong $\int_0^1 f(x, y) \, dy = \frac{1}{1 + x^2}$ và $\int_0^1 f(x, y) \, dx = -\frac{1}{1 + y^2}$, với các diện tích $\frac{\pi}{4}$ và $-\frac{\pi}{4}$.
:::

## Một độ đo không σ-hữu hạn

Cho $X = Y = [0, 1]$ với các tập Borel. Đặt độ đo đếm $\mu$ trên $X$ và độ đo Lebesgue $m$ trên $Y$. Đường chéo $D = \{(x, x)\}$ đóng, nên nó nằm trong σ-đại số tích theo @prop:fub-borel-plane. Mỗi lát cắt là một điểm, như trong @fig:fub-diagonal. Vậy $m(D_x) = 0$ và $\mu(D^y) = 1$, và
$$ \int_X m(D_x) \, d\mu(x) = 0, \qquad \int_Y \mu(D^y) \, dm(y) = 1 . $$
Định lý Tonelli không đúng cho $f = \mathbf{1}_D \ge 0$. Điều kiện không thỏa là tính σ-hữu hạn: $[0, 1]$ không phải là một hợp đếm được của các tập hữu hạn.

::: figure fig:fub-diagonal {fig=n6-fub-diagonal width=0.8}
Đường chéo của hình vuông đơn vị. Trái: đường thẳng đứng qua $x$ cắt nó tại một điểm của trục $y$, điểm này có độ đo Lebesgue $0$. Phải: đường nằm ngang qua $y$ cắt nó tại một điểm của trục $x$, điểm này có độ đo đếm $1$.
:::

Ví dụ thứ tư sâu hơn. Dưới giả thuyết continuum, Sierpiński đã dựng một tập $E \subseteq [0, 1]^2$ mà mọi lát cắt thẳng đứng đều đếm được và mọi lát cắt nằm ngang đều có phần bù đếm được [@sierpinski1920]. Với độ đo Lebesgue trên cả hai thừa số, hai tích phân lặp của $\mathbf{1}_E$ là $0$ và $1$. Ở đây cả hai độ đo đều hữu hạn, và mọi lát cắt đều đo được. Vậy $E$ không đo được Lebesgue trong mặt phẳng, theo @thm:fub-complete.

::: check chk:fub-counterexamples
1. Đổi bảng thành $b_{mn} = 1$ khi $m = n$, $b_{mn} = -1$ khi $n = m + 1$. Tìm cả hai tổng lặp.
2. Trong @prop:fub-bad-function, kiểm tra rằng $\frac{\partial}{\partial y} \frac{y}{x^2 + y^2} = f(x, y)$.
3. Với đường chéo, bạn sẽ gọi tích phân nào trong $\int_X m(D_x) \, d\mu$ và $\int_Y \mu(D^y) \, dm$ là diện tích của $D$?
:::
