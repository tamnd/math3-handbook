---
title: "Lời giải"
source: content/G7-algebraic-varieties/11-cubic-surfaces/solutions.md
source_hash: "06fbd4d1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cubs-opening
1. Các điểm là $[s : -s : t : -t]$, $[s : t : -s : -t]$ và $[s : t : -t : -s]$.
2. Các đường thẳng $x + y = z + \omega'w = 0$ với $\omega'^3 = 1$. Đây là ba đường thẳng trong mặt phẳng $x + y = 0$. Một đường thẳng của một cách ghép khác không chứa điểm này: chẳng hạn $x + \omega z = 0$ và $y + \omega'w = 0$ không đúng tại đó.
3. Trong đặc số $3$ ta có $x^3 + y^3 + z^3 + w^3 = (x + y + z + w)^3$. Mặt này là một mặt phẳng và chứa vô hạn đường thẳng.
:::

::: answer chk:cubs-points
1. Không. Các đạo hàm $yz$, $xz$, $xy$ và $-3w^2$ đều bằng $0$ tại $p$. Các đường thẳng của mặt đi qua $p$ là $x = w = 0$ và $y = w = 0$. Thật vậy, cho $[a : b : c : d] \ne p$ là một điểm của một đường thẳng như vậy. Khi đó $ab(c + s) = d^3$ với mọi $s \in k$, nên $ab = 0$ và $d = 0$.
2. Tại ba điểm chung của từng cặp đường thẳng. Theo @prop:cubs-plane-sections đây là các điểm kỳ dị của thiết diện: một điểm chỉ nằm trên một trong ba đường thẳng không phải là điểm kỳ dị.
3. Nếu $H$ là mặt phẳng tiếp xúc tại vô hạn điểm, thì $F_H$ có vô hạn điểm kỳ dị. Nhưng $F_H$ không có nhân tử bội, nên nó chỉ có hữu hạn điểm kỳ dị (@prop:pcrv-finite-singular).
:::

::: answer chk:cubs-planes
1. Với $\lambda = 0$ và $\mu = 0$. Tại các điểm của $l$, nơi $s = 0$, đường conic còn lại có phương trình $\lambda x^2 + \mu z^2 = 0$. Với $\lambda\mu \ne 0$ đây là hai điểm, nên hai đường thẳng còn lại cắt $l$ tại những điểm khác nhau. Với $\mu = 0$ cả hai đường cắt $l$ tại điểm $x = 0$, và với $\lambda = 0$ tại điểm $z = 0$.
2. Các mặt phẳng chứa đường thẳng này là $x = \lambda s$, $w = \mu s$ với các tọa độ $y, z, s$. Thiết diện là $s(\lambda yz - \mu^3s^2)$. Vậy $b = \lambda$, $f = -\mu^3$ và $\Delta = -fb^2 = \lambda^2\mu^3$. Chỉ có hai không điểm, cả hai đều bội, ứng với các mặt phẳng $x = 0$ và $w = 0$. Vậy @thm:cubs-five-planes không đúng với mặt kỳ dị này.
3. Không. Nếu có thì thiết diện sẽ có một nhân tử bội, trái với @prop:cubs-plane-sections.
:::

::: answer chk:cubs-theorem
1. Ở nhiều chỗ. Có năm mặt phẳng tiếp xúc tại ba điểm chứa một đường thẳng, vì các không điểm của $\Delta$ là đơn. Không thiết diện nào có nhân tử bội, nên một mặt phẳng tiếp xúc tại ba điểm có ba đường thẳng khác nhau. Và các đường thẳng của $S$ đi qua một điểm đều nằm trong một mặt phẳng.
2. Nếu một đường thẳng nằm trên $S$, thì đường thẳng liên hợp phức của nó cũng vậy. Vậy các đường thẳng không thực đi thành từng cặp, và số của chúng là số chẵn. Vì $27$ là số lẻ, số các đường thẳng thực là số lẻ.
3. Gọi $l_3$ là đường thẳng thứ ba trong mặt phẳng $H$ của $l_1$ và $l_2$. Mỗi đường thẳng ở ngoài $H$ cắt đúng một trong ba đường. Vậy các đường thẳng không cắt $l_1$ và cũng không cắt $l_2$ là $8$ đường ở ngoài $H$ cắt $l_3$.
:::

::: answer chk:cubs-rational
1. Năm đường cắt chung $n_1, \dots, n_5$. Nếu $\varphi$ là hằng trên một đường cong, thì các điểm của nó ở ngoài $l$ và $m$ nằm trên một đường thẳng cắt $l$ và $m$. Vậy đường cong là đường thẳng này. Các đường $l$ và $m$ không bị co thành điểm, vì một thành phần của $\varphi$ là tọa độ trên chúng.
2. Với $q = ([x : y], [z : w])$ đó là điểm $[xR : yR : 0 : 0] = [x : y : 0 : 0]$ của $l$.
3. Mười đường thẳng cắt $l$, mười đường cắt $m$, và năm đường cắt cả hai. Vậy $15$ đường thẳng cắt ít nhất một trong hai, và $27 - 2 - 15 = 10$ đường không cắt đường nào.
:::

::: answer chk:cubs-six-points
1. Chính đường conic $C$. Một dạng bậc ba của $W$ bằng $0$ tại thêm một điểm của $C$ thì bằng $0$ trên $C$. Khi đó, như trong chứng minh phần 1 của định lý, mọi điểm của $C$ có cùng ảnh.
2. Điểm $u$ không nằm trên đường nào trong $15$ đường thẳng đi qua hai trong sáu điểm và không nằm trên đường nào trong $6$ đường conic.
3. Đường bậc ba này là hợp của đường conic đi qua mọi điểm trừ $p_2$ và của đường thẳng đi qua $p_1$ và $p_2$. Nó có một điểm kép tại $p_1$, và đây là lý do khiến đường thẳng $a_1$ thuộc thiết diện.
:::

