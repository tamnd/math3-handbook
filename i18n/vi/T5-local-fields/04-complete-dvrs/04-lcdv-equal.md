---
title: "Đặc số bằng nhau"
source: content/T5-local-fields/04-complete-dvrs/04-lcdv-equal.md
source_hash: "c6294723"
translator: agent
reviewed_by: ""
---

Nếu $K$ có đặc số $p > 0$ thì $p = 0$ trong $\mathcal{O}_K$ và trong $k$. Vậy $k$ cũng có đặc số $p$. Nếu $K$ có đặc số $0$ thì $k$ có thể có đặc số $0$ hoặc đặc số là một số nguyên tố $p$. Ta nói rằng $K$ có **đặc số bằng nhau** nếu $K$ và $k$ có cùng đặc số, và có **đặc số hỗn hợp** nếu $K$ có đặc số $0$ còn $k$ có đặc số $p > 0$.

| đặc số của $K$ | đặc số của $k$ | tên gọi | ví dụ |
| --- | --- | --- | --- |
| $0$ | $0$ | đặc số bằng nhau $0$ | $\mathbb{Q}((t))$ |
| $p$ | $p$ | đặc số bằng nhau $p$ | $\mathbb{F}_p((t))$ |
| $0$ | $p$ | đặc số hỗn hợp | $\mathbb{Q}_p$ |

Trong đặc số hỗn hợp, không có trường $k_0 \subset \mathcal{O}_K$ nào có thể đại diện cho $k$. Một trường $k_0$ như vậy sẽ chứa $\mathbb{Q}$, nhưng $\frac1p \notin \mathcal{O}_K$. Trong đặc số bằng nhau thì có một trường như thế.

::: theorem thm:lcdv-equal-characteristic (Đặc số bằng nhau) {lean="none: Mathlib không có trường hệ số của các vành định giá rời rạc đầy đủ"}
Cho $K$ và $k$ có cùng đặc số, và giả sử $k$ hoàn chỉnh.

