---
title: "So sánh các xích"
source: content/C13-monte-carlo-methods/07-metropolis-hastings-gibbs/07-mhgs-peskun.md
source_hash: "3eb2d968"
translator: agent
reviewed_by: ""
---

Nhiều hạch giữ cùng một $\pi$ bất biến. Một xích tốt hơn khi các trung bình của nó có phương sai tiệm cận nhỏ hơn. Peskun đã tìm ra một thứ tự trên các hạch quyết định điều này mà không cần tính phương sai nào.

::: definition def:mhgs-peskun-order (Thứ tự Peskun) {lean="none: Mathlib has no Peskun order"}
Cho các tập một điểm của $E$ và đường chéo của $E \times E$ là đo được. Cho $P$ và $Q$ là các hạch Markov trên $E$ giữ $\pi$ bất biến. Hạch $P$ *trội hơn $Q$ ngoài đường chéo*, ký hiệu $P \succeq Q$, nếu với $\pi$-hầu mọi $x$,
$$ P(x, A \setminus \{x\}) \ge Q(x, A \setminus \{x\}) \quad \text{với mọi } A \in \mathcal{E} . $$
Quan hệ này là **thứ tự Peskun**. Trên một tập hữu hạn, nó nói rằng $P(x, y) \ge Q(x, y)$ với mọi $x \ne y$.
:::

Định nghĩa này theo Tierney [@tierney1998, Section 3]; Peskun đã phát biểu nó cho các tập hữu hạn [@peskun1973].

## Quy tắc Metropolis là lớn nhất

