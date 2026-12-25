---
title: "Độ lớn trong một trường số"
source: content/T8-diophantine-approximation/05-gelfond-schneider/02-dgsc-sizes.md
source_hash: "a988445c"
translator: agent
reviewed_by: ""
---

Một số nguyên khác không có giá trị tuyệt đối ít nhất là $1$. Mọi chứng minh của quyển này đều dựa trên điều đó. Một phần tử khác không của một [[number-field|trường số]] có thể nhỏ đến mức nào? Số $\sqrt2 - 1 = 0.4142\ldots$ là một số nguyên đại số, và các lũy thừa của nó tiến đến $0$. Nhưng khi đó, liên hợp $-\sqrt2 - 1$ có các lũy thừa lớn. Vậy ta phải theo dõi mọi liên hợp, và cả mẫu số nữa.

Cho $K \subset \mathbb{C}$ là một trường số bậc $d$, và cho $\sigma_1, \dots, \sigma_d$ là các phép nhúng của nó vào $\mathbb{C}$. Với $x \in K$, nhà $\operatorname{house}(x)$ là số lớn nhất trong các số $\lvert\sigma_i(x)\rvert$ (@def:nfld-house và @prop:nfld-embeddings). Mẫu số $\operatorname{den}(x)$ của $x$ là số nguyên nhỏ nhất $m \geq 1$ sao cho $mx$ là một số nguyên đại số. Nó tồn tại theo @prop:nfld-fractions.

::: lemma lem:dgsc-sizes (Các quy tắc cho nhà và mẫu số) {lean="none: elementary rules, used on paper only"}
Cho $x, y \in K$.

1. Các số nguyên $m$ sao cho $mx$ là một số nguyên đại số chính là các bội của $\operatorname{den}(x)$.
2. Số $\operatorname{den}(x + y)$ là ước của bội chung nhỏ nhất của $\operatorname{den}(x)$ và $\operatorname{den}(y)$, và $\operatorname{den}(xy)$ là ước của $\operatorname{den}(x)\operatorname{den}(y)$.
3. Ta có $\operatorname{house}(x + y) \leq \operatorname{house}(x) + \operatorname{house}(y)$ và $\operatorname{house}(xy) \leq \operatorname{house}(x)\operatorname{house}(y)$.
:::

::: proof
(1) Tập các số nguyên này đóng đối với phép cộng và đối với phép nhân với các số nguyên. Vậy nó là một iđêan của $\mathbb{Z}$, và phần tử dương nhỏ nhất của nó sinh ra nó. (2) Nếu $m$ là bội chung nhỏ nhất, thì $mx$ và $my$ là các số nguyên đại số, nên $m(x + y)$ cũng vậy. Nếu $k = \operatorname{den}(x)$ và $l = \operatorname{den}(y)$, thì $klxy = (kx)(ly)$ là một số nguyên đại số. Bây giờ dùng phần 1. (3) Đây là @prop:nfld-house.
:::

Các quy tắc này là những bất đẳng thức, và sự triệt tiêu có thể làm cho các vế trái nhỏ hơn nhiều. Với $x = \sqrt2$ và $y = 1 - \sqrt2$, tổng có nhà bằng $1$, còn cận là $\sqrt2 + 1 + \sqrt2$.

## Một số khác không thì không quá nhỏ

