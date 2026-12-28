---
title: Các bổ đề của Borel và Cantelli
source: content/P3-probability-theory/03-independence-zero-one/04-indep-borel-cantelli.md
source_hash: "2404f155"
translator: agent
reviewed_by: ""
---

Hai bổ đề của Borel và Cantelli trong P1 quyết định xem có vô hạn biến cố của một dãy xảy ra hay không. Bổ đề thứ nhất không cần tính độc lập. Trong P1, bổ đề thứ hai cần tính độc lập toàn phần, và mục này chỉ ra rằng tính độc lập từng đôi là đủ, thậm chí ít hơn nữa cũng đủ. Ví dụ là ví dụ của phần mở đầu: các chuỗi mặt ngửa liên tiếp dài.

::: example ex:indep-run-events (Các chuỗi liên tiếp bắt đầu tại $n$)
Tung một đồng xu cân đối mãi mãi. Với $c > 0$ và $n \ge 2$, đặt $r_n = \lceil c \log_2 n \rceil$, và gọi $A_n$ là biến cố các lần tung $n, n + 1, \ldots, n + r_n - 1$ đều ra mặt ngửa: một chuỗi ít nhất $r_n$ mặt ngửa liên tiếp bắt đầu tại $n$. Đặt $A_1 = \varnothing$. Khi đó $\mathbb{P}(A_n) = 2^{-r_n}$, và
$$ n^{-c} / 2 \le 2^{-r_n} \le n^{-c} . $$
Vậy $\sum_n \mathbb{P}(A_n)$ hữu hạn khi $c > 1$ và vô hạn khi $c \le 1$.

Trên một dãy lần tung với hạt giống $5$, chương trình đếm các $n$ trong $[2, N]$ mà $A_n$ xảy ra, và so sánh số đếm với kỳ vọng của nó $\sum_{n \le N} 2^{-r_n}$.

| $N$ | số đếm, $c = 0.8$ | kỳ vọng, $c = 0.8$ | số đếm, $c = 1.2$ | kỳ vọng, $c = 1.2$ |
| --- | --- | --- | --- | --- |
| $10^2$ | $5$ | $5.19$ | $2$ | $1.88$ |
| $10^3$ | $18$ | $10.62$ | $6$ | $2.40$ |
| $10^4$ | $30$ | $18.81$ | $6$ | $2.74$ |
| $10^5$ | $34$ | $32.15$ | $6$ | $2.95$ |
| $10^6$ | $43$ | $53.69$ | $6$ | $3.08$ |
| $10^7$ | $82$ | $86.33$ | $6$ | $3.16$ |

Với $c = 1.2$, số đếm dừng ở $6$ sau $N = 1000$, và kỳ vọng hội tụ. Với $c = 0.8$, số đếm tiếp tục tăng và ở gần kỳ vọng của nó, đại lượng tăng như $N^{0.2}$.
:::

@fig:indep-runs vẽ hai số đếm theo $\log_2 N$, cùng với các kỳ vọng của chúng.

::: figure fig:indep-runs {fig=p3-indep-runs width=0.8}
Số các $n \le N$ sao cho một chuỗi $r_n = \lceil c \log_2 n \rceil$ mặt ngửa liên tiếp bắt đầu tại $n$, theo $\log_2 N$, với $c = 0.8$ và $c = 1.2$. Các lần tung lấy từ bộ sinh của Python với hạt giống $5$, nên chúng khác các lần tung của bảng. Các đường nét đứt là các kỳ vọng $\sum_{n \le N} 2^{-r_n}$. Với $c = 0.8$, số đếm đi lên theo kỳ vọng của nó. Với $c = 1.2$, số đếm dừng lại sau một vài biến cố.
:::

Với $c > 1$, bổ đề thứ nhất giải thích bảng. P1 đã chứng minh nó, @thm:borel-cantelli-first, và N6 có nó cho mọi độ đo (@prop:mct-borel-cantelli): nếu $\sum_n \mathbb{P}(A_n) < \infty$ thì $\mathbb{P}(\limsup_n A_n) = 0$. Chứng minh chỉ có một dòng. Số biến cố xảy ra là $N_\infty = \sum_n \mathbf{1}_{A_n}$, và theo hội tụ đơn điệu $\mathbb{E}[N_\infty] = \sum_n \mathbb{P}(A_n) < \infty$, nên $N_\infty < \infty$ hầu chắc chắn.

Với $c \le 1$, chuỗi phân kỳ, nhưng bổ đề thứ hai của P1 không áp dụng được: các biến cố $A_n$ và $A_{n+1}$ dùng những lần tung chồng lên nhau, và chúng không độc lập. Hai biến cố của @pit:indep-overlap chồng lên nhau theo cùng cách đó.

