---
title: Quá trình Poisson phức hợp và quá trình Lévy
source: content/P4-stochastic-processes/05-poisson-processes/07-ppp-levy.md
source_hash: "18d14cf1"
translator: agent
reviewed_by: ""
---

Các khoản bồi thường tới công ty bảo hiểm tại các thời điểm đến $T_1 < T_2 < \cdots$ của một quá trình Poisson, và khoản bồi thường tại $T_i$ có số tiền $\xi_i$. Tổng các khoản bồi thường tính đến $t$ là một quá trình nhảy những lượng ngẫu nhiên.

::: definition def:ppp-compound (Quá trình Poisson phức hợp)
Cho $(N_t)$ là một quá trình Poisson cường độ $\lambda > 0$, và cho $\xi_1, \xi_2, \ldots$ là các biến thực độc lập có cùng phân phối $\rho$, độc lập với $(N_t)$. Quá trình $X_t = \sum_{i=1}^{N_t} \xi_i$, $t \ge 0$, là một **quá trình Poisson phức hợp** với cường độ $\lambda$ và phân phối bước nhảy $\rho$.
:::

::: lean def:ppp-compound
:::

::: proposition prop:ppp-compound (Số gia và hàm đặc trưng) {lean="none: phân phối của tổng phức hợp cần phép lấy điều kiện theo số đếm, mà Lean chưa có"}
Đặt $\varphi(u) = \mathbb{E}[e^{iu\xi_1}]$. Với một quá trình Poisson phức hợp $(X_t)$:

1. các số gia trên các khoảng rời nhau là độc lập, và $X_t - X_s$ có phân phối của $X_{t-s}$ khi $s < t$;
2. ta có $\mathbb{E}[e^{iuX_t}] = \exp(t \lambda (\varphi(u) - 1))$ với mỗi số thực $u$;
3. nếu $\mathbb{E}[\xi_1^2] < \infty$ thì $\mathbb{E}[X_t] = \lambda t \, \mathbb{E}[\xi_1]$ và $\operatorname{Var}(X_t) = \lambda t \, \mathbb{E}[\xi_1^2]$.
:::

::: proof
Theo @ex:ppp-line và @thm:ppp-marking, các cặp $(T_i, \xi_i)$ tạo thành một quá trình điểm Poisson $\hat N$ trên $[0, \infty) \times \mathbb{R}$ với cường độ $\lambda \, dx \otimes \rho$. Với $s < t$ ta có $X_t - X_s = \sum_i f(T_i, \xi_i)$, trong đó $f(x, y) = y \, \mathbf{1}_{(s, t]}(x)$. Ở đây $\int \min(\lvert f \rvert, 1) \, d\hat\Lambda \le \lambda (t - s) < \infty$. Vậy phần 3 của @thm:ppp-campbell cho
$$ \mathbb{E}\big[e^{iu(X_t - X_s)}\big] = \exp\Big(\int_s^t \int (e^{iuy} - 1) \, \rho(dy) \, \lambda \, dx\Big) = \exp\big((t - s) \lambda (\varphi(u) - 1)\big) . $$
Đây là phần 2 khi $s = 0$, vì $T_1 > 0$ hầu chắc chắn. Biểu thức chỉ phụ thuộc vào $t - s$, nên $X_t - X_s$ và $X_{t-s}$ có cùng phân phối. Các số gia trên các khoảng rời nhau là hàm của các phép thu hẹp của $\hat N$ vào các dải rời nhau, và chúng độc lập theo @prop:ppp-restriction. Với phần 3, các đại lượng $\int \lvert f \rvert \, d\hat\Lambda = \lambda(t - s) \mathbb{E}\lvert \xi_1 \rvert$ và $\int f^2 \, d\hat\Lambda = \lambda (t - s) \mathbb{E}[\xi_1^2]$ hữu hạn, nên các phần 1 và 2 của @thm:ppp-campbell áp dụng được.
:::

