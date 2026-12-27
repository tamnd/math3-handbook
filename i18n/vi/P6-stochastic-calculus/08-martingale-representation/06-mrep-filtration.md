---
title: "Bộ lọc Brown"
source: content/P6-stochastic-calculus/08-martingale-representation/06-mrep-filtration.md
source_hash: "fcfcee60"
translator: agent
reviewed_by: ""
---

Các định lý biểu diễn nói về bộ lọc cũng nhiều như nói về $B$. Trên đường đi ta đã tìm được ba sự kiện. Thứ nhất, $\mathcal{F}_t = \sigma(\mathcal{F}^0_t \cup \mathcal{N})$. Thứ hai, mọi biến cố của $\mathcal{F}_0$ có xác suất $0$ hoặc $1$. Thứ ba, mọi martingale đối với $(\mathcal{F}_t)$ có một phiên bản liên tục. Một bộ lọc có các martingale nhảy thì có những thời điểm dừng xảy đến bất ngờ, chẳng hạn bước nhảy đầu tiên của một quá trình Poisson. Trong bộ lọc Brown, mọi thời điểm dừng đều có thể được nhìn thấy trước khi nó đến.

Một thời điểm dừng $\tau$ là khả đoán nếu có các thời điểm dừng $\tau_n$ với $\tau_n \uparrow \tau$ hầu chắc chắn và $\tau_n < \tau$ trên $\{ \tau > 0 \}$. Ta nói dãy $(\tau_n)$ báo trước $\tau$. Thời điểm chạm mức $\tau = \inf \{ t : B_t = 1 \}$ là khả đoán, được báo trước bởi các thời điểm chạm các mức $1 - 1/n$, vì quỹ đạo liên tục và xuất phát từ $0$.

::: proposition prop:mrep-predictable (Các thời điểm dừng là khả đoán)
Mọi thời điểm dừng của bộ lọc Brown $(\mathcal{F}_t)$ là khả đoán.
:::

::: proof
Biến cố $\{ \tau = 0 \}$ thuộc $\mathcal{F}_0$, nên có xác suất $0$ hoặc $1$ theo @thm:mrep-ito. Nếu nó có xác suất $1$ thì dãy hằng $\tau_n = 0$ báo trước $\tau$. Từ đây giả sử $\tau > 0$ hầu chắc chắn.

Đặt $Y = 1 - e^{-\tau}$, với $e^{-\infty} = 0$, và $M_t = \mathbb{E}[Y \mid \mathcal{F}_t]$, được lấy liên tục nhờ @thm:mrep-martingale. Quá trình $A_t = 1 - e^{-(t \wedge \tau)}$ liên tục và thích nghi, và $Y - A_t = e^{-(t \wedge \tau)} - e^{-\tau}$. Vậy
$$ Z_t = M_t - A_t = \mathbb{E} \big[ e^{-(t \wedge \tau)} - e^{-\tau} \, \big| \, \mathcal{F}_t \big] $$
liên tục, và $0 \le Z_t \le e^{-t}$ với mọi $t$, hầu chắc chắn. Trên biến cố $\{ \tau \le t \}$ thuộc $\mathcal{F}_t$, biến bên trong trung bình có điều kiện bằng $0$, nên $Z_t = 0$ ở đó. Do tính liên tục, $Z_t = 0$ với mọi $t \ge \tau$, hầu chắc chắn.

Đặt $\rho = \inf \{ t : Z_t = 0 \}$, một thời điểm dừng với $\rho \le \tau$. Với $k \ge 1$, định lý dừng tùy chọn (@thm:ctm-optional-stopping) tại thời điểm bị chặn $\rho \wedge k$ cho $Z_{\rho \wedge k} = \mathbb{E}[e^{-(\rho \wedge k \wedge \tau)} - e^{-\tau} \mid \mathcal{F}_{\rho \wedge k}]$. Biến cố $\{ \rho \le k \}$ thuộc $\mathcal{F}_{\rho \wedge k}$, và trên đó $Z_{\rho \wedge k} = Z_\rho = 0$, nên
$$ \mathbb{E} \big[ (e^{-\rho} - e^{-\tau}) \mathbf{1}_{\{ \rho \le k \}} \big] = 0 . $$
Biến bên trong không âm, và dương ở nơi $\rho < \tau$, nên $\rho = \tau$ hầu chắc chắn trên $\{ \rho \le k \}$ với mọi $k$, và cũng vậy trên $\{ \rho = \infty \}$, nơi $\tau = \infty$. Vậy $\rho = \tau$ hầu chắc chắn.

Đặt $\tau_n = \inf \{ t : Z_t \le 1/n \}$. Đây là các thời điểm dừng tăng theo $n$, và $\tau_n \le \log n$, vì $Z_t \le e^{-t}$. Nếu $\tau < \infty$ thì $Z_{\tau_n} \le 1/n$ trong khi $Z_0 = \mathbb{E} Y > 0$, nên với $1/n < Z_0$, tính liên tục của $Z$ cho $Z_{\tau_n} = 1/n > 0 = Z_\tau$ và $\tau_n < \rho = \tau$; các thời điểm $\tau_n$ còn lại, chỉ có hữu hạn, đều bằng $0 < \tau$. Nếu $\tau = \infty$ thì $\tau_n \le \log n < \tau$. Đặt $\tau_\infty = \lim_n \tau_n \le \tau$. Trên $\{ \tau_\infty < \infty \}$, tính liên tục cho $Z_{\tau_\infty} = \lim_n Z_{\tau_n} = 0$, nên $\tau_\infty \ge \rho = \tau$. Vậy $\tau_n \uparrow \tau$ hầu chắc chắn.
:::

