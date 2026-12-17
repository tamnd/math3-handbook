---
title: Giới hạn và kỳ vọng
source: content/P3-probability-theory/02-expectation-integral/03-pexp-limits.md
source_hash: "bb590b04"
translator: agent
reviewed_by: ""
---

Ví dụ mở đầu có $X_n \to 0$ hầu chắc chắn và $\mathbb{E}[X_n] = 1$ với mỗi $n$. Một mô phỏng với nhiều quỹ đạo cho thấy cả hai điều đó cùng lúc, và nó còn cho thấy điều thứ ba: các kỳ vọng hội tụ, nhưng tới $1$ chứ không tới kỳ vọng $0$ của giới hạn. Trong giới hạn, khối lượng bị mất đi, và không có khối lượng nào được thêm vào.

::: example ex:pexp-spike-paths (Các gai trên nhiều quỹ đạo)
Rút $20\,000$ giá trị của $U$, với hạt giống $20$, và xét gai $X_n = n \, \mathbf{1}\{U < 1/n\}$ trên mỗi quỹ đạo. Bảng sau cho tỉ lệ các quỹ đạo có $X_n > \frac12$, trung bình mẫu của $X_n$, và tỉ lệ các quỹ đạo có $X_k = 0$ với mọi $k$ từ $n$ đến $4n$.

| $n$ | $\mathbb{P}(X_n > \frac12)$ | trung bình của $X_n$ | $X_k = 0$ trên $[n, 4n]$ |
| --- | --- | --- | --- |
| $16$ | $0.0652$ | $1.0432$ | $0.9348$ |
| $64$ | $0.0151$ | $0.9664$ | $0.9849$ |
| $256$ | $0.0037$ | $0.9600$ | $0.9962$ |

Cột đầu giảm như $1/n$, và cột cuối tăng tới $1$, nên hầu hết mọi quỹ đạo đều bằng $0$ kể từ một chỉ số nào đó. Trung bình mẫu vẫn ở gần $1$. Số ít quỹ đạo có $X_n \neq 0$ mang toàn bộ kỳ vọng, với giá trị lớn $n$.
:::

## Ba định lý hội tụ

N6 chứng minh ba định lý cho phép đổi chỗ giới hạn và tích phân. Trên một không gian xác suất, chúng được phát biểu như sau. Cho $X_1, X_2, \ldots$ và $X$ là các biến ngẫu nhiên.

- Hội tụ đơn điệu (@thm:mct-monotone). Nếu $0 \le X_1 \le X_2 \le \cdots$ và $X_n \to X$ hầu chắc chắn thì $\mathbb{E}[X_n] \to \mathbb{E}[X]$ trong $[0, \infty]$.
- Bổ đề Fatou (@thm:mct-fatou). Nếu $X_n \ge 0$ thì $\mathbb{E}[\liminf_n X_n] \le \liminf_n \mathbb{E}[X_n]$.
- Hội tụ bị chặn (@thm:mct-dominated). Nếu $X_n \to X$ hầu chắc chắn và $|X_n| \le Y$ với mỗi $n$, trong đó $\mathbb{E}[Y] < \infty$, thì $\mathbb{E}|X_n - X| \to 0$, và do đó $\mathbb{E}[X_n] \to \mathbb{E}[X]$.

Bổ đề Fatou giải thích điều thứ ba của @ex:pexp-spike-paths. Với $X_n \ge 0$ và $X_n \to X$ hầu chắc chắn, kỳ vọng của giới hạn không vượt quá giới hạn dưới của các kỳ vọng. Khối lượng có thể thoát đi trong giới hạn, nhưng không thể tự xuất hiện. Các gai không có biến chặn $Y$ nào với kỳ vọng hữu hạn: ứng viên nhỏ nhất là $\sup_n X_n$, và nó xấp xỉ $1/U$, với $\mathbb{E}[1/U] = \infty$.

Hội tụ đơn điệu cho kỳ vọng của một chuỗi các số hạng không âm, $\mathbb{E}\big[\sum_n X_n\big] = \sum_n \mathbb{E}[X_n]$ (N6, @prop:mct-series). Nhờ đó ta có thể chứng minh một dạng mạnh của đẳng thức Wald trong P1 (@thm:wald-identity). Dạng mới không cần mômen nào của $N$, và các số hạng không cần độc lập với $N$, mà chỉ cần độc lập với biến cố chúng được dùng.

::: proposition prop:pexp-random-sum (Đẳng thức Wald cho các số hạng không âm)
Cho $X_1, X_2, \ldots \ge 0$ là các biến ngẫu nhiên có chung một kỳ vọng $\mu \in [0, \infty]$, và cho $N$ là một biến ngẫu nhiên nhận giá trị trong $\{0, 1, 2, \ldots\}$. Giả sử với mỗi $i \ge 1$, $X_i$ độc lập với biến cố $\{N \ge i\}$. Khi đó
$$ \mathbb{E}\Big[\sum_{i=1}^N X_i\Big] = \mu \, \mathbb{E}[N] \quad \text{trong } [0, \infty] , $$
với quy ước $0 \cdot \infty = 0$.
:::

::: proof
Viết tổng ngẫu nhiên thành một chuỗi các số hạng không âm, $\sum_{i=1}^N X_i = \sum_{i \ge 1} X_i \mathbf{1}\{N \ge i\}$. Theo hội tụ đơn điệu cho chuỗi và theo tính độc lập (@thm:expectation-product-independent, ở dạng cho các biến không âm),
$$ \mathbb{E}\Big[\sum_{i=1}^N X_i\Big] = \sum_{i \ge 1} \mathbb{E}\big[X_i \mathbf{1}\{N \ge i\}\big] = \mu \sum_{i \ge 1} \mathbb{P}(N \ge i) = \mu \, \mathbb{E}[N] , $$
trong đó bước cuối là công thức đuôi cho một biến nhận giá trị nguyên (@prop:tail-formula).
:::

