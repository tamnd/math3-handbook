---
title: "Vật thể hiệu"
source: content/G26-convex-geometry/05-brunn-minkowski/06-brmk-difference.md
source_hash: "824fa7b4"
translator: agent
reviewed_by: ""
---

## Một cận trên

Cho $K$ là một vật thể lồi trong $\mathbb{R}^n$. **Vật thể hiệu** của nó là $K - K = K + (-K) = \{ y - y' : y, y' \in K \}$. Đây là một vật thể lồi, và nó đối xứng qua $0$. Theo bất đẳng thức, $\operatorname{vol}(K - K)^{1/n} \ge 2 \operatorname{vol}(K)^{1/n}$, nên $\operatorname{vol}(K - K) \ge 2^n \operatorname{vol}(K)$. @exr:brmk-difference-lower chứng minh rằng với một vật thể có điểm trong, dấu bằng xảy ra khi và chỉ khi $K$ có một tâm đối xứng. Bất đẳng thức của Rogers và Shephard cho một cận trên.

::: example ex:brmk-triangle-difference (Một tam giác và một tứ diện)
Với tam giác $T = \operatorname{conv}\{0, e_1, e_2\}$, @ex:cbod-triangle-hexagon cho thấy $T - T$ là một lục giác có diện tích $3 = 6 \operatorname{vol}(T)$. Với hình vuông $Q = [0, 1]^2$, ta được $Q - Q = [-1, 1]^2$ và hệ số $4$. Với tứ diện $\operatorname{conv}\{0, e_1, e_2, e_3\}$, phép đếm $T - T$ trên lưới trong gói Go cho hệ số $20$ với sai số không quá $0.1$. Các hệ số $6 = \binom{4}{2}$ và $20 = \binom{6}{3}$ là các hệ số nhị thức.
:::

::: theorem thm:brmk-rogers-shephard (Bất đẳng thức Rogers-Shephard) {lean="none: Mathlib không có bất đẳng thức Brunn-Minkowski"}
Mỗi vật thể lồi $K \subseteq \mathbb{R}^n$ có điểm trong thỏa mãn
$$ \operatorname{vol}(K - K) \le \binom{2n}{n} \operatorname{vol}(K) . $$
:::

Đây là **bất đẳng thức Rogers-Shephard**. Chứng minh có bốn bước.

1. Thể tích $f(x)$ của phần giao $K \cap (K + x)$ có căn bậc $n$ là một hàm lõm trên $K - K$.
2. Vậy $f \ge (1 - s)^n \operatorname{vol}(K)$ trên ảnh vị tự $s(K - K)$ với $0 \le s \le 1$.
3. Định lý Tonelli cho $\int f = \operatorname{vol}(K)^2$.
4. Công thức bánh nhiều tầng và một tích phân beta cho một cận dưới của $\int f$.

::: proof
Đặt $V = \operatorname{vol}(K) > 0$ và $D = K - K$. Với $x \in \mathbb{R}^n$, đặt $f(x) = \operatorname{vol}(K \cap (K + x))$. Tập $K \cap (K + x)$ khác rỗng khi và chỉ khi $x \in D$, và $f(0) = V$.

