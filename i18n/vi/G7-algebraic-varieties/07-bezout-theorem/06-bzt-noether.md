---
title: "Định lý Noether"
source: content/G7-algebraic-varieties/07-bezout-theorem/06-bzt-noether.md
source_hash: "8ec54cd0"
translator: agent
reviewed_by: ""
---


## Khi nào một đường cong thuộc iđêan

Cho $F$ và $G$ là hai đường cong không có thành phần chung. Mọi dạng $AF + BG$ triệt tiêu tại các điểm chung của chúng. Những dạng $H$ nào có thể viết được theo cách này? Chỉ việc $H$ triệt tiêu tại các điểm chung thì chưa đủ: với $F = y$ và $G = x^2 - yz$ dạng $x$ có tính chất đó, nhưng $x \notin (F, G)$. Điều kiện phải thấy được các bội. Kết quả tiếp theo là **định lý cơ bản của Noether**.

::: theorem thm:bzt-noether (Max Noether) {lean="none: Mathlib has no local conditions of Max Noether with the local rings at the common points of two curves, so this theorem has no statement there"}
Cho $F, G \in k[x, y, z]$ là các dạng bậc $d, e \ge 1$ không có nhân tử chung, và cho $H$ là một dạng khác không bậc $h$. Cho phép các nhân tử bội, và đặc số là bất kỳ. Các điều sau tương đương.

1. $H = AF + BG$, trong đó mỗi $A$ và $B$ là $0$ hoặc là một dạng, có bậc $h - d$ và $h - e$.
2. Tại mọi điểm chung $p$ của $F$ và $G$ ta có $H/L^h \in (F, G)_p$ với một dạng tuyến tính $L$ có $L(p) \ne 0$.
:::

Trong 2 điều này nghĩa là: khử thuần nhất hóa của $H$ trong một phần afin chứa $p$ nằm trong iđêan $(f, g)$ của vành địa phương $\mathcal{O}_p$. Nếu $h < d$ thì $A = 0$, và nếu $h < e$ thì $B = 0$.

::: proof
Nếu 1 đúng, chia cho $L^h$. Điều này cho 2.

Cho 2 đúng. Như trong chứng minh của @thm:bzt-bezout, chọn tọa độ sao cho không điểm chung nào nằm trên $z = 0$. Khi đó @eq:bzt-product đúng. Theo 2 lớp của $H(x, y, 1)$ là $0$ trong mỗi nhân tử ở vế phải. Vậy $H(x, y, 1) = af + bg$ với $a, b \in k[x, y]$, và một phép nhân với một lũy thừa của $z$ cho $z^rH \in (F, G)$. Theo phần 2 của @lem:bzt-graded $H \in (F, G)$, vậy $H = A'F + B'G$ với $A', B' \in S$. Cho $A$ và $B$ là các phần của $A'$ và $B'$ có bậc $h - d$ và $h - e$. Khi đó $H = AF + BG$, vì $H$ là một dạng bậc $h$.
:::

Nếu mọi điểm chung đều trơn trên $F$ thì điều kiện này là một bất đẳng thức giữa các số. Đường cong $G$ có thể kỳ dị ở đó.

::: corollary cor:bzt-noether-smooth (Định lý Noether tại các điểm trơn) {lean="none: Mathlib has no Max Noether theorem and no local rings of plane curves at smooth points, so this corollary has no statement there"}
Cho $F, G$ là các dạng bậc $d, e \ge 1$ không có nhân tử chung, và cho mọi điểm chung của $F$ và $G$ là một điểm trơn của $F$. Cho $H$ là một dạng khác không bậc $h$ với
$$ i_p(F, H) \ge i_p(F, G) \quad \text{tại mọi điểm chung } p \text{ của } F \text{ và } G . $$
Khi đó $H = AF + BG$, trong đó mỗi $A$ và $B$ là $0$ hoặc là một dạng, có bậc $h - d$ và $h - e$.
:::

Ở đây cho phép $i_p(F, H) = \infty$: điều này xảy ra khi thành phần của $F$ đi qua $p$ chia hết $H$.