Với cường độ $2$, $t = 10$ và các khoản bồi thường mũ có trung bình $1$, trung bình là $20$ và phương sai là $2 \cdot 10 \cdot 2 = 40$. Hàm Go `Compound` cho $19.991$ và $39.762$ trong $10^5$ lần chạy với hạt giống $4$.

## Cái nhìn đầu tiên về quá trình Lévy

::: definition def:ppp-levy (Quá trình Lévy)
Một quá trình thực $(X_t)_{t \ge 0}$ là một **quá trình Lévy** nếu

1. ta có $X_0 = 0$ hầu chắc chắn;
2. với $0 \le t_0 < t_1 < \cdots < t_k$, các số gia $X_{t_1} - X_{t_0}, \ldots, X_{t_k} - X_{t_{k-1}}$ là độc lập;
3. số gia $X_t - X_s$ có phân phối của $X_{t-s}$ khi $s < t$;
4. với hầu hết $\omega$, quỹ đạo $t \mapsto X_t(\omega)$ liên tục bên phải và có giới hạn bên trái.
:::

::: lean def:ppp-levy
:::

Đường thẳng $X_t = bt$, chuyển động Brown (@def:brown-brownian) và mỗi quá trình Poisson phức hợp đều là các quá trình Lévy, và tổng của các quá trình Lévy độc lập cũng vậy.

::: example ex:ppp-gamma (Vô hạn bước nhảy nhỏ)
Cho $\hat N$ là một quá trình điểm Poisson trên $[0, \infty) \times (0, \infty)$ với cường độ $dx \otimes y^{-1} e^{-y} \, dy$, và gọi các điểm của nó là $(T_i, Y_i)$. Đặt $X_t = \sum_{i : T_i \le t} Y_i$. Tích phân $\int_0^\infty \min(y, 1) \, y^{-1} e^{-y} \, dy$ không vượt quá $1$, nên $X_t < \infty$ với mọi $t$ hầu chắc chắn, theo @thm:ppp-campbell. Quỹ đạo là tăng, và nó liên tục bên phải theo định lý hội tụ bị trội cho tổng. Các số gia độc lập và dừng, theo lập luận của @prop:ppp-compound. Vậy $(X_t)$ là một quá trình Lévy.

Số bước nhảy có cỡ không vượt quá $1$ trong $(s, t]$ có phân phối $\operatorname{Poisson}\big((t - s) \int_0^1 y^{-1} e^{-y} \, dy\big) = \operatorname{Poisson}(\infty)$. Vậy có vô hạn bước nhảy trong mỗi khoảng. Quá trình này là quá trình gamma: $X_t$ có phân phối $\operatorname{Gamma}(t, 1)$, và $X_1 \sim \operatorname{Exp}(1)$ (@exr:ppp-gamma). Vậy một biến mũ là tổng của vô hạn bước nhảy Poisson.
:::

Một độ trôi, một phần Brown và các bước nhảy là tất cả những gì một quá trình Lévy có thể có. Các bước nhảy là các điểm của một quá trình Poisson, với một hiệu chỉnh khi các bước nhảy nhỏ không có tổng hữu hạn.

