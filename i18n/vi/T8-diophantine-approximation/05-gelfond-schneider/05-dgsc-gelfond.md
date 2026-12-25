---
title: "Hàm phụ trợ của Gelfond"
source: content/T8-diophantine-approximation/05-gelfond-schneider/05-dgsc-gelfond.md
source_hash: "b6bad721"
translator: agent
reviewed_by: ""
---

Bây giờ cho $\alpha$ và $\beta$ là các số phức. Ta không còn đếm được các không điểm thực, nên ta cần một lý do khác để một đại lượng khác không. Gelfond tìm thấy một lý do như vậy trong các đạo hàm của hàm mũ.

Trong mục này và mục sau, ta cố định các dữ kiện sau. Cho $\lambda \neq 0$ là một số phức sao cho $\alpha = e^\lambda$ là số đại số, và cho $\beta$ là số đại số vô tỉ. Giả sử $\gamma = e^{\beta\lambda}$ cũng là số đại số. Theo @prop:dgsc-logarithms, định lý nói rằng điều này không thể xảy ra. Đặt $K = \mathbb{Q}(\alpha, \beta, \gamma)$ và $d = [K : \mathbb{Q}]$. Chứng minh có bốn bước.

1. Bổ đề Siegel cho một hàm $R$, là một tổng các hàm mũ, có không điểm cấp cao tại $1, \dots, m$.
2. Hàm này không bằng không khắp nơi. Vậy có một đạo hàm $R^{(r)}(l_0)$ khác không, và ta lấy số $r$ nhỏ nhất như vậy.
3. Công thức tích phân Cauchy cho thấy đạo hàm này nhỏ.
4. Sai khác một lũy thừa của $\lambda$, nó là một phần tử của $K$. Vậy bất đẳng thức Liouville cho thấy nó không nhỏ đến thế.

## Hàm và các đạo hàm của nó

