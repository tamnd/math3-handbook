---
title: "Thứ tự và đối ngẫu"
source: content/G9-differential-topology/07-handle-decompositions/04-hndl-order.md
source_hash: "0e04a71d"
translator: agent
reviewed_by: ""
---

Một hàm Morse có thể có một điểm yên ngựa nằm thấp hơn một cực tiểu địa phương. Vậy trong danh sách các quai, một 1-quai có thể đứng trước một 0-quai. Mục này xếp thứ tự danh sách, đọc danh sách từ trên xuống, và bỏ đi các quai chỉ số $0$ và $n$ không cần thiết.

## Các quai theo thứ tự của chỉ số

Giả sử $h$ được gắn vào $W$, rồi $h'$ được gắn vào $W \cup h$. Nếu miền dán của $h'$ không chạm vào $h$ thì $h'$ được gắn vào chính $W$, và thứ tự không quan trọng. Nếu $h'$ chạy qua $h$ thì trước hết phải đẩy $h'$ ra khỏi $h$. Vật cản là mặt cầu đai của $h$.

::: theorem thm:hndl-rearrangement (Sắp xếp lại) {lean="none: Mathlib không có phép dán các đa tạp dọc theo biên"}
Cho $W$ là một $n$-đa tạp compact với $\partial W = V \sqcup V'$.

1. Giả sử $W \cup h$ nhận được từ $W$ bằng một $\lambda$-quai gắn vào $V'$, và $W \cup h \cup h'$ nhận được từ $W \cup h$ bằng một $\mu$-quai gắn vào biên trên, với $\mu \leq \lambda$. Khi đó trong biên trên của $W \cup h$, ánh xạ dán của $h'$ đẳng luân với một ánh xạ có ảnh nằm trong $V' \setminus \varphi(S^{\lambda-1} \times D^{n-\lambda})$, trong đó $\varphi$ là ánh xạ dán của $h$. Vậy $W \cup h \cup h'$ vi phôi với $W$ có gắn cả hai quai cùng một lúc.
2. Đa tạp $W$ có một phân tích quai tương đối với $V$ trong đó các chỉ số không giảm và mọi quai có cùng chỉ số được gắn cùng một lúc. Từ một phân tích cho trước, ta được một phân tích như thế có cùng số quai với mỗi chỉ số.
3. Có một hàm Morse $f \colon W \to [-\frac12, n + \frac12]$ với $f^{-1}(-\frac12) = V$ và $f^{-1}(n + \frac12) = V'$, và với $f(p) = \lambda$ tại mỗi điểm tới hạn $p$ có chỉ số $\lambda$.
:::

