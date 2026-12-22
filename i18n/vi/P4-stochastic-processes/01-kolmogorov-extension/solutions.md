---
title: Lời giải
source: content/P4-stochastic-processes/01-kolmogorov-extension/solutions.md
source_hash: "f65e0f52"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kext-opening
1. Ta có $\operatorname{Cov}(S_i, S_j) = \min(i, j)$, nên ma trận có các hàng $(1, 1, 1)$, $(1, 2, 2)$ và $(1, 2, 3)$. Hiệu $S_3 - S_1 = Z_2 + Z_3$ có phân phối $\mathcal{N}(0, 2)$.
2. Cho $A$ là ma trận có các hàng $(1, 0, 0)$ và $(0, 0, 1)$. Khi đó $(S_1, S_3) = A (S_1, S_2, S_3)$ có phân phối $\mathcal{N}(0, A K A^{\top})$, và $A K A^{\top}$ có các hàng $(1, 1)$ và $(1, 3)$.
3. Các phân phối riêng lẻ không nói gì về hành vi đồng thời. Bước ngẫu nhiên $S_n$ và dãy $\sqrt{n} \, Z_1$ đều có $S_n \sim \mathcal{N}(0, n)$ với mỗi $n$. Trong dãy thứ hai, $S_2 - S_1$ là một bội của $S_1$, nên hai phân phối trên $\mathbb{R}^{\mathbb{N}}$ khác nhau.
:::

::: answer chk:kext-processes
1. Tập là $J = \{1, 2\}$ và đáy là $(0, \infty)^2$: biến cố là $\pi_{\{1, 2\}}^{-1}((0, \infty)^2)$ khi coi bước ngẫu nhiên là một phần tử ngẫu nhiên của $\mathbb{R}^{\mathbb{N}}$.
2. Với $J = T$, ánh xạ $\pi_T$ là ánh xạ đồng nhất của $E^T$. Vậy mỗi $B \in \mathcal{E}^{\otimes T}$ là tập trụ $\pi_T^{-1}(B)$.
3. Không. Giả sử tập $\{\omega : \omega(n) > 0 \text{ với mọi } n\}$ bằng $\pi_J^{-1}(B)$ với một $J$ hữu hạn. Đặt $N = \max J$. Quỹ đạo với $\omega(n) = 1$ với mọi $n$ thuộc tập đó, và quỹ đạo bằng $1$ khi $n \le N$ và bằng $-1$ sau $N$ trùng với nó trên $J$. Vậy quỹ đạo thứ hai thuộc $\pi_J^{-1}(B)$ nhưng không thuộc tập đó.
:::

::: answer chk:kext-projective
1. Ta có $\sum_{s, t} a_s a_t s t = (\sum_t a_t t)^2 \ge 0$. Quá trình $X_t = t Z$ với $Z$ chuẩn tắc có $\operatorname{Cov}(X_s, X_t) = st$.
2. Ta có $\nu_{t_1 t_2}(x_1, x_2) = p^{x_1 + x_2} (1 - p)^{2 - x_1 - x_2}$. Tổng theo $x_2 \in \{0, 1\}$ là $p^{x_1} (1 - p)^{1 - x_1} \, (p + 1 - p) = \nu_{t_1}(x_1)$.
3. Các khối lượng với $X_2 = 0$ là $0.81$ tại $(0, 0)$, $0.02$ tại $(1, 0)$ và $0$ tại $(2, 0)$, với tổng $0.83$. Ngoài ra $(\mu P^2)(0) = P^2(0, 0) = 0.9 \cdot 0.9 + 0.1 \cdot 0.2 = 0.83$.
:::

::: answer chk:kext-extension
1. Mọi tập con đều compact, vì $S^J$ hữu hạn. Bổ đề Ulam đúng với $K = B$.
2. Ta có $\mu_0(A_n) = 2^{-n}$, và $\bigcap_n A_n$ là tập các quỹ đạo có mọi tọa độ dương, tập này khác rỗng. Bước 2 nói rằng một dãy giảm với $\mu_0(A_n) \ge \varepsilon > 0$ có giao khác rỗng. Nó không nói gì khi $\mu_0(A_n) \to 0$.
3. Ở Bước 1: từ $\pi_L^{-1}(B') = \pi_L^{-1}(C')$ suy ra $B' = C'$ chỉ vì $\pi_L$ là toàn ánh. Nó là toàn ánh khi $S$ khác rỗng: mở rộng một điểm của $S^L$ bằng một phần tử cố định $s_0 \in S$ ở ngoài $L$. Nếu $S$ rỗng và $T$ khác rỗng thì không có phân phối nào trên $S^J$, nên định lý không nói gì.
:::