::: answer chk:cubs-configuration
1. Hai đường $a_1$ và $a_2$ chéo nhau, nên có năm đường thẳng: $b_3$, $b_4$, $b_5$, $b_6$ và $c_{12}$.
2. Đó là $c_{56}$, đường thẳng duy nhất cắt cả hai.
3. Nhóm nối cả $27$ đường thẳng với nhau, nên $51840/27 = 1920$ phép đối xứng cố định $a_6$.
:::

::: answer chk:cubs-real
1. Các đường thẳng loại thứ nhất, $15$ đường tất cả. Với các đường khác $\rho = (-1 \pm \sqrt{5})/2$. Giả sử một đường như vậy có các phương trình với hệ số hữu tỉ. Khi đó nó sẽ chứa một điểm hữu tỉ có $x_i \ne 0$ với một $i$ nào đó, và $\rho = (x_{i - 1} + x_{i + 1})/x_i$ sẽ là số hữu tỉ.
2. Sáu điểm. Các điểm này có các tọa độ $1$ và $-\omega$ ở hai vị trí và $0$ ở các vị trí khác, và $\omega = 1$ là lựa chọn thực duy nhất. Vậy có một điểm với mỗi cặp tọa độ.
3. Trong mặt phẳng $x + y + z + w = 0$.
:::

::: answer chk:cubs-computing
1. Dạng $xy(x + y)$ khác $0$, nhưng nó bằng $0$ tại cả ba điểm trên $\mathbb{F}_2$ của đường thẳng $z = w = 0$. Một dạng bậc $3$ có thể có ba không điểm trên một đường thẳng.
2. Công thức cho $13^2 + 7 \cdot 13 + 1 = 261$.
3. Trên $\mathbb{F}_7$ mặt này chỉ có $15$ đường thẳng, và mệnh đề cần cả $27$ đường.
:::

## Bài tập

::: solution exr:cubs-triple-plane
Các đạo hàm là $yz$, $xz$, $xy$ và $-3w^2$. Chúng đều bằng $0$ khi và chỉ khi $w = 0$ và hai trong ba tọa độ $x, y, z$ bằng $0$. Vậy các điểm kỳ dị là $[1 : 0 : 0 : 0]$, $[0 : 1 : 0 : 0]$ và $[0 : 0 : 1 : 0]$.

Trong mặt phẳng $z = cw$ ta có các tọa độ $x, y, w$ và thiết diện $cxyw - w^3 = w(cxy - w^2)$. Với $c \ne 0$ đường conic là bất khả quy, và không có nhân tử bội. Với $c = 0$ thiết diện là $-w^3$.

Trong mặt phẳng $z = cx$ thiết diện là $cx^2y - w^3$. Với $c \ne 0$ nó bất khả quy, vì nó có bậc $1$ theo $y$ và hai hệ số $cx^2$ và $-w^3$ của nó không có nhân tử chung. Với $c = 0$ nó lại là $-w^3$. Vậy chỉ mặt phẳng $z = 0$ cho một nhân tử bội. Một mặt bậc ba trơn không có mặt phẳng nào như vậy, theo @prop:cubs-plane-sections.
:::

::: solution exr:cubs-clebsch-line
Theo @prop:cubs-clebsch mặt này chứa các đường thẳng với $x_0 + x_1 = 0$, trong đó hai trong ba tọa độ $x_2, x_3, x_4$ có tổng $0$ và tọa độ thứ ba bằng $0$. Đó là
$$ x_0 + x_1 = x_2 + x_3 = x_4 = 0 , \quad x_0 + x_1 = x_2 + x_4 = x_3 = 0 , \quad x_0 + x_1 = x_3 + x_4 = x_2 = 0 . $$
Cả ba đường đều chứa điểm $[1 : -1 : 0 : 0 : 0]$. Theo @prop:cubs-three-lines nhiều nhất là ba đường thẳng của một mặt bậc ba trơn đi qua một điểm, nên không có thêm đường nào.
:::

::: solution exr:cubs-ten
Các đường thẳng cắt $a_1$ là $b_2, \dots, b_6$ và $c_{12}, \dots, c_{16}$. Hai đường $b_j$ và $c_{1j}$ cắt nhau, nên năm mặt phẳng chứa $a_1, b_j, c_{1j}$ với $j = 2, \dots, 6$.

Các đường thẳng cắt $c_{12}$ là $a_1, a_2, b_1, b_2$ và sáu đường $c_{ij}$ với $i, j \in \{3, 4, 5, 6\}$. Các mặt phẳng chứa $c_{12}$ và một trong các cặp
$$ a_1, b_2 \qquad a_2, b_1 \qquad c_{34}, c_{56} \qquad c_{35}, c_{46} \qquad c_{36}, c_{45} . $$
:::

::: solution exr:cubs-fermat-tritangent
*Loại thứ nhất.* Gọi $x_i$ và $x_j$ là hai trong bốn tọa độ và $x_m, x_n$ là hai tọa độ còn lại. Cho $\omega^3 = 1$. Trong mặt phẳng $x_i + \omega x_j = 0$ ta có $x_i^3 + x_j^3 = 0$, nên thiết diện là $x_m^3 + x_n^3 = \prod_\eta (x_m + \eta x_n)$ với $\eta^3 = 1$. Đây là ba đường thẳng, và cả ba đều chứa điểm với $x_m = x_n = 0$. Có $6 \cdot 3 = 18$ mặt phẳng như vậy.

*Loại thứ hai.* Trước hết xét mặt phẳng $x + y + z + w = 0$. Ta đặt $w = -(x + y + z)$. Khi đó
$$ x^3 + y^3 + z^3 - (x + y + z)^3 = -3(x + y)(y + z)(z + x) . $$
Các đường thẳng là $x + y = z + w = 0$, $y + z = x + w = 0$ và $z + x = y + w = 0$. Một điểm chung thỏa mãn $x + y = y + z = z + x = 0$, nên $x = z = -y$ và $2x = 0$. Vì $\operatorname{char} k \ne 2$, không có điểm chung nào, và các đường thẳng tạo thành một tam giác.

