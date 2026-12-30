---
title: Phép tỉa, phép chồng chất và nghịch lý kiểm tra
source: content/P3-probability-theory/12-markov-processes/05-mkv-poisson-operations.md
source_hash: "924a8a2e"
translator: agent
reviewed_by: ""
---

Khách hàng đến với cường độ $\lambda = 5$, và mỗi người mua hàng với xác suất $0.3$, theo một lần tung đồng xu độc lập. Những người mua có tạo thành một quá trình Poisson không, và họ có cho ta biết gì về những người còn lại không? Hàm Go `ThinStats` chạy việc này $10^5$ lần trên $[0, 1]$ với hạt giống $5$. Những người mua có số đếm trung bình $1.4980$ và phương sai $1.4991$, còn những người còn lại có $3.5013$ và $3.5089$. Hai số đếm có hiệp phương sai $-0.0081$. Vậy cả hai số đếm trông như có phân phối Poisson, với trung bình $1.5$ và $3.5$, và hai số đếm trông như độc lập, dù chúng đến từ cùng một dòng.

::: theorem thm:mkv-thinning (Phép tỉa) {lean="none: chứng minh cần luật của các số gia của quá trình Poisson, mà thư viện này chưa chứng minh"}
Cho $(N_t)$ là một quá trình Poisson cường độ $\lambda$ với các thời điểm đến $T_1 < T_2 < \cdots$, và cho $\xi_1, \xi_2, \ldots$ là các đồng xu độc lập với $\mathbb{P}(\xi_n = 1) = p$, độc lập với $(N_t)$. Cho $N^1_t$ đếm các $n$ với $T_n \le t$ và $\xi_n = 1$, và đặt $N^2_t = N_t - N^1_t$. Khi đó $N^1$ và $N^2$ là các quá trình Poisson độc lập với cường độ $p \lambda$ và $(1 - p) \lambda$.
:::

::: proof
Phần 1 của @def:mkv-poisson-process là hiển nhiên cho cả hai quá trình. Cố định $0 = t_0 < t_1 < \cdots < t_k$, và đặt $\Delta_j = t_j - t_{j-1}$. Các số gia của $N$ trên $k$ khoảng là độc lập với các phân phối $\operatorname{Poisson}(\lambda \Delta_j)$. Khi biết các số đếm $n_1, \ldots, n_k$ này, các đồng xu của các lần đến trong $k$ khoảng là các khối rời nhau của dãy $(\xi_n)$. Vậy số người mua trong các khoảng là độc lập với các phân phối $\operatorname{Bin}(n_j, p)$. Với $q = 1 - p$, xác suất để các khoảng chứa $a_j$ lần đến của $N^1$ và $b_j$ lần đến của $N^2$ với mọi $j$ là
$$ \prod_{j=1}^{k} e^{-\lambda \Delta_j} \frac{(\lambda \Delta_j)^{a_j + b_j}}{(a_j + b_j)!} \binom{a_j + b_j}{a_j} p^{a_j} q^{b_j} = \prod_{j=1}^{k} e^{-p \lambda \Delta_j} \frac{(p \lambda \Delta_j)^{a_j}}{a_j!} \cdot e^{-q \lambda \Delta_j} \frac{(q \lambda \Delta_j)^{b_j}}{b_j!} , $$
vì $e^{-\lambda \Delta_j} = e^{-p \lambda \Delta_j} e^{-q \lambda \Delta_j}$. Vậy $2k$ số gia là độc lập với các phân phối $\operatorname{Poisson}(p \lambda \Delta_j)$ và $\operatorname{Poisson}(q \lambda \Delta_j)$. Điều này chứng minh các phần 2 và 3 cho $N^1$ và $N^2$. Các phân phối hữu hạn chiều của cặp là các tích, nên hai quá trình độc lập.
:::

Đây là **phép tỉa**. Với $m$ màu có các xác suất $p_1, \ldots, p_m$ thay cho một đồng xu, cùng phép tính đó cho $m$ quá trình Poisson độc lập với cường độ $p_i \lambda$. Đây là định lý tô màu [@kingman1993, Chapter 5]. Phép toán ngược lại gộp các quá trình.

