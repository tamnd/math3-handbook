---
title: Chuỗi có tổng các phương sai hữu hạn
source: content/P3-probability-theory/04-strong-law/03-slaw-variance-series.md
source_hash: "9a121c37"
translator: agent
reviewed_by: ""
---

Bất đẳng thức cực đại kiểm soát cùng một lúc mọi tổng riêng sau một vị trí $m$. Nếu các phương sai sau $m$ có tổng nhỏ thì mọi tổng riêng này đều ở gần $S_m$, với xác suất gần $1$. Đây là tiêu chuẩn Cauchy cho chuỗi, trên một biến cố có xác suất lớn.

## Định lý của Khinchin và Kolmogorov

::: theorem thm:slaw-variance-series (Chuỗi có tổng các phương sai hữu hạn)
Cho $X_1, X_2, \ldots$ độc lập với kỳ vọng $0$, và giả sử $\sum_n \operatorname{Var}(X_n) < \infty$. Khi đó $\sum_n X_n$ hội tụ hầu chắc chắn. Tổng $S$ của nó có kỳ vọng $0$ và phương sai $\sum_n \operatorname{Var}(X_n)$, và $S_n \to S$ trong $L^2$.
:::

::: proof
Cố định $m$ và $\varepsilon > 0$, và đặt $M_m = \sup_{k > m} |S_k - S_m|$. Theo @thm:slaw-maximal, áp dụng cho $X_{m+1}, \ldots, X_n$,
$$ \mathbb{P}\Big( \max_{m < k \le n} |S_k - S_m| > \varepsilon \Big) \le \frac{1}{\varepsilon^2} \sum_{m < k \le n} \operatorname{Var}(X_k) \le \frac{1}{\varepsilon^2} \sum_{k > m} \operatorname{Var}(X_k) . $$
Các biến cố ở vế trái tăng theo $n$, và hợp của chúng là $\{M_m > \varepsilon\}$. Theo tính liên tục từ dưới, $\mathbb{P}(M_m > \varepsilon) \le \varepsilon^{-2} \sum_{k > m} \operatorname{Var}(X_k)$.

Đặt $W_m = \sup_{j, k > m} |S_j - S_k|$. Khi đó $W_m \le 2 M_m$, và $W_m$ giảm theo $m$ về một giới hạn $W$. Với mỗi $m$,
$$ \mathbb{P}(W > 2 \varepsilon) \le \mathbb{P}(W_m > 2 \varepsilon) \le \mathbb{P}(M_m > \varepsilon) \le \frac{1}{\varepsilon^2} \sum_{k > m} \operatorname{Var}(X_k) , $$
và vế phải tiến tới $0$ khi $m \to \infty$, vì chuỗi các phương sai hội tụ. Vậy $\mathbb{P}(W > 2\varepsilon) = 0$ với mỗi $\varepsilon$, và $W = 0$ hầu chắc chắn, như một hợp đếm được theo $\varepsilon = 1/j$ cho thấy. Trên $\{W = 0\}$, dãy $(S_n)$ là một dãy Cauchy các số thực, nên nó hội tụ.

Với phần thứ hai, $\mathbb{E}[(S_n - S_m)^2] = \sum_{m < k \le n} \operatorname{Var}(X_k)$ với $m < n$. Vậy $(S_n)$ là một dãy Cauchy trong $L^2$, và nó có giới hạn trong $L^2$. Theo bất đẳng thức Chebyshev, hội tụ trong $L^2$ kéo theo hội tụ theo xác suất. Do đó có một dãy con hội tụ hầu chắc chắn về giới hạn này (@prop:pexp-subsequence), và giới hạn đó là $S$. Khi đó $\mathbb{E}[S] = \lim \mathbb{E}[S_n] = 0$ và $\operatorname{Var}(S) = \lim \operatorname{Var}(S_n) = \sum_n \operatorname{Var}(X_n)$.
:::

::: lean thm:slaw-variance-series
:::

Định lý trả lời câu hỏi đầu tiên của chương: chuỗi điều hòa có dấu ngẫu nhiên hội tụ hầu chắc chắn, vì $\sum_k 1/k^2 < \infty$. Tổng của nó có phương sai $\pi^2/6$, như trong @ex:slaw-harmonic-law. Nếu các số hạng không có kỳ vọng $0$, định lý áp dụng được cho $X_n - \mathbb{E}[X_n]$. Vậy $\sum_n X_n$ hội tụ hầu chắc chắn khi $\sum_n \mathbb{E}[X_n]$ hội tụ và $\sum_n \operatorname{Var}(X_n) < \infty$.

::: example ex:slaw-uniform-terms (Các số hạng có phân phối đều)
Cho $X_n$ có phân phối đều trên $[-1/n, 1/n]$, độc lập. Khi đó $\mathbb{E}[X_n] = 0$ và $\operatorname{Var}(X_n) = 1/(3n^2)$, với tổng $\pi^2/18 = 0.548$. Vậy $\sum_n X_n$ hội tụ hầu chắc chắn, và tổng của nó có độ lệch chuẩn $0.740$. Điều tương tự cũng đúng với $X_n$ có phân phối đều trên $[-n^{-0.51}, n^{-0.51}]$, với các phương sai $n^{-1.02}/3$, dù các số hạng lớn hơn nhiều.
:::

## Chuỗi có dấu ngẫu nhiên

Với các số hạng $\varepsilon_n a_n$, điều kiện về phương sai cũng là điều kiện cần. Chứng minh dùng cận dưới của @lem:slaw-lower-maximal.

