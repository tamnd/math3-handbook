---
title: "Định lý trùng nhau"
source: content/G27-dimension-and-continua/05-inductive-dimensions/06-indd-coincidence.md
source_hash: "af79f6e3"
translator: agent
reviewed_by: ""
---

Với các không gian mêtric khả li, ba chiều $\operatorname{ind}$, $\operatorname{Ind}$ và $\dim$ bằng nhau. Mục này chứng minh điều đó qua bốn bước, thông qua các không gian compact và một compact hóa giữ nguyên $\dim$.

## Bước 1: ind bằng Ind

Mọi không gian đều là không gian mêtric khả li, nên chúng chuẩn tắc và cả ba chiều đều được định nghĩa.

::: lemma lem:indd-ind-eq-ind (ind bằng Ind) {lean="none: (new) Mathlib has no large inductive dimension"}
Cho $X$ là một không gian mêtric khả li. Khi đó $\operatorname{ind} X = \operatorname{Ind} X$.
:::

::: proof
Theo @prop:indd-ind-le-ind, $\operatorname{ind} X \le \operatorname{Ind} X$. Ta chứng minh bằng quy nạp theo $n \ge -1$ rằng $\operatorname{ind} X \le n$ kéo theo $\operatorname{Ind} X \le n$. Với $n = -1$, $X$ rỗng. Cho $n \ge 0$, và cho $A \subseteq V$ với $A$ đóng và $V$ mở. Theo @thm:indd-first-separation, có một vách ngăn $L$ giữa $A$ và $X \setminus V$ với $\operatorname{ind} L \le n - 1$, và $X \setminus L = U \cup W$ với $A \subseteq U$ và $X \setminus V \subseteq W$. Khi đó $A \subseteq U \subseteq V$, và $\partial U \subseteq L$ theo @lem:indd-boundary. Vậy $\operatorname{ind} \partial U \le n - 1$ theo @lem:indd-subspace, và giả thiết quy nạp cho không gian mêtric khả li $\partial U$ cho $\operatorname{Ind} \partial U \le n - 1$. Vậy $\operatorname{Ind} X \le n$.
:::

## Bước 2: dim không quá ind

::: lemma lem:indd-dim-le-ind (dim không quá ind) {lean="none: (new) Mathlib has no covering dimension"}
Cho $X$ là một không gian mêtric khả li. Khi đó $\dim X \le \operatorname{ind} X$.
:::

::: proof
Cho $\operatorname{ind} X \le n$. Nếu $n = -1$ thì $X = \varnothing$ và $\dim X = -1$. Cho $n \ge 0$. Theo @prop:indd-partitions với $k = n + 1$, mỗi $n + 1$ cặp tập đóng rời nhau đều có các vách ngăn với giao rỗng. Theo @thm:covd-partitions, $\dim X \le n$.
:::

## Bước 3: ind không quá dim với các không gian compact

Một vách ngăn là tập không điểm của một hàm có giá trị cho trước trên hai tập. Ta giữ quy ước $d(x, \varnothing) = 1$.

::: lemma lem:indd-partition-function (Vách ngăn là tập không điểm) {lean="none: Mathlib has no partition between two sets; not yet tied"}
Cho $X$ là một không gian mêtric, $C$ và $D$ là hai tập đóng rời nhau, và $L$ là một vách ngăn giữa chúng với $X \setminus L = U \cup W$ như trong @def:indd-partition. Đặt $\sigma(y) = d(y, X \setminus W) - d(y, X \setminus U)$. Khi đó $\sigma$ liên tục, $\sigma < 0$ trên $U$, $\sigma > 0$ trên $W$ và $\sigma = 0$ trên $L$. Hàm
$$ g(y) = \frac{\sigma(y)}{\lvert \sigma(y) \rvert + d(y, C \cup D)} $$
liên tục với giá trị trong $[-1, 1]$, $g = -1$ trên $C$, $g = 1$ trên $D$ và $g^{-1}(0) = L$.
:::

