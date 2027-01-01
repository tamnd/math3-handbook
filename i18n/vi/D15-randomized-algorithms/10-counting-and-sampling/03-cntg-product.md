---
title: "Tích của các ước lượng"
source: content/D15-randomized-algorithms/10-counting-and-sampling/03-cntg-product.md
source_hash: "6bf3c86c"
translator: agent
reviewed_by: ""
---

Chúng ta ước lượng mỗi tỉ số $\rho_i$ bằng một trung bình của các mẫu, và nhân các ước lượng với nhau. Các tỉ số bị chặn xa khỏi số $0$, nên mỗi ước lượng có một sai số tương đối nhỏ. Câu hỏi là các sai số tương đối của $\ell$ thừa số cộng dồn lại như thế nào trong tích. Câu trả lời chỉ dùng các trung bình và các phương sai của các thừa số, và một bất đẳng thức của Chebyshev.

::: theorem thm:cntg-product-estimator (Bộ ước lượng tích) {lean="none: planned for Math3/D15/Ch10Counting.lean, with the factors as independent real random variables"}
Cho $c > 0$, cho $s \ge 1$ và $\ell \ge 1$ là các số nguyên, và cho $X_1, \dots, X_\ell$ là các biến ngẫu nhiên độc lập có các trung bình $\mu_i = \mathbb{E} X_i > 0$ và
$$
\operatorname{Var} X_i \le \frac{c \, \mu_i^2}{s}
    \qquad (1 \le i \le \ell).
$$
Cho $Y = X_1 X_2 \cdots X_\ell$. Khi đó $\mathbb{E} Y = \mu_1 \cdots \mu_\ell$ và
$$
\frac{\operatorname{Var} Y}{(\mathbb{E} Y)^2}
    = \prod_{i=1}^{\ell}
    \Big(1 + \frac{\operatorname{Var} X_i}{\mu_i^2}\Big) - 1
    \le \Big(1 + \frac{c}{s}\Big)^{\ell} - 1 .
$$
Nếu thêm vào đó $0 < \varepsilon \le 1$ và $s \ge 16 c \ell/\varepsilon^2$ thì $\operatorname{Var} Y/(\mathbb{E} Y)^2 \le \varepsilon^2/8$ và
$$
\mathbb{P}\big(|Y - \mathbb{E} Y| \ge \varepsilon \, \mathbb{E} Y\big)
    \le \tfrac18 .
$$
:::

::: proof
Các biến là độc lập, nên trung bình của một tích là tích của các trung bình. Điều này cho $\mathbb{E} Y = \prod \mu_i$. Các bình phương $X_1^2, \dots, X_\ell^2$ cũng độc lập, nên
$$
\mathbb{E} Y^2 = \prod_{i=1}^{\ell} \mathbb{E} X_i^2
    = \prod_{i=1}^{\ell} \big(\mu_i^2 + \operatorname{Var} X_i\big) .
$$
Hãy chia cho $(\mathbb{E} Y)^2 = \prod \mu_i^2$ và trừ đi $1$. Vì $\operatorname{Var} Y = \mathbb{E} Y^2 - (\mathbb{E} Y)^2$, đây là đẳng thức của định lý. Mỗi thừa số không quá $1 + c/s$, và điều này cho cận.

Bây giờ cho $s \ge 16 c \ell/\varepsilon^2$. Vì $1 + t \le e^t$ với mọi số thực $t$,
$$
\Big(1 + \frac{c}{s}\Big)^{\ell} \le e^{c \ell/s}
    \le e^{\varepsilon^2/16} .
$$
Với $0 \le t \le 1$, ta có $t^j \le t^2$ với $j \ge 2$, nên
$$
e^t = 1 + t + \sum_{j \ge 2} \frac{t^j}{j!} \le 1 + t + t^2 (e - 2)
    \le 1 + 2t .
$$
Do đó $e^{\varepsilon^2/16} - 1 \le \varepsilon^2/8$. Bất đẳng thức Chebyshev (@thm:chebyshev-inequality) với độ lệch $t = \varepsilon \, \mathbb{E} Y$ cho
$$
\mathbb{P}\big(|Y - \mathbb{E} Y| \ge \varepsilon \, \mathbb{E} Y\big)
    \le \frac{\operatorname{Var} Y}{\varepsilon^2 (\mathbb{E} Y)^2}
    \le \frac{\varepsilon^2/8}{\varepsilon^2} = \frac18 .
$$
:::

Chúng ta gọi $Y$ là **bộ ước lượng tích** của tích $\mu_1 \cdots \mu_\ell$. Phương sai tương đối của nó tăng như $c \ell/s$. Vậy $s$ phải tăng tuyến tính theo số thừa số $\ell$, và tổng số mẫu $\ell s$ tăng như $\ell^2$. Một thừa số $\ell$ bị mất vì các sai số của các thừa số cộng dồn lại, và cận $(1 + c/s)^\ell - 1 \approx c\ell/s$ cho thấy rằng sự mất mát này là có thật khi mọi phương sai đều gần cận của chúng.

