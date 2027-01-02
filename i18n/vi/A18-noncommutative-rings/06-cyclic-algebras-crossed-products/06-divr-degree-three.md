---
title: "Một đại số chia bậc ba trên trường số hữu tỉ"
source: content/A18-noncommutative-rings/06-cyclic-algebras-crossed-products/06-divr-degree-three.md
source_hash: "faa91e24"
translator: agent
reviewed_by: ""
---

Ta chứng minh các sự kiện về trường bậc ba của @sec:divr-opening, và ta chỉ ra rằng $2$ và $4$ không phải là chuẩn từ trường này. Vậy đại số với $u^3 = 2$ là một đại số chia.

## Trường bậc ba

Cho $f(X) = X^3 + X^2 - 2X - 1$, như trong @eq:divr-cubic. Đa thức này bất khả quy trên $\mathbb{Q}$. Theo A4, @thm:irrt-degree-three, một đa thức bậc ba bất khả quy khi nó không có nghiệm, nên ta tìm các nghiệm hữu tỉ. Cho $p/q$ là một nghiệm ở dạng tối giản với $q > 0$. Khi đó $p^3 + p^2 q - 2 p q^2 - q^3 = 0$. Vậy $q$ chia hết $p^3$ và $p$ chia hết $q^3$, và $p = \pm 1$, $q = 1$. Nhưng $f(1) = -1$ và $f(-1) = 1$.

Cho $K = \mathbb{Q}[X]/(f)$ và cho $\theta$ là lớp của $X$. Khi đó $K$ là một trường có cơ sở $1, \theta, \theta^2$ trên $\mathbb{Q}$. Khai triển trực tiếp cho
$$ f(X^2 - 2) = X^6 - 5X^4 + 6X^2 - 1 = f(X) \, (X^3 - X^2 - 2X + 1) . $$
Vậy $f(\theta^2 - 2) = 0$, và $\sigma(g(\theta)) = g(\theta^2 - 2)$ là một đồng cấu vành $\sigma : K \to K$ được xác định tốt. Đồng cấu này là đơn ánh, vì $K$ là một trường, và do đó nó là toàn ánh, vì $K$ hữu hạn chiều trên $\mathbb{Q}$. Trong @ex:divr-opening-powers, ta đã tìm được $\sigma^2(\theta) = 1 - \theta - \theta^2$, và
$$ \sigma^3(\theta) = 1 - (\theta^2 - 2) - (\theta^2 - 2)^2 = -\theta^4 + 3\theta^2 - 1 = \theta , $$
với $\theta^4 = 3\theta^2 - \theta - 1$. Vậy $\sigma^3 = 1$ và $\sigma \neq 1$, và $\sigma$ có cấp $3$. Cho $G = \{1, \sigma, \sigma^2\}$. Trường cố định $F$ của $G$ chứa $\mathbb{Q}$, và $[K : F] = 3$ theo @thm:divr-artin. Vì $[K : \mathbb{Q}] = 3$, công thức tháp cho $F = \mathbb{Q}$. Ba nghiệm $\theta, \sigma(\theta), \sigma^2(\theta)$ của $f$ trong $K$ đôi một khác nhau, nên
$$ f(X) = (X - \theta)(X - \sigma\theta)(X - \sigma^2\theta) , \qquad N(\theta) = 1 , \quad \operatorname{Tr}(\theta) = -1 . $$

Trong $\mathbb{R}$, các nghiệm của $f$ là $\theta_j = 2\cos(2\pi j/7)$ với $j = 1, 2, 3$ (@exr:divr-seventh-roots). Quy tắc $\theta \mapsto \theta^2 - 2$ là công thức nhân đôi góc $4\cos^2 x - 2 = 2\cos 2x$. @fig:divr-cubic cho thấy các nghiệm và cách quy tắc này di chuyển chúng.

::: figure fig:divr-cubic {fig=a18-divr-cubic width=0.85}
Đồ thị của $f(X) = X^3 + X^2 - 2X - 1$ với các nghiệm $\theta_1 \approx 1.247$, $\theta_2 \approx -0.445$ và $\theta_3 \approx -1.802$. Ánh xạ $x \mapsto x^2 - 2$ đưa $\theta_1$ tới $\theta_2$, $\theta_2$ tới $\theta_3$ và $\theta_3$ tới $\theta_1$.
:::

## Chuẩn và các lũy thừa của hai

Với một số hữu tỉ $x$ khác không, cho $v_2(x)$ là số mũ của $2$ trong $x$: nếu $x = 2^k p / q$ với các số nguyên lẻ $p, q$, thì $v_2(x) = k$. Khi đó $v_2(xy) = v_2(x) + v_2(y)$.

::: proposition prop:divr-degree-three (Một đại số chia bậc ba) {lean="none: Mathlib has no cyclic algebras"}
Cho $K = \mathbb{Q}(\theta)$ và $\sigma$ như ở trên.

1. Với mỗi $a \in K^\times$, số $v_2(N(a))$ là một bội của $3$.
2. Các số $2$ và $4$ không phải là chuẩn, và $(K/\mathbb{Q}, \sigma, 2)$ là một đại số chia.
:::

::: proof
Cho $\mathbb{Z}[\theta] = \mathbb{Z} + \mathbb{Z}\theta + \mathbb{Z}\theta^2$. Đây là một vành, vì $\theta^3 = 1 + 2\theta - \theta^2$, và $\sigma$ đưa vành này vào chính nó, vì $\sigma(\theta) = \theta^2 - 2$. Vậy với $\alpha \in \mathbb{Z}[\theta]$, chuẩn $N(\alpha) = \alpha \, \sigma(\alpha) \, \sigma^2(\alpha)$ nằm trong $\mathbb{Z}[\theta] \cap \mathbb{Q} = \mathbb{Z}$.