## Bổ đề thứ hai với ít tính độc lập hơn

Chứng minh bổ đề thứ hai trong P1 dùng quy tắc nhân cho vô hạn biến cố. Chứng minh sau đây chỉ dùng kỳ vọng và phương sai, thông qua bất đẳng thức Chebyshev. Gọi $N_n = \sum_{k \le n} \mathbf{1}_{A_k}$ là số biến cố trong $A_1, \ldots, A_n$ xảy ra, và đặt $m_n = \mathbb{E}[N_n] = \sum_{k \le n} \mathbb{P}(A_k)$.

::: theorem thm:indep-borel-cantelli-pairwise (Bổ đề thứ hai cho các biến cố độc lập từng đôi)
1. Giả sử $m_n \to \infty$ và $\operatorname{Var}(N_n) / m_n^2 \to 0$. Khi đó $N_n / m_n \to 1$ theo xác suất, và $\mathbb{P}(\limsup_n A_n) = 1$.
2. Nếu các biến cố $A_n$ độc lập từng đôi và $\sum_n \mathbb{P}(A_n) = \infty$ thì $\operatorname{Var}(N_n) \le m_n$, và do đó $\mathbb{P}(\limsup_n A_n) = 1$.
:::

::: proof
Với phần 1, bất đẳng thức Chebyshev (@thm:chebyshev-inequality) cho, với mỗi $\varepsilon > 0$,
$$ \mathbb{P}\big( |N_n - m_n| \ge \varepsilon m_n \big) \le \frac{\operatorname{Var}(N_n)}{\varepsilon^2 m_n^2} \to 0 , $$
và đây chính là $N_n / m_n \to 1$ theo xác suất. Gọi $N_\infty = \lim_n N_n$ là số tất cả các biến cố xảy ra, khi đó $\limsup_n A_n = \{N_\infty = \infty\}$. Cố định $K$. Với mỗi $n$ có $m_n \ge 2K$, biến cố $\{N_n \ge m_n / 2\}$ chứa trong $\{N_\infty \ge K\}$. Do đó
$$ \mathbb{P}(N_\infty \ge K) \ge \mathbb{P}(N_n \ge m_n / 2) \ge 1 - \frac{4 \operatorname{Var}(N_n)}{m_n^2} \to 1 , $$
và $\mathbb{P}(N_\infty \ge K) = 1$ với mỗi $K$. Các biến cố $\{N_\infty \ge K\}$ giảm về $\{N_\infty = \infty\}$ khi $K \to \infty$, nên biến cố này có xác suất $1$.

Với phần 2, các hàm chỉ thị $\mathbf{1}_{A_k}$ độc lập từng đôi, nên theo @prop:indep-variance-pairwise
$$ \operatorname{Var}(N_n) = \sum_{k \le n} \mathbb{P}(A_k) \big(1 - \mathbb{P}(A_k)\big) \le m_n . $$
Do đó $\operatorname{Var}(N_n) / m_n^2 \le 1 / m_n \to 0$, và phần 1 áp dụng được.
:::

::: lean thm:indep-borel-cantelli-pairwise
:::

Phần 1 không cần tính độc lập nào; nó chỉ cần số đếm $N_n$ ở gần kỳ vọng của nó. Trong @ex:indep-run-events, chương trình tính phương sai chính xác của số đếm với $c = 0.8$. Tỉ số $\operatorname{Var}(N_n) / m_n^2$ bằng $0.228$ tại $n = 10^3$, $0.141$ tại $n = 10^4$ và $0.087$ tại $n = 10^5$, và nó giảm về $0$. Mệnh đề sau đây chứng minh điều này.

::: proposition prop:indep-runs-io (Các chuỗi liên tiếp có độ dài $c \log_2 n$)
Cho $A_n$ là các biến cố của @ex:indep-run-events. Với xác suất $1$, vô hạn biến cố $A_n$ xảy ra khi $c < 1$, và chỉ hữu hạn biến cố xảy ra khi $c > 1$.
:::

::: proof
Với $c > 1$, $\sum_n \mathbb{P}(A_n) \le \sum_n n^{-c} < \infty$, và @thm:borel-cantelli-first áp dụng được.

