---
title: "Lời giải"
source: content/P4-stochastic-processes/13-donsker/solutions.md
source_hash: "693dab94"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dnsk-opening
1. Độ dốc là $\sqrt n \, \xi_k / \sigma$. Một độ dốc điển hình tăng theo $\sqrt n$.
2. Theo @thm:brown-walk-reflection, nó bằng $\mathbb{P}(S_4 \ge 2) + \mathbb{P}(S_4 > 2) = \frac{5}{16} + \frac{1}{16} = 0.375$. Số này lớn hơn giới hạn.
3. Theo luật mạnh, hầu chắc chắn nó tiến tới $+\infty$ khi $m > 0$ và tới $-\infty$ khi $m < 0$, giống như $m t \sqrt n$.
:::

::: answer chk:dnsk-space
1. Có: nó là giao của các tập đóng $\{x(t) \le 1\}$. Vậy $\limsup_n \mathbb{P}(X_n \in F) \le \mathbb{P}(X \in F)$ với tập $F$ này.
2. Có, theo phần 1 của @ex:dnsk-functionals.
3. Chẳng hạn $x(t) = \sin(2 \pi t)$. Nó có ba không điểm, và các quỹ đạo gần nó có cùng dấu với nó ở ngoài lân cận của các không điểm này.
:::

::: answer chk:dnsk-tightness
1. Với các cái lều, điều kiện thứ hai không đúng, vì $\omega_{x_n}(\delta) = 1$ khi $n \ge \frac1\delta$. Với các quỹ đạo hằng, điều kiện thứ nhất không đúng.
2. Không. Khi $n \ge 5$ và $n \delta \ge \pi$, khoảng $[0, 1]$ chứa một điểm cực đại và một điểm cực tiểu của $\sin(nt)$ cách nhau không quá $\delta$. Vậy $\omega_{X_n}(\delta) = 2 \lvert Z \rvert$, và $\mathbb{P}(2 \lvert Z \rvert \ge \varepsilon)$ không phụ thuộc vào $\delta$.
3. Có. Một tập compact $K$ các quỹ đạo thì bị chặn, nên $\max_t \lvert x(t) \rvert \le a$ trên $K$ với một $a$ nào đó.
:::

::: answer chk:dnsk-donsker
1. Bước cuối cùng. Khi thay một cận là $o(L^{-2})$ bằng cận $L^{-2}$, ta chỉ được $\frac{36}{\varepsilon^2}$ ở vế phải, và số này không tiến tới $0$.
2. Giới hạn là $B_1 - 2 B_{1/2} = (B_1 - B_{1/2}) - B_{1/2}$. Đây là một tổng của hai biến độc lập có phân phối $N(0, \frac12)$, nên phân phối là $N(0, 1)$.
3. Tới một chuyển động Brown, vì các bước $\xi_k - m$ có trung bình $0$ và phương sai $1$.
:::

::: answer chk:dnsk-uses
1. Giới hạn là $\mathbb{P}(\max_{t \le 1} \lvert B_t \rvert \ge 1)$. Phiếm hàm $\max_t \lvert x(t) \rvert$ liên tục. Phân phối của nó dưới $B$ không có nguyên tử tại $1$, vì $\max B$ và $\min B$ có mật độ.
2. Ta có $u_0 = 1$, $u_2 = \frac12$ và $u_4 = \frac38$. Các xác suất là $\frac38, \frac14, \frac38$.
3. Do tính đối xứng của luật arcsin, giới hạn là giá trị tại $\frac1{10}$, tức là $0.2048$.
:::

::: answer chk:dnsk-skorokhod
1. Ta có $(U, V) = (-1, 3)$ với xác suất $1$.
2. Ta có $\mathbb{E}[\tau] = \frac12$, đúng bằng phương sai. Với xác suất $\frac12$, các mức là $(0, 0)$ và $\tau = 0$. Nếu không, chúng là $(-1, 1)$, và thời gian thoát trung bình là $1$.
3. Luật mạnh cho các tổng $\tau_k$ cần điều kiện này. Nếu $\mathbb{E}[\tau] = \infty$, thì $\frac{\tau_k}{k} \to \infty$ hầu chắc chắn, và bước ngẫu nhiên không gần $B_k$.
:::

