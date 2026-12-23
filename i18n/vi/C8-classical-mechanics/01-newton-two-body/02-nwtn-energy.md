---
title: "Động lượng và năng lượng"
source: content/C8-classical-mechanics/01-newton-two-body/02-nwtn-energy.md
source_hash: "df90958a"
translator: agent
reviewed_by: ""
---

Nói chung ta không giải được các phương trình Newton ở dạng đóng. Nhưng một số hàm của trạng thái không đổi dọc theo mọi chuyển động, và mỗi hàm như vậy loại đi một ẩn. Mục này tìm ra hai trong số đó [@arnold1989, §§3, 10]. Hệ có $N$ điểm với các khối lượng $m_i > 0$ và khối lượng tổng cộng $m = m_1 + \dots + m_N$.

## Động lượng

::: definition def:nwtn-linear-momentum (Động lượng)
Ta gọi $\mathbf{P} = \sum_i m_i \mathbf{x}_i'$ là **động lượng** của hệ. Khối tâm của hệ là $\mathbf{X} = \frac{1}{m} \sum_i m_i \mathbf{x}_i$.
:::

::: lean def:nwtn-linear-momentum
:::

Đây là [[centre-of-mass|khối tâm]] của @def:centre-of-mass với khối lượng đặt tại hữu hạn điểm thay cho một mật độ. Vì $m\mathbf{X}' = \mathbf{P}$, và $\mathbf{P}' = \sum_i \mathbf{F}_i$ theo các phương trình Newton, động lượng thay đổi với tốc độ bằng lực tổng cộng.

::: proposition prop:nwtn-momentum (Bảo toàn động lượng)
Cho $\mathbf{F}_1 + \dots + \mathbf{F}_N = \mathbf{0}$ tại mọi trạng thái. Khi đó $\mathbf{P}$ không đổi dọc theo mọi chuyển động, và khối tâm chuyển động đều: $\mathbf{X}(t) = \mathbf{X}(0) + t\mathbf{P}/m$. Giả thiết đúng trong hai trường hợp:

1. các lực đi theo từng cặp, $\mathbf{F}_i = \sum_{j \ne i} \mathbf{F}_{ij}$ với $\mathbf{F}_{ji} = -\mathbf{F}_{ij}$;
2. $\mathbf{F}_i = -\partial U / \partial \mathbf{x}_i$ với một hàm $U$ thuộc lớp $C^2$ có $U(\mathbf{x}_1 + \mathbf{b}, \dots, \mathbf{x}_N + \mathbf{b}) = U(\mathbf{x}_1, \dots, \mathbf{x}_N)$ với mọi $\mathbf{b} \in \mathbb{R}^3$.
:::

::: proof
Ta có $\mathbf{P}' = \sum_i \mathbf{F}_i = \mathbf{0}$, nên $\mathbf{P}$ và $\mathbf{X}' = \mathbf{P}/m$ không đổi. Trong trường hợp 1, các số hạng $\mathbf{F}_{ij}$ và $\mathbf{F}_{ji}$ của tổng triệt tiêu nhau. Trong trường hợp 2, hãy lấy đạo hàm đồng nhất thức của $U$ theo $\mathbf{b}$ tại $\mathbf{b} = \mathbf{0}$. Quy tắc dây chuyền cho $\sum_i \partial U / \partial \mathbf{x}_i = \mathbf{0}$.
:::

::: lean prop:nwtn-momentum
:::

Trường hợp 1 là định luật thứ ba của Newton. Nó không suy ra từ @prop:nwtn-galilean-invariance, nên nó là một định luật tự nhiên thêm vào. Với các lực có thế năng, trường hợp 2 rút nó ra từ tính bất biến của $U$ dưới các phép tịnh tiến.

## Động năng và các lực bảo toàn

::: definition def:nwtn-kinetic-energy (Động năng)
Ta gọi $T = \frac12 \sum_i m_i \lvert \mathbf{x}_i' \rvert^2$ là **động năng** của hệ.
:::

::: lean def:nwtn-kinetic-energy
:::

