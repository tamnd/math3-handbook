---
title: "Lời giải"
source: content/G7-algebraic-varieties/07-bezout-theorem/solutions.md
source_hash: "7fcf7c41"
translator: agent
reviewed_by: ""
---


## Tự kiểm tra

::: answer chk:bzt-opening
1. Hiệu của hai phương trình là $2x - 1 = 0$. Vậy $x = \frac{1}{2}$ và $y = \pm\frac{1}{2}\sqrt{3}$. Hai điểm còn lại là $[1 : i : 0]$ và $[1 : -i : 0]$.
2. Ta được $t^4 - s^4 = 0$, với bốn không điểm khác nhau $[s : t]$: $t = s$, $t = -s$, $t = is$ và $t = -is$. Các điểm là $[1 : 1 : 1]$, $[-1 : 1 : 1]$, $[i : -1 : 1]$ và $[-i : -1 : 1]$. Hai điểm cuối không thực.
3. Trên đường thẳng $y = 0$ phương trình trở thành $x^2(x - 1) = 0$, với không điểm $x = 0$ có cấp $2$. Vậy đường thẳng gặp đường cong hai lần tại gốc tọa độ và một lần tại $(1, 0)$.
:::

::: answer chk:bzt-number
1. Trên $y = x^2$ phương trình thứ hai trở thành $x^2 - x^3 = x^2(1 - x)$. Vành thương thứ nhất là $k[x]_{(x)}/(x^2)$, với số giao $2$. Tại $x = 1$ không điểm có cấp $1$, vậy số giao là $1$.
2. Nhân tử chung là $x$. Theo @prop:bzt-finite số giao vô hạn đúng tại các điểm $[0 : b : c]$. Điểm chung còn lại $[1 : 0 : 0]$ có số giao $1$.
:::

::: answer chk:bzt-rules
1. Ta có $y^2 - x^3 - (y + x)(y - x) = x^2 - x^3$. Vậy số giao là $i_0(x^2(1 - x), y - x) = 2\,i_0(x, y - x) = 2\,i_0(x, y) = 2$. Các bội là $2$ và $1$, và $y = x$ không phải là tiếp tuyến của điểm lùi. Vậy cận dưới $2$ đạt được.
2. Đa thức $x + y^2$ chia hết $x^3 + y^6$. Vậy theo quy tắc 7 ta có thể thay $g$ bằng $y + x^3 - (x^3 + y^6) = y(1 - y^5)$. Khi đó $i_0(f, g) = i_0(f, y) + i_0(f, 1 - y^5) = i_0(x, y) + 0 = 1$.
3. Khi và chỉ khi $F$ và $G$ có cùng tiếp tuyến tại $p$. Đây là trường hợp $m_p(F) = m_p(G) = 1$ của @prop:bzt-multiplicities.
4. Nếu $(f, g)\mathcal{O}$ là iđêan này thì $i_0(f, g) = 3$. Nhưng @prop:bzt-multiplicities cho $i_0(f, g) \ge 2 \cdot 2 = 4$.
:::

::: answer chk:bzt-theorem
1. Số giao tại điểm nút là $2 \cdot 2 = 4$, vì không có tiếp tuyến chung. Các số giao khác có tổng bằng $16 - 4 = 12$, vậy có nhiều nhất $12$ điểm khác.
2. Điều đó được dùng ba lần. Tập các điểm chung là hữu hạn. Trong @eq:bzt-koszul phương trình $PF + QG = 0$ kéo theo $G$ chia hết $P$. Phần 2 của @lem:bzt-graded cần một đường thẳng tránh các điểm chung.
3. Với $y = x^2$ ta được $R = x^4 - x^3$, có bậc $4$. Điểm $[0 : 1 : 0]$ nằm trên $yz = x^2$ và trên $y^2z = x^3$, vậy @prop:bzt-resultant không áp dụng được. Trong phần $y = 1$ các đường cong là $z = x^2$ và $z = x^3$, và chúng có số giao $2$ ở đó. Quả thật $4 + 2 = 6$.
:::

::: answer chk:bzt-consequences
1. Cận là $\frac{1}{2} \cdot 4 \cdot 3 = 6$. Điểm bội ba có giá $3$, vậy có nhiều nhất $3$ điểm kép.
2. Chứng minh cần $d - 1 \ne 0$ trong $k$, và cần cấp của $\varphi''$ là $n - 2$. Điều này đúng nếu $n(n - 1) \ne 0$ trong $k$. Với $yz^3 = x^2z^2 + x^4$ trong đặc số $3$ ta có $d - 1 = 0$, và định thức trong chứng minh có một cột không. Vậy $h_F = 0$. Nhưng gốc tọa độ không phải là điểm uốn, vì tiếp tuyến $y = 0$ có số giao $2$ ở đó.
3. $3 \cdot 5 \cdot 3 = 45$.
:::

::: answer chk:bzt-noether
1. Cho $q \in L$ khác ba điểm đó. Có một đường bậc ba $H = aF + bG$ với $(a, b) \ne (0, 0)$ triệt tiêu tại $q$, và $H \ne 0$. Đường thẳng $L$ gặp $H$ tại bốn điểm, vậy $H = LC$ với một đường conic $C$. Vì $L$ không phải là thành phần của $F$, nó chứa nhiều nhất ba trong chín điểm. Vậy sáu điểm còn lại không nằm trên $L$, và chúng nằm trên $C$.
2. Ta cần điều đó hai lần. Chín điểm là khác nhau, và ở cuối chứng minh $r_3 \in V(QM)$ phải kéo theo $r_3$ nằm trên $M$.
:::

::: answer chk:bzt-degree
1. Số chiều là $1$ và bậc là $4$. Theo @prop:bzt-linear-section một mặt phẳng tổng quát gặp $X$ tại $4$ điểm.
2. Các đường thẳng có bậc $1$, và tổng phải là $1 \cdot 2$. Vậy mỗi đường thẳng có bội $1$.
3. Các điểm ứng với các không điểm của $s^3 - t^3$. Nếu $\operatorname{char} k \ne 3$ thì có ba điểm. Trong đặc số $3$ ta có $s^3 - t^3 = (s - t)^3$, và điểm duy nhất là $[1 : 1 : 1 : 1]$. Mặt phẳng này không tổng quát: các dạng bậc ba hai biến có ba không điểm khác nhau lập thành một tập mở khác rỗng cả trong đặc số $3$.
:::