::: answer chk:dnsk-lil
1. Chúng là $1$ và $\infty$, vì $\psi(n) / \sqrt n \to \infty$.
2. Khẳng định nói về mọi $n$ lớn cùng một lúc. Sự hội tụ theo xác suất vẫn cho phép rằng, hầu chắc chắn, $\tau_n$ ở xa $n$ với vô hạn giá trị $n$.
3. Không. Nó là một khẳng định về phân phối của từng $\widetilde{W}_n$ riêng lẻ. Biến cố của định lý phụ thuộc vào mọi $n$ cùng nhau.
:::

## Bài tập

::: solution exr:dnsk-separable
Cho $x \in C[0, 1]$ và $\varepsilon > 0$. Chọn $n$ với $\omega_x(\frac1n) \le \varepsilon$ và các số hữu tỉ $q_k$ với $\lvert q_k - x(\frac kn) \rvert \le \varepsilon$. Gọi $p$ là đường gấp khúc với $p(\frac kn) = q_k$. Với $t \in [\frac{k-1}{n}, \frac kn]$, cả $q_{k-1}$ và $q_k$ đều sai khác $x(t)$ không quá $2 \varepsilon$, và $p(t)$ nằm giữa chúng. Vậy $\lVert p - x \rVert_\infty \le 2 \varepsilon$. Có đếm được đường gấp khúc như vậy.
:::

::: solution exr:dnsk-continuous
1. Tại mỗi quỹ đạo, theo @ex:dnsk-functionals. Vậy $B$ là một quỹ đạo như thế.
2. Nó liên tục tại $x$ khi và chỉ khi $\max x \ne 1$. Nếu $\max x = 1$, thì $x - \frac1n$ cho $0$ và $x$ cho $1$. Vì $\max B$ có phân phối của $\lvert B_1 \rvert$, ta có $\mathbb{P}(\max B = 1) = 0$.
3. Giả sử $x$ không triệt tiêu trong $[\frac12, 1]$, hoặc nhận một giá trị dương và một giá trị âm ở đó. Khi đó mọi quỹ đạo gần $x$ cũng như vậy, và $h$ liên tục tại $x$. Trong trường hợp còn lại, $x$ có một không điểm và chỉ có một dấu, và một trong hai quỹ đạo $x \pm \frac1n$ không triệt tiêu ở đó. Trường hợp này đòi hỏi $\min x = 0$ hoặc $\max x = 0$ trên $[\frac12, 1]$. Với $B$, điều này có xác suất $0$, như trong chứng minh của @prop:dnsk-arcsine.
:::

::: solution exr:dnsk-minimum
Trung bình là $0$ và phương sai là $\frac{(2 \sqrt 3)^2}{12} = 1$. Bây giờ $-S$ là một bước ngẫu nhiên cùng loại, và $\min S_k = -\max(-S_k)$. Theo @prop:dnsk-maximum, các giới hạn là $2 \Phi(1) - 1 = 0.6827$ và $2 (1 - \Phi(2)) = 0.0455$.
:::

::: solution exr:dnsk-converse
1. Ta có $X_n(0) \Rightarrow X(0)$ trên $\mathbb{R}$, nên các giá trị ban đầu là chặt. Với $\delta$ cố định, ánh xạ $x \mapsto \omega_x(\delta)$ liên tục, nên $\omega_{X_n}(\delta) \Rightarrow \omega_X(\delta)$, và
$$ \limsup_{n \to \infty} \mathbb{P}(\omega_{X_n}(\delta) \ge \varepsilon) \le \mathbb{P}(\omega_X(\delta) \ge \varepsilon) . $$
Vế phải tiến tới $0$ khi $\delta \to 0$, vì $X$ có các quỹ đạo liên tục. Dùng @thm:dnsk-tightness.
2. Với các thời điểm cố định, $\mathbb{P}(X_n(t_i) \ne 0 \text{ với một } i \le m) \le \frac{2m}{n} \to 0$, nên các phân phối hữu hạn chiều hội tụ tới các phân phối hữu hạn chiều của quỹ đạo $0$. Khi $n \ge 2$, một trong các thời điểm $T \pm \frac1n$ thuộc $[0, 1]$, và tại đó $X_n$ bằng $0$, trong khi $X_n(T) = 1$. Vậy $\omega_{X_n}(\delta) = 1$ khi $n \ge \max(2, \frac1\delta)$, và dãy này không chặt.
:::

