---
title: Định lý giới hạn trung tâm cho xích
source: content/C13-monte-carlo-methods/08-drift-minorization-coupling/08-drmc-chain-clt.md
source_hash: "687c049b"
translator: agent
reviewed_by: ""
---

Định lý Harris cho tốc độ mà phân phối của $X_n$ tiến tới $\pi$. Mục này cho độ lớn của sai số của trung bình theo xích, qua phương trình Poisson của @sec:drmc-poisson và định lý giới hạn trung tâm cho martingale của @sec:drmc-martingale-clt.

::: definition def:drmc-asymptotic-variance (Phương sai tiệm cận) {lean="none: not in Mathlib; Mathlib has no asymptotic variance of a chain"}
Cho $\pi$ là một xác suất bất biến của $P$ và cho $f$ đo được với $\pi(f^2) < \infty$. Dưới $\mathbb{P}_\pi$, đặt $\gamma_k = \operatorname{Cov}(f(X_0), f(X_k))$. Nếu $\sum_{k \ge 1} |\gamma_k| < \infty$, thì **phương sai tiệm cận** của $f$ là
$$ \sigma^2_\infty(f) = \gamma_0 + 2 \sum_{k \ge 1} \gamma_k . $$
:::

Đây là [[asymptotic-variance-chain|phương sai tiệm cận của trung bình theo xích]]. Dưới $\mathbb{P}_\pi$ xích là dừng, và
$$ \operatorname{Var}\Bigl( \frac{1}{\sqrt n} \sum_{k=0}^{n-1} f(X_k) \Bigr) = \gamma_0 + 2 \sum_{k=1}^{n-1} \Bigl( 1 - \frac{k}{n} \Bigr) \gamma_k \to \sigma^2_\infty(f) $$
theo định lý hội tụ bị trội cho chuỗi. Vậy $\sigma^2_\infty(f)$ là giới hạn của $n$ lần phương sai của trung bình theo xích. Theo @eq:drmc-variance-series và nhận xét sau nó, $\sigma^2_\infty(f) = \pi(g^2 - (Pg)^2)$ dưới các giả thiết của @prop:drmc-poisson-solution với $\theta \le 1/2$.