::: answer chk:kext-canonical
1. Ta có $\{X_1 = X_2\} = \{\omega : \omega(1) = \omega(2)\} = \pi_{\{1, 2\}}^{-1}(\{(0, 0), (1, 1)\})$, với xác suất $\frac14 + \frac14 = \frac12$.
2. Ta có $\Phi = g \circ \pi_{\{1, 2, 3\}}$ với $g(x) = \max(x_1, x_2, x_3)$. Theo @thm:pexp-change-variables, $\mathbb{E}\, \Phi(Y) = \int g \, d\mu_{\{1, 2, 3\}}$.
3. Quá trình chính tắc sống trên $(S^T, \mathcal{B}(S)^{\otimes T}, \mu)$, và $\mu$ đến từ @thm:kext-extension, định lý này cần một họ xạ ảnh. Khi đó các phân phối hữu hạn chiều của nó là các $\mu_J$, và chúng là xạ ảnh theo @eq:kext-proj-compose.
:::

::: answer chk:kext-countable
1. Tập này là $\bigcap_q \{\omega(q) > 0\}$ theo các số hữu tỉ $q \in [0, 1]$, một giao đếm được các tập trụ. Tập $T_0 = \mathbb{Q} \cap [0, 1]$ dùng được.
2. Ta có $B'_t - B_t = \mathbf{1}_{\{t = U\}}$, và cận trên đúng của nó theo $t$ bằng $1$ với mọi $\omega$. Vậy xác suất bằng $1$, dù $\mathbb{P}(B'_t - B_t = 1) = 0$ với mỗi $t$ cố định.
3. Cho $T_0$ đếm được và $s \in [0, 1] \setminus T_0$. Quỹ đạo $\mathbf{1}_{\{s\}}$ trùng với $0$ trên $T_0$ nhưng không thuộc $\{0\}$. Điều này mâu thuẫn với @thm:kext-countable-coordinates.
:::

::: answer chk:kext-ionescu
1. Ta có $\mathbb{P}(X_0 \in B_0, X_1 \in B_1) = \int_{B_0} \varphi(x_0) \int_{B_1} \varphi(x_1 - x_0) \, dx_1 \, dx_0$ với hàm mật độ chuẩn tắc $\varphi$. Vậy $X_1 = X_0 + Z$ với $Z \sim \mathcal{N}(0, 1)$ độc lập với $X_0$. Cặp này là Gauss với kỳ vọng $0$, $\operatorname{Var} X_0 = 1$, $\operatorname{Cov}(X_0, X_1) = 1$ và $\operatorname{Var} X_1 = 2$.
2. Xác suất là $\frac12 \cdot \frac23 \cdot \frac34 \cdot \frac45 = \frac15$.
3. Chỉ ở Bước 2, qua @thm:kext-extension và do đó qua bổ đề Ulam. Các Bước 1, 3 và 4 đúng với mọi không gian đo được $E$.
:::

::: answer chk:kext-uses
1. Do tính hoán đổi được, hai lần rút bất kỳ có cùng phân phối với hai lần rút đầu tiên. Ta có $\mathbb{P}(\text{đỏ}, \text{đỏ}) = \frac12 \cdot \frac23 = \frac13$, trong khi mỗi lần rút ra đỏ với xác suất $\frac12$, và $\frac13 \ne \frac14$.
2. Vectơ $(X_1, \ldots, X_n)$ có phân phối $\frac12 \lambda_1^{\otimes n} + \frac12 \lambda_2^{\otimes n}$. Cả hai phân phối tích đều không đổi khi ta hoán vị các tọa độ, nên hỗn hợp cũng vậy.
3. Lấy một tập Borel $B$ với $\lambda_1(B) \ne \lambda_2(B)$, và biến cố $\frac1n \sum_{k \le n} \mathbf{1}_B(X_k) \to \lambda_1(B)$. Một hoán vị hữu hạn không làm thay đổi giới hạn, nên biến cố này thuộc $\mathcal{E}_X$. Theo luật mạnh số lớn, nó có xác suất $1$ khi biết lựa chọn là $\lambda_1$, và xác suất $0$ khi biết lựa chọn là $\lambda_2$.
:::

