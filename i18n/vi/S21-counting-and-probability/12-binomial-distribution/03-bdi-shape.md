---
title: "Hình dạng của phân phối"
source: content/S21-counting-and-probability/12-binomial-distribution/03-bdi-shape.md
source_hash: "bb2e418d"
translator: agent
reviewed_by: ""
---

Các cột của @fig:bdi-opening tăng từ $k = 0$ đến $k = 7$ rồi giảm. Với một đồng xu cân đối, các cột đối xứng. Trong mục này, ta tìm chỗ các cột tăng và giảm, và ta tìm số lần thành công có khả năng nhất. @fig:bdi-shapes cho thấy ba ví dụ.

::: figure fig:bdi-shapes {fig=s21-bdi-shapes width=0.95}
Các phân phối $\operatorname{Bin}(10, p)$ với $p = 0.2$, $p = 0.5$ và $p = 0.8$. Với $p = 0.5$, biểu đồ đối xứng qua 5. Các biểu đồ với $p = 0.2$ và $p = 0.8$ là ảnh qua gương của nhau.
:::

## Từ một cột sang cột tiếp theo

::: proposition prop:bdi-ratio (Tỉ số của hai cột liền nhau)
Cho $X$ có phân phối $\operatorname{Bin}(n, p)$ với $0 < p < 1$. Với $0 \le k \le n - 1$,
$$ \frac{P(X = k + 1)}{P(X = k)} = \frac{n - k}{k + 1} \cdot \frac{p}{q}. $$
:::

::: proof
Theo @prop:bnt-rise, $\binom{n}{k+1} = \binom{n}{k} \frac{n - k}{k + 1}$. Vậy
$$ \frac{P(X = k + 1)}{P(X = k)} = \frac{\binom{n}{k+1} p^{k+1} q^{n-k-1}}{\binom{n}{k} p^k q^{n-k}} = \frac{n - k}{k + 1} \cdot \frac{p}{q}. $$
:::

Cột tại $k + 1$ cao hơn cột tại $k$ khi tỉ số lớn hơn 1, tức là khi $(n - k)p > (k + 1)q$. Nhân ra và dùng $p + q = 1$: điều này là $np - kp > kq + q$, hay $k + 1 < (n + 1)p$. Vậy các cột tăng khi $k + 1 < (n + 1)p$ và giảm khi $k + 1 > (n + 1)p$.

::: proposition prop:bdi-mode (Số lần thành công có khả năng nhất)
Cho $X$ có phân phối $\operatorname{Bin}(n, p)$ với $0 < p < 1$, và cho $m = (n + 1)p$.

(a) Nếu $m$ không phải là số tự nhiên, giá trị có khả năng nhất của $X$ là số tự nhiên $\lfloor m \rfloor$, số tự nhiên lớn nhất nhỏ hơn $m$.

(b) Nếu $m$ là số tự nhiên, các giá trị $m - 1$ và $m$ có khả năng như nhau, và cả hai đều là các giá trị có khả năng nhất của $X$.
:::

::: proof
Theo lập luận ở trên, $P(X = k + 1) > P(X = k)$ khi $k + 1 < m$, và $P(X = k + 1) < P(X = k)$ khi $k + 1 > m$. Trong (a), các cột tăng đến cột tại $\lfloor m \rfloor$ rồi giảm sau đó. Trong (b), tỉ số với $k + 1 = m$ bằng đúng 1, nên các cột tại $m - 1$ và $m$ bằng nhau, và các cột khác thấp hơn.
:::

::: example ex:bdi-mode (Các lần ném phạt)
Với $n = 10$ và $p = 0.7$, $m = 11 \cdot 0.7 = 7.7$. Vậy số lần ném trúng có khả năng nhất là 7, như @fig:bdi-opening cho thấy. Với $p = 0.75$, $m = 8.25$, và số có khả năng nhất là 8.
:::

::: example ex:bdi-two-modes (Hai giá trị có khả năng nhất)
Gieo một con xúc xắc 11 lần. Ở đây $m = 12 \cdot \frac{1}{6} = 2$, một số tự nhiên. Vậy 1 mặt 6 và 2 mặt 6 có khả năng như nhau:
$$ P(X = 1) = 11 \cdot \frac{5^{10}}{6^{11}}, \qquad P(X = 2) = 55 \cdot \frac{5^9}{6^{11}} = 11 \cdot \frac{5^{10}}{6^{11}}. $$
Mỗi xác suất khoảng 0.296. Số mặt 6 trung bình là $\frac{11}{6} \approx 1.83$, nằm giữa hai số đó.
:::

## Tính đối xứng

Nếu $X$ đếm số lần thành công, thì $n - X$ đếm số lần thất bại. Một lần thất bại có xác suất $q$, nên $n - X$ có phân phối $\operatorname{Bin}(n, q)$. Do đó biểu đồ của $\operatorname{Bin}(n, q)$ là biểu đồ của $\operatorname{Bin}(n, p)$ nhìn qua gương, như với $p = 0.2$ và $p = 0.8$ trong @fig:bdi-shapes. Với $p = q = \frac{1}{2}$, biểu đồ là ảnh qua gương của chính nó, vì $\binom{n}{k} = \binom{n}{n-k}$ theo @thm:cmb-symmetry. Với $p < \frac{1}{2}$, các cột cao ở bên trái, và cái đuôi dài gồm các cột thấp ở bên phải.

::: pitfall pit:bdi-likely (Giá trị có khả năng nhất không có khả năng cao)
Số lần thành công có khả năng nhất có thể có xác suất nhỏ. Trong 100 lần tung một đồng xu cân đối, số mặt ngửa có khả năng nhất là 50, nhưng $P(X = 50) = \binom{100}{50} \frac{1}{2^{100}} \approx 0.080$. Vậy trong 12 trên 13 loạt tung như vậy, số mặt ngửa không phải là 50. Các giá trị gần giá trị có khả năng nhất gộp lại thì có khả năng cao. Ví dụ, $P(45 \le X \le 55) \approx 0.73$.
:::

::: check chk:bdi-shape
1. Tìm số lần thành công có khả năng nhất của $\operatorname{Bin}(15, 0.3)$ và của $\operatorname{Bin}(19, 0.25)$.
2. Với $\operatorname{Bin}(10, 0.7)$, tính $\frac{P(X = 8)}{P(X = 7)}$ bằng @prop:bdi-ratio. Cột nào trong hai cột cao hơn?
3. Dùng tính đối xứng để tìm $P(X = 7)$ của $\operatorname{Bin}(10, 0.3)$ từ @ex:bdi-free-throws.
4. Với $p$ nào thì $X = 0$ là giá trị có khả năng nhất của $\operatorname{Bin}(4, p)$?
:::
