---
title: "Hệ nguyên đối ngẫu hoàn toàn"
source: content/C7-combinatorial-optimization/02-polyhedra-duality/07-pldy-tdi.md
source_hash: "54d0396c"
translator: agent
reviewed_by: ""
---

Hãy trở lại tam giác $x_1 + x_2 \le 1$, $x_1 - x_2 \le 1$, $-x_1 \le 0$. Các góc của nó là điểm nguyên. Cực đại hóa $x_1$: giá trị là 1, tại $(1, 0)$. Bây giờ hãy chứng minh giá trị này bằng bài toán đối ngẫu. Ta cần $y \ge 0$ với
$$ y_1 + y_2 - y_3 = 1, \qquad y_1 - y_2 = 0, \qquad y_1 + y_2 = 1 . $$
Nghiệm duy nhất là $y = (1/2, 1/2, 0)$. Vậy bài toán gốc có một nghiệm nguyên, còn bài toán đối ngẫu thì không. Hãy thêm hàng thừa $x_1 \le 1$. Tam giác vẫn như cũ, và bây giờ có một nghiệm đối ngẫu nguyên: lấy hàng mới một lần.

## Định nghĩa

::: definition def:pldy-tdi (Hệ nguyên đối ngẫu hoàn toàn)
Cho $A$ và $b$ hữu tỉ. Hệ $Ax \le b$ là **nguyên đối ngẫu hoàn toàn** nếu với mỗi hàng nguyên $c$ mà $\max \{cx : Ax \le b\}$ hữu hạn, bài toán đối ngẫu
$$ \min \{yb : y \ge 0, \ yA = c\} $$
có một nghiệm tối ưu nguyên $y$.
:::

::: lean def:pldy-tdi
:::

Ta viết TDI cho nguyên đối ngẫu hoàn toàn. Một hệ không có nghiệm là TDI, vì không giá trị lớn nhất nào hữu hạn. Các hàng dạng khác được hiểu như trong Mục 2.3: một phương trình là hai hàng với dấu $\le$, và $x_j \ge 0$ là hàng $-x_j \le 0$. Với một ma trận nguyên, ta có thể bỏ qua các hệ số nhân $v_j$ của các hàng $-x_j \le 0$. Chúng là $v = yA - c$, nên chúng nguyên nếu các hệ số nhân còn lại nguyên.

::: theorem thm:pldy-tdi (Một hệ nguyên đối ngẫu hoàn toàn cho một tập đa diện nguyên) {lean="none: không có trong Mathlib"}
Cho $A$ là một ma trận hữu tỉ và $b$ là một cột *nguyên*. Nếu hệ $Ax \le b$ là nguyên đối ngẫu hoàn toàn, thì tập đa diện $P = \{x : Ax \le b\}$ là nguyên.
:::

::: proof
Cho $c$ là một hàng nguyên mà giá trị lớn nhất của $cx$ trên $P$ hữu hạn. Theo tính đối ngẫu, giá trị lớn nhất này bằng $\min \{yb : y \ge 0, yA = c\}$. Theo giả thiết, có một nghiệm tối ưu nguyên $y$. Vậy giá trị lớn nhất là $yb$, một tổng của các tích số nguyên. Bây giờ @thm:pldy-edmonds-giles nói rằng $P$ là nguyên.
:::

Vế phải phải là nguyên. Hệ chỉ có một hàng $x_1 \le 1/2$ trong $\mathbb{R}^1$ là TDI: giá trị lớn nhất của $cx_1$ chỉ hữu hạn với $c \ge 0$, và $y = c$ là nghiệm đối ngẫu. Tập đa diện của nó không phải là nguyên.

