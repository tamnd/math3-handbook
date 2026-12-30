---
title: "Iđêan trái và hai phần tử sinh"
source: content/A18-noncommutative-rings/01-weyl-algebra/07-weya-left-ideals.md
source_hash: "ecf0b29c"
translator: agent
reviewed_by: ""
---

Đại số Weyl là vành Noether, nên mỗi iđêan trái đều hữu hạn sinh. Trong đặc số $0$, hai phần tử sinh luôn là đủ, theo một định lý của Stafford. Mục này tính một iđêan trái cần đến hai phần tử sinh, và phát biểu định lý đó.

## Linh hóa tử của x

Trong mục này, $k$ có đặc số $0$. Khi đó $A_1(k)$ tác động lên $k[x]$ qua $\theta$, như trong @sec:weya-basis, và ta viết $P \cdot f$ cho $\theta(P)(f)$. Linh hóa tử của $f$ là iđêan trái gồm mọi $P$ với $P \cdot f = 0$. Với $f = 1$, đó là $A_1 \partial$, một iđêan trái chính (@chk:weya-left-ideals). Với $f = x$ thì khác.

Các phần tử $\partial^2$ và $x\partial - 1$ triệt tiêu $x$: $\partial^2 \cdot x = 0$, và $(x\partial - 1) \cdot x = x - x = 0$.

::: proposition prop:weya-annihilator (Một iđêan trái có hai phần tử sinh) {lean="none: Mathlib has no Weyl algebra and no action of it on Polynomial"}
Cho $k$ là một trường có đặc số $0$, và cho $L$ là linh hóa tử của $x$ trong $A_1(k)$. Khi đó $L = A_1 \partial^2 + A_1 (x\partial - 1)$, và $L$ không là iđêan trái chính.
:::

::: proof
Đặt $L_0 = A_1 \partial^2 + A_1 (x\partial - 1)$. Theo phép tính ở trên, $L_0 \subseteq L$.

Cho $P \in L$. Trong dạng chuẩn của $P$, mỗi số hạng $x^a \partial^b$ với $b \geq 2$ bằng $x^a \partial^{b-2} \cdot \partial^2$. Vậy $P = Q \partial^2 + f(x) \partial + g(x)$ với một $Q$ và các đa thức $f, g$ nào đó. Viết $f = c + x f_1(x)$ với $c \in k$. Khi đó $x f_1 \partial = f_1 (x\partial - 1) + f_1$, nên

$$
P = Q \partial^2 + f_1 (x\partial - 1) + c\, \partial + h(x), \qquad h = g + f_1 .
$$

Hai số hạng đầu nằm trong $L_0 \subseteq L$, nên $c\,\partial + h(x) \in L$. Khi đó $0 = (c\,\partial + h) \cdot x = c + x h$. Số hạng tự do cho $c = 0$, và khi đó $xh = 0$ cho $h = 0$. Vậy $P \in L_0$, và $L = L_0$.

Giả sử $L = A_1 Q$ với một $Q$ nào đó. Khi đó $Q \neq 0$, và $\partial^2 = R Q$ cùng $x\partial - 1 = R' Q$ với các $R, R'$ nào đó. Dùng lọc theo cấp và các ký hiệu của @sec:weya-filtrations. Theo @prop:weya-graded và @lem:weya-symbol-product,

