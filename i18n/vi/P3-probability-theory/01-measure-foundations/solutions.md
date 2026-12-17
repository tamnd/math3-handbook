---
title: Lời giải
source: content/P3-probability-theory/01-measure-foundations/solutions.md
source_hash: "f6a3a7b7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pspace-three-models
1. Các điểm có ba chữ số đầu là $1, 0, 1$ là các điểm của $[0.101_2, 0.110_2) = [5/8, 3/4)$. Độ dài là $1/8$.
2. Dưới dạng tập trụ: $C(0, 1) \cup C(1, 1)$. Dưới dạng khoảng: $[1/4, 1/2) \cup [3/4, 1)$.
3. Mặt ngửa đầu tiên xuất hiện tại vị trí $3m$ với xác suất $2^{-3m}$. Tổng theo $m \ge 1$ là $(1/8)/(1 - 1/8) = 1/7$.
:::

::: answer chk:pspace-recall
1. Giao của $[a, b)$ và $[c, d)$ là $[\max(a, c), \min(b, d))$. Giao này rỗng khi $\max(a, c) \ge \min(b, d)$, và tập rỗng thuộc họ này dưới dạng $[a, a)$.
2. Tập $\{ X \ne Z \}$ nằm trong $\{ X \ne Y \} \cup \{ Y \ne Z \}$, một hợp của hai biến cố không đáng kể. Vậy nó nằm trong một biến cố không đáng kể, và $X = Z$ h.c.c.
3. Lấy $Q = (1/2, 0, 1/2, 0)$. Khi đó $Q(\{1, 2\}) = 1/2$ và $Q(\{2, 3\}) = 1/2$, như với phân phối đều. Tập cần thêm vào là $\{1, 2\} \cap \{2, 3\} = \{2\}$, trên đó phân phối đều cho $1/4$ còn $Q$ cho $0$.
:::

::: answer chk:pspace-laws
1. Với $c \ge 0$, $\{ X^2 \le c \} = \{ -\sqrt{c} \le X \le \sqrt{c} \}$, và với $c < 0$ tập này rỗng. Cả hai đều là biến cố, và các nửa đường thẳng $(-\infty, c]$ sinh ra các tập Borel, nên $X^2$ là một biến ngẫu nhiên theo @prop:pspace-measurable-generator. Với $|X|$, dùng $\{ |X| \le c \} = \{ -c \le X \le c \}$ theo cùng cách đó.
2. $T(U) \ge 3$ đúng khi $U < 1/4$, nên $\mathbb{P}(T(U) \ge 3) = 1/4$.
3. Không. Cho $X$ có phân phối đều trên $[0, 1)$ và $Y = 1 - X$. Chúng có cùng phân phối, nhưng $X = Y$ chỉ khi $X = 1/2$, một biến cố có xác suất $0$.
:::

::: answer chk:pspace-generated
1. Các ô là $\{ X = k \}$ với $k = 0, 1, 2, 3$. Vậy $\sigma(X)$ có $4$ ô và $2^4 = 16$ biến cố.
2. $\{ d_2 = 1 \} = [1/4, 1/2) \cup [3/4, 1)$, hợp của các ô có $(d_1, d_2) = (0, 1)$ và $(1, 1)$.
3. $X$ không phải là một hàm của $X^2$: các giá trị $X = 1/2$ và $X = -1/2$ cho cùng một $X^2$, nên biến cố $\{ X > 0 \}$ không thuộc $\sigma(X^2)$. $X^2$ là một hàm của $X$, với $g(x) = x^2$.
:::

::: answer chk:pspace-line
1. $\mathbb{P}(X < 1) = F(1-) = 0.2$ và $\mathbb{P}(X \le 1) = F(1) = 0.5$. Vì $F$ liên tục tại $2$, $\mathbb{P}(2 \le X \le 2.25) = F(2.25) - F(2) = 0.8 - 0.7 = 0.1$.
2. Các chữ số $2, 0, 2, 0, \ldots$ cộng lại thành $1/2 + 1/8 + 1/32 + \cdots = (1/2)/(1 - 1/4) = 2/3$. Vậy hàm Cantor bằng $2/3$ tại $3/4$.
3. Cả hai đều là phân phối liên tục kỳ dị. Phân phối của $C/2$ không có nguyên tử và tập trung trên $K/2$, một tập có độ dài $0$. Phân phối của $1 - C$ tập trung trên $1 - K = K$, và nó lại là phân phối Cantor, vì $1 - C = \sum_j 2 (1 - b_j) 3^{-j}$.
:::