::: proof
Cho $y \in U$. Khi đó $y \in X \setminus W$, nên $d(y, X \setminus W) = 0$. Vì $U$ mở, $y \notin \overline{X \setminus U}$, nên $d(y, X \setminus U) > 0$. Vậy $\sigma(y) < 0$. Cũng như vậy, $\sigma > 0$ trên $W$. Một điểm của $L$ nằm trong $X \setminus W$ và trong $X \setminus U$, nên $\sigma = 0$ tại đó. Mẫu số của $g$ dương: ngoài $L$ vì $\sigma \ne 0$, và trên $L$ vì $L$ không giao với tập đóng $C \cup D$. Vậy $g$ liên tục, $\lvert g \rvert \le 1$, và $g$ cùng dấu với $\sigma$, nên $g^{-1}(0) = L$. Trên $C \subseteq U$, ta có $g = \sigma / \lvert \sigma \rvert = -1$, và trên $D$, ta có $g = 1$.
:::

Chứng minh của bổ đề sau dùng định lý phạm trù Baire trong một không gian các hàm. Hurewicz và Wallman đi đến kết quả này bằng một con đường khác [@hurewicz1941, Chapter V, Theorem V 8].

::: lemma lem:indd-compact (Các không gian compact) {lean="none: (new) Mathlib has no covering dimension"}
Cho $X$ là một không gian mêtric compact. Khi đó $\operatorname{ind} X \le \dim X$.
:::

::: proof
Ta chứng minh bằng quy nạp theo $n \ge -1$ rằng mỗi không gian mêtric compact $X$ với $\dim X \le n$ có $\operatorname{ind} X \le n$. Một không gian khác rỗng có $\dim X \ge 0$, nên trường hợp $n = -1$ là rõ. Với $n = 0$, đây là @prop:indd-zero, phần 2, cùng với @prop:indd-ind-le-ind. Cho $n \ge 1$, và giả sử khẳng định đúng với $n - 1$.

Cho $x \in X$ và $V \ni x$ là một tập mở. Nếu $V = X$ thì $U = X$ có $\partial U = \varnothing$, nên cho $V \ne X$. Đặt $A = \{ x \}$ và $B = X \setminus V$. Cho $\mathcal{F}$ là tập các hàm liên tục $f \colon X \to [-1, 1]$ với $f(x) = -1$ và $f = 1$ trên $B$, với mêtric $\lVert f - g \rVert = \max_X \lvert f - g \rvert$. Nó khác rỗng: hàm $\frac{d(y, A) - d(y, B)}{d(y, A) + d(y, B)}$ nằm trong nó. Nó đầy đủ: một dãy Cauchy hội tụ đều, giới hạn liên tục theo @thm:nsp-uniform-limit, và các điều kiện trên $A$ và $B$ được giữ khi qua giới hạn.

Với $f \in \mathcal{F}$, đặt $U_f = \{ f < 0 \}$ và $L_f = f^{-1}(0)$. Khi đó $x \in U_f$, $\overline{U_f} \subseteq \{ f \le 0 \} \subseteq V$, và $\partial U_f \subseteq L_f$. Ta tìm một $f$ với $\dim L_f \le n - 1$. Khi đó $L_f$ compact, giả thiết quy nạp cho $\operatorname{ind} L_f \le n - 1$, và do đó $\operatorname{ind} \partial U_f \le n - 1$ theo @lem:indd-subspace. Vì $x$ và $V$ là tùy ý, điều này chứng minh $\operatorname{ind} X \le n$.

Các cặp cơ bản. Không gian $X$ compact, nên nó là một không gian Lindelöf, và là một không gian mêtric nên nó có một cơ sở đếm được $\mathcal{W}$ (@thm:sax-second-countable). Một cặp cơ bản là một cặp $(C, D)$ gồm hai tập rời nhau, mỗi tập là bao đóng của một hợp hữu hạn các phần tử của $\mathcal{W}$; hợp rỗng cũng được phép. Các cặp cơ bản tạo thành một tập đếm được, nên các bộ $n$ phần tử $\tau = ((C_1, D_1), \dots, (C_n, D_n))$ gồm các cặp ấy cũng tạo thành một tập đếm được. Với một $\tau$ như vậy, cho $\mathcal{G}_\tau$ là tập các $f \in \mathcal{F}$ sao cho có các hàm liên tục $f_1, \dots, f_n \colon X \to [-1, 1]$ thỏa $f_i = -1$ trên $C_i$, $f_i = 1$ trên $D_i$, và
$$ f^{-1}(0) \cap f_1^{-1}(0) \cap \dots \cap f_n^{-1}(0) = \varnothing . $$