::: answer chk:bzt-computing
1. Ở đây $r = 2$ và $s = 3$. Bước 6 cho $g - xf = y^2(1 - x)$, vì các số hạng $x^3$ triệt tiêu nhau. Bây giờ $y$ chia hết một đa thức hai lần, và đa thức kia là $-x^2$ trên $y = 0$. Vậy bước 5 xảy ra hai lần và $n = 4$. Phần còn lại là $1 - x$, và đầu ra là $4$.
2. Bước 6 thay $g$ bằng $g - xf = x - x^2y$, rồi bằng $g - f = -xy(1 + x)$. Bước 5 cho $n = 1$, và cặp mới là $-(x + x^2)$, $x + xy$. Đây lại là cặp ban đầu, sai khác thứ tự và một dấu. Vậy nếu không có bước 7 thì chương trình sẽ không bao giờ dừng. Các đường cong có thành phần chung $x = 0$, nhưng không đa thức nào chia hết đa thức kia. Với bước 7 nó trả về $\infty$ ngay khi $n = 5 > 2 \cdot 2$.
3. Nhân tử $q$ có ba không điểm khác nhau trong một trường có $101^3$ phần tử. Vậy $R$ có bốn không điểm cấp $1$. Trên mỗi không điểm đó có một điểm chung, và hai đường conic có bốn điểm chung. Điểm nằm trên $x = 3$ là điểm chung duy nhất trên đường thẳng của nó, vậy ánh xạ Frobenius giữ nó cố định, và nó nằm trong $\mathbb{P}^2(\mathbb{F}_{101})$. Ba điểm còn lại thì không.
:::

## Bài tập

::: solution exr:bzt-parabola-circle
Với $z = 0$ phương trình thứ nhất cho $x = 0$, và $[0 : 1 : 0]$ không nằm trên đường conic thứ hai. Vậy mọi điểm chung là các điểm $(t, t^2)$ của mặt phẳng afin. Đường conic thứ nhất là trơn, và $x - t_0$ là một phần tử đơn trị hóa tại $(t_0, t_0^2)$. Vậy theo @prop:bzt-order số giao ở đó là cấp của không điểm $t_0$ của $q(t) = t^4 + t^2 - 1$.

Với $u = t^2$ ta có $u^2 + u - 1$, có biệt thức $5$ và hạng tử tự do $-1$. Nếu $\operatorname{char} k \ne 2, 5$ thì có hai giá trị $u \neq 0$, mỗi giá trị có hai căn $t$. Vậy có bốn điểm với số giao $1$. Trong đặc số $5$ ta có $q = (t^2 - 2)^2$, và hai điểm $(t, 2)$ với $t^2 = 2$ có số giao $2$. Trong đặc số $2$ ta có $q = (t^2 + t + 1)^2$, và lại có hai điểm với số giao $2$. Tổng là $4$ trong mọi trường hợp.
:::

::: solution exr:bzt-contact
Theo @eq:bzt-line số thứ nhất là cấp của $-x^n$ tại $0$, tức là $n$. Với số thứ hai, quy tắc 7 đổi $y - x^n$ thành $x^m - x^n = x^m(1 - x^{n - m})$. Vậy số giao là $m\,i_0(y - x^m, x) + 0 = m\,i_0(y, x) = m$.
:::

::: solution exr:bzt-quartics
Theo @thm:bzt-bezout các số giao có tổng bằng $16$. Vậy có ít nhất $1$ và nhiều nhất $16$ điểm chung. Một điểm xuất hiện trong @pit:bzt-points. Mười sáu điểm xuất hiện với bốn đường thẳng $x = a_iz$ và bốn đường thẳng $y = a_iz$ với $a_1, \dots, a_4 \in k$ khác nhau. Các đường cong $y^4 = 0$ và $\prod_i(x - a_iz) = 0$ có đúng bốn điểm chung $[a_i : 0 : 1]$, mỗi điểm với số giao $4$.
:::

::: solution exr:bzt-veronese
Cho $z_0, \dots, z_5$ là các tọa độ của $\mathbb{P}^5$. Ta thay sáu đơn thức bậc $2$ vào các dạng bậc $m$ theo các $z_i$. Kết quả là một dạng bậc $2m$ theo $x_0, x_1, x_2$, và mọi đơn thức bậc $2m$ là một tích của $m$ đơn thức bậc $2$. Vậy ánh xạ vào không gian các dạng bậc $2m$ là toàn ánh. Hạt nhân của nó là $I(V)_m$, vì một dạng triệt tiêu trên $V$ khi và chỉ khi nó trở thành $0$. Do đó
$$ \dim S(V)_m = \binom{2m + 2}{2} = (2m + 1)(m + 1) = 2m^2 + 3m + 1 . $$
Số chiều là $2$, và $\deg V = 2! \cdot 2 = 4$. Điều này khớp với @ex:mrat-veronese-degree.
:::

::: solution exr:bzt-two-cusps
Các phần thấp nhất là $y^2$ và $-x^2$. Cả hai bội là $2$, và các tiếp tuyến $y = 0$ và $x = 0$ khác nhau. Vậy $i_0 = 4$ theo @prop:bzt-multiplicities.

Các dạng là $y^2z - x^3$ và $y^3 - x^2z$. Với $z = 0$ ta được $x = 0$ và $y = 0$, vậy không điểm chung nào ở vô cực. Các điểm của đường cong thứ nhất là $(t^2, t^3)$. Thay vào phương trình thứ hai, chúng cho $t^9 - t^4 = t^4(t^5 - 1)$. Với $t \neq 0$ điểm này trơn trên đường cong thứ nhất, và $t = y/x$ là một tọa độ ở gần nó. Vậy số giao là cấp của không điểm của $t^5 - 1$. Nếu $\operatorname{char} k \ne 5$ thì có năm điểm với số giao $1$. Trong đặc số $5$ ta có $t^5 - 1 = (t - 1)^5$, và điểm chung duy nhất còn lại là $(1, 1)$ với số giao $5$. Trong cả hai trường hợp $4 + 5 = 9$.
:::