::: solution exr:dnsk-half
1. Biến cố này là $\{\widetilde{W}_{2n}(\frac12) > 0, \, \widetilde{W}_{2n}(1) > 0\}$. Phân phối giới hạn có mật độ, nên xác suất tiến tới $\mathbb{P}(X > 0, \, X + Y > 0)$, trong đó $X = B_{1/2}$ và $Y = B_1 - B_{1/2}$ độc lập và có phân phối $N(0, \frac12)$. Phân phối của $(X, Y)$ bất biến dưới các phép quay. Hai điều kiện mô tả một hình quạt có góc $135$ độ, nên xác suất là $\frac{135}{360} = \frac38$.
2. Vế trái là $\frac1n \sum_{k=1}^n \widetilde{W}_n(\frac kn)^2$. Với $\eta_n = \max_{k \le n} \lvert \xi_k \rvert / (\sigma \sqrt n)$, nó sai khác $\int_0^1 \widetilde{W}_n(t)^2 \, dt$ không quá $2 \eta_n \max_t \lvert \widetilde{W}_n(t) \rvert$. Đại lượng này tiến tới $0$ theo xác suất, vì $\eta_n$ cũng vậy và cực đại hội tụ theo phân phối. Phiếm hàm $\int_0^1 x(t)^2 \, dt$ liên tục, nên @cor:dnsk-functionals và bổ đề Slutsky cho khẳng định. Trung bình của giới hạn là $\int_0^1 t \, dt = \frac12$.
:::

::: solution exr:dnsk-etemadi
1. Gọi $A_k$ là biến cố rằng $k$ là chỉ số đầu tiên với $\lvert S_k \rvert \ge 3 \lambda$. Trên $A_k \cap \{\lvert S_n \rvert < \lambda\}$ ta có $\lvert S_n - S_k \rvert > 2 \lambda$, và biến cố này độc lập với $A_k$. Vậy
$$ \begin{aligned} \mathbb{P}\big(\max_{k \le n} \lvert S_k \rvert \ge 3 \lambda\big) &\le \mathbb{P}(\lvert S_n \rvert \ge \lambda) + \sum_{k=1}^n \mathbb{P}(A_k) \, \mathbb{P}(\lvert S_n - S_k \rvert > 2 \lambda) \\ &\le \mathbb{P}(\lvert S_n \rvert \ge \lambda) + \max_{k \le n} \mathbb{P}(\lvert S_n - S_k \rvert > 2 \lambda) . \end{aligned} $$
Nếu $\lvert S_n - S_k \rvert > 2 \lambda$, thì $\lvert S_n \rvert \ge \lambda$ hoặc $\lvert S_k \rvert \ge \lambda$. Vậy số hạng cuối không vượt quá $2 \max_k \mathbb{P}(\lvert S_k \rvert \ge \lambda)$.
2. Đặt $\lambda = \frac13 L \sqrt n$. Theo định lý giới hạn trung tâm, có một $k_0$, phụ thuộc vào $L$, sao cho $\mathbb{P}(\lvert S_k \rvert \ge \frac L3 \sqrt k) \le \mathbb{P}(\lvert Z \rvert \ge \frac L3) + L^{-3}$ khi $k \ge k_0$. Với $k_0 \le k \le n$, cận này cũng đúng cho $\mathbb{P}(\lvert S_k \rvert \ge \lambda)$. Với $k < k_0$, bất đẳng thức Chebyshev cho $\frac{9 k_0}{L^2 n}$, và số này tiến tới $0$ khi $n \to \infty$. Vậy giới hạn trên của $\mathbb{P}(\max_k \lvert S_k \rvert \ge L \sqrt n)$ không vượt quá $3 \, \mathbb{P}(\lvert Z \rvert \ge \frac L3) + 3 L^{-3}$. Nhân với $L^2$ rồi cho $L \to \infty$.
:::

