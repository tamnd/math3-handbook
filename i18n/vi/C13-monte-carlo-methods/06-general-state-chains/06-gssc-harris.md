---
title: "Tính hồi quy Harris và phân phối bất biến"
source: content/C13-monte-carlo-methods/06-general-state-chains/06-gssc-harris.md
source_hash: "e0586a46"
translator: agent
reviewed_by: ""
---

Một xích đếm được tối giản có một xác suất bất biến khi một trạng thái có thời gian quay lại trung bình hữu hạn, và khi đó số lần thăm trung bình trong một chuyến đi cho ta xác suất đó (@thm:cmc-invariant-measure). Bây giờ ta chứng minh cùng kết quả, với một tập nhỏ thay cho trạng thái và các chu kỳ của @sec:gssc-regeneration thay cho các chuyến đi.

::: definition def:gssc-harris-recurrent (Tính hồi quy Harris) {lean="none: Mathlib has no recurrence theory for kernels"}
Một hạch Markov $P$ trên $(E, \mathcal{E})$ là **hồi quy Harris** nếu tồn tại một độ đo σ-hữu hạn $\varphi \ne 0$ sao cho $\mathbb{P}_x(\tau_A < \infty) = 1$ với mọi $x \in E$ và mọi $A \in \mathcal{E}$ có $\varphi(A) > 0$.
:::

Một hạch hồi quy Harris là φ-tối giản. Điều kiện này đòi hỏi một lần thăm chắc chắn từ mọi điểm, không chỉ từ hầu hết mọi điểm. Với một xích đếm được tối giản và độ đo đếm làm $\varphi$, đó chính là tính hồi quy, theo @prop:cmc-recurrent-closed.

Các giả thiết của mục này và mục sau là:

1. (H1) tập $C \in \mathcal{E}$ thỏa mãn điều kiện một bước @eq:gssc-one-step với $\varepsilon \in (0, 1)$ và một phân phối $\nu$;
2. (H2) $\mathbb{P}_x(\tau_C < \infty) = 1$ với mọi $x \in E$;
3. (H3) $M = \sup_{x \in C} \mathbb{E}_x \tau_C^+ < \infty$, trong đó $\tau_C^+ = \inf\{n \ge 1 : X_n \in C\}$ là thời điểm quay lại.

