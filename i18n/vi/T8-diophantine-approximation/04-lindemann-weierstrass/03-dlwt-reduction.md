---
title: "Đưa về số nguyên và các tập liên hợp đầy đủ"
source: content/T8-diophantine-approximation/04-lindemann-weierstrass/03-dlwt-reduction.md
source_hash: "20762a9e"
translator: agent
reviewed_by: ""
---

Giả sử $e^{\sqrt2} + e^{\sqrt3} = 0$. Các số $\sqrt2$ và $-\sqrt2$ có cùng các tính chất đại số, nên ta muốn dùng cả hệ thức $e^{-\sqrt2} + e^{\sqrt3} = 0$. Ta không được phép làm vậy. Một tự đẳng cấu của một trường số biến $\sqrt2$ thành $-\sqrt2$ thì không liên tục, và nó không tương thích với $e^x$. Nhưng ta có thể nhân hệ thức với các tổng liên hợp, như trong Mục 4.1. Một thừa số có giá trị bằng không, và thế là đủ.

## Hệ thức đã được rút gọn

::: definition def:dlwt-complete (Tổng hình thức đầy đủ)
Một tổng hình thức $C$ là *đầy đủ* nếu các hệ số là số nguyên hữu tỉ, các số mũ là số đại số, và các số mũ liên hợp có hệ số bằng nhau. Điều kiện cuối cùng có nghĩa như sau. Nếu $\alpha$ là một số mũ của $C$ và $\alpha'$ là một liên hợp của $\alpha$ trên $\mathbb{Q}$, thì $\alpha'$ là một số mũ của $C$ với cùng hệ số.
:::

Chẳng hạn, $5 - 2[2\sqrt2] - 2[-2\sqrt2]$ là đầy đủ, còn $[\sqrt2] - [-\sqrt2]$ thì không. Số mũ $0$ được phép xuất hiện. Nó là liên hợp duy nhất của chính nó, nên hệ số của nó có thể là một số nguyên bất kỳ.

::: proposition prop:dlwt-reduction (Đưa về một tổng đầy đủ) {lean="none: a step of the proof on paper"}
Cho $A \neq 0$ là một tổng hình thức với các hệ số và các số mũ đại số, và với $\operatorname{ev}(A) = 0$. Khi đó tồn tại một tổng hình thức đầy đủ $C = \beta_1[\alpha_1] + \dots + \beta_n[\alpha_n]$ với $\operatorname{ev}(C) = 0$, với $n \geq 2$ số mũ phân biệt, và với các số nguyên $\beta_i \neq 0$.
:::

Chứng minh nhân hai lần: trước hết trên các liên hợp của các hệ số, rồi trên các liên hợp của các số mũ. Sau mỗi tích, ta kiểm tra ba điều: tổng hình thức khác không, giá trị của nó bằng không, và các hệ số của nó là số hữu tỉ.