::: solution exr:bzt-one-double-point
1. Giả sử $F = GH$ với các dạng bậc $a, b \ge 1$ và $a + b = d$. Tại mọi điểm chung của $G$ và $H$ bội của $F$ ít nhất là $2$. Vậy $p$ là điểm chung duy nhất, không có nhân tử chung nào, và $m_p(G) = m_p(H) = 1$. Theo @thm:bzt-bezout $i_p(G, H) = ab \ge d - 1 \ge 2$. Vậy $G$ và $H$ có cùng tiếp tuyến $L$ tại $p$ (@prop:bzt-multiplicities). Các tiếp tuyến của $F$ tại $p$ là các tiếp tuyến của $G$ và của $H$ (@exr:pcrv-product). Do đó $L$ là tiếp tuyến duy nhất của $F$, và $p$ không phải là điểm nút. Nếu $p$ là một điểm lùi thì $F|_L$ khác không và có một không điểm cấp đúng $3$ tại $p$ (@exr:pcrv-one-tangent). Nhưng $F|_L = G|_L \cdot H|_L$, và mỗi nhân tử là $0$ hoặc có một không điểm cấp ít nhất $2$. Vậy $p$ không phải là điểm lùi.
2. Với $d = 2$ lấy $xy$, có điểm nút tại $[0 : 0 : 1]$. Với $d = 3$ lấy đường conic $yz = x^2$ và tiếp tuyến $y = 0$ của nó. Chúng chỉ gặp nhau tại gốc tọa độ của phần $z = 1$. Ở đó $y(y - x^2) = (y - \frac{1}{2}x^2)^2 - \frac{1}{4}x^4$, và đây là một điểm tự tiếp xúc.
:::

::: solution exr:bzt-quartic-three
1. Giả sử đường bậc bốn bất khả quy $F$ có bốn điểm kỳ dị. Chọn một điểm thứ năm $q$ trên $F$. Các đường conic lập thành một không gian xạ ảnh có số chiều $5$, và mỗi điểm là một điều kiện tuyến tính. Vậy có một đường conic $Q$ đi qua năm điểm này. Vì $F$ bất khả quy và có bậc $4$, nó không có nhân tử chung với $Q$. Nhưng khi đó tổng của các số giao ít nhất là $4 \cdot 2 + 1 = 9 > 8$, trái với @thm:bzt-bezout.
2. Cho $F = x^2y^2 + y^2z^2 + z^2x^2$. Xem như một đa thức theo $x$ nó là $(y^2 + z^2)x^2 + y^2z^2$. Hai hệ số không có nhân tử chung. Vậy nếu $F$ khả quy thì nó có hai nhân tử bậc $1$ theo $x$. Khi đó $-(y^2 + z^2)y^2z^2$ là một bình phương trong $k(y, z)$, và $-(y^2 + z^2) = -(y + iz)(y - iz)$ với $i^2 = -1$ cũng vậy. Hai nhân tử tuyến tính không tỉ lệ với nhau vì $\operatorname{char} k \ne 2$. Vậy điều này sai, và $F$ bất khả quy.

   Các đạo hàm là $2x(y^2 + z^2)$, $2y(x^2 + z^2)$ và $2z(x^2 + y^2)$. Nếu $xyz \ne 0$ thì cả ba tổng đều là $0$, vậy $y^2 = -z^2 = x^2$ và $x^2 + y^2 = 2x^2 \ne 0$, điều này không thể xảy ra. Nếu $x = 0$ thì $yz^2 = 0$ và $zy^2 = 0$, vậy $y = 0$ hoặc $z = 0$. Theo tính đối xứng các điểm kỳ dị là $[1 : 0 : 0]$, $[0 : 1 : 0]$ và $[0 : 0 : 1]$. Vậy cận $3$ đạt được.
:::

::: solution exr:bzt-tangent-conic
1. Điểm $[0 : 1 : 0]$ không nằm trên đường bậc ba. Tại điểm $(t, t^2)$ của đường conic đường bậc ba cho $t^6 + 1 - 2t^3 = (t^3 - 1)^2$. Có ba căn bậc ba của $1$, và mỗi căn là một không điểm cấp $2$.
2. Đường bậc ba $F$ bất khả quy (@cor:bzt-smooth-irreducible). Cho $T_i$ là tiếp tuyến tại $p_i$ và $H = T_1T_2T_3$. Các đường cong $F$ và $Q$ không có nhân tử chung, và các điểm chung duy nhất của chúng là các $p_i$, vì $2 + 2 + 2 = 6$. Ta có $i_{p_i}(F, H) \ge i_{p_i}(F, T_i) \ge 2 = i_{p_i}(F, Q)$. Vậy @cor:bzt-noether-smooth cho $H = AF + BQ$ với $A \in k$ và $B$ là một dạng tuyến tính hoặc $0$. Nếu $B = 0$ thì $F$ sẽ chia hết một tích của ba đường thẳng. Vậy $B$ là một đường thẳng. Theo quy tắc 7 và 6, với mọi điểm $q$ ta có
$$ i_q(F, B) + i_q(F, Q) = i_q(F, BQ) = i_q(F, H) = \sum_{i = 1}^{3} i_q(F, T_i) . $$
   Tổng ở vế phải đếm $2p_1 + 2p_2 + 2p_3 + r_1 + r_2 + r_3$, và $Q$ đếm $2p_1 + 2p_2 + 2p_3$. Vậy $B$ gặp $F$ tại đúng $r_1, r_2, r_3$, kể cả bội.

Với đường bậc ba của phần 1 đường thẳng này là $x = 0$. Tiếp tuyến tại $(1, 1)$ là $y + z = 2x$, và nó gặp đường bậc ba một lần nữa tại $[0 : 1 : -1]$.
:::

::: solution exr:bzt-reducible-bound
Cho $F = F_1 \cdots F_c$ với các $F_i$ bất khả quy bậc $d_i$, và viết $m_{p, i} = m_p(F_i)$. Khi đó $m_p = \sum_i m_{p, i}$, vậy
$$ \tfrac{1}{2}m_p(m_p - 1) = \sum_i \tfrac{1}{2}m_{p, i}(m_{p, i} - 1) + \sum_{i < j} m_{p, i}m_{p, j} . $$
Ta lấy tổng trên mọi $p$. Theo @prop:bzt-singular-bound, @prop:bzt-multiplicities và @thm:bzt-bezout kết quả nhiều nhất là
$$ \sum_i \tfrac{1}{2}(d_i - 1)(d_i - 2) + \sum_{i < j} d_id_j . $$
Bây giờ $\frac{1}{2}(d_i - 1)(d_i - 2) = \frac{1}{2}d_i^2 - \frac{3}{2}d_i + 1$. Với $\sum d_i = d$ cận trở thành $\frac{1}{2}d^2 - \frac{3}{2}d + c = \frac{1}{2}(d - 1)(d - 2) + c - 1$.

