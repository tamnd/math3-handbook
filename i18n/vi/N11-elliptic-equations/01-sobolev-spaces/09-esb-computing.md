---
title: "Tính toán với năng lượng"
source: content/N11-elliptic-equations/01-sobolev-spaces/09-esb-computing.md
source_hash: "322632ee"
translator: agent
reviewed_by: ""
---

## Năng lượng của một hàm điều hòa trong đĩa

Cho $B$ là đĩa đơn vị, và cho $g \in L^2(\partial B)$ có chuỗi Fourier
$$ g(\theta) = \frac{a_0}{2} + \sum_{k=1}^\infty (a_k \cos k\theta + b_k \sin k\theta) . $$
Thác triển điều hòa của nó là $u(r, \theta) = \frac{a_0}{2} + \sum_{k=1}^\infty r^k (a_k \cos k\theta + b_k \sin k\theta)$. Từ các hệ số, ta xác định được $g$ có phải là một vết hay không.

::: proposition prop:esb-disc-energy (Các vết trên đường tròn)
Có một hàm $v \in H^1(B)$ với $Tv = g$ khi và chỉ khi
$$ E(g) = \pi \sum_{k=1}^\infty k \, (a_k^2 + b_k^2) < \infty . $$ {#eq:esb-disc-energy}
Trong trường hợp này, thác triển điều hòa $u$ thuộc $H^1(B)$ với $Tu = g$ và $\int_B |\nabla u|^2 \, dx = E(g)$, và $\int_B |\nabla v|^2 \, dx \ge E(g)$ với mọi $v \in H^1(B)$ có $Tv = g$.
:::

::: proof
*Điều kiện đủ.* Cho $u_N$ là tổng của các số hạng với $k \le N$. Các số hạng đôi một trực giao trong $L^2(B)$, và các gradient của chúng cũng vậy. Theo @ex:pne-disc, năng lượng của $u_N - u_M$ là $\pi \sum_{M < k \le N} k (a_k^2 + b_k^2)$, và tích phân của bình phương hàm này không vượt quá chính số đó. Vậy nếu $E(g) < \infty$ thì các $u_N$ tạo thành một dãy Cauchy trong $H^1(B)$. Giới hạn là $u$, với năng lượng $E(g)$. Vết của các $u_N$ là các tổng riêng của $g$, nên $Tu = g$.

*Điều kiện cần, và giá trị nhỏ nhất.* Cho $v \in H^1(B)$ với $Tv = g$. Trước hết cho $v$ thuộc lớp $C^1$ trên $\bar B$. Chứng minh của @eq:pne-fourier-bound dùng bất đẳng thức Bessel cho các hàm sin. Khi dùng cả các hàm cosin, nó cho
$$ \int_B |\nabla v|^2 \, dx \ge \pi \sum_{k=1}^M k \, (a_k^2 + b_k^2) $$
với mỗi $M$. Với $v$ tổng quát, lấy $v_j \to v$ trong $H^1(B)$ với $v_j$ thuộc lớp $C^1$ trên $\bar B$. Theo @thm:esb-trace, các vết hội tụ trong $L^2(\partial B)$, nên các hệ số hội tụ, và bất đẳng thức đúng cho $v$. Cho $M \to \infty$.
:::

Theo ngôn ngữ của N8, điều kiện này nói rằng $g \in H^{1/2}(\mathbb{T})$ (@def:ltwo-sobolev). Đây là nguyên lý Dirichlet của N9 với lớp hàm đúng: nó không cần dữ kiện biên trơn, và nó nói chính xác những dữ kiện nào được phép.

::: example ex:esb-three-data (Ba hàm trên biên)
1. *Một góc.* Cho $g(\theta) = |\theta|$ với $|\theta| \le \pi$. Khi đó $a_k = -\frac{4}{\pi k^2}$ với $k$ lẻ, và các hệ số khác với $k \ge 1$ đều bằng $0$. Vậy $E(g) = \frac{16}{\pi} \sum_{k \text{ lẻ}} k^{-3} = \frac{14 \, \zeta(3)}{\pi} = 5.357$.
2. *Một bước nhảy.* Cho $g = 1$ khi $0 < \theta < \pi$ và $g = -1$ khi $-\pi < \theta < 0$. Khi đó $b_k = \frac{4}{\pi k}$ với $k$ lẻ, và $E(g) = \frac{16}{\pi} \sum_{k \text{ lẻ}} \frac1k = \infty$. Không hàm nào trong $H^1(B)$ có vết này. Nhiệt độ của một đĩa có biên một nửa nóng và một nửa lạnh có năng lượng vô hạn.
3. *Hàm Hadamard.* Với $g = \sum_n n^{-2} \sin(n! \, \theta)$ của @prop:pne-hadamard, $E(g) = \pi \sum_n n! \, n^{-4} = \infty$, mặc dù $g$ liên tục.
:::

Vậy một vết chỉ có thể gián đoạn một cách tinh vi. Một bước nhảy là quá nhiều, nhưng $\log \log \frac{e}{|\theta|}$ gần $\theta = 0$ thì được phép, như @ex:esb-loglog trên một nửa đĩa cho thấy. @fig:esb-trace so sánh hàm thứ nhất với hàm thứ hai.

::: figure fig:esb-trace {fig=n11-esb-trace width=0.95}
Các đường mức của thác triển điều hòa trong đĩa với hai hàm trên biên. (a) $g = |\theta|$. Năng lượng là $5.357$. (b) Bước nhảy từ $-1$ tới $1$ tại hai điểm. Mọi đường mức đều chạy vào hai điểm này. Gần chúng, $|\nabla u|$ tăng như nghịch đảo của khoảng cách, và năng lượng là vô hạn.
:::

::: algorithm alg:esb-disc-energy (Năng lượng của một hàm điều hòa trong đĩa)
Đầu vào: các hệ số $a_k, b_k$ với $1 \le k \le K$, và số bước $N$ theo $r$, số bước $M$ theo $\theta$. Đầu ra: năng lượng theo @eq:esb-disc-energy, và năng lượng tính bằng các hiệu của $u$ trên lưới $r_i = \frac iN$, $\theta_j = \frac{2\pi j}{M}$. Với mỗi ô, cộng bình phương của các tỉ sai phân theo $r$ và theo $\theta$, nhân với diện tích của ô.
:::

```go file=examples/N11/sobolev/sobolev.go region=series
// SeriesEnergy returns pi times the sum of k(a_k^2 + b_k^2). The slices hold
// the coefficients from k = 1 on, and they have the same length.
func SeriesEnergy(a, b []float64) float64 {
    sum := 0.0
    for i := range a {
        sum += float64(i+1) * (a[i]*a[i] + b[i]*b[i])
    }
    return math.Pi * sum
}
```

```go file=examples/N11/sobolev/sobolev.go region=grid
// GridEnergy adds the squares of the quotients of differences of u over the
// cells of a polar grid with n steps in r and m steps in theta.
func GridEnergy(u func(r, theta float64) float64, n, m int) float64 {
    h, k := 1/float64(n), 2*math.Pi/float64(m)
    sum := 0.0
    old := make([]float64, m+1) // the row for the radius r - h
    for j := range old {
        old[j] = u(0, float64(j)*k)
    }
    for i := 1; i <= n; i++ {
        r := float64(i) * h
        weight := 1.0
        if i == n {
            weight = 0.5 // the trapezoidal rule at r = 1
        }
        now := make([]float64, m+1)
        for j := range now {
            now[j] = u(r, float64(j)*k)
        }
        for j := 0; j < m; j++ {
            ur := (now[j] - old[j]) / h
            ut := (now[j+1] - now[j]) / k
            sum += (ur*ur*(r-h/2) + weight*ut*ut/r) * h * k
        }
        old = now
    }
    return sum
}
```

Với mười cách chọn ngẫu nhiên các $a_k, b_k$ với $k \le 6$, và với $N = 400$, $M = 800$, hai năng lượng khớp nhau tới ba chữ số. Với góc và bước nhảy của @ex:esb-three-data, lưới cho các giá trị sau, với $M = 4N$ và với các số hạng tới $k = 199$ cho góc:

| $N$ | góc | bước nhảy |
| --- | --- | --- |
| $25$ | $5.362$ | $11.43$ |
| $50$ | $5.357$ | $13.20$ |
| $100$ | $5.357$ | $14.96$ |

Năng lượng của góc ổn định ngay lập tức. Năng lượng của bước nhảy tăng khoảng $1.77$ ở mỗi hàng và không bao giờ dừng. Gần một bước nhảy từ $-1$ tới $1$, gradient có độ dài $\frac{2}{\pi\rho}$ tại khoảng cách $\rho$, nên mỗi lần giảm một nửa khoảng cách nhỏ nhất, mỗi bước nhảy trong hai bước nhảy đóng góp thêm $\frac{4}{\pi^2} \cdot \pi \log 2$, tổng cộng là $\frac{8 \log 2}{\pi} = 1.765$.

## Hữu hạn hay vô hạn

Một chương trình cộng năng lượng trên một lưới luôn trả về một số hữu hạn, kể cả với một hàm không thuộc $H^1$. Với $u = |x|^{-a}$ trong hình cầu đơn vị của $\mathbb{R}^3$, cho $E_\varepsilon$ là năng lượng ngoài $B_\varepsilon$. Theo phép tính của @eq:esb-power-energy
$$ E_\varepsilon = 4\pi a^2 \int_\varepsilon^1 r^{-2a} \, dr , \qquad \frac{E_{\varepsilon/4} - E_{\varepsilon/2}}{E_{\varepsilon/2} - E_\varepsilon} = 2^{2a - 1} . $$ {#eq:esb-ratio}
Năng lượng hữu hạn khi và chỉ khi tỉ số này nhỏ hơn $1$. Khi đó các số gia tạo thành một chuỗi hình học hội tụ, và tổng của nó cho biết còn thiếu bao nhiêu.

::: algorithm alg:esb-power-energy (Năng lượng của một lũy thừa ngoài một hình cầu nhỏ)
Đầu vào: $a > 0$, một bán kính $\varepsilon < 1$ và một số chẵn $N$. Đầu ra: $E_\varepsilon$ khi $n = 3$. Thay $r = e^{-s}$, nên $E_\varepsilon = 4\pi a^2 \int_0^{\log(1/\varepsilon)} e^{(2a - 1)s} \, ds$, và dùng công thức Simpson với $N$ bước.
:::

```go file=examples/N11/sobolev/sobolev.go region=power
// PowerEnergy returns the energy of |x|^(-a) in the unit ball of space outside
// the ball of radius eps, by Simpson's rule with n steps in s = log(1/r).
func PowerEnergy(a, eps float64, n int) float64 {
    h := math.Log(1/eps) / float64(n)
    sum := 0.0
    for i := 0; i <= n; i++ {
        weight := 2.0
        if i == 0 || i == n {
            weight = 1
        } else if i%2 == 1 {
            weight = 4
        }
        sum += weight * math.Exp((2*a-1)*float64(i)*h)
    }
    return 4 * math.Pi * a * a * sum * h / 3
}
```

Với $\varepsilon = 10^{-3}$, tỉ số @eq:esb-ratio là $0.871$ khi $a = 0.4$, là $1.000$ khi $a = 0.5$, và là $1.149$ khi $a = 0.6$. @exr:esb-compute-powers yêu cầu tính các năng lượng.

::: pitfall pit:esb-grid-energy (Một số hữu hạn không phải là chứng minh)
Tại $\varepsilon = 10^{-3}$, các năng lượng khi $a = 0.45$ và $a = 0.55$ là $12.69$ và $37.83$. Trong trường hợp thứ nhất, một nửa của năng lượng $25.45$ vẫn còn thiếu, trong trường hợp thứ hai còn thiếu một phần vô hạn. Hãy tính năng lượng trên ba lưới và xem tỉ số @eq:esb-ratio.
:::

::: check chk:esb-computing
1. Tìm năng lượng của hàm điều hòa trong đĩa với giá trị biên $\cos^2 \theta$.
2. Hàm $g$ trên biên có $a_k = \frac{1}{k}$ và $b_k = 0$. Nó có là vết của một hàm trong $H^1(B)$ không? Còn khi $a_k = \frac{1}{k \log(k + 1)}$?
3. Trên ba lưới, năng lượng của một hàm là $3.00$, $3.40$ và $3.60$, với $\varepsilon$, $\frac\varepsilon2$ và $\frac\varepsilon4$. Hãy ước lượng giới hạn.
:::
