---
title: "Chuẩn và vết qua các phép nhúng"
source: content/T2-algebraic-number-theory/02-norm-trace-discriminant/02-nrmd-norm.md
source_hash: "2638703e"
translator: agent
reviewed_by: ""
---

A5 định nghĩa chuẩn và vết của $\alpha$ bằng ánh xạ tuyến tính $x \mapsto \alpha x$ (A5, @def:fext-norm-trace). Với một trường số có một cách mô tả thứ hai, bằng các phép nhúng vào $\mathbb{C}$. Nó cho thấy ngay chuẩn và vết hành xử thế nào trong một tháp các trường, và đó là dạng mà ta dùng trong phần còn lại của tập này.

Ta viết $\operatorname{N}_{L/K}$ và $\operatorname{Tr}_{L/K}$ cho một mở rộng $L/K$, và viết $\operatorname{N}$ và $\operatorname{Tr}$ khi trường ở dưới là $\mathbb{Q}$.

## Công thức

::: proposition prop:nrmd-embeddings (Chuẩn và vết qua các phép nhúng)
Cho $K \subseteq L$ là các trường số với $r = [L : K]$, và cho $\tau \colon K \to \mathbb{C}$ là một phép nhúng.

1. Có đúng $r$ phép nhúng $\sigma_1, \dots, \sigma_r$ của $L$ vào $\mathbb{C}$ mở rộng $\tau$. Với $\alpha \in L$,
$$ \tau\bigl(\operatorname{N}_{L/K}(\alpha)\bigr) = \sigma_1(\alpha) \cdots \sigma_r(\alpha) , \qquad \tau\bigl(\operatorname{Tr}_{L/K}(\alpha)\bigr) = \sigma_1(\alpha) + \dots + \sigma_r(\alpha) . $$ {#eq:nrmd-embeddings}
2. Nếu $F \subseteq K$ là một trường số thứ ba, thì $\operatorname{N}_{L/F}(\alpha) = \operatorname{N}_{K/F}\bigl(\operatorname{N}_{L/K}(\alpha)\bigr)$ và $\operatorname{Tr}_{L/F}(\alpha) = \operatorname{Tr}_{K/F}\bigl(\operatorname{Tr}_{L/K}(\alpha)\bigr)$.
3. Nếu $\alpha \in \mathcal{O}_L$, thì $\operatorname{N}_{L/K}(\alpha)$ và $\operatorname{Tr}_{L/K}(\alpha)$ nằm trong $\mathcal{O}_K$.
:::

::: proof
*Phần 1.* Viết $L = K(\beta)$ (A5, @thm:sepn-primitive-element), và cho $g(x)$ là đa thức tối tiểu của $\beta$ trên $K$, có bậc $r$. Các phép nhúng của $L$ mở rộng $\tau$ tương ứng với các nghiệm trong $\mathbb{C}$ của đa thức $\tau g$, có các hệ số $\tau(c)$ với các hệ số $c$ của $g$ (A5, @thm:splf-extension). Đa thức này bất khả quy trên $\tau(K)$, và đặc số là $0$. Vậy nó có $r$ nghiệm phân biệt.

Cho $m(x)$ là đa thức tối tiểu của $\alpha$ trên $K$, có bậc $d$, và đặt $s = r/d$, là bậc của $L$ trên $K(\alpha)$. Như một không gian vectơ cùng với phép nhân với $\alpha$, $L$ là một tổng của $s$ bản sao của $K(\alpha)$. Vậy đa thức đặc trưng của phép nhân này là $m(x)^s$, theo A5, @prop:fext-operator-minpoly. Do đó $\tau(\operatorname{N}_{L/K}(\alpha))$ là tích của các nghiệm của $\tau m$, mỗi nghiệm lấy $s$ lần, và vết là tổng. Mỗi nghiệm của $\tau m$ là ảnh của $\alpha$ qua đúng một phép nhúng của $K(\alpha)$ mở rộng $\tau$. Theo phép đếm ở trên, phép nhúng này mở rộng được thành $s$ phép nhúng của $L$. Vậy danh sách $\sigma_1(\alpha), \dots, \sigma_r(\alpha)$ chứa mỗi nghiệm đúng $s$ lần.

*Phần 2.* Cho $\rho$ là một phép nhúng của $F$. Ta áp dụng phần 1 cho $K/F$ rồi cho $L/K$. Ảnh của $\operatorname{N}_{K/F}(\operatorname{N}_{L/K}(\alpha))$ qua $\rho$ là một tích các số $\sigma(\alpha)$. Tích lấy trên mọi $\tau$ mở rộng $\rho$, và với mỗi $\tau$ lấy trên mọi $\sigma$ mở rộng $\tau$. Các $\sigma$ này là mọi phép nhúng của $L$ mở rộng $\rho$, mỗi phép một lần. Vậy tích là $\rho(\operatorname{N}_{L/F}(\alpha))$, và $\rho$ là đơn ánh. Với vết ta làm như vậy với các tổng.

*Phần 3.* Mỗi $\sigma_i(\alpha)$ là một nghiệm của cùng đa thức monic có hệ số nguyên như $\alpha$. Các tổng và các tích của những số như vậy là nguyên trên $\mathbb{Z}$ (A7, @prop:intx-tower). Vậy $\tau(\operatorname{N}_{L/K}(\alpha))$ nguyên trên $\mathbb{Z}$, và vì $\tau$ là đơn ánh, $\operatorname{N}_{L/K}(\alpha)$, một phần tử của $K$, cũng vậy. Điều tương tự đúng với vết.
:::

::: lean prop:nrmd-embeddings
:::

Với $K$ có bậc $n$ trên $\mathbb{Q}$ và các phép nhúng $\sigma_1, \dots, \sigma_n$, điều này nói rằng
$$ \operatorname{N}(\alpha) = \prod_{i=1}^n \sigma_i(\alpha) , \qquad \operatorname{Tr}(\alpha) = \sum_{i=1}^n \sigma_i(\alpha) , $$ {#eq:nrmd-absolute}
và *các số nguyên của $K$ có chuẩn và vết trong $\mathbb{Z}$*, vì $\mathcal{O}_K \cap \mathbb{Q} = \mathbb{Z}$.

::: example ex:nrmd-tower (Một chuẩn qua hai bước)
Cho $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$, $K = \mathbb{Q}(\sqrt 2)$ và $\alpha = 1 + \sqrt 2 + \sqrt 3$. Các phép nhúng của $L$ cố định $\sqrt 2$ đưa $\sqrt 3$ đến $\sqrt 3$ hoặc $-\sqrt 3$. Vậy
$$ \operatorname{N}_{L/K}(\alpha) = (1 + \sqrt 2)^2 - 3 = 2\sqrt 2 , \qquad \operatorname{N}(\alpha) = \operatorname{N}_{K/\mathbb{Q}}(2\sqrt 2) = -8 , $$
phù hợp với A5, @ex:fext-norms. Với vết, $\operatorname{Tr}_{L/K}(\alpha) = 2 + 2\sqrt 2$ và $\operatorname{Tr}(\alpha) = 4$.

Chuẩn phụ thuộc vào trường. Với $\sqrt 2$ nó là $-2$ trong $K$, và là $4$ trong $L$.
:::

## Các số nguyên có chuẩn cho trước

Với $K = \mathbb{Q}(\sqrt 2)$ và $\alpha = x + y\sqrt 2$ trong $\mathcal{O}_K = \mathbb{Z}[\sqrt 2]$, chuẩn là $x^2 - 2y^2$. Vậy các số nguyên với $\lvert\operatorname{N}(\alpha)\rvert = m$ là các điểm dàn trên hai hyperbol, $x^2 - 2y^2 = m$ và $x^2 - 2y^2 = -m$. Trong @fig:nrmd-norm-form các đường cong với $m = 1$, $2$ và $7$ mang các điểm, và giữa chúng có những đường cong không có điểm nào. Chẳng hạn, $x^2 - 2y^2$ không bao giờ bằng $3$ hay $-3$ với các số nguyên $x$ và $y$. Modulo 3, $x^2 + y^2 = 0$ sẽ cho $x = y = 0$, và khi đó 9 sẽ chia hết chuẩn.

::: figure fig:nrmd-norm-form {fig=t2-nrmd-norm-form width=0.8}
Các đường cong $\lvert x^2 - 2y^2\rvert = 1$, $2$ và $7$ cùng với các điểm dàn $(x, y)$ của chúng. Điểm $(x, y)$ đại diện cho số nguyên $x + y\sqrt 2$ của $\mathbb{Q}(\sqrt 2)$. Các điểm trên các đường cong với $m = 1$ là các phần tử khả nghịch.
:::

Các điểm với $m = 1$ là $1$, $1 + \sqrt 2$, $3 + 2\sqrt 2$ và những điểm khác, tất cả đều là phần tử khả nghịch. Đây là một sự kiện tổng quát, và là lý do vì sao chuẩn tìm ra các phần tử khả nghịch.

::: proposition prop:nrmd-units (Phần tử khả nghịch có chuẩn 1 hoặc -1)
Cho $\alpha$ là một phần tử khác không của $\mathcal{O}_K$.

1. Số $\operatorname{N}(\alpha)/\alpha$ nằm trong $\mathcal{O}_K$. Vậy $\alpha$ chia hết $\operatorname{N}(\alpha)$ trong $\mathcal{O}_K$.
2. $\alpha$ là một phần tử khả nghịch của $\mathcal{O}_K$ khi và chỉ khi $\operatorname{N}(\alpha)$ là $1$ hoặc $-1$.
:::

::: lean prop:nrmd-units
:::

Chứng minh là @exr:nrmd-units. Với $\alpha = 1 + \sqrt 2$ chuẩn là $-1$, và nghịch đảo là $-(1 - \sqrt 2) = \sqrt 2 - 1$. Trong $\mathbb{Q}(\sqrt[3]{2})$ với $\theta = \sqrt[3]{2}$, A5, @exr:fext-norm-cubic, cho chuẩn
$$ \operatorname{N}(a + b\theta + c\theta^2) = a^3 + 2b^3 + 4c^3 - 6abc . $$ {#eq:nrmd-cubic-form}
Vậy $\theta - 1$ là một phần tử khả nghịch, vì chuẩn của nó là $-1 + 2 = 1$. Nghịch đảo của nó là $1 + \theta + \theta^2$, do $(\theta - 1)(1 + \theta + \theta^2) = \theta^3 - 1 = 1$.

::: pitfall pit:nrmd-norm-one (Chuẩn 1 không làm nên một phần tử khả nghịch)
Mệnh đề nói về các phần tử của $\mathcal{O}_K$. Số $(3 + 4i)/5$ của $\mathbb{Q}(i)$ có chuẩn $1$, nhưng vết của nó là $\tfrac65$, nên nó không phải là một số nguyên.

Ở bậc 3, ngay cả một chuẩn nguyên và một vết nguyên cũng không đủ. Cho $\beta$ là một nghiệm của $x^3 + \tfrac12 x - 1$. Đa thức này bất khả quy, vì $2x^3 + x - 2$ không có nghiệm hữu tỉ. Chuẩn của $\beta$ là $1$ và vết của nó là $0$, nhưng hệ số $\tfrac12$ cho thấy $\beta$ không phải là một số nguyên. Mọi hệ số của đa thức đặc trưng phải nằm trong $\mathbb{Z}$.
:::

::: check chk:nrmd-norm
1. Tìm $\operatorname{N}(2 - \sqrt 7)$ và $\operatorname{Tr}(2 - \sqrt 7)$ trong $\mathbb{Q}(\sqrt 7)$, và cả trong $\mathbb{Q}(\sqrt 7, i)$.
2. $5 + 2\sqrt 6$ có phải là một phần tử khả nghịch của $\mathbb{Z}[\sqrt 6]$ không? Nếu có, hãy cho nghịch đảo của nó.
3. Cho $\alpha \in \mathcal{O}_K$ có chuẩn $6$ trong một trường bậc $3$. Số nguyên nào là chuẩn của $6/\alpha$?
4. Những số nào trong các số $1 + \theta$, $1 + \theta + \theta^2$ và $1 - \theta^2$, với $\theta = \sqrt[3]{2}$, là phần tử khả nghịch?
:::