Vì $c \le d$, vế trái nhiều nhất là $\frac{1}{2}(d - 1)(d - 2) + d - 1 = \frac{1}{2}d(d - 1)$. Nếu đẳng thức xảy ra thì $c = d$, và $F$ là một tích của $d$ đường thẳng khác nhau. Ngược lại, với $d$ đường thẳng khác nhau $\frac{1}{2}m_p(m_p - 1)$ là số các cặp đường thẳng gặp nhau tại $p$. Mỗi cặp gặp nhau tại một điểm, vậy tổng là $\frac{1}{2}d(d - 1)$.
:::

::: solution exr:bzt-multiplicities
1. Ánh xạ được định nghĩa tốt, vì $M^nf \subseteq M^{m + n}$ và $M^mg \subseteq M^{m + n}$. Ảnh của nó là $(I + M^{m + n})/M^{m + n}$, chính là hạt nhân của ánh xạ thứ hai. Ánh xạ thứ hai là toàn ánh. Vì $\dim P/M^j = \frac{1}{2}j(j + 1)$, không gian cuối cùng có số chiều ít nhất là
$$ \tfrac{1}{2}\bigl((m + n)(m + n + 1) - n(n + 1) - m(m + 1)\bigr) = mn , $$
   và đẳng thức xảy ra khi và chỉ khi ánh xạ thứ nhất là đơn ánh.
2. Cho $c$ là một nhân tử chung của $f_m$ và $g_n$ có bậc ít nhất $1$. Đặt $a = g_n/c$ và $b = -f_m/c$. Khi đó $a \notin M^n$. Trong $af + bg$ phần $af_m + bg_n$ là $0$, và mọi số hạng khác có bậc ít nhất $m + n - \deg c + 1$. Với $\deg c = 1$ đây là $m + n$, và ta có thể chọn $c$ tuyến tính, vì $k$ đóng đại số. Vậy ánh xạ không phải là đơn ánh.

   Bây giờ cho $f_m$ và $g_n$ không có nhân tử chung, và cho $af + bg \in M^{m + n}$. Giả sử $a \notin M^n$. Cho $a_i$ là phần thấp nhất của $a$, với $i < n$. Số hạng $a_if_m \ne 0$ có bậc $i + m < m + n$. Vậy nó phải bị triệt tiêu: $b$ có một phần thấp nhất $b_j$ với $j + n = i + m$ và $a_if_m + b_jg_n = 0$. (Nếu $b$ có các số hạng bậc nhỏ hơn thì $b_jg_n$ sẽ là số hạng duy nhất có bậc của nó, mà bậc này nhỏ hơn $m + n$.) Vậy $g_n$ chia hết $a_if_m$, và do đó chia hết $a_i$. Nhưng $i < n$, một mâu thuẫn. Vậy $a \in M^n$, và tương tự $b \in M^m$.

   Cho có một tiếp tuyến chung. Các đa thức có hạng tử tự do khác không là khả nghịch trong $P/M^{m + n}$. Vậy $P/(I + M^{m + n})$ là một thương của $\mathcal{O}/I\mathcal{O}$, và $i_0(f, g) \ge \dim P/(I + M^{m + n}) > mn$. Nếu không có tiếp tuyến chung thì cùng lập luận đó cho $i_0(f, g) \ge mn$.
3. Cho $P_t$ là không gian các dạng bậc $t$, có số chiều $t + 1$ với $t \ge -1$. Với $t \ge m + n - 1$ xét ánh xạ $P_{t - m} \times P_{t - n} \to P_t$, $(a, b) \mapsto af_m + bg_n$. Hạt nhân của nó gồm các cặp $(cg_n, -cf_m)$ với $c \in P_{t - m - n}$. Vậy ảnh có số chiều $(t - m + 1) + (t - n + 1) - (t - m - n + 1) = t + 1$, và ánh xạ là toàn ánh.

   Cho $h = af_m + bg_n$ là một dạng bậc $t \ge m + n - 1$. Khi đó $h - (af + bg)$ chỉ có các số hạng bậc ít nhất $t + 1$. Vậy $M^t \subseteq I + M^{t + 1}$. Cho $N = (M^t\mathcal{O} + I\mathcal{O})/I\mathcal{O}$. Đây là một môđun hữu hạn sinh với $N = MN$, vậy $N = 0$ theo bổ đề Nakayama (@thm:jrad-nakayama). Với $t = m + n - 1$ ta được $M^{m + n - 1}\mathcal{O} \subseteq I\mathcal{O}$. Do đó $\mathcal{O}/I\mathcal{O} = \mathcal{O}/(I + M^{m + n})\mathcal{O} = P/(I + M^{m + n})$, và theo các phần 1 và 2 số chiều của nó là $mn$.

Nếu $p$ không nằm trên cả hai đường cong thì hai vế của bất đẳng thức là $0$, và không có tiếp tuyến chung nào tại $p$.
:::

::: solution exr:bzt-residual
Vì $F$ và $G$ có hữu hạn điểm chung, chúng không có thành phần chung. Chọn một điểm $q$ trên $E$ không phải là một trong $n^2$ điểm. Điều kiện $aF(q) + bG(q) = 0$ là một phương trình tuyến tính cho $(a, b)$. Vậy có một dạng $H = aF + bG$ với $H(q) = 0$ và $(a, b) \ne (0, 0)$. Nó khác $0$, vì $F$ và $G$ không tỉ lệ với nhau. Nó triệt tiêu tại cả $n^2$ điểm. Vậy $E$ và $H$ có ít nhất $mn + 1$ điểm chung. Theo @thm:bzt-bezout chúng có một nhân tử chung. Vì $E$ bất khả quy, $H = EC$ với một dạng $C \neq 0$ bậc $n - m$. Tại $n(n - m)$ điểm còn lại $H$ bằng $0$ còn $E$ thì không. Vậy $C$ bằng $0$ ở đó.

Với $n = 3$ và $m = 2$ đây lại là định lý Pascal.
:::