::: proof
*Phần 1.* Gọi $N$ là biên trên của $W \cup h$, một đa tạp có số chiều $n - 1$. Nó chứa mặt cầu đai $B = 0 \times S^{n-\lambda-1}$ của $h$ và mặt cầu dán $S$ của $h'$, và
$$ \dim S + \dim B = (\mu - 1) + (n - \lambda - 1) = (n - 1) + (\mu - \lambda) - 1 < \dim N . $$ {#eq:hndl-dimension-count}
@fig:hndl-order cho thấy ba bước.

*Ra khỏi mặt cầu đai.* Gọi $j \colon S^{\mu-1} \to N$ là phép nhúng của mặt cầu dán. Theo @cor:trnv-open-dense, có các ánh xạ gần $j$ và hoành với $B$, và theo @eq:hndl-dimension-count, một ánh xạ như thế không gặp $B$. Nếu ánh xạ này đủ gần $j$ thì nó đẳng luân với $j$ qua các phép nhúng. Thật vậy, theo @thm:trnv-stability, mọi ánh xạ gần $j$ đều là các phép nhúng. Một phép co rút lên $N$ biến các đoạn thẳng nối $j$ với ánh xạ mới thành một họ ánh xạ, và mọi ánh xạ của họ này đều gần $j$. Theo @thm:tubn-isotopy-extension, phép đẳng luân này mở rộng được ra $N$. Vậy ánh xạ dán $\psi$ của $h'$ đẳng luân với một $\psi_1$ có $\psi_1(S^{\mu-1} \times 0) \cap B = \emptyset$.

*Làm cho ảnh mỏng đi.* Khi $r > 0$ nhỏ, ánh xạ $\psi_1(u, ry)$ có ảnh không gặp ống $\{ |x| \leq r \} \times S^{n-\lambda-1}$ của $B$. Ánh xạ này đẳng luân với $\psi_1$.

*Đẩy ảnh ra khỏi quai.* Trên phần $D^\lambda \times S^{n-\lambda-1}$ của $N$, trường xuyên tâm $x \, \partial/\partial x$ hướng ra xa $B$. Hãy mở rộng nó thành một trường trên $N$ có giá nằm ở gần phần này. Dưới dòng của trường đó, các tập $\{ |x| \leq r \} \times S^{n-\lambda-1}$ lớn lên, và sau một thời gian $T$ nào đó, ảnh của tập này chứa một lân cận của $D^\lambda \times S^{n-\lambda-1}$. Dòng gồm các vi phôi, nên sau thời gian $T$, ảnh của $\psi_1(\cdot, r \cdot)$ nằm ngoài lân cận này. Ta được một ánh xạ dán vào $V' \setminus \varphi(S^{\lambda-1} \times D^{n-\lambda})$, và theo @prop:hndl-isotopy, nó cho cùng một đa tạp.

*Phần 2.* Lấy một phân tích tùy ý (@cor:hndl-existence). Nếu một quai chỉ số $\mu$ đứng ngay sau một quai chỉ số $\lambda > \mu$ thì phần 1 cho phép ta đổi chỗ chúng. Các quai đứng sau giữ các ánh xạ dán của mình, hợp với một vi phôi. Sau hữu hạn lần đổi chỗ, các chỉ số không giảm. Phần 1 và chứng minh của nó cũng đúng khi $h$ được thay bằng nhiều quai $h_1, \dots, h_k$ chỉ số $\lambda$ có các miền dán rời nhau. Mặt cầu sau khi xê dịch không gặp mặt cầu đai nào trong các mặt cầu đai $B_1, \dots, B_k$, và các trường xuyên tâm đẩy nó ra khỏi tất cả các quai này cùng một lúc. Vậy khi $\mu = \lambda$, bằng quy nạp theo số quai, ta gắn được các $\lambda$-quai vào cùng một đa tạp với các miền dán rời nhau.

*Phần 3.* Áp dụng @prop:hndl-function, với tất cả các $\lambda$-quai trong cùng một bước. Chứng minh cho nhiều quai trên một vành cổ vẫn như trước. Sau khi hợp hàm này với một vi phôi tăng, ta được các giá trị $\lambda$.
:::

::: figure fig:hndl-order {fig=g9-hndl-order width=1.0}
Một dải $h'$ có một đầu được dán vào một dải $h$. (a) Đầu đó của $h'$ nằm trên mép của $h$, ở một phía của mặt cầu đai, là mặt cầu gồm hai điểm. (b) Đầu này trượt dọc theo mép, ra xa mặt cầu đai. (c) Cả hai dải đều được dán vào đĩa, và thứ tự không quan trọng.
:::

Một hàm như trong phần 3 được gọi là hàm *tự đánh chỉ số*. Ta viết $W_{(\lambda)}$ cho hợp của một vành cổ của $V$ và mọi quai có chỉ số không vượt quá $\lambda$, và viết $N_\lambda$ cho biên trên của $W_{(\lambda)}$. Vậy $W_{(-1)}$ là vành cổ và $W_{(n)} = W$. Khi $\mu = \lambda + 1$, tổng của hai số chiều trong @eq:hndl-dimension-count bằng đúng $\dim N$. Khi đó nói chung hai mặt cầu gặp nhau tại các điểm, và các điểm này mang thông tin. @sec:hndl-complex đếm các điểm này.

## Lật ngược

::: proposition prop:hndl-dual (Phân tích đối ngẫu) {lean="none: Mathlib không có hàm Morse"}
Một phân tích quai của $W$ tương đối với $V$ có $c_\lambda$ quai chỉ số $\lambda$ cho một phân tích tương đối với $V'$ có $c_\lambda$ quai chỉ số $n - \lambda$, theo thứ tự ngược lại. Lõi của quai đối ngẫu $h^*$ là đối lõi của $h$, mặt cầu dán của $h^*$ là mặt cầu đai của $h$, và mặt cầu đai của $h^*$ là mặt cầu dán của $h$.
:::

::: proof
Lấy $f$ và $\xi$ từ @prop:hndl-function. Khi đó $m + 1 - f$ là một hàm Morse với trường kiểu gradient $-\xi$ và với biên dưới $V'$. Một điểm tới hạn có chỉ số $\lambda$ của $f$ có chỉ số $n - \lambda$ đối với hàm mới, và đĩa đi xuống và đĩa đi lên của nó đổi chỗ cho nhau. Với $a > 0$ nhỏ, phần của $W$ ở phía dưới mức $a$ của $m + 1 - f$ là một vành cổ của $V'$ (@thm:mrse-regular-interval), và mức này không gặp $\partial W$. Vậy khẳng định cần chứng minh là @thm:hndl-morse, áp dụng lần lượt cho từng mức tới hạn, bắt đầu từ mức $a$.
:::

## Những quả cầu thừa

::: proposition prop:hndl-one-zero-handle (Ta cần bao nhiêu quả cầu) {lean="none: Mathlib không có phép dán các đa tạp dọc theo biên"}
Cho $W$ là một $n$-đa tạp compact với $\partial W = V \sqcup V'$, $n \geq 1$. Khi đó $W$ có một phân tích quai tương đối với $V$, xếp theo thứ tự của chỉ số, trong đó

- số các 0-quai là số các thành phần của $W$ không gặp $V$, và
- số các $n$-quai là số các thành phần của $W$ không gặp $V'$.

Vậy một đa tạp đóng liên thông có một phân tích với một 0-quai và một $n$-quai. Nếu $W$ liên thông và $V \neq \emptyset \neq V'$ thì $W$ có một phân tích không có 0-quai và không có $n$-quai.
:::

::: proof
*Các 0-quai.* Lấy một phân tích đã xếp thứ tự. Tập $W_{(0)}$ gồm $V \times [0, 1]$ và các quả cầu $B_1, \dots, B_k$. Khi $\lambda \geq 2$, miền dán của một $\lambda$-quai liên thông và khác rỗng. Vậy các quai này không làm thay đổi tập các thành phần, và các thành phần của $W$ tương ứng với các thành phần của $W_{(1)}$. Giả sử một thành phần của $W_{(1)}$ chứa một quả cầu $B_i$ và một thành phần khác của $W_{(0)}$. Khi đó có một 1-quai $h$ nối một quả cầu $B_i$ của thành phần này với một thành phần khác của $W_{(0)}$, vì nếu không thì $W_{(1)}$ bị tách rời. Các 1-quai được gắn cùng một lúc, nên ta có thể gắn $h$ trước tiên. Theo @ex:hndl-ball-pair, $W_{(0)} \cup h$ vi phôi với $W_{(0)}$ bỏ đi $B_i$, bằng một ánh xạ là ánh xạ đồng nhất trên $V$: ta chỉ thêm vành cổ ngoài của ví dụ đó dọc theo biên trên. Mọi quai khác được gắn bằng cùng các ánh xạ, hợp với vi phôi này. Vậy ta bớt được một 0-quai và một 1-quai. Sau hữu hạn bước, mỗi thành phần của $W_{(1)}$ hoặc chứa các phần của $V \times [0, 1]$ và không chứa quả cầu nào, hoặc chứa một quả cầu và không chứa phần nào của $V \times [0, 1]$.

*Các $n$-quai.* Khi $n \geq 2$, hãy lật ngược phân tích bằng @prop:hndl-dual. Các 0-quai của phân tích mới là các $n$-quai của phân tích ban đầu. Cùng thủ tục đó bỏ đi từng cặp gồm một 0-quai đối ngẫu và một 1-quai đối ngẫu, tức là một $n$-quai và một $(n-1)$-quai. Số các 0-quai không tăng. Hãy lật trở lại.

*Số chiều $1$.* Các thành phần của $W$ là các đoạn thẳng và các đường tròn (@prop:pou-one-manifolds). Một đoạn thẳng không có đầu nào trong $V$ là một 0-quai. Một đoạn thẳng có một đầu trong $V$ là một vành cổ. Một đoạn thẳng có cả hai đầu trong $V$ là một vành cổ có gắn một 1-quai. Một đường tròn là một 0-quai có gắn một 1-quai. Số các quai đúng như đã khẳng định.
:::

Phép toán của @ex:hndl-ball-pair với một đa tạp tổng quát thay cho quả cầu có một tên gọi. Nếu $W_1$ và $W_2$ là hai $n$-đa tạp liên thông có biên liên thông thì một 1-quai nối $\partial W_1$ với $\partial W_2$ cho *tổng liên thông theo biên* $W_1 \natural W_2$. Với các đa tạp có định hướng, 1-quai được gắn sao cho kết quả có định hướng. Theo @thm:tubn-disc cho $\partial W_1$ và $\partial W_2$, tổng này không phụ thuộc vào chỗ gắn, và $\partial(W_1 \natural W_2) = \partial W_1 \# \partial W_2$ khi $n \geq 3$. Ví dụ trên nói rằng $W \natural D^n \cong W$.

::: example ex:hndl-solid (Một quả cầu với $g$ cái ống)
Cho $W$ là một 3-đa tạp compact liên thông có một phân tích gồm một 0-quai và $g$ quai chỉ số $1$, và giả sử $W$ định hướng được. Khi đó $W$ được xác định bởi $g$. Các miền dán là $2g$ đĩa rời nhau trong $S^2$. Cho $\varphi$ và $\varphi'$ là hai bộ ánh xạ dán như thế ứng với hai đa tạp có định hướng. Theo @thm:tubn-disc, ta đưa được đĩa thứ nhất của $\varphi$ đến đĩa thứ nhất của $\varphi'$. Một mặt vẫn liên thông khi ta bỏ đi một đĩa đóng, vì sai khác một vi phôi, đĩa này là một đĩa tròn nhỏ trong một bản đồ (@cor:tubn-disc-complement). Vậy trong phần bù của đĩa thứ nhất, ta đưa được đĩa thứ hai đến chỗ của nó mà không di chuyển đĩa thứ nhất, và cứ tiếp tục như thế. Định lý đĩa cũng có một điều kiện về các định hướng. Theo phần 5 của @lem:hndl-side, một trong hai chân của mỗi 1-quai bảo toàn định hướng, và chân kia đảo ngược định hướng. Một phép phản xạ của $D^2$ ở cả hai chân không làm thay đổi kết quả. Vậy ta có thể giả sử rằng chân thứ nhất của mỗi quai bảo toàn định hướng, cả với $\varphi$ và với $\varphi'$. Khi đó điều kiện này được thỏa mãn. Vậy $W$ là *khối quai* $V_g$, tức là miền bị chặn trong $\mathbb{R}^3$ có biên là mặt chuẩn, không thắt nút, có giống $g$, và $\partial V_g$ là mặt này. Khi $g = 1$, đó là xuyến đặc $D^2 \times S^1$.
:::

::: check chk:hndl-order
1. Khi $\mu = \lambda + 1$, chứng minh phần 1 của @thm:hndl-rearrangement hỏng ở chỗ nào?
2. Hãy lật ngược phân tích của $\mathbb{R}P^2$ có ba quai. Bạn được gì?
3. Một cobordism từ $V$ đến $V'$ có một 0-quai và một 1-quai. Nếu $W$ liên thông và $V$ khác rỗng thì nó có thể là gì?
4. Một 3-đa tạp đóng liên thông có thể có một phân tích quai gồm đúng một 0-quai, một 1-quai và không có quai nào khác không?
:::
