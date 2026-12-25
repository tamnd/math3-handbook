---
title: Nhiều người phục vụ
source: content/P4-stochastic-processes/06-chains-queues/07-ctq-mmc.md
source_hash: "29d2b5d0"
translator: agent
reviewed_by: ""
---

Khách hàng đến theo một quá trình Poisson cường độ $\lambda$, và $c$ người phục vụ làm việc song song. Các thời gian phục vụ độc lập với phân phối $\operatorname{Exp}(\mu)$. Khách hàng chờ trong một hàng chờ duy nhất và được phục vụ theo thứ tự đến. Số khách $X_t$ trong hệ thống là **hàng đợi M/M/c**. Cũng như với một người phục vụ trong P3, tính không nhớ làm cho nó trở thành một [[birth-death-chain|xích sinh tử]] trên $\{0, 1, 2, \ldots\}$ với các tốc độ
$$ \lambda_k = \lambda \ (k \ge 0), \qquad \mu_k = \mu \min(k, c) \ (k \ge 1) . $$ {#eq:ctq-mmc-rates}
Với $c = \infty$, mỗi khách hàng có một người phục vụ, và $\mu_k = k \mu$ với mọi $k$. Số $a = \lambda / \mu$ là tải đưa đến, tức là số trung bình khách hàng đến trong một thời gian phục vụ. Với $c < \infty$, cường độ tải của một người phục vụ là $\rho = a / c$.

## Các phân phối dừng {#sec:ctq-mmc-law}

::: proposition prop:ctq-mmc (Phân phối dừng của hàng đợi M/M/c) {lean="none: thư viện này chỉ có phần đại số của các phương trình cân bằng, chưa có tính hồi quy"}
Xích với các tốc độ @eq:ctq-mmc-rates không bùng nổ.

1. Cho $c < \infty$. Nếu $\rho < 1$, xích hồi quy dương với phân phối dừng
$$ \pi(k) = \pi(0) \frac{a^k}{k!} \ (k \le c), \qquad \pi(k) = \pi(c) \, \rho^{k - c} \ (k \ge c) , $$ {#eq:ctq-mmc-law}
trong đó $1/\pi(0) = \sum_{k=0}^{c-1} a^k/k! + \frac{a^c}{c! \, (1 - \rho)}$. Nếu $\rho \ge 1$, xích không hồi quy dương.
2. Cho $c = \infty$. Với mỗi $a > 0$, xích hồi quy dương, và phân phối dừng của nó là $\operatorname{Poisson}(a)$.
:::

::: proof
Sau $n$ bước nhảy, trạng thái không vượt quá $Y_0 + n$, nên $q(Y_n) \le \lambda + \mu (Y_0 + n)$ và $R = \sum_n 1/q(Y_n) = \infty$. Theo @thm:ctq-explosion, không có sự bùng nổ. Xích tối giản, nên theo @thm:ctq-invariant, nó hồi quy dương khi và chỉ khi có một phân phối với $\pi Q = 0$. Theo @prop:mkv-birth-death-stationary, một phân phối như vậy có $\pi(k) = \pi(0) \prod_{j=1}^{k} \lambda / \mu_j$, và nó tồn tại khi và chỉ khi các tích này có tổng hữu hạn.

Với $k \le c$, tích bằng $a^k / k!$. Với $c < \infty$, mỗi thừa số tiếp theo bằng $\lambda / (c \mu) = \rho$, nên tổng từ $k = c$ trở đi là $\frac{a^c}{c!} \sum_{i \ge 0} \rho^i$. Tổng này hữu hạn khi và chỉ khi $\rho < 1$, và khi đó nó bằng $\frac{a^c}{c! (1 - \rho)}$. Với $c = \infty$, tổng của mọi $a^k/k!$ là $e^a$, nên $\pi(k) = e^{-a} a^k / k!$.
:::

Với tổng đài hỗ trợ, $a = 2$, $c = 3$ và $\rho = \frac23$. Vậy $1/\pi(0) = 1 + 2 + 2 + \frac{8}{6} \cdot 3 = 9$, và $\pi = \frac19 (1, 2, 2, \frac43, \frac89, \ldots)$ (@fig:ctq-mmc). Với $c = 1$, mệnh đề cho phân phối hình học của @thm:mkv-mm1.

::: figure fig:ctq-mmc {fig=p4-ctq-mmc width=1.0 panels=3}
Phân phối dừng của hàng đợi M/M/3 với ba mức tải: (a) $\rho = 0.5$, (b) $\rho = \frac23$, tức là tổng đài hỗ trợ, (c) $\rho = 0.9$. Các cột đậm hơn là các trạng thái trong đó cả ba người phục vụ đều bận, kèm theo tổng xác suất của chúng.
:::

## Xác suất phải chờ {#sec:ctq-erlang}

Một khách hàng phải chờ nếu cả $c$ người phục vụ đều bận khi người đó đến (@fig:ctq-erlang).

::: proposition prop:ctq-erlang-c (Công thức Erlang cho xác suất phải chờ) {lean="none: thư viện này chỉ có phần 3"}
Cho $c < \infty$ và $\rho = a / c < 1$. Đặt
$$ C(c, a) = \sum_{k \ge c} \pi(k) = \frac{a^c}{c! \, (1 - \rho)} \, \pi(0) . $$ {#eq:ctq-erlang-c}

1. Với mọi phân phối ban đầu, tỉ lệ khách hàng gặp lúc mọi người phục vụ đều bận tiến tới $C(c, a)$ hầu chắc chắn.
2. Nếu một khách hàng đến khi số khách trong hệ thống có phân phối $\pi$, thì thời gian chờ $W$ của khách hàng này thỏa mãn $\mathbb{P}(W > s) = C(c, a) \, e^{-(c \mu - \lambda) s}$ với $s \ge 0$. Vậy $\mathbb{E}[W] = C(c, a) / (c \mu - \lambda)$.
3. Đặt $B_0 = 1$ và $B_k = a B_{k-1} / (k + a B_{k-1})$ với $k \ge 1$. Khi đó $C(c, a) = B_c / (1 - \rho (1 - B_c))$.
:::

::: proof
Hai dạng của @eq:ctq-erlang-c trùng nhau theo @eq:ctq-mmc-law.

(1) Các khách hàng gặp lúc mọi người phục vụ đều bận là các bước nhảy $k \to k + 1$ với $k \ge c$. Theo @thm:ctq-ergodic, họ đến với cường độ $\lambda \sum_{k \ge c} \pi(k) = \lambda \, C(c, a)$, còn toàn bộ khách hàng đến với cường độ $\lambda$.

(2) Giả sử khách hàng gặp $k \ge c$ người khác. Trong khi mọi người phục vụ đều bận, các lần phục vụ kết thúc với tổng cường độ $c \mu$, và các khoảng cách giữa chúng độc lập với phân phối $\operatorname{Exp}(c \mu)$. Khách hàng chờ cho đến khi $k - c + 1$ lần phục vụ kết thúc. Vậy $W > s$ có nghĩa là một quá trình Poisson cường độ $c \mu$ có nhiều nhất $k - c$ điểm trong $[0, s]$. Với $\pi(k) = C(c, a) (1 - \rho) \rho^{k - c}$ và $i = k - c$,
$$ \mathbb{P}(W > s) = C(c, a) (1 - \rho) \sum_{i=0}^{\infty} \rho^i \sum_{j=0}^{i} e^{-c \mu s} \frac{(c \mu s)^j}{j!} = C(c, a) \sum_{j=0}^{\infty} e^{-c \mu s} \frac{(\rho c \mu s)^j}{j!} , $$
trong đó ta lấy tổng theo $i \ge j$ trước. Đại lượng này bằng $C(c, a) e^{-c \mu (1 - \rho) s}$, và $c \mu (1 - \rho) = c \mu - \lambda$. Lấy tích phân theo $s$ để được trung bình.

(3) Đặt $G_k = \sum_{j \le k} a^j / j!$ và $b_k = (a^k / k!) / G_k$. Khi đó $b_0 = 1$, và $1/b_k = 1 + G_{k-1} \, k! / a^k = 1 + k / (a \, b_{k-1})$. Đây chính là công thức truy hồi của $B_k$, nên $B_k = b_k$. Theo @prop:ctq-mmc,
$$ \frac{1}{C(c, a)} = 1 + (1 - \rho) \frac{G_{c-1}}{a^c / c!} = 1 + (1 - \rho) \Big( \frac{1}{B_c} - 1 \Big) , $$
và đó là điều cần chứng minh.
:::

Trong công thức truy hồi, $B_k$ luôn nằm trong $(0, 1]$. Các lũy thừa và giai thừa trong @eq:ctq-erlang-c sẽ bị tràn số khi có vài trăm người phục vụ.

::: algorithm alg:ctq-erlang (Công thức Erlang và số nhân viên)
```go file=examples/P4/queues/queues.go region=erlang
// ErlangC is the probability of waiting with c agents and the offered load a < c.
func ErlangC(c int, a float64) float64 {
    b := 1.0
    for k := 1; k <= c; k++ {
        b = a * b / (float64(k) + a*b)
    }
    rho := a / float64(c)
    return b / (1 - rho*(1-b))
}

// Agents is the smallest number of agents for which a caller waits with a probability below p.
func Agents(a, p float64) int {
    c := int(a) + 1
    for ErlangC(c, a) >= p {
        c++
    }
    return c
}
```
:::

::: lean alg:ctq-erlang
:::

Với tổng đài hỗ trợ, $B_1 = \frac23$, $B_2 = \frac25$ và $B_3 = \frac{4}{19}$, nên $C(3, 2) = \frac{4/19}{9/19} = \frac49$. Mô phỏng của Mục 6.1 cho $0.4441$. Thời gian chờ trung bình là $\frac49 / (1 - \frac23) = \frac43$ phút, và mô phỏng dài cho $1.330$. Xác suất phải chờ hơn $5$ phút là $\frac49 e^{-5/3} \approx 0.0839$, và mô phỏng cho $0.0834$.

::: figure fig:ctq-erlang {fig=p4-ctq-erlang width=1.0}
Xác suất phải chờ $C(c, a)$ theo số nhân viên $c$, với các mức tải đưa đến $a = 2$, $5$ và $10$. Công thức cần $c > a$. Các điểm được đánh dấu bằng vòng tròn là các số nhân viên nhỏ nhất có xác suất dưới $0.2$.
:::

Các nhóm nhân viên lớn hiệu quả hơn. Bảng cho số nhân viên nhỏ nhất sao cho $C(c, a) < 0.2$, và cường độ tải của một nhân viên.

| tải đưa đến $a$ | $2$ | $5$ | $20$ | $100$ | $500$ |
| --- | --- | --- | --- | --- | --- |
| số nhân viên $c$ | $4$ | $8$ | $26$ | $111$ | $525$ |
| cường độ tải $\rho$ | $0.50$ | $0.63$ | $0.77$ | $0.90$ | $0.95$ |

Với $a = 500$, một lượng dự phòng $25$ nhân viên là đủ. Con số này gần với $\sqrt{a} \approx 22$, độ lệch chuẩn của phân phối $\operatorname{Poisson}(a)$.

::: check chk:ctq-mmc
1. Hãy tính $C(2, 1)$ từ tổng và từ công thức truy hồi.
2. Tổng đài hỗ trợ thêm một nhân viên thứ tư. Cường độ tải mới, xác suất phải chờ $C(4, 2)$ và thời gian chờ trung bình mới là bao nhiêu?
:::
