---
title: Phép đổi biến và bất biến j
source: content/T4-elliptic-curves/02-group-law/05-glaw-j-invariant.md
source_hash: "f9e5d9aa"
translator: agent
reviewed_by: ""
---

Một đường cong có nhiều phương trình Weierstrass: $y^2 + xy = x^3 - 1$ trở thành $y^2 = x^3 - 27x - 46602$ (@exr:glaw-xy-weierstrass). Mục này tìm các phép thế giữ nguyên dạng của phương trình, và một đại lượng mà chúng giữ nguyên.

## Các phép đổi biến chấp nhận được

Một phép thế phải giữ $O$ và các đường thẳng qua nó. Khi đó trọng số của $x$ và $y$ quy định các nhân tử $u^2$ và $u^3$, với một $u \in K$ khác không nào đó.

::: definition def:glaw-change (Phép đổi biến chấp nhận được)
Một **phép đổi biến chấp nhận được** trên $K$ là một phép thế
$$ x = u^2x' + r , \qquad y = u^3y' + su^2x' + t , $$ {#eq:glaw-change}
với $u, r, s, t \in K$ và $u \neq 0$. Ta viết nó là $[u, r, s, t]$.
:::

Thế @eq:glaw-change vào @eq:glaw-weierstrass rồi chia cho $u^6$. Kết quả là một phương trình Weierstrass với
$$
\begin{aligned} u a_1' &= a_1 + 2s , \\ u^2 a_2' &= a_2 - sa_1 + 3r - s^2 , \\ u^3 a_3' &= a_3 + ra_1 + 2t , \\ u^4 a_4' &= a_4 - sa_3 + 2ra_2 - (t + rs)a_1 + 3r^2 - 2st , \\ u^6 a_6' &= a_6 + ra_4 + r^2a_2 + r^3 - ta_3 - t^2 - rta_1 . \end{aligned}
$$ {#eq:glaw-change-a}
Các phép đổi biến chấp nhận được trên $K$ lập thành một nhóm với phép hợp thành.

Một phép đổi biến chấp nhận được biến đường thẳng thành đường thẳng và giữ cố định $O$, nên nó cho một đẳng cấu nhóm $E(K) \to E'(K)$. Hai phương trình Weierstrass liên hệ với nhau bởi một phép đổi biến chấp nhận được trên $K$ được gọi là *đẳng cấu trên* $K$.

::: example ex:glaw-change-37a (Một phép tịnh tiến trên đường cong có chuẩn dẫn 37)
Trên $y^2 + y = x^3 - x$, phép đổi biến $[1, 0, 0, -\tfrac12]$ cho $a_3' = 0$ và $a_6' = \tfrac14$. Vậy đường cong trở thành $y'^2 = x^3 - x + \tfrac14$, và $(0, 0)$ trở thành $(0, \tfrac12)$.
:::

## Biệt thức thay đổi theo tỉ lệ

::: proposition prop:glaw-delta-scale (Các bất biến thay đổi thế nào)
Dưới phép đổi biến chấp nhận được $[u, r, s, t]$,
$$ u^4c_4' = c_4 , \qquad u^6c_6' = c_6 , \qquad u^{12}\Delta' = \Delta . $$
Nói riêng, $\Delta' \neq 0$ khi và chỉ khi $\Delta \neq 0$.
:::

::: proof
Mọi phép đổi biến chấp nhận được là hợp thành của một phép co giãn $[u, 0, 0, 0]$, một phép tịnh tiến $[1, r, 0, 0]$ và một phép trượt $[1, 0, s, t]$.

Với phép co giãn, $a_i' = u^{-i}a_i$, và $c_4$, $c_6$, $\Delta$ có trọng số 4, 6 và 12.

Phép trượt giữ nguyên $\eta = 2y + a_1x + a_3$, nên nó giữ nguyên các $b_i$. Dưới phép tịnh tiến, các số hạng chứa $r$ triệt tiêu trong $c_4$ và $c_6$, và khi đó $\Delta$ được giữ cố định theo @eq:glaw-identities. Đây là các đồng nhất thức với hệ số nguyên, nên chúng đúng trong mọi đặc số (@exr:glaw-delta-scale).
:::

Trong đặc số khác 2 và 3, một phép đổi biến chấp nhận được giữa hai dạng rút gọn có $s = 0$, $t = 0$ và $r = 0$, theo @eq:glaw-change-a. Vậy nó là một phép co giãn, và
$$ a' = u^{-4}a , \qquad b' = u^{-6}b . $$ {#eq:glaw-short-scaling}

## Bất biến j

Tỉ số của hai đại lượng cùng trọng số không đổi dưới một phép co giãn, và $c_4^3$ và $\Delta$ đều có trọng số 12.

::: definition def:glaw-j-invariant (Bất biến j)
Cho $E$ là một phương trình Weierstrass với $\Delta \neq 0$. **Bất biến j của phương trình Weierstrass** là
$$ j = \frac{c_4^3}{\Delta} . $$ {#eq:glaw-j}
:::

Theo @prop:glaw-delta-scale, $j' = (u^{-4}c_4)^3/(u^{-12}\Delta) = j$. Vậy các đường cong đẳng cấu có cùng bất biến j. Với dạng rút gọn,
$$ j = \frac{(-48a)^3}{-16(4a^3 + 27b^2)} = 1728 \, \frac{4a^3}{4a^3 + 27b^2} . $$ {#eq:glaw-j-short}

Đây là bất biến j của N5. Với $a = -g_2/4$ và $b = -g_3/4$, như trong @sec:glaw-formulas, @eq:glaw-j-short trở thành $1728 g_2^3/(g_2^3 - 27g_3^2)$, chính là giá trị $j(\Lambda)$ của @def:ell-j-invariant.

Các đường cong xuyên suốt có $j = 0$, $1728$ và $110592/37$ (@fig:glaw-j-line), và $y^2 + xy = x^3 - 1$ có $j = -1/431$.

::: figure fig:glaw-j-line {fig=t4-glaw-j-line width=0.95}
Đường thẳng j. Mỗi đường cong eliptic trên $\mathbb{C}$ cho một điểm $j$, và các đường cong đẳng cấu cho cùng một điểm. Các giá trị 0 và 1728 được đánh dấu, với các đường cong xuyên suốt $y^2 = x^3 + 1$ và $y^2 = x^3 - 2$ tại 0, $y^2 = x^3 - x$ tại 1728, và đường cong có chuẩn dẫn 37 tại $110592/37$.
:::

::: theorem thm:glaw-j-classifies (Bất biến j phân loại các đường cong trên một trường đóng đại số)
Cho $K$ là một trường có đặc số khác 2 và 3. Hai đường cong eliptic trên $K$ đẳng cấu trên $K$ thì có cùng bất biến j. Nếu $K$ đóng đại số, thì hai đường cong eliptic trên $K$ có cùng bất biến j là đẳng cấu trên $K$. Hơn nữa, mọi $j_0 \in K$ đều là bất biến j của một đường cong eliptic trên $K$.
:::

::: proof
Khẳng định thứ nhất là @prop:glaw-delta-scale. Với khẳng định thứ hai, đưa cả hai đường cong về các dạng rút gọn $y^2 = x^3 + ax + b$ và $y^2 = x^3 + a'x + b'$ bằng @alg:glaw-short-form. Theo @eq:glaw-j-short, hai bất biến j bằng nhau cho $a^3b'^2 = a'^3b^2$.

Nếu $a = 0$ thì $a' = 0$, và phép co giãn với $u^6 = b/b'$ thỏa mãn theo @eq:glaw-short-scaling. Trường hợp $b = 0$, khi $j = 1728$, cũng vậy với $u^4 = a/a'$. Nếu $ab \neq 0$ thì $a'b' \neq 0$, và @exr:glaw-j-classifies tìm được $u$ với $u^4 = a/a'$ và $u^6 = b/b'$.

Với một $j_0$ cho trước: đường cong $y^2 = x^3 + 1$ có $j = 0$, đường cong $y^2 = x^3 - x$ có $j = 1728$, và với $j_0 \neq 0, 1728$ đường cong
$$ y^2 + xy = x^3 - \frac{36}{j_0 - 1728}x - \frac{1}{j_0 - 1728} $$
có $j = j_0$, như một phép tính $c_4$ và $\Delta$ cho thấy.
:::

Trên $\mathbb{Q}$, các bất biến j bằng nhau là chưa đủ. Một *dạng xoắn* của $E$ là một đường cong trên $K$ đẳng cấu với $E$ trên một bao đóng đại số của $K$ nhưng có thể không đẳng cấu với nó trên $K$.

::: example ex:glaw-twists-j-zero (Hai đường cong với j = 0)
Các đường cong $E_1 : y^2 = x^3 + 1$ và $E_2 : y^2 = x^3 - 2$ đều có $j = 0$. Trên $\bar{\mathbb{Q}}$, phép co giãn với $u^6 = -\tfrac12$ đưa $E_1$ thành $E_2$, theo @eq:glaw-short-scaling với $b = 1$ và $b' = -2$. Trên $\mathbb{Q}$ không có phép đổi biến chấp nhận được nào làm được điều đó: nó sẽ là một phép co giãn, mà $u^6 = -\tfrac12$ không có nghiệm hữu tỉ, vì $u^6 \geq 0$. Các nhóm cũng khác nhau: $E_1(\mathbb{Q})$ hữu hạn, còn $(3, 5)$ có cấp vô hạn trên $E_2$.
:::

Các đường cong $y^2 = x^3 + k$ đều có $j = 0$, và hai đường cong như vậy đẳng cấu trên $\mathbb{Q}$ khi và chỉ khi tỉ số của hai giá trị $k$ là một lũy thừa bậc sáu. Các đường cong số đồng dư $y^2 = x^3 - n^2x$ của Chương 11 đều có $j = 1728$.

## Từ dạng đầy đủ sang dạng rút gọn

Khi 2 và 3 khả nghịch, các phép thế của @sec:glaw-weierstrass hợp thành một phép đổi biến chấp nhận được. Với $u = 1$ nó cho $y^2 = x^3 + a_4'x + a_6'$ với $a_4' = -c_4/48$ và $a_6' = -c_6/864$, và $u = 1/6$ cho @eq:glaw-short-from-long.

::: algorithm alg:glaw-short-form (Dạng rút gọn của một phương trình Weierstrass)
Đầu vào: các hệ số $a_1, a_2, a_3, a_4, a_6$ trong một trường $K$ với $2, 3 \neq 0$.
1. $s \gets -a_1/2$; $r \gets -b_2/12$; $t \gets -(a_3 + ra_1)/2$
2. áp dụng $[1, r, s, t]$ theo @eq:glaw-change-a
3. trả về đường cong $y^2 = x^3 + a_4'x + a_6'$ và phép đổi biến $[1, r, s, t]$
:::

Phương thức `ShortForm` trong `examples/T4/ellcurve/invariants.go` trả về đường cong mới và phép đổi biến. Các phép thử của nó kiểm tra rằng một phép đổi biến tổng quát nhân $\Delta$ với $u^{-12}$ và giữ nguyên $j$.

::: check chk:glaw-j-invariant
1. Bất biến j của $y^2 = x^3 + 17$ là gì?
2. Tìm một phép đổi biến chấp nhận được đưa $y^2 = x^3 + 1$ thành $y^2 = x^3 + 64$.
3. Vì sao $u^6 = -\tfrac12$ có nghiệm trong $\mathbb{C}$ nhưng không có nghiệm trong $\mathbb{R}$?
:::
