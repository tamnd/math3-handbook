---
title: "Cung và oval"
source: content/G25-incidence-geometry-and-buildings/05-finite-planes/04-fnpl-ovals.md
source_hash: "e4490031"
translator: agent
reviewed_by: ""
---

Một cônic của mặt phẳng xạ ảnh thực cắt mỗi đường thẳng tại nhiều nhất hai điểm. Trên một trường hữu hạn, điều này cũng đúng, và một cônic của $\mathbf{P}^2(\mathbb{F}_q)$ có $q + 1$ điểm. Tính chất "không có ba điểm nào cùng nằm trên một đường thẳng" chỉ nói về các điểm và các đường thẳng. Vậy tính chất này có nghĩa trong mỗi mặt phẳng xạ ảnh, và nó cho các đối tượng đầu tiên của hình học hữu hạn không phải là các đường thẳng hay các mặt phẳng con. Trong mục này, $\Pi$ là một mặt phẳng xạ ảnh cấp $n \ge 2$.

## Cung

::: definition def:fnpl-arc (Cung, oval và siêu oval) {lean="none: this library has not stated it yet"}
Cho $\Pi$ là một mặt phẳng xạ ảnh cấp $n$. Một tập $K$ gồm các điểm của $\Pi$ sao cho không có ba điểm nào của $K$ cùng nằm trên một đường thẳng là một **cung trong mặt phẳng xạ ảnh** $\Pi$. Ta cũng nói một cung của $\Pi$, và một $k$-cung nếu $K$ có $k$ điểm. Một đường thẳng là một *cát tuyến*, một *tiếp tuyến* hay một *đường thẳng ngoài* của $K$ nếu nó cắt $K$ tại hai điểm, tại một điểm hay không tại điểm nào. Một $(n + 1)$-cung là một **oval trong mặt phẳng xạ ảnh** cấp $n$, hay một oval. Một $(n + 2)$-cung là một **siêu oval**.
:::

Một đường thẳng cắt một cung tại nhiều nhất hai điểm, nên mỗi đường thẳng là một cát tuyến, một tiếp tuyến hay một đường thẳng ngoài. Ba điểm không cùng nằm trên một đường thẳng là một $3$-cung. Một mục tiêu của $\mathbf{P}^2(F)$, tức là bốn điểm không có ba điểm nào cùng nằm trên một đường thẳng (@def:pmap-frame), là một $4$-cung.

::: proposition prop:fnpl-arc-bound (Một cung có thể lớn đến đâu) {lean="none: this library has not stated it yet"}
Cho $K$ là một $k$-cung trong một mặt phẳng xạ ảnh cấp $n \ge 2$.

1. Khi đó $k \le n + 2$.
2. Nếu $k = n + 2$, thì mỗi đường thẳng là một cát tuyến hay một đường thẳng ngoài của $K$, và $n$ chẵn.
3. Nếu $K$ là một oval, thì mỗi điểm của $K$ nằm trên đúng một tiếp tuyến. Vậy một oval có đúng $n + 1$ tiếp tuyến.
:::

::: proof
*Phần 1.* Nếu $K$ rỗng, thì không có gì phải chứng minh. Cho $P \in K$. Mỗi điểm trong $k - 1$ điểm còn lại của $K$ nằm trên đúng một đường thẳng đi qua $P$. Một đường thẳng đi qua $P$ chứa nhiều nhất một điểm nữa của $K$, vì $K$ là một cung. Có $n + 1$ đường thẳng đi qua $P$, nên $k - 1 \le n + 1$.

*Phần 2.* Cho $k = n + 2$ và $P \in K$. Bây giờ $n + 1$ điểm của $K \setminus \{P\}$ nằm trên $n + 1$ đường thẳng đi qua $P$, nhiều nhất một điểm trên mỗi đường thẳng. Vậy mỗi đường thẳng đi qua $P$ chứa đúng một điểm nữa của $K$, và không đường thẳng nào đi qua $P$ là một tiếp tuyến. Điều này đúng với mỗi $P \in K$, nên $K$ không có tiếp tuyến. Mỗi đường thẳng là một cát tuyến hay một đường thẳng ngoài. Mặt phẳng có $n^2 + n + 1 > n + 2$ điểm, nên có một điểm $Q \notin K$. Mỗi điểm của $K$ nằm trên đúng một đường thẳng đi qua $Q$, và mỗi đường thẳng đi qua $Q$ cắt $K$ là một cát tuyến. Vậy các đường thẳng đi qua $Q$ chia $K$ thành các cặp, và $n + 2$ chẵn. Khi đó $n$ chẵn.