::: answer chk:pspace-quantile
1. Các tổng tích lũy là $1/8, 1/2, 7/8, 1$. Với $u = 0.5$, tổng đầu tiên đạt tới $u$ là $1/2$, nên giá trị là $1$. Với $u = 0.51$, tổng đó là $7/8$, nên giá trị là $2$.
2. $F^{-1}(u) = \sqrt{u}$, nên $\sqrt{U}$ có hàm phân phối $F$.
3. $W$ nhận các chữ số ở vị trí chẵn $d_2, d_4, \ldots$. Với $U = 0.375 = 0.011_2$, ta có $V = 0.d_1 d_3 = 0.01_2 = 1/4$ và $W = 0.d_2 = 0.1_2 = 1/2$.
:::

::: answer chk:pspace-plan
1. Không. Luật yếu của P1 cần $\mathbb{E}[X_1^2] < \infty$, còn ở đây $\mathbb{E}[X_1^2] = \infty$.
2. Chương 7, với điều kiện Lindeberg.
3. Chúng không bằng nhau: $X(\omega) = Y(\omega)$ chỉ khi $\omega = 1/2$. Chúng bằng nhau theo phân phối, vì $\mathbb{P}(Y \le y) = \mathbb{P}(\omega \ge 1 - y) = y$ với $0 \le y \le 1$, và cả hai đều có phân phối đều.
:::

## Bài tập

::: solution exr:pspace-two-tosses
Trong mô hình tích, biến cố $\{ d_1 = a, d_2 = b \}$ là tập trụ $C(a, b)$, có xác suất $1/4$. Trong mô hình chữ số nhị phân, nó là khoảng $[a/2 + b/4, \, a/2 + b/4 + 1/4)$: bốn khoảng đó là $[0, 1/4)$, $[1/4, 1/2)$, $[1/2, 3/4)$ và $[3/4, 1)$, mỗi khoảng có độ dài $1/4$. Trong mô phỏng, bốn tần suất dần tới $1/4$ theo luật mạnh. Vậy trong cả ba mô hình, cặp này có phân phối đều trên $\{0, 1\}^2$. Tổng $d_1 + d_2$ nhận các giá trị $0, 1, 2$ với các xác suất $1/4, 1/2, 1/4$.
:::

::: solution exr:pspace-sigma-heads
Các ô là $\{TT\}$, $\{HT, TH\}$ và $\{HH\}$. Có $8$ biến cố: $\emptyset$, ba ô, ba hợp của hai ô, và $\Omega$. Biến cố “lần tung đầu tiên ra mặt ngửa” là $\{HH, HT\}$. Nó cắt ô $\{HT, TH\}$ làm đôi, nên nó không thuộc $\sigma(X)$. Biến $\mathbf{1}\{X = 1\}$ là $g(X)$ với $g = \mathbf{1}_{\{1\}}$, nên nó là một hàm của $X$.
:::

::: solution exr:pspace-mixture-cdf
1. $F$ không giảm và liên tục bên phải, và nó dần tới $0$ và $1$, vì mỗi $F_i$ đều như vậy và các trọng số có tổng bằng $1$. Độ đo $\mu = \sum_i p_i \mu_i$, với $\mu_i$ là phân phối có hàm phân phối $F_i$, có hàm phân phối $F$, nên nó là phân phối của $X$ theo @thm:pspace-law-unique. Với $g = \mathbf{1}_B$, công thức chính là định nghĩa của $\mu$. Nó mở rộng cho $g$ đơn giản nhờ tính tuyến tính, cho $g \ge 0$ nhờ giới hạn đơn điệu, và cho $g$ bị chặn nhờ $g = g^+ - g^-$.
2. $F(1.5) = 0.3 + 0.4 \cdot 0.75 = 0.6$ và $F(2.5) = 0.7 + 0.3 \, G(1/2) = 0.7 + 0.15 = 0.85$. Trung bình là $0.3 \cdot 1 + 0.4 \cdot 1 + 0.3 \cdot 2.5 = 1.45$. Với mômen bậc hai, $\mathbb{E}[U^2] = 4/3$ khi $U$ có phân phối đều trên $[0, 2]$, và $\mathbb{E}[(2 + C)^2] = 4 + 4 \cdot \tfrac12 + \tfrac38 = 6.375$. Vậy $\mathbb{E}[X^2] = 0.3 + 0.4 \cdot \tfrac43 + 0.3 \cdot 6.375 = 2.74583\ldots$, và $\operatorname{Var}(X) = 2.74583\ldots - 1.45^2 = 0.64333\ldots$.
:::