Chứng minh không dùng gì về $B$ ngoài việc mọi martingale đối với bộ lọc là liên tục và mọi biến cố của $\mathcal{F}_0$ có xác suất $0$ hoặc $1$. Với một bộ lọc lớn hơn, điều đó có thể không còn đúng, và sự biểu diễn cũng vậy.

::: example ex:mrep-larger (Một đồng xu bên cạnh quỹ đạo)
Cho $\xi$ là một đồng xu cân đối, $\mathbb{P}(\xi = 1) = \mathbb{P}(\xi = -1) = \frac12$, độc lập với $B$. Đặt $\mathcal{G}_t = \mathcal{F}_t$ với $t < 1$ và $\mathcal{G}_t = \sigma(\mathcal{F}_t \cup \sigma(\xi))$ với $t \ge 1$. Đồng xu được tiết lộ tại thời điểm $1$ (@fig:mrep-filtration). Khi đó $B$ vẫn là một chuyển động Brown đối với $(\mathcal{G}_t)$. Lấy $s \ge 1$ và $t > s$. Số gia $B_t - B_s$ độc lập với $\mathcal{F}_s$, theo lập luận sau @def:mrep-brownian-filtration. Thật vậy, với một tập Borel $A$, $C \in \mathcal{F}_s$ và $e = \pm 1$, ta có $\mathbb{P}(B_t - B_s \in A, C, \xi = e) = \mathbb{P}(\xi = e) \mathbb{P}(B_t - B_s \in A) \mathbb{P}(C)$, vì $\xi$ độc lập với $\mathcal{F}_\infty$ và $B_t - B_s$ độc lập với $\mathcal{F}_s$; các tập $C \cap \{\xi = e\}$ lập thành một π-hệ sinh ra $\mathcal{G}_s$, nên @thm:salg-pi-lambda cho tính độc lập.

Quá trình $N_t = \xi \mathbf{1}_{\{ t \ge 1 \}}$ là một martingale đối với $(\mathcal{G}_t)$: với $s < 1 \le t$, $\mathbb{E}[\xi \mid \mathcal{G}_s] = \mathbb{E}[\xi \mid \mathcal{F}_s] = \mathbb{E} \xi = 0 = N_s$. Các quỹ đạo của nó nhảy tại $1$. Vậy $\xi = N_2 \in L^2(\mathcal{G}_2)$ không có biểu diễn $\xi = c + \int_0^2 H \, dB$ nào với $H$ đo được lũy tiến đối với $(\mathcal{G}_t)$ và $\mathbb{E} \int_0^2 H^2 \, ds < \infty$. Nếu có, thì $c = \mathbb{E} \xi = 0$, và martingale liên tục $\int_0^t H \, dB$ sẽ bằng $\mathbb{E}[\xi \mid \mathcal{G}_t] = N_t$ với mọi $t$. Nó bằng $0$ với $t < 1$, nên bằng $0$ tại $t = 1$ do tính liên tục, trong khi $N_1 = \xi \ne 0$.

Chứng minh của @thm:mrep-ito hỏng ở Bước 3: $\xi$ đo được đối với $\mathcal{G}_2$ nhưng không đo được đối với $\sigma(\mathcal{F}^0_2 \cup \mathcal{N})$, mà @lem:mrep-dense chỉ với tới các biến đo được đối với σ-đại số này. Biến $Z = \xi$ trực giao với mọi hàm mũ của quỹ đạo, vì nó độc lập với $B$ và có trung bình $0$, vậy mà nó khác $0$.
:::

::: figure fig:mrep-filtration {fig=p6-mrep-filtration width=0.95 panels=2}
(a) Hai bộ lọc trên $[0, 2]$. Bộ lọc Brown $\mathcal{F}_t$ chỉ chứa quỹ đạo của $B$. Bộ lọc lớn hơn, $\mathcal{G}_t$, thêm đồng xu $\xi = \pm 1$ tại thời điểm $1$. (b) Hai quỹ đạo có thể có của martingale $N_t = \xi \mathbf{1}_{\{ t \ge 1 \}}$: bằng $0$ cho đến thời điểm $1$, rồi bằng $1$ hoặc $-1$.
:::

Trong @ex:mrep-larger, thông tin thêm vào lộ ra dưới dạng một bước nhảy. Một bộ lọc cũng có thể lớn hơn bộ lọc của $B$ mà không có bước nhảy nào để lộ điều đó. Mục 9.7 cho một ví dụ: với phương trình Tanaka, không có nghiệm nào thích nghi với bộ lọc đầy đủ hóa của $B$. Ở đó nghiệm $X$ là một chuyển động Brown với $dX = \operatorname{sgn}(X) \, dB$. Vậy mọi martingale $\int K \, dX$ của bộ lọc của $X$ cũng là $\int K \operatorname{sgn}(X) \, dB$. Sự biểu diễn bằng các tích phân theo $B$ vẫn đúng, vậy mà bộ lọc không phải là bộ lọc của $B$.

::: check chk:mrep-filtration
1. Trong @ex:mrep-larger, tìm $\mathbb{E}[\xi B_2 \mid \mathcal{G}_t]$ với $0 \le t \le 2$. Nó có liên tục không?
2. Viết ra một dãy báo trước cho thời điểm $\tau = \inf \{ t : \lvert B_t \rvert = 1 \}$, và giải thích vì sao chứng minh của @prop:mrep-predictable không áp dụng được cho bước nhảy đầu tiên của một quá trình Poisson trong bộ lọc riêng của nó.
:::
