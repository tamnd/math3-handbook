---
title: Một định lý giới hạn trung tâm cho martingale
source: content/C13-monte-carlo-methods/08-drift-minorization-coupling/07-drmc-martingale-clt.md
source_hash: "2cc593e5"
translator: agent
reviewed_by: ""
---

Mục này không dùng mục nào khác của tập sách. Nó chứng minh một định lý giới hạn trung tâm cho tổng của các hiệu martingale, bằng hàm đặc trưng. Mục 8.8 áp dụng định lý này cho martingale mà phương trình Poisson cho ta.

::: definition def:drmc-martingale-difference (Dãy hiệu martingale) {lean="none: Mathlib has MeasureTheory.Martingale, but no named difference sequence; no tie yet"}
Cho $(\mathcal{F}_k)_{k \ge 0}$ là một bộ lọc (@def:mart-filtration). Một dãy $(\xi_k)_{k \ge 1}$ các biến ngẫu nhiên khả tích là một **dãy hiệu martingale** cho $(\mathcal{F}_k)$ nếu mỗi $\xi_k$ là $\mathcal{F}_k$-đo được và $\mathbb{E}[\xi_k \mid \mathcal{F}_{k-1}] = 0$. Nếu thêm $\mathbb{E}\xi_k^2 < \infty$, thì các [[conditional-variance|phương sai có điều kiện]] là $v_k = \mathbb{E}[\xi_k^2 \mid \mathcal{F}_{k-1}]$.
:::

Đây là một [[martingale-difference-sequence|dãy hiệu martingale]]. Các tổng riêng $S_n = \xi_1 + \cdots + \xi_n$, với $S_0 = 0$, lập thành một martingale (@def:mart-martingale), và mọi martingale với $S_0 = 0$ đều sinh ra theo cách này. Với các hiệu bình phương khả tích, ta có $\mathbb{E}[\xi_j \xi_k] = \mathbb{E}[\xi_j \mathbb{E}[\xi_k \mid \mathcal{F}_{k-1}]] = 0$ với $j < k$, theo phần 4 của @thm:cexp-properties. Vậy $\mathbb{E}S_n^2 = \sum_{k \le n} \mathbb{E}v_k$, như với các số hạng độc lập.

::: theorem thm:drmc-martingale-clt (Định lý giới hạn trung tâm cho martingale) {lean="none: not in Mathlib; Mathlib has no martingale central limit theorem"}
Cho $(\xi_k)_{k \ge 1}$ là một dãy hiệu martingale cho $(\mathcal{F}_k)$ với $\mathbb{E}\xi_k^2 < \infty$ với mọi $k$. Cho $\sigma^2 \ge 0$, và giả sử

1. $\frac1n \sum_{k=1}^n v_k \to \sigma^2$ theo xác suất;
2. với mọi $\varepsilon > 0$, $\frac1n \sum_{k=1}^n \mathbb{E}\bigl[ \xi_k^2 \mathbf{1}_{\{|\xi_k| > \varepsilon\sqrt n\}} \bigm| \mathcal{F}_{k-1} \bigr] \to 0$ theo xác suất.

Khi đó $S_n/\sqrt n \Rightarrow \mathcal{N}(0, \sigma^2)$, trong đó $\mathcal{N}(0, 0)$ là khối lượng điểm tại $0$.
:::

Điều kiện 1 thay tổng các phương sai trong định lý Lindeberg-Feller (@thm:lind-lindeberg-feller) bằng một tổng các phương sai có điều kiện, và nó đòi một giới hạn là hằng số. Điều kiện 2 là một dạng có điều kiện của điều kiện Lindeberg. Điều kiện này đúng nếu kỳ vọng của các tổng này dần tới $0$, theo bất đẳng thức Markov. Đây là một dạng của **định lý giới hạn trung tâm cho martingale**. Durrett chứng minh một dạng hàm với $\sigma^2 > 0$ dưới điều kiện 1 và điều kiện Lindeberg cho các kỳ vọng, bằng phép nhúng Skorokhod [@durrett2019, Theorem 8.2.8]. Brown chứng minh một dạng với phép chuẩn hóa bởi $\mathbb{E}S_n^2$ [@brown1971b, Theorem 2], qua các hàm đặc trưng có điều kiện [@brown1971b, Theorem 1]. Chứng minh dưới đây cũng dùng hàm đặc trưng, ở một dạng ngắn hơn.

::: proof
*Kế hoạch.* (i) Cố định $n$ và dừng dãy trước khi tổng các phương sai có điều kiện vượt quá $c = \sigma^2 + 1$; việc này chỉ thay đổi $S_n$ trên một biến cố có xác suất nhỏ. (ii) Khi đó $W_k = \exp(itS_k/\sqrt n + \frac{t^2}{2n}\sum_{j \le k} v_j)$ bị chặn, và $\mathbb{E}W_n \to 1$ theo một cận Taylor. (iii) Vì $e^{itS_n/\sqrt n} = W_n e^{-t^2 V_n/2}$ với $V_n = \frac1n \sum_{k \le n} v_k \to \sigma^2$, nên $\mathbb{E}e^{itS_n/\sqrt n} \to e^{-t^2\sigma^2/2}$. (iv) Định lý liên tục Lévy và bổ đề Slutsky kết thúc chứng minh.

