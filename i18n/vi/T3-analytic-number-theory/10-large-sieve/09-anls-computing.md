---
title: "Tính hằng số"
source: content/T3-analytic-number-theory/10-large-sieve/09-anls-computing.md
source_hash: "cb6b81a8"
translator: agent
reviewed_by: ""
---

Với các điểm và $N$ đã cho, ta có thể tính hằng số tốt nhất $\Delta$ trong @eq:anls-ls. Định lý cách nó bao xa?

## Một ma trận

Theo @lem:anls-duality, $\Delta$ là giá trị lớn nhất của $\sum_n \big|\sum_r b_r e(n\alpha_r)\big|^2$ trên mặt cầu $\sum |b_r|^2 = 1$. Tổng theo $n$ là tổng của một cấp số nhân với tần số ở giữa $c = M + \frac{N + 1}2$:
$$ \sum_{n = M + 1}^{M + N} e(n\theta) = e(c\theta) \, \frac{\sin \pi N\theta}{\sin \pi\theta} . $$
Thừa số $e(c(\alpha_r - \alpha_s))$ mất đi nếu ta đặt $b'_r = b_r e(c\alpha_r)$ thay cho $b_r$, và $|b'_r| = |b_r|$. Vậy $\Delta$ không phụ thuộc vào $M$, và nó là trị riêng lớn nhất của ma trận thực đối xứng
$$ K = (k_{rs}) , \qquad k_{rr} = N , \quad k_{rs} = \frac{\sin \pi N(\alpha_r - \alpha_s)}{\sin \pi(\alpha_r - \alpha_s)} \quad (r \ne s) . $$ {#eq:anls-kernel}
Dạng toàn phương của nó là một tổng các bình phương, nên không có trị riêng nào âm.

::: algorithm alg:anls-best-constant (Hằng số tốt nhất cho các điểm đã cho)
**Đầu vào:** các điểm $\alpha_1, \dots, \alpha_R$, độ dài $N$ và số bước.

1. Tính ma trận $K$ của @eq:anls-kernel.
2. Bắt đầu với một vectơ $x$ trong $\mathbb R^R$ với $Kx \ne 0$.
3. Trong mỗi bước, tính $y = Kx$ và thương $\rho = \frac{x \cdot y}{x \cdot x}$. Thay $x$ bằng $\frac y{\lVert y \rVert_2}$, trong đó $\lVert y \rVert_2 = \sqrt{y \cdot y}$.

**Đầu ra:** thương cuối cùng $\rho$.
:::

```go file=examples/T3/largesieve/constant.go region=power
// Power returns the quotient x·Kx / x·x after the given number of steps x -> Kx, for a symmetric matrix K.
func Power(K [][]float64, steps int) float64 {
    x := make([]float64, len(K))
    for r := range x {
        x[r] = 1 + 1/float64(r+2)
    }
    quotient := 0.0
    for range steps {
        y := make([]float64, len(K))
        xy := 0.0
        for r, row := range K {
            for s, k := range row {
                y[r] += k * x[s]
            }
            xy += x[r] * y[r]
        }
        quotient = xy / Energy(x)
        size := math.Sqrt(Energy(y))
        for r := range y {
            x[r] = y[r] / size
        }
    }
    return quotient
}
```

Mỗi thương $\rho$ là một giá trị của dạng toàn phương tại một vectơ, nên $\rho \le \Delta$ sau mỗi bước (@prop:rayleigh-quotient-extremum). Nó tiến tới $\Delta$ nếu vectơ đầu tiên có một phần trong không gian của trị riêng lớn nhất. Để có một cận từ phía trên, ta dùng vết. Các trị riêng của $K^j$ là các lũy thừa của các trị riêng của $K$, và không có trị riêng nào âm, nên
$$ \Delta \le \big(\operatorname{tr} K^j\big)^{1/j} \le R^{1/j} \Delta . $$ {#eq:anls-trace}
Với $j = 2^{16}$ ta cần 16 lần bình phương ma trận, và $R^{1/j} < 1.0001$ với $R \le 128$. Hai cận trùng nhau ở mọi chữ số của bảng. Các chữ số này được tính bằng số dấu phẩy động và không được chứng minh. Các cận ở hai cột cuối thì được chứng minh.

| $Q$ | $N$ | Số điểm | Hằng số tốt nhất | $N + \frac1\delta - 1$ | $N + Q^2$ |
| --- | --- | --- | --- | --- | --- |
| 10 | 50 | 32 | 81.39 | 139 | 150 |
| 10 | 100 | 32 | 137.05 | 189 | 200 |
| 10 | 200 | 32 | 228.54 | 289 | 300 |
| 20 | 200 | 128 | 352.58 | 579 | 600 |

Ở đây định lý chỉ sai lệch không quá 2 lần. Nó chỉ dùng khoảng cách nhỏ nhất, còn phần lớn các điểm kề nhau trong @fig:anls-farey cách nhau xa hơn. @fig:anls-constant cho thấy mọi $N$ tới 200. Với $N = 1$, hằng số tốt nhất là số điểm, tức là 32.

::: figure fig:anls-constant {fig=t3-anls-constant width=0.85}
Các phân số có mẫu số không vượt quá 10. Nét liền: hằng số tốt nhất với $N \le 200$. Nét đứt: $N + \frac1\delta - 1 = N + 89$. Chấm chấm: $N + Q^2 = N + 100$. Gạch chấm: $\pi N + 90$ từ @prop:anls-weak.
:::

## Cận của cái sàng

Chương trình thứ hai tìm $Q$ tốt nhất trong @thm:anls-sieve. Nó tính $L$ cho mọi $Q$ cùng một lúc.

::: algorithm alg:anls-sieve-bound (Cận của cái sàng)
**Đầu vào:** độ dài $N$, một giới hạn $Q$ và các số $\nu(p)$ với các số nguyên tố $p \le Q$.

1. Đặt $h(q) = 1$ với $1 \le q \le Q$.
2. Với mỗi số nguyên tố $p \le Q$ và mỗi bội $q \le Q$ của $p$, nhân $h(q)$ với $\frac{\nu(p)}{p - \nu(p)}$, và với 0 nếu $p^2 \mid q$.
3. Tính $L(q) = h(1) + \dots + h(q)$ với mỗi $q$.

**Đầu ra:** giá trị nhỏ nhất của $\frac{N + q^2}{L(q)}$ với $1 \le q \le Q$, và số $q$ này.
:::

Khối lượng tính toán là $O(Q \log\log Q)$, như trong sàng Eratosthenes. Chương trình là `examples/T3/largesieve/sieve.go`, và cột thứ hai của bảng trong @sec:anls-sieve lấy từ đó. Một phép thử so sánh cận này với số thực sự cho 100 bộ lớp ngẫu nhiên. Số thực sự không bao giờ lớn hơn cận.

::: check chk:anls-computing
1. Hãy tính $K$ với $N = 4$ và các điểm $0, \frac12$. Bạn được $\Delta$ nào?
2. Vì sao vết của $K$ bằng $RN$, và @eq:anls-trace cho cận nào với $j = 1$?
:::