::: proof
*Tích cho các hệ số.* Gọi $K \subset \mathbb{C}$ là một trường số là Galois trên $\mathbb{Q}$ và chứa các hệ số của $A$. Một trường như vậy tồn tại: ta thêm vào các hệ số và mọi liên hợp của chúng. Gọi $G$ là nhóm Galois của nó. Với $\sigma \in G$ và một tổng hình thức $E$ có hệ số trong $K$, gọi $E^\sigma$ là tổng hình thức trong đó $\sigma$ tác động lên các hệ số còn các số mũ không đổi. Vì $\sigma$ là một tự đẳng cấu của $K$, ta có $(EE')^\sigma = E^\sigma E'^\sigma$. Đặt
$$ B_0 = \prod_{\sigma \in G}A^\sigma . $$

- Ta có $B_0 \neq 0$. Mỗi $A^\sigma$ khác không, vì $\sigma(\beta) \neq 0$ với $\beta \neq 0$. Bây giờ ta dùng @lem:dlwt-no-zero-divisors.
- Ta có $\operatorname{ev}(B_0) = 0$. Theo @eq:dlwt-value, giá trị của $B_0$ là tích các giá trị của các thừa số. Với $\sigma = \operatorname{id}$, thừa số là $A$, có giá trị bằng không.
- Các hệ số của $B_0$ là số hữu tỉ. Với $\tau \in G$, ta có $B_0^\tau = \prod_\sigma A^{\tau\sigma} = B_0$, vì $\tau\sigma$ chạy qua $G$ khi $\sigma$ chạy qua $G$. Vậy mỗi hệ số của $B_0$ được $G$ cố định, và nó là số hữu tỉ theo @thm:ftgt-galois-equiv.

Gọi $B$ là $B_0$ nhân với một mẫu số chung của các hệ số của nó. Khi đó $B \neq 0$ có hệ số nguyên và giá trị bằng không.

*Tích cho các số mũ.* Gọi $L \subset \mathbb{C}$ là một trường số là Galois trên $\mathbb{Q}$ và chứa các số mũ của $B$. Gọi $H$ là nhóm Galois của nó. Với $\rho \in H$ và một tổng hình thức $E$ có số mũ trong $L$, gọi $E_\rho$ là tổng hình thức trong đó mỗi số mũ $\alpha$ được thay bằng $\rho(\alpha)$, còn các hệ số không đổi. Vì $\rho$ là đơn ánh, các số mũ khác nhau vẫn khác nhau. Vì $\rho(\alpha + \alpha') = \rho(\alpha) + \rho(\alpha')$, ta có $(EE')_\rho = E_\rho E'_\rho$. Đặt
$$ C = \prod_{\rho \in H}B_\rho . $$

- Ta có $C \neq 0$, vì mỗi $B_\rho$ có cùng các hệ số khác không như $B$, và vành không có ước của không.
- Ta có $\operatorname{ev}(C) = 0$, vì thừa số ứng với $\rho = \operatorname{id}$ là $B$.
- Các hệ số của $C$ là số nguyên, vì các hệ số của mọi thừa số đều là số nguyên.

*Tổng $C$ là đầy đủ.* Với $\tau \in H$, ta có $C_\tau = \prod_\rho B_{\tau\rho} = C$. Hệ số của $\tau(\alpha)$ trong $C_\tau$ là hệ số của $\alpha$ trong $C$. Vậy $\alpha$ và $\tau(\alpha)$ có cùng hệ số trong $C$. Theo @prop:ftgt-orbit-minpoly, các liên hợp của $\alpha$ trên $\mathbb{Q}$ là các số $\tau(\alpha)$ với $\tau \in H$. Do đó các số mũ liên hợp có hệ số bằng nhau.

*Có ít nhất hai số hạng.* Tổng $C$ có một số hạng, vì $C \neq 0$. Nếu $C = \beta[\alpha]$ với $\beta \neq 0$, thì giá trị của nó là $\beta e^\alpha \neq 0$. Vậy $n \geq 2$.
:::

Ta chỉ biết rằng các thừa số ứng với $\sigma = \operatorname{id}$ và $\rho = \operatorname{id}$ có giá trị bằng không. Ta không khẳng định gì về giá trị của các thừa số khác. Tích thứ nhất có thể làm thay đổi các số mũ: chúng trở thành các tổng của các số mũ cũ. Vì vậy, trường $L$ được chọn sau tích thứ nhất. @fig:dlwt-reduction minh họa cả hai tích với một tổng hình thức.

::: figure fig:dlwt-reduction {fig=t8-dlwt-reduction width=0.95}
Hai tích với $A = 1 - \sqrt2[\sqrt2]$. Tích thứ nhất làm cho các hệ số trở thành hữu tỉ, tích thứ hai làm cho tập các số mũ trở thành đầy đủ.
:::

::: example ex:dlwt-both-products (Cả hai tích với một tổng)
Đặt $A = 1 - \sqrt2[\sqrt2]$. Các hệ số nằm trong $K = \mathbb{Q}(\sqrt2)$, trường có hai tự đẳng cấu. Tích thứ nhất là $B = (1 - \sqrt2[\sqrt2])(1 + \sqrt2[\sqrt2]) = 1 - 2[2\sqrt2]$. Bây giờ các số mũ $0$ và $2\sqrt2$ nằm trong $L = \mathbb{Q}(\sqrt2)$. Tích thứ hai là $C = (1 - 2[2\sqrt2])(1 - 2[-2\sqrt2]) = 5 - 2[2\sqrt2] - 2[-2\sqrt2]$. Các liên hợp $2\sqrt2$ và $-2\sqrt2$ có cùng hệ số $-2$. Các giá trị của $A$, $B$ và $C$ là $-4.8170\ldots$, $-32.8376\ldots$ và $-28.9558\ldots$. Không số nào trong chúng bằng không. Nếu $\operatorname{ev}(A)$ bằng không, thì cả ba đều bằng không.
:::

::: example ex:dlwt-four-sums (Bốn tổng liên hợp)
Đặt $A = [\sqrt2] + [\sqrt3]$. Các hệ số là số nguyên, nên $B = A$. Trường $L = \mathbb{Q}(\sqrt2, \sqrt3)$ có bốn tự đẳng cấu, cho bởi các dấu của hai căn. Bốn thừa số và giá trị của chúng là
$$ \begin{aligned} [\sqrt2] + [\sqrt3]&: \quad 9.7654\ldots, & [\sqrt2] + [-\sqrt3]&: \quad 4.2901\ldots, \\ [-\sqrt2] + [\sqrt3]&: \quad 5.8953\ldots, & [-\sqrt2] + [-\sqrt3]&: \quad 0.4200\ldots \end{aligned} $$
Tích của chúng là
$$ C = 4 + [2\sqrt2] + [-2\sqrt2] + [2\sqrt3] + [-2\sqrt3] + 2\sum[\pm\sqrt2 \pm \sqrt3] , $$
trong đó tổng có bốn số hạng, mỗi số hạng ứng với một cách chọn dấu. Có $n = 9$ số mũ trong bốn tập liên hợp: $\{0\}$, hai tập gồm hai số và một tập gồm bốn số. Tổng các hệ số là $4 + 4 + 8 = 16 = 2^4$. Giá trị là $103.7448\ldots$, bằng tích của bốn giá trị.
:::

Phép rút gọn này tường minh, nhưng hệ thức mới có thể dài. Nếu $A$ có $r$ số hạng và các nhóm có $g$ và $h$ phần tử, thì $C$ có nhiều nhất $r^{gh}$ số hạng. Với chứng minh, chỉ tính hữu hạn là quan trọng.

::: pitfall pit:dlwt-conjugate-value (Một tổng liên hợp không phải là một số liên hợp)
Ta dễ muốn nói rằng $e^{-\sqrt2}$ là một liên hợp của $e^{\sqrt2}$. Nhưng $e^{\sqrt2}$ siêu việt, như ta sẽ chứng minh, nên nó không có đa thức tối tiểu. Các liên hợp trong mục này thuộc về các số mũ và các hệ số của các tổng hình thức. Ánh xạ $\operatorname{ev}$ chỉ được áp dụng sau khi phần đại số đã xong.
:::

::: check chk:dlwt-reduction
1. Tìm một tổng hình thức đầy đủ từ $A = 2 - [\sqrt5]$. Khi đó $n$ và các hệ số là gì?
2. Tổng nào sau đây là đầy đủ: $3[\frac12] + [i] + [-i]$, $\ [\sqrt[3]{2}]$, $\ 1 + \sqrt2[1]$?
3. Chứng minh dùng tính nhân của $\operatorname{ev}$ ở chỗ nào?
:::