::: lemma lem:dgsc-liouville (Bất đẳng thức Liouville) {lean="none: Mathlib has the product formula for the norm but not this inequality"}
Cho $K \subset \mathbb{C}$ là một trường số bậc $d$, và cho $x \in K$, $x \neq 0$. Khi đó
$$ \lvert x\rvert \geq \operatorname{den}(x)^{-d}\operatorname{house}(x)^{-(d-1)} . $$ {#eq:dgsc-liouville}
Ở đây, $\lvert x\rvert$ là giá trị tuyệt đối của $\mathbb{C}$. Bất đẳng thức cũng đúng cho $\lvert\sigma_i(x)\rvert$ với mỗi phép nhúng $\sigma_i$.
:::

::: proof
Đặt $m = \operatorname{den}(x)$. Chuẩn $N$ của số nguyên đại số $mx$ là một số nguyên hữu tỉ, và nó khác không. Nó là tích trên các phép nhúng (@prop:nrmd-embeddings). Vậy
$$ 1 \leq \lvert N\rvert = \prod_{i=1}^d\lvert\sigma_i(mx)\rvert = m^d\prod_{i=1}^d\lvert\sigma_i(x)\rvert . $$
Chọn một thừa số. Phép bao hàm $K \subset \mathbb{C}$ là một trong các phép nhúng, và nó cho thừa số $\lvert x\rvert$. Mỗi thừa số trong $d - 1$ thừa số còn lại không quá $\operatorname{house}(x)$. Điều này cho $1 \leq m^d\lvert x\rvert\operatorname{house}(x)^{d-1}$.
:::

Đây là **bất đẳng thức Liouville**. Với $d = 1$, nó nói rằng một phân số khác không có mẫu số $m$ thì có giá trị tuyệt đối ít nhất là $1/m$. Nói chung, nó cần hai điều về $x$: một cận cho một mẫu số, và một cận cho *mọi* liên hợp.

Trong các áp dụng, ta biết một số nguyên $D \geq 1$ sao cho $Dx$ là một số nguyên đại số, và một số $H \geq \operatorname{house}(x)$. Khi đó $\lvert x\rvert \geq D^{-d}H^{-(d-1)}$, vì $D \geq \operatorname{den}(x)$. Nếu $H \geq 1$, thì ta cũng có $\lvert x\rvert \geq (DH)^{-d}$. Dạng này ngắn hơn và yếu hơn một chút.

::: pitfall pit:dgsc-house (Nhà của một số có thể nhỏ hơn một)
Bất đẳng thức $\lvert x\rvert \geq (\operatorname{den}(x)\operatorname{house}(x))^{-d}$ có thể sai. Với $x = \frac13$ và $d = 1$, vế phải bằng $1$. Nó đúng nếu $\operatorname{house}(x) \geq 1$, chẳng hạn với mọi số nguyên đại số khác không (@prop:nfld-house). Trong trường hợp tổng quát, hãy thay nhà của $x$ bằng $\max(1, \operatorname{house}(x))$.
:::

::: example ex:dgsc-golden (Một số bậc hai)
Cho $x = \frac{1 + \sqrt5}{3}$. Tổng của $x$ và liên hợp của nó là $\frac23$, còn tích là $-\frac49$. Vậy đa thức tối tiểu là $x^2 - \frac23x - \frac49$, và $mx$ có đa thức $x^2 - \frac{2m}{3}x - \frac{4m^2}{9}$. Các hệ số của nó là số nguyên khi và chỉ khi $3$ là ước của $m$. Vậy $\operatorname{den}(x) = 3$.

Liên hợp là $\frac{1 - \sqrt5}{3} = -0.41202\ldots$, nên $\operatorname{house}(x) = x = 1.07868\ldots$. Với $d = 2$, @eq:dgsc-liouville cho cận dưới $1/(9 \cdot 1.07868\ldots) = 0.10300\ldots$ cho cả hai liên hợp. Liên hợp nhỏ hơn có giá trị tuyệt đối $0.41202\ldots$.
:::

Cận này cho gì đối với một hiệu? Nếu $p/q$ là một phân số gần một số thực $\beta$ bậc $d$, thì $x = \beta - \frac pq$ có một mẫu số cỡ $q$ và một nhà bị chặn. Vậy $\lvert x\rvert \geq cq^{-d}$, và đây là định lý Liouville trong A5 (@thm:aclo-liouville). Với $d = 2$, các phân số hội tụ của $\beta$ cho thấy rằng không thể cải thiện số mũ.

::: check chk:dgsc-sizes
1. Tìm nhà và mẫu số của $\frac{\sqrt2}{6}$.
2. Cho $x = (\sqrt2 - 1)^{10}$. @eq:dgsc-liouville nói gì, và $x$ có độ lớn bao nhiêu?
3. Vì sao $\operatorname{den}(\sqrt2\cdot\sqrt2/2)$ không bằng $\operatorname{den}(\sqrt2)\operatorname{den}(\sqrt2/2)$?
:::
