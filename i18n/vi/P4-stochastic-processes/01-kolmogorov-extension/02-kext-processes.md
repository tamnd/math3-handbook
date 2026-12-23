---
title: Quá trình và phân phối của chúng
source: content/P4-stochastic-processes/01-kolmogorov-extension/02-kext-processes.md
source_hash: "3e403687"
translator: agent
reviewed_by: ""
---

Một quá trình là một họ biến ngẫu nhiên được đánh chỉ số theo thời gian. Tập thời gian có thể là $\mathbb{N}$, $[0, \infty)$ hoặc một tập bất kỳ khác, và các giá trị có thể nằm trong một không gian đo được bất kỳ. Trong chương này $\mathbb{N} = \{1, 2, \ldots\}$, trừ với các xích Markov: chúng bắt đầu tại thời điểm $0$, với $\mathbb{N} = \{0, 1, 2, \ldots\}$.

::: definition def:kext-process (Quá trình ngẫu nhiên)
Cho $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất, $(E, \mathcal{E})$ là một không gian đo được và $T$ là một tập khác rỗng. Một **quá trình ngẫu nhiên** với tập chỉ số $T$ và không gian trạng thái $E$ là một họ $X = (X_t)_{t \in T}$ các phần tử ngẫu nhiên của $E$ trên $\Omega$. Với mỗi $\omega \in \Omega$, hàm $t \mapsto X_t(\omega)$ từ $T$ vào $E$ là **quỹ đạo mẫu** của $\omega$.
:::

::: lean def:kext-process
:::

