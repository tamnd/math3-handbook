---
title: "Hạch Metropolis-Hastings"
source: content/C13-monte-carlo-methods/07-metropolis-hastings-gibbs/02-mhgs-kernel.md
source_hash: "2eeba554"
translator: agent
reviewed_by: ""
---

Quả chuối của @sec:mhgs-opening chỉ đòi hỏi một điều: một hạch giữ bất biến một phân phối cho trước và chỉ cần các tỉ số của mật độ của phân phối đó. Mục này dựng hạch đó trên một không gian tổng quát và chứng minh rằng nó khả nghịch.

Cho $(E, \mathcal{E})$ là một không gian đo được với một độ đo σ-hữu hạn $\lambda$, chẳng hạn độ đo Lebesgue trên $\mathbb{R}^d$ hoặc độ đo đếm trên một tập đếm được. Trong chương này, mục tiêu $\pi$ là một xác suất trên $\mathcal{E}$ có mật độ đối với $\lambda$, và ta viết $\pi(x)$ cho mật độ này. Chương trình có thể chỉ biết $\pi(x)$ sai khác một thừa số hằng. Như trong Chương 6, các hạch là các hạch của @sec:gssc-kernels, và tính khả nghịch là tính khả nghịch của @def:gssc-reversible-kernel.

## Đề xuất và chấp nhận

::: definition def:mhgs-proposal-kernel (Hạch đề xuất) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Một **hạch đề xuất** là một hàm đo được $q : E \times E \to [0, \infty)$ sao cho $\int q(x, y) \, \lambda(dy) = 1$ với mọi $x \in E$. Hạch của nó là $Q(x, dy) = q(x, y) \, \lambda(dy)$.
:::

Theo định lý Tonelli, $x \mapsto Q(x, B) = \int \mathbf{1}_B(y) q(x, y) \, \lambda(dy)$ đo được với mỗi $B$, nên $Q$ là một hạch Markov.