1. Vành $\mathcal{O}_K$ chứa một trường $k_0$ mà phép rút gọn ánh xạ đẳng cấu lên $k$.
2. Với mỗi $k_0$ như vậy, với đẳng cấu ngược $s: k \to k_0$, và với mỗi phần tử đơn trị hóa $\pi$, ánh xạ
$$ k[[t]] \to \mathcal{O}_K , \qquad \sum_{i \geq 0} a_it^i \mapsto \sum_{i \geq 0} s(a_i)\pi^i , $$ {#eq:lcdv-equal}
là một đẳng cấu vành. Nó mở rộng thành một đẳng cấu $k((t)) \cong K$.
3. Nếu đặc số là $p > 0$ thì chỉ có một $k_0$, và $s(a) = [a]$.
:::

::: proof
**Trường $k_0$ trong đặc số $p$.** Theo phần 4 của @thm:lcdv-teichmuller, ánh xạ $a \mapsto [a]$ bảo toàn tổng và tích. Vậy ảnh của nó là một trường $k_0$ như trong phần 1. Với mỗi trường như trong phần 1, ánh xạ $s$ có tính nhân, nên $s(a) = [a]$ theo tính duy nhất trong định lý đó.

**Trường $k_0$ trong đặc số $0$.** Mỗi số nguyên $n \neq 0$ đều khác $0$ trong $k$, nên nó khả nghịch trong $\mathcal{O}_K$, và $\mathbb{Q} \subset \mathcal{O}_K$. Hợp của một dây chuyền các trường trong $\mathcal{O}_K$ là một trường trong $\mathcal{O}_K$. Theo bổ đề Zorn (@thm:cho-zorn), có một trường tối đại $k_0$ trong $\mathcal{O}_K$ chứa $\mathbb{Q}$. Phép rút gọn là đơn ánh trên $k_0$. Gọi $k_1 \subseteq k$ là ảnh của nó, và giả sử có một $a \in k$ không thuộc $k_1$. Ta sẽ mở rộng được $k_0$, và đó là một mâu thuẫn.

Nếu $a$ siêu việt trên $k_1$, lấy $x \in \mathcal{O}_K$ trong lớp $a$. Với mỗi đa thức khác không $g$ trên $k_0$, lớp của $g(x)$ là $\bar g(a) \neq 0$. Vậy $g(x)$ khả nghịch, và trường $k_0(x)$ nằm trong $\mathcal{O}_K$.

Nếu $a$ đại số trên $k_1$, gọi $\bar g$ là đa thức tối tiểu của nó trên $k_1$, và gọi $g$ là đa thức trên $k_0$ có hệ số cao nhất 1 và có rút gọn là $\bar g$. Trong đặc số $0$, nghiệm $a$ của $\bar g$ là nghiệm đơn. Theo @prop:lhen-newton, có một nghiệm $\xi \in \mathcal{O}_K$ của $g$ trong lớp $a$. Vành $k_0[\xi]$ là một trường, vì $g$ bất khả quy trên $k_0$, và nó nằm trong $\mathcal{O}_K$. Nó lớn hơn $k_0$, vì $a \notin k_1$.

**Đẳng cấu.** Trường $k_0$ là một hệ đại diện của $k$ chứa $0$. Vậy ánh xạ @eq:lcdv-equal là song ánh theo @thm:lcmp-expansion. Nó bảo toàn tổng, vì $s$ bảo toàn tổng và giới hạn cũng vậy. Theo công thức tích cho chuỗi (@cor:lcmp-product),
$$ \Bigl( \sum_i s(a_i)\pi^i \Bigr) \Bigl( \sum_j s(b_j)\pi^j \Bigr) = \sum_n \Bigl( \sum_{i + j = n} s(a_i)s(b_j) \Bigr) \pi^n = \sum_n s \Bigl( \sum_{i + j = n} a_ib_j \Bigr) \pi^n , $$
nên nó bảo toàn tích. Hai trường đã cho là các trường các thương của hai vành này.
:::

Một trường $k_0$ như trong phần 1 được gọi là một *trường hệ số*. @fig:lcdv-equal so sánh hai trường hợp. Trong $\mathbb{F}_5((t))$, các chữ số được cộng riêng ở từng vị trí, còn trong $\mathbb{Q}_5$ thì có số nhớ.

::: figure fig:lcdv-equal {fig=t5-lcdv-equal width=0.95}
Tổng của hai phần tử có các chữ số $3, 4$ và $4, 3$. Bên trái: trong $\mathbb{F}_5((t))$, các chữ số nằm trong một trường, và $(3 + 4t) + (4 + 3t) = 2 + 2t$. Bên phải: trong $\mathbb{Q}_5$, cũng các chữ số đó cho $23 + 19 = 42 = 2 + 3 \cdot 5 + 1 \cdot 5^2$, với một số nhớ ở mỗi vị trí.
:::

::: example ex:lcdv-completion-quadratic (Một bổ sung đầy đủ của $\mathbb{Q}(t)$)
Cho $K$ là bổ sung đầy đủ của $\mathbb{Q}(t)$ tại đa thức bất khả quy $P = t^2 - 2$. Trường thặng dư là $\mathbb{Q}[t]/(t^2 - 2) = \mathbb{Q}(\sqrt2)$, và lớp của $t$ là một căn bậc hai của $2$. Bản thân phần tử $t$ không phải là căn bậc hai của $2$ trong $K$, vì $t^2 = 2 + P$. Ta hiệu chỉnh nó. Chuỗi
$$ \Bigl( 1 + \frac P2 \Bigr)^{-1/2} = 1 - \frac P4 + \frac{3P^2}{32} - \cdots $$
hội tụ, vì các số hạng của nó có định giá ít nhất là $0, 1, 2, \ldots$ Tích $\theta$ của $t$ và chuỗi này thỏa mãn $\theta^2 = (2 + P)(1 + \frac P2)^{-1} = 2$. Vậy $k_0 = \mathbb{Q}(\theta)$ là một trường hệ số, và $K = \mathbb{Q}(\theta)((P)) \cong \mathbb{Q}(\sqrt2)((X))$.
:::

::: example ex:lcdv-completion-function-field (Các bổ sung đầy đủ của $\mathbb{F}_q(t)$)
Cho $K$ là bổ sung đầy đủ của $\mathbb{F}_q(t)$ tại một đa thức bất khả quy $P$ bậc $d$ có hệ số cao nhất 1. Trường thặng dư có $q^d$ phần tử. Theo định lý, $K \cong \mathbb{F}_{q^d}((X))$, trong đó $P$ ứng với $X$. Chỗ ở vô cực có trường thặng dư $\mathbb{F}_q$ và phần tử đơn trị hóa $1/t$, nên tại đó $K = \mathbb{F}_q((1/t))$. Điều này chứng minh khẳng định mà @ex:lcmp-better-digits đã hứa. Trường các chữ số là tập các $[a]$, và $[a] = \lim x^{q^{dn}}$ với bất kỳ $x$ nào trong lớp $a$.
:::

Trong đặc số $0$, trường hệ số nói chung không duy nhất (@exr:lcdv-other-coefficient-field). Đối với phần 1, giả thiết $k$ hoàn chỉnh là không cần thiết. Năm 1946, Cohen chứng minh rằng mỗi vành địa phương Noether đầy đủ chứa một trường thì chứa một trường hệ số [@cohen1946]. Khi $k$ có đặc số $p$ và không hoàn chỉnh, ánh xạ Teichmüller không xác định trên $k$, và chứng minh phải chọn các phần tử nâng của một cơ sở của $k$ theo một nghĩa thích hợp. Khi đó trường hệ số không duy nhất. Ta không dùng kết quả này.

::: check chk:lcdv-equal
1. Vì sao $\mathbb{Q}_p$ không chứa trường nào đẳng cấu với $\mathbb{F}_p$?
2. Cho $K$ là bổ sung đầy đủ của $\mathbb{F}_2(t)$ tại $P = t^2 + t + 1$. $K$ là trường nào, và làm thế nào để tính một phần tử có cấp $3$ trong $K$?
3. Bổ sung đầy đủ của $\mathbb{Q}(t)$ tại $t^2 - 2$ có đẳng cấu với $\mathbb{Q}((X))$ không?
:::
