---
title: Tính Markov và luật Blumenthal
source: content/P4-stochastic-processes/11-brownian-paths/02-bpth-blumenthal.md
source_hash: "cd6842c9"
translator: agent
reviewed_by: ""
---

Theo @thm:brown-invariance, chuyển động sau một thời điểm $s$ là một chuyển động Brown mới, độc lập với quỹ đạo tính đến $s$. Bây giờ ta cho phép nhìn vào khoảnh khắc đầu tiên sau $s$.

::: definition def:bpth-right-filtration (Giới hạn phải của bộ lọc)
Với một chuyển động Brown $B$, đặt $\mathcal{F}_t = \sigma(B_u : u \le t)$ và
$$ \mathcal{F}_{t+} = \bigcap_{s > t} \mathcal{F}_s , \qquad t \ge 0 . $$
:::

::: lean def:bpth-right-filtration
:::

σ-đại số $\mathcal{F}_{0+}$ chính là σ-đại số mầm của P3. Một biến cố thuộc $\mathcal{F}_{t+}$ nếu với mọi $\varepsilon > 0$, quỹ đạo tính đến $t + \varepsilon$ quyết định được nó.

::: example ex:bpth-instant (Một biến cố cần đến khoảnh khắc tiếp theo)
Cho $A$ là biến cố $B$ nhận một giá trị lớn hơn $B_t$ trong mỗi khoảng $(t, t + \varepsilon)$. Với các quỹ đạo liên tục, $A = \bigcap_{n \ge m} A_n$ với mọi $m$, trong đó $A_n$ nói rằng $B_q > B_t$ với một số hữu tỉ $q \in (t, t + \frac1n)$ nào đó. Các $A_n$ giảm dần và $A_n \in \mathcal{F}_{t + 1/n}$, nên $A \in \mathcal{F}_{t+}$. Nhưng trên không gian các quỹ đạo liên tục, $A$ không thuộc $\mathcal{F}_t$: một biến cố của $\mathcal{F}_t$ không thể tách hai quỹ đạo trùng nhau cho đến thời điểm $t$.
:::

Mệnh đề tiếp theo nói rằng việc nhìn vào khoảnh khắc đầu tiên không giúp dự đoán những gì xảy ra sau đó.

::: proposition prop:bpth-markov (Tính Markov với giới hạn phải) {lean="none: thư viện này có phân phối của quỹ đạo dịch chuyển, nhưng chưa có tính độc lập với quá khứ"}
Cho $B$ là một chuyển động Brown và $s \ge 0$. Khi đó $W_t = B_{s+t} - B_s$, $t \ge 0$, là một chuyển động Brown, và nó độc lập với $\mathcal{F}_{s+}$.
:::