$\mathcal{G}_\tau$ mở trong $\mathcal{F}$. Cho $f \in \mathcal{G}_\tau$ với $f_1, \dots, f_n$, và cho $K = \bigcap_i f_i^{-1}(0)$. Nếu $K = \varnothing$ thì $\mathcal{G}_\tau = \mathcal{F}$. Trong trường hợp còn lại, $K$ compact và $f \ne 0$ trên $K$, nên $m = \min_K \lvert f \rvert > 0$. Mỗi $g \in \mathcal{F}$ với $\lVert g - f \rVert < m$ có $g \ne 0$ trên $K$, nên $g \in \mathcal{G}_\tau$ với cùng các $f_i$.

$\mathcal{G}_\tau$ trù mật trong $\mathcal{F}$. Cho $f \in \mathcal{F}$ và $0 < \varepsilon \le 1$. Các tập $P = \{ f \le -\varepsilon/2 \}$ và $Q = \{ f \ge \varepsilon/2 \}$ đóng và rời nhau. Vì $\dim X \le n$, @thm:covd-partitions cho các vách ngăn $L, L_1, \dots, L_n$ giữa $P$ và $Q$, $C_1$ và $D_1$, $\dots$, $C_n$ và $D_n$, với $L \cap L_1 \cap \dots \cap L_n = \varnothing$. Theo @lem:indd-partition-function, có các $f_i$ với $f_i = -1$ trên $C_i$, $f_i = 1$ trên $D_i$ và $f_i^{-1}(0) = L_i$. Viết $X \setminus L = U \cup W$ với $P \subseteq U$ và $Q \subseteq W$, cho $\sigma$ như trong @lem:indd-partition-function, và $R = P \cup Q$. Đặt
$$ a(y) = \frac{\varepsilon \, \sigma(y)}{\lvert \sigma(y) \rvert + d(y, R)} , \qquad \lambda(y) = \min \Big( 1, \max \Big( 0, \frac{\lvert f(y) \rvert - \varepsilon/2}{\varepsilon/2} \Big) \Big) , $$
và $g = \lambda f + (1 - \lambda) a$. Như trong @lem:indd-partition-function, $a$ liên tục, $\lvert a \rvert \le \varepsilon$, $a^{-1}(0) = L$, $a = -\varepsilon$ trên $P$ và $a = \varepsilon$ trên $Q$. Hàm $\lambda$ liên tục, $\lambda = 0$ tại những điểm có $\lvert f \rvert \le \varepsilon/2$, và $\lambda = 1$ tại những điểm có $\lvert f \rvert \ge \varepsilon$.

1. $g \in \mathcal{F}$. Nó liên tục với giá trị trong $[-1, 1]$, vì là một tổ hợp lồi của $f$ và $a$. Tại $x$ và trên $B$, $\lvert f \rvert = 1 \ge \varepsilon$, nên $\lambda = 1$ và $g = f$ tại đó.
2. $\lVert g - f \rVert \le 2 \varepsilon$. Ta có $g - f = (1 - \lambda)(a - f)$. Tại những điểm có $\lambda < 1$, ta có $\lvert f \rvert < \varepsilon$, nên $\lvert a - f \rvert < 2 \varepsilon$.
3. $g^{-1}(0) = L$. Tại những điểm có $\lvert f \rvert \le \varepsilon/2$, $g = a$, và hàm này bằng $0$ tại một điểm khi và chỉ khi điểm ấy thuộc $L$. Tại những điểm có $\lvert f \rvert > \varepsilon/2$, điểm ấy nằm trong $P$ hoặc trong $Q$, và $f$ và $a$ cùng âm hoặc cùng dương. Vậy $g \ne 0$ tại đó, và những điểm như vậy không nằm trong $L$, vì $L \cap R = \varnothing$.

Vậy $g^{-1}(0) \cap \bigcap_i f_i^{-1}(0) = L \cap L_1 \cap \dots \cap L_n = \varnothing$, và $g \in \mathcal{G}_\tau$.