Định lý cho nhiều hơn là các góc nguyên. Cho $A$, $b$ và $c$ nguyên, cho $Ax \le b$ là TDI, và cho giá trị lớn nhất hữu hạn. Khi đó
$$ \max \{cx : Ax \le b, \ x \in \mathbb{Z}^n\} = \min \{yb : y \ge 0, \ yA = c, \ y \in \mathbb{Z}^m\} . $$ {#eq:pldy-integer-min-max}
Bây giờ cả hai vế là các bài toán về vectơ nguyên. *Một định lý min-max tổ hợp thường chính là khẳng định rằng một hệ nào đó là TDI.* Một cặp như thế là luồng lớn nhất và lát cắt nhỏ nhất. Một cặp khác là cặp ghép lớn nhất và phủ đỉnh nhỏ nhất trong một đồ thị hai phía.

## Một tính chất của hệ

Tam giác cho thấy TDI không phải là một tính chất của tập đa diện. Mệnh đề sau cho biết điều gì quyết định nó: các hàng chặt tại một mặt cực tiểu. Như trong C4, $\operatorname{cone}$ của một số vectơ là tập các tổng của chúng với các hệ số nhân không âm.

::: proposition prop:pldy-tdi-cones (Phép thử với các nón tại các mặt cực tiểu) {lean="none: không có trong Mathlib"}
Cho $A$ và $b$ hữu tỉ. Với một mặt cực tiểu $F$ của $P = \{x : Ax \le b\}$, gọi $I(F)$ là tập các hàng chặt tại mỗi điểm của $F$. Hệ $Ax \le b$ là nguyên đối ngẫu hoàn toàn khi và chỉ khi với mỗi mặt cực tiểu $F$, mỗi vectơ nguyên trong $\operatorname{cone} \{a_i : i \in I(F)\}$ là một tổng của các hàng $a_i$ với $i \in I(F)$ và các hệ số nhân *nguyên* không âm.
:::

::: proof
Cho hệ là TDI, cho $F$ là một mặt cực tiểu và $c$ là một vectơ nguyên trong nón. Vậy $c = \sum_{i \in I(F)} y_i a_i$ với các số thực $y_i \ge 0$. Với $x \in P$ ta có $cx \le \sum y_i b_i$, và dấu bằng xảy ra trên $F$. Vậy mỗi điểm của $F$ là tối ưu. Cho $y'$ là một nghiệm đối ngẫu tối ưu nguyên. Theo @prop:pldy-slackness, $y'_i = 0$ với mỗi hàng không chặt tại một điểm nào đó của $F$. Vậy $c = \sum_{i \in I(F)} y'_i a_i$.

Ngược lại, giả sử điều kiện đúng, và cho $c$ là một hàng nguyên có giá trị lớn nhất hữu hạn. Theo @cor:pldy-optimal-face, mỗi điểm của một mặt cực tiểu $F$ nào đó là tối ưu. Cho $y$ là một nghiệm đối ngẫu tối ưu. Theo điều kiện bù, $y_i = 0$ với $i \notin I(F)$, nên $c$ nằm trong nón của $F$. Theo điều kiện đã cho, $c = \sum_{i \in I(F)} y'_i a_i$ với các số nguyên $y'_i \ge 0$. Vectơ $y'$ này, với 0 cho các hàng còn lại, chấp nhận được cho bài toán đối ngẫu. Nó thỏa mãn điều kiện bù với mỗi điểm của $F$, nên nó tối ưu.
:::

::: example ex:pldy-cone-systems (Một nón, hai hệ)
Hệ $x_1 \le 0$, $x_1 + 2x_2 \le 0$ có các hàng $(1, 0)$ và $(1, 2)$. Cả hai đều chặt tại góc duy nhất $(0, 0)$. Nón của các hàng là $\{(p, q) : 0 \le q \le 2p\}$. Vectơ nguyên $(1, 1)$ nằm trong nón này, và
$$ (1, 1) = \tfrac{1}{2} (1, 0) + \tfrac{1}{2} (1, 2) $$
là cách viết duy nhất. Vậy hệ không phải là TDI. Tổng quát, $(p, q) = (p - q/2)(1, 0) + (q/2)(1, 2)$, và các hệ số nhân là số nguyên khi và chỉ khi $q$ chẵn. Trong 169 vectơ nguyên của nón với $p \le 12$, có 78 vectơ có $q$ lẻ.

Hãy thêm hàng $x_1 + x_2 \le 0$. Nó là một nửa tổng của hai hàng kia, nên tập đa diện vẫn như cũ. Bây giờ mỗi vectơ nguyên $(p, q)$ của nón là một tổng với các hệ số nhân nguyên. Nếu $q$ chẵn, hãy dùng công thức ở trên. Nếu $q$ lẻ, thì $1 \le q \le 2p - 1$, và $(p, q) - (1, 1)$ có tọa độ thứ hai $q - 1 \ge 0$ là số chẵn, với $q - 1 \le 2(p - 1)$. Vậy nó nằm trong nón, và trường hợp thứ nhất áp dụng được. Hệ mới là TDI.
:::

@fig:pldy-tdi cho thấy nón này với cả hai hệ.

::: figure fig:pldy-tdi {fig=c7-pldy-tdi width=0.95}
Nón của các hàng $(1, 0)$ và $(1, 2)$ cùng các vectơ nguyên của nó. Bên trái: các chấm đặc là các tổng của hai hàng với hệ số nhân nguyên không âm. Các hình vuông rỗng, có tọa độ thứ hai lẻ, thì không phải. Bên phải: có thêm hàng thứ ba $(1, 1)$, mũi tên nét đứt, thì mọi vectơ nguyên đều là tổng như thế.
:::

Trong tam giác ở đầu mục này, các hàng $(1, 1)$ và $(1, -1)$ tại góc $(1, 0)$ cũng thiếu như thế, với $(1, 0)$ ở chính giữa chúng. Hàng mới $x_1 \le 1$ sửa được chỗ thiếu này. Tại hai góc còn lại, các hàng tạo thành một ma trận có định thức $\pm 1$, nên mọi hệ số nhân ở đó đều nguyên. Do đó tam giác với bốn hàng là TDI.

Luôn có thể sửa như thế: mỗi tập đa diện hữu tỉ có một hệ TDI với một ma trận nguyên (@exr:pldy-tdi-system). Với một tập đa diện khác rỗng, hệ của bài tập đó có vế phải nguyên khi và chỉ khi tập đa diện là nguyên. Một hệ TDI có thể cần các hàng thừa, nên nó có thể dài hơn danh sách các mặt tối đa rất nhiều.

## Một họ hệ nguyên đối ngẫu hoàn toàn

Làm sao chứng minh rằng cả một họ hệ là TDI? Ta phải tìm một nghiệm nguyên của bài toán đối ngẫu cho mỗi $c$ nguyên. Đây là một trường hợp mà ta viết ra được nghiệm đó.

::: example ex:pldy-nested (Một dãy tập lồng nhau)
Cho $S_1 \subset S_2 \subset \dots \subset S_k = E$ là các tập hợp, và cho $0 \le b_1 \le \dots \le b_k$ là các số hữu tỉ. Lấy hệ $x \ge 0$, $x(S_i) \le b_i$ với $i = 1, \dots, k$. Chẳng hạn, $x_e$ là sản lượng trong kỳ $e$, và chỉ làm được nhiều nhất $b_i$ đơn vị trong $i$ kỳ đầu.

Bài toán đối ngẫu là cực tiểu hóa $\sum_i y_i b_i$ với $y \ge 0$, sao cho với mỗi $e$, tổng các $y_i$ có $e \in S_i$ ít nhất bằng $c_e$. Cho $e$ nằm trong $S_j$ và không nằm trong $S_{j-1}$, với quy ước $S_0 = \emptyset$. Khi đó $e$ nằm trong $S_j, \dots, S_k$. Vậy đặt $z_j = y_j + \dots + y_k$ và $z_{k+1} = 0$, $b_0 = 0$. Bài toán đối ngẫu nói rằng $z_1 \ge z_2 \ge \dots \ge z_k \ge 0$ và $z_j \ge c_e$ với $e \in S_j \setminus S_{j-1}$, và hàm mục tiêu của nó là
$$ \sum_{i=1}^{k} (z_i - z_{i+1})\, b_i = \sum_{i=1}^{k} z_i\, (b_i - b_{i-1}) . $$
Mọi thừa số $b_i - b_{i-1}$ đều ít nhất bằng 0. Vậy $z$ nhỏ nhất có thể là tối ưu: $z_j$ là số lớn nhất trong 0 và mọi $c_e$ với $e \notin S_{j-1}$. Nếu $c$ nguyên thì $z$ nguyên, và các $y_i = z_i - z_{i+1}$ cũng vậy. Hệ này là TDI. Nếu các $b_i$ là số nguyên, thì tập đa diện là nguyên theo @thm:pldy-tdi.
:::

Chương 8 xét một họ tập lớn hơn nhiều, và ở đó một lập luận trao đổi đưa ta về các dãy tập lồng nhau.

::: check chk:pldy-tdi
1. Hệ $2x_1 \le 2$ trong $\mathbb{R}^1$ có phải là TDI không? Còn hệ $x_1 \le 1$ thì sao?
2. Trong @ex:pldy-nested, cho $E = \{1, 2, 3\}$, $S_i = \{1, \dots, i\}$, $b = (2, 3, 7)$ và $c = (5, 1, 4)$. Tìm $z$, $y$ và giá trị tối ưu, và một $x$ tối ưu.
3. Một hệ là TDI. Nó có còn là TDI sau khi ta nhân mỗi hàng với 2 không? Và sau khi ta thêm một bất đẳng thức hợp lệ có hàng nguyên?
:::
