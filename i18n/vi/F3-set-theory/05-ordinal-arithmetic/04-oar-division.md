---
title: Phép trừ và phép chia
source: content/F3-set-theory/05-ordinal-arithmetic/04-oar-division.md
source_hash: "dbbd884e"
translator: agent
reviewed_by: ""
---

Phép cộng và phép nhân không giao hoán, nên phép trừ và phép chia có hai phía. Ở bên trái chúng hoạt động như với số tự nhiên. Ở bên phải chúng không còn đúng. Mục này chứng minh các dạng bên trái, mà dạng chuẩn của mục tiếp theo cần đến.

## Phép trừ và phép chia bên trái

::: theorem thm:oar-division (Phép trừ và phép chia)
Cho $\alpha$ và $\gamma$ là các số thứ tự.

1. Nếu $\alpha \le \gamma$, có đúng một số thứ tự $\beta$ với $\alpha + \beta = \gamma$.
2. Nếu $\beta > 0$, có đúng một số thứ tự $q$ và một số thứ tự $r$ với

$$
\alpha = \beta \cdot q + r \quad \text{và} \quad r < \beta .
$$ {#eq:oar-division}
:::

::: proof
1. Đặt $D = \{\xi : \alpha \le \xi < \gamma\}$ với thứ tự của $\gamma$, và $\beta = \operatorname{type}(D)$. Tập $\gamma$ là $\alpha$ theo sau bởi $D$, nên nó đẳng cấu với $\alpha \oplus D$, và $\gamma = \alpha + \beta$ theo @prop:oar-add-type. Nếu cũng có $\alpha + \beta' = \gamma$, thì $\beta' = \beta$ theo luật giản ước bên trái, phần 4 của @prop:oar-add-laws.
2. Đặt $S = \{\xi : \beta \cdot \xi \le \alpha\}$. Nó chứa $0$. Vì $\beta \ge 1$, phần 6 của @prop:oar-mul-laws cho $\xi = 1 \cdot \xi \le \beta \cdot \xi$, nên mỗi phần tử của $S$ nhiều nhất là $\alpha$, và $S$ là một tập. Đặt $q = \sup S$. Theo phần 8 của @prop:oar-mul-laws, $\beta \cdot q = \sup \{\beta \cdot \xi : \xi \in S\} \le \alpha$, nên $q \in S$ và $q$ là phần tử lớn nhất của $S$. Theo phần 1 có một $r$ với $\beta \cdot q + r = \alpha$. Nếu $r \ge \beta$, thì $\alpha \ge \beta \cdot q + \beta = \beta \cdot (q + 1)$, và $q + 1 \in S$, điều này sai. Vậy $r < \beta$.

Về tính duy nhất, cho $\beta \cdot q + r = \beta \cdot q' + r'$ với $r, r' < \beta$, và giả sử $q < q'$. Khi đó $q + 1 \le q'$, và

$$
\beta \cdot q' + r' \ge \beta \cdot (q + 1) = \beta \cdot q + \beta > \beta \cdot q + r ,
$$

theo các phần 3 và 4 của @prop:oar-mul-laws và các phần 3 và 6 của @prop:oar-add-laws. Đây là một mâu thuẫn. Vậy $q = q'$, và khi đó $r = r'$ theo luật giản ước bên trái.
:::

::: lean thm:oar-division
:::

Ta viết $\gamma - \alpha$ cho số $\beta$ của phần 1, và gọi $q$ và $r$ là thương và số dư của $\alpha$ chia cho $\beta$. Mathlib viết chúng là $\alpha / \beta$ và $\alpha \mathbin{\%} \beta$.

::: example ex:oar-division (Phép chia)
1. Chia $\alpha = \omega^2 + \omega \cdot 3 + 5$ cho $\omega$. Theo luật phân phối bên trái $\omega \cdot (\omega + 3) = \omega^2 + \omega \cdot 3$, nên $\alpha = \omega \cdot (\omega + 3) + 5$, với thương $\omega + 3$ và số dư $5 < \omega$.
2. Chia $\omega^2 + 5$ cho $\omega \cdot 2$. Ở đây $\omega \cdot 2 \cdot \omega = \omega \cdot (2 \cdot \omega) = \omega^2$, nên thương là $\omega$ và số dư là $5$.
3. Trừ bên trái: $\omega \cdot 2 - \omega = \omega$, và $(\omega + 5) - 3 = \omega + 5$, vì $3 + (\omega + 5) = \omega + 5$.
:::

## Phía bên phải không còn đúng

Phép trừ bên phải tìm $\xi$ với $\xi + \alpha = \gamma$. Nó không có nghiệm khi $\alpha = 1$ và $\gamma = \omega$: một số thứ tự $\xi + 1$ là một số thứ tự kế tiếp, còn $\omega$ là một giới hạn. Phép chia bên phải tìm $\xi$ với $\xi \cdot \beta = \alpha$. Với $\beta = 2$ và $\alpha = \omega$ thì không có nghiệm: $\xi \cdot 2 = \xi + \xi$ là một số tự nhiên khi $\xi$ là số tự nhiên, và ít nhất là $\omega \cdot 2$ khi $\xi \ge \omega$. Phần 3 của ví dụ cho thấy thêm một khác biệt với số tự nhiên: $(\omega + 5) - 3$ không nhỏ hơn $\omega + 5$.

::: check chk:oar-division
1. Tìm thương và số dư của $\omega \cdot 7 + 4$ chia cho $\omega \cdot 2$, và của $\omega^3$ chia cho $\omega + 1$.
2. Tính $\omega^2 - \omega$ và $(\omega^2 + \omega) - \omega^2$.
3. Có số thứ tự $\xi$ nào với $\xi + \omega = \omega^2$ không? Có số nào với $\xi + 1 = \omega^2$ không?
:::