Định lý phạm trù Baire. Theo @thm:baire-category, giao đếm được $\mathcal{G}$ của các tập $\mathcal{G}_\tau$ trù mật trong $\mathcal{F}$, nên nó khác rỗng. Cho $f \in \mathcal{G}$. Ta chỉ ra rằng $\dim L_f \le n - 1$ bằng @thm:covd-partitions. Cho $(E_1, F_1), \dots, (E_n, F_n)$ là các cặp tập đóng rời nhau của $L_f$. Chúng compact. Chọn $\delta > 0$ với $d(E_i, F_i) > \delta$ khi $E_i$ và $F_i$ cùng khác rỗng. Phủ $E_i$ bởi hữu hạn phần tử của $\mathcal{W}$ giao với $E_i$ và có đường kính nhỏ hơn $\delta/3$, và cho $C_i$ là bao đóng của hợp của chúng. Làm như vậy với $F_i$ để được $D_i$. Mỗi điểm của $C_i$ cách $E_i$ không quá $\delta/3$, và mỗi điểm của $D_i$ cách $F_i$ không quá $\delta/3$, nên $C_i \cap D_i = \varnothing$. Vậy $\tau = ((C_i, D_i))_i$ là một bộ $n$ phần tử gồm các cặp cơ bản, và $f \in \mathcal{G}_\tau$ với một bộ $f_1, \dots, f_n$ nào đó.

Đặt $M_i = L_f \cap f_i^{-1}(0)$. Khi đó $L_f \setminus M_i$ là hợp của hai tập rời nhau $L_f \cap \{ f_i < 0 \}$ và $L_f \cap \{ f_i > 0 \}$, mở trong $L_f$, chứa $E_i \subseteq C_i$ và $F_i \subseteq D_i$. Vậy $M_i$ là một vách ngăn giữa $E_i$ và $F_i$ trong $L_f$, và $M_1 \cap \dots \cap M_n = L_f \cap \bigcap_i f_i^{-1}(0) = \varnothing$. Theo @thm:covd-partitions, $\dim L_f \le n - 1$.
:::

## Bước 4: một compact hóa có cùng dim

Một compact hóa theo nghĩa của @def:stch-compactification là compact hóa mêtric khi không gian compact ấy khả mêtric.

::: theorem thm:indd-compactification (Một compact hóa giữ nguyên dim) {lean="none: (new) Mathlib has no covering dimension"}
Cho $X$ là một không gian mêtric khả li với $\dim X \le n$. Khi đó $X$ có một compact hóa $\widetilde{X}$ là một không gian mêtric compact với $\dim \widetilde{X} \le n$.
:::

::: proof
Cho $X \ne \varnothing$. Một mêtric trên $X$ là tương thích khi nó cho tôpô của $X$, và là hoàn toàn bị chặn khi với mỗi $\eta > 0$, không gian là một hợp hữu hạn các tập có đường kính nhỏ hơn $\eta$.

Một mêtric đầu tiên. Theo @thm:metz-urysohn, $X$ nhúng được vào $[0, 1]^{\mathbb{N}}$, một không gian có một mêtric tương thích (@thm:metz-countable-product) và compact (@thm:cpt-countable-product). Một không gian con của một không gian mêtric compact là hoàn toàn bị chặn. Vậy $X$ có một mêtric tương thích hoàn toàn bị chặn $d_0$.

Thay đổi mêtric. Cho $k \ge 1$, và cho $d_{k-1}$ là một mêtric tương thích hoàn toàn bị chặn. Khi đó $X$ là một hợp hữu hạn các hình cầu mở theo $d_{k-1}$ có bán kính $2^{-k}$. Vì $\dim X \le n$, phủ này có một phủ mịn hơn mở hữu hạn $\mathcal{V}_k = (V_1, \dots, V_r)$ có cấp không quá $n$ (@def:covd-dim); viết $r = r_k$. Đặt $\varphi_i(y) = d_{k-1}(y, X \setminus V_i)$. Mỗi $y$ nằm trong một tập mở $V_i$ nào đó, nên $s = \sum_i \varphi_i > 0$. Đặt $\psi_i = \varphi_i / s$ và
$$ d_k(y, z) = d_{k-1}(y, z) + 2^{-k} \max_i \lvert \psi_i(y) - \psi_i(z) \rvert . $$
Đây là một mêtric. Nó tương thích: $d_k \ge d_{k-1}$, và các $\psi_i$ liên tục. Nó hoàn toàn bị chặn. Cho $\eta > 0$. Cắt $X$ thành hữu hạn tập có đường kính theo $d_{k-1}$ nhỏ hơn $\eta/2$. Rồi cắt mỗi tập ấy bằng hữu hạn khối lập phương cạnh $2^{k-2} \eta$ phủ $[0, 1]^r$, tùy theo vị trí của $(\psi_1, \dots, \psi_r)$.

