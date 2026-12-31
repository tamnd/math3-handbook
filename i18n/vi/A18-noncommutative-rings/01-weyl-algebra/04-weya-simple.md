---
title: "Một miền đơn"
source: content/A18-noncommutative-rings/01-weyl-algebra/04-weya-simple.md
source_hash: "b4d53956"
translator: agent
reviewed_by: ""
---

A6 đã chứng minh rằng $A_1(k)$ là vành đơn khi $k$ có đặc số $0$ (@prop:artw-weyl-simple). Ở đây ta chứng minh, với mọi $n$, rằng $A_n(k)$ là một miền trên mọi trường và là vành đơn trong đặc số $0$. Trong đặc số $p$, tâm lớn của nó cho các iđêan thực sự.

## Miền và vành đơn

::: theorem thm:weya-simple (Đại số Weyl là một miền đơn) {lean="none: Mathlib has no Weyl algebra by generators and relations"}
Cho $k$ là một trường và $n \geq 1$.

1. Với mọi đặc số của $k$, vành $A_n(k)$ là một miền: nếu $P \neq 0$ và $Q \neq 0$, thì $PQ \neq 0$.
2. Nếu $k$ có đặc số $0$, thì $A_n(k)$ là một vành đơn: các iđêan hai phía duy nhất của nó là $0$ và $A_n(k)$.
:::

::: proof
(1) Trang bị cho $A_n(k)$ lọc theo cấp. Theo @prop:weya-graded, vành phân bậc liên kết của nó là vành đa thức $k[x_1, \dots, x_n, \xi_1, \dots, \xi_n]$, và vành này là một [[integral-domain|miền nguyên]] (@prop:pring-several-domain). Cho $P$ và $Q$ khác không. Ký hiệu của chúng khác không, nên $\sigma(P) \sigma(Q) \neq 0$. Theo @lem:weya-symbol-product, $PQ \neq 0$.

(2) Cho $I$ là một iđêan hai phía có một phần tử $P \neq 0$. Với $u \in I$ và mọi $v$, cả $uv$ và $vu$ đều nằm trong $I$, nên $[u, v] \in I$. Ta dùng @lem:weya-brackets để hạ $P$ xuống một hằng số khác không bên trong $I$.

Viết $P = \sum c_{ab}\, x^a \partial^b$, và gọi $m$ là giá trị lớn nhất của $\lvert b \rvert$ với $c_{ab} \neq 0$. Nếu $m > 0$, chọn một số hạng với $c_{ab} \neq 0$ và $\lvert b \rvert = m$, và chọn $i$ với $b_i > 0$. Theo @lem:weya-brackets, $[P, x_i] = \sum c_{ab}\, b_i\, x^a \partial^{b - e_i}$. Các số hạng với $b_i = 0$ biến mất. Các số hạng còn lại giữ các số mũ đôi một khác nhau, và hệ số $c_{ab} b_i$ của số hạng đã chọn khác $0$, vì $b_i$ là một số nguyên dương và $k$ có đặc số $0$. Vậy $[P, x_i]$ là một phần tử khác không của $I$, và giá trị lớn nhất của $\lvert b \rvert$ ở phần tử này là $m - 1$. Sau $m$ bước như vậy, ta có một phần tử khác không $f(x)$ của $I$ không chứa chữ $\partial$ nào.

Bây giờ gọi $d$ là giá trị lớn nhất của $\lvert a \rvert$ trong các số hạng của $f$. Nếu $d > 0$, chọn $i$ sao cho $x_i$ xuất hiện trong một số hạng bậc $d$. Khi đó, cũng vì lý do trên, $[\partial_i, f] = \frac{\partial f}{\partial x_i}$ là một phần tử khác không của $I$ có bậc lớn nhất là $d - 1$. Sau $d$ bước, ta đến một hằng số khác không $c \in I$. Khi đó $1 = c^{-1} c \in I$, nên $I = A_n(k)$.
:::

Tính chất miền cho ta luật giản ước: nếu $PQ = PQ'$ và $P \neq 0$, thì $P(Q - Q') = 0$, nên $Q = Q'$. Tính đơn cho một sự kiện mà @sec:weya-dixmier dùng đến. Cho $\varphi$ là một đồng cấu vành từ $A_n(k)$, với $k$ có đặc số $0$, vào một vành khác không. Hạt nhân của nó là một iđêan hai phía không chứa $1$, nên hạt nhân bằng $0$, và $\varphi$ là đơn ánh.

::: example ex:weya-descent (Hạ xuống một hằng số)
Cho $k$ có đặc số $0$, và cho $I$ là một iđêan hai phía của $A_1(k)$ chứa $P = x + x^2 \partial$. Ba móc cho

$$
[\partial, x + x^2 \partial] = 1 + 2x\partial, \qquad [\partial, 1 + 2x\partial] = 2\partial, \qquad [2\partial, x] = 2 .
$$

Vậy $2 \in I$, và $I = A_1(k)$. @fig:weya-simple vẽ đường đi trên lưới các đơn thức. Trong đặc số $2$, móc đầu tiên đã cho $1$. Nhưng ở đó mọi móc của $x^2$ với một phần tử sinh đều bằng $0$, vì $[\partial, x^2] = 2x$, nên với $x^2$ việc hạ bậc không bắt đầu được.
:::

