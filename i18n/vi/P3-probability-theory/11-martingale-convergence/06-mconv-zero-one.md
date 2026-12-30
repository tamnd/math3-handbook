---
title: Luật 0-1 của Lévy
source: content/P3-probability-theory/11-martingale-convergence/06-mconv-zero-one.md
source_hash: "f5e5767e"
translator: agent
reviewed_by: ""
---

Trong bình Pólya bắt đầu từ một bi đỏ và một bi xanh, cho $A = \{M_\infty > \frac12\}$, biến cố bi đỏ thắng về lâu dài. Biết $n$ lần rút đầu tiên, với $R_n$ bi đỏ và $B_n$ bi xanh trong bình, bình bắt đầu lại từ $(R_n, B_n)$, nên theo @prop:mconv-polya giới hạn có phân phối beta $\beta_{R_n, B_n}$. Vậy
$$ \mathbb{P}(A \mid \mathcal{F}_n) = \int_{1/2}^1 \beta_{R_n, B_n}(\theta) \, d\theta . $$
Hàm Go `UrnAbove` tính tích phân này như một đuôi nhị thức. Dọc theo một quỹ đạo có thể xảy ra:

| số lần rút $n$ | $0$ | $1$ | $6$ | $50$ | $548$ |
|---|---|---|---|---|---|
| bình $(R_n, B_n)$ | $(1, 1)$ | $(2, 1)$ | $(5, 3)$ | $(30, 22)$ | $(300, 250)$ |
| $\mathbb{P}(A \mid \mathcal{F}_n)$ | $0.5$ | $0.75$ | $0.77344$ | $0.86878$ | $0.98362$ |

Tỉ lệ bi đỏ ở cuối là $0.545$, gần $\frac12$, nhưng xác suất có điều kiện của $A$ gần $1$. @fig:mconv-zero-one cho thấy hai mươi quỹ đạo. Mỗi quỹ đạo đi tới $0$ hoặc $1$, trong khi $\mathbb{P}(A) = \frac12$.

::: figure fig:mconv-zero-one {fig=p3-mconv-zero-one width=1.0 panels=2}
Xác suất có điều kiện để bi đỏ thắng trong bình Pólya, $\mathbb{P}(M_\infty > \frac12 \mid \mathcal{F}_n)$, với hạt giống numpy $8$. (a) Hai mươi quỹ đạo đến $n = 2000$, trên một trục thời gian theo thang lôgarit. (b) Với $10\,000$ bình, tỉ lệ các bình có xác suất này nằm giữa $0.01$ và $0.99$, theo $n$.
:::

::: proposition prop:mconv-levy-01 (Luật 0-1 của Lévy)
Cho $(\mathcal{F}_n)$ là một bộ lọc và $A \in \mathcal{F}_\infty$. Khi đó $\mathbb{P}(A \mid \mathcal{F}_n) \to 1_A$ hầu chắc chắn và trong $L^1$.
:::

::: proof
Áp dụng @thm:mconv-levy-upward cho $X = 1_A$, với $\mathbb{E}[1_A \mid \mathcal{F}_\infty] = 1_A$.
:::

::: lean prop:mconv-levy-01
:::

Đây là **luật 0-1 của Lévy**. Nó đúng với mỗi biến cố được quyết định bởi toàn bộ lịch sử, không cần tính độc lập. Khi có tính độc lập, nó cho một chứng minh thứ hai của luật 0-1 Kolmogorov (@thm:indep-kolmogorov-01).

::: proposition prop:mconv-kolmogorov-01 (Luật 0-1 Kolmogorov qua martingale)
Cho $X_1, X_2, \ldots$ độc lập và cho $A$ là một biến cố đuôi. Khi đó $\mathbb{P}(A)$ bằng $0$ hoặc $1$.
:::

::: proof
Đặt $\mathcal{F}_n = \sigma(X_1, \ldots, X_n)$. Khi đó $A \in \sigma(X_{n+1}, X_{n+2}, \ldots)$, σ-đại số này độc lập với $\mathcal{F}_n$ theo bổ đề nhóm (@thm:indep-grouping). Vậy $\mathbb{P}(A \mid \mathcal{F}_n) = \mathbb{P}(A)$ theo @prop:cexp-independent. Ngoài ra $A \in \mathcal{F}_\infty$, nên theo @prop:mconv-levy-01, hằng số $\mathbb{P}(A)$ dần tới $1_A$ hầu chắc chắn. Vậy $1_A$ hầu chắc chắn là một hằng số, và $\mathbb{P}(A)$ bằng $0$ hoặc $1$.
:::

::: lean prop:mconv-kolmogorov-01
:::

Hai luật này khác nhau ở điều chúng nói về quỹ đạo của các dự đoán. Trong bình Pólya, dự đoán $\mathbb{P}(A \mid \mathcal{F}_n)$ thay đổi theo các lần rút và cuối cùng dừng lại ở $0$ hoặc $1$. Với một biến cố đuôi của một dãy độc lập, dự đoán không bao giờ thay đổi, nên nó phải bắt đầu ở $0$ hoặc $1$.

Lévy cũng mở rộng bổ đề Borel-Cantelli thứ hai cho các biến cố phụ thuộc. Cho $A_n \in \mathcal{F}_n$ và $p_n = \mathbb{P}(A_n \mid \mathcal{F}_{n-1})$. Khi đó, sai khác một tập có độ đo không, vô hạn biến cố $A_n$ xảy ra đúng trên biến cố $\{\sum_n p_n = \infty\}$. Ta phát biểu kết quả này mà không chứng minh. @exr:mconv-levy-borel-cantelli chứng minh một nửa. Với các biến cố độc lập, $p_n = \mathbb{P}(A_n)$ là một số, và hai bổ đề của Borel và Cantelli suy ra từ đó.

::: check chk:mconv-zero-one
1. Trong bình Pólya, tìm $\mathbb{P}(A \mid \mathcal{F}_1)$ sau khi lần rút đầu tiên ra bi xanh.
2. Cho $A = \{\sum_n X_n \text{ hội tụ}\}$ với các $X_n$ độc lập. $\mathbb{P}(A \mid \mathcal{F}_n)$ có ngẫu nhiên không?
3. Cho $X_1$ là một lần tung đồng xu cân đối và $\mathcal{F}_n = \sigma(X_1)$ với mỗi $n$. Những biến cố nào thỏa $\mathbb{P}(A \mid \mathcal{F}_n) \to 1_A$?
:::
