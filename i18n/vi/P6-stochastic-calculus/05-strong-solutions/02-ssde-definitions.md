---
title: Phương trình và nghiệm
source: content/P6-stochastic-calculus/05-strong-solutions/02-ssde-definitions.md
source_hash: "487a2e74"
translator: agent
reviewed_by: ""
---

Dữ liệu của một phương trình là hai hệ số: một độ trôi, làm trạng thái dịch chuyển, và một ma trận khuếch tán, biến $m$ thành phần của nhiễu thành chuyển động trong $\mathbb{R}^d$.

::: definition def:ssde-sde (Phương trình vi phân ngẫu nhiên)
Cho $b : [0, \infty) \times \mathbb{R}^d \to \mathbb{R}^d$ và $\sigma : [0, \infty) \times \mathbb{R}^d \to \mathbb{R}^{d \times m}$ là các hàm Borel. **Phương trình vi phân ngẫu nhiên** với độ trôi $b$ và hệ số khuếch tán $\sigma$ là
$$ dX_t = b(t, X_t) \, dt + \sigma(t, X_t) \, dB_t . $$ {#eq:ssde-sde}
Viết theo các thành phần, nó là $dX^i_t = b_i(t, X_t) \, dt + \sum_{j = 1}^m \sigma_{ij}(t, X_t) \, dB^j_t$ với $i = 1, \dots, d$.
:::

::: definition def:ssde-strong-solution (Nghiệm mạnh)
Cho $\xi$ là một vectơ ngẫu nhiên $\mathcal{F}_0$-đo được trong $\mathbb{R}^d$. Một **nghiệm mạnh** của @eq:ssde-sde xuất phát từ $\xi$ là một quá trình $X$ liên tục và thích nghi trong $\mathbb{R}^d$ với $X_0 = \xi$ sao cho, hầu chắc chắn, $\int_0^t \big( \lvert b(s, X_s) \rvert + \lvert \sigma(s, X_s) \rvert^2 \big) \, ds < \infty$ với mọi $t$, và
$$ X_t = \xi + \int_0^t b(s, X_s) \, ds + \int_0^t \sigma(s, X_s) \, dB_s \quad \text{với mọi } t \ge 0 . $$ {#eq:ssde-integral}
:::

Quá trình $s \mapsto \sigma_{ij}(s, X_s)$ đo được lũy tiến, vì nó là một hàm Borel của cặp liên tục và thích nghi $(s, X_s)$, và tính hữu hạn của $\int_0^t \sigma_{ij}(s, X_s)^2 \, ds$ chính là @eq:itoi-local-condition với $M = B^j$. Vậy tích phân ngẫu nhiên trong @eq:ssde-integral có các thành phần $\sum_j \int_0^t \sigma_{ij}(s, X_s) \, dB^j_s$, là các martingale địa phương liên tục, và $X$ là một semimartingale liên tục.

Từ "mạnh" nói đến các dữ liệu được cố định trước: không gian, bộ lọc, $B$ và $\xi$. Nhiều sách đòi hỏi thêm rằng $X$ thích nghi với bộ lọc đầy đủ hóa của $\xi$ và $B$; các nghiệm của Mục 5.3 có tính chất này. Chương 6 coi không gian và chuyển động Brown là một phần của nghiệm, và điều đó cho các nghiệm yếu. Phương trình $dX_t = \operatorname{sgn}(X_t) \, dB_t$ với $\operatorname{sgn}(0) = -1$ có các nghiệm yếu xuất phát từ $0$, nhưng không nghiệm nào trong số đó thích nghi với bộ lọc đầy đủ hóa của $B$.

::: definition def:ssde-pathwise-uniqueness (Tính duy nhất theo quỹ đạo)
Phương trình @eq:ssde-sde có **tính duy nhất theo quỹ đạo** nếu hai nghiệm mạnh $X$ và $X'$ bất kỳ trên cùng một không gian, với cùng một chuyển động Brown và cùng một giá trị ban đầu, là không phân biệt được: $\mathbb{P}(X_t = X'_t \text{ với mọi } t) = 1$.
:::

::: example ex:ssde-constant (Các hệ số hằng và các hệ số cộng tính)
Nếu $b$ và $\sigma$ là hằng số, thì @eq:ssde-integral trở thành $X_t = \xi + b t + \sigma B_t$. Đây là một chuyển động Brown có độ trôi với ma trận hiệp phương sai $\sigma \sigma^{\mathsf T}$, và là nghiệm duy nhất. Nếu chỉ $\sigma$ là hằng số và $b(t, x) = b(x)$ là Lipschitz, thì $Y = X - \sigma B$ giải phương trình vi phân thường $Y_t = \xi + \int_0^t b(Y_s + \sigma B_s) \, ds$, và định lý Picard về phương trình vi phân thường cho ta một nghiệm duy nhất trên từng quỹ đạo.
:::

::: check chk:ssde-definitions
1. $X_t = e^{B_t}$ giải phương trình nào có dạng @eq:ssde-sde, với $d = m = 1$?
2. Hai nghiệm mạnh $X$ và $X'$ thỏa mãn $\mathbb{P}(X_t = X'_t) = 1$ với mỗi $t$. Vì sao suy ra được $\mathbb{P}(X_t = X'_t \text{ với mọi } t) = 1$?
:::