::: solution exr:dnsk-joint
Ánh xạ $x \mapsto (\max x, x(1))$ từ $C[0, 1]$ vào $\mathbb{R}^2$ liên tục. Vậy $(M_n, S_n) / \sqrt n \Rightarrow (\max_{t \le 1} B_t, B_1)$. Giới hạn có mật độ theo @cor:ctm-maximum, nên biên của tập $\{m \ge 1, \, x \le 0\}$ có xác suất $0$. Phần 1 của hệ quả này với $a = 1$ và $x = 0$ cho giới hạn $\mathbb{P}(B_1 \ge 2) = 0.0228$.
:::

::: solution exr:dnsk-uniform-embedding
1. Ở đây $c = \int_0^1 \frac v2 \, dv = \frac14$. Mật độ là $4 (v - u) \cdot \frac12 \cdot \frac12 = v - u$ trên $[-1, 0] \times [0, 1]$. Tích phân của nó là $\int_0^1 v \, dv + \int_0^1 r \, dr = 1$.
2. Mật độ của $V$ là $v + \frac12$. Vậy $\mathbb{P}(V > \frac12) = \frac14 + \frac38 = \frac58$. Quỹ đạo đạt tới một mức xa ít thường xuyên hơn một mức gần, nên các mức xa phải được đưa ra thường xuyên hơn.
3. Ta có $(U, V) \subseteq (-1, 1)$, nên quỹ đạo rời khoảng này không muộn hơn khi nó rời $(-1, 1)$. Giá trị $\mathbb{E}[\tau]$ là phương sai $\frac13$.
:::

::: solution exr:dnsk-last-zero
1. Ta có $S_j \ge 0$ với mọi $j \le 2m$ khi và chỉ khi tất cả $2m$ đoạn đều nằm phía trên trục. Theo @eq:dnsk-discrete-arcsine với $k = n = m$, điều này có xác suất $u_{2m} u_0 = u_{2m}$. Tất cả các giá trị $S_1, \ldots, S_{2m}$ đều dương khi và chỉ khi $S_1 = 1$ và bước ngẫu nhiên sau bước đầu tiên không xuống dưới điểm xuất phát của nó trong $2m - 1$ bước. Sau $2m - 1$ bước, độ lệch của nó so với điểm xuất phát là số lẻ. Vậy nếu không âm thì độ lệch này ít nhất bằng $1$, và bước thứ $2m$ không thể làm cho nó âm. Do đó xác suất là $\frac12 u_{2m}$. Do tính đối xứng, xác suất để không giá trị nào trong số này triệt tiêu là $u_{2m}$.
2. Không điểm cuối cùng ở thời điểm $2k$ nếu $S_{2k} = 0$ và bước ngẫu nhiên không triệt tiêu trong $2n - 2k$ bước sau thời điểm $2k$. Hai biến cố này độc lập.
:::