*Ký hiệu.* Cố định $n$ và đặt $X_k = \xi_k/\sqrt n$ với $1 \le k \le n$. Khi đó $\mathbb{E}[X_k \mid \mathcal{F}_{k-1}] = 0$, và $S'_k = X_1 + \cdots + X_k$ cho $S'_n = S_n/\sqrt n$. Các phương sai có điều kiện là $u_k = v_k/n$, và $V_k = u_1 + \cdots + u_k$. Tổng Lindeberg là $L_n(\varepsilon) = \sum_{k \le n} \mathbb{E}[X_k^2 \mathbf{1}_{\{|X_k| > \varepsilon\}} \mid \mathcal{F}_{k-1}]$, một biến ngẫu nhiên. Các điều kiện 1 và 2 nói rằng $V_n \to \sigma^2$ và $L_n(\varepsilon) \to 0$ theo xác suất, với mọi $\varepsilon > 0$. Ta dùng sự kiện sau hai lần: nếu $Y_n \to 0$ theo xác suất và $|Y_n| \le M$, thì $\mathbb{E}|Y_n| \le \eta + M \, \mathbb{P}(|Y_n| > \eta)$ với mọi $\eta > 0$, nên $\mathbb{E}|Y_n| \to 0$.

*Bước 1: dừng.* Đặt $c = \sigma^2 + 1$ và $\tilde X_k = X_k \mathbf{1}_{\{V_k \le c\}}$. Biến $V_k$ là $\mathcal{F}_{k-1}$-đo được, vì mỗi $u_j$ với $j \le k$ đều như vậy. Theo phần 4 của @thm:cexp-properties, $\mathbb{E}[\tilde X_k \mid \mathcal{F}_{k-1}] = 0$ và $\mathbb{E}[\tilde X_k^2 \mid \mathcal{F}_{k-1}] = u_k \mathbf{1}_{\{V_k \le c\}}$. Vì $V_k$ tăng theo $k$, các chỉ số với $V_k \le c$ lập thành một đoạn đầu, nên $\tilde V_n = \sum_{k \le n} u_k \mathbf{1}_{\{V_k \le c\}} \le c$. Đặt $\tilde S_n = \tilde X_1 + \cdots + \tilde X_n$. Trên biến cố $\{V_n \le c\}$, ta có $\tilde X_k = X_k$ với mọi $k \le n$, nên tại đó $\tilde S_n = S'_n$ và $\tilde V_n = V_n$. Biến cố này có xác suất dần tới $1$, vì $V_n \to \sigma^2 < c$ theo xác suất. Vậy $\tilde V_n \to \sigma^2$ theo xác suất, và $S'_n - \tilde S_n \to 0$ theo xác suất. Tổng Lindeberg của các $\tilde X_k$ không vượt quá $L_n(\varepsilon)$, và không vượt quá $\tilde V_n \le c$. Theo @thm:wconv-slutsky, chỉ cần chứng minh $\tilde S_n \Rightarrow \mathcal{N}(0, \sigma^2)$. Ta bỏ các dấu ngã và giả sử $V_n \le c$ và $L_n(\varepsilon) \le c$. Theo sự kiện ở trên, $\mathbb{E}L_n(\varepsilon) \to 0$.