::: solution exr:kext-coin-cylinders
1. Phần bù của $\{(\omega(1), \ldots, \omega(n)) \in B\}$ là tập trụ với đáy $\{0, 1\}^n \setminus B$. Một tập trụ trên $n$ tọa độ cũng là một tập trụ trên $m \ge n$ tọa độ, với đáy $B \times \{0, 1\}^{m - n}$. Vậy hai tập trụ là các tập trụ trên cùng một $m$, và hợp của chúng là tập trụ với đáy là hợp của các đáy.
2. Tập đó là $\bigcup_k \{\omega(k) = 1\}$. Giả sử nó là một tập trụ trên $\{1, \ldots, n\}$. Quỹ đạo $0$ không thuộc nó, còn quỹ đạo $\mathbf{1}_{\{n + 1\}}$ thuộc nó. Hai quỹ đạo này trùng nhau trên $\{1, \ldots, n\}$, mâu thuẫn.
:::

::: solution exr:kext-coins-consistent
Hoán vị danh sách thì hoán vị các thừa số của tích, nên @eq:kext-permute đúng. Với @eq:kext-remove, lấy tổng theo $x_k \in \{0, 1\}$. Thừa số của $t_k$ cho $p_{t_k} + (1 - p_{t_k}) = 1$, và các thừa số còn lại cho $\nu_{t_1 \ldots t_{k-1}}$.
:::

::: solution exr:kext-walk-positive
Ta có $S_1 = Z_1$ và $S_2 = Z_1 + Z_2$. Trong mặt phẳng của $(Z_1, Z_2)$, $\{Z_1 > 0\}$ là hình quạt gồm các góc trong $(-\frac{\pi}{2}, \frac{\pi}{2})$, và $\{Z_1 + Z_2 > 0\}$ là hình quạt gồm các góc trong $(-\frac{\pi}{4}, \frac{3\pi}{4})$. Giao của chúng là hình quạt $(-\frac{\pi}{4}, \frac{\pi}{2})$ với góc $\frac{3\pi}{4}$. Phân phối của $(Z_1, Z_2)$ không đổi qua các phép quay, nên xác suất là $\frac{3\pi/4}{2\pi} = \frac38$. Phép thử Go `TestWalkCylinder` kiểm tra giá trị $0.375$.
:::

::: solution exr:kext-sup-not-measurable
Giả sử tập $A$ thuộc σ-đại số, với tập đếm được $T_0$ của @thm:kext-countable-coordinates. Chọn $s \in [0, 1] \setminus T_0$. Quỹ đạo $0$ thuộc $A$, và $2 \cdot \mathbf{1}_{\{s\}}$ trùng với nó trên $T_0$. Vậy $2 \cdot \mathbf{1}_{\{s\}} \in A$, nhưng cận trên đúng của nó bằng $2$.
:::

::: solution exr:kext-cylinder-product
1. Ta có $E^T = \pi_J^{-1}(E^J)$ và $E^T \setminus \pi_J^{-1}(B) = \pi_J^{-1}(E^J \setminus B)$. Cho $\pi_J^{-1}(B)$ và $\pi_K^{-1}(C)$ là các tập trụ, và $L = J \cup K$. Theo @eq:kext-proj-compose, $\pi_J^{-1}(B) = \pi_L^{-1}(\pi_{LJ}^{-1}(B))$, và $\pi_{LJ}^{-1}(B) \in \mathcal{E}^{\otimes L}$ vì $\pi_{LJ}$ đo được. Điều tương tự đúng với $C$. Vậy hợp là $\pi_L^{-1}(\pi_{LJ}^{-1}(B) \cup \pi_{LK}^{-1}(C))$, một tập trụ.
2. Cho $T = \{1, 2\}$ và $A \in \mathcal{E}$ với $A \ne \varnothing, E$. Chọn $a \in A$ và $b \notin A$. Tập $U = (A \times E) \cup (E \times A)$ là hợp của hai tập trụ một điểm. Nó chứa $(b, a)$ nhưng không chứa $(b, b)$, nên nó không có dạng $B \times E$. Do tính đối xứng, nó cũng không có dạng $E \times B$. Các hộp $\pi_{t_1}^{-1}(B_1) \cap \cdots \cap \pi_{t_n}^{-1}(B_n)$ tạo thành một π-hệ, và chúng sinh ra $\mathcal{E}^{\otimes T}$ vì các tập trụ một điểm sinh ra nó (@def:fub-product-sigma).
:::