Các phép nhân $y$, $z$, $w$ với các căn bậc ba của $1$ chuyển mặt thành chính nó. Vậy các mặt phẳng $x + \omega_1y + \omega_2z + \omega_3w = 0$ với $\omega_i^3 = 1$ cũng là các mặt phẳng tiếp xúc tại ba điểm, và các đường thẳng của chúng tạo thành một tam giác. Có $3^3 = 27$ mặt phẳng như vậy.

*Không có mặt phẳng nào khác.* Các mặt phẳng trong hai danh sách khác nhau, và $18 + 27 = 45$. Theo @prop:cubs-numbers đó là tất cả. Vậy ba đường thẳng cùng đi qua một điểm đúng trong $18$ mặt phẳng loại thứ nhất.
:::

::: solution exr:cubs-triple-cover
*Phần 1.* Các đạo hàm của $w^3 - f$ là $3w^2$ và $-f_x$, $-f_y$, $-f_z$. Tại một không điểm chung của chúng và của $w^3 - f$ ta có $w = 0$, nên $f$ và các đạo hàm của nó bằng $0$ tại $(x, y, z)$. Vì $f$ trơn, ta cũng có $x = y = z = 0$. Vậy không có điểm kỳ dị nào.

*Phần 2.* Ta chọn các tọa độ của mặt phẳng sao cho $t$ là $y = 0$ và $p$ là $x = 0$ trên $t$. Dạng $f$ trên $t$ có bậc $3$ và một không điểm cấp $3$ tại $p$, nên nó là $cx^3$. Ta có $c \ne 0$: nếu không thì $y$ chia hết $f$. Nhưng một dạng trơn bậc $3$ là bất khả quy, vì các điểm chung của hai nhân tử là điểm kỳ dị. Mặt phẳng chứa $t$ và $[0 : 0 : 0 : 1]$ là $y = 0$, và thiết diện là $w^3 - cx^3$. Nó là tích của ba dạng tuyến tính khác nhau theo $x$ và $w$, tất cả đều bằng $0$ tại $p$. Vậy mặt phẳng chứa ba đường thẳng đi qua $p$.

*Phần 3.* Cho $L$ là một đường thẳng trên mặt. Nó không chứa điểm $e = [0 : 0 : 0 : 1]$, vì $e$ không nằm trên mặt. Vậy phép chiếu từ $e$ chuyển $L$ thành một đường thẳng $t$ của mặt phẳng, và $w$ là một dạng tuyến tính $g$ trên $t$ với $g^3 = f$ trên $t$. Ta có $g \ne 0$, vì $f$ bất khả quy. Vậy $f$ trên $t$ có một không điểm cấp $3$ tại không điểm của $g$, và $t$ là một tiếp tuyến uốn. Ngược lại, theo phần 2 có đúng ba đường thẳng của mặt được chiếu lên mỗi tiếp tuyến uốn, ứng với các nghiệm $g$ của $g^3 = f$ trên $t$. Theo @thm:cubs-27 có $27/3 = 9$ tiếp tuyến uốn.
:::

::: solution exr:cubs-third-line
Gọi $H$ là mặt phẳng sinh bởi $l$ và $m$. Theo @prop:cubs-plane-sections thiết diện $S \cap H$ gồm ba đường thẳng khác nhau, và hai trong số đó là $l$ và $m$. Đường thứ ba là $n$. Một mặt phẳng tiếp xúc tại ba điểm chứa $l$ và $m$ chính là $H$, nên $n$ là duy nhất.

Đường thẳng thứ ba cắt cả hai đường kia. Theo @prop:cubs-meeting đường thẳng $c_{12}$ là đường duy nhất cắt $a_1$ và $b_2$. Với $a_1, c_{12}$ đó là $b_2$, và với $c_{14}, c_{26}$ đó là $c_{35}$.

Cho $m'$ là một đường thẳng của $S$ không cắt $l$ và cũng không cắt $m$. Khi đó $m'$ không nằm trong $H$. Nó cắt $H$ tại một điểm của $S \cap H = l \cup m \cup n$. Điểm này không nằm trên $l$ và cũng không nằm trên $m$, nên nó nằm trên $n$.
:::

::: solution exr:cubs-skew-pairs
Theo @prop:cubs-meeting các cặp đường thẳng chéo nhau là các cặp sau.

- Các cặp $a_i, a_j$ và $b_i, b_j$: có $15 + 15 = 30$ cặp.
- Các cặp $a_i, b_i$: có $6$ cặp.
- Các cặp $a_i, c_{jk}$ với $i \notin \{j, k\}$: có $6 \cdot 10 = 60$ cặp, và cũng từng ấy cặp $b_i, c_{jk}$. Tổng cộng là $120$.
- Các cặp $c_{ij}, c_{ik}$ với ba số khác nhau: một số $i$ và hai số khác trong năm số còn lại cho $6 \cdot 10 = 60$ cặp.

Tổng là $30 + 6 + 120 + 60 = 216$.

Đường thẳng $c_{12}$ là một đường cắt chung của các cặp đường chéo nhau trong số mười đường thẳng cắt nó. Theo @thm:cubs-five-planes, mười đường này lập thành năm cặp, và các đường thẳng thuộc những cặp khác nhau thì chéo nhau. Vậy có $\binom{10}{2} - 5 = 40$ cặp đường chéo nhau. Điều này phù hợp với một phép đếm mọi quan hệ liên thuộc: $216 \cdot 5 = 1080 = 27 \cdot 40$.
:::