::: proposition prop:mkv-superposition (Phép chồng chất) {lean="none: chứng minh cần luật đồng thời của các số gia của hai quá trình, mà thư viện này chưa chứng minh"}
Cho $N^1$ và $N^2$ là các quá trình Poisson độc lập với cường độ $\lambda_1$ và $\lambda_2$. Khi đó $N = N^1 + N^2$ là một quá trình Poisson cường độ $\lambda_1 + \lambda_2$. Lần đến đầu tiên của nó đến từ $N^1$ với xác suất $\lambda_1 / (\lambda_1 + \lambda_2)$.
:::

::: proof
Mỗi thời điểm đến của $N^2$ có hàm mật độ và độc lập với $N^1$, nên nó rơi vào một trong đếm được các thời điểm đến của $N^1$ với xác suất $0$. Vậy hầu chắc chắn $N$ tăng bằng các bước nhảy cỡ $1$. Với $s < t$, $N_t - N_s$ là tổng của các số đếm độc lập với các phân phối $\operatorname{Poisson}(\lambda_1 (t - s))$ và $\operatorname{Poisson}(\lambda_2 (t - s))$. Với $X \sim \operatorname{Poisson}(a)$ và $Y \sim \operatorname{Poisson}(b)$ độc lập, định lý nhị thức cho
$$ \mathbb{P}(X + Y = k) = \sum_{j=0}^{k} e^{-a} \frac{a^j}{j!} e^{-b} \frac{b^{k-j}}{(k-j)!} = e^{-(a+b)} \frac{(a + b)^k}{k!} . $$
Các số gia của $N$ trên các khoảng rời nhau là hàm của các nhóm rời nhau gồm các số gia độc lập của $N^1$ và $N^2$, nên chúng độc lập. Các lần đến đầu tiên của $N^1$ và $N^2$ là độc lập với các phân phối $\operatorname{Exp}(\lambda_1)$ và $\operatorname{Exp}(\lambda_2)$, và lần đến sớm hơn là của $N^1$ với xác suất $\int_0^\infty \lambda_1 e^{-\lambda_1 s} e^{-\lambda_2 s} \, ds = \lambda_1 / (\lambda_1 + \lambda_2)$.
:::

@fig:mkv-thinning minh họa cả hai phép toán.

::: figure fig:mkv-thinning {fig=p3-mkv-thinning width=1.0 panels=2}
Phép tỉa và phép chồng chất trên $[0, 4]$, từ hạt giống numpy $5$. (a) Các lần đến của một quá trình cường độ $5$ ở hàng trên cùng, mỗi lần được gửi xuống hàng giữa với xác suất $0.3$ và xuống hàng dưới cùng trong trường hợp còn lại. (b) Các quá trình cường độ $1$ và $2$ ở các hàng trên, và hợp của chúng, một quá trình cường độ $3$, ở hàng dưới cùng.
:::

## Nghịch lý kiểm tra

Xe buýt đến theo một quá trình Poisson cường độ $1$, nên khoảng cách trung bình giữa hai xe là $1$. Bạn đến vào thời điểm $t = 10$. Độ dài trung bình của khoảng cách mà bạn rơi vào là bao nhiêu? Hàm Go `Inspection` chạy $10^5$ quá trình với hạt giống $6$. Khoảng cách đầu tiên có trung bình $1.0004$, nhưng khoảng cách phủ thời điểm $10$ có trung bình $2.0028$. Một khoảng cách dài dễ phủ một thời điểm cố định hơn một khoảng cách ngắn, nên khoảng cách bạn thấy bị lệch về phía các khoảng dài.