::: solution exr:kext-gaussian-consistent
1. Với $J$ hữu hạn và các số thực $a_t$, ta có $\sum_{s, t \in J} a_s a_t K(s, t) = \operatorname{Var}(\sum_{t \in J} a_t X_t) \ge 0$. Một vectơ Gauss có phân phối $\mathcal{N}(m, C)$ với kỳ vọng $m$ và hiệp phương sai $C$ của nó (@def:lind-gaussian-vector), nên $(X_t)_{t \in J}$ có phân phối $\mathcal{N}(m_J, K_J)$.
2. Ta có $\operatorname{Cov}(X_s, X_t) = \cos s \cos t + \sin s \sin t = \cos(s - t)$. Mỗi vectơ $(X_t)_{t \in J}$ là một ảnh tuyến tính của $(Z_1, Z_2)$, nên nó là vectơ Gauss (@prop:lind-gaussian-linear). Theo câu 1, hàm $\cos(s - t)$ là nửa xác định dương.
:::

::: solution exr:kext-markov-chain
1. Các phân phối @eq:kext-markov-fdd tạo thành một họ xạ ảnh theo @ex:kext-markov-family. @thm:kext-extension cho một xác suất trên $\mathbb{N}^{\mathbb{N}}$ với các ảnh này, và quá trình chính tắc có các phân phối @eq:kext-markov-fdd.
2. Đặt $A = \{X_0 = x_0, \ldots, X_n = x_n\}$. Theo @eq:kext-markov-fdd, $\mathbb{P}(A \cap \{X_{n+1} = y\}) = \mathbb{P}(A) P(x_n, y) = \mathbb{E}[\mathbf{1}_A P(X_n, y)]$. Mỗi tập của $\mathcal{F}_n = \sigma(X_0, \ldots, X_n)$ là một hợp rời đếm được các tập $A$ như vậy, nên đẳng thức đúng với mỗi $A \in \mathcal{F}_n$.
3. Ta có $X_1 = 1$, nên $\mathbb{P}(X_2 = 0) = 1 - p$. Các quỹ đạo về $0$ tại thời điểm $4$ là $0, 1, 0, 1, 0$ và $0, 1, 2, 1, 0$, nên $\mathbb{P}(X_4 = 0) = (1 - p)^2 + p (1 - p)^2 = (1 - p)^2 (1 + p)$.
:::

::: solution exr:kext-polya
1. Với $n = 0$, giá trị là $1$. Sau $n$ lần rút với $k$ lần ra đỏ, bình chứa $n + 2$ bi, trong đó $k + 1$ bi đỏ. Một lần rút ra đỏ nhân xác suất với $\frac{k + 1}{n + 2}$ và cho $\frac{(k + 1)! \, (n - k)!}{(n + 2)!}$. Một lần rút ra đen nhân nó với $\frac{n - k + 1}{n + 2}$ và cho $\frac{k! \, (n + 1 - k)!}{(n + 2)!}$. Giá trị này chỉ phụ thuộc vào thứ tự qua $k$, nên các lần rút là hoán đổi được.
2. Có $\binom{n}{k}$ thứ tự, và $\binom{n}{k} \frac{k! \, (n - k)!}{(n + 1)!} = \frac{1}{n + 1}$.
3. Sau $n$ lần rút, tỉ lệ là $R_n = \frac{1 + K_n}{n + 2}$ với $K_n$ có phân phối đều trên $\{0, \ldots, n\}$. Vậy $\mathbb{P}(R_n \le x) \to x$ với $x \in [0, 1]$. Hội tụ hầu chắc chắn kéo theo hội tụ theo phân phối, nên giới hạn có phân phối đều.
4. Phép thử Go `TestPolya` với hạt giống $1$ cho khoảng cách $0.0353$ với $10^3$ lần chạy, mỗi lần $10^3$ lần rút, và $0.0057$ với $10^4$ lần chạy, mỗi lần $10^5$ lần rút. Với $N$ điểm độc lập có phân phối đều, khoảng cách trung bình xấp xỉ $\sqrt{\pi / 2} \, \ln 2 / \sqrt{N}$, nên cả hai giá trị đều có độ lớn điển hình. Độ chệch do dừng ở $10^3$ lần rút có cấp $10^{-3}$, và nó không lộ ra.
:::

