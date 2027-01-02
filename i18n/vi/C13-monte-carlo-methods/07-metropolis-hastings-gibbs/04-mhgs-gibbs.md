---
title: "Các bộ lấy mẫu Gibbs"
source: content/C13-monte-carlo-methods/07-metropolis-hastings-gibbs/04-mhgs-gibbs.md
source_hash: "8314ee26"
translator: agent
reviewed_by: ""
---

Một xích Metropolis-Hastings cần một đề xuất hợp với mục tiêu, và một đề xuất không hợp sẽ lãng phí các bước vào các lần loại bỏ. Khi mục tiêu là một phân phối của nhiều tọa độ, thường có một đề xuất tốt hơn: phân phối có điều kiện của một tọa độ khi biết các tọa độ khác. Một bước đi như vậy không bao giờ bị loại bỏ.

## Tọa độ và phân phối có điều kiện

Cho $E = E_1 \times \cdots \times E_d$ với các độ đo σ-hữu hạn $\lambda_i$ trên $E_i$, và cho $\lambda = \lambda_1 \otimes \cdots \otimes \lambda_d$. Bản thân một tọa độ $E_i$ có thể là một khối, chẳng hạn $\mathbb{R}^k$. Với $x \in E$ và $i \in \{1, \ldots, d\}$, cho $x_{-i}$ là $x$ bỏ đi tọa độ thứ $i$. Nó nằm trong $E_{-i} = \prod_{j \ne i} E_j$, với độ đo tích $\lambda_{-i}$. Với $u \in E_{-i}$ và $z \in E_i$, ta viết $(u, z)$ cho điểm của $E$ có tọa độ thứ $i$ bằng $z$ và các tọa độ khác cho bởi $u$.