Dọc theo một chuyển động, $T' = \sum_i m_i \mathbf{x}_i' \cdot \mathbf{x}_i'' = \sum_i \mathbf{F}_i \cdot \mathbf{x}_i'$. Khi các lực chỉ phụ thuộc vào các vị trí, phép tích phân cho công của $\mathbf{F} = (\mathbf{F}_1, \dots, \mathbf{F}_N)$ dọc theo đường đi $\boldsymbol{\gamma}$ của $\mathbf{x}$ trong $\mathbb{R}^{3N}$:
$$ T(t_1) - T(t_0) = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} . $$ {#eq:nwtn-work}
Hệ là bảo toàn khi $\mathbf{F}$ là một [[conservative-field|trường bảo toàn]] trên một tập mở $D \subseteq \mathbb{R}^{3N}$. Ta viết hàm thế của nó là $-U$, sao cho $\mathbf{F}_i = -\partial U / \partial \mathbf{x}_i$, và gọi $U$ là thế năng. Với $D$ liên thông đường, @thm:conservative-iff-path-independent nói rằng điều này xảy ra khi và chỉ khi công @eq:nwtn-work chỉ phụ thuộc vào hai đầu của đường đi. Khi đó công là $U(\mathbf{x}(t_0)) - U(\mathbf{x}(t_1))$.

::: theorem thm:nwtn-energy (Bảo toàn năng lượng)
Cho hệ là bảo toàn với thế năng $U$ thuộc lớp $C^2$. Khi đó **năng lượng toàn phần** $E = T + U$ không đổi dọc theo mọi chuyển động.
:::

::: proof
Theo quy tắc dây chuyền và các phương trình Newton,
$$ E' = \sum_i m_i \mathbf{x}_i' \cdot \mathbf{x}_i'' + \sum_i \frac{\partial U}{\partial \mathbf{x}_i} \cdot \mathbf{x}_i' = \sum_i \mathbf{x}_i' \cdot \Bigl( \mathbf{F}_i + \frac{\partial U}{\partial \mathbf{x}_i} \Bigr) = 0 . $$
:::

::: lean thm:nwtn-energy
:::

Với một điểm trên một đường thẳng, đây là @thm:phpl-energy. Lực ma sát phụ thuộc vào vận tốc và không có thế năng, và khi có ma sát thì năng lượng giảm.

::: example ex:nwtn-gravity (Lực hấp dẫn của N vật)
Định luật hấp dẫn của Newton, với hằng số $G > 0$, có thế năng
$$ U = -\sum_{i < j} \frac{G m_i m_j}{\lvert \mathbf{x}_i - \mathbf{x}_j \rvert} $$
ở nơi không có hai điểm nào gặp nhau. Lực $-\partial U / \partial \mathbf{x}_i$ kéo điểm $i$ về phía mỗi điểm $j$ khác với độ lớn $G m_i m_j / \lvert \mathbf{x}_i - \mathbf{x}_j \rvert^2$. Hàm $U$ bất biến dưới các phép tịnh tiến, nên khối tâm chuyển động đều, và $E$ không đổi. Với $N = 2$, các hằng số này giải được chuyển động, như @sec:nwtn-two-body cho thấy.
:::

::: pitfall pit:nwtn-energy-frame (Năng lượng phụ thuộc vào hệ quy chiếu)
Trong một hệ quy chiếu chuyển động với vận tốc $-\mathbf{u}$, động lượng trở thành $\mathbf{P} + m\mathbf{u}$, và $T$ cũng thay đổi. Các định luật bảo toàn đúng trong mỗi hệ quy chiếu quán tính, với các hằng số khác.
:::

::: check chk:nwtn-energy
1. Hai điểm có khối lượng 1 và 3 nằm tại $(0, 0, 0)$ và $(4, 0, 0)$. Khối tâm của chúng ở đâu?
2. Một khối lượng đơn vị chuyển động trong trường $(-x, -4y, 0)$. Hãy tìm một thế năng $U$, và năng lượng của chuyển động qua $(1, 0, 0)$ với vận tốc $(0, 1, 0)$.
3. Trường $(-y, x, 0)$ có bảo toàn không? Nó làm gì với động năng của một điểm chạy ngược chiều kim đồng hồ quanh đường tròn $x^2 + y^2 = 1$?
:::