::: proof
Theo @thm:brown-invariance, $W$ là một chuyển động Brown. Để chứng minh tính độc lập, cho $A \in \mathcal{F}_{s+}$, cho $t_1, \ldots, t_m \ge 0$, và cho $f \colon \mathbb{R}^m \to \mathbb{R}$ là một hàm liên tục bị chặn. Đặt $s_n = s + \frac1n$ và $W^n_t = B_{s_n + t} - B_{s_n}$. Quá trình $W^n$ là một chuyển động Brown độc lập với $\mathcal{F}_{s_n}$, và $A \in \mathcal{F}_{s_n}$. Vậy
$$ \mathbb{E}\big[\mathbf{1}_A \, f(W^n_{t_1}, \ldots, W^n_{t_m})\big] = \mathbb{P}(A) \, \mathbb{E}\big[f(W^n_{t_1}, \ldots, W^n_{t_m})\big] = \mathbb{P}(A) \, \mathbb{E}\big[f(W_{t_1}, \ldots, W_{t_m})\big] , $$
vì $W^n$ và $W$ có cùng phân phối. Hầu chắc chắn quỹ đạo liên tục, nên $W^n_{t_i} \to W_{t_i}$ với mỗi $i$. Theo định lý hội tụ bị trội,
$$ \mathbb{E}\big[\mathbf{1}_A \, f(W_{t_1}, \ldots, W_{t_m})\big] = \mathbb{P}(A) \, \mathbb{E}\big[f(W_{t_1}, \ldots, W_{t_m})\big] . $$ {#eq:bpth-markov-test}

Cho $F \subseteq \mathbb{R}^m$ là một tập đóng khác rỗng, và đặt $f_k(x) = \max(0, 1 - k \operatorname{dist}(x, F))$. Các hàm này liên tục bị chặn, và chúng giảm về $\mathbf{1}_F$. Vậy @eq:bpth-markov-test đúng khi thay $f$ bởi $\mathbf{1}_F$, cũng theo định lý hội tụ bị trội. Các biến cố $\{(W_{t_1}, \ldots, W_{t_m}) \in F\}$, với mọi họ hữu hạn thời điểm và mọi tập đóng $F$, tạo thành một π-hệ, và chúng sinh ra $\sigma(W_t : t \ge 0)$. Theo @thm:indep-pi-system, $\mathcal{F}_{s+}$ và $\sigma(W_t : t \ge 0)$ độc lập.
:::

Chứng minh dùng tính liên tục phải của các quỹ đạo ở một bước: các số gia sau $s_n$ tiến tới các số gia sau $s$. Tại $s = 0$, tương lai là toàn bộ quỹ đạo, và quá khứ tính đến $0+$ là một phần của nó. Vậy $\mathcal{F}_{0+}$ độc lập với chính nó. Đây là **luật 0-1 Blumenthal** [@blumenthal1957], mà P3 phát biểu không chứng minh (@prop:brown-blumenthal).

::: theorem thm:bpth-blumenthal (Luật 0-1 Blumenthal) {lean="none: chứng minh cần tính Markov của chuyển động Brown đối với bộ lọc liên tục phải, mà Lean mới chỉ có cho bộ lọc tự nhiên"}
Cho $B$ là một chuyển động Brown. Mỗi biến cố trong $\mathcal{F}_{0+}$ có xác suất $0$ hoặc $1$. Mỗi biến ngẫu nhiên nhận giá trị trong $[-\infty, \infty]$ và đo được đối với $\mathcal{F}_{0+}$ thì hầu chắc chắn là hằng số.
:::

::: proof
Đặt $W_t = B_t - B_0$ và $\mathcal{G} = \sigma(W_t : t \ge 0)$. Lớp các biến cố $A$ sao cho có một $A' \in \mathcal{G}$ với $\mathbb{P}(A \mathbin{\triangle} A') = 0$ là một σ-đại số. Nó chứa mỗi biến cố $\{B_t \in F\}$ với $F$ là tập Borel, vì $B_0 = 0$ hầu chắc chắn. Vậy nó chứa $\sigma(B_t : t \ge 0)$, và nói riêng chứa $\mathcal{F}_{0+}$.

Cho $A \in \mathcal{F}_{0+}$, và cho $A' \in \mathcal{G}$ như trên. Theo @prop:bpth-markov với $s = 0$, hai biến cố $A$ và $A'$ độc lập. Vậy
$$ \mathbb{P}(A) = \mathbb{P}(A \cap A') = \mathbb{P}(A) \, \mathbb{P}(A') = \mathbb{P}(A)^2 , $$
và $\mathbb{P}(A)$ bằng $0$ hoặc $1$. Nếu $X$ đo được đối với $\mathcal{F}_{0+}$ thì $\mathbb{P}(X \le x)$ bằng $0$ hoặc $1$ với mỗi $x \in [-\infty, \infty]$. Đại lượng này tăng theo $x$ và bằng $1$ tại $x = \infty$, nên với $c = \inf\{x : \mathbb{P}(X \le x) = 1\}$ ta có $X = c$ hầu chắc chắn.
:::

Để chứng tỏ một biến cố của $\mathcal{F}_{0+}$ xảy ra hầu chắc chắn, chỉ cần chứng tỏ rằng xác suất của nó dương.

::: corollary cor:bpth-zeros-near-zero (Không điểm gần thời điểm 0) {lean="none: chứng minh dựa vào luật 0-1 Blumenthal, mà Lean chưa có"}
Hầu chắc chắn, với mọi $\varepsilon > 0$, quỹ đạo nhận một giá trị dương, một giá trị âm và giá trị $0$ trong $(0, \varepsilon)$. Do đó nó có vô hạn không điểm trong mỗi khoảng $(0, \varepsilon)$.
:::