Từ đó suy ra hai tính chất của $\mathcal{V}_k$. Nếu $d_k(y, z) < 2^{-k} / r_k$, chọn $i$ với $\psi_i(y) \ge 1/r_k$; khi đó $\psi_i(z) > 0$, nên $z \in V_i$. Vậy mỗi hình cầu theo $d_k$ có bán kính $\lambda_k = 2^{-k} / r_k$ nằm trong một phần tử của $\mathcal{V}_k$. Mỗi $V_i$ nằm trong một hình cầu theo $d_{k-1}$ có bán kính $2^{-k}$, nên đường kính theo $d_k$ của nó không quá $2 \cdot 2^{-k} + 2^{-k}$.

Mêtric giới hạn. Đặt $d = \lim_k d_k$. Dãy này tăng và $d_k \le d_{k-1} + 2^{-k}$, nên $d_k \le d \le d_k + 2^{-k}$ với mỗi $k$, và $d$ là một mêtric. Nó tương thích: $d \ge d_0$, và nếu $y_m \to y$ trong $X$ thì $\limsup_m d(y_m, y) \le \limsup_m d_k(y_m, y) + 2^{-k} = 2^{-k}$ với mỗi $k$. Nó hoàn toàn bị chặn, vì $d \le d_k + 2^{-k}$. Mỗi hình cầu theo $d$ có bán kính $\lambda_k$ nằm trong một phần tử của $\mathcal{V}_k$, và mỗi phần tử của $\mathcal{V}_k$ có đường kính theo $d$ không quá $2^{2-k}$.

Bổ sung đầy đủ. Cho $\widetilde{X}$ là bổ sung đầy đủ của $(X, d)$ (@def:cmpl-completion, @thm:cmpl-completion-exists). Nó hoàn toàn bị chặn, vì $X$ trù mật trong nó, và đầy đủ, nên nó compact (@cor:cpt-closed-totally-bounded). Vậy $\widetilde{X}$ là một compact hóa mêtric của $X$. Với một tập mở $V \subseteq X$, đặt $\operatorname{Ex}(V) = \widetilde{X} \setminus \overline{X \setminus V}$, với bao đóng lấy trong $\widetilde{X}$. Tập này mở, và $\operatorname{Ex}(V) \cap X = V$, vì $V$ mở trong $X$. Ta có $\operatorname{Ex}(V \cap V') = \operatorname{Ex}(V) \cap \operatorname{Ex}(V')$, vì bao đóng của hợp hai tập là hợp của các bao đóng, và $\operatorname{Ex}(\varnothing) = \varnothing$, vì $X$ trù mật. Mỗi điểm của tập mở $\operatorname{Ex}(V)$ là giới hạn của các điểm của $\operatorname{Ex}(V) \cap X = V$, nên $\operatorname{Ex}(V)$ và $V$ có cùng đường kính.

Họ $(\operatorname{Ex}(V_1), \dots, \operatorname{Ex}(V_{r_k}))$ có cấp không quá $n$: giao của $n + 2$ phần tử của nó với các chỉ số khác nhau là $\operatorname{Ex}$ của giao của các $V_i$ tương ứng, và giao ấy rỗng. Họ này phủ $\widetilde{X}$: với $p \in \widetilde{X}$, chọn $y \in X$ với $d(p, y) < \lambda_k/2$, và $V_i \supseteq B(y, \lambda_k)$. Hình cầu $B(p, \lambda_k/2)$ của $\widetilde{X}$ chỉ giao với $X$ bên trong $B(y, \lambda_k) \subseteq V_i$, nên nó không giao với $X \setminus V_i$, và $p \in \operatorname{Ex}(V_i)$.

$\dim \widetilde{X} \le n$. Cho $\mathcal{O}$ là một phủ mở hữu hạn của $\widetilde{X}$, và $\mu$ là một số Lebesgue của nó (@thm:cpt-lebesgue-number). Chọn $k$ với $2^{2-k} < \mu$. Mỗi $\operatorname{Ex}(V_i)$ khác rỗng có đường kính không quá $2^{2-k}$, nên nó nằm trong hình cầu $B(p, \mu)$ quanh một điểm $p$ bất kỳ của nó, và do đó nằm trong một phần tử của $\mathcal{O}$. Vậy phủ $(\operatorname{Ex}(V_i))_i$ là một phủ mịn hơn mở hữu hạn của $\mathcal{O}$ có cấp không quá $n$.
:::