Cho $c < 1$. Biến cố $A_k$ phụ thuộc vào các lần tung trong cửa sổ $[k, k + r_k - 1]$. Với $j, k \le n$, các độ dài không vượt quá $r_n$, nên hai cửa sổ có $|j - k| \ge r_n$ thì rời nhau. Khi đó $A_j$ và $A_k$ độc lập theo @thm:indep-grouping, và $\operatorname{Cov}(\mathbf{1}_{A_j}, \mathbf{1}_{A_k}) = 0$. Với các cặp còn lại, $\operatorname{Cov}(\mathbf{1}_{A_j}, \mathbf{1}_{A_k}) \le \mathbb{P}(A_j \cap A_k) \le \mathbb{P}(A_k)$. Với mỗi $k$ có không quá $2 r_n - 1$ chỉ số $j$ với $|j - k| < r_n$, nên
$$ \operatorname{Var}(N_n) = \sum_{j, k \le n} \operatorname{Cov}(\mathbf{1}_{A_j}, \mathbf{1}_{A_k}) \le (2 r_n - 1) \, m_n . $$
Kỳ vọng tăng như một lũy thừa của $n$: $m_n \ge \frac12 \sum_{k=2}^{n} k^{-c} \ge \frac12 \int_2^{n} t^{-c} \, dt$, và với $n$ lớn, đại lượng này không nhỏ hơn một hằng số nhân với $n^{1-c}$. Ngoài ra $r_n \le c \log_2 n + 1$. Do đó $\operatorname{Var}(N_n) / m_n^2 \le (2 r_n - 1) / m_n \to 0$, và phần 1 của @thm:indep-borel-cantelli-pairwise áp dụng được.
:::

::: lean prop:indep-runs-io
:::

## Chuỗi liên tiếp dài nhất

Gọi $L_n$ là độ dài của chuỗi mặt ngửa liên tiếp dài nhất trong $n$ lần tung đầu tiên. Hình mở đầu gợi ý rằng $L_n$ ở gần $\log_2 n$. Hai bổ đề chứng minh điều đó.

::: proposition prop:indep-longest-run (Chuỗi mặt ngửa liên tiếp dài nhất)
Với các lần tung đồng xu cân đối, $L_n / \log_2 n \to 1$ hầu chắc chắn.
:::

::: proof
Cố định $\varepsilon \in (0, 1)$.

Cận trên. Giả sử $L_n \ge (1 + \varepsilon) \log_2 n$ với vô hạn $n$. Với mỗi $n$ như vậy, một chuỗi ít nhất $\lceil (1 + \varepsilon) \log_2 n \rceil$ mặt ngửa liên tiếp bắt đầu tại một vị trí $k_n \le n$ nào đó. Vì $\log_2 k_n \le \log_2 n$, biến cố $A_{k_n}$ của @ex:indep-run-events với $c = 1 + \varepsilon$ xảy ra. Các chuỗi liên tiếp dài ra khi $n$ tăng, và một chuỗi bắt đầu tại một vị trí cố định thì hữu hạn với xác suất $1$. Do đó có vô hạn vị trí phân biệt $k_n$ xuất hiện, và vô hạn biến cố $A_k$ xảy ra. Theo @prop:indep-runs-io, điều này có xác suất $0$. Vậy $\limsup_n L_n / \log_2 n \le 1 + \varepsilon$ hầu chắc chắn.

Cận dưới. Đặt $\ell = \lceil (1 - \varepsilon) \log_2 n \rceil$, và cắt $n$ lần tung đầu tiên thành $\lfloor n / \ell \rfloor$ khối rời nhau có độ dài $\ell$. Nếu $L_n < \ell$ thì không khối nào toàn mặt ngửa. Các khối độc lập theo @thm:indep-grouping, nên
$$ \mathbb{P}(L_n < \ell) \le (1 - 2^{-\ell})^{\lfloor n/\ell \rfloor} \le \exp\big( - 2^{-\ell} \lfloor n/\ell \rfloor \big) . $$
Ta có $2^{-\ell} \ge n^{-(1 - \varepsilon)} / 2$ và $\lfloor n/\ell \rfloor \ge n / (2\ell)$ khi $n$ lớn, nên số mũ không vượt quá $-n^{\varepsilon} / (4\ell)$. Vì $\ell \le \log_2 n + 1$, các cận này có tổng hữu hạn theo $n$. Theo @thm:borel-cantelli-first, $L_n \ge (1 - \varepsilon) \log_2 n$ với mọi $n$ lớn, hầu chắc chắn.

Lấy $\varepsilon = 1/j$ với $j = 2, 3, \ldots$; giao đếm được của các biến cố có xác suất $1$ có xác suất $1$.
:::

::: lean prop:indep-longest-run
:::

::: algorithm alg:indep-longest-run (Chuỗi mặt ngửa liên tiếp dài nhất) {lean="none: được các phép thử Go kiểm tra"}
Đầu vào: các lần tung $x_1, \ldots, x_n$, mỗi lần là mặt ngửa hoặc mặt sấp.