::: solution exr:dnsk-bounded-steps
1. Lấy $\delta = \frac1r$ với một số nguyên dương $r$. Như vậy là đủ, vì $\omega_x(\delta)$ tăng theo $\delta$. Dùng @eq:dnsk-block-bound với $r$ khối có độ dài $\frac1r$:
$$ \mathbb{P}(\omega_{X_n}(\delta) \ge \varepsilon) \le \frac1\delta \sup_s \mathbb{P}\big(\max_{s \le t \le s + \delta} \lvert X_n(t) - X_n(s) \rvert \ge \tfrac\varepsilon3\big) . $$
Vậy các phân phối có môđun nhỏ đều, và @thm:dnsk-tightness áp dụng được.
2. *Tính chặt.* Cho $n \ge \frac1\delta$ và $i = \lfloor ns \rfloor$. Khối $[s, s + \delta]$ nằm trong khoảng thời gian của $m = \lceil n \delta \rceil + 1 \le 3 n \delta$ bước sau $i$. Vậy cực đại trên khối không vượt quá $\frac{2}{\sqrt n} \max_{j \le m} \lvert S_{i+j} - S_i \rvert$. Chứng minh phần 1 của @lem:dnsk-maximal chỉ dùng tính độc lập và các phương sai. Vì $\mathbb{E}[\xi_k^4] \le c^2$, ta có $\mathbb{E}[(S_{i+m} - S_i)^4] \le c^2 m + 3 m^2$. Với $\lambda = \frac14 \varepsilon \sqrt n$ và $96 \delta \le \varepsilon^2$, ta có $\lambda^2 \ge 2m$, nên xác suất trong phần 1 không vượt quá
$$ 2 \, \mathbb{P}(\lvert S_{i+m} - S_i \rvert \ge \lambda) \le \frac{2 \cdot 256 \, (3 c^2 n \delta + 27 n^2 \delta^2)}{\varepsilon^4 n^2} $$
với mọi $s$. Giới hạn trên của nó theo $n$ là một hằng số nhân với $\delta^2 / \varepsilon^4$, và đại lượng này nhỏ so với $\delta$.

   *Hữu hạn thời điểm.* Trong chứng minh của @lem:dnsk-fdd, thay định lý giới hạn trung tâm bằng định lý Lindeberg-Feller (@thm:lind-lindeberg-feller). Điều kiện của định lý này đúng, vì các bước bị chặn và phương sai của một khối tiến tới vô cùng. Bước lớn nhất chia cho $\sqrt n$ không vượt quá $c / \sqrt n$. Bây giờ dùng @prop:dnsk-fdd-tight.
:::

::: solution exr:dnsk-exponential-ks
1. Mật độ của $(T_1, \ldots, T_{n+1})$ là $e^{-t_{n+1}}$ với $0 < t_1 < \cdots < t_{n+1}$. Với $T_{n+1} = s$ cho trước, nó là hằng số theo các biến còn lại. Vậy khi biết $T_{n+1} = s$, vectơ $(T_1, \ldots, T_n) / s$ có phân phối đều trên $0 < u_1 < \cdots < u_n < 1$, và đó là phân phối của các thống kê thứ tự. Phân phối này không phụ thuộc vào $s$.
2. Ta có $D_n = \max_i \max\big(\frac in - U_{(i)}, \, U_{(i)} - \frac{i-1}{n}\big)$. Ngoài ra $0 \le \frac in - \frac{i}{n+1} = \frac{i}{n(n+1)} \le \frac{1}{n+1}$, và $0 \le \frac{i}{n+1} - \frac{i-1}{n} = \frac{n+1-i}{n(n+1)} \le \frac{1}{n+1}$. Vậy mỗi cực đại bên trong sai khác $\lvert U_{(i)} - \frac{i}{n+1} \rvert$ không quá $\frac{1}{n+1}$.
3. Đặt $S_i = T_i - i$. Đây là một bước ngẫu nhiên với các bước $E_i - 1$. Gọi $\widetilde{W}_{n+1}$ là đường gấp khúc của nó. Khi đó
$$ \sqrt{n+1} \, \Big(\frac{T_i}{T_{n+1}} - \frac{i}{n+1}\Big) = \frac{n+1}{T_{n+1}} \Big( \widetilde{W}_{n+1}\big(\tfrac{i}{n+1}\big) - \tfrac{i}{n+1} \widetilde{W}_{n+1}(1) \Big) . $$
Phiếm hàm $x \mapsto \max_t \lvert x(t) - t x(1) \rvert$ liên tục, và với một đường gấp khúc, cực đại đạt tại một đỉnh. Thừa số tiến tới $1$ hầu chắc chắn. Theo @thm:dnsk-donsker và bổ đề Slutsky, cực đại theo $i$ của các giá trị tuyệt đối tiến tới $\max_t \lvert B_t - t B_1 \rvert$ theo phân phối. Theo phần 2, điều này cũng đúng với $\sqrt n \, D_n$.
:::