Vậy một quá trình là một hàm ngẫu nhiên. Để nói điều này chính xác, gọi $E^T$ là tập mọi hàm $\omega \colon T \to E$. Với $J \subseteq T$, gọi $\pi_J \colon E^T \to E^J$ là phép thu hẹp $\omega \mapsto \omega|_J$, và viết $\pi_t$ cho tọa độ $\omega \mapsto \omega(t)$. Với $I \subseteq J$, gọi $\pi_{JI} \colon E^J \to E^I$ là phép thu hẹp từ $J$ xuống $I$. Khi đó
$$ \pi_I = \pi_{JI} \circ \pi_J , \qquad \pi_{IH} \circ \pi_{JI} = \pi_{JH} \qquad \text{với } H \subseteq I \subseteq J . $$ {#eq:kext-proj-compose}
σ-đại số tích $\mathcal{E}^{\otimes T}$ trên $E^T$ là σ-đại số sinh bởi các tọa độ, tức là σ-đại số nhỏ nhất làm cho mỗi $\pi_t$ đo được. Với hai thừa số, đó là σ-đại số của @def:fub-product-sigma, và với $T = \mathbb{N}$ và $E = \mathbb{R}$, đó là σ-đại số của P3. Ánh xạ $\omega \mapsto (X_t(\omega))_{t \in T}$ từ $\Omega$ vào $E^T$ là một phần tử ngẫu nhiên của $(E^T, \mathcal{E}^{\otimes T})$ theo @prop:pspace-measurable-generator, vì nghịch ảnh của $\pi_t^{-1}(B)$ là biến cố $\{X_t \in B\}$. Phân phối $\mu_X$ của nó (@def:pspace-law) là phân phối của quá trình.

## Các tập trụ

::: definition def:kext-cylinder-sigma (σ-đại số trụ)
Một **trụ đo được** của $E^T$ là một tập
$$ \pi_J^{-1}(B) = \{ \omega \in E^T : \omega|_J \in B \} $$
với một tập hữu hạn khác rỗng $J \subseteq T$ và một đáy $B \in \mathcal{E}^{\otimes J}$. **σ-đại số trụ** là σ-đại số trên $E^T$ sinh bởi các trụ đo được.
:::

::: lean def:kext-cylinder-sigma
:::

Một tập trụ đặt điều kiện lên hữu hạn giá trị của quỹ đạo và không đặt điều kiện nào lên các giá trị còn lại. Với $J = \{t_1, \ldots, t_k\}$ và một hộp $B = B_1 \times \cdots \times B_k$, nó là tập các quỹ đạo đi qua các cửa sổ $B_i$ tại các thời điểm $t_i$. @fig:kext-cylinder vẽ một tập như vậy.

::: figure fig:kext-cylinder {fig=p4-kext-cylinder width=1.0 panels=2}
Tập trụ $A = \{\omega : \omega(1) \in [0, 1], \, \omega(3) \in [1, 2]\}$ với các quỹ đạo Gauss mô phỏng có hiệp phương sai $\min(s, t)$, từ hạt giống numpy $2$. (a) Ba mươi quỹ đạo, các quỹ đạo thuộc $A$ có màu nhấn, và hai cửa sổ được vẽ thành các vạch. (b) Các cặp $(\omega(1), \omega(3))$ của $400$ quỹ đạo, cùng đáy $[0, 1] \times [1, 2]$ của $A$.
:::

::: example ex:kext-walk-cylinder (Một tập trụ của bước ngẫu nhiên Gauss)
Cho $(S_t)$ là quá trình Gauss quy tâm với $\operatorname{Cov}(S_s, S_t) = \min(s, t)$, như trong @eq:kext-min-cov. Biến $S_3 - S_1$ độc lập với $S_1$ và có phân phối $\mathcal{N}(0, 2)$. Với hàm mật độ chuẩn tắc $\varphi$ và hàm phân phối chuẩn tắc $\Phi$,
$$ \mathbb{P}(S_1 \in [0, 1], \, S_3 \in [1, 2]) = \int_0^1 \varphi(x) \Big( \Phi\Big(\frac{2 - x}{\sqrt{2}}\Big) - \Phi\Big(\frac{1 - x}{\sqrt{2}}\Big) \Big) \, dx = 0.0721 . $$
Hàm Go `WalkCylinder` tính tích phân này. Trong $10^5$ vectơ mô phỏng $(S_1, S_2, S_3)$ với hạt giống $1$, tỉ lệ rơi vào tập trụ là $0.0728$.
:::

::: proposition prop:kext-cylinder-product (Các tập trụ sinh ra σ-đại số tích)
Cho $(E, \mathcal{E})$ là một không gian đo được và $T$ là một tập khác rỗng.

1. Với mỗi tập hữu hạn $J \subseteq T$, ánh xạ $\pi_J$ đo được từ $(E^T, \mathcal{E}^{\otimes T})$ vào $(E^J, \mathcal{E}^{\otimes J})$.
2. Các trụ đo được tạo thành một đại số các tập con của $E^T$.
3. σ-đại số trụ bằng $\mathcal{E}^{\otimes T}$.
:::

::: proof
1. σ-đại số $\mathcal{E}^{\otimes J}$ được sinh bởi các tập $\{ y \in E^J : y(t) \in B \}$ với $t \in J$ và $B \in \mathcal{E}$. Nghịch ảnh của một tập như vậy qua $\pi_J$ là $\pi_t^{-1}(B)$, và tập này thuộc $\mathcal{E}^{\otimes T}$. Vậy @prop:pspace-measurable-generator áp dụng được.
2. Hai tập trụ với các đáy $B \subseteq E^J$ và $C \subseteq E^K$ là các tập trụ trên $L = J \cup K$, với các đáy $\pi_{LJ}^{-1}(B)$ và $\pi_{LK}^{-1}(C)$, theo @eq:kext-proj-compose. Trên cùng một $L$, hợp và phần bù của các tập trụ là tập trụ. Chi tiết nằm ở @exr:kext-cylinder-product.
3. Theo phần 1, mỗi trụ đo được thuộc $\mathcal{E}^{\otimes T}$, nên σ-đại số trụ chứa trong $\mathcal{E}^{\otimes T}$. Ngược lại, $\pi_t^{-1}(B)$ là trụ đo được với $J = \{t\}$ và đáy $B$. Vậy các phần tử sinh của $\mathcal{E}^{\otimes T}$ thuộc σ-đại số trụ.
:::

::: lean prop:kext-cylinder-product
:::

Với một không gian Ba Lan $S$, ta lấy σ-đại số Borel $\mathcal{B}(S)$. Với $J$ hữu hạn, σ-đại số Borel của tích $S^J$ là $\mathcal{B}(S)^{\otimes J}$. Thật vậy, các tọa độ liên tục, nên mỗi tập của $\mathcal{B}(S)^{\otimes J}$ là tập Borel. Ngược lại, $S$ có một cơ sở đếm được gồm các hình cầu mở, nên mỗi tập mở của $S^J$ là một hợp đếm được các tích của các hình cầu. Vậy các đáy của tập trụ chính là các tập Borel của $S^J$.

## Các phân phối hữu hạn chiều

::: definition def:kext-fdd (Các phân phối hữu hạn chiều)
Cho $X = (X_t)_{t \in T}$ là một quá trình với không gian trạng thái $(E, \mathcal{E})$. Với một tập hữu hạn khác rỗng $J \subseteq T$, phân phối $\mu_J$ của $(X_t)_{t \in J}$ trên $(E^J, \mathcal{E}^{\otimes J})$ là một **phân phối hữu hạn chiều** của $X$. Viết theo phân phối của quá trình, ta có $\mu_J = \mu_X \circ \pi_J^{-1}$.
:::

::: lean def:kext-fdd
:::

Kết quả tiếp theo nói rằng chúng xác định phân phối của cả quá trình.

::: proposition prop:kext-fdd-determine (Các phân phối hữu hạn chiều xác định phân phối)
Cho $X$ và $Y$ là các quá trình có cùng tập chỉ số $T$ và cùng không gian trạng thái $E$, có thể trên những không gian xác suất khác nhau. Nếu chúng có cùng các phân phối hữu hạn chiều thì $\mu_X = \mu_Y$ trên $\mathcal{E}^{\otimes T}$.
:::

::: proof
Với một trụ đo được $\pi_J^{-1}(B)$, ta có $\mu_X(\pi_J^{-1}(B)) = \mu_J(B) = \mu_Y(\pi_J^{-1}(B))$. Các trụ đo được tạo thành một đại số, do đó là một π-hệ, và chúng sinh ra $\mathcal{E}^{\otimes T}$, theo @prop:kext-cylinder-product. Vậy $\mu_X = \mu_Y$ theo @thm:pspace-law-unique.
:::

::: lean prop:kext-fdd-determine
:::

Các phân phối của từng giá trị $X_t$ riêng lẻ thì không đủ. Cho $Z$ có phân phối chuẩn tắc, đặt $X_t = Z$ với mỗi $t \in [0, 1]$, và cho $(Y_t)$ độc lập, mỗi biến có phân phối $\mathcal{N}(0, 1)$. Mỗi $X_t$ và mỗi $Y_t$ đều có phân phối $\mathcal{N}(0, 1)$. Nhưng với $X$, $\mu_{\{0, 1\}}$ là phân phối của $(Z, Z)$, nằm trên đường chéo của mặt phẳng, còn với $Y$ nó là $\mathcal{N}(0, I)$.

::: check chk:kext-processes
1. Hãy viết $\{S_1 > 0, \, S_2 > 0\}$ thành một trụ đo được của $\mathbb{R}^{\mathbb{N}}$, với tập $J$ và đáy của nó.
2. Với $T$ hữu hạn, hãy chứng tỏ rằng mỗi tập của $\mathcal{E}^{\otimes T}$ là một trụ đo được.
3. Biến cố $\{S_n > 0 \text{ với mọi } n\}$ thuộc $\mathcal{B}(\mathbb{R})^{\otimes \mathbb{N}}$. Nó có phải là một trụ đo được không?
:::