::: proposition prop:slaw-rademacher (Chuỗi có dấu ngẫu nhiên)
Cho $\varepsilon_1, \varepsilon_2, \ldots$ là các dấu cân đối độc lập, và $a_1, a_2, \ldots$ là các số thực. Nếu $\sum_n a_n^2 < \infty$ thì $\sum_n \varepsilon_n a_n$ hội tụ hầu chắc chắn. Nếu $\sum_n a_n^2 = \infty$ thì nó phân kỳ hầu chắc chắn.
:::

::: proof
Phần thứ nhất là @thm:slaw-variance-series, vì $\operatorname{Var}(\varepsilon_n a_n) = a_n^2$.

Với phần thứ hai, biến cố $C$ mà chuỗi hội tụ là một biến cố đuôi, nên $\mathbb{P}(C)$ bằng $0$ hoặc $1$ theo @thm:indep-kolmogorov-01. Giả sử $\mathbb{P}(C) = 1$. Các số hạng của một chuỗi hội tụ tiến tới $0$, và $|\varepsilon_n a_n| = |a_n|$, nên $a_n \to 0$, và $|a_n| \le c$ với mọi $n$, với một $c$ nào đó. Các tổng riêng của một chuỗi hội tụ thì bị chặn, nên $\sup_n |S_n| < \infty$ hầu chắc chắn. Chọn $\lambda$ sao cho $\mathbb{P}(\sup_n |S_n| \le \lambda) \ge \frac12$. Với mỗi $n$, @lem:slaw-lower-maximal cho
$$ \frac12 \le \mathbb{P}\Big( \max_{k \le n} |S_k| \le \lambda \Big) \le \frac{(\lambda + c)^2}{\sum_{k \le n} a_k^2} . $$
Vế phải tiến tới $0$ khi $\sum_k a_k^2 = \infty$. Đây là một mâu thuẫn, nên $\mathbb{P}(C) = 0$.
:::

::: lean prop:slaw-rademacher
:::

::: example ex:slaw-power-signs (Chuỗi các số hạng $\pm n^{-a}$)
Theo @prop:slaw-rademacher, $\sum_n \varepsilon_n n^{-a}$ hội tụ hầu chắc chắn với $a > \frac12$ và phân kỳ hầu chắc chắn với $a \le \frac12$. Chương trình tính tổng các phương sai $\sum_{n \le N} n^{-2a}$ tới $N = 10^6$: tổng này bằng $74.8071$ với $a = 0.4$, $5.2761$ với $a = 0.6$ và $1.6449$ với $a = 1$. Với $a = 0.4$, tổng tăng như $N^{0.2}/0.2$. Với $a = 0.6$, tổng tiến tới $\zeta(1.2) = 5.5916$, nhưng chậm: phần còn lại sau $N$ xấp xỉ $N^{-0.2}/0.2 = 0.32$.

Tại $a = \frac12$, phương sai tăng như $\log N$, và @fig:slaw-opening cho thấy độ phân tán của các đường đi tăng như $\sqrt{\log N}$. Một mô phỏng tới $10^6$ số hạng không thể phân biệt chắc chắn $a = 0.5$ với $a = 0.6$, nhưng định lý thì làm được.
:::

::: algorithm alg:slaw-random-series (Các đường đi và các đuôi của một chuỗi ngẫu nhiên) {lean="none: được các phép thử Go kiểm tra"}
Phần thứ nhất theo dõi một đường đi của $\sum_k \varepsilon_k a_k$ và ghi lại các tổng riêng tại các vị trí cho trước. Phần thứ hai ước lượng $\mathbb{P}(\max_{m < k \le n} |S_k - S_m| \ge \lambda)$ trên nhiều đường đi, và trả về giá trị đó cùng với cận $\sum_{m < k \le n} a_k^2 / \lambda^2$ của @thm:slaw-maximal. Bảng của @ex:slaw-tail-harmonic lấy từ phần này.

```go file=examples/P3/series/series.go region=paths
out := make([]float64, 0, len(ns))
s, k := 0.0, 0
for _, n := range ns {
    for k < n {
        k++
        s += Sign(rng) * a(k) // the next term eps_k a_k
    }
    out = append(out, s)
}
return out
```

```go file=examples/P3/series/series.go region=tail
hits := 0
for range paths {
    s := 0.0
    for k := m + 1; k <= n; k++ {
        s += Sign(rng) * a(k)
        if math.Abs(s) >= lambda { // the path leaves the band
            hits++
            break
        }
    }
}
v := 0.0
for k := m + 1; k <= n; k++ {
    v += a(k) * a(k)
}
return float64(hits) / float64(paths), v / (lambda * lambda)
```
:::

::: check chk:slaw-variance-series
1. Chuỗi $\sum_n \varepsilon_n / (\sqrt{n} \log n)$ có hội tụ hầu chắc chắn không? Còn $\sum_n \varepsilon_n / \sqrt{n \log n}$ thì sao?
2. Trong chứng minh của @thm:slaw-variance-series, vì sao chỉ ra $\mathbb{P}(|S_n - S_m| > \varepsilon) \to 0$ khi $m, n \to \infty$ là chưa đủ?
3. Cho $X_n$ độc lập với $\mathbb{E}[X_n] = 1/n$ và $\operatorname{Var}(X_n) = 1/n^2$. Chuỗi $\sum_n X_n$ có hội tụ hầu chắc chắn không?
:::
