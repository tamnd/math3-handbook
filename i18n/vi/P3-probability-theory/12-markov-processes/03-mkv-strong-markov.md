---
title: Tính Markov mạnh
source: content/P3-probability-theory/12-markov-processes/03-mkv-strong-markov.md
source_hash: "569000ff"
translator: agent
reviewed_by: ""
---

Một bước ngẫu nhiên bước lên với xác suất $0.6$ và bước xuống với xác suất $0.4$. Gọi $\tau$ là lần đầu tiên nó thăm $3$. Thời điểm $\tau$ là ngẫu nhiên, nhưng bước ngẫu nhiên không nhìn trước để quyết định nó. Sau $\tau$, bước ngẫu nhiên phải bắt đầu lại từ $3$, sao cho $X_{\tau + 20} - X_\tau$ có phân phối của bước ngẫu nhiên sau $20$ bước từ $0$. @fig:mkv-strong-markov kiểm tra điều này. Trung bình của $\tau$ trong mô phỏng là $14.82$, so với $3 / 0.2 = 15$ theo đẳng thức Wald (@thm:mart-wald), và mức tăng trung bình sau $\tau$ là $4.05$, so với $20 \cdot 0.2 = 4$.

::: figure fig:mkv-strong-markov {fig=p3-mkv-strong-markov width=1.0 panels=2}
Bước ngẫu nhiên với bước lên có xác suất $0.6$, bị cắt tại lần đầu tiên $\tau$ nó thăm $3$, từ hạt giống numpy $13$. (a) Một quỹ đạo: phần trước $\tau$ màu xám, và $20$ bước sau $\tau$ có màu. (b) Tần suất của $X_{\tau + 20} - X_\tau$ trong $10\,000$ lần chạy, với phân phối của bước ngẫu nhiên sau $20$ bước từ $0$ được vẽ bằng các chấm. Chúng chênh nhau nhiều nhất $0.006$.
:::

::: theorem thm:mkv-strong-markov (Tính Markov mạnh) {lean="none: chứng minh cần phép dịch của một đường đi và tính Markov đơn cho đường đi đã dịch, mà thư viện này chưa phát biểu"}
Cho $(X_n)$ là xích chính tắc với hạch $P$ và phân phối ban đầu $\mu$, và cho $\tau$ là một thời điểm dừng đối với $(\mathcal{F}_n)$. Với mỗi hàm đo được bị chặn $F$ trên $\Omega$ và mỗi $A \in \mathcal{F}_\tau$,
$$ \mathbb{E}_\mu\big[F \circ \theta_\tau ; A \cap \{\tau < \infty\}\big] = \mathbb{E}_\mu\big[\mathbb{E}_{X_\tau}[F] ; A \cap \{\tau < \infty\}\big] . $$
Vậy khi biết $\mathcal{F}_\tau$ và $\tau < \infty$, quỹ đạo $X \circ \theta_\tau = (X_\tau, X_{\tau + 1}, \ldots)$ có phân phối $\mathbb{P}_{X_\tau}$.
:::

::: proof
Theo định nghĩa của $\mathcal{F}_\tau$ (@def:mart-past-at-stopping), $A_n = A \cap \{\tau = n\}$ thuộc $\mathcal{F}_n$. Trên $\{\tau = n\}$ ta có $\theta_\tau = \theta_n$ và $X_\tau = X_n$. Vậy theo @eq:mkv-simple-markov,
$$ \mathbb{E}_\mu[F \circ \theta_\tau ; A_n] = \mathbb{E}_\mu[F \circ \theta_n ; A_n] = \mathbb{E}_\mu\big[\mathbb{E}_{X_n}[F] ; A_n\big] = \mathbb{E}_\mu\big[\mathbb{E}_{X_\tau}[F] ; A_n\big] . $$
Các tập $A_n$ rời nhau với hợp là $A \cap \{\tau < \infty\}$, và $F$ bị chặn. Lấy tổng theo $n$ nhờ định lý hội tụ bị trội (N6, @thm:mct-dominated).
:::

Đây là **tính Markov mạnh**. Với $\tau = n$ cố định, nó là @eq:mkv-simple-markov. Nó không đúng với các thời điểm nhìn trước. Gọi $\sigma$ là $n \le 10$ cuối cùng với $X_n = 0$, đối với bước ngẫu nhiên xuất phát từ $0$. Trên $\{\sigma \le 8\}$, bước ngẫu nhiên không ở $0$ tại thời điểm $\sigma + 2$. Một bước ngẫu nhiên mới xuất phát từ $0$ quay lại $0$ tại thời điểm $2$ với xác suất $2 \cdot 0.6 \cdot 0.4 = 0.48$.