Điều kiện được thỏa khi $N$ độc lập với cả dãy, như trong P1. Nó cũng được thỏa khi các $X_i$ độc lập và quyết định $N \ge i$, tức là dùng số hạng $X_i$, chỉ phụ thuộc vào $X_1, \ldots, X_{i-1}$. Khi đó $N$ là một thời điểm dừng, chủ đề của Chương 10. Với $N$ có phân phối Poisson với kỳ vọng $3$ và các $X_i$ có phân phối mũ với kỳ vọng $1$, $200\,000$ lần chạy với hạt giống $6$ cho kỳ vọng $2.9996$ của tổng ngẫu nhiên, và giá trị chính xác là $3$.

## Bao nhiêu khối lượng thoát đi

Các gai mất toàn bộ kỳ vọng của chúng trong giới hạn. Mệnh đề tiếp theo đo lượng mất mát này cho mỗi dãy. Nó tách $X_n$ tại một mức $K$ thành một phần bị chặn, do hội tụ bị chặn kiểm soát, và phần nằm trên $K$.

::: proposition prop:pexp-escape (Khối lượng thoát đi)
Cho $X_n \ge 0$ và $X_n \to X$ hầu chắc chắn, với $\mathbb{E}[X] < \infty$. Khi đó
$$ \limsup_{n \to \infty} \mathbb{E}[X_n] - \mathbb{E}[X] = \lim_{K \to \infty} \limsup_{n \to \infty} \mathbb{E}\big[(X_n - K)^+\big] , $$
trong $[0, \infty]$, và giới hạn theo $K$ tồn tại vì biểu thức không tăng theo $K$. Nói riêng, $\mathbb{E}[X_n] \to \mathbb{E}[X]$ khi và chỉ khi vế phải bằng $0$.
:::

::: proof
Với mỗi $K > 0$, $X_n = \min(X_n, K) + (X_n - K)^+$. Phần bị chặn tiến tới $\min(X, K)$ hầu chắc chắn và bị chặn bởi hằng số $K$, nên $\mathbb{E}[\min(X_n, K)] \to \mathbb{E}[\min(X, K)]$. Do đó
$$ \limsup_n \mathbb{E}[X_n] = \mathbb{E}[\min(X, K)] + \limsup_n \mathbb{E}\big[(X_n - K)^+\big] . $$
Khi $K \to \infty$, $\mathbb{E}[\min(X, K)] \uparrow \mathbb{E}[X]$ theo hội tụ đơn điệu, và $\mathbb{E}[X] < \infty$. Vậy số hạng thứ hai hội tụ tới $\limsup_n \mathbb{E}[X_n] - \mathbb{E}[X]$, và nó không tăng theo $K$ vì $(x - K)^+$ cũng như vậy. Vế trái $\ge 0$ theo bổ đề Fatou. Nếu vế phải bằng $0$ thì $\limsup_n \mathbb{E}[X_n] = \mathbb{E}[X] \le \liminf_n \mathbb{E}[X_n]$, lại theo bổ đề Fatou, nên các kỳ vọng hội tụ.
:::

Với các gai và $n > K$, $\mathbb{E}[(X_n - K)^+] = (n - K)/n \to 1$, nên khối lượng thoát đi bằng $1$ với mỗi $K$, đúng bằng $\limsup \mathbb{E}[X_n] - \mathbb{E}[X] = 1 - 0$. Vì $x \mathbf{1}\{x > 2K\} \le 2 (x - K)^+ \le 2x \mathbf{1}\{x > K\}$ với $x \ge 0$, lượng thoát đi bằng $0$ đúng khi các kỳ vọng đuôi $\mathbb{E}[X_n \mathbf{1}\{X_n > K\}]$ nhỏ với $K$ lớn và $n$ lớn. Mục tiếp theo biến điều này thành một tính chất của một họ, tính khả tích đều.

::: pitfall pit:pexp-fatou-direction (Bất đẳng thức Fatou chỉ có một chiều)
Bổ đề Fatou cần $X_n \ge 0$, hoặc một cận dưới bởi một biến khả tích. Với $X_n = -n \, \mathbf{1}\{U < 1/n\}$, ta có $\liminf_n X_n = 0$ hầu chắc chắn, nên $\mathbb{E}[\liminf_n X_n] = 0 > -1 = \liminf_n \mathbb{E}[X_n]$. Khối lượng thoát ra $-\infty$ làm bất đẳng thức không còn đúng.
:::

::: check chk:pexp-limits
1. Cho $X_n = n^2 \, \mathbf{1}\{U < 1/n\}$. Tìm giới hạn hầu chắc chắn và $\mathbb{E}[X_n]$. Định lý hội tụ nào không áp dụng được, và vì sao?
2. Cho $N$ có phân phối hình học trên $\{1, 2, \ldots\}$ với kỳ vọng $4$ và cho mỗi $X_i$ có phân phối đều trên $[0, 1]$, độc lập với $N$. Tìm kỳ vọng của $X_1 + \cdots + X_N$.
3. Với các gai, tính $\mathbb{E}[X_n \mathbf{1}\{X_n > K\}]$ khi $n > K$ và khi $n \le K$.
:::