*Đưa về tọa độ nguyên.* Cho $a \in K^\times$. Ta nhân các tọa độ của $a$ với một mẫu số chung, rồi chia cho ước chung lớn nhất của các tử số. Ta được $a = \lambda \alpha$ với $\lambda \in \mathbb{Q}^\times$ và $\alpha \in \mathbb{Z}[\theta]$ có các tọa độ nguyên tố cùng nhau. Nói riêng, $\alpha \notin 2\mathbb{Z}[\theta]$. Khi đó $N(a) = \lambda^3 N(\alpha)$.

*Rút gọn theo môđulô $2$.* Vì $f$ là đa thức monic, phép chia cho $f$ (A4, @thm:pring-division) chỉ ra rằng $\mathbb{Z}[\theta] \cong \mathbb{Z}[X]/(f)$. Vậy
$$ \mathbb{Z}[\theta] / 2\mathbb{Z}[\theta] \cong \mathbb{F}_2[X] / (X^3 + X^2 + 1) , $$
vì $f \equiv X^3 + X^2 + 1$ theo môđulô $2$. Đa thức bậc ba này không có nghiệm trong $\mathbb{F}_2$, vì các giá trị của nó tại $0$ và $1$ đều bằng $1$. Vậy nó bất khả quy, và vành thương là một trường $\mathbb{F}_8$ có $8$ phần tử. Cho $\rho : \mathbb{Z}[\theta] \to \mathbb{F}_8$ là phép rút gọn. Vì $\sigma(2\mathbb{Z}[\theta]) \subseteq 2\mathbb{Z}[\theta]$, ánh xạ $\sigma$ cảm sinh một đồng cấu vành $\bar\sigma$ của $\mathbb{F}_8$ với $\rho \sigma = \bar\sigma \rho$, và $\bar\sigma$ là đơn ánh, vì $\mathbb{F}_8$ là một trường. Ta có $\rho(\alpha) \neq 0$, nên
$$ \rho\bigl(N(\alpha)\bigr) = \rho(\alpha) \, \bar\sigma\bigl(\rho(\alpha)\bigr) \, \bar\sigma^2\bigl(\rho(\alpha)\bigr) \neq 0 . $$
Số nguyên $N(\alpha)$ được đưa tới số dư của nó theo môđulô $2$, nên $N(\alpha)$ là số lẻ.

*Kết luận.* Vậy $v_2(N(a)) = 3 v_2(\lambda)$, và điều này chứng minh phần 1. Vì $v_2(2) = 1$ và $v_2(4) = 2$, không số nào trong hai số này là chuẩn. Vậy $b = 2$ và $b^2 = 4$ không phải là chuẩn, và phần 2 của @thm:divr-norm-criterion chỉ ra rằng $(K/\mathbb{Q}, \sigma, 2)$ là một đại số chia.
:::

Các phép kiểm tra trong `examples/A18/cyclic` tính $v_2(N(a))$ với $500$ phần tử $a$ ngẫu nhiên, và mọi giá trị đều là bội của $3$. @fig:divr-valuation cho thấy các số đếm. Các phép kiểm tra cũng tính nghịch đảo của $200$ phần tử ngẫu nhiên của đại số bằng đại số tuyến tính, và kiểm tra rằng nghịch đảo đó đúng ở cả hai phía.

::: figure fig:divr-valuation {fig=a18-divr-valuation width=0.85}
Các giá trị $v_2(N(a))$ với $500$ phần tử ngẫu nhiên $a \in K^\times$ có các tọa độ nhỏ. Mọi giá trị đều là bội của $3$: các số đếm là $41$, $72$, $100$, $131$, $135$ và $21$ tại $-12, -9, -6, -3, 0$ và $3$. Các giá trị $1$ và $2$ của $v_2(2)$ và $v_2(4)$ không bao giờ xuất hiện.
:::

::: example ex:divr-cubic-product (Một tích trong bậc ba)
Trong $A = (K/\mathbb{Q}, \sigma, 2)$, ta tính $(\theta + u)(\theta - u)$. Với $u\theta = (\theta^2 - 2)u$, ta có
$$ (\theta + u)(\theta - u) = \theta^2 - \theta u + u \theta - u^2 = \theta^2 + (\theta^2 - \theta - 2) \, u - u^2 . $$
Cả hai nhân tử đều khác không, và theo @prop:divr-degree-three, tích của chúng cũng khác không. Trong $\mathbb{H}$, tích tương ứng $(i + j)(i - j)$ bằng $-1 + 1 - 2k = -2k$.
:::

Số $8 = N(2)$ là một chuẩn, nên $(K/\mathbb{Q}, \sigma, 8) \cong M_3(\mathbb{Q})$ theo phần 1 của @thm:divr-norm-criterion, và @exr:divr-eight tìm một ước của không trong đại số này.

::: check chk:divr-degree-three

1. Tính $v_2(N(a))$ với $a = 2 + 2\theta$, biết rằng $N(1 + \theta) = -1$.
2. Vì sao $f(X) = X^3 + X^2 - 2X - 1$ không có nghiệm trong $\mathbb{F}_2$, và rút gọn $f$ theo môđulô $2$ cho đa thức bậc ba nào trên $\mathbb{F}_2$?
3. $(K/\mathbb{Q}, \sigma, 16)$ có phải là một đại số chia không?
:::
