---
title: "Phần cuối của chứng minh Gelfond"
source: content/T8-diophantine-approximation/05-gelfond-schneider/06-dgsc-proof.md
source_hash: "a214f2ab"
translator: agent
reviewed_by: ""
---

Ta tiếp tục với các dữ kiện của @sec:dgsc-gelfond. Với mỗi $k$, ta có một hàm $R$, một cấp $r \geq n$ và một điểm $l_0$. Mọi đạo hàm của $R$ có cấp nhỏ hơn $r$ đều bằng không tại mọi điểm $1, \dots, m$, và $\rho = \lambda^{-r}R^{(r)}(l_0)$ là một phần tử khác không của $K$. Ta ước lượng $\lvert\rho\rvert$ hai lần.

Mọi hằng số $C_3, C_4, \dots$ đều ít nhất là $1$. Chúng có thể phụ thuộc vào $\alpha$, $\beta$, $\lambda$, $\gamma$ và $K$, và do đó vào $m$, $c$ và $H$. Chúng không phụ thuộc vào $k$, nên chúng không phụ thuộc vào $n$, $q$ hoặc $r$. Ta thường dùng
$$ n \leq r, \qquad q \leq n \leq r, \qquad q^2 = 2mn \leq 2mr . $$ {#eq:dgsc-sizes-of-q}

## Cận dưới

::: lemma lem:dgsc-lower (Đạo hàm không quá nhỏ) {lean="none: a step of the proof on paper"}
Có một hằng số $C_4$ với $\lvert\rho\rvert \geq C_4^{-r}r^{-(d-1)r}$.
:::

::: proof
Số $c^{r + 2mq}\rho$ là một số nguyên đại số, và $r + 2mq \leq (1 + 2m)r$. Vậy $\operatorname{den}(\rho) \leq c^{(1+2m)r}$. Tổng @eq:dgsc-derivatives có $q^2$ số hạng. Theo @prop:dgsc-auxiliary,
$$ \operatorname{house}(\rho) \leq q^2 \cdot C_2^nn^{n/2} \cdot (qH)^r \cdot H^{2mq} \leq 2mr \cdot C_2^rr^{r/2} \cdot (2mr)^{r/2}H^r \cdot H^{2mr} \leq C_3^rr^r . $$
Một thừa số $r^{r/2}$ đến từ các hệ số $\eta_{ab}$, và thừa số kia đến từ các lũy thừa $(a + b\beta)^r$. Bất đẳng thức Liouville (@lem:dgsc-liouville) cho
$$ \lvert\rho\rvert \geq \operatorname{den}(\rho)^{-d}\operatorname{house}(\rho)^{-(d-1)} \geq c^{-(1+2m)dr}C_3^{-(d-1)r}r^{-(d-1)r} . $$
:::

## Cận trên

::: lemma lem:dgsc-upper (Đạo hàm nhỏ) {lean="none: a step of the proof on paper"}
Có một hằng số $C_6$ với $\lvert\rho\rvert \leq C_6^rr^{(3-m)r/2}$.
:::

::: proof
Hàm $R$ có không điểm cấp ít nhất $r$ tại mỗi điểm $1, \dots, m$. Vậy theo @prop:cif-factor, có một hàm nguyên $G$ với $R(z) = G(z)\prod_{l=1}^m(z - l)^r$. Hàm
$$ T(z) = \frac{R(z)}{(z - l_0)^r}\prod_{l \neq l_0}\Bigl(\frac{l_0 - l}{z - l}\Bigr)^r $$
cũng là hàm nguyên, vì nó bằng $G$ nhân với một hằng số. Tích trên bằng $1$ tại $z = l_0$. Chuỗi Taylor của $R$ tại $l_0$ bắt đầu bằng số hạng cấp $r$, nên $T(l_0) = R^{(r)}(l_0)/r!$.

Đặt $t = m(1 + r/q)$. Đường tròn $\lvert z\rvert = t$ bao quanh các điểm $1, \dots, m$ (@fig:dgsc-circles). Theo công thức tích phân Cauchy (@thm:cif-integral-formula), ta có
$$ \frac{R^{(r)}(l_0)}{r!} = \frac{1}{2\pi i}\oint_{\lvert z\rvert = t}\frac{R(z)}{(z - l_0)^{r+1}}\prod_{l \neq l_0}\Bigl(\frac{l_0 - l}{z - l}\Bigr)^r\,dz . $$ {#eq:dgsc-cauchy}

*Các mẫu số.* Trên đường tròn, $\lvert z - l\rvert \geq t - m = mr/q$ với mỗi $l$, và $\lvert l_0 - l\rvert \leq m$. Vậy mỗi thương trong $m - 1$ thương có giá trị tuyệt đối không quá $q/r$.

*Hàm.* Trên đường tròn, $\lvert(a + b\beta)\lambda z\rvert \leq q(1 + \lvert\beta\rvert)\lvert\lambda\rvert t$, và $qt = m(q + r) \leq 2mr$. Vậy
$$ \lvert R(z)\rvert \leq q^2 \cdot C_2^nn^{n/2} \cdot e^{2m(1 + \lvert\beta\rvert)\lvert\lambda\rvert r} \leq C_5^rr^{r/2} . $$

*Gộp lại.* Độ dài của đường tròn là $2\pi t$. Do đó
$$ \frac{\lvert R^{(r)}(l_0)\rvert}{r!} \leq t \cdot C_5^rr^{r/2} \cdot \Bigl(\frac{q}{mr}\Bigr)^{r+1}\Bigl(\frac qr\Bigr)^{(m-1)r} \leq 2C_5^rr^{r/2}\Bigl(\frac qr\Bigr)^{mr} , $$
vì $t \cdot \frac{q}{mr} = \frac{q + r}{r} \leq 2$ và $m \geq 1$. Theo @eq:dgsc-sizes-of-q, $q/r \leq (2m)^{1/2}r^{-1/2}$. Với $r! \leq r^r$ và $\rho = \lambda^{-r}R^{(r)}(l_0)$, ta được
$$ \lvert\rho\rvert \leq \lvert\lambda\rvert^{-r} \cdot r^r \cdot 2C_5^rr^{r/2} \cdot (2m)^{mr/2}r^{-mr/2} \leq C_6^rr^{r + r/2 - mr/2} . $$
:::

::: figure fig:dgsc-circles {fig=t8-dgsc-circles width=0.75}
Trường hợp $m = 4$, $q = 8$, $r = 8$. Hàm có không điểm cấp ít nhất $r$ tại $1, 2, 3, 4$. Đường tròn lấy tích phân có bán kính $m(1 + r/q) = 8$. Khoảng cách từ nó đến các không điểm ít nhất là $mr/q = 4$.
:::

## Mâu thuẫn

::: proof (Chứng minh của @thm:dgsc-main)
Theo @prop:dgsc-logarithms, chỉ cần chứng tỏ rằng các số $\alpha$, $\beta$, $\gamma$ của mục này không tồn tại. Với $m = 2d + 2$, số mũ của cận trên là $(3 - m)/2 = \frac12 - d$. Hai bổ đề cho trong một dòng
$$ C_4^{-r}r^{-(d-1)r} \leq \lvert\rho\rvert \leq C_6^rr^{-(d-\frac12)r}, \qquad\text{nên}\qquad r^{r/2} \leq (C_4C_6)^r . $$ {#eq:dgsc-balance}
Do đó $r \leq (C_4C_6)^2$. Nhưng $r \geq n = 2mk^2$, và $k$ tùy ý, trong khi $C_4$ và $C_6$ không phụ thuộc vào $k$. Với $k$ lớn, đây là một mâu thuẫn.
:::

Các lũy thừa của $r$ quyết định, còn các hằng số không quan trọng (@fig:dgsc-sizes). Trong bảng tổng kết sau đây, mỗi dòng cho một thừa số dạng $r^{er}$ và số mũ $e$ của nó.

| Nguồn | Số mũ $e$ | Cận |
| --- | --- | --- |
| các hệ số $\eta_{ab}$ | $\frac12$ | cả hai |
| các lũy thừa $(a + b\beta)^r$ trong cận của nhà | $\frac12$ | dưới |
| giai thừa $r!$ | $1$ | trên |
| $m$ không điểm cấp $r$ | $-\frac m2$ | trên |

Cận của nhà có số mũ $\frac12 + \frac12 = 1$, và bất đẳng thức Liouville nhân nó với $-(d-1)$. Cận trên có số mũ $\frac12 + 1 - \frac m2$. Để có mâu thuẫn, ta cần $\frac32 - \frac m2 < -(d-1)$, tức là $m > 2d + 1$. Vậy $m = 2d + 2$ là số điểm ít nhất mà lập luận này dùng được. Với $m = 2d + 1$, các lũy thừa của $r$ bằng nhau, và các hằng số sẽ quyết định.

::: figure fig:dgsc-sizes {fig=t8-dgsc-sizes width=0.8}
Hai cận của @eq:dgsc-balance cho $\frac1r\log_{10}\lvert\rho\rvert$ trong trường hợp $d = 2$, với các giá trị $C_4 = C_6 = 10$ để minh họa. Các hệ số góc là $-(d-1)$ và $-(d - \frac12)$. Ở bên phải $r = 10^4$, không có số $\rho$ nào thỏa mãn cả hai.
:::

Mỗi giả thiết có chỗ của nó trong chứng minh. Số $\beta$ phải là số đại số, để $(a + b\beta)^r$ thuộc một trường số. Nó phải vô tỉ, để các số mũ phân biệt (@lem:dgsc-first-order). Và $\lambda \neq 0$ cho phép ta chia cho $\lambda^r$.

::: check chk:dgsc-proof
1. Ở bước nào của chứng minh, việc $r$ là cấp *nhỏ nhất* có một giá trị khác không là quan trọng?
2. Vì sao ta lấy một đường tròn có bán kính tăng như $r/q$ chứ không lấy một đường tròn cố định?
3. Hai số mũ trong @eq:dgsc-balance là gì khi $d = 1$, tức là khi $\alpha$, $\beta$, $\gamma$ hữu tỉ? Vì sao trường hợp này là rỗng ngay từ đầu?
:::