::: proposition prop:mkv-inspection (Nghịch lý kiểm tra) {lean="none: chứng minh cần luật đồng thời của các thời điểm đến quanh một thời điểm cố định, mà thư viện này chưa chứng minh"}
Cho $(N_t)$ là một quá trình Poisson cường độ $\lambda$, cố định $t > 0$, và cho $L_t = T_{N_t + 1} - T_{N_t}$ là độ dài của khoảng cách phủ $t$. Khi đó $L_t = A_t + R_t$, với $A_t = t - T_{N_t}$ và $R_t = T_{N_t + 1} - t$, và

1. $R_t \sim \operatorname{Exp}(\lambda)$ độc lập với $A_t$, và $A_t$ có phân phối của $\min(E, t)$ với $E \sim \operatorname{Exp}(\lambda)$;
2. $\mathbb{E}[L_t] = (2 - e^{-\lambda t}) / \lambda$;
3. trên $[0, t]$, phân phối của $L_t$ có hàm mật độ $\lambda^2 x e^{-\lambda x}$ của tổng hai biến độc lập có phân phối $\operatorname{Exp}(\lambda)$.
:::

::: proof
Thời gian $R_t$ là lần đến đầu tiên của quá trình dịch $N_{t+u} - N_t$. Theo @thm:mkv-poisson-increments, nó có phân phối $\operatorname{Exp}(\lambda)$ và độc lập với $\mathcal{F}_t$, còn $A_t$ đo được đối với $\mathcal{F}_t$. Với $0 \le a < t$, $A_t > a$ nghĩa là không có lần đến nào trong $(t - a, t]$, nên $\mathbb{P}(A_t > a) = e^{-\lambda a}$, trong khi luôn có $A_t \le t$. Đây là phân phối của $\min(E, t)$, và phần 1 được chứng minh. Phần 2 suy ra từ $\mathbb{E}[\min(E, t)] = \int_0^t e^{-\lambda a} \, da = (1 - e^{-\lambda t}) / \lambda$. Với phần 3, lấy $E$ độc lập với $R_t$. Với $x \le t$, biến cố $\{\min(E, t) + R_t \le x\}$ buộc $E < t$, nên nó bằng $\{E + R_t \le x\}$ sai khác một tập có độ đo không. Vậy $L_t$ và $E + R_t$ có cùng hàm phân phối trên $[0, t]$, và tích chập của hai hàm mật độ mũ là $\lambda^2 x e^{-\lambda x}$, hàm mật độ của $\operatorname{Gamma}(2, \lambda)$ (P1, @def:gamma-law).
:::

Với $\lambda = 1$ và $t = 10$, phần 2 cho $2 - e^{-10} = 1.99995$, so với giá trị mô phỏng $2.0028$. @fig:mkv-inspection minh họa khoảng cách và phân phối của nó.

::: figure fig:mkv-inspection {fig=p3-mkv-inspection width=1.0 panels=2}
Nghịch lý kiểm tra cho một quá trình cường độ $1$. (a) Các lần đến của một quá trình trên $[0, 20]$, từ hạt giống numpy $15$, với khoảng cách phủ $t = 10$ được đánh dấu. (b) Độ dài của khoảng cách phủ trong $100\,000$ lần chạy, từ hạt giống numpy $6$, với các ô có độ rộng $0.25$, so với hàm mật độ $x e^{-x}$. Hàm mật độ nét đứt $e^{-x}$ là phân phối của một khoảng cách điển hình.
:::

::: check chk:mkv-poisson-operations
1. Các cuộc gọi đến với cường độ $4$ mỗi giờ, và mỗi cuộc gọi là cuộc gọi dài với xác suất $\frac14$. Hãy tìm xác suất không có cuộc gọi dài nào trong hai giờ.
2. Trong @prop:mkv-superposition, khi biết $N_1 = 5$, phân phối của $N^1_1$ là gì?
3. Với $x > t$, hãy chứng minh rằng $\mathbb{P}(L_t > x) = (1 + \lambda t) e^{-\lambda x}$. Vì sao giá trị này nhỏ hơn đuôi $(1 + \lambda x) e^{-\lambda x}$ của hàm mật độ trong phần 3 của @prop:mkv-inspection?
:::