::: solution exr:bzt-segre
Cho $z_{ij}$ là các tọa độ, với $z_{ij} = x_iy_j$ trên $\Sigma_{a, b}$. Phép thế đưa các dạng bậc $m$ theo các $z_{ij}$ đến các đa thức có bậc $m$ theo các $x_i$ và bậc $m$ theo các $y_j$. Nó là toàn ánh: một đơn thức $x_{i_1} \cdots x_{i_m}y_{j_1} \cdots y_{j_m}$ là ảnh của $z_{i_1j_1} \cdots z_{i_mj_m}$. Một dạng theo các $z_{ij}$ triệt tiêu trên $\Sigma_{a, b}$ khi và chỉ khi ảnh của nó là $0$, vì $k$ vô hạn. Do đó
$$ P(m) = \binom{m + a}{a}\binom{m + b}{b} , $$
với hạng tử cao nhất $m^{a + b}/(a!\,b!)$. Vậy số chiều là $a + b$, và
$$ \deg \Sigma_{a, b} = \frac{(a + b)!}{a!\,b!} = \binom{a + b}{a} . $$
Với $a = 1$ và $b = n$ đây là $n + 1$. Với $a = b = 1$ nó là bậc $2$ của mặt bậc hai.
:::

::: solution exr:bzt-flex-line
Đường bậc ba $F$ bất khả quy (@cor:bzt-smooth-irreducible). Cho $L$ là đường thẳng đi qua $p$ và $q$, và cho $T_x$ là tiếp tuyến tại $x \in V(F)$. Ta có $i_p(F, T_p) = 3$, vậy $T_p$ chỉ gặp $F$ tại $p$. Điều tương tự đúng với $q$. Vậy $L$ không phải là $T_p$ và cũng không phải là $T_q$, và $i_p(F, L) = i_q(F, L) = 1$. Vì tổng là $3$, có một điểm thứ ba $s$ với $i_s(F, L) = 1$, khác $p$ và $q$.

Cho $G = L^2$ và $H = T_pT_qT_s$. Các điểm chung của $F$ và $G$ là $p$, $q$, $s$, mỗi điểm với số giao $2$. Tại các điểm này $i(F, H) \ge 2$. Vậy theo @cor:bzt-noether-smooth $H = AF + BL^2$ với $A \in k$ và $B$ là một dạng tuyến tính hoặc $0$. Ở đây $B \ne 0$, vì $F$ không chia hết một tích của ba đường thẳng. Theo quy tắc 6 và 7
$$ i_x(F, B) + 2\,i_x(F, L) = i_x(F, H) $$
với mọi điểm $x$. Tại $x = p$ điều này cho $i_p(F, B) \ge 3 - 2 = 1$, và tương tự $i_q(F, B) \ge 1$. Vậy $B$ là đường thẳng $L$ sai khác một nhân tử. Tại $x = s$ ta được $i_s(F, H) = 3$. Các đường thẳng $T_p$ và $T_q$ không đi qua $s$. Vậy $i_s(F, T_s) = 3$, và $s$ là một điểm uốn.
:::

::: solution exr:bzt-dual-degree
Theo @cor:bzt-smooth-irreducible $F$ bất khả quy. Cho $C = V(F)$, và cho $T_p$ là tiếp tuyến tại $p$. Ánh xạ $\gamma : C \to \check{\mathbb{P}}^2$, $p \mapsto T_p = [F_x(p) : F_y(p) : F_z(p)]$ là một cấu xạ. Ảnh của nó là đóng (@thm:mrat-complete), vậy ảnh đó là $C^*$.

*Các đường thẳng có hai tiếp điểm.* Ta dùng @exr:tspc-biduality. Với mọi $p \in C$ nằm ngoài một tập hữu hạn $E$ điểm $T_p$ trơn trên $C^*$, và không gian tiếp xúc của $C^*$ ở đó nằm trong đường thẳng $p^\vee$ gồm mọi đường thẳng đi qua $p$. Đường cong $C^*$ không phải là một điểm: nếu không thì mọi $T_p$ là cùng một đường thẳng $T$, và $C \subseteq T$. Vậy $\dim C^* = 1$, và tiếp tuyến của $C^*$ tại $T_p$ là $p^\vee$ với $p \notin E$. Nếu $T_p = T_q$ với $p, q \notin E$ thì $p^\vee = q^\vee$, và $p = q$.

*Một điểm tổng quát.* Đường cong có hữu hạn điểm uốn (@cor:bzt-flexes). Cho $a \in \mathbb{P}^2$ không nằm trên $C$ và cũng không nằm trên các tiếp tuyến tại các điểm uốn và tại các điểm của $E$. Các điểm $a$ này lập thành một tập mở khác rỗng. Dạng $F_a$ là đạo hàm của $F$ theo hướng $a$. Nó khác $0$: nếu không, ta lấy tọa độ với $a = [1 : 0 : 0]$, và $F$ chỉ phụ thuộc vào $y$ và $z$. Khi đó nó là một tích của $d \ge 2$ dạng tuyến tính, nhưng nó bất khả quy. Bậc của $F_a$ là $d - 1$, vậy $F$ không chia hết nó. Theo @thm:bzt-bezout $\sum_p i_p(F, F_a) = d(d - 1)$.

Một điểm $p \in C$ là một không điểm của $F_a$ khi và chỉ khi $a \in T_p$. Trong trường hợp này chọn tọa độ với $p = [0 : 0 : 1]$, $a = [1 : 0 : 0]$ và $T_p : y = 0$. Khi đó $F_a = F_x$. Như trong chứng minh của @cor:bzt-flexes cho $y = \varphi(x)$ là chuỗi lũy thừa của $C$ tại $p$. Cấp của nó là $2$, vì $p$ không phải là điểm uốn. Trên $C$ ta có $f_x = -f_y\varphi'$ với $f_y(p) \ne 0$. Vậy $i_p(F, F_a) = 1$.

*Phép đếm.* Vậy có đúng $d(d - 1)$ điểm $p \in C$ với $a \in T_p$. Các tiếp tuyến của chúng khác nhau: nếu $T_p = T_q$ với $p \ne q$ thì $p \in E$ hoặc $q \in E$, và $a$ không nằm trên đường thẳng này. Vì vậy đường thẳng $a^\vee$ trong $\check{\mathbb{P}}^2$ gặp $C^*$ tại đúng $d(d - 1)$ điểm. Điều này đúng với mọi $a$ trong một tập mở khác rỗng, và theo @prop:bzt-linear-section $\deg C^*$ là số điểm với một đường thẳng tổng quát. Hai tập con mở khác rỗng của $\mathbb{P}^2$ có một điểm chung, vậy $\deg C^* = d(d - 1)$.
:::