Với một số nguyên $q \geq 1$ và các số $\eta_{ab} \in \mathcal{O}_K$, $1 \leq a, b \leq q$, ta xét hàm nguyên
$$ R(z) = \sum_{a=1}^q\sum_{b=1}^q\eta_{ab}e^{(a + b\beta)\lambda z} . $$ {#eq:dgsc-auxiliary}
Nó là một đa thức của hai hàm $\alpha^z = e^{\lambda z}$ và $\alpha^{\beta z} = e^{\beta\lambda z}$. Mỗi lần lấy đạo hàm đem lại một thừa số $(a + b\beta)\lambda$. Tại một số nguyên $l$, ta được
$$ R^{(r)}(l) = \lambda^r\rho_r(l), \qquad \rho_r(l) = \sum_{a,b}\eta_{ab}(a + b\beta)^r\alpha^{al}\gamma^{bl} . $$ {#eq:dgsc-derivatives}
Theo @cor:dlwt-functions, số $\lambda$ siêu việt, nên nói chung đạo hàm $R^{(r)}(l)$ không thuộc $K$. Nhưng $\lambda \neq 0$, và ta chia cho $\lambda^r$. Số $\rho_r(l)$ thuộc $K$, và nó bằng không khi và chỉ khi $R^{(r)}(l)$ bằng không.

Cho $c \geq 1$ là một số nguyên sao cho $c\alpha$, $c\beta$ và $c\gamma$ là các số nguyên đại số. Cho $H \geq 1$ là một số không nhỏ hơn $\operatorname{house}(\alpha)$, $\operatorname{house}(\gamma)$ và $1 + \operatorname{house}(\beta)$. Ta giữ $c$ và $H$ này cho đến hết chứng minh.

## Cách chọn các tham số

Đặt
$$ m = 2d + 2, \qquad q = 2mk, \qquad n = 2mk^2 \qquad (k = 1, 2, 3, \dots) . $$ {#eq:dgsc-parameters}
Khi đó $q^2 = 4m^2k^2 = 2mn$ và $q \leq n$. Số $m$ cố định, và $k$ sẽ tiến ra vô cùng. Ta muốn có không điểm cấp ít nhất $n$ tại $m$ điểm $1, \dots, m$. Đây là $mn$ phương trình $\rho_r(l) = 0$ với $0 \leq r < n$ và $1 \leq l \leq m$. Có $q^2 = 2mn$ ẩn $\eta_{ab}$, gấp đôi số phương trình. Vậy số mũ trong bổ đề Siegel là $1$. @fig:dgsc-parameters cho thấy sự cân đối này.

::: figure fig:dgsc-parameters {fig=t8-dgsc-parameters width=0.8}
Trường hợp $d = 1$, $k = 1$, nên $m = 4$ và $q = n = 8$. Bên trái: mỗi ô là một ẩn $\eta_{ab}$. Bên phải: mỗi ô là một phương trình, với cấp $r$ và điểm $l$. Có $64$ ẩn và $32$ phương trình.
:::

::: proposition prop:dgsc-auxiliary (Hàm phụ trợ của Gelfond) {lean="none: a step of the proof on paper"}
Có một hằng số $C_2 \geq 1$, phụ thuộc vào $\alpha$, $\beta$, $\gamma$ và một cơ sở nguyên của $K$, nhưng không phụ thuộc vào $k$, với tính chất sau. Với mỗi $k$, có các $\eta_{ab} \in \mathcal{O}_K$ không cùng bằng không, với $\operatorname{house}(\eta_{ab}) \leq C_2^nn^{n/2}$, sao cho hàm $R$ của @eq:dgsc-auxiliary có không điểm cấp ít nhất $n$ tại mỗi điểm $1, \dots, m$.
:::

::: proof
Nhân phương trình $\rho_r(l) = 0$ với $c^{n + 2mq}$. Khi đó hệ số của $\eta_{ab}$ là $c^{n + 2mq}(a + b\beta)^r\alpha^{al}\gamma^{bl}$. Đây là một số nguyên đại số, vì bậc theo $\alpha$, $\beta$, $\gamma$ là $r + al + bl \leq n + 2mq$. Ta có $\operatorname{house}(a + b\beta) \leq qH$. Vậy nhà của hệ số này không quá
$$ c^{n+2mq}(qH)^nH^{2mq} \leq (cH)^{(1+2m)n}q^n = (cH)^{(1+2m)n}(2m)^{n/2}n^{n/2} . $$
Ở đây, ta đã dùng $q \leq n$ và $q^2 = 2mn$. Gọi vế phải là $C_1^nn^{n/2}$, với $C_1 = (cH)^{1+2m}(2m)^{1/2}$.

Bây giờ áp dụng phần 2 của @cor:dgsc-siegel-number-field với $mn$ phương trình và $2mn$ ẩn. Số mũ là $1$. Có một nghiệm khác không với
$$ \operatorname{house}(\eta_{ab}) \leq c_K \cdot c_K \cdot 2mn \cdot C_1^nn^{n/2} \leq C_2^nn^{n/2}, \qquad C_2 = 4mc_K^2C_1 , $$
vì $n \leq 2^n$.
:::

Thừa số $n^{n/2}$ đến từ các lũy thừa $(a + b\beta)^r$. Nó là lý do để chọn cỡ $q \approx \sqrt n$. Với ít số mũ hơn, ta sẽ không có đủ ẩn.

## Hàm này khác không

::: lemma lem:dgsc-first-order (Có một đạo hàm khác không) {lean="none: a step of the proof on paper"}
Cho $\eta_{ab}$ là các số không cùng bằng không, và cho $l$ là một số nguyên. Khi đó có một cấp $r$ với $0 \leq r < q^2$ và $\rho_r(l) \neq 0$.
:::

::: proof
Có $q^2$ số $a + b\beta$, và chúng phân biệt vì $\beta$ vô tỉ: từ $a + b\beta = a' + b'\beta$ và $b \neq b'$, ta sẽ được $\beta = (a' - a)/(b - b')$. Gọi chúng là $w_1, \dots, w_{q^2}$, và gọi $c_1, \dots, c_{q^2}$ là các số $\eta_{ab}\alpha^{al}\gamma^{bl}$ theo cùng thứ tự. Vì $\alpha$ và $\gamma$ khác không, có một $c_i$ khác không.

Giả sử $\sum_ic_iw_i^r = 0$ với mọi $r < q^2$. Khi đó $\sum_ic_iP(w_i) = 0$ với mọi đa thức $P$ bậc nhỏ hơn $q^2$. Cố định $j$ và lấy $P(x) = \prod_{i \neq j}(x - w_i)$. Ta được $c_jP(w_j) = 0$, và $P(w_j) \neq 0$. Vậy $c_j = 0$ với mọi $j$, mâu thuẫn.
:::

Với hàm của @prop:dgsc-auxiliary, gọi $r$ là số nguyên nhỏ nhất sao cho $\rho_r(l) \neq 0$ với một $l \in \{1, \dots, m\}$ nào đó. Theo bổ đề, số này tồn tại, và
$$ n \leq r < q^2 = 2mn . $$ {#eq:dgsc-order}
Trong phần sau, ta cần bất đẳng thức thứ nhất và việc $r$ hữu hạn. Ta chọn một điểm $l_0$ trong $1, \dots, m$ với $\rho_r(l_0) \neq 0$, và viết $\rho = \rho_r(l_0)$.

::: example ex:dgsc-parameters (Các tham số cho căn bậc hai của hai)
Cho $\alpha = 2$ và $\beta = \sqrt2$, và giả sử $\gamma = 2^{\sqrt2}$ có bậc hai trên $\mathbb{Q}(\sqrt2)$. Khi đó $d = 4$ và $m = 10$, và @eq:dgsc-parameters cho $q = 20k$ và $n = 20k^2$. Ngay với $k = 1$, đã có $400$ ẩn trong $\mathcal{O}_K$ và $200$ phương trình. Trên $\mathbb{Z}$, đó là $1600$ ẩn và $800$ phương trình. Hàm $R$ có $400$ số hạng $\eta_{ab}2^{(a + b\sqrt2)z}$ và có không điểm cấp ít nhất $20$ tại $1, \dots, 10$. Theo @eq:dgsc-order, cấp $r$ đầu tiên có một giá trị khác không thỏa mãn $20 \leq r < 400$.
:::

::: check chk:dgsc-gelfond
1. Cho $d = 2$ và $k = 3$. Tính $m$, $q$, $n$, số phương trình và số ẩn.
2. Vì sao ta chia cho $\lambda^r$ trước khi dùng bổ đề Siegel?
3. Giả sử $\beta = \frac12$. Những cặp số hạng nào của @eq:dgsc-auxiliary với $1 \leq a, b \leq 3$ có cùng số mũ?
:::