::: solution exr:cubs-forty-five
*Phần 1.* Ba đường thẳng của một mặt phẳng tiếp xúc tại ba điểm đôi một cắt nhau. Các đường thẳng $a_i$ đôi một chéo nhau, và các $b_j$ cũng vậy. Vậy một mặt phẳng chứa nhiều nhất là một đường của mỗi loại này. Nếu nó chứa $a_i$, thì hai đường còn lại là $b_j$ và $c_{ij}$, theo @exr:cubs-ten. Đó là $6 \cdot 5 = 30$ mặt phẳng với $i \ne j$, và chúng gồm mọi mặt phẳng chứa một đường $b_j$. Các mặt phẳng khác chứa ba đường $c_{ij}, c_{kl}, c_{mn}$ đôi một cắt nhau. Vậy $i, j, k, l, m, n$ là sáu số theo một thứ tự nào đó, và có $5 \cdot 3 = 15$ cách chia chúng thành ba cặp. Tổng là $45$.

*Phần 2.* Cho $l$ là một đường thẳng của $S$ trong $H$. Nó không nằm trong $H'$: các đường thẳng của $S$ trong $H'$ là ba đường, và không đường nào trong số đó nằm trong $H$. Trong chứng minh của @thm:cubs-27 ta đã thấy rằng một đường thẳng của $S$ ở ngoài $H'$ cắt đúng một trong ba đường thẳng của $S$ trong $H'$.
:::

::: solution exr:cubs-cayley-lines
Phương trình $xyz + xyw + xzw + yzw = 0$ là $xy(z + w) = -zw(x + y)$. Chín đường thẳng của @ex:cubs-cayley nằm trên mặt: trên một cạnh như $x = y = 0$ mỗi hạng tử bằng $0$, và trên $x + y = z + w = 0$ cả hai vế bằng $0$. Các đường thẳng khác có được bằng các hoán vị của các tọa độ.

Cho $L$ là một đường thẳng bất kỳ trên mặt. Trên $L$ các tọa độ là các dạng tuyến tính $x, y, z, w$ theo hai biến, và chúng sinh ra không gian các dạng tuyến tính.

*Trường hợp thứ nhất: một tọa độ bằng $0$ trên $L$.* Giả sử $x = 0$. Khi đó $yzw = 0$ trên $L$, nên có thêm một tọa độ bằng $0$, và $L$ là một cạnh.

*Trường hợp thứ hai: không tọa độ nào bằng $0$ trên $L$, nhưng $x + y = 0$.* Khi đó $xy(z + w) = 0$, nên $z + w = 0$, và $L$ là một trong chín đường thẳng. Điều tương tự đúng với các cặp khác.

*Trường hợp thứ ba: không tọa độ nào và không tổng nào của hai tọa độ bằng $0$ trên $L$.* Khi đó cả hai vế của $xy(z + w) = -zw(x + y)$ khác $0$. Ta so sánh các nhân tử tuyến tính, sai khác hằng số. Trước hết giả sử $x$ không tỉ lệ với $z$, cũng không tỉ lệ với $w$. Khi đó $x$ tỉ lệ với $x + y$, nên $y = cx$ với một hằng số $c$. Phương trình trở thành $cx^2(z + w) = -(1 + c)zwx$, nên $cx(z + w) = -(1 + c)zw$. Khi đó $x$ chia hết $zw$, mâu thuẫn. Vậy mỗi tọa độ tỉ lệ với một tọa độ của vế kia: $x$ tỉ lệ với $z$ hoặc với $w$. Cùng lập luận ấy với các cặp $x, z$ và $y, w$ ở hai vế cho thấy rằng $x$ tỉ lệ với $y$ hoặc với $w$. Với các cặp $x, w$ và $y, z$ thì nó tỉ lệ với $y$ hoặc với $z$. Vậy $x$ tỉ lệ với ít nhất hai trong ba tọa độ còn lại. Điều tương tự đúng với mỗi tọa độ. Vậy ít nhất ba tọa độ, trong đó có $x$, tỉ lệ với nhau. Tọa độ thứ tư tỉ lệ với hai trong các tọa độ khác, nên tỉ lệ với tất cả. Điều này mâu thuẫn với việc chúng sinh ra một không gian có số chiều $2$.

Vậy có đúng chín đường thẳng.
:::

::: solution exr:cubs-three-lines
Đặt $H = \mathbb{T}_pS$. Mọi đường thẳng của $S$ đi qua $p$ nằm trong $H$, theo phần 1 của mệnh đề.

Giả sử có ba đường thẳng của $S$ đi qua $p$. Khi đó các phương trình của chúng là ba nhân tử tuyến tính khác nhau của $F_H$. Vì $F_H \ne 0$ có bậc $3$, nó là tích của ba dạng này sai khác một hằng số. Cả ba dạng đều bằng $0$ tại $p$, nên bội của $F_H$ tại $p$ là $3$. Tập $S \cap H$ là hợp của ba đường thẳng.

Ngược lại, cho $F_H$ có bội $3$ tại $p$. Ta chọn các tọa độ của $H$ sao cho $p = [0 : 0 : 1]$. Khi đó $F_H(x, y, 1)$ không có hạng tử nào có bậc nhỏ hơn $3$. Vậy $F_H$ là một dạng bậc $3$ chỉ theo $x$ và $y$. Theo @prop:pvar-line-hypersurface nó là tích của ba dạng tuyến tính theo $x$ và $y$. Theo @prop:cubs-plane-sections không có hai dạng nào trong đó tỉ lệ với nhau. Chúng cho ba đường thẳng khác nhau của $S$ đi qua $p$.
:::