## Định lý

::: theorem thm:indd-coincidence (Định lý trùng nhau) {lean="none: (new) Mathlib has no large inductive dimension and no covering dimension"}
Với mỗi không gian mêtric khả li $X$,
$$ \operatorname{ind} X = \operatorname{Ind} X = \dim X . $$
:::

::: proof
Theo @lem:indd-ind-eq-ind, $\operatorname{ind} X = \operatorname{Ind} X$, và theo @lem:indd-dim-le-ind, $\dim X \le \operatorname{ind} X$. Còn phải chỉ ra rằng $\operatorname{ind} X \le \dim X$, và ta có thể giả sử $\dim X = n$ hữu hạn. Theo @thm:indd-compactification, $X$ nằm trong một không gian mêtric compact $\widetilde{X}$ với $\dim \widetilde{X} \le n$. Theo @lem:indd-subspace và @lem:indd-compact,
$$ \operatorname{ind} X \le \operatorname{ind} \widetilde{X} \le \dim \widetilde{X} \le n . $$
:::

Tính khả li tham gia ở hai chỗ. Nó cho các cơ sở đếm được mà @prop:indd-zero và định lý tổng dựa vào, thông qua tính chất Lindelöf. Nó cho mêtric hoàn toàn bị chặn của @thm:indd-compactification, thông qua phép nhúng vào $[0, 1]^{\mathbb{N}}$, và nhờ đó đưa chứng minh về các compactum. Các compactum của @lem:indd-compact dù sao cũng khả li. Ở đó tính khả li làm cho tập các cặp cơ bản đếm được, để định lý phạm trù Baire áp dụng được.

::: corollary cor:indd-partitions-converse (Vách ngăn đặc trưng cho chiều) {lean="none: (new) Mathlib has no covering dimension"}
Cho $n \ge 0$. Một không gian mêtric khả li $X$ có $\operatorname{ind} X \le n$ khi và chỉ khi mỗi $n + 1$ cặp tập đóng rời nhau đều có các vách ngăn với giao rỗng.
:::

::: proof
Một hướng là @prop:indd-partitions. Với hướng kia, @thm:covd-partitions cho $\dim X \le n$, và @thm:indd-coincidence cho $\operatorname{ind} X \le n$.
:::

::: example ex:indd-irrationals-compact (Một compact hóa của tập các số vô tỉ)
Tập $\mathbb{P}$ các số vô tỉ có $\operatorname{ind} \mathbb{P} = 0$: các khoảng có đầu mút hữu tỉ cho một cơ sở gồm các tập vừa mở vừa đóng. Theo @thm:indd-universal-zero, có một phép nhúng $e \colon \mathbb{P} \to C$. Bao đóng $K$ của $e(\mathbb{P})$ trong $C$ compact, có $\operatorname{ind} K \le 0$ vì là một không gian con của $C$, và $e(\mathbb{P})$ trù mật trong nó. Vậy $K$ là một compact hóa mêtric 0 chiều của $\mathbb{P}$, đúng như @thm:indd-compactification hứa hẹn. Compact hóa $[0, 1]$ của $\mathbb{P} \cap (0, 1)$ không giữ nguyên chiều.
:::

@fig:indd-compare tập hợp các kết quả của chương.

::: figure fig:indd-compare {fig=g27-indd-compare width=0.9}
Ba chiều và các kết quả nối chúng với nhau. Với các không gian chuẩn tắc, $\operatorname{ind} \le \operatorname{Ind}$, và $\operatorname{Ind} \le 0$ khi và chỉ khi $\dim \le 0$. Với các không gian mêtric khả li, cả ba chiều bằng nhau. Mỗi mũi tên mang bất đẳng thức hoặc sự tương đương mà nó biểu thị.
:::

::: check chk:indd-coincidence
1. Vì sao $\dim \mathbb{Q}^2 = 0$?
2. Trong @lem:indd-compact, vì sao $\overline{U_f} \subseteq V$?
3. Chứng minh của @thm:indd-compactification dùng $\dim X \le n$ ở đâu?
:::