::: theorem thm:drmc-chain-clt (Định lý giới hạn trung tâm cho các xích ergodic hình học) {lean="none: not in Mathlib; Mathlib has no central limit theorem for Markov chains"}
Cho $P$ thỏa mãn điều kiện trôi hình học với $V$, $\gamma \in (0, 1)$ và $K > 0$, cho mọi tập mức của $V$ là nhỏ, và cho $\pi$ là xác suất bất biến. Cho $f$ đo được với $|f| \le c(1 + V^{1/4})$ với một hằng số $c \ge 0$, và cho $\mu$ là một phân phối với $\mu(V) < \infty$. Khi đó dưới $\mathbb{P}_\mu$,
$$ \frac{1}{\sqrt n} \sum_{k=0}^{n-1} \bigl( f(X_k) - \pi(f) \bigr) \Rightarrow \mathcal{N}\bigl( 0, \sigma^2_\infty(f) \bigr) , \qquad \sigma^2_\infty(f) = \pi\bigl( g^2 - (Pg)^2 \bigr) , $$ {#eq:drmc-chain-clt}
trong đó $g$ là nghiệm của phương trình Poisson của @prop:drmc-poisson-solution.
:::

::: proof
*Kế hoạch.* (i) Phương trình Poisson viết tổng thành một tổng của các hiệu martingale $\xi_k = g(X_k) - Pg(X_{k-1})$ cộng với hai số hạng biên. (ii) Các số hạng biên bị chặn trong $L^1$, nên chúng biến mất sau khi chia cho $\sqrt n$. (iii) Các phương sai có điều kiện là $h(X_{k-1})$ với $h = Pg^2 - (Pg)^2$, và trung bình của chúng dần tới $\pi(h)$ trong $L^2$ nhờ tốc độ hình học cho $V^{1/2}$. (iv) Điều kiện Lindeberg suy ra từ một cận cho $\mathbb{E}\xi_k^4$, và @thm:drmc-martingale-clt kết thúc chứng minh.

*Công cụ.* Với $k \ge 0$, @eq:drmc-iterated-drift cho $\mathbb{E}_\mu V(X_k) = \mu(P^k V) \le \gamma^k \mu(V) + K/(1 - \gamma) \le B$, với $B = \mu(V) + K/(1 - \gamma)$. Đặt $\mathcal{F}_k = \sigma(X_0, \ldots, X_k)$. Phần 3 của @prop:mkv-kernel-compose cho $\mathbb{E}_\mu[\varphi(X_{k+j}) \mid \mathcal{F}_k] = P^j\varphi(X_k)$ với $\varphi$ bị chặn và $j \ge 0$. Đẳng thức này mở rộng cho $\varphi \ge 0$ đo được với $\mathbb{E}_\mu\varphi(X_{k+j}) < \infty$, theo phần 1 của @prop:cexp-convergence áp dụng cho $\varphi \wedge M$, rồi theo tính tuyến tính cho $\varphi$ với $\mathbb{E}_\mu|\varphi(X_{k+j})| < \infty$.

*Bước 1: phép phân tích.* Theo @prop:drmc-poisson-solution với $\theta = 1/4$, $g = \sum_n P^n \bar f$ là một nghiệm của @eq:drmc-poisson và $|g| \le c_1(1 + V^{1/4})$ với một hằng số $c_1$. Đặt $\xi_k = g(X_k) - Pg(X_{k-1})$ với $k \ge 1$. Khi đó
$$ \sum_{k=0}^{n-1} \bar f(X_k) = \sum_{k=0}^{n-1} \bigl( g(X_k) - Pg(X_k) \bigr) = \sum_{k=1}^n \xi_k + g(X_0) - g(X_n) . $$
Vì $|g(X_k)| \le c_1(1 + V^{1/4}(X_k))$ và $V^{1/4} \le 1 + V$, nên $\mathbb{E}_\mu|g(X_k)| \le c_1(2 + B)$, và công cụ ở trên cho $\mathbb{E}_\mu[g(X_k) \mid \mathcal{F}_{k-1}] = Pg(X_{k-1})$. Vậy $(\xi_k)$ là một dãy hiệu martingale cho $(\mathcal{F}_k)$.

*Bước 2: biên.* Ta có $\mathbb{E}_\mu|g(X_0) - g(X_n)| \le 2c_1(2 + B)$, nên $(g(X_0) - g(X_n))/\sqrt n \to 0$ trong $L^1$, do đó theo xác suất. Theo @thm:wconv-slutsky, chỉ cần chỉ ra rằng $\frac{1}{\sqrt n}\sum_{k \le n} \xi_k \Rightarrow \mathcal{N}(0, \sigma^2_\infty(f))$.

*Bước 3: các phương sai có điều kiện.* Khai triển bình phương và dùng công cụ: $v_k = \mathbb{E}_\mu[\xi_k^2 \mid \mathcal{F}_{k-1}] = h(X_{k-1})$ với $h = P(g^2) - (Pg)^2$. Bây giờ $g^2 \le 2c_1^2(1 + V^{1/2})$, và theo @prop:drmc-sqrt-drift, $PV^{1/2} \le V^{1/2} + K^{1/2}$. Vậy $0 \le h \le P(g^2) \le c_2(1 + W)$ với $W = V^{1/2}$ và $c_2 = 2c_1^2(1 + K^{1/2})$. Vì $\pi P = \pi$, nên $\pi(h) = \pi(g^2) - \pi((Pg)^2)$, và ta gọi số này là $\sigma^2$. Đặt $\bar h = h - \sigma^2$, khi đó $|\bar h| \le c_3(1 + W)$ với $c_3 = c_2 + \sigma^2$.

Như trong chứng minh của @prop:drmc-poisson-solution với $\theta = 1/2$, @cor:drmc-m-step cho $W$ cho $m \ge 1$, $\beta > 0$, $\bar\alpha_m < 1$ và một hằng số $D$ với $|P^j \bar h| \le D r^j (1 + W)$ với $j \ge 0$, trong đó $r = \bar\alpha_m^{1/m}$; ở đây $\bar\alpha_m^{\lfloor j/m \rfloor} \le r^j/\bar\alpha_m$. Với $j \ge 1$, công cụ và quy tắc tháp cho
$$ \bigl| \mathbb{E}_\mu[\bar h(X_k) \bar h(X_{k+j})] \bigr| = \bigl| \mathbb{E}_\mu[\bar h(X_k) P^j \bar h(X_k)] \bigr| \le D r^j c_3 \, \mathbb{E}_\mu\bigl[ (1 + W(X_k))^2 \bigr] \le 2 D r^j c_3 (1 + B) , $$
vì $(1 + W)^2 \le 2 + 2W^2 = 2 + 2V$. Ngoài ra $\mathbb{E}_\mu \bar h(X_k)^2 \le 2c_3^2(1 + B)$. Khai triển bình phương của tổng:
$$ \mathbb{E}_\mu\Bigl[ \Bigl( \sum_{k=0}^{n-1} \bar h(X_k) \Bigr)^2 \Bigr] \le 2c_3(1 + B) \Bigl( c_3 + \frac{2Dr}{1 - r} \Bigr) n . $$
Chia cho $n^2$. Vậy $\frac1n \sum_{k=1}^n v_k = \frac1n \sum_{k=0}^{n-1} h(X_k) \to \sigma^2$ trong $L^2$, do đó theo xác suất. Đây là điều kiện 1 của @thm:drmc-martingale-clt.

*Bước 4: điều kiện Lindeberg.* Vì $(a + b)^4 \le 8(a^4 + b^4)$ và $(1 + V^{1/4})^4 \le 8(1 + V)$, ta có $g^4 \le 8c_1^4(1 + V)$. Theo bất đẳng thức Jensen cho $P(x, \cdot)$ (@thm:cexp-conditional-jensen với $\sigma$-đại số tầm thường), $(Pg)^4 \le P(g^4)$, và $\mathbb{E}_\mu[P(g^4)(X_{k-1})] = \mathbb{E}_\mu g^4(X_k)$ theo công cụ. Do đó
$$ \mathbb{E}_\mu\xi_k^4 \le 8 \bigl( \mathbb{E}_\mu g^4(X_k) + \mathbb{E}_\mu g^4(X_k) \bigr) \le 128 c_1^4 (1 + B) . $$
Trên $\{|\xi_k| > \varepsilon\sqrt n\}$ ta có $\xi_k^2 \le \xi_k^4/(\varepsilon^2 n)$, nên
$$ \frac1n \sum_{k=1}^n \mathbb{E}_\mu\bigl[ \xi_k^2 \mathbf{1}_{\{|\xi_k| > \varepsilon\sqrt n\}} \bigr] \le \frac{128 c_1^4 (1 + B)}{\varepsilon^2 n} \to 0 . $$
Vế trái là kỳ vọng của tổng có điều kiện trong điều kiện 2 của @thm:drmc-martingale-clt, nên điều kiện đó đúng theo bất đẳng thức Markov. Ngoài ra $\mathbb{E}_\mu\xi_k^2 < \infty$, và @thm:drmc-martingale-clt cho $\frac{1}{\sqrt n}\sum_{k \le n} \xi_k \Rightarrow \mathcal{N}(0, \sigma^2)$. Cuối cùng $\sigma^2 = \pi(g^2 - (Pg)^2) = \sigma^2_\infty(f)$ theo Phần 4 của @prop:drmc-poisson-solution và nhận xét sau nó.
:::

Giả thiết $|f| \le c(1 + V^{1/4})$ đến từ các mômen bậc bốn trong Bước 4. Các tài liệu chỉ cần $f^2 \le V$, với một cận tinh hơn cho các phương sai có điều kiện. Jones phát biểu một định lý như vậy dưới một điều kiện trôi hình học [@jones2004, Theorem 1], và Roberts và Rosenthal cũng vậy [@robertsrosenthal2004, Theorem 28]. Glynn và Meyn chứng minh một dạng hàm bằng phương trình Poisson [@glynnmeyn1996, Theorem 4.2]. Trên một không gian đếm được, P4 chứng minh một định lý giới hạn trung tâm bằng tái sinh, với phương sai $s^2/\mathbb{E}_x\tau_x^+$ (@thm:renw-chain-clt). Khi cả hai định lý đều áp dụng được, hai phương sai trùng nhau, vì giới hạn yếu là duy nhất.

## Hai kiểm tra bằng mô phỏng

*AR(1).* Với $f(x) = x$, cận $|f| \le c(1 + V^{1/4})$ không đúng cho $V = 1 + x^2$, nên lấy $V(x) = 1 + x^4$. Khi đó $PV(x) = 1 + \rho^4 x^4 + 6\rho^2 s^2 x^2 + 3s^4$, và $6\rho^2 s^2 x^2 \le \delta x^4 + 9\rho^4 s^4/\delta$ với $\delta = (1 - \rho^4)/2$. Vậy điều kiện trôi đúng với $\gamma = (1 + \rho^4)/2$ và $K = 1 + 3s^4 + 18\rho^4 s^4/(1 - \rho^4)$. Các tập mức là các khoảng, nhỏ theo @prop:gssc-ar1-small. Định lý cho phương sai $(1 + \rho)/(1 - \rho) = 19$ với $\rho = 0.9$. Chương trình chạy $10^4$ xích độ dài $n = 1000$ xuất phát từ $\pi$, với hạt giống $(2026, 88)$. Phương sai mẫu của $\sqrt n$ lần trung bình là $18.81$. Phương sai chính xác với $n = 1000$ là $1 + 2\sum_{1 \le k < n}(1 - k/n)\rho^k = 18.82$, và sai số chuẩn của ước lượng này vào khoảng $19\sqrt{2/10^4} = 0.27$. @fig:drmc-clt cho thấy biểu đồ tần suất.

*Metropolis bước ngẫu nhiên.* Với $\pi = \mathcal{N}(0, 1)$ và bước đều trên $[-1, 1]$, @thm:drmc-rwm-geometric cho các giả thiết với $V(x) = e^{|x|/2}$, và $|x| \le 8(1 + e^{|x|/8})$. Giá trị trên lưới của @sec:drmc-poisson là $\sigma^2_\infty = 16.26$. Phương pháp trung bình theo lô trên mười xích độ dài $10^6$, với các hạt giống từ $(2026, 860)$ đến $(2026, 869)$, cho $16.33$, và độ phân tán của mười lần chạy cho sai số chuẩn $0.14$. Lý thuyết của Mục 8.9 cho sai số chuẩn $16.26\sqrt{2 \cdot 1000/10^6}/\sqrt{10} = 0.23$; một sai số chuẩn tính từ $10$ lần chạy tự nó cũng không chắc chắn. Độ chênh $0.07$ so với giá trị trên lưới là nhỏ so với cả hai số đó. Mục 8.9 giải thích ước lượng này.

::: figure fig:drmc-clt {fig=c13-drmc-clt width=0.85}
Biểu đồ tần suất của $\sqrt n$ lần trung bình theo xích của $f(x) = x$ cho AR(1) với $\rho = 0.9$, trên $10^4$ xích độ dài $n = 1000$ xuất phát từ $\pi$. Nét liền: mật độ của $\mathcal{N}(0, 19)$ từ @thm:drmc-chain-clt. Nét đứt: mật độ của $\mathcal{N}(0, 1)$, là mật độ mà một phân tích coi các mẫu là độc lập sẽ dùng. Biểu đồ tần suất là của một lần chạy khác với lần chạy trong phần kiểm tra bên dưới, do chương trình vẽ hình thực hiện với các số ngẫu nhiên của riêng nó; phương sai mẫu của lần chạy này là $18.53$.
:::

::: check chk:drmc-chain-clt

1. Với xích AR(1) với $\rho = -0.5$ và $f(x) = x$, $\sigma^2_\infty(f)$ bằng bao nhiêu?
2. Trong Bước 1, vì sao số hạng biên là $g(X_0) - g(X_n)$ mà không phải $g(X_0) - g(X_{n-1})$?
3. Bước nào của chứng minh hỏng nếu $\mu(V) = \infty$?
:::
