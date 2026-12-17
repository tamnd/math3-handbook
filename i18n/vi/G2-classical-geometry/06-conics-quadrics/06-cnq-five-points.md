---
title: Năm điểm
source: content/G2-classical-geometry/06-conics-quadrics/06-cnq-five-points.md
source_hash: "4e3d7961"
translator: agent
reviewed_by: ""
---

Hai điểm xác định một đường thẳng. Bao nhiêu điểm xác định một cônic? Một cônic $q = a_{11} x^2 + 2 a_{12} xy + a_{22} y^2 + 2 b_1 x + 2 b_2 y + c$ có sáu hệ số, và chỉ các tỉ số của chúng là quan trọng. Mỗi điểm mà cônic phải đi qua cho một phương trình tuyến tính đối với chúng. Vậy ta chờ đợi năm điểm xác định một cônic, như hai điểm xác định một đường thẳng và ba điểm xác định một đường tròn. @fig:cnq-five-points cho thấy năm điểm và cônic của chúng. Mục này chứng minh rằng phép đếm là đúng, và cho biết khi nào nó sai.

## Tiếp tuyến

Cho $P$ là một điểm của một cônic $q$, và cho $v \ne 0$. Trên đường thẳng $P + t v$,
$$ q(P + t v) = \alpha t^2 + 2 \beta t , \qquad \alpha = v^{\mathsf T} A v , \quad \beta = v^{\mathsf T} (A P + b) , $$ {#eq:cnq-restrict}
không có hạng tử tự do, vì $q(P) = 0$.

::: definition def:cnq-tangent (Tiếp tuyến)
Đường thẳng đi qua $P$ với phương $v$ là một tiếp tuyến của $q$ tại $P$ nếu $t = 0$ là một nghiệm kép của @eq:cnq-restrict, tức là nếu $\beta = 0$.
:::

::: proposition prop:cnq-tangent (Tiếp tuyến)
Cho $P$ là một điểm của cônic $q$. Nếu $A P + b \ne 0$, cônic có đúng một tiếp tuyến tại $P$: đường thẳng
$$ \hat P^{\mathsf T} \hat A \hat x = 0 , \qquad \text{hay} \qquad (A P + b) \cdot (x - P) = 0 . $$
Nếu $A P + b = 0$, thì $\hat A \hat P = 0$, mỗi đường thẳng đi qua $P$ là một tiếp tuyến, và $q$ suy biến.
:::

::: proof
Đường thẳng với phương $v$ là một tiếp tuyến khi và chỉ khi $v \cdot (A P + b) = 0$. Nếu $A P + b \ne 0$, các phương $v$ này tạo thành một đường thẳng đi qua $0$, và tiếp tuyến là $(A P + b) \cdot (x - P) = 0$. Khai triển: $(A P + b) \cdot x - P^{\mathsf T} A P - b \cdot P = (A P + b) \cdot x + b \cdot P + c - q(P)$. Vì $q(P) = 0$, biểu thức này là $\hat P^{\mathsf T} \hat A \hat x$. Nếu $A P + b = 0$, thì $0 = q(P) = P^{\mathsf T} (A P + b) + b \cdot P + c = b \cdot P + c$, chính là phần tử cuối của $\hat A \hat P$. Vậy $\hat A \hat P = 0$, và $\det \hat A = 0$.
:::

Vậy $A P + b$, một nửa gradient của $q$ tại $P$, là một pháp vectơ của tiếp tuyến. Một điểm của một cônic không suy biến có đúng một tiếp tuyến. Giao điểm của hai đường thẳng là một điểm mà mỗi đường thẳng đi qua nó là một tiếp tuyến, và chỉ các cônic suy biến mới có những điểm như vậy.

Công thức $\hat X^{\mathsf T} \hat A \hat x = 0$ có nghĩa với mỗi điểm $X$. Nếu $X$ không nằm trên cônic, nó cho [[pole-and-polar>|đường đối cực]] của $X$, mà Chương 9 nghiên cứu. Nếu tiếp tuyến tại $T$ đi qua $X$, thì $\hat X^{\mathsf T} \hat A \hat T = \hat T^{\mathsf T} \hat A \hat X = 0$, nên $T$ nằm trên đường đối cực của $X$. Chẳng hạn, đường đối cực của $(2, 0)$ đối với đường tròn $x^2 + y^2 - 1$ là $2x - 1 = 0$, và các tiếp tuyến kẻ từ $(2, 0)$ tiếp xúc với đường tròn tại $(1/2, \pm \sqrt3/2)$.

## Đường thẳng nằm trong một cônic

Một đường thẳng cắt một cônic tại nhiều nhất hai điểm, vì @eq:cnq-restrict có nhiều nhất hai nghiệm, trừ khi cả đường thẳng nằm trong cônic. Bổ đề sau cho biết khi nào điều đó xảy ra. Ta viết $\ell$ cho một đa thức bậc $1$ và cho đường thẳng $Z(\ell)$ của nó.

::: lemma lem:cnq-line-in-conic (Một đường thẳng nằm trong một cônic)
Nếu một cônic $q$ bằng không tại ba điểm của một đường thẳng $\ell$, thì $q = \ell m$ với một đa thức $m$ bậc nhiều nhất $1$. Đặc biệt $q$ bằng không trên toàn bộ $\ell$, và $q$ suy biến.
:::

::: proof
Chọn tọa độ afin với $\ell = x_2$, theo @eq:cnq-change. Khi đó $q(x_1, 0) = a_{11} x_1^2 + 2 b_1 x_1 + c$ có ba nghiệm, nên $a_{11} = b_1 = c = 0$, và $q = x_2 (2 a_{12} x_1 + a_{22} x_2 + 2 b_2)$.
:::

Một đa thức bậc nhiều nhất $1$ bằng không tại ba điểm không nằm trên một đường thẳng thì bằng không. Một đa thức như vậy bằng không tại hai điểm $P \ne Q$ thì là một bội của đa thức của đường thẳng $PQ$. Ta dùng hai sự kiện này dưới đây.

## Cônic đi qua năm điểm

::: theorem thm:cnq-five-points (Năm điểm xác định một cônic)
Cho $P_1, \dots, P_5$ là năm điểm phân biệt của mặt phẳng.

1. Có một cônic đi qua năm điểm đó.
2. Nếu không có bốn điểm nào trong chúng nằm trên một đường thẳng, cônic này là duy nhất sai khác một thừa số.
3. Nếu không có ba điểm nào trong chúng nằm trên một đường thẳng, cônic này không suy biến. Nếu ba điểm trong chúng nằm trên một đường thẳng, mỗi cônic đi qua chúng đều suy biến.
:::

::: proof
Với phần 1, điều kiện $q(P_i) = 0$ là một phương trình tuyến tính đối với sáu hệ số của $q$. Năm phương trình với sáu ẩn có một nghiệm $q \ne 0$. Nếu phần bậc hai của nó bằng $0$, thì $q$ là một đa thức bậc $1$, vì một hằng số khác không không có không điểm nào. Vậy năm điểm nằm trên đường thẳng $Z(q)$, và đường thẳng kép $q^2$ là một cônic đi qua chúng.

Với phần 2, cho $q_1$ và $q_2$ là các cônic đi qua năm điểm mà không là bội của nhau. Trước hết giả sử ba điểm nằm trên một đường thẳng, chẳng hạn $P_1$, $P_2$, $P_3$ nằm trên $\ell$. Theo @lem:cnq-line-in-conic, $q_1 = \ell m_1$ và $q_2 = \ell m_2$. Các điểm $P_4$ và $P_5$ không nằm trên $\ell$, vì không có bốn điểm nào nằm trên một đường thẳng. Vậy $m_1$ và $m_2$ bằng không tại $P_4$ và $P_5$, và cả hai là bội của đa thức của đường thẳng $P_4 P_5$. Khi đó $q_1$ và $q_2$ là bội của nhau, vô lý. Tiếp theo giả sử không có ba điểm nào nằm trên một đường thẳng. Chọn một điểm $X$ trên đường thẳng $\ell = P_1 P_2$ khác $P_1$ và $P_2$. Có một $q = s q_1 + t q_2$ với $(s, t) \ne (0, 0)$ bằng không tại $X$, vì đó là một phương trình tuyến tính đối với $s$ và $t$, và $q \ne 0$. Bây giờ $q$ bằng không tại $P_1$, $P_2$ và $X$ trên $\ell$. Như trong chứng minh của bổ đề, $q = \ell m$ với $m$ bậc nhiều nhất $1$. Các điểm $P_3$, $P_4$, $P_5$ không nằm trên $\ell$, nên $m$ bằng không tại ba điểm này, mà chúng không nằm trên một đường thẳng. Vậy $m = 0$ và $q = 0$, vô lý.

Với phần 3, nhắc lại từ @sec:cnq-matrices rằng các điểm thực của một cônic suy biến nằm trên nhiều nhất hai đường thẳng. Nếu cônic đi qua năm điểm suy biến, ba trong các điểm sẽ nằm trên một trong các đường thẳng này. Ngược lại, nếu ba trong các điểm nằm trên một đường thẳng, mỗi cônic đi qua chúng chứa đường thẳng đó theo @lem:cnq-line-in-conic.
:::

Trong phần 2 điều kiện là cần thiết: nếu $P_1, \dots, P_4$ nằm trên một đường thẳng $\ell$, mỗi tích $\ell m$ với một đường thẳng $m$ đi qua $P_5$ là một cônic đi qua năm điểm. Để tính cônic, ta giải năm phương trình.

::: example ex:cnq-five-points (Cônic đi qua năm điểm)
Cho $P_1 = (0, 0)$, $P_2 = (3, 1)$, $P_3 = (1, 3)$, $P_4 = (-1, 2)$, $P_5 = (2, -1)$, và viết $q = a x^2 + h xy + a' y^2 + d x + e y + c$. Điểm $P_1$ cho $c = 0$. Đổi chỗ $x$ và $y$ hoán đổi $P_2$ với $P_3$ và $P_4$ với $P_5$, nên cônic đối xứng, với $a' = a$ và $e = d$. Các điểm còn lại cho
$$ 10 a + 3 h + 4 d = 0 , \qquad 5 a - 2 h + d = 0 . $$
Với $a = 11$ nghiệm là $h = 10$ và $d = -35$. Vậy cônic là $11 x^2 + 10 xy + 11 y^2 - 35 x - 35 y = 0$. Phần bậc hai của nó có $\det A = 121 - 25 = 96 > 0$, và $\det \hat A = -3675$ trái dấu với $a_{11}$, nên nó là một elip theo @sec:cnq-affine. Không có ba điểm nào nằm trên một đường thẳng, như phần 3 của định lý đòi hỏi.
:::

::: figure fig:cnq-five-points {fig=g2-cnq-five-points width=0.5}
Năm điểm $P_1, \dots, P_5$ của @ex:cnq-five-points, không có ba điểm nào nằm trên một đường thẳng, và elip $11 x^2 + 10 xy + 11 y^2 - 35 x - 35 y = 0$ đi qua chúng.
:::

## Chùm cônic

Bốn điểm, ít hơn năm một điểm, để lại một tỉ số tự do. Vậy các cônic đi qua bốn điểm tạo thành một họ một tham số.

::: definition def:cnq-pencil (Chùm cônic)
Cho $q_1$ và $q_2$ là các cônic không là bội của nhau. **Chùm cônic** sinh bởi $q_1$ và $q_2$ là họ các đa thức $s q_1 + t q_2$, với $(s, t) \ne (0, 0)$ và sai khác một thừa số.
:::

Mỗi phần tử của chùm đi qua mỗi điểm chung của $q_1$ và $q_2$.

::: proposition prop:cnq-pencil (Chùm cônic đi qua bốn điểm)
Cho $P_1, \dots, P_4$ là bốn điểm, không có ba điểm nào nằm trên một đường thẳng, và cho $\ell_{ij}$ là đa thức của đường thẳng $P_i P_j$. Các cônic đi qua bốn điểm là các phần tử của chùm sinh bởi $\ell_{12} \ell_{34}$ và $\ell_{13} \ell_{24}$. Mỗi phần tử là một cônic, và có đúng ba phần tử suy biến: các cặp đường thẳng $\ell_{12} \ell_{34}$, $\ell_{13} \ell_{24}$ và $\ell_{14} \ell_{23}$.
:::

::: proof
Các đa thức bậc nhiều nhất $2$ bằng không tại bốn điểm tạo thành không gian null của một ma trận $4 \times 6$. Các hàng của nó độc lập. Thật vậy, $\ell_{23} \ell_{24}$ bằng không tại $P_2$, $P_3$, $P_4$ nhưng không bằng không tại $P_1$, vì $P_1$ không nằm trên đường thẳng nào trong hai đường đó, nên hàng của $P_1$ không là tổ hợp của các hàng khác. Điều tương tự đúng với mỗi điểm. Vậy không gian null có số chiều $6 - 4 = 2$. Nó chứa $q_1 = \ell_{12} \ell_{34}$ và $q_2 = \ell_{13} \ell_{24}$. Chúng không là bội của nhau: $q_1$ bằng không trên đường thẳng $\ell_{12}$, nhưng trên đường thẳng này $q_2$ chỉ bằng không tại $P_1$ và $P_2$. Vậy $q_1$ và $q_2$ sinh ra không gian null. Một phần tử có phần bậc hai bằng $0$ sẽ là một đa thức bậc nhiều nhất $1$ bằng không tại bốn điểm không nằm trên một đường thẳng, nên nó sẽ bằng $0$. Vậy mỗi phần tử là một cônic.

Cho $q$ là một phần tử suy biến. Theo @sec:cnq-matrices các điểm thực của nó nằm trên nhiều nhất hai đường thẳng. Các đường thẳng này chứa bốn điểm, và không có ba điểm nào nằm trên một đường thẳng, nên mỗi đường thẳng chứa đúng hai điểm, chẳng hạn $P_1$, $P_2$ trên đường thứ nhất và $P_3$, $P_4$ trên đường thứ hai. Theo @lem:cnq-line-in-conic, $q = \ell_{12} m$, và $m$ bằng không tại $P_3$ và $P_4$. Vậy $q$ là một bội của $\ell_{12} \ell_{34}$. Ba cách chia bốn điểm thành hai cặp cho ba phần tử suy biến.
:::

Nói theo ma trận, các phần tử suy biến là các nghiệm $s : t$ của $\det(s \hat A_1 + t \hat A_2) = 0$, một phương trình thuần nhất bậc $3$.

::: example ex:cnq-pencil (Chùm cônic đi qua các đỉnh của một hình vuông)
Cho bốn điểm là $(\pm 1, \pm 1)$. Các cặp đường thẳng $x^2 - 1$ và $y^2 - 1$ đi qua chúng, nên chùm là $s (x^2 - 1) + t (y^2 - 1)$, với ma trận $\operatorname{diag}(s, t, -s - t)$ và định thức $-s t (s + t)$. Các nghiệm $t = 0$, $s = 0$ và $s = -t$ cho hai đường thẳng đứng, hai đường thẳng nằm ngang và hai đường chéo $x^2 - y^2$. Với $s t > 0$ phần tử là một elip, và là đường tròn $x^2 + y^2 = 2$ khi $s = t$. Với $s t < 0$ và $s \ne -t$ nó là một hypebol. @fig:cnq-pencil cho thấy chùm này.
:::

::: figure fig:cnq-pencil {fig=g2-cnq-pencil width=0.9}
Chùm cônic đi qua bốn điểm $(\pm 1, \pm 1)$. (a) Ba phần tử suy biến của nó: hai đường thẳng đứng, hai đường thẳng nằm ngang và hai đường chéo. (b) Một vài phần tử khác: một đường tròn và hai elip, vẽ nét liền, và bốn hypebol, vẽ nét đứt.
:::

::: check chk:cnq-five-points
1. Tìm tiếp tuyến của elip $x^2 + 4y^2 = 8$ tại điểm $(2, 1)$.
2. Có một cônic đi qua $(0, 0)$, $(1, 0)$, $(2, 0)$, $(0, 1)$, $(1, 1)$ không? Nó có duy nhất không?
3. Tìm ba phần tử suy biến của chùm cônic đi qua $(0, 0)$, $(1, 0)$, $(0, 1)$, $(1, 1)$.
:::
