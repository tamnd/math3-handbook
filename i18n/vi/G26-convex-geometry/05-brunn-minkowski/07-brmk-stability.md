---
title: "Gần dấu bằng"
source: content/G26-convex-geometry/05-brunn-minkowski/07-brmk-stability.md
source_hash: "254d9f60"
translator: agent
reviewed_by: ""
---

## Một dạng định lượng

Theo @thm:brmk-equality, dấu bằng xảy ra chỉ với các vật thể vị tự với nhau. Một định lý ổn định nói nhiều hơn: nếu hai vế gần bằng nhau, thì các vật thể gần vị tự với nhau. Figalli, Maggi và Pratelli đo cả hai độ lệch cho các tập mở. Cho $E, F \subseteq \mathbb{R}^n$ khác rỗng, mở, bị chặn và lồi, và đặt $\lambda = (\operatorname{vol}(E)/\operatorname{vol}(F))^{1/n}$, để $\lambda F$ có cùng thể tích với $E$. Độ bất đối xứng tương đối và kích thước tương đối của chúng là
$$ A(E, F) = \inf_{x_0 \in \mathbb{R}^n} \frac{\operatorname{vol}(E \,\Delta\, (x_0 + \lambda F))}{\operatorname{vol}(E)} , \qquad \sigma(E, F) = \max\Big( \frac{\operatorname{vol}(F)}{\operatorname{vol}(E)}, \frac{\operatorname{vol}(E)}{\operatorname{vol}(F)} \Big) , $$
trong đó $\Delta$ là hiệu đối xứng. Độ hụt là $\beta(E, F) = \operatorname{vol}(E + F)^{1/n} / (\operatorname{vol}(E)^{1/n} + \operatorname{vol}(F)^{1/n}) - 1$. Hai tập có thể tích $\operatorname{vol}(E)$ có hiệu đối xứng với thể tích không quá $2 \operatorname{vol}(E)$, nên $0 \le A \le 2$. Bất đẳng thức cho $\beta \ge 0$.

::: theorem thm:brmk-stability (Figalli, Maggi và Pratelli) {lean="none: Mathlib không có bất đẳng thức Brunn-Minkowski"}
Với mỗi $n$, có một hằng số $C_0(n)$ sao cho mọi tập khác rỗng, mở, bị chặn và lồi $E, F \subseteq \mathbb{R}^n$ thỏa mãn
$$ \operatorname{vol}(E + F)^{1/n} \ge \big( \operatorname{vol}(E)^{1/n} + \operatorname{vol}(F)^{1/n} \big) \Big( 1 + \frac{A(E, F)^2}{C_0(n) \, \sigma(E, F)^{1/n}} \Big) . $$
Một cách tương đương, $A(E, F)^2 \le C_0(n) \, \beta(E, F) \, \sigma(E, F)^{1/n}$.
:::

Ta không chứng minh định lý này. Đó là Định lý 1 của [@figallimaggipratelli2009], với các định nghĩa (3) và (4) và dạng (6) ở đó. Chứng minh của nó dùng phép vận chuyển khối lượng. Bài báo trước đó của họ [@figallimaggipratelli2010] cho $C_0(n)$ cỡ $n^7$, kèm các ví dụ tường minh chứng tỏ tốc độ giảm của $A(E, F)$ và $\sigma(E, F)$ là tối ưu khi $\beta(E, F) \to 0$ [@figallimaggipratelli2009, Section 1].

::: example ex:brmk-stability-rectangles (Hai hình chữ nhật)
Cho $E = (0, 1) \times (0, 4)$ và $F = (0, 4) \times (0, 1)$, các hình chữ nhật mở của @ex:brmk-rectangles. Cả hai có diện tích $4$, nên $\lambda = \sigma = 1$. Tổng là $(0, 5) \times (0, 5)$, nên $\beta = 5/4 - 1 = \frac14$. Một ảnh tịnh tiến của $F$ giao $E$ theo một hình chữ nhật có chiều rộng không quá $1$ và chiều cao không quá $1$. Vậy hiệu đối xứng có diện tích ít nhất $4 + 4 - 2 = 6$, với dấu bằng khi $x_0 = 0$, và $A = \frac32$. Do đó định lý cần $C_0(2) \ge A^2/\beta = 9$.
:::

```go file=examples/G26/brunn/brunn.go region=asymmetry
// RectangleAsymmetry returns the deficit beta and the asymmetry A of two
// rectangles of equal area w1 h1 = w2 h2, placed with sides on the axes.
// A translate of the second rectangle meets the first in at most
// min(w1, w2) min(h1, h2), so the measure of the symmetric difference is
// at least 2 (w1 h1 - min(w1, w2) min(h1, h2)).
func RectangleAsymmetry(w1, h1, w2, h2 float64) (beta, asym float64) {
    a := w1 * h1
    sum := (w1 + w2) * (h1 + h2)
    beta = math.Sqrt(sum)/(2*math.Sqrt(a)) - 1
    overlap := math.Min(w1, w2) * math.Min(h1, h2)
    asym = 2 * (a - overlap) / a
    return beta, asym
}
```

## Một dạng cho hàm

Bất đẳng thức có một dạng cho hàm, do Prékopa và Leindler đưa ra. Cho $0 < t < 1$, cho $f, g \ge 0$ khả tích và $h \ge 0$ đo được trên $\mathbb{R}^n$, với $h((1 - t) x + t y) \ge f(x)^{1 - t} g(y)^t$ cho mọi $x, y$. Khi đó $\int h \ge (\int f)^{1 - t} (\int g)^t$. Barthe nhận được bất đẳng thức này như một trường hợp của một bất đẳng thức Brascamp-Lieb ngược, và ông nhận xét rằng nó suy ra bất đẳng thức của chúng ta [@barthe1998, Remark 2]. Với $A$ và $B$ compact, các hàm chỉ thị của $A$, $B$ và $(1 - t)A + tB$ thỏa mãn giả thiết, và kết luận là dạng 3 của @cor:brmk-measurable. Chương 9 chứng minh bất đẳng thức của Brascamp và Lieb bằng phương pháp của Barthe.

::: check chk:brmk-stability

1. Tìm $A(E, F)$, $\sigma(E, F)$ và $\beta(E, F)$ cho $E = F = (0, 1)^2$.
2. Cho $m \ge 1$, $E = (0, 1) \times (0, m)$ và $F = (0, m) \times (0, 1)$. Tính $\beta$ và $A$, rồi tìm giới hạn của chúng khi $m \to \infty$.
3. Kiểm tra rằng các hàm chỉ thị của $A$, $B$ và $(1 - t)A + tB$ thỏa mãn giả thiết của dạng cho hàm.
:::