::: corollary cor:cntg-median-product (Trung vị của các tích) {lean="none: planned for Math3/D15/Ch10Counting.lean, from the median lemma of exr:cntg-lean-median and ProbabilityTheory.HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun"}
Dưới các giả thiết của @thm:cntg-product-estimator với $s \ge 16 c \ell/\varepsilon^2$, cho $0 < \delta < 1$, và cho $M$ là trung vị của $2k + 1$ bản sao độc lập của $Y$, trong đó $2k + 1 \ge 8 \ln(1/\delta)$. Khi đó
$$
\mathbb{P}\big((1 - \varepsilon) \mathbb{E} Y \le M
    \le (1 + \varepsilon) \mathbb{E} Y\big) \ge 1 - \delta .
$$
Nếu mọi bản sao đều dương thì trung vị của các nghịch đảo $1/Y$ là $1/M$.
:::

::: proof
Theo @thm:cntg-product-estimator, mỗi bản sao $Z_j$ thỏa mãn $\mathbb{P}(|Z_j - \mathbb{E} Y| > \varepsilon \, \mathbb{E} Y) \le \frac18 \le \frac14$. Mẹo trung vị (@prop:bins-median-trick) với $\theta = \mathbb{E} Y$ và sai số $\varepsilon \, \mathbb{E} Y$ cho $\mathbb{P}(|M - \mathbb{E} Y| > \varepsilon \, \mathbb{E} Y) \le \delta$. Đây là khẳng định. Với câu cuối cùng, $t \mapsto 1/t$ đảo ngược thứ tự của các số dương. Vậy bản sao ở vị trí giữa là như nhau cho các bản sao và cho các nghịch đảo của chúng, vì số bản sao là lẻ.
:::

## Các cặp ghép với các mẫu chính xác

Giả sử chúng ta có thể rút các cặp ghép đều chính xác của mỗi đồ thị $G_i$. Hãy cố định $s$, và với mỗi $i$, rút $s$ cặp ghép đều độc lập của $G_i$, với các bit ngẫu nhiên mới cho mỗi $i$. Cho $X_i$ là tỉ lệ các cặp ghép trong số này không chứa $e_i$. Khi đó $s X_i$ có phân phối nhị thức với các tham số $s$ và $\rho_i$, nên $\mathbb{E} X_i = \rho_i$ và
$$
\operatorname{Var} X_i = \frac{\rho_i (1 - \rho_i)}{s}
    = \frac{\rho_i^2}{s} \Big(\frac{1}{\rho_i} - 1\Big)
    \le \frac{\rho_i^2}{s} ,
$$
vì $\rho_i \ge \frac12$ theo @prop:cntg-matching-ratios. Vậy @thm:cntg-product-estimator đúng với $c = 1$ và $\ell = m$. Hãy chạy phương pháp với $\varepsilon/2$ thay cho $\varepsilon$, tức là với $s = \lceil 64 m/\varepsilon^2 \rceil$. Khi đó với xác suất ít nhất là $\frac78$, tích $Y$ nằm trong phạm vi thừa số $1 \pm \varepsilon/2$ của $\mathbb{E} Y = 1/|\mathcal{M}(G)|$. Với $\varepsilon \le 1$, ta có $1/(1 + \varepsilon/2) \ge 1 - \varepsilon$ và $1/(1 - \varepsilon/2) \le 1 + \varepsilon$; bất đẳng thức thứ hai đúng vì $(1 + \varepsilon)(1 - \varepsilon/2) = 1 + \varepsilon(1 - \varepsilon)/2 \ge 1$. Vậy $1/Y$ nằm trong phạm vi thừa số $1 \pm \varepsilon$ của $|\mathcal{M}(G)|$. Trung vị của $\lceil 8 \ln(1/\delta) \rceil$ lần chạy, làm tròn lên thành một số lẻ, cho một ước lượng $(\varepsilon, \delta)$ theo @cor:cntg-median-product. Nếu một lần chạy cho $Y = 0$, hãy đặt $1/Y = +\infty$. Ánh xạ $y \mapsto 1/y$ đảo ngược thứ tự, nên trung vị của các nghịch đảo vẫn là $1/M$, và $M > 0$ trên biến cố của @cor:cntg-median-product.