Hai ứng dụng trên một tập đếm được $S$. Đặt $T_y = \min\{n \ge 1 : X_n = y\}$, và gọi $T_y^{(k)}$ là thời điểm của lần thứ $k$ xích thăm $y$ sau thời điểm $0$. Khi đó $T_y^{(k+1)} = T_y^{(k)} + T_y \circ \theta_{T_y^{(k)}}$ trên $\{T_y^{(k)} < \infty\}$, và $X_{T_y^{(k)}} = y$. Định lý với $F = \mathbf{1}_{\{T_y < \infty\}}$ và $A = \Omega$ cho
$$ \mathbb{P}_y\big(T_y^{(k+1)} < \infty\big) = \mathbb{P}_y\big(T_y^{(k)} < \infty\big) \, \mathbb{P}_y(T_y < \infty) . $$
Vậy số lần quay lại $y$ có phân phối hình học, như trong P1, @prop:markov-returns-geometric. Tương tự, với $\tau = T_y$, $A = \{T_y = j\}$ và $F = \mathbf{1}_{\{X_{n-j} = y\}}$, ta được phân tích theo lần đến đầu tiên
$$ P^n(x, y) = \sum_{j=1}^{n} \mathbb{P}_x(T_y = j) \, P^{n-j}(y, y) \quad (n \ge 1) . $$ {#eq:mkv-first-passage}

## Các martingale của một xích

::: proposition prop:mkv-chain-martingale (Các martingale của một xích)
Cho $(X_n)$ là một xích Markov với hạch $P$, và cho $f$ bị chặn và đo được. Khi đó
$$ M_n = f(X_n) - f(X_0) - \sum_{k=0}^{n-1} (Pf - f)(X_k) $$
là một martingale đối với $(\mathcal{F}_n)$.
:::

::: proof
$M_n$ bị chặn bởi $(2n + 2) \sup \lvert f \rvert$ và thích nghi. Số gia của nó là $M_{n+1} - M_n = f(X_{n+1}) - Pf(X_n)$, và phần 3 của @prop:mkv-kernel-compose cho $\mathbb{E}[f(X_{n+1}) \mid \mathcal{F}_n] = Pf(X_n)$.
:::

::: lean prop:mkv-chain-martingale
:::

Toán tử $P - I$ đóng vai trò của một đạo hàm: $f(X_n)$ trôi với tốc độ $(Pf - f)(X_n)$. Một hàm với $Pf = f$ trên một tập $D$ là điều hòa trên $D$, và khi đó $f(X_n)$ không có độ trôi khi xích còn ở trong $D$.

::: proposition prop:mkv-harmonic-hitting (Hàm điều hòa và thời điểm chạm)
Cho $A \in \mathcal{E}$, đặt $H_A = \min\{n \ge 0 : X_n \in A\}$, và cho $f$ bị chặn và đo được với $Pf = f$ trên $E \setminus A$. Khi đó $f(X_{n \wedge H_A})$ là một martingale đối với mỗi $\mathbb{P}_x$. Nếu $\mathbb{P}_x(H_A < \infty) = 1$, thì
$$ f(x) = \mathbb{E}_x\big[f(X_{H_A})\big] . $$
:::

::: proof
Số gia $f(X_{(n+1) \wedge H_A}) - f(X_{n \wedge H_A})$ bằng $\mathbf{1}_{\{H_A > n\}} (M_{n+1} - M_n)$, với $M$ lấy từ @prop:mkv-chain-martingale, vì $Pf(X_n) = f(X_n)$ trên $\{H_A > n\}$. Biến cố $\{H_A > n\}$ thuộc $\mathcal{F}_n$, nên đây là một phép biến đổi martingale (@thm:mart-transform). Vậy $\mathbb{E}_x[f(X_{n \wedge H_A})] = f(x)$. Khi $n \to \infty$, $f(X_{n \wedge H_A}) \to f(X_{H_A})$ trên $\{H_A < \infty\}$, và định lý hội tụ bị chặn cho công thức.
:::

::: lean prop:mkv-harmonic-hitting
:::

Với một bước ngẫu nhiên trên $\{0, \ldots, 6\}$ với bước lên có xác suất $p$ và $A = \{0, 6\}$, đặt $f(0) = 0$ và $f(6) = 1$. Với $r = (1 - p)/p \ne 1$, hàm $f(i) = (r^i - 1)/(r^6 - 1)$ điều hòa trên $\{1, \ldots, 5\}$, và bước ngẫu nhiên chạm $A$ hầu chắc chắn. Vậy $f(i) = \mathbb{P}_i(\text{đến } 6 \text{ trước } 0)$, bài toán phá sản của con bạc trong P1, @prop:gamblers-ruin. Hàm Go `HitBefore` chạy $10^5$ bước ngẫu nhiên với $p = 0.4$ và hạt giống $2$. Nó tìm được $0.0490$, $0.2285$ và $0.6355$ từ $1$, $3$ và $5$, so với các giá trị chính xác $0.04812$, $0.22857$ và $0.63459$ của `HitExact`.

Cùng với định lý hội tụ, martingale này còn cho thấy rằng một hàm bị chặn $f$ với $Pf = f$ trên toàn $S$ là hằng, đối với một xích tối giản hồi quy. Theo @thm:mconv-doob, martingale bị chặn $f(X_n)$ hội tụ hầu chắc chắn. Cố định một trạng thái $y$. Theo $\mathbb{P}_y$, xích quay lại $y$ vô hạn lần (P1, @prop:markov-returns-geometric). Theo tính Markov mạnh, các chuyến đi giữa các lần quay lại này là độc lập, và mỗi chuyến đi thăm $x$ với cùng một xác suất $\mathbb{P}_y(T_x < T_y) > 0$. Vậy xích thăm mỗi trạng thái $x$ vô hạn lần, và $f(X_n)$ nhận các giá trị $f(x)$ và $f(y)$ vô hạn lần. Một dãy hội tụ chỉ có một giới hạn, nên $f(x) = f(y)$ với mọi $x, y$.

::: check chk:mkv-strong-markov
1. $\tau + 1$ có phải là một thời điểm dừng khi $\tau$ là thời điểm dừng không? Còn $\tau - 1$ thì sao?
2. Trong @fig:mkv-strong-markov, vì sao $X_\tau - X_{\tau - 1} = 1$ với mọi lần chạy, trong khi $X_{\tau + 1} - X_\tau = 1$ chỉ với xác suất $0.6$?
3. Với bước ngẫu nhiên công bằng trên $\{0, \ldots, 6\}$, chứng minh rằng $f(i) = i / 6$ điều hòa trên $\{1, \ldots, 5\}$, và tìm $\mathbb{P}_2(\text{đến } 6 \text{ trước } 0)$.
:::
