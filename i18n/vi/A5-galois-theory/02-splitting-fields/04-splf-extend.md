---
title: Mở rộng các đẳng cấu
source: content/A5-galois-theory/02-splitting-fields/04-splf-extend.md
source_hash: "b35f6c40"
translator: agent
reviewed_by: ""
---

@sec:splf-roots đã tìm được một đẳng cấu $\mathbb{Q}(\theta) \to \mathbb{Q}(\omega\theta)$ gửi $\theta = \sqrt[3]{2}$ tới $\omega\theta$. Nó giữ cố định $\mathbb{Q}$ và chuyển một nghiệm của $x^3 - 2$ tới một nghiệm khác. Mục này làm cho phép dựng đó trở nên tổng quát. Nó bắt đầu với một đẳng cấu $\sigma \colon K \to K'$ của các trường cơ sở, không nhất thiết là ánh xạ đồng nhất.

## Đa thức và đẳng cấu

Cho $\sigma \colon K \to K'$ là một đẳng cấu trường. Với $f = \sum a_i x^i \in K[x]$ đặt
$$ f^\sigma = \sum \sigma(a_i)\, x^i \in K'[x] . $$
Ánh xạ $f \mapsto f^\sigma$ là đồng cấu vành $K[x] \to K'[x]$ mở rộng $\sigma$ và gửi $x$ tới $x$ (A4, @prop:pring-universal). Nghịch đảo của nó là $g \mapsto g^{\sigma^{-1}}$, nên nó là một đẳng cấu vành. Nó giữ nguyên bậc và hệ số cao nhất, và nó gửi các đa thức bất khả quy tới các đa thức bất khả quy, vì một phân tích của $f^\sigma$ kéo ngược về một phân tích của $f$. Khi $\sigma$ là ánh xạ đồng nhất, $f^\sigma = f$.

::: theorem thm:splf-extension (Mở rộng một đẳng cấu tới một mở rộng đơn)
Cho $\sigma \colon K \to K'$ là một đẳng cấu trường. Cho $\alpha$ đại số trên $K$ với đa thức tối tiểu $m$, và cho $\alpha'$ là một nghiệm của $m^\sigma$ trong một mở rộng của $K'$. Khi đó có đúng một đẳng cấu
$$ \tau \colon K(\alpha) \to K'(\alpha') $$
với $\tau(c) = \sigma(c)$ với $c \in K$ và $\tau(\alpha) = \alpha'$. Hơn nữa, cho $M$ là một mở rộng của $K'$. Các đồng cấu $K(\alpha) \to M$ trùng với $\sigma$ trên $K$ tương ứng một đối một với các nghiệm phân biệt của $m^\sigma$ trong $M$. Vậy có nhiều nhất $\deg m = [K(\alpha) : K]$ đồng cấu như vậy.
:::

