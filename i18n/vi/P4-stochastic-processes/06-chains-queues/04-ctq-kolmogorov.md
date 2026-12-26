---
title: Phương trình tiến và phương trình lùi
source: content/P4-stochastic-processes/06-chains-queues/04-ctq-kolmogorov.md
source_hash: "5caf24fd"
translator: agent
reviewed_by: ""
---

Với một tập hữu hạn, P3 đã tìm ra $P_t = e^{tQ}$ từ các phương trình $P_t' = Q P_t$ và $P_t' = P_t Q$. Trên một tập vô hạn, chuỗi $e^{tQ}$ có thể không có nghĩa, vì các phần tử của $Q^2$ có thể là các tổng vô hạn. Hai phương trình vẫn đứng vững, nhưng tính duy nhất nghiệm của chúng phụ thuộc vào sự bùng nổ.

## Bước nhảy đầu tiên {#sec:ctq-backward}

Một họ các số không âm $u_t(x, y)$ là một nghiệm của **phương trình lùi Kolmogorov** nếu $u_0(x, y) = \mathbf{1}\{x = y\}$, mỗi hàm $t \mapsto u_t(x, y)$ khả vi, và
$$ \frac{d}{dt} u_t(x, y) = \sum_{z \in S} q(x, z) \, u_t(z, y) \quad (t \ge 0) , $$ {#eq:ctq-backward}
trong đó các tổng hội tụ. Phương trình này nhìn vào điểm đầu của quỹ đạo (@fig:ctq-backward), và cột $y$ được cố định.

::: theorem thm:ctq-backward (Phương trình lùi) {lean="none: các phương trình lùi cần phép phân tích tại bước nhảy đầu tiên trong thời gian liên tục, mà Lean chưa có"}
Các ma trận chuyển $P_t$ của xích tối tiểu là nghiệm của phương trình lùi @eq:ctq-backward. Chúng là nghiệm không âm nhỏ nhất của phương trình này: mỗi nghiệm không âm $u$ thỏa mãn $u_t(x, y) \ge P_t(x, y)$ với mọi $t$, $x$ và $y$.
:::

::: proof
Bước 1. Xích xuất phát từ $x$ hoặc không có bước nhảy nào cho đến $t$, hoặc có bước nhảy đầu tiên tại một thời điểm $s \le t$ đến một trạng thái $z$. Sau bước nhảy này, nó là một xích tối tiểu xuất phát từ $z$. Vậy
$$ P_t(x, y) = \mathbf{1}\{x = y\} e^{-q(x) t} + \int_0^t e^{-q(x) s} \sum_{z \ne x} q(x, z) P_{t-s}(z, y) \, ds , $$ {#eq:ctq-first-jump}
vì mật độ của thời điểm nhảy đầu tiên là $q(x) e^{-q(x) s}$, và $q(x) \Pi(x, z) = q(x, z)$.

Bước 2. Đổi biến $r = t - s$ và nhân với $e^{q(x) t}$:
$$ e^{q(x) t} P_t(x, y) = \mathbf{1}\{x = y\} + \int_0^t e^{q(x) r} \sum_{z \ne x} q(x, z) P_r(z, y) \, dr . $$
Mỗi $P_r(z, y)$ liên tục theo $r$ và không vượt quá $1$, và $\sum_{z \ne x} q(x, z) < \infty$. Vậy tổng hội tụ đều theo $r$, và hàm dưới dấu tích phân liên tục. Ta lấy đạo hàm hai vế, chia cho $e^{q(x) t}$, và được @eq:ctq-backward.

Bước 3. Cho $u$ là một nghiệm không âm. Khi đó $f(t) = e^{q(x) t} u_t(x, y)$ có đạo hàm $f'(t) = e^{q(x) t} \sum_{z \ne x} q(x, z) u_t(z, y) \ge 0$. Vậy $f$ tăng. Theo bổ đề Fatou cho các tỉ sai phân của $f$, ta có $\int_0^t f'(r) \, dr \le f(t) - f(0)$. Đổi biến ngược lại như ở Bước 2:
$$ u_t(x, y) \ge \mathbf{1}\{x = y\} e^{-q(x) t} + \int_0^t e^{-q(x) s} \sum_{z \ne x} q(x, z) u_{t-s}(z, y) \, ds . $$ {#eq:ctq-supersolution}

Bước 4. Đặt $p^n_t(x, y) = \mathbb{P}_x(X_t = y, t < J_n)$, là xác suất ở tại $y$ sau ít hơn $n$ bước nhảy. Khi đó $p^0 = 0 \le u$. Lập luận của Bước 1 cho @eq:ctq-first-jump với $p^{n+1}$ ở vế trái và $p^n$ ở vế phải. Nếu $p^n \le u$, thì @eq:ctq-supersolution cho $p^{n+1} \le u$. Vậy $p^n \le u$ với mọi $n$. Khi $n \to \infty$, $p^n_t(x, y)$ tăng tới $\mathbb{P}_x(X_t = y, t < \zeta) = P_t(x, y)$.
:::

::: figure fig:ctq-backward {fig=p4-ctq-backward width=1.0}
Phương trình lùi như một phân tích theo bước nhảy đầu tiên, với các xác suất xấp xỉ. Trong một khoảng thời gian ngắn $h$, xích nhảy đến một trạng thái $z$ hoặc ở lại $x$. Từ đó nó phải đến được $y$ trong khoảng thời gian $t$ còn lại.
:::

## Bước nhảy cuối cùng {#sec:ctq-forward}

Phương trình tiến nhìn vào điểm cuối của quỹ đạo. Một họ các số không âm $u_t(x, y)$ là nghiệm của **phương trình tiến Kolmogorov** nếu $u_0(x, y) = \mathbf{1}\{x = y\}$, mỗi hàm $t \mapsto u_t(x, y)$ khả vi, và
$$ \frac{d}{dt} u_t(x, y) = \sum_{z \in S} u_t(x, z) \, q(z, y) \quad (t \ge 0) $$ {#eq:ctq-forward}
với các tổng hội tụ. Đây là một phương trình cho phân phối của $X_t$ từ một điểm xuất phát cố định $x$. Các tốc độ $q(z, y)$ không nhất thiết bị chặn theo $z$, nên chứng minh cho phương trình lùi không chuyển sang được.

Cho $y_0, y_1, \ldots, y_n$ là các trạng thái với $y_{k-1} \ne y_k$. Xác suất để xích xuất phát từ $y_0$ thực hiện đúng $n$ bước nhảy cho đến $t$, đi qua lần lượt các trạng thái này, là
$$ a_t(y_0, \ldots, y_n) = \prod_{k=1}^{n} q(y_{k-1}, y_k) \int \exp\Big( -\sum_{k=0}^{n} q(y_k) (t_{k+1} - t_k) \Big) \, dt_1 \cdots dt_n , $$ {#eq:ctq-path-weight}
trong đó tích phân lấy trên $0 = t_0 < t_1 < \cdots < t_n < t_{n+1} = t$. Thật vậy, thời gian lưu ở $y_{k-1}$ và bước nhảy đến $y_k$ cho thừa số $q(y_{k-1}) e^{-q(y_{k-1}) s} \cdot \Pi(y_{k-1}, y_k)$, và thời gian lưu ở $y_n$ vượt quá $t - t_n$.

::: proposition prop:ctq-forward (Phương trình tiến) {lean="none: chứng minh dựa vào các phương trình lùi, mà Lean chưa có"}
Các ma trận chuyển $P_t$ của xích tối tiểu cũng là nghiệm không âm nhỏ nhất của phương trình tiến @eq:ctq-forward.
:::

::: proof
Bước 1. Trong @eq:ctq-path-weight, cố định thời điểm $s = t_n$ của bước nhảy cuối cùng và lấy tích phân theo các thời điểm khác. Ta được
$$ a_t(y_0, \ldots, y_n) = \int_0^t a_s(y_0, \ldots, y_{n-1}) \, q(y_{n-1}, y_n) \, e^{-q(y_n)(t - s)} \, ds . $$
Lấy tổng trên mọi quỹ đạo từ $x$ đến $y$, với mọi số bước nhảy, ta được
$$ P_t(x, y) = \mathbf{1}\{x = y\} e^{-q(y) t} + \int_0^t k(s) \, e^{-q(y)(t-s)} \, ds, \quad k(s) = \sum_{z \ne y} P_s(x, z) q(z, y) . $$ {#eq:ctq-last-jump}

Bước 2. Theo @thm:ctq-backward và Bước 2 trong chứng minh của nó, $P_t(x, y)$ có đạo hàm liên tục theo $t$. Vậy $D(t) = \frac{d}{dt} P_t(x, y) + q(y) P_t(x, y)$ liên tục. Theo @eq:ctq-last-jump, $e^{q(y) t} P_t(x, y)$ là một tích phân của $e^{q(y) s} k(s)$, nên $k(s) = D(s)$ với hầu hết $s$. Ta phải chứng minh điều đó với mọi $s$. Theo @eq:ctq-continuity, $P_{s+h}(x, z) \ge P_h(x, x) P_s(x, z) \ge e^{-q(x) h} P_s(x, z)$ với mọi $z$. Vậy $e^{-q(x) h} k(s) \le k(s + h)$ với mọi $s, h \ge 0$. Cho $h \to 0$ qua các giá trị có $k(s + h) = D(s + h)$. Ta được $k(s) \le D(s)$. Với $s > 0$, dùng bất đẳng thức từ $s - h$ đến $s$ theo cùng cách, ta được $D(s) \le k(s)$. Với $s = 0$, cả hai vế đều bằng $q(x, y)$ nếu $x \ne y$, và bằng $0$ nếu $x = y$. Vậy $k = D$, chính là @eq:ctq-forward.

Bước 3. Cho $u$ là một nghiệm không âm. Như trong chứng minh của @thm:ctq-backward, giờ với thừa số $e^{q(y) t}$, nghiệm $u$ thỏa mãn @eq:ctq-last-jump với $\ge$ thay cho $=$. Các xác suất $p^n$ trong chứng minh đó thỏa mãn $p^0 = 0$ và, theo Bước 1, thỏa mãn @eq:ctq-last-jump với $p^{n+1}$ ở vế trái và $p^n$ trong $k$. Vậy theo quy nạp $p^n \le u$ với mọi $n$, và $P_t \le u_t$.
:::

Xem thêm [@norris1997, Theorem 2.8.6].

::: proposition prop:ctq-uniqueness (Tính duy nhất khi không có bùng nổ) {lean="none: chứng minh dựa vào các phương trình lùi, mà Lean chưa có"}
Cho $Q$ không bùng nổ. Xét các họ ma trận không âm có mọi tổng hàng không vượt quá $1$. Trong các họ đó, $(P_t)$ là nghiệm duy nhất của phương trình lùi, và cũng là nghiệm duy nhất của phương trình tiến.
:::

::: proof
Cho $u$ là một nghiệm như vậy của một trong hai phương trình. Khi đó $u_t(x, y) \ge P_t(x, y)$ với mọi $y$. Theo @eq:ctq-row-sum, hàng $x$ của $P_t$ có tổng bằng $1$, và hàng $x$ của $u_t$ có tổng không vượt quá $1$. Vậy đẳng thức xảy ra với mỗi $y$.
:::

Với một tập hữu hạn, phương trình lùi là một hệ phương trình vi phân thường tuyến tính có nghiệm duy nhất $e^{tQ}$. Vậy @thm:ctq-backward chứa kết quả $P_t = e^{tQ}$ (@thm:mkv-matrix-exponential). Khi có bùng nổ, tính duy nhất không còn đúng với phương trình lùi. Khi đó nó có những nghiệm khác, kể cả với mọi tổng hàng bằng $1$ (@exr:ctq-backward-many, @exr:ctq-feller). Phương trình tiến vẫn có thể chỉ có một nghiệm. Với một xích sinh thuần túy, ta giải nó lần lượt từng cột một.

## Phép đều hóa {#sec:ctq-uniformization}

Giả sử mọi tốc độ đều không vượt quá $\theta$. Khi đó ta có thể cho một đồng hồ cường độ $\theta$ reo cho mọi trạng thái, và tại một tiếng reo, xích cũng có thể ở nguyên chỗ cũ.

::: proposition prop:ctq-uniformization (Phép đều hóa) {lean="none: thư viện này chỉ có kết quả cho không gian trạng thái hữu hạn"}
Cho $0 < \theta < \infty$ và $q(x) \le \theta$ với mọi $x$. Khi đó $K = I + Q / \theta$ là một ma trận ngẫu nhiên, và
$$ P_t = \sum_{n=0}^{\infty} e^{-\theta t} \frac{(\theta t)^n}{n!} K^n . $$ {#eq:ctq-uniformization}
:::

::: proof
Các phần tử $K(x, x) = 1 - q(x)/\theta$ và $K(x, y) = q(x, y)/\theta$ không âm, và các hàng của $K$ có tổng bằng $1$. Gọi $u_t$ là vế phải của @eq:ctq-uniformization. Nó không âm, có các tổng hàng bằng $1$ và $u_0 = I$. Các phần tử của $K^n$ không vượt quá $1$, nên ta có thể lấy đạo hàm từng số hạng của chuỗi lũy thừa:
$$ \frac{d}{dt} u_t = -\theta u_t + \theta \sum_{n=1}^{\infty} e^{-\theta t} \frac{(\theta t)^{n-1}}{(n-1)!} K^n = \theta (K - I) u_t = Q u_t . $$
Các tốc độ bị chặn loại trừ sự bùng nổ, theo @prop:ctq-nonexplosion. Vậy $u_t = P_t$ theo @prop:ctq-uniqueness.
:::

Xích thời gian rời rạc với ma trận $K$ là **xích đều hóa**. Nếu $N$ là một quá trình Poisson cường độ $\theta$ độc lập, thì xích này sau $N_t$ bước có phân phối của $X_t$. Công thức này cũng tốt cho việc tính toán: các số hạng không âm, nên không có gì triệt tiêu nhau. Nếu ta dừng tổng sau $n$ số hạng, sai số trong mỗi hàng không vượt quá xác suất có ít nhất $n$ tiếng reo.

::: example ex:ctq-transient (Giờ đầu tiên của tổng đài hỗ trợ)
Tổng đài hỗ trợ mở cửa khi chưa có người gọi nào. Tính theo phút, các tốc độ là $\lambda = \frac23$ và $\mu = \frac13$, và $\theta = \lambda + 3 \mu = \frac53$. Lấy $300$ làm trạng thái lớn nhất, @eq:ctq-uniformization cho xác suất để cả ba nhân viên đều bận sau $t$ phút:

| $t$ | $3$ | $6$ | $15$ | $30$ | $60$ |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{P}_0(X_t \ge 3)$ | $0.1370$ | $0.2668$ | $0.3897$ | $0.4289$ | $0.4419$ |

Sau một giờ, giá trị này đã gần một giới hạn, mà Mục 6.7 tìm ra là $\frac49$.
:::

::: check chk:ctq-kolmogorov
1. Hãy viết phương trình lùi và phương trình tiến cho quá trình Yule, với phần tử $(1, n)$.
2. Lấy tổng phương trình tiến theo $y$ và đổi thứ tự các tổng mà không chứng minh. Điều này cho gì về các tổng hàng của $P_t$, và nó sai với những xích nào?
:::