::: solution exr:bzt-plucker
Ta giữ các ký hiệu của lời giải trước, và $C_0$ là tập các điểm trơn của $C$. Cho $\Omega = k[[x, y]]$. Nếu $i_p(f, g)$ hữu hạn thì nó cũng là $\dim_k \Omega/(f, g)$, vì $\mathfrak{m}^N \subseteq (f, g)$ với một $N$ nào đó, và $\mathcal{O}/\mathfrak{m}^N = \Omega/(x, y)^N$.

*Phần 1.* Đa tạp $C_X$ của @exr:tspc-biduality ở đây là một đường cong bất khả quy, và nó chứa tập các cặp $(p, T_p)$ với $p \in C_0$ như một tập con mở. Vậy $C^*$ gồm các đường thẳng $T_p$ với $p \in C_0$ và hữu hạn đường thẳng khác. Có hữu hạn điểm uốn: tại một điểm trơn chứng minh của @cor:bzt-flexes cho $h_F(x, \varphi, 1) = (d - 1)^2f_y^3\varphi''$, và biểu thức này khác $0$. Nếu không thì $\varphi$ sẽ là tuyến tính, và vì $\varphi$ có cấp ít nhất $2$, nó sẽ là $0$. Khi đó tiếp tuyến sẽ là một thành phần.

Chọn $a$ nằm ngoài $C$, ngoài các tiếp tuyến tại các điểm uốn, tại các điểm của $E$ và tại các điểm kỳ dị, và ngoài hữu hạn đường thẳng khác trong $C^*$. Như trước, $\sum_p i_p(F, F_a) = d(d - 1)$. Một điểm $p \in C_0$ xuất hiện khi và chỉ khi $a \in T_p$, và khi đó số giao là $1$. Mỗi điểm kỳ dị cũng xuất hiện, vì mọi đạo hàm bằng $0$ ở đó. Ta tính số giao của nó.

Cho $p$ là gốc tọa độ và $a = [1 : 0 : 0]$, sao cho $F_a = F_x$ và đường thẳng $y = 0$ đi qua $p$ và $a$ không phải là tiếp tuyến tại $p$. Cho $q$ là phần thấp nhất của $f$, có bậc $2$. Nó chứa $x^2$ với một hệ số khác $0$. Vậy $q_x$ là phần thấp nhất của $f_x$, có bậc $1$.

- Cho $p$ là một điểm nút. Nếu $q_x$ chia hết $q$ thì theo $2q = xq_x + yq_y$ nó sẽ chia hết $yq_y$. Nó không tỉ lệ với $y$, vậy $q_y$ sẽ là một bội của $q_x$, và $q$ sẽ là một bình phương. Điều này sai. Vậy không có tiếp tuyến chung, và $i_p(F, F_a) = 2 \cdot 1 = 2$.
- Cho $p$ là một điểm lùi. Ta có thể đổi $x$ thành $x + cy$, phép đổi này giữ nguyên $a$ và đường thẳng $y = 0$. Vậy cho tiếp tuyến là $x = 0$, và cho $q = x^2$. Hệ số $c_3$ của $y^3$ trong $f$ khác $0$, vì tiếp tuyến có một không điểm cấp đúng $3$ (@exr:pcrv-one-tangent). Đường cong $f_x = 2x + \cdots$ trơn tại $p$ với tiếp tuyến $x = 0$. Trên nó $x = \psi(y)$ với một chuỗi lũy thừa có cấp ít nhất $2$. Trong $f(\psi(y), y)$ số hạng $c_3y^3$ có cấp $3$, và mọi số hạng khác có cấp ít nhất $4$. Vậy $i_p(F, F_a) = 3$.

Do đó có đúng $d(d - 1) - 2\delta - 3\kappa$ điểm $p \in C_0$ với $a \in T_p$. Các tiếp tuyến của chúng khác nhau như trước, và $a^\vee$ không chứa điểm nào trong hữu hạn điểm khác của $C^*$. Theo @prop:bzt-linear-section số này là $\deg C^*$.

*Phần 2.* Một đường conic bất khả quy là trơn, và cả hai vế là $0$. Cho $d \ge 3$. Theo phần 1 $F$ không chia hết $h_F$, vậy $\sum_p i_p(F, h_F) = 3d(d - 2)$. Một điểm trơn có số giao $i_p(F, T_p) - 2$, theo chứng minh của @cor:bzt-flexes. Ta chứng tỏ rằng một điểm nút có số giao $6$ và một điểm lùi có số giao $8$. Đặt
$$ B = f_{xx}f_y^2 - 2f_{xy}f_xf_y + f_{yy}f_x^2 . $$
Theo @eq:bzt-hessian-affine, đúng modulo $f$, ta có $i_p(F, h_F) = \dim \Omega/(f, B)$.

*Một điểm nút.* Cho các tiếp tuyến là $y = 0$ và $x = 0$. Một điểm nút tương đương hình thức với $y^2 = x^2$. Vậy $f = gh$ trong $\Omega$, trong đó $g$ và $h$ có cấp $1$ và các phần thấp nhất $y$ và $cx$ với $c \neq 0$. Theo bổ đề Hensel $g$ là một phần tử khả nghịch nhân với $y - \varphi(x)$, và ta chuyển phần tử khả nghịch này sang $h$. Vậy cho $g = y - \varphi(x)$, với $\varphi$ có cấp ít nhất $2$. Cấp của $f(x, 0) = -\varphi(x)h(x, 0)$ là $3$ theo giả thiết, và $h(x, 0)$ có cấp $1$. Vậy $\varphi$ có cấp đúng $2$. Trên $y = \varphi(x)$ ta có $f = 0$. Lấy đạo hàm hai lần cho $B = -f_y^3\varphi''$, như trong chứng minh của @cor:bzt-flexes. Ở đây $f_y = h$ trên nhánh này, có cấp $1$, và $\varphi''$ có cấp $0$. Vậy $\Omega/(g, B) = k[[x]]/(x^3)$ có số chiều $3$. Vì $B$ đối xứng theo $x$ và $y$, ta cũng có $\dim \Omega/(h, B) = 3$. Dãy
$$ 0 \longrightarrow \Omega/(h, B) \xrightarrow{\ g\ } \Omega/(gh, B) \longrightarrow \Omega/(g, B) \longrightarrow 0 $$
là khớp. Thật vậy, nếu $gu = \alpha gh + \beta B$ thì $\beta B = 0$ trong miền nguyên $\Omega/(g) = k[[x]]$, trong đó $B \ne 0$. Vậy $\beta = g\beta'$ và $u = \alpha h + \beta'B$. Do đó số giao là $3 + 3 = 6$.