Cố định $\pi$ và một đề xuất $q$ như trong @sec:mhgs-kernel. Cho $a : E \times E \to [0, 1]$ đo được sao cho $\pi(x) q(x, y) a(x, y) = \pi(y) q(y, x) a(y, x)$ với mọi $x, y$. Theo nhận xét sau @thm:mhgs-detailed-balance, hạch $P_a$ của @eq:mhgs-kernel với $a$ thay cho $\alpha$ là khả nghịch đối với $\pi$. Một ví dụ là *quy tắc Barker*
$$ a_B(x, y) = \frac{\pi(y) q(y, x)}{\pi(x) q(x, y) + \pi(y) q(y, x)} , $$ {#eq:mhgs-barker}
với $a_B = 0$ ở những nơi mẫu số bằng $0$.

::: proposition prop:mhgs-metropolis-optimal (Quy tắc Metropolis là tối ưu) {lean="none: Mathlib has no Metropolis-Hastings kernel"}
Với mọi hàm $a$ như vậy, $a(x, y) \le \alpha(x, y)$ ở mọi nơi $\pi(x) q(x, y) > 0$. Do đó hạch Metropolis-Hastings $P$ thỏa mãn $P \succeq P_a$.
:::

::: proof
Cho $\pi(x) q(x, y) > 0$. Vì $a \le 1$, ta có $\pi(x) q(x, y) a(x, y) \le \pi(x) q(x, y)$, và theo tính đối xứng, $\pi(x) q(x, y) a(x, y) = \pi(y) q(y, x) a(y, x) \le \pi(y) q(y, x)$. Vậy theo @eq:mhgs-min,
$$ \pi(x) q(x, y) a(x, y) \le \min\bigl( \pi(x) q(x, y), \pi(y) q(y, x) \bigr) = \pi(x) q(x, y) \alpha(x, y) , $$
và ta chia cho $\pi(x) q(x, y)$. Với $x$ có $\pi(x) > 0$, tức là với $\pi$-hầu mọi $x$, và với $A \in \mathcal{E}$,
$$ \begin{aligned} P_a(x, A \setminus \{x\}) &= \int_{A \setminus \{x\}} a(x, y) q(x, y) \, \lambda(dy) \\ &\le \int_{A \setminus \{x\}} \alpha(x, y) q(x, y) \, \lambda(dy) = P(x, A \setminus \{x\}) , \end{aligned} $$
vì các hàm dưới dấu tích phân bằng nhau ở những nơi $q(x, y) = 0$ và $a \le \alpha$ ở những nơi khác.
:::

## Định lý Peskun trên một tập hữu hạn

Cho $E$ hữu hạn, và cho $P$ tối giản với $\pi P = \pi$ và $\pi > 0$ trên $E$. Với $f : E \to \mathbb{R}$, cho $\bar f = f - \pi(f)$. Theo @thm:renw-chain-clt của P4, các trung bình của $f$ dọc theo xích thỏa mãn một định lý giới hạn trung tâm với phương sai
$$ \sigma^2(f, P) = \frac{1}{\mathbb{E}_x \tau_x^+} \, \mathbb{E}_x \Bigl[ \Bigl( \sum_{k=0}^{\tau_x^+ - 1} \bar f(X_k) \Bigr)^2 \Bigr] , $$ {#eq:mhgs-block-variance}
với mọi $x \in E$, trong đó $\tau_x^+$ là thời điểm quay lại đầu tiên về $x$. Chương 8 viết $\sigma^2_\infty(f)$ cho số này khi xích đã cố định; ở đây ta gọi tên xích, vì ta so sánh hai xích. P4 lưu ý rằng mômen bậc hai là hữu hạn trên một tập hữu hạn, vì các thời điểm quay lại có đuôi hình học. Trên $L^2_0 = \{g : \pi(g) = 0\}$, ta dùng tích vô hướng $\langle g, h \rangle_\pi = \sum_x \pi(x) g(x) h(x)$.

::: lemma lem:mhgs-variance-formula (Phương sai qua phương trình Poisson) {lean="none: Mathlib has no central limit theorem for Markov chains"}
Toán tử $I - P$ ánh xạ $L^2_0$ lên $L^2_0$ và khả đảo trên đó. Cho $g \in L^2_0$ là nghiệm của $g - Pg = \bar f$. Khi đó
$$ \sigma^2(f, P) = 2 \langle \bar f, g \rangle_\pi - \langle \bar f, \bar f \rangle_\pi = \bigl\langle \bar f, (I + P)(I - P)^{-1} \bar f \bigr\rangle_\pi . $$ {#eq:mhgs-variance-formula}
:::

::: proof
*Tính khả đảo.* Vì $\pi(Pg) = (\pi P)(g) = \pi(g)$, $P$ ánh xạ $L^2_0$ vào chính nó. Cho $h = Ph$, và cho $h$ đạt giá trị lớn nhất tại $x$. Khi đó $h(x) = \sum_y P(x, y) h(y)$ buộc $h(y) = h(x)$ mỗi khi $P(x, y) > 0$. Vậy tập nơi $h$ đạt giá trị lớn nhất là đóng đối với các bước của xích, và theo tính tối giản, tập đó là $E$. Do đó $h$ là hằng số, và $h \in L^2_0$ cho $h = 0$. Vậy $I - P$ là đơn ánh trên không gian hữu hạn chiều $L^2_0$, nên khả đảo.

*Một martingale.* Cho xích xuất phát tại $x$, cho $\mathcal{F}_k = \sigma(X_0, \ldots, X_k)$ và $\tau = \tau_x^+$. Cho $D_k = g(X_k) - Pg(X_{k-1})$ với $k \ge 1$. Theo tính Markov, $\mathbb{E}[D_k \mid \mathcal{F}_{k-1}] = 0$ và $\mathbb{E}[D_k^2 \mid \mathcal{F}_{k-1}] = \phi(X_{k-1})$ với $\phi = P(g^2) - (Pg)^2$. Vì $\bar f = g - Pg$,
$$ \sum_{k=0}^{\tau - 1} \bar f(X_k) = \sum_{k=1}^{\tau} D_k + g(X_0) - g(X_\tau) = \sum_{k=1}^{\tau} D_k , $$
vì $X_\tau = x = X_0$.

*Mômen bậc hai.* Cho $M_n = \sum_{k=1}^{n} \mathbf{1}\{k \le \tau\} D_k$. Biến cố $\{k \le \tau\}$ là phần bù của $\{\tau \le k - 1\}$, nên nó thuộc $\mathcal{F}_{k-1}$. Với $j < k$, số hạng chéo $\mathbf{1}\{j \le \tau\} D_j \, \mathbf{1}\{k \le \tau\} D_k$ có kỳ vọng $0$, bằng cách lấy điều kiện theo $\mathcal{F}_{k-1}$. Vậy
$$ \mathbb{E}_x M_n^2 = \sum_{k=1}^n \mathbb{E}_x \bigl[ \mathbf{1}\{k \le \tau\} D_k^2 \bigr] = \sum_{k=1}^n \mathbb{E}_x \bigl[ \mathbf{1}\{k \le \tau\} \phi(X_{k-1}) \bigr] . $$
Khi $n \to \infty$, $M_n \to \sum_{k \le \tau} D_k$ và $|M_n| \le 2 \|g\|_\infty \tau$. Ở đây $\mathbb{E}_x \tau^2 < \infty$. Thật vậy, theo tính tối giản, có $N \ge 1$ và $c > 0$ sao cho $\mathbb{P}_y(X_k = x \text{ với một } 1 \le k \le N \text{ nào đó}) \ge c$ với mọi $y \in E$. Theo tính Markov tại các thời điểm $N, 2N, \ldots$, điều này cho $\mathbb{P}_x(\tau > jN) \le (1 - c)^j$ với $j \ge 0$, nên $\tau$ có một đuôi hình học. Theo định lý hội tụ bị trội ở vế trái và định lý hội tụ đơn điệu ở vế phải,
$$ \mathbb{E}_x \Bigl[ \Bigl( \sum_{k=0}^{\tau - 1} \bar f(X_k) \Bigr)^2 \Bigr] = \mathbb{E}_x \sum_{k=0}^{\tau - 1} \phi(X_k) = \sum_{y \in E} \mu_x(y) \phi(y) , $$
trong đó $\mu_x(y)$ là kỳ vọng của số lần thăm $y$ trước khi quay lại $x$ (@eq:cmc-excursion-measure). Theo @thm:cmc-invariant-measure và @eq:cmc-kac, $\mu_x = (\mathbb{E}_x \tau) \, \pi$.

*Công thức.* Chia cho $\mathbb{E}_x \tau$ cho $\sigma^2(f, P) = \pi(\phi) = \pi(g^2) - \pi((Pg)^2)$, theo $\pi P = \pi$. Với $Pg = g - \bar f$, ta có $\pi((Pg)^2) = \pi(g^2) - 2 \langle \bar f, g \rangle_\pi + \langle \bar f, \bar f \rangle_\pi$, và điều này cho dạng thứ nhất. Dạng thứ hai cũng vậy, vì $(I + P) g = 2g - \bar f$.
:::

Nghiệm $g$ của phương trình Poisson là $Z \bar f$, trong đó $Z = (I - P + \mathbf{1}\pi)^{-1}$ là ma trận cơ bản của xích. Bổ đề không dùng tính khả nghịch. Định lý thì có dùng.

::: theorem thm:mhgs-peskun (Định lý Peskun) {lean="none: Mathlib has no central limit theorem for Markov chains"}
Cho $E$ hữu hạn và $\pi > 0$ trên $E$. Cho $P$ và $Q$ tối giản và khả nghịch đối với $\pi$, với $P \succeq Q$. Khi đó $\sigma^2(f, P) \le \sigma^2(f, Q)$ với mọi $f : E \to \mathbb{R}$.
:::

::: proof
Kế hoạch gồm bốn bước.

1. Theo @lem:mhgs-variance-formula, $\sigma^2(f, R) = 2 \langle \bar f, (I - R)^{-1} \bar f \rangle_\pi - \langle \bar f, \bar f \rangle_\pi$ với $R = P, Q$.
2. Các hạch $P_t = Q + t(P - Q)$, $t \in [0, 1]$, là khả nghịch và tối giản.
3. Hàm $V(t) = \langle \bar f, (I - P_t)^{-1} \bar f \rangle_\pi$ có $V'(t) = \langle u, (P - Q) u \rangle_\pi$ với $u = (I - P_t)^{-1} \bar f$.
4. Đại lượng này không vượt quá $0$, vì $P - Q$ có các hàng với tổng bằng $0$ và các phần tử ngoài đường chéo không âm.

*Bước 2.* $P_t = (1 - t) Q + t P$ là một ma trận ngẫu nhiên, và nó khả nghịch, vì cân bằng chi tiết là tuyến tính theo hạch. Với $x \ne y$, $P_t(x, y) \ge Q(x, y)$, nên mọi đường đi của $Q$ với các bước có xác suất dương đều là một đường đi của $P_t$, và $P_t$ tối giản. Theo bổ đề, $A_t = I - P_t$ khả đảo trên $L^2_0$.

*Bước 3.* Cho $D = P - Q$. Khi đó $D$ ánh xạ $L^2_0$ vào chính nó, và $A_t = A_0 - tD$. Trong một cơ sở của $L^2_0$, các phần tử của $A_t^{-1}$ là các hàm hữu tỉ của $t$ không có cực điểm trên $[0, 1]$. Lấy đạo hàm $A_t A_t^{-1} = I$ cho $(A_t^{-1})' = A_t^{-1} D A_t^{-1}$. Tính khả nghịch làm cho $P_t$ tự liên hợp đối với $\langle \cdot, \cdot \rangle_\pi$, nên $A_t^{-1}$ cũng tự liên hợp. Do đó $V'(t) = \langle \bar f, A_t^{-1} D A_t^{-1} \bar f \rangle_\pi = \langle u, D u \rangle_\pi$.

*Bước 4.* Vì $\sum_y D(x, y) = 0$,
$$ \langle u, D u \rangle_\pi = \sum_{x, y} \pi(x) D(x, y) \, u(x) \bigl( u(y) - u(x) \bigr) . $$
Cả hai hạch đều khả nghịch, nên $\pi(x) D(x, y) = \pi(y) D(y, x)$. Đổi tên $x$ và $y$ cho nhau và lấy trung bình của hai dạng,
$$ \langle u, D u \rangle_\pi = -\frac{1}{2} \sum_{x \ne y} \pi(x) D(x, y) \bigl( u(x) - u(y) \bigr)^2 \le 0 , $$
vì $D(x, y) = P(x, y) - Q(x, y) \ge 0$ với $x \ne y$. Vậy $V$ không tăng trên $[0, 1]$, và theo Bước 1, $\sigma^2(f, P) = 2V(1) - \langle \bar f, \bar f \rangle_\pi \le 2V(0) - \langle \bar f, \bar f \rangle_\pi = \sigma^2(f, Q)$.
:::

Trên một không gian tổng quát, Tierney đã chứng minh cùng thứ tự đó cho giới hạn $v(f, P) = \lim_n n^{-1} \operatorname{Var}(\sum_{i=1}^n f(X_i))$ của một xích dừng. Cho $P \succeq Q$ là $\pi$-khả nghịch, và cho $f \in L^2(\pi)$ với $\pi(f) = 0$. Khi đó các giới hạn tồn tại trong $[0, \infty]$, và $v(f, P) \le v(f, Q)$ [@tierney1998, Theorem 4]. Ở đây ta không chứng minh điều đó; @exr:mhgs-tierney-peskun đi theo chứng minh của ông. Chương 8 bàn về phương sai tiệm cận của các xích tổng quát trong Mục 8.8.

## Metropolis so với Barker

Cho $E = \{0, 1, 2\}$, $\pi = (1, 2, 3)/6$, và $q(x, y) = 1/2$ với $x \ne y$. Quy tắc Metropolis và quy tắc Barker cho các hạch
$$ P_M = \begin{pmatrix} 0 & 1/2 & 1/2 \\ 1/4 & 1/4 & 1/2 \\ 1/6 & 1/3 & 1/2 \end{pmatrix} , \qquad P_B = \begin{pmatrix} 7/24 & 1/3 & 3/8 \\ 1/6 & 8/15 & 3/10 \\ 1/8 & 1/5 & 27/40 \end{pmatrix} . $$
Mỗi phần tử ngoài đường chéo của $P_M$ không nhỏ hơn phần tử tương ứng của $P_B$, nên $P_M \succeq P_B$. Chương trình dựng cả hai hạch bằng số học hữu tỉ chính xác và giải phương trình Poisson. Với $f(x) = x$, nó nhận được $\sigma^2(f, P_M) = 23/45 \approx 0.511$ và $\sigma^2(f, P_B) = 1$; với $f = \mathbf{1}_{\{2\}}$, nó nhận được $1/4$ và $23/44 \approx 0.523$. Vì $\operatorname{Var}_\pi(x) = 5/9 \approx 0.556$, xích Metropolis tốt hơn các lần rút độc lập với $f(x) = x$. Theo @thm:mhgs-two-block, một xích bổ sung dữ liệu không bao giờ làm được như vậy.

::: check chk:mhgs-peskun

1. Chỉ ra rằng $P \succeq Q$ và $Q \succeq P$ kéo theo $P = Q$ trên một tập hữu hạn.
2. Cho $Q = I$, hạch không bao giờ di chuyển. $Q$ có tối giản không? Thứ tự Peskun nói gì về $Q$?
3. Kiểm tra rằng $P_M$ ở trên khả nghịch đối với $\pi$ tại cặp $(0, 2)$.
:::