::: proof
Cho $p$ là một điểm chung. Như trong chứng minh của @prop:bzt-order, vành $V = \mathcal{O}_p/(F)_p$ là một vành định giá rời rạc, trong đó $(F)_p$ là iđêan sinh bởi $F/L^d$. Trong $V$ cấp của $G/L^e$ là $i_p(F, G)$, và cấp của $H/L^h$ là $i_p(F, H)$ hoặc vô hạn. Vậy trong $V$ lớp của $H/L^h$ là một bội của lớp của $G/L^e$. Do đó $H/L^h \in (F, G)_p$, và @thm:bzt-noether áp dụng được.
:::

Nếu $F$ là một đường cong trơn thì điều kiện về các điểm chung đúng với mọi $G$.

## Điểm thứ chín

Trong @ex:pcrv-grid các đường bậc ba đi qua chín điểm của một lưới tạo thành một chùm, mặc dù ta chỉ chờ đợi một đường bậc ba. Khẳng định sau đây là **định lý Cayley-Bacharach cho các đường cong bậc ba**.

::: theorem thm:bzt-cayley-bacharach (Cayley và Bacharach) {lean="none: Mathlib has no Bezout's theorem and no Max Noether theorem, which the theorem of Cayley and Bacharach needs"}
Cho $F$ và $G$ là các đường bậc ba gặp nhau tại đúng chín điểm khác nhau $p_1, \dots, p_9$. Khi đó mọi đường bậc ba $H$ đi qua $p_1, \dots, p_8$ là $H = aF + bG$ với $a, b \in k$. Nói riêng, nó đi qua $p_9$.
:::

Các đường bậc ba có thể kỳ dị hoặc khả quy, và đặc số là bất kỳ. Hai đường bậc ba có một thành phần chung thì có vô hạn điểm chung, vậy $F$ và $G$ không có thành phần chung nào.

::: proof
Theo @thm:bzt-bezout chín số $i_{p_i}(F, G)$ có tổng bằng $9$, vậy mỗi số là $1$. Khi đó $\mathcal{O}_{p_i}/(F, G)_{p_i}$ có số chiều $1$, và $(F, G)_{p_i}$ là iđêan tối đại của $\mathcal{O}_{p_i}$. Vậy một dạng thỏa mãn điều kiện 2 của @thm:bzt-noether ngay khi nó triệt tiêu tại cả chín điểm.

Cho $\ell_1 = 0$ và $\ell_2 = 0$ là hai đường thẳng khác nhau đi qua $p_9$. Các đường bậc bốn $\ell_1H$ và $\ell_2H$ triệt tiêu tại cả chín điểm. Theo @thm:bzt-noether
$$ \ell_1H = A_1F + B_1G , \qquad \ell_2H = A_2F + B_2G , $$
trong đó $A_1, A_2, B_1, B_2$ là các dạng tuyến tính hoặc $0$. Ta nhân phương trình thứ nhất với $\ell_2$, phương trình thứ hai với $\ell_1$, rồi trừ:
$$ (\ell_2A_1 - \ell_1A_2)\,F = (\ell_1B_2 - \ell_2B_1)\,G . $$
Đường bậc ba $G$ không có nhân tử chung với $F$, vậy nó chia hết dấu ngoặc thứ nhất. Dấu ngoặc này có bậc $2$ hoặc là $0$. Vậy nó là $0$, và dấu ngoặc thứ hai cũng là $0$. Do đó $\ell_1$ chia hết $\ell_2A_1$ và $\ell_2B_1$, và vì vậy nó chia hết $A_1$ và $B_1$. Bây giờ giản ước $\ell_1$ trong phương trình thứ nhất.
:::

@fig:bzt-nine cho thấy ba đường bậc ba của một chùm như thế.

::: figure fig:bzt-nine {fig=g7-bzt-nine width=0.66}
Ba đường bậc ba của một chùm đi qua tám điểm. Điểm vẽ rỗng là điểm chung thứ chín, thuộc mọi đường bậc ba của chùm. Ở đây cả chín điểm đều thực. Với các chùm khác một số điểm không thực, và hình vẽ cho thấy ít điểm hơn.
:::

