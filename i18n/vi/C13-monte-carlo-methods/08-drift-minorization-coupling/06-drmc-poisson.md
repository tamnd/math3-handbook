---
title: Phương trình Poisson
source: content/C13-monte-carlo-methods/08-drift-minorization-coupling/06-drmc-poisson.md
source_hash: "b740f575"
translator: agent
reviewed_by: ""
---

Cho $\pi$ là xác suất bất biến của $P$ và cho $f$ là một hàm với $\pi(|f|) < \infty$. Sai số của trung bình theo xích là $\frac1n \sum_{k<n} f(X_k) - \pi(f)$. Một định lý giới hạn trung tâm cho sai số này cần nhiều hơn một tốc độ cho $P^n(x, \cdot)$, vì các số hạng $f(X_k)$ phụ thuộc nhau. Phương trình Poisson biến tổng này thành một martingale cộng với hai số hạng biên, và Mục 8.8 áp dụng một định lý giới hạn trung tâm cho martingale vào nó.

::: definition def:drmc-poisson-equation (Phương trình Poisson của xích) {lean="none: not in Mathlib; Mathlib has no Poisson equation for a kernel"}
Cho $f$ đo được với $\pi(|f|) < \infty$ và đặt $\bar f = f - \pi(f)$. Một hàm đo được $g$ với $P|g| < \infty$ trên $E$ là một nghiệm của **phương trình Poisson của xích** cho $f$ nếu
$$ g - Pg = \bar f . $$ {#eq:drmc-poisson}
:::

Tên gọi này đến từ phương trình Poisson $-\Delta u = f$ của giải tích, với $I - P$ ở vị trí của $-\Delta$. Nếu $P^n \bar f \to 0$ đủ nhanh, thì chuỗi $g = \sum_{n \ge 0} P^n \bar f$ là một ứng viên: về hình thức, $g - Pg = \sum_{n \ge 0} P^n \bar f - \sum_{n \ge 1} P^n \bar f = \bar f$. Nói bằng lời, $g(x) = \sum_{n \ge 0} \mathbb{E}_x[\bar f(X_n)]$ là tổng phần vượt của $f$ mà xích thu được từ $x$ trước khi nó quên điểm xuất phát. Kết quả sau làm cho bước hình thức này thành chính xác. Các giả thiết của nó đúng cho Metropolis bước ngẫu nhiên dưới @thm:drmc-rwm-geometric.

::: proposition prop:drmc-poisson-solution (Nghiệm của phương trình Poisson) {lean="none: not in Mathlib; Mathlib has no Poisson equation for a kernel"}
Cho $P$ thỏa mãn điều kiện trôi hình học với $V$, $\gamma \in (0, 1)$ và $K > 0$, và cho mọi tập mức $\{V \le R\}$, $R > 0$, là $(m_R, \varepsilon_R, \nu_R)$-nhỏ với một $m_R \ge 1$, một $\varepsilon_R > 0$ và một $\nu_R$ nào đó. Cho $\pi$ là xác suất bất biến, cho $0 < \theta \le 1$, và cho $f$ đo được với $|f| \le c(1 + V^\theta)$ với một hằng số $c \ge 0$.

1. Chuỗi $g = \sum_{n \ge 0} P^n \bar f$ hội tụ tuyệt đối tại mọi điểm, và có một hằng số $c'$ với $\sum_{n \ge 0} |P^n \bar f| \le c'(1 + V^\theta)$. Nói riêng, $|g| \le c'(1 + V^\theta)$.
2. Hàm $g$ là một nghiệm của @eq:drmc-poisson, và $\pi(g) = 0$.
3. Nếu $g'$ là một nghiệm thứ hai với $|g'| \le c''(1 + V^\theta)$, thì $g' - g$ là hằng số.
4. Nếu $\theta \le 1/2$, thì $\pi(g^2) < \infty$, và
$$ \pi\bigl( g^2 - (Pg)^2 \bigr) = 2\pi(\bar f g) - \pi(\bar f^2) = \pi(\bar f^2) + 2 \sum_{n \ge 1} \pi(\bar f \, P^n \bar f) , $$ {#eq:drmc-variance-series}
trong đó chuỗi hội tụ tuyệt đối.
:::

Trường hợp $\theta = 1/2$ cho $\pi(g^2) < \infty$, là điều mà martingale của Mục 8.8 cần. Trường hợp $\theta = 1/4$ cho $\pi(g^4) < \infty$, là điều mà điều kiện Lindeberg của martingale đó cần.

::: proof
*Một độ trôi cho $W = V^\theta$.* Theo @prop:drmc-sqrt-drift, $PW \le \gamma^\theta W + K^\theta$, với $0 < \gamma^\theta < 1$ và $K^\theta > 0$. Cố định $R_W > 2K^\theta/(1 - \gamma^\theta)$. Tập mức $\{W \le R_W\}$ là $\{V \le R_W^{1/\theta}\}$, và tập này nhỏ theo giả thiết. Vậy @cor:drmc-m-step áp dụng được cho $W$. Hệ quả đó cho $\beta > 0$, $m \ge 1$, $\bar\alpha_m < 1$ và xác suất bất biến duy nhất, tức là $\pi$, với $\pi(W) \le K^\theta/(1 - \gamma^\theta)$. Ở đây $\|\cdot\|_\beta$ là chuẩn có trọng với trọng $1 + \beta W$.

*Phần 1.* Vì $\pi(|f|) \le c(1 + \pi(W)) < \infty$, nên $\bar f$ được xác định. Với $k = \max(1, 1/\beta)$ ta có $1 + W \le k(1 + \beta W)$, nên $|\bar f| \le c(1 + W) + c(1 + \pi(W)) \le c(2 + \pi(W)) k (1 + \beta W)$, tức là $\|\bar f\|_\beta \le a = c(2 + \pi(W)) k$. Vì $\pi(\bar f) = 0$, @cor:drmc-m-step cho
$$ |P^n \bar f(x)| \le A \, a \, \bar\alpha_m^{\lfloor n/m \rfloor} (1 + \beta W(x)) , \qquad A = (1 + \beta K^\theta)^{m-1} (2 + \beta\pi(W)) . $$
Mỗi giá trị của $\lfloor n/m \rfloor$ xuất hiện $m$ lần, nên $\sum_{n \ge 0} \bar\alpha_m^{\lfloor n/m \rfloor} = m/(1 - \bar\alpha_m)$. Do đó $\sum_n |P^n \bar f| \le c'(1 + W)$ với $c' = A a m \max(1, \beta)/(1 - \bar\alpha_m)$. Mỗi $P^n \bar f$ đều đo được: với $\varphi \ge 0$ đo được, $P\varphi = \lim_M P(\varphi \wedge M)$ theo định lý hội tụ đơn điệu, và mỗi $P(\varphi \wedge M)$ đo được theo @prop:mkv-kernel-compose. Vậy $g$ đo được, vì nó là giới hạn theo từng điểm của các hàm đo được.

*Phần 2.* Cố định $x$. Các tổng riêng của $\sum_n P^n \bar f(y)$ bị chặn bởi $c'(1 + W(y))$, và $PW(x) < \infty$. Theo định lý hội tụ bị trội dưới $P(x, \cdot)$,
$$ Pg(x) = \sum_{n \ge 0} P(P^n \bar f)(x) = \sum_{n \ge 1} P^n \bar f(x) = g(x) - \bar f(x) . $$
Ở đây $P(P^n \bar f) = P^{n+1} \bar f$ theo @prop:mkv-kernel-compose, áp dụng cho phần dương và phần âm qua cùng giới hạn theo $M$ đó. Cũng như vậy, $\pi(W) < \infty$ và $\pi P^n = \pi$ cho $\pi(g) = \sum_n \pi(P^n \bar f) = \sum_n \pi(\bar f) = 0$. Ngoài ra $P|g| \le c'(1 + PW) < \infty$.

*Phần 3.* Đặt $h = g' - g$. Khi đó $h - Ph = 0$, nên $h = P^n h$ với mọi $n$, và $|h| \le (c' + c'')(1 + W)$, nên $\|h\|_\beta < \infty$. Theo @cor:drmc-m-step, $|P^n h(x) - \pi(h)| \to 0$ với mọi $x$. Do đó $h(x) = \pi(h)$ với mọi $x$.

*Phần 4.* Cho $\theta \le 1/2$. Khi đó $W^2 = V^{2\theta} \le 1 + V$, và $\pi(V) < \infty$ theo @cor:drmc-m-step. Vậy $(1 + W)^2 \le 2 + 2W^2$ khả tích theo $\pi$, và các hàm $g^2$, $\bar f^2$ và $|\bar f| \sum_n |P^n \bar f|$ cũng vậy. Từ $Pg = g - \bar f$ ta được $(Pg)^2 = g^2 - 2\bar f g + \bar f^2$, và đây là đẳng thức thứ nhất. Cho đẳng thức thứ hai, định lý hội tụ bị trội dưới $\pi$ cho $\pi(\bar f g) = \sum_{n \ge 0} \pi(\bar f P^n \bar f)$, với hội tụ tuyệt đối, và số hạng $n = 0$ là $\pi(\bar f^2)$.
:::

Dưới $\mathbb{P}_\pi$, ta có $\pi(\bar f P^n \bar f) = \operatorname{Cov}(f(X_0), f(X_n))$, vì $\mathbb{E}_\pi[\bar f(X_0) \bar f(X_n)] = \mathbb{E}_\pi[\bar f(X_0) P^n \bar f(X_0)]$ theo Phần 3 của @prop:mkv-kernel-compose. Vậy @eq:drmc-variance-series là $\operatorname{Var}_\pi f + 2 \sum_{n \ge 1} \operatorname{Cov}_\pi(f(X_0), f(X_n))$. Mục 8.8 chỉ ra rằng số này là phương sai trong định lý giới hạn trung tâm. @exr:drmc-variance-formula yêu cầu các chi tiết, và @exr:drmc-two-state giải phương trình này cho một xích trên hai trạng thái.

## Hai ví dụ

*AR(1).* Cho $X_{n+1} = \rho X_n + s Z_{n+1}$ với $0 < |\rho| < 1$, và $f(x) = x$. Khi đó $\pi = \mathcal{N}(0, 1)$, $\bar f = f$ và $P^n f(x) = \rho^n x$, nên
$$ g(x) = \sum_{n \ge 0} \rho^n x = \frac{x}{1 - \rho} , \qquad g(x) - Pg(x) = \frac{x - \rho x}{1 - \rho} = x . $$
Với $V(x) = 1 + x^2$ ta có $|f| \le V^{1/2}$, và các tập mức nhỏ theo @prop:gssc-ar1-small. @eq:drmc-variance-series cho
$$ \pi\bigl( g^2 - (Pg)^2 \bigr) = \frac{2}{1 - \rho} - 1 = \frac{1 + \rho}{1 - \rho} = 1 + 2 \sum_{n \ge 1} \rho^n . $$
Với $\rho = 0.9$ số này là $19$. Khi đó trung bình theo xích hành xử như một trung bình của $n/19$ mẫu độc lập. Với $\rho < 0$ số này nhỏ hơn $1$, và trung bình theo xích tốt hơn các mẫu độc lập.

*Metropolis bước ngẫu nhiên.* Với $\pi = \mathcal{N}(0, 1)$, bước đều trên $[-1, 1]$ và $f(x) = x$, không có công thức dạng đóng. Chương trình thay $\mathbb{R}$ bằng một lưới bước $0.01$ trên $[-7, 7]$, dựng ma trận của hạch từ @eq:mhgs-kernel, và cộng các $P^n \bar f$ cho đến khi các số hạng nhỏ hơn $10^{-12}$. Việc này cần $263$ số hạng. Kết quả là $g(1) = 7.766$, $g(2) = 18.42$, $g(4) = 49.51$ và $\pi(g^2 - (Pg)^2) = 16.26$. Nghiệm này tăng nhanh hơn tuyến tính. Một lập luận gần đúng giải thích điều này: ở xa, một bước về phía $0$ luôn được chấp nhận và một bước ra xa gần như không bao giờ được chấp nhận, nên bước trung bình là $-1/4$. Từ $x$ xích cần khoảng $4x$ bước để quay về, và trên đường đi nó thu được khoảng $4x \cdot x/2 = 2x^2$. Gần $0$ các bước ra xa thường được chấp nhận, bước trung bình gần $0$ hơn, và xích thu được nhiều hơn; vì vậy $g(4) = 49.51$ vượt quá $2 \cdot 4^2 = 32$. @fig:drmc-poisson cho thấy cả hai nghiệm.

::: figure fig:drmc-poisson {fig=c13-drmc-poisson width=0.85}
Nghiệm $g$ của phương trình Poisson cho $f(x) = x$. Nét đứt: AR(1) với $\rho = 0.9$, khi đó $g(x) = 10x$. Nét liền: Metropolis bước ngẫu nhiên trên $\mathcal{N}(0, 1)$ với bước đều trên $[-1, 1]$, tính trên một lưới bước $0.01$ trên $[-7, 7]$. Nét chấm: các tổng riêng $\sum_{n < N} P^n f$ của xích thứ hai với $N = 5$ và $N = 20$.
:::

::: check chk:drmc-poisson

1. Với xích AR(1) và $f(x) = x^2$, chỉ ra rằng $g(x) = (x^2 - 1)/(1 - \rho^2)$ là một nghiệm của phương trình Poisson.
2. Vì sao cần $\theta \le 1/2$ trong Phần 4 của @prop:drmc-poisson-solution?
3. Chứng minh dùng điều mọi tập mức của $V$ đều nhỏ ở đâu, chứ không chỉ một tập mức?
:::