::: solution exr:cubs-multiple-root
*Phần 1.* Ta chọn các tọa độ sao cho $l$ là $z = w = 0$ và $p = [0 : 0 : 1 : 0]$. Điều này làm được, vì $p \notin l$. Theo ký hiệu của @eq:cubs-sorted mặt phẳng chứa $l$ và $p$ là $w = 0$, với $[\lambda : \mu] = [1 : 0]$. Một dạng bậc $3$ có điểm kỳ dị $p$ khi và chỉ khi nó không có hạng tử nào chứa $z^3$ hoặc $z^2$. Vậy $d$ và $e$ không có hạng tử $z^2$, và $f$ không có hạng tử $z^3$ và không có hạng tử $z^2w$. Tức là,
$$ w \mid d , \qquad w \mid e , \qquad w^2 \mid f . $$
Do đó $\mu^2$ chia hết mỗi hạng tử trong năm hạng tử $4acf$, $bde$, $-ae^2$, $-cd^2$ và $-fb^2$ của $\Delta$. Vậy $\Delta = 0$, hoặc $[1 : 0]$ là một không điểm có bội ít nhất là $2$.

*Phần 2.* Ta viết phương trình thành $xy(z + w) + zw(x + y) = 0$ và dùng $u = x + y$ và $v = z + w$ thay cho $y$ và $w$. Khi đó $xy = xu - x^2$ và $zw = zv - z^2$. Với $u = \lambda s$ và $v = \mu s$ phương trình là
$$ s \, \big( \mu(\lambda xs - x^2) + \lambda(\mu zs - z^2) \big) = 0 . $$
Vậy đường conic còn lại có $a = -\mu$, $b = 0$, $c = -\lambda$, $d = \lambda\mu$, $e = \lambda\mu$ và $f = 0$. Điều này cho
$$ \Delta = -ae^2 - cd^2 = \lambda^2\mu^3 + \lambda^3\mu^2 = \lambda^2\mu^2(\lambda + \mu) . $$
Các không điểm kép là mặt phẳng $\lambda = 0$, tức là $x + y = 0$, và mặt phẳng $z + w = 0$. Mỗi mặt phẳng này chứa hai trong bốn điểm kỳ dị. Không điểm đơn là mặt phẳng $x + y + z + w = 0$, và mặt phẳng này không chứa điểm kỳ dị nào.

*Phần 3.* Cho $F = x^2z + w^3$. Mặt này là một mặt nón trên một đường bậc ba với đỉnh $[0 : 1 : 0 : 0]$, và nó chứa đường thẳng $z = w = 0$. Điểm $[0 : 0 : 1 : 0]$ là điểm kỳ dị và không nằm trên đường thẳng này. Trong @eq:cubs-sorted ta có $a = z$, $f = w^3$ và $b = c = d = e = 0$. Vậy mỗi hạng tử của $\Delta$ bằng $0$. Thật vậy, mỗi dạng $\lambda x^2 + \mu^3s^2$ là tích của hai dạng tuyến tính theo $x$ và $s$, nên đường conic còn lại gồm các đường thẳng đi qua đỉnh.
:::

::: solution exr:cubs-seventy-two
Theo @prop:cubs-meeting các tập sau là các bộ sáu.

- Tập $\{a_1, \dots, a_6\}$, với sáu đường thẳng $a_i$.
- Tập $\{b_1, \dots, b_6\}$, không có đường $a_i$ nào.
- Các tập $\{a_i, b_i, c_{jm} : m \ne i, j\}$ với hai số $i \ne j$, chẳng hạn $\{a_1, b_1, c_{23}, c_{24}, c_{25}, c_{26}\}$. Đó là $30$ bộ sáu có một đường $a_i$. Thật vậy, $a_i$ và $b_i$ chéo với $c_{jm}$, vì $i \notin \{j, m\}$. Các đường $c_{jm}$ có chung số $j$.
- Các tập $\{a_i, a_j, a_m, c_{np}, c_{nq}, c_{pq}\}$, trong đó $\{i, j, m\}$ và $\{n, p, q\}$ là hai phần của $\{1, \dots, 6\}$. Đó là $20$ bộ sáu có ba đường $a_i$.
- Các tập $\{b_i, b_j, b_m, c_{np}, c_{nq}, c_{pq}\}$ theo cùng cách. Đó là $20$ bộ sáu không có đường $a_i$ nào.

Tổng là $1 + 1 + 30 + 20 + 20 = 72$. Theo @thm:cubs-group đó là tất cả. Vậy một bộ sáu có sáu đường $a_i$, $20$ bộ có ba đường, $30$ bộ có một đường, và $21$ bộ không có đường nào.

Mỗi bộ sáu xác định bộ sáu kép của nó. Ta tìm chúng bằng @prop:cubs-meeting.

- Hai hàng $a_1, \dots, a_6$ và $b_1, \dots, b_6$ cho $1$ bộ sáu kép.
- Với $i \ne j$ gọi $m, n, p, q$ là các số còn lại. Hai hàng
$$ \begin{array}{cccccc} a_i & b_i & c_{jm} & c_{jn} & c_{jp} & c_{jq} \\ a_j & b_j & c_{im} & c_{in} & c_{ip} & c_{iq} \end{array} $$
tạo thành một bộ sáu kép. Phép đổi chỗ $i$ và $j$ đổi chỗ hai hàng, nên có $30/2 = 15$ bộ như vậy.
- Với mỗi phần $\{i, j, m\}$ trong $20$ phần, hai hàng
$$ \begin{array}{cccccc} a_i & a_j & a_m & c_{np} & c_{nq} & c_{pq} \\ c_{jm} & c_{im} & c_{ij} & b_q & b_p & b_n \end{array} $$
tạo thành một bộ sáu kép.

Tổng là $1 + 15 + 20 = 36$.
:::

::: solution exr:cubs-four-parameters
*Phần 1.* Một ánh xạ xạ ảnh $T$ với $T(S) = S$ hoán vị $27$ đường thẳng. Chỉ có hữu hạn hoán vị. Vậy chỉ cần chứng tỏ rằng $T$ là phép đồng nhất nếu $T$ chuyển mỗi đường trong $27$ đường thẳng thành chính nó.

