---
title: Tính Markov
source: content/P6-stochastic-calculus/05-strong-solutions/05-ssde-markov.md
source_hash: "357747ca"
translator: agent
reviewed_by: ""
---

Sau thời điểm $t$, nghiệm của $x' = b(x)$ là nghiệm xuất phát từ $x(t)$. Với @eq:ssde-sde, điều tương tự đúng theo phân phối, vì nhiễu sau thời điểm $t$ là mới. Trong mục này, $b$ và $\sigma$ không phụ thuộc vào $t$ và thỏa mãn @eq:ssde-lipschitz, và $X^x$ là luồng của @thm:ssde-flow. Với một hàm Borel bị chặn $f$ trên $\mathbb{R}^d$ và $s \ge 0$, đặt
$$ P_s f(x) = \mathbb{E} f(X^x_s) . $$ {#eq:ssde-semigroup}
Ánh xạ $(x, \omega) \mapsto X^x_s(\omega)$ liên tục theo $x$ và đo được theo $\omega$, nên nó đo được đồng thời theo cả hai biến, và $P_s f$ là một hàm Borel bị chặn theo định lý Fubini.

::: proposition prop:ssde-feller (Tính chất Feller)
Nếu $f$ bị chặn và liên tục thì $P_s f$ cũng vậy, với mọi $s \ge 0$.
:::

::: proof
Cho $x_n \to x$. Do tính liên tục của luồng, $X^{x_n}_s \to X^x_s$ với mọi $\omega$, nên $f(X^{x_n}_s) \to f(X^x_s)$. Các giá trị này bị chặn bởi $\sup \lvert f \rvert$, và định lý hội tụ bị trội (@thm:mct-dominated) cho $P_s f(x_n) \to P_s f(x)$.
:::

::: theorem thm:ssde-markov (Tính Markov)
Cho $x \in \mathbb{R}^d$, cho $f$ là một hàm Borel bị chặn, và cho $s \ge 0$.

1. Với mọi $t \ge 0$, $\mathbb{E}[f(X^x_{t + s}) \mid \mathcal{F}_t] = P_s f(X^x_t)$ hầu chắc chắn.
2. Với mọi thời điểm dừng $\tau$ có $\tau < \infty$ hầu chắc chắn, $\mathbb{E}[f(X^x_{\tau + s}) \mid \mathcal{F}_\tau] = P_s f(X^x_\tau)$ hầu chắc chắn.
:::

::: proof
*Bước 1: phân phối của $X^y_s$ chỉ phụ thuộc vào $y$.* Cho $W$ là một chuyển động Brown trong $\mathbb{R}^m$ đối với một bộ lọc $(\mathcal{G}_u)$ nào đó thỏa mãn các điều kiện thông thường, có thể trên một không gian khác. Cho $\tilde X^y$ là nghiệm xuất phát từ $y$ khi nhiễu là $W$. Cho $X^n$ và $\tilde X^n$ là các phần tử lặp Picard xuất phát từ $y$ trong Bước 2 của @thm:ssde-existence, dựng từ $B$ và từ $W$. Ta khẳng định rằng $(X^n, B)$ và $(\tilde X^n, W)$ có cùng các phân phối hữu hạn chiều. Với $n = 0$, điều này đúng, vì $X^0 = \tilde X^0 = y$. Nếu nó đúng với $n$, thì theo @prop:itoi-riemann, giá trị $X^{n + 1}_r$ là giới hạn theo xác suất của các tổng trái
$$ y + \sum_k b(X^n_{r_k}) (r_{k + 1} - r_k) + \sum_k \sigma(X^n_{r_k}) (B_{r_{k + 1}} - B_{r_k}) $$
dọc theo các phân hoạch của $[0, r]$, và $\tilde X^{n + 1}_r$ là giới hạn của cùng hàm đó của $(\tilde X^n, W)$. Các giới hạn như vậy có phân phối bằng nhau, và điều đó cho khẳng định với $n + 1$. Vì $X^n_s \to X^y_s$ và $\tilde X^n_s \to \tilde X^y_s$ trong $L^2$, các biến $X^y_s$ và $\tilde X^y_s$ có cùng phân phối. Cũng lập luận đó cho thấy $\tilde X^y_s$ đo được đối với bao đầy đủ của $\sigma(W)$.

*Bước 2: một khởi đầu mới tại thời điểm $t$.* Đặt $W_u = B_{t + u} - B_t$ và $\mathcal{G}_u = \mathcal{F}_{t + u}$. Khi đó $W$ là một chuyển động Brown đối với $(\mathcal{G}_u)$, độc lập với $\mathcal{G}_0 = \mathcal{F}_t$. Đặt $Z_u = X^x_{t + u}$ và $\xi = X^x_t$, biến này $\mathcal{G}_0$-đo được và thuộc $L^2$. Khi đó
$$ Z_u = \xi + \int_0^u b(Z_r) \, dr + \int_0^u \sigma(Z_r) \, dW_r , $$
vì $\int_t^{t + u} \sigma(X^x_r) \, dB_r$ và $\int_0^u \sigma(Z_r) \, dW_r$ là các giới hạn theo xác suất của cùng những tổng trái. Vậy $Z$ là nghiệm mạnh xuất phát từ $\xi$ khi nhiễu là $W$.

*Bước 3: $Z_s = \tilde X^\xi_s$.* Cho $\tilde X$ là luồng khi nhiễu là $W$. Nếu $\xi$ nhận đếm được giá trị $y_k$ trên các biến cố $A_k \in \mathcal{G}_0$, thì $\sum_k \mathbf{1}_{A_k} \tilde X^{y_k}$ giải phương trình với giá trị ban đầu $\xi$. Thật vậy, ta có thể đưa hàm chỉ báo của một biến cố thuộc $\mathcal{G}_0$ ra ngoài cả hai tích phân (hãy kiểm tra trên các hàm sơ cấp dưới dấu tích phân). Theo tính duy nhất theo quỹ đạo, quá trình đó là $Z$, nên $Z_s = \tilde X^\xi_s$. Với $\xi$ tổng quát, cho $\xi_n$ là $\xi$ được làm tròn xuống lưới $2^{-n} \mathbb{Z}^d$. Nghiệm xuất phát từ $\xi_n$ là $\tilde X^{\xi_n}$, và nó dần tới $Z$ trong $L^2$ theo @prop:ssde-dependence. Đồng thời $\tilde X^{\xi_n}_s \to \tilde X^\xi_s$ với mọi $\omega$, do tính liên tục của luồng. Vậy $Z_s = \tilde X^\xi_s$ hầu chắc chắn.

*Bước 4: cố định giá trị ban đầu.* Đặt $\varphi(y) = \mathbb{E} f(\tilde X^y_s)$, và theo Bước 1 nó bằng $P_s f(y)$. Cho $A \in \mathcal{G}_0$, và trước hết cho $f$ bị chặn và liên tục. Với $\xi$ nhận đếm được giá trị như trong Bước 3, biến $\tilde X^{y_k}_s$ độc lập với $\mathcal{G}_0$ theo Bước 1, nên
$$ \mathbb{E}[f(\tilde X^\xi_s) ; A] = \sum_k \mathbb{E}[f(\tilde X^{y_k}_s) ; A \cap A_k] = \sum_k \varphi(y_k) \, \mathbb{P}(A \cap A_k) = \mathbb{E}[\varphi(\xi) ; A] . $$
Với $\xi$ tổng quát, áp dụng điều này cho $\xi_n$. Khi $n \to \infty$, $f(\tilde X^{\xi_n}_s) \to f(\tilde X^\xi_s)$ do tính liên tục của luồng, và $\varphi(\xi_n) \to \varphi(\xi)$ theo @prop:ssde-feller, nên định lý hội tụ bị trội cho $\mathbb{E}[f(Z_s) ; A] = \mathbb{E}[P_s f(\xi) ; A]$. Hàm chỉ báo của một tập đóng là giới hạn giảm của các hàm liên tục bị chặn, nên đẳng thức đúng với hàm đó. Các tập Borel $C$ mà đẳng thức đúng với $f = \mathbf{1}_C$ lập thành một λ-hệ. Các tập đóng lập thành một π-hệ sinh ra các tập Borel, nên theo @thm:salg-pi-lambda đẳng thức đúng với mọi tập Borel, rồi với các hàm đơn giản, và qua giới hạn đều, với mọi hàm Borel bị chặn $f$. Đó là phần 1.

*Phần 2.* Nếu $\tau$ nhận đếm được giá trị $t_k$, cho $A \in \mathcal{F}_\tau$. Khi đó $A \cap \{\tau = t_k\} \in \mathcal{F}_{t_k}$, và phần 1 tại mỗi $t_k$ cho $\mathbb{E}[f(X^x_{\tau + s}) ; A] = \mathbb{E}[P_s f(X^x_\tau) ; A]$. Với $\tau$ tổng quát, đặt $\tau_n = 2^{-n} \lceil 2^n \tau \rceil$. Các thời điểm dừng này giảm tới $\tau$, và $\mathcal{F}_\tau \subseteq \mathcal{F}_{\tau_n}$, nên đẳng thức đúng với $\tau_n$ và mọi $A \in \mathcal{F}_\tau$. Với $f$ liên tục và bị chặn, cả hai vế hội tụ khi $n \to \infty$, nhờ tính liên tục của các quỹ đạo, @prop:ssde-feller và định lý hội tụ bị trội. Bước chuyển từ hàm liên tục sang hàm Borel $f$ giống như trong Bước 4.
:::

Các hàm $P_s$ lập thành một nửa nhóm: theo quy tắc tháp và phần 1,
$$ P_{t + s} f(x) = \mathbb{E} \, \mathbb{E}[f(X^x_{t + s}) \mid \mathcal{F}_t] = \mathbb{E} \, P_s f(X^x_t) = P_t (P_s f)(x) . $$
Vậy nghiệm là một quá trình Markov với nửa nhóm chuyển tiếp $(P_t)$, và Chương 12 tìm toán tử sinh của nửa nhóm này. Bước 1 trở lại trong Chương 6.

::: check chk:ssde-markov
1. Với $dX = dB$ trong $\mathbb{R}$, viết $P_s f(x)$ thành một tích phân theo mật độ chuẩn tắc.
2. Vì sao chứng minh cần các hệ số không phụ thuộc vào $t$? Nếu chúng phụ thuộc vào $t$ thì cái gì thay cho $P_s$?
:::