::: proof
Đa thức $m^\sigma$ là monic và bất khả quy, và nó có nghiệm $\alpha'$. Vậy nó là đa thức tối tiểu của $\alpha'$ trên $K'$ (@prop:fext-minpoly-unique). Bây giờ hợp ba đẳng cấu:
$$ K(\alpha) \longrightarrow K[x]/(m) \longrightarrow K'[x]/(m^\sigma) \longrightarrow K'(\alpha') . $$
Đẳng cấu thứ nhất là nghịch đảo của $f + (m) \mapsto f(\alpha)$, và đẳng cấu thứ ba là $g + (m^\sigma) \mapsto g(\alpha')$ (@thm:fext-simple-structure). Đẳng cấu ở giữa là $f + (m) \mapsto f^\sigma + (m^\sigma)$. Nó được định nghĩa tốt và là song ánh vì $f \mapsto f^\sigma$ là một đẳng cấu vành ánh xạ iđêan $(m)$ lên $(m^\sigma)$. Hợp thành $\tau$ gửi $c \in K$ tới $\sigma(c)$ và $\alpha$ tới $\alpha'$.

Mọi phần tử của $K(\alpha)$ có dạng $\sum_{i<n} c_i\alpha^i$ với $c_i \in K$. Một đồng cấu $\rho$ trùng với $\sigma$ trên $K$ gửi nó tới $\sum \sigma(c_i)\rho(\alpha)^i$. Vậy giá trị $\rho(\alpha)$ xác định $\rho$, và điều này chứng minh rằng $\tau$ là duy nhất. Giá trị đó là một nghiệm của $m^\sigma$, vì $0 = \rho(m(\alpha)) = m^\sigma(\rho(\alpha))$. Ngược lại, mỗi nghiệm $\alpha'$ của $m^\sigma$ trong $M$ cho một đồng cấu như vậy, theo phần thứ nhất. Vậy các đồng cấu tương ứng với các nghiệm phân biệt của $m^\sigma$ trong $M$, và có nhiều nhất $\deg m^\sigma = \deg m$ nghiệm.
:::

::: lean thm:splf-extension
:::

@fig:splf-extend vẽ định lý dưới dạng một hình vuông. Các đường thẳng đứng là các phép nhúng bao hàm, và các mũi tên nằm ngang là $\sigma$ ở dưới và mở rộng $\tau$ của nó ở trên.

::: figure fig:splf-extend {fig=a5-splf-extend width=0.8}
Mở rộng $\sigma \colon K \to K'$ tới $\tau \colon K(\alpha) \to K'(\alpha')$. Đa thức tối tiểu $m$ của $\alpha$ đi tới $m^\sigma$, và $\alpha$ có thể đi tới một nghiệm $\alpha'$ bất kỳ của $m^\sigma$. Mỗi lựa chọn $\alpha'$ cho đúng một $\tau$.
:::

::: example ex:splf-cbrt2-embeddings (Ba ánh xạ đi ra từ Q(∛2))
Cho $K = K' = \mathbb{Q}$, $\sigma$ là ánh xạ đồng nhất, $\alpha = \theta = \sqrt[3]{2}$ và $M = \mathbb{C}$. Đa thức $m^\sigma = x^3 - 2$ có ba nghiệm phân biệt trong $\mathbb{C}$, nên có đúng ba đồng cấu $\mathbb{Q}(\theta) \to \mathbb{C}$. Chúng gửi $\theta$ tới $\theta$, $\omega\theta$ và $\omega^2\theta$. Chỉ đồng cấu thứ nhất có ảnh nằm trong $\mathbb{R}$. Với $M = \mathbb{R}$ có một đồng cấu, vì $x^3 - 2$ có một nghiệm thực.
:::

::: example ex:splf-sqrt2-sqrt3-extend (Mở rộng một phép liên hợp)
Cho $K = K' = \mathbb{Q}(\sqrt 2)$ và cho $\sigma$ là phép liên hợp $a + b\sqrt 2 \mapsto a - b\sqrt 2$. Nó là một đẳng cấu, vì $\sqrt 2$ và $-\sqrt 2$ đều là nghiệm của $x^2 - 2$ (@thm:splf-extension trên $\mathbb{Q}$). Đa thức tối tiểu của $\sqrt 3$ trên $K$ là $x^2 - 3$, vì $\sqrt 3 \notin \mathbb{Q}(\sqrt 2)$, và $(x^2 - 3)^\sigma = x^2 - 3$. Các nghiệm $\pm\sqrt 3$ của nó cho hai mở rộng của $\sigma$ tới $\mathbb{Q}(\sqrt 2, \sqrt 3)$:
$$ \sqrt 2 \mapsto -\sqrt 2, \ \sqrt 3 \mapsto \sqrt 3 \qquad\text{và}\qquad \sqrt 2 \mapsto -\sqrt 2, \ \sqrt 3 \mapsto -\sqrt 3 . $$
Cùng với hai mở rộng của ánh xạ đồng nhất của $K$, ta có bốn ánh xạ $\mathbb{Q}(\sqrt 2, \sqrt 3) \to \mathbb{Q}(\sqrt 2, \sqrt 3)$ giữ cố định $\mathbb{Q}$. @sec:splf-automorphisms chỉ ra rằng không có ánh xạ nào khác.
:::

::: pitfall pit:splf-root-of-image (Ảnh phải là một nghiệm của đa thức ảnh)
Nghiệm $\alpha'$ phải là một nghiệm của $m^\sigma$, không phải của $m$. Cho $K = \mathbb{Q}(\sqrt 2)$, $\sigma$ là phép liên hợp, và $\alpha$ là một nghiệm của $m = x^2 - \sqrt 2$. Khi đó $m^\sigma = x^2 + \sqrt 2$. Một mở rộng của $\sigma$ phải gửi $\alpha$ tới một căn bậc hai của $-\sqrt 2$, không phải tới $\pm\alpha$. Gửi $\alpha \mapsto \alpha$ sẽ cho $\sigma(\sqrt 2) = \sigma(\alpha^2) = \alpha^2 = \sqrt 2$, một mâu thuẫn.
:::

::: check chk:splf-extend
1. Có bao nhiêu đồng cấu $\mathbb{Q}(\sqrt[4]{2}) \to \mathbb{C}$? Có bao nhiêu đồng cấu có ảnh nằm trong $\mathbb{R}$?
2. Cho $\sigma$ là phép liên hợp phức trên $\mathbb{C}$ và $f = x^2 - ix - 1$. Tính $f^\sigma$.
3. Có bao nhiêu đồng cấu $\mathbb{F}_4 \to \mathbb{F}_4$ giữ cố định $\mathbb{F}_2$?
:::