::: solution exr:pspace-function-measurable
1. $\{ g(X) \in B \} = \{ X \in g^{-1}(B) \}$, và $g^{-1}(B)$ là tập Borel, nên biến cố này thuộc $\sigma(X)$.
2. Gọi $R$ là tập giá trị của $g$ và $h \colon R \to \mathbb{R}$ là hàm ngược, một hàm Borel trên $R$. Khi đó $X = h(g(X))$. Với một tập Borel $B$, ta có $h^{-1}(B) = R \cap B'$ với một tập Borel $B'$ nào đó, và $\{ X \in B \} = \{ g(X) \in B' \}$, vì $g(X)$ luôn nằm trong $R$. Vậy $\sigma(X) \subseteq \sigma(g(X))$.
3. Lấy $g(x) = x^2$ và $X$ có phân phối đều trên $[0, 1]$. Khi đó $X = \sqrt{X^2}$, nên $\sigma(X) = \sigma(X^2)$, dù $g$ không phải là đơn ánh trên $\mathbb{R}$.
:::

::: solution exr:pspace-intervals
Các khoảng $(a, b]$ cùng với tập rỗng tạo thành một π-hệ, vì $(a, b] \cap (c, d] = (\max(a, c), \min(b, d)]$ hoặc $\emptyset$. Chúng sinh ra các tập Borel, vì mỗi tập mở là một hợp đếm được của các khoảng như vậy. Vậy $\mu = \nu$ theo @thm:pspace-law-unique. Điều này vẫn đúng với $a$ và $b$ hữu tỉ: các khoảng này cũng đóng với phép giao, và cũng cho mỗi tập mở dưới dạng một hợp đếm được.

Các khoảng $(a, a + 1]$ cũng đủ. Đặt $H = F_\mu - F_\nu$. Giả thiết nói rằng $H(a + 1) = H(a)$ với mọi $a$, nên $H$ tuần hoàn với chu kỳ $1$. Vì $H(x) \to 0$ khi $x \to -\infty$, ta có $H(x) = H(x - n) \to 0$ khi $n \to \infty$, nên $H = 0$. Hai hàm phân phối trùng nhau, và $\mu = \nu$.
:::

::: solution exr:pspace-exp-quantile
1. Phương trình $F(x) = u$ cho $F^{-1}(u) = -\lambda^{-1} \log(1 - u)$. Biến $1 - U$ cũng có phân phối đều trên $(0, 1)$, nên $-\lambda^{-1} \log U$ có cùng phân phối với $F^{-1}(U)$, tức là phân phối $F$.
2. Cho $E$ có phân phối mũ và $N = \lceil E \rceil$. Với $k = 0, 1, 2, \ldots$, ta có $\mathbb{P}(N > k) = \mathbb{P}(E > k) = e^{-\lambda k}$. Vậy $\mathbb{P}(N = k) = e^{-\lambda (k - 1)} (1 - e^{-\lambda})$ với $k \ge 1$, đó là phân phối hình học với tham số $p = 1 - e^{-\lambda}$.
3. Với $U$ trong $[0, 1)$, $1 - U$ nằm trong $(0, 1]$, và $-\log(1 - U)$ hữu hạn, bằng $0$ tại $U = 0$. Công thức $-\log U$ cho $+\infty$ tại $U = 0$. Vậy $-\log(1 - U)$ là công thức an toàn.
:::

::: solution exr:pspace-cantor-no-density
1. Ở bước $k$, tập Cantor nằm trong $2^k$ khoảng có độ dài $3^{-k}$, với tổng độ dài $(2/3)^k$, nhỏ hơn $\varepsilon$ khi $k$ lớn. Hợp $I_k$ của chúng có $\mathbb{P}(C \in I_k) = 1$. Giao của các hợp này theo $k$ chứa $K$ và có độ dài $0$, nhưng có xác suất $1$. Một phân phối liên tục tuyệt đối cho xác suất $0$ với mọi tập có độ dài $0$, nên phân phối Cantor không liên tục tuyệt đối.
2. Trong cơ số $3$, số $3^{-k}$ có các chữ số $0, \ldots, 0, 1$, với $k - 1$ chữ số không. @alg:pspace-cantor chia đôi trọng số $k - 1$ lần và dừng tại chữ số $1$ với kết quả $2^{-k}$. Vậy $(G(3^{-k}) - G(0))/3^{-k} = (3/2)^k \to \infty$, và không có $L$ nào thỏa mãn. Một hàm mật độ $f \le L$ sẽ cho $G(y) - G(x) = \int_x^y f \, d\lambda \le L (y - x)$.
3. $\mathbb{P}(C = x) = G(x) - G(x-)$, theo tính liên tục của xác suất (P1, @thm:continuity-of-probability), và hiệu này bằng $0$ vì $G$ liên tục.
:::

::: solution exr:pspace-limits-measurable
1. $\{ \sup_n X_n \le c \} = \bigcap_n \{ X_n \le c \}$ là một biến cố với mỗi $c$, và các tập $[-\infty, c]$ sinh ra các tập Borel của $[-\infty, \infty]$. Vậy $\sup_n X_n$ là một biến ngẫu nhiên theo @prop:pspace-measurable-generator, và $\inf_n X_n$ cũng vậy, vì nó bằng $-\sup_n (-X_n)$. Khi đó $\limsup_n X_n = \inf_m \sup_{n \ge m} X_n$.
2. $\{ T = n \} = \{ X_1 \le 0, \ldots, X_{n-1} \le 0, X_n > 0 \}$ và $\{ T = \infty \} = \bigcap_n \{ X_n \le 0 \}$ là các biến cố. Trên một tập đếm được với mọi tập con đều là biến cố, chừng đó là đủ.
3. $\{ X_T \in B \} = \bigcup_n \big( \{ T = n \} \cap \{ X_n \in B \} \big) \cup \big( \{ T = \infty \} \cap \{ 0 \in B \} \big)$, một hợp đếm được của các biến cố. Tập cuối cùng là $\{ T = \infty \}$ hoặc $\emptyset$.
:::

::: solution exr:pspace-cantor-self-similar
1. Như trong chứng minh của @prop:pspace-cantor-law, $C = (2 b_1 + C')/3$, với $C'$ độc lập với $b_1$ và có phân phối của $C$. Vậy $\mathbb{P}(C \in B) = \tfrac12 \mathbb{P}(C'/3 \in B) + \tfrac12 \mathbb{P}((2 + C')/3 \in B)$, theo công thức xác suất toàn phần.
2. Đặt $m = \mathbb{E}[C]$ và $s = \mathbb{E}[C^2]$. Phần 1 cho $m = \tfrac12 \cdot \tfrac{m}{3} + \tfrac12 \cdot \tfrac{2 + m}{3} = \tfrac{m + 1}{3}$, nên $m = 1/2$. Nó cũng cho $s = \tfrac{s}{18} + \tfrac{4 + 4m + s}{18} = \tfrac{s}{9} + \tfrac13$, nên $s = 3/8$, và $\operatorname{Var}(C) = 3/8 - 1/4 = 1/8$.
3. Đặt $t = \mathbb{E}[C^3]$. Khi đó $t = \tfrac{t}{54} + \tfrac{8 + 12 m + 6 s + t}{54} = \tfrac{t}{27} + \tfrac{65}{216}$, nên $t = 5/16$. Tính đối xứng $1 - C \stackrel{d}{=} C$ giúp kiểm tra kết quả này: $\mathbb{E}[(1 - C)^3] = 1 - 3m + 3s - t = 5/8 - t$ phải bằng $t$.
:::

::: solution exr:pspace-completion
Gọi $N$ là một biến cố không đáng kể với $X = Y$ bên ngoài $N$. Khi đó $\{ Y \in B \} = (\{ X \in B \} \setminus N) \cup (\{ Y \in B \} \cap N)$. Tập thứ nhất là một biến cố. Tập thứ hai là một tập con của biến cố không đáng kể là $N$, nên nó là một biến cố vì không gian đầy đủ. Trong ví dụ, $\{2, 3\}$ là một biến cố không đáng kể. Ánh xạ $Y = \mathbf{1}_{\{2\}}$ bằng $X = 0$ bên ngoài biến cố đó, nhưng $\{ Y = 1 \} = \{2\}$ không thuộc $\mathcal{F}$.
:::

::: solution exr:pspace-doob-dynkin-vector
Mỗi tọa độ $Y_i$ là một biến ngẫu nhiên $\sigma(X)$-đo được, nên $Y_i = g_i(X)$ với $g_i \colon E \to \mathbb{R}$ đo được, theo @thm:pspace-doob-dynkin. Đặt $g = (g_1, \ldots, g_n)$. Với một hộp, $g^{-1}(B_1 \times \cdots \times B_n) = \bigcap_i g_i^{-1}(B_i)$ thuộc $\mathcal{E}$. Các hộp sinh ra các tập Borel của $\mathbb{R}^n$, nên $g$ đo được theo @prop:pspace-measurable-generator, và $Y = g(X)$.

Nếu $\sigma(Y) = \sigma(X)$, bổ đề cho $Y = g(X)$ và $X = h(Y)$ với các hàm Borel $g$ và $h$. Ánh xạ $g$ là đơn ánh trên tập giá trị của $X$: nếu $g(X(\omega)) = g(X(\omega'))$, thì $Y(\omega) = Y(\omega')$, và $h$ cho $X(\omega) = X(\omega')$. Ngoài tập giá trị đó, hàm này không nhất thiết là đơn ánh. Với $X$ có phân phối đều trên $[0, 1]$ và $Y = X$, hàm $g(x) = |x|$ thỏa mãn.
:::

::: solution exr:pspace-decomposition-unique
1. Các phần $\mu_{ac}$ và $\mu_{sc}$ không có nguyên tử, vì $\lambda(\{x\}) = 0$. Vậy $\mu_d(\{x\}) = \mu(\{x\}) = \mu_d'(\{x\})$ với mỗi $x$. Một độ đo rời rạc là tổng các nguyên tử của nó: $\mu_d(B) = \sum_{x \in A \cap B} \mu_d(\{x\})$ với $A$ là tập đếm được các nguyên tử của nó. Vậy $\mu_d = \mu_d'$. Vì mọi độ đo ở đây đều hữu hạn, ta có thể trừ hai vế: $\nu = \mu_{ac} + \mu_{sc} = \mu_{ac}' + \mu_{sc}'$.
2. Đặt $M = N \cup N'$, một tập có độ đo không. Với một tập Borel $B$, các phần $\mu_{ac}$ và $\mu_{ac}'$ bằng không trên $B \cap M$, còn $\mu_{sc}$ và $\mu_{sc}'$ bằng không trên $B \setminus M$. Vậy $\mu_{sc}(B) = \mu_{sc}(B \cap M) = \nu(B \cap M) = \mu_{sc}'(B)$, và $\mu_{ac}(B) = \nu(B \setminus M) = \mu_{ac}'(B)$.
:::

::: solution exr:pspace-cylinder-sigma
1. Nếu $n \le m$, giao của các tập trụ $C(a_1, \ldots, a_n)$ và $C(b_1, \ldots, b_m)$ là $C(b_1, \ldots, b_m)$ khi $a_i = b_i$ với $i \le n$, và là $\emptyset$ trong trường hợp ngược lại.
2. Các tập trụ cùng với $\emptyset$ tạo thành một π-hệ sinh ra $\mathcal{C}$, nên $\mathbb{P} = \mathbb{Q}$ theo @thm:pspace-law-unique.
3. Gọi $\mathcal{D}$ là họ các tập $A$ có $D^{-1}(A)$ là tập Borel. Họ này là một σ-đại số, và nó chứa các tập trụ, vì nghịch ảnh của chúng là các khoảng nhị phân. Vậy $\mathcal{C} \subseteq \mathcal{D}$. Với chiều ngược lại, mỗi điểm của $\Omega$ là giao của các tập trụ chứa nó, nên nó thuộc $\mathcal{C}$. Do đó mỗi tập con của tập đếm được $\Omega \setminus \Omega'$ thuộc $\mathcal{C}$, và $\Omega'$ cũng vậy. Gọi $\mathcal{G}$ là họ các tập Borel $B \subseteq [0, 1)$ có $D(B) \in \mathcal{C}$. Vì $D$ là một song ánh lên $\Omega'$, ta có $D(B^c) = \Omega' \setminus D(B)$ và $D(\bigcup B_n) = \bigcup D(B_n)$. Vậy $\mathcal{G}$ là một σ-đại số. Nó chứa các khoảng nhị phân, vì ảnh của chúng là giao của các tập trụ với $\Omega'$. Vậy $\mathcal{G}$ chứa mọi tập Borel. Cuối cùng, với $A \in \mathcal{D}$, tập $A = D(D^{-1}(A)) \cup (A \setminus \Omega')$ thuộc $\mathcal{C}$.
:::

::: solution exr:pspace-flip-vitali
Gọi $\omega$ và $\omega'$ là tương đương khi chúng khác nhau tại hữu hạn vị trí, tức là $\omega' = \phi_J(\omega)$ với một $J$ hữu hạn nào đó. Chỉ có đếm được các tập hữu hạn $J$, nên mỗi lớp là đếm được. Chọn một điểm từ mỗi lớp, và gọi $V$ là tập các điểm đó. Khi đó các tập $\phi_J(V)$, với $J$ chạy qua các tập hữu hạn, phủ $\Omega$. Chúng rời nhau: nếu $\phi_J(v) = \phi_{J'}(v')$, thì $v$ và $v'$ tương đương, nên $v = v'$ và $J = J'$. Nếu $\mathbb{P}$ bất biến, tính cộng tính đếm được sẽ cho $1 = \sum_J \mathbb{P}(\phi_J(V)) = \sum_J \mathbb{P}(V)$, mà tổng này bằng $0$ hoặc $\infty$. Độ đo xác suất tích trên $\mathcal{C}$ là bất biến, nên $V$ không thuộc $\mathcal{C}$.
:::

::: solution exr:pspace-kolmogorov-grundbegriffe
Tiên đề liên tục của Kolmogorov phát biểu rằng: nếu $A_1 \supseteq A_2 \supseteq \cdots$ là các biến cố có giao rỗng, thì $\mathbb{P}(A_n) \to 0$. Giả sử có tính cộng tính hữu hạn. Nếu $\mathbb{P}$ cộng tính đếm được, ta viết $A_1$ thành hợp rời nhau của các tập $A_n \setminus A_{n+1}$. Khi đó $\mathbb{P}(A_n)$ là phần đuôi của một chuỗi hội tụ, nên nó dần tới $0$. Ngược lại, cho các $A_k$ rời nhau, với hợp $A$ thuộc trường. Các tập $B_n = A \setminus (A_1 \cup \cdots \cup A_n)$ giảm về $\emptyset$. Vậy $\mathbb{P}(A) - \sum_{k \le n} \mathbb{P}(A_k) = \mathbb{P}(B_n) \to 0$.

Với một dãy vô hạn phép thử, trường các biến cố chỉ phụ thuộc vào hữu hạn phép thử không chứa biến cố “tần suất mặt ngửa dần tới $1/2$”, vì biến cố này cần đến đếm được phép toán. Định lý mở rộng của Kolmogorov mở rộng một xác suất cộng tính đếm được từ một trường lên σ-đại số mà trường đó sinh ra, mà ông gọi là “trường Borel”. Chỉ trên σ-đại số này, giới hạn của các biến ngẫu nhiên mới lại là biến ngẫu nhiên.
:::

::: solution exr:pspace-borel-block
Đặt $Y_j = d_j - \tfrac12$, một biến nhận giá trị $\pm \tfrac12$, và $S_n = Y_1 + \cdots + Y_n$. Tính độc lập và $\mathbb{E}[Y_j] = 0$ cho $\mathbb{E}[S_n^4] = n \, \mathbb{E}[Y_1^4] + 3 n (n - 1) \, \mathbb{E}[Y_1^2]^2 \le 3 n^2 / 16$. Theo bất đẳng thức Markov, $\mathbb{P}(|S_n / n| > \varepsilon) \le 3 / (16 n^2 \varepsilon^4)$, số hạng của một chuỗi hội tụ. Theo bổ đề thứ nhất của Borel và Cantelli, $|S_n / n| > \varepsilon$ chỉ xảy ra hữu hạn lần, h.c.c. Lấy $\varepsilon = 1/m$ với mọi $m$: $S_n / n \to 0$ h.c.c., nên tần suất của chữ số $1$ dần tới $1/2$.

Với khối $11$, đặt $I_j = d_j d_{j+1}$, có trung bình $1/4$. Các biến $I_2, I_4, I_6, \ldots$ dùng các cặp chữ số rời nhau $(2, 3), (4, 5), \ldots$, nên chúng độc lập và bị chặn. Điều tương tự đúng với $I_1, I_3, \ldots$. Lập luận trên đúng với mọi dãy biến bị chặn độc lập cùng phân phối, nên trung bình trên các vị trí chẵn và trung bình trên các vị trí lẻ đều dần tới $1/4$ h.c.c. Trung bình trên mọi $j \le n$ là một trung bình có trọng số của hai trung bình đó, với các trọng số gần $1/2$, nên nó dần tới $1/4$ bên ngoài hợp của hai biến cố không đáng kể.
:::

::: solution exr:pspace-cantor-compute
Phép kiểm thử `TestCantorCoarse` của `examples/P3/laws` lấy $n = 100000$ giá trị với hạt giống $7$:

| $k$ | trung bình | phương sai | $D_n$ | $2^{-k}$ |
| --- | --- | --- | --- | --- |
| $3$ | $0.4820$ | $0.1251$ | $0.1258$ | $0.1250$ |
| $5$ | $0.4984$ | $0.1248$ | $0.0322$ | $0.0312$ |
| $8$ | $0.5009$ | $0.1245$ | $0.0053$ | $0.0039$ |
| $30$ | $0.4970$ | $0.1250$ | $0.0056$ | $0.0000$ |

Với $k$ lần tung, bộ lấy mẫu đặt khối lượng $2^{-k}$ tại đầu mút trái $a$ của mỗi khoảng trong $2^k$ khoảng ở bước $k$. Hàm phân phối của nó tại $a$ là $G(a) + 2^{-k}$, nên nó lệch khỏi $G$ một lượng $2^{-k}$ tại các điểm này. Khi $n$ tăng, $D_n$ dần tới độ lệch này, chứ không dần tới $0$. Trung bình chính xác là $(1 - 3^{-k})/2$, bằng $0.4815$ với $k = 3$. Phần ngẫu nhiên của $D_n$ vào khoảng $1/\sqrt{n} \approx 0.0032$. Vậy phải chọn $k$ sao cho $2^{-k}$ nhỏ hơn nhiều so với $1/\sqrt{n}$, tức là $k > \tfrac12 \log_2 n$ và vượt quá vài đơn vị. Với $n = 10^5$, điều này nghĩa là khoảng $k \ge 12$. Tại $k = 8$, hai sai số có cùng cỡ, và tại $k = 30$, chỉ còn lại phần ngẫu nhiên.
:::

::: solution exr:pspace-lean
Chiều thứ nhất là bổ đề Doob-Dynkin của Mathlib, `Measurable.exists_eq_measurable_comp`, bổ đề này đòi hỏi không gian đích là một không gian Borel chuẩn, và $\mathbb{R}$ là một không gian như vậy. Chiều thứ hai hợp một hàm đo được $g$ với $X$, một hàm đo được đối với $\sigma(X)$ theo `comap_measurable`.

```lean
open MeasureTheory

example {Ω : Type*} (X Y : Ω → ℝ)
    (hY : Measurable[MeasurableSpace.comap X inferInstance] Y) :
    ∃ g : ℝ → ℝ, Measurable g ∧ Y = g ∘ X := by
  exact hY.exists_eq_measurable_comp

example {Ω : Type*} (X : Ω → ℝ) {g : ℝ → ℝ} (hg : Measurable g) :
    Measurable[MeasurableSpace.comap X inferInstance] (g ∘ X) := by
  exact hg.comp (comap_measurable X)
```

Mathlib chứng minh chiều thứ nhất qua `StronglyMeasurable.exists_eq_measurable_comp`, bằng một phép quy nạp gần với ba bước trong chứng minh của @thm:pspace-doob-dynkin: các hằng số, các hàm được ghép từng mảnh trên một tập, và các giới hạn.
:::

::: hint exr:pspace-intervals
Với các khoảng $(a, a + 1]$, hãy xét hiệu của hai hàm phân phối. Giả thiết cho biết gì về hiệu này?
:::

::: hint exr:pspace-cantor-self-similar
Lấy điều kiện theo lần tung đầu tiên $b_1$. Các lần tung còn lại dựng nên một bản sao của $C$.
:::

::: hint exr:pspace-decomposition-unique
Trước hết, so sánh các nguyên tử của hai vế. Sau đó so sánh hai vế trên tập có độ đo không $N \cup N'$ và trên phần bù của nó.
:::