*Bước 2: một dãy gần như martingale.* Cố định $t \in \mathbb{R}$. Đặt $W_0 = 1$ và $W_k = \exp(itS'_k + \frac{t^2}{2}V_k)$. Khi đó $|W_k| = e^{t^2 V_k/2} \le e^{t^2 c/2}$. Đặt $a_k = t^2 u_k/2$. Vì $W_{k-1}$ và $a_k$ là $\mathcal{F}_{k-1}$-đo được và bị chặn,
$$ \mathbb{E}[W_k - W_{k-1} \mid \mathcal{F}_{k-1}] = W_{k-1} \bigl( e^{a_k} \, \mathbb{E}[e^{itX_k} \mid \mathcal{F}_{k-1}] - 1 \bigr) . $$
Đặt $R_k = \mathbb{E}[e^{itX_k} - 1 - itX_k + \frac12 t^2 X_k^2 \mid \mathcal{F}_{k-1}]$. Vì $\mathbb{E}[X_k \mid \mathcal{F}_{k-1}] = 0$, nên $\mathbb{E}[e^{itX_k} \mid \mathcal{F}_{k-1}] = 1 - a_k + R_k$, và
$$ e^{a_k} (1 - a_k + R_k) - 1 = h(a_k) + e^{a_k} R_k , \qquad h(a) = e^a (1 - a) - 1 . $$
Ta có $h(0) = 0$ và $h'(a) = -a e^a$, nên $|h(a)| = \int_0^a s e^s \, ds \le \frac12 a^2 e^a$ với $a \ge 0$. Theo @prop:chf-taylor-bound với $n = 2$, $|e^{ix} - 1 - ix + x^2/2| \le \min(|x|^3/6, x^2)$. Tách tại $|X_k| = \varepsilon$:
$$ |R_k| \le \frac{|t|^3 \varepsilon}{6} u_k + t^2 \, \mathbb{E}\bigl[ X_k^2 \mathbf{1}_{\{|X_k| > \varepsilon\}} \bigm| \mathcal{F}_{k-1} \bigr] . $$
Vì $|W_{k-1}| e^{a_k} = e^{t^2 V_k/2} \le e^{t^2 c/2}$, phần 3 của @thm:cexp-properties cho
$$ |\mathbb{E}W_n - 1| \le \sum_{k=1}^n \bigl| \mathbb{E}[W_k - W_{k-1}] \bigr| \le e^{t^2 c/2} \sum_{k=1}^n \mathbb{E}\Bigl[ \frac{a_k^2}{2} + |R_k| \Bigr] . $$
Bây giờ $u_k \le \varepsilon^2 + \mathbb{E}[X_k^2 \mathbf{1}_{\{|X_k| > \varepsilon\}} \mid \mathcal{F}_{k-1}]$, nên $\mathbb{E}\max_k u_k \le \varepsilon^2 + \mathbb{E}L_n(\varepsilon)$. Với $\sum_k a_k^2 \le \frac{t^2}{2} \max_k u_k \cdot \frac{t^2 c}{2}$ và $\sum_k u_k \le c$,
$$ |\mathbb{E}W_n - 1| \le e^{t^2 c/2} \Bigl( \frac{t^4 c}{8} \bigl( \varepsilon^2 + \mathbb{E}L_n(\varepsilon) \bigr) + \frac{|t|^3 \varepsilon c}{6} + t^2 \, \mathbb{E}L_n(\varepsilon) \Bigr) . $$
Cho $n \to \infty$ rồi cho $\varepsilon \to 0$: ta được $\mathbb{E}W_n \to 1$.

*Bước 3: giới hạn.* Vì $e^{itS'_n} = W_n e^{-t^2 V_n/2}$,
$$ \mathbb{E}e^{itS'_n} - e^{-t^2\sigma^2/2} = e^{-t^2\sigma^2/2} (\mathbb{E}W_n - 1) + \mathbb{E}\bigl[ e^{itS'_n} \bigl( 1 - e^{t^2 (V_n - \sigma^2)/2} \bigr) \bigr] . $$
Số hạng thứ nhất dần tới $0$ theo Bước 2. Trong số hạng thứ hai, $Y_n = |1 - e^{t^2(V_n - \sigma^2)/2}|$ không vượt quá $1 + e^{t^2 c/2}$ và dần tới $0$ theo xác suất. Theo sự kiện ở trên, $\mathbb{E}Y_n \to 0$.

*Bước 4.* Hàm đặc trưng của $S'_n$ dần tới $e^{-t^2\sigma^2/2}$ với mọi $t$, là một hàm liên tục tại $0$ và là hàm đặc trưng của $\mathcal{N}(0, \sigma^2)$. Theo @thm:chf-levy-continuity, $S'_n \Rightarrow \mathcal{N}(0, \sigma^2)$.
:::

Không thể bỏ điều kiện 1. Nếu các phương sai có điều kiện ổn định tại một giới hạn ngẫu nhiên, thì tổng có thể hội tụ tới một hỗn hợp các phân phối chuẩn, với một phương sai ngẫu nhiên; @exr:drmc-random-variance dựng một martingale như vậy. Với các số hạng độc lập, điều kiện 1 đúng với $v_k = \mathbb{E}\xi_k^2$, và định lý cho một định lý giới hạn trung tâm cho các số hạng độc lập nhưng không cùng phân phối (@exr:drmc-independent-clt). McLeish chứng minh một dạng với $\sum X_{n,k}^2 \to 1$ theo xác suất ở vị trí của các phương sai có điều kiện [@mcleish1974, Theorem 2.3].

::: check chk:drmc-martingale-clt

1. Cho $\xi_k = \varepsilon_k \varepsilon_{k-1}$, trong đó các $\varepsilon_k$ độc lập cùng phân phối với $\mathbb{P}(\varepsilon_k = \pm 1) = \frac12$ và $\mathcal{F}_k = \sigma(\varepsilon_0, \ldots, \varepsilon_k)$. Dãy $(\xi_k)$ có phải là một dãy hiệu martingale không, và $v_k$ bằng bao nhiêu?
2. Vì sao phép dừng trong Bước 1 phải dùng $V_k$, mà không dùng $V_{k+1}$ hay $S_k$?
3. Kiểm tra $|h(a)| \le \frac12 a^2 e^a$ tại $a = 1$.
:::