::: solution exr:dnsk-embedding-rate
1. Cho các mức $u < 0 < v$ cố định. Quá trình $B_t^4 - 6 t B_t^2 + 3 t^2$ là một martingale (@exr:ctm-second-moment). Dừng nó tại $\rho = \tau \wedge T$. Với $a = \mathbb{E}[\rho^2]$ và $b = \mathbb{E}[B_\rho^4]$, ta được $3a \le b + 3a = 6 \, \mathbb{E}[\rho B_\rho^2] \le 6 \sqrt{ab}$, nên $a \le 4b$. Cho $T \to \infty$: $a$ tăng tới $\mathbb{E}[\tau^2]$, và $b \to \mathbb{E}[B_\tau^4]$ vì $B_\rho$ bị chặn. Với $u = v = 0$, cả hai vế đều bằng $0$. Lấy trung bình theo các mức, ta được khẳng định.
2. Đặt $D = 4 \, \mathbb{E}[\xi_1^4]$, khi đó $\operatorname{Var}(\tau_n) \le nD$ và $\mathbb{E}[\tau_n] = n$. Chọn $K$ với $\frac{D}{K^2} \le \frac\eta2$. Khi đó $\lvert \tau_n - n \rvert \le K \sqrt n$, trừ trên một biến cố có xác suất không quá $\frac\eta2$. Trong trường hợp này, $\lvert B_{\tau_n} - B_n \rvert$ không vượt quá cực đại của $\lvert B_r - B_n \rvert$ trên các thời điểm $r \ge 0$ với $\lvert r - n \rvert \le K \sqrt n$. Theo cả chiều tiến và chiều lùi từ $n$, các số gia tạo thành các chuyển động Brown. Vậy cực đại vượt quá $C n^{1/4}$ với xác suất không quá $8 \, \mathbb{P}(B_1 \ge C / \sqrt K)$, và xác suất này không vượt quá $\frac\eta2$ khi $C$ lớn.
:::

::: solution exr:dnsk-limit-points
Đặt $a_n = S_n / (\sigma \psi(n))$. Theo @thm:dnsk-hartman-wintner, hầu chắc chắn mọi điểm giới hạn đều nằm trong $[-1, 1]$, và $\pm 1$ là các điểm giới hạn. Với $\varepsilon > 0$, ta có $\sum_n \mathbb{P}(\lvert \xi_n \rvert > \varepsilon \sqrt n) \le \mathbb{E}[\xi_1^2] / \varepsilon^2 < \infty$. Vậy hầu chắc chắn $\xi_n / \sqrt n \to 0$ theo bổ đề Borel-Cantelli. Do đó
$$ \lvert a_{n+1} - a_n \rvert \le \frac{\lvert \xi_{n+1} \rvert}{\sigma \psi(n+1)} + \lvert a_n \rvert \Big(1 - \frac{\psi(n)}{\psi(n+1)}\Big) \to 0 . $$
Cho $-1 < c < 1$. Dãy này nằm dưới $c$ vô hạn lần và nằm trên $c$ vô hạn lần. Vậy nó đi qua $c$ vô hạn lần, với các bước tiến tới $0$. Do đó $c$ là một điểm giới hạn.
:::

::: solution exr:dnsk-donsker-paper
Đây là một bài tập đọc tài liệu. Hãy tìm lớp các phiếm hàm, các mômen mà ông giả thiết, và con đường đi từ hữu hạn thời điểm đến toàn bộ quỹ đạo. Trong chứng minh của ta, định lý giới hạn trung tâm tại hữu hạn thời điểm và cận cho cực đại của một khối là tách biệt. Hãy thử tìm vị trí của mỗi phần này trong bài báo.
:::

::: solution exr:dnsk-strassen
1. Đặt $a_k = \lvert S_k - B_k \rvert$. Theo @eq:dnsk-strong-approximation, $a_k / \psi(k) \to 0$ hầu chắc chắn. Hàm $\psi$ tăng tới $\infty$. Với $3 \le k_0 < n$,
$$ \frac{1}{\psi(n)} \max_{k \le n} a_k \le \frac{1}{\psi(n)} \max_{k \le k_0} a_k + \sup_{k > k_0} \frac{a_k}{\psi(k)} . $$
Cho $n \to \infty$ rồi cho $k_0 \to \infty$.
2. Đây là một bài tập đọc tài liệu. Phần 1 cho thấy rằng chỉ cần trả lời câu hỏi cho chuyển động Brown. Câu trả lời thường được trích dẫn là tập các quỹ đạo liên tục tuyệt đối $x$ với $x(0) = 0$ và $\int_0^1 x'(t)^2 \, dt \le 1$. Để kiểm tra, hãy nhìn vào thời điểm $1$. Theo bất đẳng thức Cauchy-Schwarz, các quỹ đạo này có $\lvert x(1) \rvert \le 1$, và các quỹ đạo $x(t) = ct$ với $\lvert c \rvert \le 1$ đạt tới mỗi giá trị của $[-1, 1]$.
:::