Cho $l = b_2$ và $m = b_1$ là các đường thẳng chéo nhau, với các phương trình $z = w = 0$ và $x = y = 0$. Năm đường cắt chung của $l$ và $m$ nằm trong những mặt phẳng tiếp xúc tại ba điểm khác nhau chứa $l$, theo chứng minh của @prop:cubs-transversals. Vậy năm đường cắt chung này cắt $l$ tại năm điểm khác nhau theo phần 3 của @thm:cubs-five-planes. Ánh xạ $T$ cố định các điểm này, nên nó cố định mọi điểm của $l$. Điều tương tự đúng với $m$. Vậy $T$ được cho bởi một ma trận chéo với các phần tử $\alpha, \alpha, \beta, \beta$.

Đường thẳng $c_{12}$ là một trong các đường cắt chung, và nó cũng cắt $c_{34}$. Đường thẳng $c_{34}$ không cắt $b_1$ và cũng không cắt $b_2$. Vậy điểm chung của $c_{12}$ và $c_{34}$ là một điểm $[v + v']$ với $v \ne 0$ trên $l$ và $v' \ne 0$ trên $m$. Ánh xạ $T$ cố định nó, nên $\alpha = \beta$. Do đó $T$ là phép đồng nhất.

*Phần 2.* Các ánh xạ xạ ảnh là các điểm $[A]$ của tập mở $\det A \ne 0$ trong $\mathbb{P}^{15}$. Đây là một đa tạp bất khả quy có số chiều $15$. Mặt $S = V(F)$ được chuyển thành mặt có phương trình $F(A^*v) = 0$, trong đó $A^*$ là ma trận phụ hợp, một bội của $A^{-1}$ với các phần tử là đa thức. Vậy ta có một cấu xạ từ đa tạp này đến $\mathbb{P}^{19}$. Gọi $Y$ là bao đóng của ảnh của nó. Tập này bất khả quy. Hai ánh xạ có cùng ảnh khi và chỉ khi chúng sai khác một ánh xạ chuyển $S$ thành chính nó. Theo phần 1 mỗi thớ là hữu hạn. Vậy @thm:vdim-fibres cho $\dim Y = 15$.

*Phần 3.* Sáu điểm của mặt phẳng phụ thuộc vào $6 \cdot 2 = 12$ tham số. Một ánh xạ xạ ảnh của mặt phẳng phụ thuộc vào $8$ tham số. Nó không làm thay đổi mặt, sai khác các ánh xạ xạ ảnh của $\mathbb{P}^3$, vì nó chỉ đổi các tọa độ của các dạng bậc ba. Theo @prop:pvar-frames ta có thể đưa bốn điểm đầu tiên về $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$ và $[1 : 1 : 1]$. Khi đó chỉ còn $4 = 12 - 8$ tọa độ của $p_5$ và $p_6$ là tự do. Sai khác các ánh xạ xạ ảnh của $\mathbb{P}^3$, một mặt chỉ đến từ hữu hạn cặp $p_5, p_6$ như vậy. Thật vậy, có $51840$ bộ sáu có thứ tự, và mỗi bộ cho các điểm sai khác một ánh xạ xạ ảnh của mặt phẳng. Vậy không có tham số nào thừa, và con số lại là $4$.
:::

::: solution exr:cubs-fermat-group
Một phép nhân bốn tọa độ với các căn bậc ba của $1$ không làm thay đổi $x^3 + y^3 + z^3 + w^3$, và một hoán vị cũng không làm thay đổi nó. Có $3^4$ phép nhân, và hai phép nhân là cùng một ánh xạ xạ ảnh khi và chỉ khi chúng sai khác một nhân tử chung. Vậy chúng cho $27$ ánh xạ xạ ảnh, và các ánh xạ này lập thành một nhóm $D$. Các hoán vị cho $24$ ánh xạ. Mỗi hoán vị $\sigma$ thỏa mãn $\sigma D\sigma^{-1} = D$, và chỉ có phép đồng nhất vừa là một hoán vị vừa thuộc $D$. Vậy các tích lập thành một nhóm có $27 \cdot 24 = 648$ phần tử.

Đường thẳng $x + \omega y = z + \omega'w = 0$ có được từ $x + y = z + w = 0$ bằng một phép nhân $y$ và $w$ với các căn bậc ba của $1$. Các hoán vị nối ba cách ghép các tọa độ với nhau. Vậy nhóm nối cả $27$ đường thẳng với nhau.

Nhóm tác động lên tập các đường thẳng, và mọi đường thẳng lập thành một quỹ đạo. Vậy các phần tử cố định một đường thẳng cho trước lập thành một nhóm con có $648/27 = 24$ phần tử.
:::

::: solution exr:cubs-real-lines
*Phần 1.* Các đường thẳng không thực lập thành các cặp, nên số của chúng là số chẵn. Vì $27$ là số lẻ, có một đường thẳng thực. Một đường thẳng bằng đường thẳng liên hợp của nó thì có các phương trình thực.

*Phần 2.* Nếu hai đường thẳng còn lại của một mặt phẳng thực không bị đổi chỗ, thì cả hai đều là đường thẳng thực. Có $5 - 2t - n$ mặt phẳng như vậy. Trong mỗi mặt phẳng khác, hai đường thẳng khác $l$ không phải là đường thẳng thực. Vậy có $2(5 - 2t - n)$ đường thẳng thực cắt $l$.

*Phần 3.* Theo @thm:cubs-group các phép đối xứng nối mọi đường thẳng với nhau, nên ta có thể lấy $l = a_6$. Năm mặt phẳng $H_j$ đi qua $a_6$ lần lượt chứa các đường thẳng $b_j$ và $c_{j6}$ với $j \le 5$. Với một đường thẳng $m$ không cắt $a_6$, gọi $J(m)$ là tập các số $j \le 5$ sao cho $m$ cắt $c_{j6}$. Với các số $j$ còn lại, đường thẳng này cắt $b_j$. Theo @prop:cubs-meeting ta có
$$ J(a_i) = \{i\} , \qquad J(c_{ij}) = \{1, \dots, 5\} \setminus \{i, j\} , \qquad J(b_6) = \{1, \dots, 5\} . $$
Vậy các tập $J(m)$ là $5 + 10 + 1 = 16$ tập con của $\{1, \dots, 5\}$ có số phần tử lẻ, mỗi tập đúng một lần. Hai tập con lẻ khác nhau ở một số chẵn vị trí. Mọi tập con khác với một tập lẻ cho trước ở một số chẵn vị trí đều là tập lẻ, nên tất cả các tập ấy đều xảy ra.

*Phần 4.* Ta gọi các đường thẳng còn lại trong các mặt phẳng $H_i$ là $l_i, l_i'$ sao cho $\tau$ chuyển $l_i$ thành $l_j$ và $l_i'$ thành $l_j'$ nếu nó đổi chỗ $H_i$ và $H_j$. Điều này làm được, vì $\tau^2 = 1$. Một đường thẳng $m$ không cắt $l$ cho tập các $i$ sao cho $m$ cắt $l_i'$. Theo phần 3, trong $16$ tập này hoặc mọi tập đều có số phần tử chẵn, hoặc mọi tập đều có số phần tử lẻ. Ánh xạ $\tau$ thay đổi lựa chọn trong $n$ mặt phẳng có hai đường thẳng bị nó đổi chỗ, và ngoài ra nó chỉ hoán vị các mặt phẳng. Nó chuyển mỗi tập trong $16$ tập ấy thành một tập cũng thuộc số đó, nên $n$ là số chẵn.

Một đường thẳng $m$ là thực khi và chỉ khi tập của nó không thay đổi. Điều này không bao giờ xảy ra nếu $n > 0$. Xét trường hợp $n = 0$. Khi đó, với mỗi cặp mặt phẳng bị đổi chỗ, tập của một đường thẳng thực chứa cả hai chỉ số hoặc không chứa chỉ số nào. Trên $5 - 2t \ge 1$ mặt phẳng thực thì tập này tùy ý. Đó là $2^t \cdot 2^{5 - 2t} = 2^{5 - t}$ tập. Vì có ít nhất một mặt phẳng mà ở đó lựa chọn là tùy ý, một nửa trong số các tập này có tính chẵn lẻ như yêu cầu. Vậy số các đường thẳng thực là
$$ 1 + 2(5 - 2t) + 2^{4 - t} \quad \text{với } n = 0 , \qquad 1 + 2(5 - 2t - n) \quad \text{với } n > 0 . $$
Với $n = 0$ và $t = 0, 1, 2$ số này là $27$, $15$, $7$. Với $n = 2$ và $t = 0, 1$ nó là $7$ và $3$. Với $n = 4$ và $t = 0$ nó là $3$. Không có giá trị nào khác, vì $2t + n \le 5$ và $n$ là số chẵn.
:::

::: solution exr:cubs-monodromy
*Phần 1.* Ta chọn hai đường thẳng chéo nhau, một trong các đường cắt chung của chúng và một thứ tự của bốn đường cắt chung còn lại. Với mỗi lựa chọn như vậy, chứng minh của @thm:cubs-six-points cho một ánh xạ $S \to \mathbb{P}^2$ và một bộ sáu có thứ tự $(a_1, \dots, a_6)$. Từ bộ sáu này ta tìm lại được lựa chọn: hai đường thẳng chéo nhau là $b_2$ và $b_1$, đường cắt chung là $c_{12}$, và bốn đường còn lại là $a_3, \dots, a_6$. Vậy $27 \cdot 16 \cdot 5 \cdot 24 = 51840$ lựa chọn cho các bộ sáu có thứ tự khác nhau. Theo @thm:cubs-group chỉ có $51840$ bộ sáu có thứ tự, nên mỗi bộ đều xảy ra.

*Phần 2.* Các dạng bậc ba triệt tiêu tại sáu điểm là các nghiệm của sáu phương trình tuyến tính với ẩn là mười hệ số. Với các điểm trong $V$ các phương trình này có hạng $6$ theo @lem:cubs-dimension. Gọi $V'$ là tập con mở của $V$ mà trên đó một định thức con cho trước cỡ $6$ và một tọa độ cho trước của mỗi điểm đều khác $0$. Ta cho sáu tọa độ này bằng $1$. Khi đó quy tắc Cramer cho một cơ sở của các nghiệm. Sau khi nhân với định thức con, các hệ số của cơ sở này là các đa thức theo tọa độ của các điểm. Các ma trận trong $\mathrm{GL}_4(k)$ đổi cơ sở này thành mọi cơ sở của không gian. Vậy các cặp trong $V' \times \mathrm{GL}_4(k)$ cho mọi mặt đến từ các điểm của $V'$, trong mọi tọa độ, cùng với các bộ sáu có thứ tự của chúng. Theo phần 1 các ảnh của các tập $V' \times \mathrm{GL}_4(k)$ phủ $M$. Mỗi $V'$ là một tập con mở của $(\mathbb{P}^2)^6$, nên nó bất khả quy, và tích của nó với tập con mở $\mathrm{GL}_4(k)$ của $\mathbb{A}^{16}$ cũng bất khả quy. Hai tập $V'$ khác rỗng bất kỳ có một điểm chung, vì $V$ bất khả quy.

*Phần 3.* Gọi $U$ là tập các mặt bậc ba phức trơn. Trước hết ta chứng tỏ rằng $27$ đường thẳng chuyển động liên tục theo mặt.

Cho các mặt trơn $S_n$ hội tụ về một mặt trơn $S$. Các đường thẳng của $\mathbb{P}^3$ lập thành đa tạp xạ ảnh $\mathrm{Gr}(2, 4)$, và đa tạp này compact. Vậy trên một dãy con $27$ đường thẳng của $S_n$ hội tụ, và các giới hạn là các đường thẳng của $S$. Ta khẳng định rằng các giới hạn khác nhau. Giả sử hai đường thẳng $l_n \ne l_n'$ của $S_n$ có cùng giới hạn $l$. Ta chuyển sang một dãy con mà trên đó $l_n$ và $l_n'$ luôn cắt nhau hoặc luôn chéo nhau.

- *Chúng cắt nhau.* Khi đó một giới hạn của các mặt phẳng của chúng cắt $S$ theo một đường bậc ba chứa $l$ hai lần, trái với @prop:cubs-plane-sections.
- *Chúng chéo nhau.* Theo @prop:cubs-transversals có một đường thẳng $m_n$ của $S_n$ cắt cả hai. Trên một dãy con, đường này có một giới hạn $m$, và $m \ne l$ theo trường hợp thứ nhất. Mặt phẳng chứa $m_n$ và $l_n$ khác với mặt phẳng chứa $m_n$ và $l_n'$, và cả hai mặt phẳng này hội tụ về mặt phẳng chứa $m$ và $l$. Vậy dạng $\Delta$ của đường thẳng $m$ trên $S$ bằng $0$ hoặc có một không điểm bội, trái với @thm:cubs-five-planes.

Do đó các giới hạn là cả $27$ đường thẳng của $S$. Vậy các đường thẳng chuyển động liên tục theo mặt, và ở gần một mặt cho trước ta có thể đặt tên cho chúng mà không có mâu thuẫn.

Vậy $M \to U$ là một không gian phủ có các thớ là các tập gồm $51840$ bộ sáu có thứ tự. Mỗi đường thẳng $b_j$ và $c_{ij}$ được sinh bởi ảnh của hai điểm trên đường conic hoặc đường thẳng tương ứng của @thm:cubs-six-points. Vậy chúng phụ thuộc liên tục vào các điểm và cơ sở. Các đường thẳng $a_i$ cũng vậy, vì $a_i$ là đường thẳng thứ ba trong mặt phẳng của $b_j$ và $c_{ij}$. Do đó các ánh xạ $V' \times \mathrm{GL}_4(\mathbb{C}) \to M$ của phần 2 liên tục. Theo sự kiện nêu trong bài tập, các tập $V' \times \mathrm{GL}_4(\mathbb{C})$ liên thông, và các ảnh của chúng cũng vậy. Hai ảnh bất kỳ có một điểm chung, nên $M$ liên thông. Một không gian phủ liên thông của một tập mở của một không gian xạ ảnh là liên thông đường.

Cho $\sigma$ là một phép đối xứng của các đường thẳng của $S$. Một đường đi trong $M$ nối $(S; a_1, \dots, a_6)$ với $(S; \sigma(a_1), \dots, \sigma(a_6))$. Ảnh của nó trong $U$ là một đường đi khép kín. Dọc theo đường đi này, hai đường thẳng cắt nhau vẫn luôn cắt nhau, nên đường đi cho một phép đối xứng. Phép đối xứng này và $\sigma$ trùng nhau trên $a_1, \dots, a_6$. Theo phần 2 của @thm:cubs-group chúng bằng nhau.
:::

::: solution exr:cubs-random
Giả sử $F$ không trơn. Khi đó có một điểm $p$ trên bao đóng đại số mà tại đó bốn đạo hàm bằng $0$. Mọi tích có một nhân tử là đạo hàm đều bằng $0$ tại $p$. Nhưng có một lũy thừa $x_i^5$ khác $0$ tại $p$, nên các tích không sinh ra không gian các dạng bậc $5$. Không gian này có số chiều $\binom{8}{3} = 56$. Bốn đạo hàm và $20$ đơn thức bậc $3$ cho $80$ tích, và ta tính hạng của một ma trận có $80$ hàng và $56$ cột trên $\mathbb{F}_7$. Hạng này không đổi khi ta chuyển sang bao đóng đại số. Điều ngược lại cũng đúng, theo một định lý của Macaulay, nhưng ở đây ta không cần đến nó.

Chương trình lấy ngẫu nhiên $20$ hệ số. Trong một lần chạy với một hạt giống cố định, $221$ dạng không qua phép thử trước khi có $1000$ dạng qua được. Số các đường thẳng của $1000$ mặt này như sau.

| Số đường thẳng | $0$ | $1$ | $2$ | $3$ | $5$ | $7$ | $9$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Số mặt | $447$ | $318$ | $109$ | $87$ | $35$ | $1$ | $3$ |

Giá trị trung bình là $1006/1000 \approx 1$. Đây đúng là điều ta chờ đợi. Ánh xạ $c \mapsto c^7$ cho một phép đối xứng của $27$ đường thẳng, và các đường thẳng mà nó cố định là các đường thẳng trên $\mathbb{F}_7$. Giả sử mọi phép đối xứng xảy ra thường xuyên như nhau. Khi đó số trung bình các đường thẳng được cố định là $1$, vì nhóm nối mọi đường thẳng với nhau (bổ đề Burnside). Các số $15$ và $27$ cũng xảy ra, nhưng chỉ với một số ít trong $51840$ phép đối xứng. Phép đồng nhất cố định $27$ đường thẳng, và $36$ phép đối xứng giống như $s$ cố định $15$ đường.
:::

::: solution exr:cubs-lean
```lean
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Field.Basic

example {K : Type*} [Field K] (ζ η y w : K) (h : ζ ^ 3 = 1) (h' : η ^ 3 = 1) :
    (-(ζ * y)) ^ 3 + y ^ 3 + (-(η * w)) ^ 3 + w ^ 3 = 0 := by
  linear_combination (-y ^ 3) * h + (-w ^ 3) * h'
```

Vế trái là $-y^3(\zeta^3 - 1) - w^3(\eta^3 - 1)$, và đây là điều mà dòng cuối nói. Chứng minh không cần giả thiết nào về đặc số.
:::