::: proposition prop:ppp-levy-khintchine (Công thức Lévy-Khintchine) {lean="none: công thức Lévy-Khintchine không có trong Mathlib"}
Cho $(X_t)$ là một quá trình Lévy. Có đúng một $b \in \mathbb{R}$, một $\sigma^2 \ge 0$ và một độ đo $\nu$ trên $\mathbb{R}$ với $\nu(\{0\}) = 0$ và $\int \min(y^2, 1) \, \nu(dy) < \infty$ sao cho $\mathbb{E}[e^{iuX_t}] = e^{t \psi(u)}$ với mọi $t \ge 0$ và mọi số thực $u$, trong đó
$$ \psi(u) = ibu - \frac{\sigma^2 u^2}{2} + \int \big(e^{iuy} - 1 - iuy \, \mathbf{1}\{\lvert y \rvert \le 1\}\big) \, \nu(dy) . $$ {#eq:ppp-levy-khintchine}
Ngược lại, mỗi bộ ba $(b, \sigma^2, \nu)$ như vậy ứng với một quá trình Lévy.
:::

Ta không chứng minh kết quả này. Applebaum đưa ra một chứng minh [@applebaum2009, Chapters 1 and 2]. Độ đo $\nu$ là độ đo Lévy: $\nu(A)$ là số trung bình các bước nhảy có cỡ thuộc $A$ trong một đơn vị thời gian. Chuyển động Brown có bộ ba $(0, 1, 0)$. Một quá trình Poisson phức hợp có $\sigma^2 = 0$, $\nu = \lambda \rho$ bỏ đi khối lượng tại $0$, và $b = \int_{\lvert y \rvert \le 1} y \, \nu(dy)$, nên số hạng chứa $b$ và số hạng chứa hàm chỉ tiêu triệt tiêu nhau.

## Sự phá sản của một công ty bảo hiểm

Lundberg nghiên cứu thặng dư của một công ty bảo hiểm trong luận án năm 1903 của ông [@lundberg1903]. Công ty bảo hiểm bắt đầu với vốn $u \ge 0$ và thu phí bảo hiểm với cường độ hằng $c > 0$. Các khoản bồi thường $\xi_i > 0$ tới vào các thời điểm đến của một quá trình Poisson cường độ $\lambda$. Thặng dư tại thời điểm $t$ là
$$ U_t = u + ct - \sum_{i=1}^{N_t} \xi_i , $$ {#eq:ppp-surplus}
một quá trình Lévy xuất phát từ $u$. Phá sản là biến cố $U_t < 0$ với một $t$ nào đó. Nếu các khoản bồi thường có trung bình $\mu$ thì trung bình công ty bảo hiểm trả $\lambda \mu$ trong một đơn vị thời gian, nên nó cần $c > \lambda \mu$.

::: proposition prop:ppp-ruin (Phá sản với các khoản bồi thường mũ) {lean="none: cận xác suất phá sản cần martingale của quá trình phức hợp trong thời gian liên tục, mà Lean chưa có"}
Giả sử các khoản bồi thường có phân phối mũ với trung bình $\mu$, và $c > \lambda \mu$. Xác suất phá sản là
$$ \mathbb{P}(U_t < 0 \text{ với ít nhất một } t) = \frac{\lambda \mu}{c} \, e^{-Ru} , \qquad R = \frac{1}{\mu} - \frac{\lambda}{c} . $$ {#eq:ppp-ruin}
:::

::: proof
*Bước ngẫu nhiên.* Giữa các khoản bồi thường, thặng dư tăng, nên phá sản chỉ có thể xảy ra tại một khoản bồi thường. Gọi $G_i$ là các khoảng cách mũ của quá trình Poisson. Sau $n$ khoản bồi thường, thặng dư là $u - S_n$ với $S_n = \sum_{i=1}^{n} (\xi_i - c G_i)$ và $S_0 = 0$. Vậy phá sản là biến cố $\{\tau < \infty\}$ với $\tau = \min\{n : S_n > u\}$. Theo luật mạnh (@prop:slaw-iid-truncation), $S_n / n \to \mu - c/\lambda < 0$, nên $S_n \to -\infty$ hầu chắc chắn.

*Một martingale.* Ta có $0 < R < 1/\mu$, $1 - R\mu = \lambda\mu/c$ và $\lambda + cR = c/\mu$. Với các phân phối mũ có trung bình $\mu$ và có cường độ $\lambda$,
$$ \mathbb{E}[e^{R\xi_1}] = \frac{1}{1 - R\mu} = \frac{c}{\lambda \mu} , \qquad \mathbb{E}[e^{-RcG_1}] = \frac{\lambda}{\lambda + cR} = \frac{\lambda \mu}{c} . $$
Tích của chúng bằng $1$. Vậy $M_n = e^{R S_n}$ là tích của các thừa số độc lập có trung bình $1$. Nó là một martingale đối với các σ-đại số $\mathcal{F}_n$ sinh bởi $\xi_1, G_1, \ldots, \xi_n, G_n$.

*Phép dừng.* Theo @prop:mart-stopped, với mỗi $n$
$$ 1 = \mathbb{E}[M_{\tau \wedge n}] = \mathbb{E}[M_\tau \mathbf{1}\{\tau \le n\}] + \mathbb{E}[e^{R S_n} \mathbf{1}\{\tau > n\}] . $$
Trên $\{\tau > n\}$ ta có $S_n \le u$, nên hàm dưới dấu kỳ vọng cuối cùng không vượt quá $e^{Ru}$, và nó tiến tới $0$ hầu chắc chắn vì $S_n \to -\infty$. Theo định lý hội tụ bị trội, số hạng cuối tiến tới $0$, và theo định lý hội tụ đơn điệu, $1 = \mathbb{E}[M_\tau \mathbf{1}\{\tau < \infty\}]$.

*Phần vượt quá.* Trên $\{\tau = k\}$, khoản bồi thường $\xi_k$ lớn hơn $a = u - S_{k-1} + cG_k \ge 0$. Biến $a$ và biến cố $\{\tau > k - 1\}$ không phụ thuộc vào $\xi_k$. Phân phối mũ không có trí nhớ, nên khi biết $\tau = k$, phần vượt quá $S_k - u = \xi_k - a$ có phân phối mũ với trung bình $\mu$. Vậy
$$ \mathbb{E}[M_\tau \mathbf{1}\{\tau = k\}] = e^{Ru} \, \mathbb{E}[e^{R\xi_1}] \, \mathbb{P}(\tau = k) = e^{Ru} \frac{c}{\lambda \mu} \, \mathbb{P}(\tau = k) . $$
Lấy tổng theo $k \ge 1$, ta được $1 = e^{Ru} \frac{c}{\lambda\mu} \mathbb{P}(\tau < \infty)$.
:::

::: example ex:ppp-ruin (Cần bao nhiêu vốn?)
Giả sử trung bình mỗi tháng có một khoản bồi thường, với trung bình $1$, tính bằng triệu, và phí bảo hiểm là $c = 1.25$. Khi đó $R = 0.2$. Công ty bảo hiểm bắt đầu với vốn bằng không sẽ phá sản với xác suất $0.8$. Với $u = 5$, xác suất này là $0.8 \, e^{-1} = 0.2943$, và với $u = 10$ nó là $0.1083$. Hàm Go `Ruined` mô phỏng $10^5$ công ty bảo hiểm, mỗi công ty với tối đa $500$ khoản bồi thường, với hạt giống $5$. Nó tìm được các tỉ lệ $0.7997$, $0.2933$ và $0.1089$. Để xác suất phá sản không vượt quá $1$ phần trăm, công ty bảo hiểm cần $u \ge 5 \ln 80 \approx 21.9$. @fig:ppp-compound cho thấy một công ty bảo hiểm.
:::

::: figure fig:ppp-compound {fig=p4-ppp-compound width=1.0 panels=2}
Một công ty bảo hiểm mô phỏng với $\lambda = 1$, các khoản bồi thường mũ có trung bình $1$, $c = 1.25$ và $u = 5$, từ hạt giống numpy $8$. (a) Tổng các khoản bồi thường, một quá trình Poisson phức hợp, với trung bình $t$ của nó vẽ nét đứt. (b) Thặng dư $U_t$, tăng với độ dốc $1.25$ giữa các khoản bồi thường.
:::

::: check chk:ppp-levy
1. Cho hai quá trình Poisson phức hợp độc lập với các cường độ $\lambda_1, \lambda_2$ và các phân phối bước nhảy $\rho_1, \rho_2$. Hãy chứng tỏ rằng tổng của chúng có hàm đặc trưng của một quá trình Poisson phức hợp. Tìm cường độ và phân phối bước nhảy của nó.
2. Hãy tìm bộ ba của @prop:ppp-levy-khintchine cho $X_t = 3t + 2B_t$, với một chuyển động Brown $(B_t)$.
3. Xác suất phá sản là bao nhiêu khi $c \le \lambda \mu$? Hãy xử lý trường hợp $c < \lambda \mu$ bằng luật mạnh.
:::