::: solution exr:kext-not-measurable-sets
Trong mỗi câu, giả sử tập $A$ đo được, và lấy tập đếm được $T_0$ của @thm:kext-countable-coordinates. Tập $[0, 1] \setminus T_0$ không đếm được. Ta chỉ ra $\omega$ và $\omega'$ trùng nhau trên $T_0$, một quỹ đạo thuộc $A$ và quỹ đạo kia không thuộc.

1. Quỹ đạo $\omega = 1$ không thuộc $A$. Quỹ đạo $\omega' = 1 - \mathbf{1}_{\{s\}}$ với $s \notin T_0$ thuộc $A$.
2. Quỹ đạo $\omega = 0$ là tăng. Quỹ đạo $\omega' = \mathbf{1}_{\{s\}}$ với $s \in [0, 1) \setminus T_0$ thì không.
3. Quỹ đạo $\omega = 0$ bị chặn. Chọn các điểm phân biệt $s_1, s_2, \ldots \notin T_0$, và đặt $\omega'(s_k) = k$ và $\omega' = 0$ tại các điểm còn lại. Quỹ đạo này không bị chặn.
4. Quỹ đạo $\omega = 0$ là hàm Borel. Tập $V \setminus T_0$ không phải là tập Borel, vì $T_0$ đếm được, nên $\omega' = \mathbf{1}_{V \setminus T_0}$ không phải là hàm Borel.
:::

::: solution exr:kext-bridge
1. Ta có $\operatorname{Cov}(B_s - s B_1, B_t - t B_1) = \min(s, t) - t s - s t + s t = \min(s, t) - st$. Một hiệp phương sai thì nửa xác định dương, như trong @exr:kext-gaussian-consistent.
2. Phần 2 của @cor:kext-existence với $m = 0$ cho quá trình đó. Phương sai của nó tại thời điểm $t$ là $t - t^2 = t (1 - t)$, lớn nhất tại $t = \frac12$, với giá trị $\frac14$.
:::