*Một điểm lùi.* Cho tiếp tuyến là $y = 0$. Vành $R = \Omega/(f)$ đẳng cấu với $k[[t^2, t^3]] \subset k[[t]]$, vì một điểm lùi tương đương hình thức với $y^2 = x^3$. Với $b \ne 0$ trong $R$ ta có $\dim R/bR = \operatorname{ord}_t(b)$. Quả thật $\dim k[[t]]/bk[[t]] = \operatorname{ord}_t(b)$, và $\dim k[[t]]/R = 1 = \dim bk[[t]]/bR$. Cho $x(t)$ và $y(t)$ là các ảnh của $x$ và $y$. Đường thẳng $y = 0$ có số giao $3$ với $f$, và $x = 0$ có số giao $2$. Vậy $\operatorname{ord}_t y(t) = 3$ và $\operatorname{ord}_t x(t) = 2$.

Ta viết $f = cy^2 + \cdots$ với $c \ne 0$ và các số hạng bậc ít nhất $3$. Vậy $f_y = 2cy + \cdots$, trong đó các số hạng khác có bậc ít nhất $2$ theo $x$ và $y$, và do đó có cấp ít nhất $4$ theo $t$. Vì vậy $f_y$ có cấp $3$. Đặt $\sigma = y'(t)/x'(t)$, có cấp $2 - 1 = 1$. Từ $f(x(t), y(t)) = 0$ ta được $f_x + \sigma f_y = 0$. Ta lấy đạo hàm của đẳng thức này và chia cho $x'$:
$$ f_{xx} + 2\sigma f_{xy} + \sigma^2f_{yy} + f_y\,\frac{\sigma'}{x'} = 0 . $$
Với $f_x = -\sigma f_y$ ta có $B = f_y^2(f_{xx} + 2\sigma f_{xy} + \sigma^2f_{yy}) = -f_y^3\sigma'/x'$. Cấp của nó là $9 + 0 - 1 = 8$. Vậy $i_p(F, h_F) = 8$.

*Phần 3.* Theo phần 1 đường cong đối ngẫu $C^*$ có bậc $12$. Theo @cor:bzt-flexes $C$ có $24$ điểm uốn kể cả bội, và mỗi điểm được đếm một lần, vì không đường thẳng nào có tiếp xúc cấp $4$. Một tiếp tuyến tại điểm uốn chỉ có một tiếp điểm, vì $3 + 2 > 4$. Vậy $24$ tiếp tuyến này khác nhau, và $C^*$ có $24$ điểm lùi. Cho $\delta$ là số điểm nút của nó. Đường cong $C^*$ bất khả quy, và đường cong đối ngẫu của nó là $C$ (@exr:tspc-biduality), có bậc $4$. Theo phần 1 cho $C^*$
$$ 4 = 12 \cdot 11 - 2\delta - 3 \cdot 24 . $$
Vậy $\delta = 28$. Lời giải này không chứng minh phát biểu về các điểm kỳ dị của $C^*$ mà phần 3 cho phép ta dùng. Về các công thức Plücker hãy xem Chương 9 của cuốn sách của Brieskorn và Knörrer [@brieskornknorrer1986].
:::

::: solution exr:bzt-cayley-bacharach
Vì $\Gamma$ hữu hạn, $F$ và $G$ không có nhân tử chung. Theo @thm:bzt-bezout cả $de$ số giao đều là $1$. Vậy $(F, G)_p$ là iđêan tối đại của $\mathcal{O}_p$ với $p \in \Gamma$, và theo @thm:bzt-noether một dạng nằm trong $(F, G)$ khi và chỉ khi nó triệt tiêu trên $\Gamma$.

*Phần 1.* Giả sử $H$ có bậc $s$, triệt tiêu trên $\Gamma \setminus \{ p \}$, và $H(p) \ne 0$. Cho $\ell_1, \ell_2$ là các dạng tuyến tính độc lập triệt tiêu tại $p$. Khi đó $\ell_iH$ triệt tiêu trên $\Gamma$, vậy $\ell_iH = A_iF + B_iG$ với $\deg A_i = s + 1 - d = e - 2$ hoặc $A_i = 0$. Từ
$$ (\ell_2A_1 - \ell_1A_2)F = (\ell_1B_2 - \ell_2B_1)G $$
ta thấy rằng $G$ chia hết dấu ngoặc thứ nhất. Dấu ngoặc này là $0$ hoặc có bậc $e - 1 < e$. Vậy nó là $0$, và dấu ngoặc thứ hai cũng vậy. Do đó $\ell_1$ chia hết $A_1$ và $B_1$, và $H \in (F, G)$ triệt tiêu tại $p$, một mâu thuẫn.

*Phần 2.* Cho $L$ là một dạng tuyến tính không có không điểm trên $\Gamma$. Cho $B_m \subseteq k^\Gamma$ là không gian các hàm $H/L^m$ trên $\Gamma$ với $H \in S_m$. Hạt nhân của $S_m \to B_m$ là $(F, G)_m$, phần bậc $m$ của iđêan. Vậy $\dim B_m = \dim A_m$ với $A = S/(F, G)$. Đặt $D(j) = \frac{1}{2}(j + 1)(j + 2)$ và $D^+(j) = \dim S_j$, bằng $D(j)$ với $j \ge 0$ và bằng $0$ với $j < 0$. Theo @eq:bzt-koszul
$$ \dim B_m = D^+(m) - D^+(m - d) - D^+(m - e) + D^+(m - d - e) . $$
Với mọi số nguyên $j$ ta có $D(-3 - j) = D(j)$ và $D(-1) = D(-2) = 0$. Vậy $D^+(j) + D^+(-3 - j) = D(j)$. Bốn đối số với $m = s - h$, theo thứ tự ngược lại, là $-3 - h$, $-3 - (h - d)$, $-3 - (h - e)$ và $-3 - (h - d - e)$. Vì vậy
$$ \dim B_h + \dim B_{s - h} = D(h) - D(h - d) - D(h - e) + D(h - d - e) = de , $$
theo phép tính trong chứng minh của @lem:bzt-graded, đúng với mọi số nguyên $h$.