Chín điểm phải khác nhau. Nếu không, một đường bậc ba đi qua mọi điểm chung trừ một điểm không nhất thiết đi qua điểm còn lại đó, và nó không nhất thiết là $aF + bG$. Cho $\operatorname{char} k \ne 2$, $F = y(y^2 - z^2)$ và $G = x^2(x - z)$. Chúng gặp nhau tại sáu điểm $[a : b : 1]$ với $a \in \{0, 1\}$ và $b \in \{-1, 0, 1\}$, và các điểm với $a = 0$ được đếm hai lần. Đường bậc ba $y(y - z)(x - z)$ đi qua tất cả các điểm này trừ $[0 : -1 : 1]$. Để sửa khẳng định, ta phải đòi hỏi nhiều hơn là các điểm, như trong @cor:bzt-noether-smooth. Trường hợp các bậc cao hơn là @exr:bzt-cayley-bacharach.

## Một lục giác trong một đường conic

Một định lý mà Pascal in năm 1640 là một trường hợp riêng (@fig:bzt-pascal). Trong đó hai đường bậc ba là các tích của những đường thẳng.

::: corollary cor:bzt-pascal (Định lý Pascal) {lean="none: Mathlib has no Cayley-Bacharach theorem for cubics, and the lines and points of P^2 in Pascal's configuration are not there either"}
Cho $Q$ là một đường conic trơn và cho $q_1, \dots, q_6$ là sáu điểm khác nhau của $Q$. Cho $L_i$ là đường thẳng đi qua $q_i$ và $q_{i + 1}$, với $q_7 = q_1$. Khi đó ba giao điểm
$$ r_1 = L_1 \cap L_4 , \qquad r_2 = L_2 \cap L_5 , \qquad r_3 = L_3 \cap L_6 $$
khác nhau, không nằm trên $Q$, và cùng nằm trên một đường thẳng.
:::

::: proof
Một đường thẳng gặp đường conic tại nhiều nhất hai điểm, vậy $L_i$ gặp $Q$ tại đúng $q_i$ và $q_{i + 1}$. Nói riêng, sáu đường thẳng là khác nhau. Các điểm $r_i$ không nằm trên $Q$, vì chẳng hạn $\{q_1, q_2\}$ và $\{q_4, q_5\}$ không có phần tử chung. Nếu $r_1 = r_2$ thì điểm này nằm trên $L_1$ và $L_2$, vậy nó là $q_2$, một điểm của $Q$. Tương tự $r_1 = r_3$ sẽ nằm trên $L_3$ và $L_4$, và $r_2 = r_3$ sẽ nằm trên $L_2$ và $L_3$.

Đặt $F = L_1L_3L_5$ và $G = L_2L_4L_6$. Một đường thẳng của $F$ và một đường thẳng của $G$ gặp nhau tại một điểm. Chín cặp cho các điểm $q_1, \dots, q_6$ và $r_1, r_2, r_3$, là chín điểm khác nhau. Cho $M$ là đường thẳng đi qua $r_1$ và $r_2$, và $H = QM$. Đường bậc ba này đi qua tám điểm trong số đó, tất cả có thể trừ $r_3$. Theo @thm:bzt-cayley-bacharach nó đi qua $r_3$. Vì $r_3$ không nằm trên $Q$, nó nằm trên $M$.
:::

::: figure fig:bzt-pascal {fig=g7-bzt-pascal width=0.7}
Một lục giác tự cắt trong một elip, với ba điểm mà tại đó các cạnh đối diện gặp nhau. Với một lục giác lồi các điểm này nằm bên ngoài đường conic, và một số điểm có thể nằm trên đường thẳng ở vô cực.
:::

::: check chk:bzt-noether
1. Hai đường bậc ba gặp nhau tại chín điểm khác nhau, và ba điểm trong số đó nằm trên một đường thẳng $L$ không phải là thành phần của đường bậc ba nào trong hai đường. Chứng tỏ rằng sáu điểm còn lại nằm trên một đường conic. (Gợi ý: chọn một đường bậc ba của chùm đi qua một điểm thứ tư của $L$.)
2. Trong chứng minh của @cor:bzt-pascal, ta cần ở đâu việc các $r_i$ không nằm trên $Q$?
:::