::: figure fig:weya-simple {fig=a18-weya-simple width=0.7}
Quá trình hạ bậc của @ex:weya-descent trên lưới các đơn thức $x^a \partial^b$ của $A_1(k)$. Một móc với $\partial$ chuyển mỗi điểm sang trái một bước, và một móc với $x$ chuyển nó xuống dưới một bước. Đường đi kết thúc tại gốc tọa độ, hằng số $2$. Mũi tên nét đứt là móc của số hạng $x$ của $P$ với $\partial$: nó cho $1$, và móc tiếp theo triệt tiêu số này.
:::

## Tâm

Tâm $Z(R)$ của một vành $R$ là tập các phần tử giao hoán với mọi phần tử của $R$. Một phần tử giao hoán với mọi phần tử của $A_n(k)$ khi và chỉ khi nó giao hoán với $2n$ phần tử sinh. Vậy $P \in Z(A_n)$ khi và chỉ khi $[\partial_i, P] = 0$ và $[P, x_i] = 0$ với mọi $i$.

::: proposition prop:weya-centre (Tâm của đại số Weyl) {lean="none: Mathlib has Subring.center but no Weyl algebra to apply it to"}
Cho $k$ là một trường.

1. Nếu $k$ có đặc số $0$, thì $Z(A_n(k)) = k$.
2. Nếu $k$ có đặc số $p > 0$, thì $Z(A_n(k))$ là đại số con $k[x_1^p, \dots, x_n^p, \partial_1^p, \dots, \partial_n^p]$. Nó là một vành đa thức theo $2n$ phần tử này. Ngoài ra $A_n(k)$ là một môđun tự do trên $Z(A_n(k))$, với cơ sở gồm $p^{2n}$ đơn thức $x^r \partial^s$ có $0 \leq r_i, s_i < p$ với mọi $i$.
:::

::: proof
Cho $P = \sum c_{ab}\, x^a \partial^b$. Theo @lem:weya-brackets và @prop:weya-basis, $[\partial_i, P] = 0$ khi và chỉ khi $c_{ab}\, a_i = 0$ trong $k$ với mọi $a, b$, và $[P, x_i] = 0$ khi và chỉ khi $c_{ab}\, b_i = 0$ với mọi $a, b$.

(1) Trong đặc số $0$, số nguyên $a_i$ bằng $0$ trong $k$ chỉ khi $a_i = 0$. Vậy $P$ thuộc tâm khi và chỉ khi $c_{ab} = 0$ với mọi $(a, b) \neq (0, 0)$, tức là $P \in k$.

(2) Trong đặc số $p$, số nguyên $a_i$ bằng $0$ trong $k$ khi và chỉ khi $p$ chia hết $a_i$. Vậy $P$ thuộc tâm khi và chỉ khi mỗi số hạng với $c_{ab} \neq 0$ có mọi $a_i$ và mọi $b_i$ chia hết cho $p$. Do đó $Z = Z(A_n(k))$ là bao tuyến tính của các đơn thức $x^{pa} \partial^{pb}$. Các phần tử $x_i^p$ và $\partial_i^p$ thuộc tâm, nên chúng giao hoán với nhau, và $x^{pa} \partial^{pb}$ là tích $\prod_i (x_i^p)^{a_i} \prod_i (\partial_i^p)^{b_i}$. Vì thế $Z$ là đại số con sinh bởi $2n$ phần tử này. Các đơn thức theo chúng là các vectơ cơ sở đôi một khác nhau của $A_n(k)$, nên chúng độc lập, và $Z$ là một vành đa thức $2n$ biến.

Về cơ sở trên $Z$, viết mỗi số mũ thành $a = pa' + r$ và $b = pb' + s$ với $0 \leq r_i, s_i < p$. Vì $\partial^{pb'}$ thuộc tâm,

$$
x^a \partial^b = x^{pa'} x^r \partial^{pb'} \partial^s = \bigl( x^{pa'} \partial^{pb'} \bigr)\, x^r \partial^s .
$$

Phép chia có dư làm cho cặp $((a', b'), (r, s))$ là duy nhất. Vậy các tích của một đơn thức của $Z$ với một trong $p^{2n}$ phần tử $x^r \partial^s$ chạy qua cơ sở của @prop:weya-basis đúng một lần. Do đó mỗi phần tử của $A_n(k)$ là một tổ hợp duy nhất $\sum z_{rs}\, x^r \partial^s$ với $z_{rs} \in Z$.
:::

Như vậy, trong đặc số $p$, vành $A_n(k)$ không đơn. Phần tử $x_1^p$ thuộc tâm, nên $A_n x_1^p$ là một iđêan hai phía, và @exr:weya-xp-ideal chỉ ra rằng đó là một iđêan thực sự. Quá trình hạ bậc của chứng minh hỏng ở đúng chỗ đó: móc $[\partial, x^p] = p x^{p-1}$ bằng $0$. Tâm cũng giải thích @prop:weya-operators: $\partial^p$ thuộc tâm và $\theta(\partial^p) = 0$.

::: check chk:weya-simple
1. Cho $k$ có đặc số $0$. Hạ $x \partial^2$ xuống một hằng số khác không bằng các móc với $x$ và $\partial$.
2. $x^2$ có thuộc tâm của $A_1(k)$ không khi $k$ có đặc số $2$? $x^2$ có thuộc tâm không khi $k = \mathbb{Q}$?
3. Bước nào trong chứng minh của @thm:weya-simple (1) không phụ thuộc vào đặc số, và vì sao?
4. Hạng của $A_2(k)$ trên tâm của nó là bao nhiêu khi $k$ có đặc số $3$?
:::