::: solution exr:dnsk-distance
Phép thử Go dùng phân phối chính xác của cực đại (@thm:brown-walk-reflection) cho các bước $\pm 1$, và dùng $20000$ lần chạy với hạt giống $4$ cho các bước $E - 1$.

| | $n = 10$ | $n = 100$ | $n = 1000$ |
| --- | --- | --- | --- |
| các bước $\pm 1$ | 0.2461 | 0.0796 | 0.0252 |
| các bước $E - 1$ | 0.247 | 0.081 | 0.024 |

Khoảng cách này gần bằng $0.8 / \sqrt n$. Nó đạt được tại $a = 0$ hoặc gần đó. Cực đại của bước ngẫu nhiên bằng $0$ với một xác suất dương, còn phân phối giới hạn thì không có nguyên tử. Với các bước $\pm 1$, xác suất này là $\mathbb{P}(S_n = 0) + \mathbb{P}(S_n = 1)$, và theo công thức Stirling nó tiệm cận $\sqrt{2 / (\pi n)}$.
:::

::: solution exr:dnsk-lean
Mathlib chứng minh hai chiều dưới các tên `isCompact_closure_of_isTightMeasureSet` và `isTightMeasureSet_of_isCompact_closure`. Chiều thứ hai cần một không gian mêtric đầy đủ khả li. Lean tìm thấy các tính chất này của $C[0, 1]$ từ các tệp được nhập.

```lean
import Mathlib.MeasureTheory.Measure.Prokhorov
import Mathlib.MeasureTheory.Constructions.BorelSpace.ContinuousMap
import Mathlib.Topology.ContinuousMap.Compact
open MeasureTheory

example [MeasurableSpace C(unitInterval, ℝ)] [BorelSpace C(unitInterval, ℝ)]
    (S : Set (ProbabilityMeasure C(unitInterval, ℝ))) :
    IsTightMeasureSet {((μ : ProbabilityMeasure C(unitInterval, ℝ)) :
      Measure C(unitInterval, ℝ)) | μ ∈ S} ↔ IsCompact (closure S) :=
  ⟨isCompact_closure_of_isTightMeasureSet, isTightMeasureSet_of_isCompact_closure⟩
```
:::

::: solution exr:dnsk-change-point
1. Nếu ta trừ trung bình khỏi mỗi $x_i$, thì $S_k - \frac kn S_n$ không thay đổi. Vậy ta có thể cho trung bình bằng $0$. Khi thay $\hat\sigma$ bằng $\sigma$ đúng, thống kê là $h(\widetilde{W}_n)$ với phiếm hàm liên tục $h(x) = \max_t \lvert x(t) - t x(1) \rvert$, vì cực đại của một đường gấp khúc đạt tại một đỉnh. Khi đó @cor:dnsk-functionals cho giới hạn. Theo luật mạnh, $\hat\sigma \to \sigma$ hầu chắc chắn, và bổ đề Slutsky cho khẳng định.
2. Khoảng thời gian trung bình là $213.4$ ngày và độ lệch chuẩn là $312.7$ ngày. Thống kê là $R_{190} = 2.836$ tại $k = 124$. Khoảng này kết thúc ở thảm họa ngày $10$ tháng Ba năm $1890$, ngày của thời điểm thay đổi trong @ex:ppp-coal. Phân phối giới hạn là phân phối của @exr:dnsk-exponential-ks, với hàm phân phối $K(a) = 1 - 2 \sum_{k \ge 1} (-1)^{k-1} e^{-2 k^2 a^2}$. Nó cho giá trị p là $2.1 \cdot 10^{-7}$. Vậy các khoảng thời gian không có cùng một phân phối. Chúng trở nên dài hơn sau năm $1890$.
:::