*Bước 1.* Cho $x, x' \in D$ và $0 \le t \le 1$. Nếu $y \in K \cap (K + x)$ và $y' \in K \cap (K + x')$, thì $(1 - t) y + t y' \in K$, và điểm này nằm trong $K + (1 - t)x + tx'$ vì $K$ lồi. Vậy
$$ (1 - t) \big( K \cap (K + x) \big) + t \big( K \cap (K + x') \big) \subseteq K \cap \big( K + (1 - t) x + t x' \big) . $$
Các tập ở vế trái khác rỗng và compact, nên dạng 2 của @cor:brmk-measurable cho $f((1 - t)x + tx')^{1/n} \ge (1 - t) f(x)^{1/n} + t f(x')^{1/n}$.

*Bước 2.* Cho $0 \le s \le 1$ và $x \in sD$. Khi đó $x = s y$ với $y \in D$, và bước 1 với $x = 0$ và $x' = y$ cho $f(x)^{1/n} \ge (1 - s) V^{1/n} + s f(y)^{1/n} \ge (1 - s) V^{1/n}$. Vậy $f \ge (1 - s)^n V$ trên $sD$.

*Bước 3.* Tập $\{ (x, y) : y \in K, \ y - x \in K \}$ là tập đóng, và hàm chỉ thị của nó là $\mathbf{1}_K(y) \mathbf{1}_{K + x}(y)$. Với $y$ cố định, tập các $x$ có $y - x \in K$ là $y - K$, có thể tích $V$. Theo @thm:fub-tonelli,
$$ \int f(x) \, dx = \int \mathbf{1}_K(y) \operatorname{vol}(y - K) \, dy = V^2 . $$

*Bước 4.* Cho $0 \le \tau < V$ và $s(\tau) = 1 - (\tau/V)^{1/n}$. Với $s < s(\tau)$, bước 2 cho $f > \tau$ trên $sD$, và $\operatorname{vol}(sD) = s^n \operatorname{vol}(D)$ theo @prop:omeas-dilation. Vậy tập $\{ f > \tau \}$ chứa $sD$ với mỗi $s < s(\tau)$. Do đó thể tích của nó ít nhất là $s^n \operatorname{vol}(D)$ với mỗi $s$ như vậy, nên ít nhất là $s(\tau)^n \operatorname{vol}(D)$. Ta không cần đến biên của $s(\tau) D$. Bước 3 cho thấy $f$ đo được. Công thức bánh nhiều tầng (@prop:fub-layer-cake) và phép đổi biến $\tau = V \sigma^n$ cho
$$ \int f \ge \int_0^V \big( 1 - (\tau/V)^{1/n} \big)^n \operatorname{vol}(D) \, d\tau = n V \operatorname{vol}(D) \int_0^1 (1 - \sigma)^n \sigma^{n-1} \, d\sigma . $$
Với các số nguyên $p, q \ge 0$, đặt $J(p, q) = \int_0^1 \sigma^p (1 - \sigma)^q \, d\sigma$. Tích phân từng phần (@thm:integration-by-parts) cho $J(p, q) = \frac{q}{p + 1} J(p + 1, q - 1)$ khi $q \ge 1$, và $J(p + q, 0) = \frac{1}{p + q + 1}$. Vậy $J(p, q) = \frac{p! \, q!}{(p + q + 1)!}$, và $n J(n - 1, n) = \frac{n! \, n!}{(2n)!}$. Kết hợp với bước 3,
$$ V^2 = \int f \ge V \operatorname{vol}(D) \binom{2n}{n}^{-1} . $$
Chia cho $V$.
:::

Hệ số $\binom{2n}{n}$ xấp xỉ $4^n / \sqrt{\pi n}$, còn cận dưới là $2^n$. Dấu bằng xảy ra với một đơn hình (@fig:brmk-hexagon). Khi đó $f = (1 - s)^n V$ trên biên của mỗi ảnh vị tự $sD$, nên các cận ở bước 2 và bước 4 là đẳng thức. @exr:brmk-simplex-difference chứng minh dấu bằng cho mọi đơn hình bằng cách tính $f$. Định lý này là của Rogers và Shephard [@rogersshephard1957]. Hai ông cũng chứng minh rằng dấu bằng xảy ra chỉ với các đơn hình. Chiều ngược lại này không được chứng minh ở đây; nó được phát biểu trong [@kuperberg2008, proof of Corollary 1.8] và trong [@abardiasaoringomez2017, (3)].

::: figure fig:brmk-hexagon {fig=g26-brmk-hexagon width=0.85}
(a) Tam giác $T$ nằm trong vật thể hiệu của nó là lục giác $T - T$, cùng các ảnh vị tự $\frac13 (T - T)$ và $\frac23 (T - T)$. Trên biên của $s(T - T)$, diện tích phần giao bằng $(1 - s)^2 \operatorname{vol}(T)$. (b) Với $x$ trên biên này, phần giao của $T$ và $T + x$ là tam giác $x^+ + (1 - s) T$, trong đó $x^+$ là phần dương của $x$.
:::

```go file=examples/G26/brunn/brunn.go region=difference
// SimplexDifference returns the volume of T - T for the standard simplex
// T = {y >= 0, y_1 + ... + y_n <= 1}, from the midpoints of a grid with
// m cells per unit. A point x lies in T - T exactly when T meets T + x,
// that is when the sum of the positive parts and the sum of the negative
// parts of the coordinates of x are both at most 1.
func SimplexDifference(n, m int) float64 {
    h := 1 / float64(m)
    count := 0
    idx := make([]int, n)
    for {
        pos, neg := 0.0, 0.0
        for _, k := range idx {
            x := -1 + (float64(k)+0.5)*h
            if x > 0 {
                pos += x
            } else {
                neg -= x
            }
        }
        if pos <= 1 && neg <= 1 {
            count++
        }
        i := 0
        for i < n {
            idx[i]++
            if idx[i] < 2*m {
                break
            }
            idx[i] = 0
            i++
        }
        if i == n {
            break
        }
    }
    return float64(count) * math.Pow(h, float64(n))
}
```

::: check chk:brmk-difference

1. Tìm $f(x) = \operatorname{vol}(K \cap (K + x))$ cho $K = [0, 1]$, rồi so sánh $\int f$ với $\operatorname{vol}(K)^2$.
2. Kiểm tra định lý khi $n = 1$.
3. Tính $J(1, 1)$ bằng công thức truy hồi và bằng tích phân.
:::
