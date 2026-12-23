---
title: Quá trình đổi mới
source: content/P4-stochastic-processes/07-renewal-theory/02-renw-process.md
source_hash: "39c8ba64"
translator: agent
reviewed_by: ""
---

::: definition def:renw-process (Quá trình đổi mới)
Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên độc lập cùng phân phối với $\mathbb{P}(X_1 > 0) = 1$ và kỳ vọng $\mu = \mathbb{E}[X_1] \in (0, \infty]$. Đặt $S_0 = 0$ và $S_n = X_1 + \cdots + X_n$. Dãy $(S_n)$ là một **quá trình đổi mới** với các khoảng cách $X_n$ và các thời điểm đổi mới $S_1, S_2, \ldots$. Quá trình đếm của nó là
$$ N_t = \max\{n \ge 0 : S_n \le t\} \quad (t \ge 0) . $$ {#eq:renw-count}
:::

::: lean def:renw-process
:::

Trong chương này $(S_n)$ luôn là một quá trình như vậy, $X$ là một biến có phân phối của các khoảng cách, và $1/\infty = 0$. Các thời điểm và các số đếm liên hệ với nhau qua
$$ \{N_t \ge n\} = \{S_n \le t\} . $$ {#eq:renw-inverse}
Theo luật mạnh, $S_n \to \infty$ hầu chắc chắn, nên $N_t$ hữu hạn đồng thời với mọi $t$. Với các khoảng cách có phân phối mũ, quá trình đếm chính là quá trình Poisson.

P3 đã chứng minh rằng $N_t / t \to 1 / \mu$ hầu chắc chắn khi $\mu$ hữu hạn. Chứng minh ở đó cũng đúng cho $\mu = \infty$, với @prop:slaw-infinite-mean thay cho luật mạnh với kỳ vọng hữu hạn. Vậy
$$ \frac{N_t}{t} \to \frac1\mu \quad \text{hầu chắc chắn, với mỗi } \mu \in (0, \infty] . $$ {#eq:renw-rate}
@fig:renw-counting cho thấy năm quỹ đạo.

::: figure fig:renw-counting {fig=p4-renw-counting width=1.0}
Tỉ số $N_t / t$ cho năm chiếc đèn mô phỏng với tuổi thọ gamma của Mục 7.1. Mọi quỹ đạo đều tiến tới cường độ $1/\mu = 0.5$. Các đường cong nét đứt là $0.5 \pm 2 \cdot \sqrt{0.25/t}$, tức là hai độ lệch chuẩn theo định lý giới hạn trung tâm của mục sau.
:::

## Hàm đổi mới

::: definition def:renw-function (Hàm đổi mới)
**Hàm đổi mới** là $U(t) = \mathbb{E}[N_t]$ với $t \ge 0$.
:::

::: lean def:renw-function
:::

Thời điểm bắt đầu $0$ không được đếm. Những cuốn sách có đếm nó thì có hàm $1 + U$. Theo @eq:renw-inverse và công thức đuôi,
$$ U(t) = \sum_{n=1}^{\infty} \mathbb{P}(S_n \le t) . $$ {#eq:renw-series}

::: proposition prop:renw-finite (Hàm đổi mới hữu hạn)
Đặt $q = \mathbb{E}[e^{-X}]$. Khi đó $q < 1$, và với mọi $t \ge 0$ và $n \ge 1$,
$$ \mathbb{P}(N_t \ge n) \le e^t q^n , \qquad U(t) \le \frac{q \, e^t}{1 - q} < \infty . $$
Vậy mọi mômen của $N_t$ đều hữu hạn. Với $s, h \ge 0$,
$$ U(s + h) - U(s) \le 1 + U(h) . $$ {#eq:renw-window}
:::

::: proof
Vì $X > 0$ hầu chắc chắn nên $e^{-X} < 1$ hầu chắc chắn, và $q < 1$. Theo bất đẳng thức Markov và tính độc lập, $\mathbb{P}(N_t \ge n) = \mathbb{P}(e^{-S_n} \ge e^{-t}) \le e^t \, \mathbb{E}[e^{-S_n}] = e^t q^n$. Lấy tổng theo $n \ge 1$ để chặn $U(t)$. Đuôi của $N_t$ có dạng hình học, nên mọi mômen đều hữu hạn.

Với @eq:renw-window, đặt $M = N_s + 1$, sao cho $S_M$ là thời điểm đổi mới đầu tiên sau $s$. Nếu $S_M > s + h$ thì không có lần đổi mới nào trong $(s, s + h]$. Nếu $S_M \le s + h$ thì các lần đổi mới trong $(s, s + h]$ là chính $S_M$ và một số $S_{M + k}$ với $S_{M+k} - S_M \le h$. Với mỗi $m$, biến cố $\{M = m\}$ được quyết định bởi $X_1, \ldots, X_m$, nên khi biết $M = m$, các khoảng cách $X_{m+1}, X_{m+2}, \ldots$ lại độc lập cùng phân phối với phân phối của $X$. Vậy số trung bình các chỉ số $k \ge 1$ như thế là $U(h)$, và tổng cộng không vượt quá $1 + U(h)$.
:::

::: lean prop:renw-finite
:::

Theo @eq:renw-window, không có cửa sổ nào với độ dài cho trước có thể kỳ vọng quá nhiều lần đổi mới, dù nó nằm ở đâu. Mục 7.4 cần cận này.

## Đẳng thức Wald tại lần đổi mới kế tiếp

Gọi $\mathcal{F}_n$ là $\sigma$-đại số của $X_1, \ldots, X_n$. Chứng minh trên đã dùng việc $N_t + 1$, chỉ số của lần đổi mới đầu tiên sau $t$, là một [[stopping-time|thời điểm dừng]], vì $\{N_t + 1 \le n\} = \{S_n > t\} \in \mathcal{F}_n$. Kỳ vọng $U(t) + 1$ của nó hữu hạn. Vậy khi $\mu < \infty$, đẳng thức Wald (@thm:mart-wald) cho
$$ \mathbb{E}[S_{N_t + 1}] = \mu \, (U(t) + 1) . $$ {#eq:renw-wald}

Thời điểm $S_{N_t + 1}$ bằng $t$ cộng với thời gian chờ $R_t = S_{N_t + 1} - t$ đến lần đổi mới kế tiếp. Vậy @eq:renw-wald tương đương với
$$ U(t) = \frac{t}{\mu} - 1 + \frac{\mathbb{E}[R_t]}{\mu} . $$ {#eq:renw-count-residual}
Với các bóng đèn, thời gian chờ trung bình mô phỏng $1.501$ cho $43.8 - 1 + 0.7505 = 43.55$, gần với số đếm mô phỏng $43.56$.

::: example ex:renw-gamma (Tuổi thọ gamma)
Một biến gamma với tham số hình dạng $2$ và cường độ $1$ là tổng của hai biến mũ độc lập cường độ $1$. Vậy các thời điểm đổi mới của chiếc đèn là các lần đến thứ $2, 4, 6, \ldots$ của một quá trình Poisson cường độ $1$. Nếu $M$ là số đếm của quá trình này đến thời điểm $t$ thì $N_t = \lfloor M / 2 \rfloor = \frac12 M - \frac12 \mathbf{1}_{\{M \text{ lẻ}\}}$. Một biến Poisson với trung bình $t$ là số lẻ với xác suất $\frac12 (1 - e^{-2t})$, nên
$$ U(t) = \frac t2 - \frac14 + \frac14 e^{-2t} . $$ {#eq:renw-gamma}
Tại $t = 87.6$ giá trị này là $43.55$. @fig:renw-function cho thấy $U$ và đường thẳng $t/2$.
:::

::: figure fig:renw-function {fig=p4-renw-function width=1.0 panels=2}
Hàm đổi mới của chiếc đèn. Trong (a), $U(t)$ được vẽ bằng nét liền và $t/\mu$ bằng nét đứt. Các chấm là các trung bình trên 20000 chiếc đèn mô phỏng. Trong (b), hiệu $U(t) - t/\mu$ giảm về giới hạn $-\frac14$ của nó.
:::

::: check chk:renw-process
1. Hãy chứng minh rằng $\{N_t = n\} = \{S_n \le t < S_{n+1}\}$, và biến cố này thuộc $\mathcal{F}_{n+1}$.
2. Các khoảng cách bằng một hằng số $c > 0$. Hãy tìm $N_t$, $U(t)$ và $R_t$, rồi kiểm tra @eq:renw-count-residual.
3. Hãy dùng @eq:renw-gamma và @eq:renw-count-residual để tìm $\mathbb{E}[R_t]$ cho chiếc đèn. Giá trị đó tại $t = 0$ là bao nhiêu, và vì sao?
:::