1. Đặt $\mathit{best} = 0$ và $\mathit{cur} = 0$.
2. Với $i$ từ $1$ đến $n$: nếu $x_i$ là mặt ngửa, cộng $1$ vào $\mathit{cur}$ và đặt $\mathit{best} = \max(\mathit{best}, \mathit{cur})$; nếu không, đặt $\mathit{cur} = 0$.
3. Trả về $\mathit{best}$.

Phân phối chính xác của $L_n$ có được từ vị trí của mặt sấp đầu tiên. Đặt $q_n = \mathbb{P}(L_n < m)$. Khi đó $q_n = 1$ với $n < m$, và $q_n = \sum_{j=1}^{m} 2^{-j} q_{n-j}$ với $n \ge m$: mặt sấp đầu tiên ở vị trí $j \le m$, sau $j - 1$ mặt ngửa, với xác suất $2^{-j}$.
:::

```go file=examples/P3/zeroone/zeroone.go region=longest
best, cur := 0, 0
for _, h := range xs {
    if h {
        cur++ // the run that ends here grows by one
        best = max(best, cur)
    } else {
        cur = 0 // a tail ends the run
    }
}
return best
```

```go file=examples/P3/zeroone/zeroone.go region=norun
if m <= 0 {
    return 0
}
q := make([]float64, n+1)
for i := 0; i <= n; i++ {
    if i < m {
        q[i] = 1 // too short for a run of m heads
        continue
    }
    s, w := 0.0, 0.5
    for j := 1; j <= m; j++ {
        s += w * q[i-j] // j-1 heads, then the first tail at place j
        w /= 2
    }
    q[i] = s
}
return q[n]
```

::: example ex:indep-longest-run-numbers (Chuỗi liên tiếp dài nhất qua các con số)
Chương trình kiểm tra hệ thức truy hồi bằng cách đếm tất cả $2^n$ dãy với $n \le 16$. Với $n = 100$, kỳ vọng chính xác là $\mathbb{E}[L_{100}] = 5.9918$, và $20000$ dãy mô phỏng với hạt giống $1$ cho trung bình $5.9989$. Các kỳ vọng chính xác với $n = 10, 100, 1000$ là $2.80$, $5.99$ và $9.30$, trong khi $\log_2 n$ bằng $3.32$, $6.64$ và $9.97$. Với $n = 2^{20}$, kỳ vọng là $19.33$, $\mathbb{P}(L_n \ge 23) = 0.061$ và $\mathbb{P}(L_n \le 17) = 0.135$. Kỳ vọng ở gần $\log_2 n - \frac23$, và độ phân tán không tăng theo $n$.

Trên ba dãy dài, chương trình tìm được các giá trị sau của $L_n$:

| $n$ | hạt giống $2$ | hạt giống $3$ | hạt giống $4$ | $\log_2 n$ |
| --- | --- | --- | --- | --- |
| $10^3$ | $10$ | $8$ | $9$ | $9.97$ |
| $10^4$ | $11$ | $12$ | $10$ | $13.29$ |
| $10^5$ | $17$ | $18$ | $18$ | $16.61$ |
| $10^6$ | $20$ | $18$ | $19$ | $19.93$ |
| $10^7$ | $32$ | $23$ | $22$ | $23.25$ |

Dãy với hạt giống $2$ có một chuỗi $32$ mặt ngửa liên tiếp kết thúc tại lần tung thứ $4506908$. Theo cận hợp, $\mathbb{P}(L_{10^7} \ge 32) \le 10^7 \cdot 2^{-32} \approx 0.002$, nên đây là một biến cố hiếm, và nó không mâu thuẫn với mệnh đề. Tỉ số $L_n / \log_2 n$ tiến tới $1$, trong khi $L_n - \log_2 n$ vẫn giữ độ phân tán vài đơn vị với mỗi $n$.
:::

::: check chk:indep-borel-cantelli
1. Cho $A_n$ độc lập với $\mathbb{P}(A_n) = 1/(n \log n)$ với $n \ge 2$. Có vô hạn biến cố xảy ra không?
2. Trong phần 1 của @thm:indep-borel-cantelli-pairwise, lấy $A_n = A$ với mọi $n$, với $\mathbb{P}(A) = \frac12$. Tính $m_n$ và $\operatorname{Var}(N_n) / m_n^2$. Giả thiết nào không thỏa?
3. Chuỗi mặt ngửa liên tiếp dài nhất trong $10^9$ lần tung đồng xu cân đối dài khoảng bao nhiêu?
:::