*Phần 3.* Cho $k = n + 1$ và $P \in K$. $n$ điểm của $K \setminus \{P\}$ nằm trên $n$ đường thẳng đôi một khác nhau đi qua $P$. Vậy trong $n + 1$ đường thẳng đi qua $P$, có đúng một đường thẳng cắt $K$ chỉ tại $P$. Đường thẳng này là tiếp tuyến duy nhất đi qua $P$. Một tiếp tuyến chỉ chứa một điểm của $K$, nên các điểm khác nhau của $K$ có các tiếp tuyến khác nhau. Điều này cho $n + 1$ tiếp tuyến.
:::

Vậy một siêu oval chỉ có thể tồn tại khi $n$ chẵn. Khi $n$ lẻ, một oval là một cung có kích thước lớn nhất có thể.

## Hạch

Các tiếp tuyến của một oval xử sự theo hai cách khác nhau khi $n$ lẻ và khi $n$ chẵn. Định lý sau mô tả cả hai cách.

::: theorem thm:fnpl-nucleus (Hạch của một oval) {lean="none: this library has not stated it yet"}
Cho $O$ là một oval trong một mặt phẳng xạ ảnh cấp $n \ge 2$.

1. Giả sử $n$ chẵn. Khi đó $n + 1$ tiếp tuyến của $O$ cùng đi qua một điểm $N$, gọi là **hạch của oval** $O$. Tập $O \cup \{N\}$ là một siêu oval, và đó là siêu oval duy nhất chứa $O$.
2. Giả sử $n$ lẻ. Khi đó mỗi điểm không nằm trên $O$ nằm trên không tiếp tuyến nào hoặc nằm trên đúng hai tiếp tuyến.
:::