Hàm $x \mapsto \mathbb{E}_x \tau_C$ đo được: $x \mapsto \mathbb{E}_x[F]$ đo được với mọi $F$ đo được bị chặn (nhận xét sau @thm:mkv-ionescu-tulcea), và hội tụ đơn điệu theo $F = \min(\tau_C, k)$ cho điều đó với $F = \tau_C$. Theo cùng cách đó, nhờ hội tụ đơn điệu, tính Markov mạnh @thm:mkv-strong-markov đúng với mọi $F$ đo được có giá trị trong $[0, \infty]$. Tính Markov tại thời điểm $1$ cho
$$ \mathbb{E}_x \tau_C^+ = 1 + \int P(x, dz) \, \mathbb{E}_z \tau_C \quad \text{với mọi } x \in E . $$ {#eq:gssc-return-one-step}

::: theorem thm:gssc-invariant-from-cycles (Phân phối bất biến từ các chu kỳ) {lean="none: the split chain and the cycles are not in Mathlib"}
Giả sử có (H1), (H2) và (H3), và cho $\check{\mathbb{P}}_{\check{\nu}}$ là xích tách xuất phát từ $\nu$. Khi đó $m = \check{\mathbb{E}}_{\check{\nu}}[T_1] \le 2M/\varepsilon$, hạch $P$ là hồi quy Harris, và
$$ \pi(A) = \frac{1}{m} \, \check{\mathbb{E}}_{\check{\nu}}\Bigl[ \sum_{n=0}^{T_1 - 1} \mathbf{1}_A(X_n) \Bigr] , \qquad A \in \mathcal{E} , $$ {#eq:gssc-cycle-formula}
là xác suất bất biến duy nhất của $P$.
:::

Theo @prop:gssc-cycles-iid, tử số của @eq:gssc-cycle-formula là số lần thăm $A$ trung bình trong mỗi chu kỳ $\mathsf{C}_k$ với $k \ge 1$, và $m$ là độ dài trung bình của một chu kỳ.

::: proof
Viết $\check{\mathbb{P}}$ thay cho $\check{\mathbb{P}}_{\check{\mu}}$, trong đó $\mu$ là một phân phối trên $E$. Trong Phần 2 của @thm:gssc-nummelin-split và trong @eq:gssc-restart, điểm xuất phát có thể là một phân phối bất kỳ trên $\check{E}$ khi $n \ge 1$, vì các chứng minh chỉ dùng tính Markov tại thời điểm $n - 1$. Ta dùng tính Markov mạnh của xích tách (@thm:mkv-strong-markov) tại các thời điểm dừng dưới đây.

*Bước 1: các đồng xu tại các lần thăm $C$.* Cho $\rho_0 = \tau_C$, và cho $\rho_j = \inf\{n > \rho_{j-1} : X_n \in C\}$ với $j \ge 1$. Mỗi $\rho_j$ hữu hạn hầu chắc chắn. Với $j = 0$, đây là (H2) và Phần 1 của @thm:gssc-nummelin-split. Với $j \ge 1$, tính Markov mạnh tại $\rho_{j-1}$ và @eq:gssc-restart nói rằng, kể từ thời điểm $\rho_{j-1} + 1$, $X$ là một xích xuất phát từ $Q(\check{X}_{\rho_{j-1}}, \cdot)$, và xích này chạm $C$ theo (H2). Cho $J = \inf\{j \ge 0 : Y_{\rho_j} = 1\}$, sao cho $\sigma_0 = \rho_J$. Biến cố $\{J \ge j\} \cap \{\rho_j = n\}$ là biến cố $G \, \mathbf{1}_C(X_n) = 1$ với một $G$ chỉ phụ thuộc vào $\check{X}_0, \ldots, \check{X}_{n-1}$ (với $n = 0$, $G = 1$). Phần 2 với $h(x, y) = \mathbf{1}_C(x) \mathbf{1}_{\{y = 0\}}$ và $\beta h = (1 - \varepsilon) \mathbf{1}_C$ cho
$$ \check{\mathbb{P}}(J \ge j, \, \rho_j = n, \, Y_n = 0) = (1 - \varepsilon) \, \check{\mathbb{P}}(J \ge j, \, \rho_j = n) . $$
Ta lấy tổng theo $n$ và được $\check{\mathbb{P}}(J \ge j + 1) = (1 - \varepsilon) \check{\mathbb{P}}(J \ge j)$, nên $\check{\mathbb{P}}(J \ge j) = (1 - \varepsilon)^j$. Nói riêng, $J$ và $\sigma_0$ hữu hạn hầu chắc chắn.

*Bước 2: trung bình của $\sigma_0$.* Cố định $x \in C$. Dưới $\check{\mathbb{P}}_{(x, 0)}$, @eq:gssc-restart nói rằng $(X_{1 + n})$ là một xích xuất phát từ $R(x, \cdot)$, và $R(x, \cdot) \le P(x, \cdot)/(1 - \varepsilon)$. Cùng với @eq:gssc-return-one-step, thời điểm đầu tiên $\rho^+ \ge 1$ ở trong $C$ có trung bình
$$ \check{\mathbb{E}}_{(x, 0)}[\rho^+] = 1 + \int R(x, dz) \, \mathbb{E}_z \tau_C \le 1 + \frac{\mathbb{E}_x \tau_C^+ - 1}{1 - \varepsilon} \le \frac{M}{1 - \varepsilon} . $$
Trên $\{J \ge j\}$ với $j \ge 1$, ta có $\check{X}_{\rho_{j-1}} = (X_{\rho_{j-1}}, 0)$ với $X_{\rho_{j-1}} \in C$, và $\{J \ge j\}$ được quyết định tại thời điểm $\rho_{j-1}$. Tính Markov mạnh tại $\rho_{j-1}$ cho $\check{\mathbb{E}}[\rho_j - \rho_{j-1} ; J \ge j] \le M (1 - \varepsilon)^{j-1}$. Lấy tổng theo $j \ge 1$:
$$ \check{\mathbb{E}}_{\check{\mu}}[\sigma_0] = \mathbb{E}_\mu \tau_C + \sum_{j \ge 1} \check{\mathbb{E}}[\rho_j - \rho_{j-1} ; J \ge j] \le \mathbb{E}_\mu \tau_C + \frac{M}{\varepsilon} . $$ {#eq:gssc-sigma-bound}
Với $\mu = \nu$, điều kiện (H1) cho $\int P(x, dz) \, \mathbb{E}_z \tau_C \ge \varepsilon \, \mathbb{E}_\nu \tau_C$ với $x \in C$, nên $\mathbb{E}_\nu \tau_C \le (M - 1)/\varepsilon$ theo @eq:gssc-return-one-step. Do đó $m = 1 + \check{\mathbb{E}}_{\check{\nu}}[\sigma_0] \le 2M/\varepsilon$.

*Bước 3: vô số lần tái sinh.* Theo Bước 1, $\sigma_0 < \infty$ hầu chắc chắn dưới mọi $\check{\mathbb{P}}_{\check{\mu}}$, nói riêng dưới $\check{\mathbb{P}}_{\check{\nu}}$. Chứng minh của @eq:gssc-regen-markov chỉ dùng việc $\sigma_{k-1}$ hữu hạn. Với $F = \mathbf{1}_{\{\sigma_0 < \infty\}}$, nó cho $\check{\mathbb{P}}(\sigma_k < \infty) = \check{\mathbb{P}}_{\check{\nu}}(\sigma_0 < \infty) = 1$, bằng quy nạp theo $k$. Vậy @prop:gssc-cycles-iid áp dụng được dưới mọi $\check{\mathbb{P}}_{\check{\mu}}$.

*Bước 4: tính bất biến.* Cho $\lambda(f) = \check{\mathbb{E}}_{\check{\nu}}\bigl[\sum_{n=0}^{\sigma_0} f(X_n)\bigr]$ với $f \ge 0$ đo được; lưu ý $T_1 - 1 = \sigma_0$. Đây là một độ đo với $\lambda(E) = m < \infty$. Cho $f$ bị chặn và $f \ge 0$. Theo @eq:gssc-mixture, $Pf = \beta(Qf)$ với $Qf(\check{x}) = \int Q(\check{x}, dz) f(z)$. Biến cố $\{\sigma_0 \ge n\}$ được quyết định bởi $\check{X}_0, \ldots, \check{X}_{n-1}$. Theo Phần 2 rồi tính Markov của xích tách, với xích này $\check{\mathbb{E}}[f(X_{n+1}) \mid \check{\mathcal{F}}_n] = Qf(\check{X}_n)$,
$$ \check{\mathbb{E}}_{\check{\nu}}[Pf(X_n) ; \sigma_0 \ge n] = \check{\mathbb{E}}_{\check{\nu}}[Qf(\check{X}_n) ; \sigma_0 \ge n] = \check{\mathbb{E}}_{\check{\nu}}[f(X_{n+1}) ; \sigma_0 \ge n] . $$
Lấy tổng theo $n \ge 0$ nhờ định lý Tonelli:
$$ \lambda(Pf) = \check{\mathbb{E}}_{\check{\nu}}\Bigl[\sum_{n=1}^{T_1} f(X_n)\Bigr] = \lambda(f) + \check{\mathbb{E}}_{\check{\nu}}[f(X_{T_1})] - \check{\mathbb{E}}_{\check{\nu}}[f(X_0)] . $$
Cả hai trung bình đều là $\nu(f)$: trung bình thứ hai vì $X_0$ có phân phối $\nu$, và trung bình thứ nhất theo @eq:gssc-regen-markov với $k = 1$ và $F = f(X_0)$. Với $f = \mathbf{1}_B$ ta được $\lambda P(B) = \lambda(B)$. Vậy $\pi = \lambda/m$ là một xác suất bất biến, và nó là @eq:gssc-cycle-formula.

*Bước 5: tính hồi quy Harris.* Cho $A \in \mathcal{E}$ với $\pi(A) > 0$. Khi đó $p = \check{\mathbb{P}}_{\check{\nu}}(\mathsf{C}_0 \text{ thăm } A) > 0$. Cố định $x \in E$ và cho xích tách xuất phát từ $\mu = \delta_x$. Theo @prop:gssc-cycles-iid, các chu kỳ $\mathsf{C}_1, \mathsf{C}_2, \ldots$ là i.i.d. và mỗi chu kỳ thăm $A$ với xác suất $p$, nên hầu chắc chắn có một chu kỳ thăm $A$. Theo Phần 1 của @thm:gssc-nummelin-split, $\mathbb{P}_x(\tau_A < \infty) = 1$. Vậy $P$ là hồi quy Harris với $\varphi = \pi$.

*Bước 6: tính duy nhất.* Cho $\pi'$ là một xác suất bất biến. Theo @eq:gssc-mixture, $\int \pi'(dx) \sum_y \beta(x, y) Q((x, y), \cdot) = \pi' P = \pi'$, nên $\check{\pi}'$ bất biến đối với $\check{P}$, và $\check{\mathbb{P}}_{\check{\pi}'}(\check{X}_n \in \cdot) = \check{\pi}'$ với mọi $n$. Cho $a = \check{\pi}'(\alpha)$ và $B \in \check{\mathcal{E}}$. Tách biến cố $\{\check{X}_n \in B\}$ tại lần thăm $\alpha$ cuối cùng trước thời điểm $n$. Phần 3 của @thm:gssc-nummelin-split tại thời điểm $j$ của lần thăm này cho
$$ \check{\pi}'(B) = \check{\mathbb{P}}_{\check{\pi}'}(\check{X}_n \in B, \, \sigma_0 \ge n) + a \sum_{i=0}^{n-1} \check{\mathbb{P}}_{\check{\nu}}(\check{X}_i \in B, \, \sigma_0 \ge i) , $$
trong đó $i = n - 1 - j$. Khi $n \to \infty$, số hạng thứ nhất dần tới $0$, vì $\sigma_0 < \infty$ hầu chắc chắn theo Bước 1. Tổng tăng tới $\check{\lambda}(B) = \check{\mathbb{E}}_{\check{\nu}}\bigl[\sum_{i=0}^{\sigma_0} \mathbf{1}_B(\check{X}_i)\bigr]$. Vậy $\check{\pi}' = a \check{\lambda}$. Các khối lượng toàn phần cho $1 = a m$, và tọa độ thứ nhất cho $\pi' = \lambda/m = \pi$.
:::

Với một xích đếm được và $C = \{x\}$, chứng minh này là chứng minh của @thm:cmc-invariant-measure, với một đồng xu được thêm vào tại mỗi lần thăm $x$. Cận $m \le 2M/\varepsilon$ là thô; giá trị chính xác là $m = 1/(\varepsilon \pi(C))$ (@exr:gssc-cycle-length).

## Các chu kỳ của xích AR(1)

Với xích AR(1) có $\rho = 0.9$ và $C = [-1, 1]$, (H1) đúng với $\varepsilon = 0.03895$ (@prop:gssc-ar1-small). Ta kiểm tra (H2) và (H3) trong @sec:gssc-ergodic. Vì $\pi = \mathcal{N}(0, 1)$ và $\pi(C) = 0.682689$, độ dài chu kỳ trung bình là $1/(\varepsilon \pi(C)) = 37.610$. Chương trình rút $10^5$ chu kỳ với hạt giống $(2026, 66)$. Độ dài trung bình của chúng là $37.463$ với sai số chuẩn $0.124$, và chu kỳ dài nhất có $471$ bước. Với một hàm $f$, cho $Z_k$ là tổng của $f(X_n)$ trên chu kỳ $\mathsf{C}_k$. Công thức chu kỳ gợi ý ước lượng tỉ số
$$ \hat{\theta} = \frac{\sum_k Z_k}{\sum_k L_k} , \qquad \widehat{\operatorname{se}} = \frac{1}{\sum_k L_k} \Bigl( \sum_k (Z_k - \hat{\theta} L_k)^2 \Bigr)^{1/2} , $$
mà sai số chuẩn của nó đến từ định lý giới hạn trung tâm cho các cặp i.i.d. $(L_k, Z_k)$. Với $f(x) = x^2$, nó cho $0.9971$ với sai số chuẩn $0.0022$, so với $\pi(f) = 1$. Với $f = \mathbf{1}_C$ và hạt giống $(2026, 67)$, nó cho $0.6831 \pm 0.0006$, so với $0.6827$. @fig:gssc-cycles cho thấy các cặp $(L_k, Z_k)$ với $f(x) = x^2$.

::: figure fig:gssc-cycles {fig=c13-gssc-cycles width=0.85}
Các độ dài $L_k$ và các tổng $Z_k = \sum X_n^2$ trên 400 chu kỳ của xích AR(1) tách với $C = [-1, 1]$. Các cặp là i.i.d. Đường thẳng qua $0$ có hệ số góc $\pi(f) = 1$: theo @eq:gssc-cycle-formula, $\mathbb{E} Z_k = \pi(f) \, \mathbb{E} L_k$.
:::

::: check chk:gssc-harris

1. Chứng minh dùng (H3) ở đâu, và chỉ dùng (H2) ở đâu?
2. Trong Bước 4, vì sao ta không được thay $f(X_{T_1})$ bằng $f(X_0)$ theo từng quỹ đạo?
3. Cho $E = \{1, 2\}$ và $P(x, \{x\}) = 1$. Giả thiết nào không thỏa mãn với $C = \{1\}$, và có bao nhiêu phân phối bất biến?
:::