$$
\xi^2 = \sigma(R)\, \sigma(Q), \qquad x \xi = \sigma(R')\, \sigma(Q)
$$

trong $k[x, \xi]$. Một ước chung của $\xi^2$ và $x\xi$ trong $k[x, \xi]$ có dạng $u$ hoặc $u\xi$ với $u \in k$ khác không. Nếu $\sigma(Q) = u$, thì $Q$ có cấp $0$, nên $Q = q(x)$ là một đa thức, và $Q \cdot x = xq = 0$ buộc $q = 0$. Nếu $\sigma(Q) = u\xi$, thì $Q = u\partial + v(x)$, và $Q \cdot x = u + xv = 0$ buộc $u = 0$. Cả hai trường hợp đều mâu thuẫn với $Q \neq 0$. Vậy $L$ không là iđêan trái chính.
:::

Môđun $k[x]$ là môđun cyclic, sinh bởi $1$ và cũng sinh bởi $x$, vì $\partial \cdot x = 1$. Vậy $k[x] \cong A_1/A_1\partial$ và $k[x] \cong A_1/L$ như các môđun trái. Một môđun cyclic có linh hóa tử chính với một phần tử sinh này, và linh hóa tử không chính với một phần tử sinh khác. @fig:weya-left-ideal cho thấy các ký hiệu của $L$.

::: figure fig:weya-left-ideal {fig=a18-weya-left-ideal width=0.7}
Các ký hiệu của iđêan trái $L = A_1 \partial^2 + A_1(x\partial - 1)$ trên lưới các đơn thức $x^a \xi^b$. Các điểm tô đậm tạo thành iđêan $\operatorname{gr} L$ của $k[x, \xi]$ sinh bởi $\xi^2$ và $x\xi$. Iđêan này có hai góc, tại $(0, 2)$ và $(1, 1)$, nên một phần tử sinh là không đủ.
:::

## Định lý Stafford

Trong $k[x, y]$, iđêan $(x, y)^m$ cần $m + 1$ phần tử sinh, vì các lớp của chúng phải sinh ra $(x, y)^m / (x, y)^{m+1}$, một không gian có số chiều $m + 1$. Đại số Weyl hành xử khác.

::: theorem thm:weya-stafford (Hai phần tử sinh là đủ) {lean="none: Mathlib has no Weyl algebra"}
Cho $k$ là một trường có đặc số $0$ và $n \geq 1$. Mọi iđêan trái của $A_n(k)$ sinh bởi hai phần tử, và mọi iđêan phải cũng vậy [@stafford1978].
:::

Đây là **định lý Stafford**. Ta không chứng minh nó. Chứng minh của nó cần nhiều lý thuyết về môđun trên các vành Noether đơn hơn những gì chương này cung cấp. Hai phát biểu tương đương với nhau qua phản tự đẳng cấu $\tau$ của @sec:weya-noetherian. Theo @prop:weya-annihilator, không thể hạ số hai xuống với $A_1(k)$.

Chứng minh của @thm:weya-noetherian đã nói lên một điều về các phần tử sinh: nếu $\operatorname{gr} L$ sinh bởi các ký hiệu của $P_1, \dots, P_r \in L$, thì $L$ sinh bởi $P_1, \dots, P_r$. Với iđêan trái $L$ ở trên, $\operatorname{gr} L$ có hai phần tử sinh $\xi^2$ và $x\xi$, chính là các ký hiệu của hai phần tử sinh của $L$. Thật vậy, $\xi^2 = \sigma(\partial^2)$ và $x\xi = \sigma(x\partial - 1)$ nằm trong $\operatorname{gr} L$. Ngược lại, một phần tử của $L$ có cấp $m \geq 2$ có ký hiệu $f(x) \xi^m$ nằm trong $(\xi^2)$. Một phần tử $f(x) \partial + g(x)$ của $L$ có cấp không quá $1$ thỏa mãn $f + xg = 0$, nên nó bằng $-g(x)(x\partial - 1)$, và ký hiệu của nó nằm trong $(x\xi)$.

::: check chk:weya-left-ideals
1. Chỉ ra rằng linh hóa tử của $1$ trong $A_1(k)$, với $k$ có đặc số $0$, là $A_1 \partial$.
2. Viết $\partial^3 + x^2 \partial - x$ thành $U \partial^2 + V (x\partial - 1)$ với $U, V \in A_1(k)$.
3. Iđêan $(x, y)^3$ trong $k[x, y]$ cần bao nhiêu phần tử sinh?
:::