Với $h = 0$ điều này cho $\dim B_s = de - 1$. Vậy $B_s$ là hạt nhân của một dạng tuyến tính $v \mapsto \sum_p \lambda_pv_p$ trên $k^\Gamma$. Mọi $\lambda_p$ đều khác $0$. Thật vậy, nếu $\lambda_p = 0$ thì hàm bằng $1$ tại $p$ và bằng $0$ tại các điểm khác nằm trong $B_s$, trái với phần 1. Vậy
$$ \langle u, v \rangle = \sum_{p \in \Gamma} \lambda_pu_pv_p $$
là một dạng song tuyến tính đối xứng không suy biến trên $k^\Gamma$. Nếu $u \in B_h$ và $v \in B_{s - h}$ thì $uv \in B_s$, vậy $\langle u, v \rangle = 0$. Theo các số chiều, $B_{s - h}$ là toàn bộ không gian trực giao của $B_h$, và ngược lại.

Số thứ nhất trong bài tập là $\dim(B_h \cap k^{\Gamma''})$, trong đó $k^{\Gamma''}$ là không gian các hàm bằng $0$ trên $\Gamma'$. Cho $W$ là ảnh của $B_{s - h}$ dưới phép hạn chế các hàm lên $\Gamma''$. Số chiều của nó là số điều kiện độc lập mà $\Gamma''$ đặt lên các dạng bậc $s - h$. Một hàm $u \in k^{\Gamma''}$ trực giao với $W$ khi và chỉ khi nó trực giao với $B_{s - h}$, tức là khi $u \in B_h$. Dạng này cũng không suy biến trên $k^{\Gamma''}$. Vậy $\dim(B_h \cap k^{\Gamma''}) = |\Gamma''| - \dim W$.

*Phần 3.* Với $d = e = 3$ ta có $s = 3$. Theo phần 1 một đường bậc ba $H$ đi qua tám điểm của $\Gamma$ triệt tiêu trên $\Gamma$. Vậy $H \in (F, G)$, và $H = aF + bG$ với $a, b \in k$.

Lời giải này chỉ xét các cặp đường cong có $de$ điểm chung khác nhau. Với các điểm có bội, ta thay các tập con bằng các iđêan, và điều này có trong bài báo của Eisenbud, Green và Harris [@eisenbudgreenharris1996].
:::

::: solution exr:bzt-compute
Trong một lần chạy với $20000$ cặp, phép thử của chương trình tìm được các số sau.

| Số giao | $6$ | $7$ | $8$ | $9$ |
| --- | --- | --- | --- | --- |
| Số cặp | $19789$ | $209$ | $2$ | $0$ |

*Chứng minh.* Cho $f = y^2 + c_1$ và $g = y^2 + c_2$ là các phương trình với $z = 1$, và $c = c_1 - c_2$. Nếu $c = 0$ thì hai đường cong bằng nhau và số giao là $\infty$. Nếu không thì $i_0(f, g) = i_0(f, c)$. Trên một trường đóng đại số $c$ là một tích của ba dạng tuyến tính theo $x$ và $y$. Với đường thẳng $y = 0$ số giao là cấp $3$ của $f(x, 0)$. Mọi đường thẳng khác đi qua gốc tọa độ không phải là tiếp tuyến của điểm lùi, vậy số giao của nó là $2$. Vậy
$$ i_0(f, g) = 6 + \mu , $$
trong đó $\mu$ là số mũ của lũy thừa cao nhất của $y$ chia hết $c$. Nếu các hệ số của $x^3$ trong $c_1$ và $c_2$ khác nhau thì $\mu = 0$. Trung bình đây là trường hợp của $99$ trong $100$ cặp. Giá trị $7$ cần một phương trình giữa các hệ số, $8$ cần hai, và $9$ cần ba. Các tỉ lệ kỳ vọng vào khoảng $1/100$, $1/10^4$ và $1/10^6$. Vậy $9$ có thể xảy ra, nhưng chương trình sẽ hiếm khi tìm thấy nó.
:::

::: solution exr:bzt-lean
Mathlib biết rằng kết thức bằng $0$ khi và chỉ khi một trong hai đa thức khác $0$ và chúng không nguyên tố cùng nhau. Vậy ta phải nối điều này với một nhân tử chung. Nếu $f$ và $g$ không nguyên tố cùng nhau thì ước chung lớn nhất của chúng không khả nghịch, và nó khác $0$ vì $f \ne 0$. Vậy nó có bậc dương. Ngược lại, một ước chung của các đa thức nguyên tố cùng nhau là khả nghịch, và một phần tử khả nghịch có bậc $0$.

```lean
import Mathlib.RingTheory.Polynomial.Resultant.Basic

open Polynomial

example {k : Type*} [Field k] {f g : k[X]} (hf : f ≠ 0) :
    f.resultant g = 0 ↔ ∃ h : k[X], 0 < h.degree ∧ h ∣ f ∧ h ∣ g := by
  classical
  rw [resultant_eq_zero_iff]
  constructor
  · rintro ⟨-, hn⟩
    have hu : ¬IsUnit (EuclideanDomain.gcd f g) := fun h =>
      hn (EuclideanDomain.gcd_isUnit_iff.mp h)
    have h0 : EuclideanDomain.gcd f g ≠ 0 := fun h =>
      hf (EuclideanDomain.gcd_eq_zero_iff.mp h).1
    exact ⟨_, degree_pos_of_ne_zero_of_nonunit h0 hu,
      EuclideanDomain.gcd_dvd_left f g, EuclideanDomain.gcd_dvd_right f g⟩
  · rintro ⟨h, hd, h1, h2⟩
    refine ⟨Or.inl hf, fun hc => ?_⟩
    have := degree_eq_zero_of_isUnit (hc.isUnit_of_dvd' h1 h2)
    exact hd.ne' this
```
:::