::: solution exr:kext-ulam
1. Nếu $B \cap V = B' \cap V$ thì tập Borel $D = B \triangle B'$ không giao $V$. Vậy $V \subseteq [0, 1] \setminus D$ và $\lambda([0, 1] \setminus D) \ge \lambda^*(V) = 1$. Do đó $\lambda(D) = 0$ và $\lambda(B) = \lambda(B')$. Nếu các tập $B_k \cap V$ rời nhau, cùng lập luận đó cho $\lambda(B_j \cap B_k) = 0$ với $j \ne k$. Vậy $\lambda(\bigcup_k B_k) = \sum_k \lambda(B_k)$, và $\mu(V) = \lambda([0, 1]) = 1$.
2. Một tập compact $K \subseteq V$ là compact trong $[0, 1]$, nên nó là tập Borel. Tập Borel $[0, 1] \setminus K$ chứa $[0, 1] \setminus V$, nên $\lambda([0, 1] \setminus K) \ge 1$. Vậy $\mu(K) = \lambda(K) = 0$, và không tập compact $K \subseteq V$ nào có $\mu(V \setminus K) < 1$.
3. Bước thứ nhất cho một tập $K_0$ đóng trong $V$ và hoàn toàn bị chặn, với $\mu(V \setminus K_0) \le \varepsilon$. Vì $V$ không đầy đủ, @cor:cpt-closed-totally-bounded không áp dụng được, và theo câu 2, một tập $K_0$ như vậy không bao giờ compact. Bước thứ hai, với các tập đóng và các tập mở, đúng trong mọi không gian mêtric.
:::

::: solution exr:kext-extension-from-it
1. Đặt $Y = (Y_0, \ldots, Y_n)$, vectơ này có phân phối $\lambda_n$. Theo @thm:cexp-regular-exists, $Y_{n+1}$ có một phân phối có điều kiện chính quy $P_n$ khi biết $Y$ (@def:cexp-regular), là một hạch từ $\mathbb{R}^{n+1}$ đến $\mathbb{R}$. Với các tập Borel $A \subseteq \mathbb{R}^{n+1}$ và $B \subseteq \mathbb{R}$,
$$ \lambda_{n+1}(A \times B) = \mathbb{E}[\mathbf{1}_A(Y) \, P_n(Y, B)] = \int_A P_n(x, B) \, \lambda_n(dx) . $$
Vậy $\lambda_{n+1}$ và vế phải của @eq:kext-it-step trùng nhau trên các hộp. Cả hai đều là xác suất, nên chúng trùng nhau trên $\mathcal{B}(\mathbb{R}^{n+2})$ theo @thm:pspace-law-unique.
2. Cho $(\mu_J)$ là một họ xạ ảnh trên các không gian $\mathbb{R}^J$, với $J \subseteq \mathbb{N}$ hữu hạn, và $\lambda_n = \mu_{\{0, \ldots, n\}}$. Theo @eq:kext-remove, $\lambda_{n+1}(C \times \mathbb{R}) = \lambda_n(C)$. Với $\mu = \lambda_0$ và các hạch của câu 1, @thm:mkv-ionescu-tulcea cho một xác suất $\mathbb{P}$ trên $\mathbb{R}^{\mathbb{N}}$. Theo @eq:kext-it-fdd và câu 1, bằng quy nạp, phân phối của $(X_0, \ldots, X_n)$ dưới $\mathbb{P}$ là $\lambda_n$. Với $J$ hữu hạn và $n \ge \max J$, $\mu_J$ là ảnh của $\lambda_n$ theo @eq:kext-projective. Vậy $\mathbb{P}$ có các ảnh $\mu_J$, và nó là duy nhất theo @prop:kext-fdd-determine.
:::

::: solution exr:kext-countable-functions
1. Với mỗi số hữu tỉ $q$, ta có $\{f < q\} \in \mathcal{E}^{\otimes T}$, nên theo @thm:kext-countable-coordinates tập này chỉ phụ thuộc vào một tập đếm được $T_q$. Đặt $T_0 = \bigcup_q T_q$, một tập đếm được. Nếu $\omega$ và $\omega'$ trùng nhau trên $T_0$ thì $f(\omega) < q$ khi và chỉ khi $f(\omega') < q$, với mỗi số hữu tỉ $q$. Vậy $f(\omega) = f(\omega')$.
2. Một quỹ đạo liên tục trên $[0, 1]$ có cùng cận trên đúng khi chỉ xét các số hữu tỉ của $[0, 1]$, nên $\sup_t X_t = \sup_q X_q$, một cận trên đúng đếm được của các biến ngẫu nhiên. Ánh xạ $\omega \mapsto \sup_q \omega(q)$ đo được trên $\mathbb{R}^{[0, 1]}$, và nó có thể khác $\omega \mapsto \sup_t \omega(t)$ ở ngoài các quỹ đạo liên tục. Ở đây $X$ chỉ nhận giá trị là các quỹ đạo liên tục, nơi hai ánh xạ trùng nhau.
:::

::: solution exr:kext-uncountable-coins
1. Đây là phần 1 của @cor:kext-existence với $S = \{0, 1\}$ và $T = [0, 1]$.
2. Với mỗi tập đếm được $T_0$, chọn $s \notin T_0$. Các quỹ đạo $0$ và $\mathbf{1}_{\{s\}}$ trùng nhau trên $T_0$, và chỉ quỹ đạo thứ hai thuộc tập đó. Vậy tập này không đo được, theo @thm:kext-countable-coordinates. Nó chứa $\bigcup_q \{\omega(q) = 1\}$ theo các số hữu tỉ $q$, tập này có xác suất $1 - \lim_n 2^{-n} = 1$.
3. Ánh xạ $(t, \omega) \mapsto (X_t(\omega) - \frac12)(X_s(\omega) - \frac12)$ bị chặn và đo được trên $A \times A \times \Omega$, nên theo định lý Fubini
$$ \mathbb{E}\Big[\Big(\int_A (X_t - \tfrac12) \, dt\Big)^2\Big] = \int_A \int_A \mathbb{E}\big[(X_s - \tfrac12)(X_t - \tfrac12)\big] \, ds \, dt . $$
Do tính độc lập, hàm dưới dấu tích phân bằng $\frac14$ khi $s = t$ và bằng $0$ khi $s \ne t$. Đường chéo có diện tích $0$, nên giá trị là $0$. Vậy hầu chắc chắn $\int_A (X_t - \frac12) \, dt = 0$ với mọi khoảng $A$ có các đầu mút hữu tỉ. Khi đó độ đo có dấu hữu hạn $(X_t(\omega) - \frac12) \, dt$ bằng $0$ trên một π-hệ sinh ra $\mathcal{B}[0, 1]$, nên nó bằng $0$, và $X_t(\omega) = \frac12$ với hầu hết $t$. Nhưng $X_t \in \{0, 1\}$.
:::

::: solution exr:kext-doob1953
Doob trình bày định lý Daniell-Kolmogorov trong Chương I, và Mục 1 của Chương II dựng một quá trình từ một họ tương thích các phân phối hữu hạn chiều. Mục 2 của Chương II gặp vấn đề của @sec:kext-countable. Hãy kiểm tra ở đó xem ông cho phép những không gian trạng thái nào, và điều kiện nào đóng vai trò của các tập compact trong @lem:kext-ulam.

1. Nếu $B \cap A_n = B' \cap A_n$ thì tập Borel $D = B \triangle B'$ không giao $A_n$. Vậy $A_n \subseteq D^c$ và $\lambda(D^c) \ge \lambda^*(A_n) = 1$, vì $A_n \supseteq V_n$. Do đó $\lambda(D) = 0$ và $\lambda(B) = \lambda(B')$. Nếu các tập $B_k \cap A_n$ rời nhau, cùng lập luận đó cho $\lambda(B_j \cap B_k) = 0$ với $j \ne k$. Vậy $\lambda(\bigcup_k B_k) = \sum_k \lambda(B_k)$, và $P_n$ cộng tính đếm được.
2. Vì $A_n \subseteq A_k$ với $k \le n$, ánh xạ đường chéo đưa $A_n$ vào $A_1 \times \cdots \times A_n$. Đặt $C = D \cap (A_1 \times \cdots \times A_n)$ với một tập Borel $D \subseteq [0, 1]^n$, và $D' = \{x : (x, \ldots, x) \in D\}$, một tập Borel. Khi đó $\mu_n(C) = P_n(D' \cap A_n) = \lambda(D')$, và $\mu_{n+1}(C \times A_{n+1}) = P_{n+1}(D' \cap A_{n+1}) = \lambda(D')$. Vậy các $\mu_n$ tương thích.
3. Tập $C_n = \{\omega_1 = \cdots = \omega_n\}$ thuộc σ-đại số tích: phần bù của nó là hợp theo $k < n$ và theo các số hữu tỉ $q$ của các tập $\{\omega_k < q < \omega_{k+1}\}$ và $\{\omega_{k+1} < q < \omega_k\}$. Một xác suất $\mu$ có các ảnh $\mu_n$ thì có $\mu(C_n) = \mu_n(\text{đường chéo}) = 1$ với mỗi $n$, nên $\mu(\bigcap_n C_n) = 1$. Một quỹ đạo trong $\bigcap_n C_n$ là hằng, với một giá trị $x \in A_n$ với mỗi $n$. Nhưng $\bigcap_n A_n = \varnothing$, vì các $V_k$ rời nhau. Vậy $\bigcap_n C_n = \varnothing$, mâu thuẫn.
:::

::: solution exr:kext-daniell1919
Phần đọc dành cho bạn đọc. Daniell làm việc với tích phân của các hàm thay cho độ đo của các tập, như các câu 2 và 3 làm.

1. Với $\rho(\omega, \omega') = \sum_k 2^{-k} \min(d(\omega(k), \omega'(k)), 1)$, không gian $S^{\mathbb{N}}$ là một không gian mêtric với tôpô tích. Nó compact theo @thm:tych-tychonoff.
2. Ta có $g \circ \pi_J + h \circ \pi_K = (g \circ \pi_{LJ} + h \circ \pi_{LK}) \circ \pi_L$ với $L = J \cup K$, và điều tương tự đúng với tích. Vậy $\mathcal{C}$ là một đại số, và nó chứa các hằng số. Nếu $\omega(k) \ne \omega'(k)$ thì hàm $x \mapsto d(x, \omega(k))$ trên $S^{\{k\}}$ tách $\omega$ và $\omega'$. Vậy $\mathcal{C}$ trù mật, theo @thm:sw-stone-weierstrass.
3. Nếu $g \circ \pi_J = h \circ \pi_K$ thì $g \circ \pi_{LJ} = h \circ \pi_{LK}$ vì $\pi_L$ là toàn ánh, và @eq:kext-projective cho $\int g \, d\mu_J = \int g \circ \pi_{LJ} \, d\mu_L = \int h \, d\mu_K$. Vậy $\Lambda$ xác định tốt, và nó dương và tuyến tính, với $\lvert \Lambda f \rvert \le \lVert f \rVert_\infty$. Nhờ tính liên tục đều, nó mở rộng thành một phiếm hàm tuyến tính dương trên $C(S^{\mathbb{N}})$ với $\Lambda 1 = 1$. Theo @thm:rmk-riesz, có một xác suất $\mu$ với $\Lambda f = \int f \, d\mu$. Vậy $\int g \, d(\mu \circ \pi_J^{-1}) = \int g \, d\mu_J$ với mỗi hàm liên tục $g$, và ảnh của $\mu$ qua $\pi_J$ là $\mu_J$. Vì $S$ khả li, các tập Borel của $S^{\mathbb{N}}$ chính là các tập của $\mathcal{B}(S)^{\otimes \mathbb{N}}$.
:::

::: solution exr:kext-brownian-grid
1. Đặt $L_{ij} = \sqrt{1/1000}$ khi $j \le i$ và bằng $0$ trong các trường hợp còn lại. Khi đó $(L L^{\top})_{ij} = \min(i, j) / 1000 = \min(t_i, t_j)$. Nhân tử Cholesky có đường chéo dương là duy nhất, nên đây là nhân tử mà `Cholesky` trả về. Phép thử Go `TestCholeskyMin` kiểm tra điều đó.
2. Phép thử Go `TestIncrementVariances` cho trung bình $0.9998 \cdot 10^{-3}$, giá trị nhỏ nhất $0.9137 \cdot 10^{-3}$ và giá trị lớn nhất $1.0951 \cdot 10^{-3}$. Đây là các giá trị mô phỏng từ hạt giống $1$.
3. Với $2000$ giá trị chuẩn có phương sai $\sigma^2$, phương sai mẫu $s^2$ thỏa mãn $1999 \, s^2 / \sigma^2$ có phân phối khi bình phương với $1999$ bậc tự do. Vậy $s^2 / \sigma^2$ có độ lệch chuẩn $\sqrt{2 / 1999} \approx 0.0316$. Trong $1000$ giá trị, các giá trị cực trị nằm cách $1$ khoảng ba độ lệch chuẩn, đúng như các giá trị của câu 2.
:::

::: solution exr:kext-lean-unique
Cả hai độ đo đều là giới hạn xạ ảnh của họ các ảnh của $\mu$. Các ảnh của một xác suất là các độ đo hữu hạn, và `IsProjectiveLimit.unique` cho $\mu = \nu$.

```lean
open MeasureTheory

example {ι : Type*} {α : ι → Type*} [∀ i, MeasurableSpace (α i)]
    (μ ν : Measure (∀ i, α i)) [IsProbabilityMeasure μ]
    (h : ∀ I : Finset ι, μ.map I.restrict = ν.map I.restrict) : μ = ν := by
  have hμ : IsProjectiveLimit μ (fun I => μ.map I.restrict) := fun I => rfl
  have hν : IsProjectiveLimit ν (fun I => μ.map I.restrict) := fun I => (h I).symm
  exact hμ.unique hν
```

Thể hiện nói rằng mỗi ảnh là hữu hạn đến từ `IsProbabilityMeasure μ`, vì `Measure.map` bảo toàn các độ đo hữu hạn.
:::
