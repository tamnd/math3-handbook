---
title: "Phương trình hàm để ngỏ điều gì"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/01-anzf-opening.md
source_hash: "0a155774"
translator: agent
reviewed_by: ""
---

Chương trình của chương này tính $|\zeta(\sigma + it)|$ trên ba đường thẳng đứng.

| $t$ | $\sigma = 2$ | $\sigma = \frac12$ | $\sigma = -1$ | $(t/2\pi)^{3/2}$ |
|---|---|---|---|---|
| $10$ | $1.2006$ | $1.5492$ | $2.4226$ | $2.0078$ |
| $100$ | $1.1920$ | $2.6927$ | $75.6882$ | $63.4936$ |
| $1000$ | $0.9597$ | $0.9978$ | $1926.8716$ | $2007.8451$ |

Cột đầu luôn ở gần $1$. Với $\sigma = 2$, mỗi số hạng của chuỗi có $|n^{-s}| = n^{-2}$, nên $|\zeta(2 + it)| \le \zeta(2) = 1.6449\ldots$ [[euler-product|Tích Euler]] cho một cận dưới. Mỗi thừa số có $|1 - p^{-s}|^{-1} \ge (1 + p^{-2})^{-1}$, và tích của các số này là $\zeta(4)/\zeta(2) = 0.6579\ldots$, vì $(1 + p^{-2})^{-1} = (1 - p^{-2})/(1 - p^{-4})$.

Cột thứ ba tăng như cột cuối cùng, và lý do là phương trình hàm. Cột ở giữa không cho thấy quy luật nào. Chương này nói về cột đó.

## Phương trình hàm dưới dạng một thừa số

Thay $s$ bởi $1 - s$ trong @eq:gz-asymmetric. Khi đó
$$ \zeta(s) = X(s) \, \zeta(1 - s) , \qquad X(s) = 2 (2\pi)^{s - 1} \sin\Big( \frac{\pi s}{2} \Big) \Gamma(1 - s) . $$ {#eq:anzf-factor}
Dạng đối xứng @eq:gz-functional-equation cho cùng thừa số đó dưới một dạng khác,
$$ X(s) = \pi^{s - 1/2} \, \frac{\Gamma\big( \frac{1 - s}{2} \big)}{\Gamma\big( \frac s2 \big)} , $$ {#eq:anzf-factor-symmetric}
và nó cho thấy rằng $X(s) X(1 - s) = 1$.

::: example ex:anzf-minus-one (Một giá trị ở bên trái)
Tại $s = -1$, thừa số là $X(-1) = 2 (2\pi)^{-2} \sin(-\frac\pi2) \, \Gamma(2) = -\frac{1}{2\pi^2}$. Vậy $\zeta(-1) = -\frac{1}{2\pi^2} \cdot \frac{\pi^2}{6} = -\frac1{12}$. Trên đường $\sigma = -1$, thừa số $|\zeta(2 - it)|$ luôn nằm giữa $0.65$ và $1.65$. Vậy cột thứ ba cho thấy độ lớn của $X(-1 + it)$. Mục 2.4 chứng minh rằng độ lớn này gần với $(t/2\pi)^{3/2}$.
:::

Vậy với $\sigma > 1$ ta có chuỗi, và với $\sigma < 0$ ta có @eq:anzf-factor. Trong dải ở giữa, cả $s$ và $1 - s$ đều nằm ngoài nửa mặt phẳng của chuỗi.

## Dải tới hạn và các không điểm của nó

::: definition def:anzf-critical-strip (Dải tới hạn, đường tới hạn)
**Dải tới hạn** là tập các $s$ với $0 < \operatorname{Re} s < 1$. **Đường tới hạn** là đường thẳng $\operatorname{Re} s = \frac12$. Các số $-2, -4, -6, \dots$ là các **không điểm tầm thường** của $\zeta$. Một không điểm của $\zeta$ trong dải tới hạn là một **không điểm không tầm thường**, và nó được viết là $\rho = \beta_\rho + i\gamma_\rho$.
:::

Đây là tất cả các không điểm, và N5, Mục 12.7 có phần lớn chứng minh. Ta gom lại trong một mệnh đề.

::: proposition prop:anzf-zeros (Các không điểm nằm ở đâu)
1. Các không điểm của $\zeta$ nằm ngoài dải tới hạn là các không điểm tầm thường, và mỗi không điểm này là đơn.
2. Nếu $\rho$ là một không điểm không tầm thường, thì $\bar\rho$, $1 - \rho$ và $1 - \bar\rho$ là các không điểm không tầm thường có cùng cấp.
:::

::: proof
Với $\sigma > 1$ không có không điểm nào theo @thm:gz-euler-product, và với $\sigma = 1$ không có không điểm nào theo @thm:gz-no-zeros-line. Cho $\sigma \le 0$ và $s \neq 0$. Trong @eq:anzf-factor, số $1 - s$ có phần thực $1 - \sigma \ge 1$ và khác $1$. Vậy $\zeta(1 - s)$ hữu hạn và khác $0$, và $\Gamma(1 - s)$ hữu hạn và khác $0$ theo @cor:gz-gamma-no-zeros. Do đó $\zeta(s) = 0$ khi và chỉ khi $\sin\frac{\pi s}{2} = 0$, tức là tại $s = -2, -4, \dots$, và các không điểm của hàm sin là đơn. Tại $s = 0$, giá trị là $\zeta(0) = -\frac12$.

Với phần thứ hai, $\overline{\zeta(\bar s)}$ và $\zeta(s)$ chỉnh hình với $s \neq 1$ và trùng nhau với $s > 1$, nên chúng bằng nhau. Điều này cho $\bar\rho$ cùng với cấp của nó. Trong dải tới hạn, $X(s)$ chỉnh hình và khác $0$, vì ở đó $\sin\frac{\pi s}{2} \neq 0$ và $\Gamma(1 - s)$ hữu hạn và khác $0$. Vậy $\zeta(s)$ và $\zeta(1 - s)$ có các không điểm cùng cấp tại $\rho$.
:::

Trong @fig:anzf-opening, mọi không điểm trong dải đều nằm trên đường tới hạn. Ở đó $1 - \bar\rho = \rho$, nên mỗi không điểm chỉ kéo theo một không điểm khác. Một không điểm nằm ngoài đường này sẽ kéo theo ba không điểm khác. [[riemann-hypothesis|Giả thuyết Riemann]] nói rằng điều này không xảy ra. Không chỗ nào trong chương này giả sử giả thuyết đó.

::: check chk:anzf-opening
1. Hãy tìm $\zeta(-3)$ từ $\zeta(4) = \frac{\pi^4}{90}$ và @eq:anzf-factor.
2. Giả sử $0.7 + 100i$ là một không điểm của $\zeta$. Khi đó có ba không điểm nào khác?
3. Vì sao @eq:anzf-factor không cho một cận nào của $\zeta(\frac12 + it)$?
:::