::: definition def:mhgs-acceptance-probability (Xác suất chấp nhận) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
**Xác suất chấp nhận** của $\pi$ và $q$ là hàm $\alpha : E \times E \to [0, 1]$ với
$$ \alpha(x, y) = \begin{cases} \min\Bigl( 1, \dfrac{\pi(y) \, q(y, x)}{\pi(x) \, q(x, y)} \Bigr) & \text{nếu } \pi(x) q(x, y) > 0 , \\ 1 & \text{nếu } \pi(x) q(x, y) = 0 . \end{cases} $$ {#eq:mhgs-alpha}
:::

Một thừa số hằng của $\pi$ bị triệt tiêu trong tỉ số. Trong chương này chữ $\alpha$ luôn chỉ hàm này. Giá trị trên tập $\{\pi(x) q(x, y) = 0\}$ không ảnh hưởng đến định lý dưới đây, và lựa chọn $1$ là một quy ước.

::: definition def:mhgs-metropolis-hastings (Hạch Metropolis-Hastings) {lean="none: Mathlib has no Metropolis-Hastings kernel"}
**Hạch Metropolis-Hastings** của $\pi$ và $q$ là
$$ P(x, dy) = \alpha(x, y) \, q(x, y) \, \lambda(dy) + r(x) \, \delta_x(dy) , \qquad r(x) = 1 - \int \alpha(x, y) \, q(x, y) \, \lambda(dy) . $$ {#eq:mhgs-kernel}
Một xích Markov với hạch này là một [[metropolis-hastings-chain|xích Metropolis-Hastings]]. Một bước từ $x$ rút $Y$ từ $Q(x, \cdot)$ và một biến $U$ độc lập, đều trên $[0, 1)$. Nó đi tới $Y$ nếu $U < \alpha(x, Y)$, và nếu không thì ở lại $x$.
:::

Bước đi rơi vào một tập $B$ khi $Y \in B$ được chấp nhận, hoặc khi đề xuất bị loại bỏ và $x \in B$. Các biến cố này có các xác suất $\int_B \alpha q \, d\lambda$ và $r(x) \mathbf{1}_B(x)$, và đó là @eq:mhgs-kernel. Vì $0 \le \alpha \le 1$, ta có $0 \le r(x) \le 1$, nên $P(x, \cdot)$ là một xác suất. Số $r(x)$ là *xác suất loại bỏ* tại $x$. Mật độ $\alpha(x, \cdot) q(x, \cdot)$ cũng có thể đặt khối lượng gần $x$, nhưng khối lượng điểm tại $x$ chỉ đến từ các lần loại bỏ (@fig:mhgs-kernel).

::: figure fig:mhgs-kernel {fig=c13-mhgs-kernel width=0.85}
Một bước của xích Metropolis cho $\pi = \mathcal{N}(0, 1)$ với đề xuất $\mathcal{N}(x, 1)$ từ $x = 1$. Đường nét đứt là mật độ đề xuất $q(1, \cdot)$, và đường nét liền là phần được chấp nhận $\alpha(1, \cdot) q(1, \cdot)$. Hai đường trùng nhau trên $[-1, 1]$, nơi $\pi(y) \ge \pi(1)$. Thanh tại $x = 1$ là xác suất loại bỏ $r(1) = 0.2897$.
:::

## Cân bằng chi tiết

::: theorem thm:mhgs-detailed-balance (Hạch Metropolis-Hastings là khả nghịch) {lean="none: Mathlib has no Metropolis-Hastings kernel; the finite case is the Lean exercise of this chapter"}
Cho $\lambda$ là σ-hữu hạn, cho $\pi$ là một mật độ xác suất và $q$ là một hạch đề xuất đối với $\lambda$. Khi đó $\alpha$ và $r$ đo được, @eq:mhgs-kernel là một hạch Markov, và $P$ khả nghịch đối với $\pi$. Nói riêng, $\pi P = \pi$.
:::

::: proof
Kế hoạch gồm bốn bước.

1. Tính đo được của $\alpha$, của $r$ và của $P$, từ tính đo được của $\pi$ và $q$ và từ định lý Tonelli.
2. Phần ngoài đường chéo của $\pi(dx) P(x, dy)$ có mật độ $\min(\pi(x) q(x, y), \pi(y) q(y, x))$.
3. Mật độ này đối xứng, và phần trên đường chéo cũng vậy.
4. Cộng hai phần và dùng @prop:gssc-reversible-invariant.

*Bước 1.* Các hàm $a(x, y) = \pi(x) q(x, y)$ và $b(x, y) = \pi(y) q(y, x)$ đo được trên $E \times E$, vì là tích của các hàm đo được. Tập $G = \{a > 0\}$ đo được. Trên $G$, $\alpha = \min(1, b/a)$ là một hàm đo được, và $\alpha = 1$ trên phần bù. Vậy $\alpha = \mathbf{1}_G \min(1, b/a) + \mathbf{1}_{G^c}$ đo được, trong đó ta hiểu $b/a$ là $0$ ngoài $G$. Hàm $\alpha q$ đo được và không âm. Vì $\lambda$ là σ-hữu hạn, định lý Tonelli cho thấy $x \mapsto \int_B \alpha(x, y) q(x, y) \, \lambda(dy)$ đo được với mỗi $B \in \mathcal{E}$. Với $B = E$, điều này cho tính đo được của $r$. Vậy $x \mapsto P(x, B)$ đo được, và $P$ là một hạch Markov.

*Bước 2.* Cho $h(x, y) = \pi(x) q(x, y) \alpha(x, y)$. Ta khẳng định rằng
$$ h(x, y) = \min\bigl( \pi(x) q(x, y), \; \pi(y) q(y, x) \bigr) \quad \text{với mọi } x, y \in E . $$ {#eq:mhgs-min}
Nếu $a(x, y) > 0$, thì $h = a \min(1, b/a) = \min(a, b)$. Nếu $a(x, y) = 0$, thì $h = 0$, và $\min(a, b) = 0$ vì $b \ge 0$. Vậy các điểm có $\pi(x) q(x, y) = 0$, nơi $\alpha = 1$ theo quy ước, không đóng góp gì vào vế nào.

*Bước 3.* Cho $A, B \in \mathcal{E}$. Theo @eq:mhgs-kernel,
$$ \int_A P(x, B) \, \pi(x) \lambda(dx) = \int_A \int_B h(x, y) \, \lambda(dy) \, \lambda(dx) + \int_{A \cap B} r(x) \pi(x) \, \lambda(dx) . $$
Theo @eq:mhgs-min, $h(x, y) = h(y, x)$. Theo định lý Tonelli, ta được đổi thứ tự của hai tích phân, và số hạng thứ nhất trở thành $\int_B \int_A h(y, x) \, \lambda(dx) \, \lambda(dy)$. Sau khi đổi tên $x$ và $y$ cho nhau, đây là số hạng thứ nhất với $A$ và $B$ đổi chỗ. Số hạng thứ hai chỉ phụ thuộc vào $A \cap B = B \cap A$.

*Bước 4.* Vậy vế trái đối xứng theo $A$ và $B$, và $P$ khả nghịch đối với $\pi$. Theo @prop:gssc-reversible-invariant, $\pi P = \pi$.
:::

Chứng minh chỉ dùng một tính chất của $\alpha$: hàm $h$ đối xứng. Mọi hàm $a$ mà $\pi(x) q(x, y) a(x, y)$ đối xứng theo $x$ và $y$ đều cho một hạch khả nghịch. @sec:mhgs-peskun chỉ ra rằng lựa chọn @eq:mhgs-alpha là tốt nhất trong số đó. Trên một tập hữu hạn với $q$ đối xứng, định lý này là @thm:metropolis-stationary của P1, định lý mà ở đây ta chỉ so sánh.

Tính khả nghịch chỉ cho tính bất biến. Nếu $q(x, y) = 0$ mỗi khi $x$ và $y$ nằm ở hai nửa khác nhau của $E$, thì xích không bao giờ rời nửa của nó, mặc dù $\pi$ bất biến. Mục 7.3 cho các điều kiện để xích đến được mọi tập.

## Khi không có mật độ

Không phải đề xuất nào cũng có mật độ đối với một độ đo mà đối với nó $\pi$ cũng có mật độ. Một đề xuất chỉ thay đổi một tọa độ, hoặc một đề xuất trên một không gian các đường cong, là những ví dụ. Tierney đã tìm ra dạng tổng quát.

::: theorem thm:mhgs-tierney (Hạch Metropolis-Hastings tổng quát) {lean="none: stated without proof; Mathlib has no Metropolis-Hastings kernel"}
Cho $\pi$ là một xác suất và $Q$ là một hạch Markov trên $(E, \mathcal{E})$. Cho $\mu(dx, dy) = \pi(dx) Q(x, dy)$, và cho $\mu^{T}$ là ảnh của nó qua $(x, y) \mapsto (y, x)$. Tồn tại một tập đối xứng $R \in \mathcal{E} \otimes \mathcal{E}$ sao cho $\mu$ và $\mu^{T}$ liên tục tuyệt đối lẫn nhau trên $R$ và kỳ dị lẫn nhau trên $R^c$. Tồn tại một phiên bản $\varrho$ của mật độ $d\mu/d\mu^{T}$ trên $R$ với $0 < \varrho < \infty$ và $\varrho(x, y) = 1/\varrho(y, x)$. Với một hàm đo được $a : E \times E \to [0, 1]$, cho $P(x, dy) = a(x, y) Q(x, dy) + s(x) \delta_x(dy)$ với $s(x) = 1 - \int a(x, y) \, Q(x, dy)$. Khi đó $P$ khả nghịch đối với $\pi$ khi và chỉ khi

1. $a = 0$ hầu khắp nơi theo $\mu$ trên $R^c$, và
2. $a(x, y) \varrho(x, y) = a(y, x)$ hầu khắp nơi theo $\mu$ trên $R$.

Hàm $a(x, y) = \min(1, \varrho(y, x))$ trên $R$ và $a = 0$ trên $R^c$ thỏa mãn cả hai điều kiện.
:::

Đây là Mệnh đề 1 và Định lý 2 trong bài báo ngắn của Tierney [@tierney1998]; ở đây ta không chứng minh nó. Khi có mật độ, $R$ là tập nơi $\pi(x) q(x, y)$ và $\pi(y) q(y, x)$ cùng dương, và ở đó $\varrho(x, y) = \pi(x) q(x, y) / (\pi(y) q(y, x))$. Ngoài $R$, hàm $\alpha$ của ta bằng $0$ tại những nơi $\pi(x) q(x, y) > 0 = \pi(y) q(y, x)$, và nó chỉ bằng $1$ trên một tập có độ đo không đối với $\mu$. Vậy @eq:mhgs-alpha trùng với lựa chọn của Tierney, sai khác một tập có độ đo không đối với $\mu$.

::: check chk:mhgs-kernel

1. Cho $q(x, y) = q(y, x)$. Chỉ ra rằng $\alpha(x, y) = \min(1, \pi(y)/\pi(x))$ khi $\pi(x) > 0$.
2. Cho $\pi(x) > 0$ và $\pi(y) = 0$. $\alpha(x, y)$ bằng bao nhiêu, và xích có thể đi từ $x$ tới $y$ không?
3. Vì sao chứng minh của @thm:mhgs-detailed-balance không cần quan tâm đến tập nơi $\pi(x) = 0$?
:::