```go file=examples/D15/counting/counting.go region=product
// ProductMatchings runs the product estimator for the number of matchings of
// g once, with s exact samples for each ratio. It returns the estimate 1/Y
// and the product Y of the sample means.
func ProductMatchings(g *Graph, s int, rng *rand.Rand) (float64, float64) {
    y := 1.0
    for i := 1; i <= len(g.Edges); i++ {
        gi := NewCounter(g.Prefix(i))
        e := g.Edges[i-1]
        hit := 0
        for k := 0; k < s; k++ {
            if !gi.Sample(gi.All(), rng).Has(e) {
                hit++
            }
        }
        y *= float64(hit) / float64(s)
    }
    if y == 0 {
        return 0, 0
    }
    return 1 / y, y
}

```

Hàm `Sample` của gói rút một cặp ghép đều chính xác của một đồ thị nhỏ. Nó đi xuống cây của @ex:cntg-self-reducible và dùng các số đếm chính xác, như @exr:cntg-exact-sampler giải thích. Các số đếm chính xác chỉ có thể có với các đồ thị nhỏ, nên đây là một phép thử của bộ ước lượng chứ không phải một phương pháp cho các đồ thị lớn. Với các đồ thị lớn, các mẫu đến từ một xích Markov, và @sec:cntg-jvv-counting xử lý độ chệch mà xích để lại.

::: example ex:cntg-path8 (Đường đi có tám đỉnh)
Đường đi $P_n$ có $n$ đỉnh có $2, 3, 5, 8, 13, 21, 34$ cặp ghép với $n = 2, \dots, 8$, là các số Fibonacci (@exr:cntg-fibonacci). Hãy lấy các cạnh của $P_8$ theo thứ tự của chúng dọc theo đường đi. Khi đó $G_i$ là đường đi có $i$ cạnh và $i + 1$ đỉnh, cùng với các đỉnh cô lập, và các tỉ số là
$$
\rho_1, \dots, \rho_7 = \tfrac12, \tfrac23, \tfrac35, \tfrac58,
    \tfrac{8}{13}, \tfrac{13}{21}, \tfrac{21}{34} .
$$
Với $\varepsilon = \frac12$, $c = 1$ và $\ell = 7$, định lý đòi $s = \lceil 16 \cdot 7 \cdot 4 \rceil = 448$ mẫu cho mỗi tỉ số. Chương trình `TestNumbersPathVariance` tính phương sai tương đối chính xác $\prod (1 + (1 - \rho_i)/(s \rho_i)) - 1 \approx 0.01037$. Cận của định lý là $(1 + \frac{1}{448})^7 - 1 \approx 0.01573$, và $\varepsilon^2/8 = 0.03125$. @fig:cntg-variance cho thấy giá trị chính xác và cận như các hàm của $s$.

Chương trình `TestNumbersPathSimulation` chạy bộ ước lượng $10000$ lần với bộ sinh `rand.NewPCG(2026, 10)`. Trung bình của các ước lượng $1/Y$ là $34.35$, với khoảng tin cậy $95\%$ là $34.35 \pm 0.07$, và độ lệch chuẩn của chúng là $3.53$. Trong $10000$ ước lượng, $9999$ ước lượng nằm trong phạm vi $50\%$ quanh $34$ và $6709$ ước lượng nằm trong phạm vi $10\%$.
:::

::: figure fig:cntg-variance {fig=d15-cntg-variance width=0.85}
Phương sai tương đối của bộ ước lượng tích cho $P_8$ theo số mẫu $s$ cho mỗi tỉ số, trên các trục lôgarit. Đường cong trên là cận $(1 + 1/s)^7 - 1$ của @thm:cntg-product-estimator, đường cong dưới là giá trị chính xác, và đường thẳng là $\varepsilon^2/8$ với $\varepsilon = \frac12$. Vạch đánh dấu nằm tại $s = 448$.
:::

::: pitfall pit:cntg-reciprocal-bias (Nghịch đảo bị chệch)
Trung bình $34.35$ của các ước lượng trong @ex:cntg-path8 lớn hơn số đếm thật $34$, và khoảng tin cậy $95\%$ không chứa $34$. Đây không phải là một lỗi của chương trình. Hàm $t \mapsto 1/t$ lồi trên $(0, \infty)$, nên bất đẳng thức Jensen cho $\mathbb{E}[1/Y] \ge 1/\mathbb{E} Y$, với dấu bằng chỉ khi $Y$ là hằng số. Định lý không khẳng định rằng $1/Y$ là không chệch. Nó khẳng định rằng $1/Y$ có một sai số tương đối nhỏ với một xác suất cao, và đây là điều mà một sơ đồ cần.
:::

::: check chk:cntg-product

1. @thm:cntg-product-estimator đòi bao nhiêu mẫu cho mỗi tỉ số khi $c = 1$, $\ell = 7$ và $\varepsilon = \frac14$?
2. Vì sao các mẫu cho các tỉ số khác nhau phải dùng các bit ngẫu nhiên độc lập?
:::
