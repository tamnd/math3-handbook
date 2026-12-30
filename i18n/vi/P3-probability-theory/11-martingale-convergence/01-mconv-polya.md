---
title: Bình Pólya
source: content/P3-probability-theory/11-martingale-convergence/01-mconv-polya.md
source_hash: "a12567db"
translator: agent
reviewed_by: ""
---

Cho một cái bình chứa $r$ bi đỏ và $b$ bi xanh, với các số nguyên $r, b \ge 1$. Ở mỗi bước, ta rút một bi một cách đều, rồi bỏ nó lại vào bình cùng với một bi nữa có cùng màu. Sau $n$ lần rút, bình chứa $n + r + b$ bi, trong đó $R_n$ bi đỏ, và $M_n = R_n / (n + r + b)$. Đây là **bình Pólya**. Như trong @ex:mart-polya, biết quá khứ, lần rút tiếp theo ra bi đỏ với xác suất $M_n$, nên
$$ \mathbb{E}[M_{n+1} \mid \mathcal{F}_n] = \frac{R_n + M_n}{n + r + b + 1} = M_n , $$
và $(M_n)$ là một martingale với giá trị trong $[0, 1]$.

## Phân phối của các lần rút

Lấy một dãy $n$ lần rút trong đó có $k$ lần ra bi đỏ. Lần rút ra bi đỏ thứ $i$ xảy ra khi bình chứa $r + i - 1$ bi đỏ, và lần rút ra bi xanh thứ $j$ xảy ra khi bình chứa $b + j - 1$ bi xanh. Số bi trong bình lần lượt chạy qua $r + b, \ldots, r + b + n - 1$ bất kể thứ tự của các lần rút. Vậy dãy đó có xác suất
$$ \frac{r (r + 1) \cdots (r + k - 1) \cdot b (b + 1) \cdots (b + n - k - 1)}{(r + b)(r + b + 1) \cdots (r + b + n - 1)} = \frac{B(r + k, \, b + n - k)}{B(r, b)} , $$
trong đó $B(x, y) = \Gamma(x) \Gamma(y) / \Gamma(x + y)$ là hàm beta. Xác suất này chỉ phụ thuộc vào $k$, nên các lần rút là hoán đổi được, và
$$ \mathbb{P}(R_n = r + k) = \binom{n}{k} \frac{B(r + k, \, b + n - k)}{B(r, b)} , \qquad k = 0, \ldots, n . $$ {#eq:mconv-beta-binomial}
Đây là phân phối beta-nhị thức. Vì $B(x, y) = \int_0^1 \theta^{x - 1} (1 - \theta)^{y - 1} \, d\theta$, xác suất của mỗi dãy có $k$ lần rút ra bi đỏ là
$$ \int_0^1 \theta^k (1 - \theta)^{n - k} \, \beta_{r,b}(\theta) \, d\theta , \qquad \beta_{r,b}(\theta) = \frac{\theta^{r-1} (1 - \theta)^{b-1}}{B(r, b)} . $$ {#eq:mconv-mixture}
Vậy các lần rút có phân phối của các lần tung một đồng xu mà độ lệch $\Theta$ của nó được rút trước từ mật độ beta $\beta_{r,b}$. Với $r = b = 1$, đây là đồng xu có độ lệch đều của @prop:cexp-random-bias, và $\mathbb{P}(R_n = k + 1) = \frac{1}{n + 1}$.

::: algorithm alg:mconv-polya (Bình Pólya và phân phối chính xác của nó) {lean="none: được các phép thử Go kiểm tra"}
```go file=examples/P3/mconv/mconv.go region=polya
// PolyaPath runs Pólya's urn from r red and b blue balls for n draws. Each
// draw picks a ball uniformly and returns it with one more ball of its
// colour. The result holds the fractions of red balls M_0, ..., M_n.
func PolyaPath(rng *rand.Rand, r, b, n int) []float64 {
    m := make([]float64, n+1)
    red, total := r, r+b
    m[0] = float64(red) / float64(total)
    for k := 1; k <= n; k++ {
        if rng.IntN(total) < red {
            red++
        }
        total++
        m[k] = float64(red) / float64(total)
    }
    return m
}

// BetaBinomial returns the probability that k of the first n draws of the urn
// from r red and b blue balls are red:
// C(n, k) B(r + k, b + n - k) / B(r, b), with B the beta function.
func BetaBinomial(r, b, n, k int) float64 {
    if k < 0 || k > n {
        return 0
    }
    return math.Exp(lchoose(n, k) + lbeta(r+k, b+n-k) - lbeta(r, b))
}

```
:::

Phép thử Go kiểm tra rằng @eq:mconv-beta-binomial có tổng bằng $1$ và là phân phối đều khi $r = b = 1$. Hàm `PolyaLimits` chạy $10^5$ bình, mỗi bình $1000$ lần rút. Với hạt giống $2$ và $r = b = 1$, khoảng cách Kolmogorov giữa phân phối của $M_{1000}$ và phân phối đều là $0.00292$. Với hạt giống $3$, $r = 1$ và $b = 2$, khoảng cách tới phân phối có mật độ $2(1 - x)$ là $0.00261$. @fig:mconv-polya-limit cho thấy phân phối với $r = 1$, $b = 2$ trên một lần chạy nhỏ hơn, và phân phối với $r = 2$, $b = 3$.

::: figure fig:mconv-polya-limit {fig=p3-mconv-polya-limit width=1.0 panels=2}
Tỉ lệ $M_{1000}$ của bi đỏ trong $10\,000$ bình từ hạt giống numpy $2$, dưới dạng biểu đồ tần suất cùng với mật độ beta $\beta_{r,b}$. (a) Từ $r = 1$ và $b = 2$, so với $2(1 - x)$; khoảng cách Kolmogorov là $0.0067$. (b) Từ $r = 2$ và $b = 3$, so với $12 x (1 - x)^2$; khoảng cách là $0.0080$.
:::

## Câu hỏi

Từ @eq:mconv-beta-binomial, phân phối của $M_n$ tiến tới phân phối beta $\beta_{r,b}$ (@prop:mconv-polya). Điều này không nói gì về một lần chạy riêng lẻ. Các biến đều độc lập $U_1, U_2, \ldots$ hội tụ theo phân phối, vậy mà không quỹ đạo nào hội tụ. Đồng xu của @eq:mconv-mixture gợi ý nhiều hơn thế. Biết $\Theta = \theta$, luật mạnh cho $R_n / n \to \theta$, nên ta chờ đợi $M_n \to \Theta$ dọc theo mỗi lần chạy. @sec:mconv-doob chứng minh sự hội tụ từ tính chất martingale, không cần đồng xu, và @prop:mconv-polya tìm phân phối của giới hạn.

::: check chk:mconv-polya
1. Bình chứa $2$ bi đỏ và $1$ bi xanh. Tìm xác suất để ba lần rút đầu tiên lần lượt ra đỏ, xanh, đỏ, và kiểm tra lại bằng công thức cho một dãy.
2. Với $r = b = 1$, tìm $\mathbb{P}(M_2 = \frac12)$.
3. Vì sao các lần rút của bình không độc lập?
:::