::: proof
Cho $Q$ là một điểm không nằm trên $O$, và cho $t(Q)$ là số tiếp tuyến đi qua $Q$. Mỗi điểm của $O$ nằm trên đúng một đường thẳng đi qua $Q$. Một cát tuyến đi qua $Q$ chứa hai điểm của $O$, một tiếp tuyến chứa một điểm, và một đường thẳng ngoài không chứa điểm nào. Nếu có $s$ cát tuyến đi qua $Q$, thì
$$ n + 1 = 2 s + t(Q) . $$ {#eq:fnpl-tangent-parity}
Vậy $t(Q)$ và $n + 1$ cùng tính chẵn lẻ.

*Phần 1.* Giả sử $n$ chẵn. Khi đó theo @eq:fnpl-tangent-parity, $t(Q)$ lẻ, nên $t(Q) \ge 1$ với mỗi điểm $Q \notin O$.

Trước hết, cho $Q \notin O$ nằm trên một cát tuyến $m$. Đường thẳng $m$ cắt $O$ tại hai điểm $A$ và $B$, và $m$ có thêm $n - 1$ điểm, tất cả đều không nằm trên $O$. Mỗi tiếp tuyến trong $n + 1$ tiếp tuyến cắt $m$ tại một điểm. Các tiếp tuyến tại $A$ và tại $B$ cắt $m$ tại $A$ và tại $B$. $n - 1$ tiếp tuyến còn lại cắt $m$ tại các điểm không nằm trên $O$. Mỗi điểm trong $n - 1$ điểm của $m \setminus \{A, B\}$ nằm trên ít nhất một tiếp tuyến. Vậy mỗi điểm trong các điểm này nằm trên đúng một tiếp tuyến. Nói riêng, $t(Q) = 1$.

Tiếp theo, cho $Q \notin O$ không nằm trên cát tuyến nào. Khi đó mỗi đường thẳng đi qua $Q$ là một tiếp tuyến hay một đường thẳng ngoài, và @eq:fnpl-tangent-parity với $s = 0$ cho $t(Q) = n + 1$. Vậy $Q$ nằm trên mọi tiếp tuyến.

Cho $x$ là số điểm nằm trên cả $n + 1$ tiếp tuyến. Theo hai bước trên, $n^2 - x$ điểm còn lại không nằm trên $O$ thì nằm trên đúng một tiếp tuyến. (Có $n^2 + n + 1 - (n + 1) = n^2$ điểm không nằm trên $O$.) Bây giờ đếm các cặp $(Q, \ell)$ với $\ell$ là một tiếp tuyến và $Q \in \ell$, $Q \notin O$. Mỗi tiếp tuyến trong $n + 1$ tiếp tuyến có $n$ điểm không nằm trên $O$. Vậy
$$ n (n + 1) = (n^2 - x) \cdot 1 + x (n + 1) = n^2 + x n . $$
Điều này cho $x = 1$. Cho $N$ là điểm nằm trên mọi tiếp tuyến.

Điểm $N$ không nằm trên cát tuyến nào, vì $t(N) = n + 1$ để lại $s = 0$ trong @eq:fnpl-tangent-parity. Một đường thẳng đi qua $N$ là một tiếp tuyến, nên nó cắt $O \cup \{N\}$ tại hai điểm. Một đường thẳng không đi qua $N$ cắt $O \cup \{N\}$ tại nhiều nhất hai điểm, vì $O$ là một cung. Vậy $O \cup \{N\}$ là một $(n + 2)$-cung, tức là một siêu oval.

Cho $H$ là một siêu oval chứa $O$. Siêu oval này có thêm một điểm $X$. Theo phần 2 của @prop:fnpl-arc-bound, mỗi đường thẳng đi qua $X$ cắt $H$ tại đúng hai điểm. Vậy mỗi đường thẳng trong $n + 1$ đường thẳng đi qua $X$ chứa đúng một điểm của $O$, và đường thẳng đó là một tiếp tuyến của $O$. Khi đó $X$ nằm trên mọi tiếp tuyến, nên $X = N$.

*Phần 2.* Giả sử $n$ lẻ. Khi đó theo @eq:fnpl-tangent-parity, $t(Q)$ chẵn với mỗi $Q \notin O$. Cho $\ell$ là một tiếp tuyến, với $\ell \cap O = \{P\}$. $n$ tiếp tuyến còn lại không đi qua $P$, vì $P$ chỉ nằm trên một tiếp tuyến. Vậy các tiếp tuyến đó cắt $\ell$ tại các điểm của $\ell \setminus \{P\}$, và có $n$ điểm như vậy. Mỗi $Q \in \ell \setminus \{P\}$ có $t(Q)$ chẵn và $t(Q) \ge 1$, vì $\ell$ đi qua $Q$. Vậy $t(Q) \ge 2$, và $Q$ nằm trên ít nhất một tiếp tuyến khác $\ell$. $n$ tiếp tuyến còn lại cho mỗi điểm trong $n$ điểm đó đúng một tiếp tuyến như vậy. Vậy $t(Q) = 2$ với mỗi điểm $Q \notin O$ nằm trên một tiếp tuyến. Một điểm $Q \notin O$ không nằm trên tiếp tuyến nào có $t(Q) = 0$.
:::

@fig:fnpl-nucleus cho thấy cả hai trường hợp. Khi $n$ lẻ, định lý chia $n^2$ điểm ở ngoài $O$ thành hai loại. Hai tiếp tuyến khác nhau cắt nhau tại một điểm, và điểm đó không nằm trên tiếp tuyến thứ ba nào. Vậy các điểm nằm trên hai tiếp tuyến tương ứng một-một với các cặp tiếp tuyến, và có $\binom{n + 1}{2} = n(n + 1)/2$ điểm như vậy. $n^2 - n(n + 1)/2 = n(n - 1)/2$ điểm còn lại không nằm trên tiếp tuyến nào. Với một đường elip thực, đó là các điểm ở ngoài và các điểm ở trong, và mặt phẳng hữu hạn sao chép lại hình ảnh này.

::: figure fig:fnpl-nucleus {fig=g25-fnpl-nucleus width=0.9}
Các tiếp tuyến của một oval. Trong (a), $n$ chẵn: mọi tiếp tuyến đều đi qua hạch $N$. Trong (b), $n$ lẻ: một điểm $Q$ ở ngoài oval nằm trên hai tiếp tuyến, và một điểm $R$ ở trong oval không nằm trên tiếp tuyến nào. Hình (a) là một sơ đồ, vì trong mặt phẳng thực, một điểm không thể nằm trên nhiều hơn hai tiếp tuyến của một đường elip.
:::

## Cônic trên một trường hữu hạn

Bây giờ cho $\Pi = \mathbf{P}^2(\mathbb{F}_q)$, với tọa độ thuần nhất $[x : y : z]$. Đặt
$$ C_0 = \{ [x : y : z] : y^2 = x z \} . $$
Nếu $x = 0$, thì $y = 0$, và điểm đó là $[0 : 0 : 1]$. Nếu $x \ne 0$, ta lấy $x = 1$, và khi đó $z = y^2$. Vậy
$$ C_0 = \{ [1 : t : t^2] : t \in \mathbb{F}_q \} \cup \{ [0 : 0 : 1] \} , $$ {#eq:fnpl-conic-points}
và $C_0$ có $q + 1$ điểm.

Trong chương này, một *cônic* của $\mathbf{P}^2(\mathbb{F}_q)$ là ảnh của $C_0$ qua một phép biến đổi xạ ảnh (@def:pmap-projective-transformation). Khi $q$ lẻ, theo @thm:pmap-conic-normal-form, điều này trùng với một cônic xạ ảnh theo nghĩa của @def:pmap-projective-conic. Định nghĩa ở đó dùng một ma trận đối xứng và cần $1 + 1 \ne 0$. Định nghĩa ở đây dùng được cho mỗi $q$, kể cả $q = 2^e$.

::: proposition prop:fnpl-conic-oval (Một cônic là một oval) {lean="none: this library has not stated it yet"}
Mỗi cônic của $\mathbf{P}^2(\mathbb{F}_q)$ là một oval. Các tiếp tuyến của $C_0$ là đường thẳng $x = 0$, tại điểm $[0 : 0 : 1]$, và các đường thẳng
$$ t^2 x - 2 t y + z = 0 $$ {#eq:fnpl-conic-tangent}
tại các điểm $[1 : t : t^2]$. Nếu $q$ chẵn, thì hạch của $C_0$ là $[0 : 1 : 0]$.
:::

::: proof
Cho $\ell$ là đường thẳng $a x + b y + c z = 0$, với $(a, b, c) \ne (0, 0, 0)$. Theo @eq:fnpl-conic-points, điểm $[1 : t : t^2]$ nằm trên $\ell$ khi và chỉ khi $f(t) = c t^2 + b t + a = 0$, và $[0 : 0 : 1]$ nằm trên $\ell$ khi và chỉ khi $c = 0$.

Nếu $c \ne 0$, thì $f$ có bậc $2$ và có nhiều nhất hai nghiệm, và $[0 : 0 : 1] \notin \ell$. Vậy $\ell$ cắt $C_0$ tại nhiều nhất hai điểm. Đường thẳng này là một tiếp tuyến khi và chỉ khi $f$ có đúng một nghiệm $t$. Một đa thức $c s^2 + b s + a$ bậc $2$ trên một trường có đúng một nghiệm $t$ trong trường đó là $c (s - t)^2$, vì nghiệm kia cũng nằm trong trường đó. Điều này cho $b = -2 c t$ và $a = c t^2$, và cho đường thẳng @eq:fnpl-conic-tangent.

Nếu $c = 0$, thì $[0 : 0 : 1] \in \ell$, và $f(t) = b t + a$. Với $b \ne 0$, $f$ có một nghiệm, và $\ell$ là một cát tuyến. Với $b = 0$, ta có $a \ne 0$, $f$ không có nghiệm, và $\ell$ là đường thẳng $x = 0$, đường thẳng này cắt $C_0$ chỉ tại $[0 : 0 : 1]$.

Vậy $C_0$ là một $(q + 1)$-cung, tức là một oval. Một phép biến đổi xạ ảnh biến các đường thẳng lên các đường thẳng và là một song ánh, nên nó biến một oval lên một oval. Vậy mỗi cônic là một oval.

Giả sử $q$ chẵn. Khi đó $2 t = 0$, và @eq:fnpl-conic-tangent là $t^2 x + z = 0$. Đường thẳng này đi qua $[0 : 1 : 0]$, và đường thẳng $x = 0$ cũng vậy. Vậy $[0 : 1 : 0]$ nằm trên mọi tiếp tuyến, và theo @thm:fnpl-nucleus, đó là hạch.
:::

Khi $q$ lẻ, điểm $[0 : 1 : 0]$ nằm trên các tiếp tuyến $z = 0$ (với $t = 0$) và $x = 0$, và không nằm trên tiếp tuyến nào khác, vì $-2 t \ne 0$ với $t \ne 0$. Điều này phù hợp với phần 2 của @thm:fnpl-nucleus.

::: example ex:fnpl-conic-five (Cônic trên $\mathbb{F}_5$)
Trên $\mathbb{F}_5$, các bình phương của $0, 1, 2, 3, 4$ là $0, 1, 4, 4, 1$. Vậy $C_0$ gồm sáu điểm
$$ [0 : 0 : 1], \ [1 : 0 : 0], \ [1 : 1 : 1], \ [1 : 2 : 4], \ [1 : 3 : 4], \ [1 : 4 : 1] . $$
Theo @eq:fnpl-conic-tangent, các tiếp tuyến là $x = 0$ và
$$ z = 0, \quad x + 3 y + z = 0, \quad 4 x + y + z = 0, \quad 4 x + 4 y + z = 0, \quad x + 2 y + z = 0 $$
với $t = 0, 1, 2, 3, 4$. Điểm $[0 : 1 : 0]$ nằm trên đúng hai tiếp tuyến trong số đó, là $x = 0$ và $z = 0$. Điểm $[1 : 0 : 2]$ không nằm trên $C_0$, vì $0 \ne 1 \cdot 2$. Thay điểm này vào sáu phương trình. Ta được $1$, $2$, $3$, $1$, $1$ và $3$, không bao giờ là $0$. Vậy $[1 : 0 : 2]$ không nằm trên tiếp tuyến nào. Phép đếm sau @thm:fnpl-nucleus cho $15$ điểm nằm trên hai tiếp tuyến và $10$ điểm không nằm trên tiếp tuyến nào, và chương trình xác nhận cả hai số này.
:::

::: example ex:fnpl-conic-four (Cônic trên $\mathbb{F}_4$ và hạch của nó)
Cho $\mathbb{F}_4 = \{0, 1, \alpha, \alpha + 1\}$ với $\alpha^2 = \alpha + 1$. Khi đó $(\alpha + 1)^2 = \alpha^2 + 1 = \alpha$. Vậy $C_0$ gồm năm điểm
$$ [0 : 0 : 1], \ [1 : 0 : 0], \ [1 : 1 : 1], \ [1 : \alpha : \alpha + 1], \ [1 : \alpha + 1 : \alpha] . $$
Các tiếp tuyến là $x = 0$ và $t^2 x + z = 0$, tức là
$$ x = 0, \quad z = 0, \quad x + z = 0, \quad (\alpha + 1) x + z = 0, \quad \alpha x + z = 0 . $$
Cả năm tiếp tuyến đều chứa $[0 : 1 : 0]$. Vậy $C_0 \cup \{[0 : 1 : 0]\}$ là một siêu oval có sáu điểm. Chương trình tìm được $168$ siêu oval trong $\mathbf{P}^2(\mathbb{F}_4)$, và mỗi oval của mặt phẳng này là một cônic.
:::

Sự kiện cuối cùng không phải là ngẫu nhiên. Trong @sec:fnpl-segre, ta chứng minh rằng khi $q$ lẻ, mỗi oval của $\mathbf{P}^2(\mathbb{F}_q)$ là một cônic, và ta xem điều gì xảy ra khi $q$ chẵn.

::: check chk:fnpl-ovals
1. Một oval trong một mặt phẳng cấp $n$ có bao nhiêu cát tuyến, bao nhiêu tiếp tuyến và bao nhiêu đường thẳng ngoài?
2. Một siêu oval trong một mặt phẳng cấp $8$ có bao nhiêu cát tuyến và bao nhiêu đường thẳng ngoài?
3. Trong $\mathbf{P}^2(\mathbb{F}_7)$, những tiếp tuyến nào của $C_0$ đi qua $[0 : 1 : 0]$?
:::