::: proof
Cho $A_n$ là biến cố $B_q > 0$ với một số hữu tỉ $q \in (0, \frac1n)$ nào đó. Các $A_n$ giảm dần và $A_n \in \mathcal{F}_{1/n}$, nên $A = \bigcap_n A_n \in \mathcal{F}_{0+}$. Nếu $q \in (0, \frac1n)$ là số hữu tỉ thì $\mathbb{P}(A_n) \ge \mathbb{P}(B_q > 0) = \frac12$. Vậy $\mathbb{P}(A) = \lim_n \mathbb{P}(A_n) \ge \frac12$, và @thm:bpth-blumenthal cho $\mathbb{P}(A) = 1$. Chuyển động Brown $-B$ cho cùng kết quả với các giá trị âm. Trên giao của hai biến cố này và biến cố các quỹ đạo liên tục, mỗi khoảng $(0, \varepsilon)$ chứa cả thời điểm có giá trị dương lẫn thời điểm có giá trị âm. Giữa chúng có một không điểm.
:::

@fig:bpth-blumenthal minh họa điều này cho các quỹ đạo mô phỏng. Trên một trục thời gian theo thang lôgarit, nhờ phép co giãn, thương $B_t / \sqrt t$ trông giống nhau ở mọi chỗ, và nó đi qua $0$ hết lần này đến lần khác trên đường về $t = 0$.

::: figure fig:bpth-blumenthal {fig=p4-bpth-blumenthal width=1.0 panels=2}
Ba quỹ đạo mô phỏng, từ các hạt giống numpy $1$ đến $3$, lấy mẫu tại các thời điểm $2^{-k/16}$ với $k = 0, \ldots, 960$. (a) Các quỹ đạo trên $[0, 1]$. (b) Thương $B_t / \sqrt t$ theo $\log_2 t$. Các vạch ở dưới cùng chỉ các lần đổi dấu giữa hai thời điểm lấy mẫu kề nhau. Giữa $t = 2^{-60}$ và $t = 1$, ba quỹ đạo có lần lượt $46$, $98$ và $46$ lần đổi dấu.
:::

::: example ex:bpth-sqrt (Thương cho căn bậc hai không bị chặn)
Cho $L$ là giới hạn trên của $B_h / \sqrt h$ khi $h \downarrow 0$. Với các quỹ đạo liên tục, chỉ cần xét các $h$ hữu tỉ, nên $L$ đo được đối với $\mathcal{F}_{0+}$, và $L$ hầu chắc chắn là một hằng số. Cho $c > 0$. Nếu $B_{1/n} > c / \sqrt n$ với vô hạn $n$ thì $L \ge c$. Xác suất của biến cố này ít nhất là $\limsup_n \mathbb{P}(B_{1/n} > c / \sqrt n) = \mathbb{P}(Z > c) > 0$ với $Z \sim N(0, 1)$. Vậy $L \ge c$ hầu chắc chắn với mỗi $c = 1, 2, \ldots$, và $L = \infty$ hầu chắc chắn. Giới hạn trên là vô hạn, nhưng nó không cho biết thương này tăng nhanh đến đâu. @sec:bpth-lil tìm ra tốc độ đó.
:::

::: check chk:bpth-blumenthal
1. Biến cố $\{B_1 > 0\}$ có thuộc $\mathcal{F}_{0+}$ không? Còn $\{\int_0^{\varepsilon} B_t \, dt > 0 \text{ với mọi số đủ nhỏ } \varepsilon > 0\}$ thì sao?
2. Vì sao @cor:bpth-zeros-near-zero không mâu thuẫn với tính liên tục của quỹ đạo tại $0$?
3. Biến cố $B$ có một không điểm trong $(1, 1 + \varepsilon)$ với mỗi $\varepsilon > 0$ thuộc $\mathcal{F}_{1+}$. Xác suất của nó bằng $0$ hay $1$? Vì sao chứng minh của định lý không dùng được tại thời điểm $1$?
:::