Cho $\pi$ là một mật độ xác suất trên $E$. Mật độ biên $\pi_{-i}(u) = \int \pi(u, z) \, \lambda_i(dz)$ của nó nhận giá trị trong $[0, \infty]$. Theo định lý Tonelli, nó đo được, và $\int \pi_{-i} \, d\lambda_{-i} = 1$. Vậy tập $N_i = \{u : \pi_{-i}(u) = 0 \text{ hoặc } \pi_{-i}(u) = \infty\}$ không mang khối lượng nào: trên phần thứ nhất của nó, hàm dưới dấu tích phân $\pi_{-i}$ bằng $0$, và phần thứ hai của nó là một tập có độ đo không đối với $\lambda_{-i}$. Cố định một mật độ xác suất $\nu_i$ trên $E_i$. [[conditional-density|Mật độ có điều kiện]] của tọa độ thứ $i$ là
$$ \pi_i(z \mid u) = \frac{\pi(u, z)}{\pi_{-i}(u)} \quad \text{với } u \notin N_i , \qquad \pi_i(z \mid u) = \nu_i(z) \quad \text{với } u \in N_i . $$ {#eq:mhgs-conditional}
Nó đo được theo $(u, z)$, và $\int \pi_i(z \mid u) \, \lambda_i(dz) = 1$ với mọi $u$. Vì $\pi(\{x : x_{-i} \in N_i\}) = \int_{N_i} \pi_{-i} \, d\lambda_{-i} = 0$, việc chọn $\nu_i$ không ảnh hưởng gì.

::: definition def:mhgs-gibbs-sampler (Hạch Gibbs) {lean="none: Mathlib has no Gibbs sampler"}
*Hạch Gibbs* $K_i$ của $\pi$ cho tọa độ thứ $i$ giữ nguyên $x_{-i}$ và rút tọa độ thứ $i$ từ phân phối có điều kiện của nó:
$$ K_i(x, B) = \int \mathbf{1}_B(x_{-i}, z) \, \pi_i(z \mid x_{-i}) \, \lambda_i(dz) , \qquad B \in \mathcal{E} . $$ {#eq:mhgs-gibbs-kernel}
Một **bộ lấy mẫu Gibbs** là một xích Markov mà các bước của nó được dựng từ các hạch $K_1, \ldots, K_d$.
:::

Theo định lý Tonelli, $x \mapsto K_i(x, B)$ đo được, nên $K_i$ là một hạch Markov. Có hai cách chuẩn để kết hợp các $K_i$.

::: definition def:mhgs-systematic-scan (Quét tuần tự) {lean="none: Mathlib has no Gibbs sampler"}
Bộ lấy mẫu Gibbs **quét tuần tự** có hạch $K = K_1 K_2 \cdots K_d$. Một bước, gọi là một *lượt quét*, cập nhật các tọa độ $1, 2, \ldots, d$ theo thứ tự này, mỗi tọa độ từ phân phối có điều kiện của nó khi biết các giá trị hiện tại của các tọa độ khác.
:::

::: definition def:mhgs-random-scan (Quét ngẫu nhiên) {lean="none: Mathlib has no Gibbs sampler"}
Cho $p_1, \ldots, p_d > 0$ với $p_1 + \cdots + p_d = 1$. Bộ lấy mẫu Gibbs **quét ngẫu nhiên** với các trọng số này có hạch $K = \sum_{i=1}^d p_i K_i$. Một bước chọn một tọa độ $i$ với xác suất $p_i$ và cập nhật nó.
:::

## Tính bất biến

::: proposition prop:mhgs-gibbs-invariant (Các bộ lấy mẫu Gibbs giữ π bất biến) {lean="none: Mathlib has no Gibbs sampler"}
Cho $\pi$ là một mật độ xác suất trên $E$.

1. Mỗi $K_i$ khả nghịch đối với $\pi$.
2. Quét tuần tự giữ $\pi$ bất biến, và quét ngẫu nhiên khả nghịch đối với $\pi$.
3. Cố định $u \in E_{-i}$. Trên thớ $\{u\} \times E_i$, hạch $K_i$ là hạch Metropolis-Hastings của mục tiêu $\pi_i(\cdot \mid u)$ với đề xuất $q(z, z') = \pi_i(z' \mid u)$. Xác suất chấp nhận của nó là $\alpha = 1$.
:::

::: proof
*Phần 1.* Cho $A, B \in \mathcal{E}$. Ta viết $x = (u, z)$ và dùng định lý Tonelli để lấy tích phân theo $z$, rồi theo $z'$, rồi theo $u$:
$$ \begin{aligned} &\int_A K_i(x, B) \, \pi(x) \, \lambda(dx) \\ &\quad = \int_{E_{-i}} \int_{E_i} \int_{E_i} \mathbf{1}_A(u, z) \, \mathbf{1}_B(u, z') \, \pi(u, z) \, \pi_i(z' \mid u) \, \lambda_i(dz') \, \lambda_i(dz) \, \lambda_{-i}(du) . \end{aligned} $$
Với $u \notin N_i$, @eq:mhgs-conditional cho $\pi(u, z) = \pi_{-i}(u) \pi_i(z \mid u)$, nên tích phân kép bên trong là
$$ \pi_{-i}(u) \int \mathbf{1}_A(u, z) \, \pi_i(z \mid u) \, \lambda_i(dz) \int \mathbf{1}_B(u, z') \, \pi_i(z' \mid u) \, \lambda_i(dz') . $$
Với $u \in N_i$ có $\pi_{-i}(u) = 0$, ta có $\pi(u, \cdot) = 0$ hầu khắp nơi, và tích phân bên trong bằng $0$. Phần còn lại của $N_i$ là một tập có độ đo không đối với $\lambda_{-i}$. Vậy toàn bộ biểu thức là tích phân theo $u \notin N_i$ của biểu thức vừa viết ở trên, và biểu thức này đối xứng theo $A$ và $B$. Đây là tính khả nghịch.

*Phần 2.* Theo Phần 1 và @prop:gssc-reversible-invariant, $\pi K_i = \pi$ với mỗi $i$. Khi đó $\pi K_1 K_2 = (\pi K_1) K_2 = \pi K_2 = \pi$, và bằng quy nạp $\pi K_1 \cdots K_d = \pi$. Với quét ngẫu nhiên, độ đo $\pi(dx) \sum_i p_i K_i(x, dy)$ là một tổng của các độ đo đối xứng, nên nó đối xứng.

*Phần 3.* Trên thớ, mật độ mục tiêu là $\pi_i(\cdot \mid u)$ và mật độ đề xuất $q(z, \cdot) = \pi_i(\cdot \mid u)$ không phụ thuộc vào $z$. Ở những nơi $\pi_i(z \mid u) q(z, z') > 0$, @eq:mhgs-alpha cho
$$ \alpha(z, z') = \min\Bigl( 1, \frac{\pi_i(z' \mid u) \, \pi_i(z \mid u)}{\pi_i(z \mid u) \, \pi_i(z' \mid u)} \Bigr) = 1 , $$
và ở những nơi khác $\alpha = 1$ theo quy ước. Vậy $r = 0$, và hạch Metropolis-Hastings @eq:mhgs-kernel là $q(z, z') \, \lambda_i(dz')$. Chuyển lên thớ, đây là @eq:mhgs-gibbs-kernel.
:::

Phần 3 nói rằng một bước cập nhật Gibbs là một đề xuất độc lập trên thớ, với chính mục tiêu làm đề xuất (@def:mhgs-independence-sampler). Theo @prop:mhgs-independence-form, trọng số $w = \pi_i / q$ là hằng số, nên mọi đề xuất đều được chấp nhận. Phần 3 không áp dụng @thm:mhgs-detailed-balance trên toàn bộ $E$, vì $K_i$ không có mật độ đối với $\lambda$: nó chỉ di chuyển một tọa độ. Phần 1 chứng minh tính khả nghịch một cách trực tiếp.

Cùng chứng minh đó dùng được cho mọi hạch chỉ di chuyển tọa độ thứ $i$ và khả nghịch đối với $\pi_i(\cdot \mid u)$ trên mỗi thớ. Với một bước Metropolis-Hastings trên thớ, đây là *Metropolis trong Gibbs*.

Nói chung, quét tuần tự không khả nghịch. Phép đảo thời gian của nó là phép quét $K_d \cdots K_1$ theo thứ tự ngược lại, và phép quét $K_1 \cdots K_d K_d \cdots K_1$ là khả nghịch (@exr:mhgs-palindrome).

## Phân phối chuẩn hai chiều

Cho $\pi$ là mật độ chuẩn tắc hai chiều với hệ số tương quan $\rho \in (-1, 1)$:
$$ \pi(x, y) = \frac{1}{2\pi \sqrt{1 - \rho^2}} \exp\Bigl( -\frac{x^2 - 2\rho x y + y^2}{2(1 - \rho^2)} \Bigr) . $$ {#eq:mhgs-bivariate}
Vì $x^2 - 2\rho x y + y^2 = (x - \rho y)^2 + (1 - \rho^2) y^2$, ta có $\pi(x, y) \propto \exp(-(x - \rho y)^2/(2(1 - \rho^2))) \exp(-y^2/2)$. Vậy khi biết $Y = y$, $X$ có phân phối chuẩn với kỳ vọng $\rho y$ và phương sai $1 - \rho^2$, và theo tính đối xứng, ta có kết quả tương tự khi đổi chỗ $x$ và $y$. Một lượt quét của quét tuần tự từ $(x, y)$ là
$$ x' = \rho y + \sqrt{1 - \rho^2} \, \xi_1 , \qquad y' = \rho x' + \sqrt{1 - \rho^2} \, \xi_2 , $$ {#eq:mhgs-gibbs-normal}
với $\xi_1, \xi_2$ chuẩn tắc độc lập. Mỗi bước thay đổi một tọa độ một lượng cỡ $\sqrt{1 - \rho^2}$, trong khi phân phối trải dài dọc theo đường chéo với độ lệch chuẩn $\sqrt{1 + \rho}$. Với $\rho = 0.99$, các bước có cỡ $0.141$, và phân phối có độ lệch chuẩn $1.411$ dọc theo đường chéo. Vậy xích cần nhiều lượt quét để đi qua hết phân phối (@fig:mhgs-gibbs-path). Mục 7.5 đo chính xác chi phí này.

::: figure fig:mhgs-gibbs-path {fig=c13-mhgs-gibbs-path width=0.9 panels=2}
Bộ lấy mẫu Gibbs quét tuần tự @eq:mhgs-gibbs-normal cho phân phối chuẩn hai chiều, từ $(-2.5, -2.5)$, qua $50$ lượt quét, với $\rho = 0.9$ (a) và $\rho = 0.99$ (b). Mỗi lượt quét thực hiện một bước đi ngang và một bước đi dọc. Các hình elip chứa $50$, $90$ và $99$ phần trăm khối lượng. Với $\rho = 0.99$, các bước đi ngắn, và quỹ đạo bò chậm dọc theo đường chéo.
:::

::: check chk:mhgs-gibbs

1. Với mật độ $\pi(x, y) = 2$ trên tam giác $\{0 < y < x < 1\}$, phân phối có điều kiện của $x$ khi biết $y$ là gì?
2. Quét ngẫu nhiên với $p_1 = 1$ và $p_2 = 0$ có phải là một bộ lấy mẫu Gibbs cho $\pi$ này theo nghĩa của @def:mhgs-random-scan không? Nó có hội tụ tới $\pi$ không?
3. Trong @eq:mhgs-gibbs-normal với $\rho = 0$, xích cần bao nhiêu lượt quét để đạt đúng $\pi$?
:::
