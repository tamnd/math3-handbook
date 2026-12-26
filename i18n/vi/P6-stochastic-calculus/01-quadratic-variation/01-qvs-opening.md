---
title: Các tổng dọc theo một quỹ đạo
source: content/P6-stochastic-calculus/01-quadratic-variation/01-qvs-opening.md
source_hash: "e0d34921"
translator: agent
reviewed_by: ""
---

Cho $\pi$ là một phân hoạch $0 = t_0 < t_1 < \cdots < t_n = t$ của $[0, t]$ với đường kính $\lvert \pi \rvert = \max_k (t_k - t_{k-1})$. Với một hàm số hay một quỹ đạo $x$ trên $[0, t]$, đặt
$$ Q(x, \pi) = \sum_{k=1}^n (x_{t_k} - x_{t_{k-1}})^2 , \qquad V(x, \pi) = \sum_{k=1}^n \lvert x_{t_k} - x_{t_{k-1}} \rvert . $$ {#eq:qvs-sums}
Tổng thứ nhất là tổng bình phương các số gia dọc theo $\pi$, tổng thứ hai là tổng giá trị tuyệt đối của các số gia. Trong @fig:qvs-partition, $Q(B, \pi)$ cộng bình phương của các vạch, còn $V(B, \pi)$ cộng độ dài của chúng.

::: example ex:qvs-opening-sums (Các tổng trên một quỹ đạo)
Lấy một quỹ đạo Brown trên $[0, 1]$ trên một lưới gồm $1000$ bước (Go, hạt giống $1$), và các phân hoạch $\pi_n$ thành $n$ đoạn bằng nhau. Các số gia dọc theo $\pi_n$ độc lập và có phân phối $N(0, \frac1n)$, nên $\mathbb{E}[Q(B, \pi_n)] = 1$, và vì phương sai của $(\Delta B)^2$ là $2 (\Delta t)^2$, độ lệch chuẩn của $Q(B, \pi_n)$ là $\sqrt{2/n}$. Vì $\mathbb{E} \lvert \Delta B \rvert = \sqrt{2 \Delta t / \pi}$, trung bình của $V(B, \pi_n)$ là $\sqrt{2n/\pi}$.

| $n$ | $Q(B, \pi_n)$ | $\sqrt{2/n}$ | $V(B, \pi_n)$ | $\sqrt{2n/\pi}$ |
| --- | --- | --- | --- | --- |
| $10$ | $0.3410$ | $0.4472$ | $1.5436$ | $2.5231$ |
| $100$ | $0.9444$ | $0.1414$ | $7.7039$ | $7.9788$ |
| $1000$ | $0.9518$ | $0.0447$ | $24.3971$ | $25.2313$ |

Các tổng bình phương ổn định gần $1$, và độ phân tán của chúng giảm như $n^{-1/2}$. Các tổng giá trị tuyệt đối của số gia tăng như $\sqrt n$.
:::

@fig:qvs-sums cho thấy hai tổng trên một quỹ đạo với $n = 1, 2, 4, \ldots, 4096$.

::: figure fig:qvs-sums {fig=p6-qvs-sums width=0.95 panels=2}
Một quỹ đạo Brown trên $[0, 1]$, được cắt thành $n$ đoạn bằng nhau với $n = 1, 2, 4, \ldots, 4096$. (a) Tổng bình phương các số gia theo $n$, ổn định ở $1$. (b) Tổng giá trị tuyệt đối của các số gia theo $n$, cùng với đường cong nét đứt $\sqrt{2n/\pi}$ là trung bình của nó; cả hai trục đều theo thang lôgarit.
:::

P3 đã chứng minh rằng $Q(B, \pi_n) \to t$ theo trung bình bình phương với mọi dãy phân hoạch của $[0, t]$ có đường kính dần tới $0$ (@thm:brown-quadratic-variation). P4 đã chứng minh rằng $V(B, \pi) \to \infty$ dọc theo các phân hoạch nhị phân, nên không quỹ đạo Brown nào có biến phân hữu hạn trên bất kỳ khoảng nào (@prop:bpth-infinite-variation), và rằng tích phân Stieltjes của một quỹ đạo Brown theo chính nó không tồn tại (@ex:bpth-stieltjes). Một quỹ đạo trơn thì ngược lại. Nếu $f$ có đạo hàm liên tục trên $[0, t]$, thì $Q(f, \pi_n) \to 0$ (@exr:qvs-smooth-sums), và với một hàm $L$-Lipschitz thì $Q(f, \pi) \le L^2 t \lvert \pi \rvert$ (@exr:qvs-lipschitz-lean).

Vì vậy có hai câu hỏi. Những quá trình nào có giới hạn của các tổng bình phương, và giới hạn ấy là gì? Với các martingale địa phương liên tục của @sec:qvs-local-martingales, giới hạn tồn tại và là một quá trình tăng liên tục $\langle M \rangle$, gọi là móc (@thm:qvs-bracket). Cộng thêm một quá trình có biến phân hữu hạn không làm thay đổi giới hạn (@thm:qvs-semimartingale-bracket). Với một quá trình có bước nhảy, câu trả lời gồm hai phần, và @sec:qvs-poisson cho thấy chúng trên quá trình Poisson.

::: check chk:qvs-opening
1. Với phân hoạch của $[0, 1]$ thành $4$ đoạn bằng nhau, hãy tìm trung bình và phương sai của $Q(B, \pi)$.
2. Cho $f(s) = s^2$ trên $[0, 1]$. Hãy tính $Q(f, \pi_n)$ với phân hoạch thành $n$ đoạn bằng nhau, và chứng minh rằng nó dần tới $0$.
:::
