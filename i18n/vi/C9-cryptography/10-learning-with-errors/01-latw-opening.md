---
title: "Cơ sở tốt và cơ sở xấu"
source: content/C9-cryptography/10-learning-with-errors/01-latw-opening.md
source_hash: "490de563"
translator: agent
reviewed_by: ""
---

Mọi hệ khóa công khai của Phần II đều dựa trên một trong hai bài toán: phân tích một số nguyên ra thừa số, hoặc tìm một lôgarit rời rạc trong một nhóm. Một máy tính lượng tử chạy thuật toán Shor [@shor1997] giải cả hai bài toán này trong thời gian đa thức. Chưa ai chế tạo được một cỗ máy như vậy với kích thước dùng được. Nhưng một thông điệp bị ghi lại hôm nay có thể bị giải mã sau hai mươi năm, nên ta cần một hệ mã dựa trên một bài toán khác. Hệ mã đó có thể dựa trên điều gì?

Chương này đưa ra một câu trả lời: dựa trên các vectơ ngắn trong một dàn. Các bài toán này đã cũ, chúng đến từ lý thuyết số, và các thuật toán tốt nhất cho chúng, cổ điển hay lượng tử, đều tốn thời gian mũ. Điều bất ngờ của chương là một định lý của Regev. Định lý nói rằng một hệ mã xây dựng trên các đầu vào ngẫu nhiên là an toàn nếu các bài toán dàn là khó trong trường hợp xấu nhất, trên mọi dàn có một số chiều cho trước.

## Dàn và các cơ sở của dàn

::: definition def:latw-lattice (Dàn)
Cho $b_1, \ldots, b_k$ là các vectơ độc lập tuyến tính trong $\mathbb{R}^n$. Tập các tổ hợp nguyên của chúng
$$ L = \{ a_1 b_1 + \cdots + a_k b_k : a_1, \ldots, a_k \in \mathbb{Z} \} $$ {#eq:latw-lattice}
là một dàn hạng $k$, và $b_1, \ldots, b_k$ là một cơ sở của $L$. Ta viết cơ sở thành ma trận $B$ cỡ $k \times n$ có các hàng $b_1, \ldots, b_k$, để $L = \{ aB : a \in \mathbb{Z}^k \}$. Dàn có hạng đầy đủ khi $k = n$. Khi đó định thức của dàn là $\det L = \lvert \det B \rvert$.
:::

Một dàn là một nhóm con của $\mathbb{R}^n$ với phép cộng. Các vectơ nguyên $\mathbb{Z}^n$ tạo thành dàn đơn giản nhất, với cơ sở chính tắc. Hầu hết các dàn của chương này có hạng đầy đủ và nằm trong $\mathbb{Z}^n$. Theo @prop:latw-bases ở dưới, định thức không phụ thuộc vào cơ sở.

Tính độc lập tuyến tính trên $\mathbb{R}$ là một phần của định nghĩa, và điều này quan trọng. Trong $\mathbb{R}$, các số $1$ và $\sqrt 2$ độc lập trên $\mathbb{Q}$ nhưng không độc lập trên $\mathbb{R}$. Các tổ hợp nguyên $a + b\sqrt 2$ của chúng đến gần $0$ tùy ý: các lũy thừa $(\sqrt 2 - 1)^j$ là các tổ hợp như vậy, và chúng dần tới $0$. Vậy nhóm $\mathbb{Z} + \sqrt 2\, \mathbb{Z}$ không phải là một dàn. Ngược lại, trong một dàn, hai điểm khác nhau không bao giờ gần nhau hơn một khoảng cách cố định (@sec:latw-minkowski).

::: example ex:latw-running (Dàn xuyên suốt)
Cho $L$ là tập các vectơ nguyên $(x, y)$ với $y \equiv 3x \pmod{11}$. Các vectơ $(1, 3)$ và $(3, -2)$ nằm trong $L$, và $(23, 14)$ và $(37, 23)$ cũng vậy. Mỗi cặp là một cơ sở của $L$. Gọi $B$ là ma trận có các hàng $(1, 3)$, $(3, -2)$, và $B'$ là ma trận có các hàng $(23, 14)$, $(37, 23)$. Ta có $B' = UB$ với
$$ U = \begin{pmatrix} 8 & 5 \\ 13 & 8 \end{pmatrix}, \qquad \det U = 64 - 65 = -1 . $$
Cả hai định thức đều có giá trị tuyệt đối $11$: $\det B = -2 - 9 = -11$ và $\det B' = 23 \cdot 23 - 14 \cdot 37 = 529 - 518 = 11$.
:::

Vì sao $L$ là cả tập đó chứ không phải một phần nhỏ hơn của nó? Các hàng của $B$ sinh ra một nhóm con của $\mathbb{Z}^2$ có chỉ số $\lvert \det B \rvert = 11$ (A3, @prop:fab-index-det). Ánh xạ $(x, y) \mapsto y - 3x \bmod 11$ từ $\mathbb{Z}^2$ lên $\mathbb{Z}/11$ có hạt nhân với chỉ số $11$, và hạt nhân này chứa nhóm con được sinh ra. Một nhóm con có chỉ số $11$ nằm trong một nhóm con khác cũng có chỉ số $11$ thì bằng nhóm con đó.

Ta gọi $(1, 3)$, $(3, -2)$ là cơ sở tốt và $(23, 14)$, $(37, 23)$ là cơ sở xấu. @fig:latw-bases, ở đầu chương, vẽ cả hai. Các vectơ tốt ngắn và gần vuông góc với nhau. Các vectơ xấu dài và gần song song: góc giữa chúng là $0.54°$. Chúng sinh ra cùng các điểm, nhưng như chương này sẽ chỉ ra, cơ sở xấu che giấu các vectơ ngắn, còn cơ sở tốt làm lộ chúng ra.

::: proposition prop:latw-bases (Hai cơ sở của cùng một dàn)
Cho $B$ và $B'$ là các ma trận thực khả nghịch cỡ $n \times n$. Các hàng của chúng sinh ra cùng một dàn khi và chỉ khi $B' = UB$ với một ma trận nguyên $U$ có $\det U = \pm 1$. Khi đó $\lvert \det B' \rvert = \lvert \det B \rvert$, và số này là thể tích của ô
$$ \mathcal{P}(B) = \{ t_1 b_1 + \cdots + t_n b_n : 0 \le t_i < 1 \} . $$ {#eq:latw-cell}
:::

::: proof
Giả sử hai dàn trùng nhau. Mỗi hàng của $B'$ nằm trong dàn của $B$, nên nó là một tổ hợp nguyên của các hàng của $B$, và $B' = UB$ với một ma trận nguyên $U$. Tương tự, $B = VB'$ với một ma trận nguyên $V$. Khi đó $B = VUB$, và vì $B$ khả nghịch nên $VU = I$. Vậy $\det V \det U = 1$ với hai thừa số nguyên, và $\det U = \pm 1$.

Ngược lại, cho $B' = UB$ với $U$ là một ma trận nguyên có định thức $\pm 1$. Theo A3, @prop:fab-unimodular, các hàng của $U$ tạo thành một cơ sở của $\mathbb{Z}^n$. Vậy mỗi vectơ chính tắc $e_i$ là một tổ hợp nguyên của các hàng của $U$, và có một ma trận nguyên $V$ với $VU = I$. Các hàng của $B' = UB$ nằm trong dàn của $B$, và các hàng của $B = VB'$ nằm trong dàn của $B'$. Vậy hai dàn trùng nhau.

Cuối cùng, $\det B' = \det U \det B = \pm \det B$. Theo A1, @thm:det-volume, hình hộp dựng trên các hàng của $B$ có thể tích $\lvert \det B \rvert$.
:::

Ô lát kín không gian: mỗi $x \in \mathbb{R}^n$ viết được thành $x = v + p$ với đúng một $v \in L$ và một $p \in \mathcal{P}(B)$. Viết $x = t_1 b_1 + \cdots + t_n b_n$ với các $t_i$ thực. Khi đó $v = \lfloor t_1 \rfloor b_1 + \cdots + \lfloor t_n \rfloor b_n$, và $p$ là phần còn lại. Vậy định thức là thể tích không gian ứng với mỗi điểm của dàn. Trong mặt phẳng, đó là diện tích của mỗi ô trong @fig:latw-bases, và nghịch đảo $1/\det L$ là số điểm của dàn trên mỗi đơn vị diện tích.

::: pitfall pit:latw-not-basis (Các vectơ độc lập không tạo thành cơ sở)
Trong một không gian vectơ, $n$ vectơ độc lập trong không gian $n$ chiều tạo thành một cơ sở. Trong một dàn thì không nhất thiết. Các vectơ $(2, 6)$ và $(3, -2)$ nằm trong dàn xuyên suốt và độc lập, nhưng $(1, 3)$ không phải là một tổ hợp nguyên của chúng. Ma trận của chúng có định thức $-22$, gấp đôi $\det L$, nên chúng sinh ra một dàn con có chỉ số $2$. Theo mệnh đề trên, $n$ vectơ độc lập của một dàn $L$ có hạng đầy đủ tạo thành một cơ sở khi và chỉ khi định thức của chúng bằng $\pm \det L$.
:::

## Dàn đối ngẫu

Mỗi dàn đi kèm một dàn thứ hai, đo dàn thứ nhất từ bên ngoài. Dàn đối ngẫu là nơi phép quy dẫn của Regev trong Mục 10.8 tìm ra các bài toán của nó.

::: definition def:latw-dual (Đối ngẫu của một dàn)
Cho $L$ là một dàn có hạng đầy đủ trong $\mathbb{R}^n$. **Đối ngẫu của một dàn Euclid** $L$ là tập
$$ L^* = \{ w \in \mathbb{R}^n : \langle w, v \rangle \in \mathbb{Z} \text{ với mọi } v \in L \} . $$ {#eq:latw-dual}
:::

Cho $B$ là một cơ sở của $L$, và đặt $D = (B^{-1})^{\mathsf{T}}$. Ta khẳng định rằng các hàng $d_1, \ldots, d_n$ của $D$ tạo thành một cơ sở của $L^*$. Tích $DB^{\mathsf{T}}$ là ma trận đơn vị, nên $\langle d_i, b_j \rangle = 1$ khi $i = j$ và bằng $0$ trong các trường hợp còn lại. Một vectơ $w$ nằm trong $L^*$ khi và chỉ khi mọi $\langle w, b_j \rangle$ là số nguyên, vì các điểm khác của $L$ là tổ hợp nguyên của các $b_j$. Viết $w = c_1 d_1 + \cdots + c_n d_n$ với các $c_i$ thực, điều này làm được vì $D$ khả nghịch. Khi đó $\langle w, b_j \rangle = c_j$. Vậy $w \in L^*$ khi và chỉ khi mọi $c_j$ là số nguyên.

Từ đó có ba điều. Dàn đối ngẫu là một dàn có hạng đầy đủ. Định thức của nó là $\lvert \det D \rvert = 1/\det L$. Và đối ngẫu của $L^*$ lại là $L$, vì ma trận $(D^{-1})^{\mathsf{T}}$ là $B$. Một dàn lớn có dàn đối ngẫu nhỏ: nếu $L$ được co giãn với hệ số $c > 0$ thì dàn đối ngẫu của nó được co giãn với hệ số $1/c$.

::: example ex:latw-dual (Dàn đối ngẫu của dàn xuyên suốt)
Với cơ sở tốt, $\det B = -11$ và
$$ B^{-1} = \frac{1}{11} \begin{pmatrix} 2 & 3 \\ 3 & -1 \end{pmatrix} . $$
Ma trận này đối xứng, nên $D = B^{-1}$, và $L^*$ có cơ sở $\frac{1}{11}(2, 3)$, $\frac{1}{11}(3, -1)$. Kiểm tra: $\langle (1, 3), (2, 3) \rangle = 11$ và $\langle (3, -2), (2, 3) \rangle = 0$. Nói cách khác, $L^* = \frac{1}{11} \{ (u, v) \in \mathbb{Z}^2 : u + 3v \equiv 0 \pmod{11} \}$, với định thức $11/121 = 1/11$. Các vectơ ngắn nhất của nó là $\pm \frac{1}{11}(3, -1)$, có độ dài $\sqrt{10}/11 = 0.2875$.
:::

Trong mặt phẳng, dàn đối ngẫu có một hình dạng mà ta nhìn thấy được. Vectơ $(3, -1)$ là $(1, 3)$ quay đi một góc vuông, và $(2, 3)$ là $(3, -2)$ quay đi một góc vuông. Đây không phải là sự tình cờ. Với một dàn trong $\mathbb{R}^2$, hãy quay mọi điểm đi một góc vuông và chia cho $\det L$, ta được $L^*$ (@exr:latw-dual). @fig:latw-dual vẽ hai dàn cùng nhau.

::: figure fig:latw-dual {fig=c9-latw-dual width=0.8}
Dàn xuyên suốt $L$ (các chấm màu mực) và $11 L^*$ (các vòng màu nhấn), tức là dàn đối ngẫu được nhân với $11$ để cả hai vừa một hình. Mỗi điểm của $11L^*$ là một điểm của $L$ quay đi một góc vuông quanh gốc tọa độ. Các đường màu xám $\langle w, x \rangle = j$ ứng với vectơ đối ngẫu $w = \frac{1}{11}(3, -1)$ (mũi tên là $11w$), được đánh dấu $j = 0, 1, 2$, đi qua mọi điểm của $L$.
:::

Các đường trong hình cho thấy một vectơ đối ngẫu làm gì. Với $w \in L^*$, các giá trị $\langle w, v \rangle$, $v \in L$, là số nguyên. Vậy $L$ nằm trên các đường song song $\langle w, x \rangle = j$, $j \in \mathbb{Z}$, cách nhau một khoảng $1/\lvert w \rvert$. Một vectơ đối ngẫu ngắn cắt $L$ thành các lớp cách xa nhau. Đây là hình ảnh nằm sau các cận chuyển đổi (transference) của @sec:latw-minkowski và sau các bộ phân biệt của Mục 10.8.

::: check chk:latw-opening
1. $(5, 4)$ có phải là một điểm của dàn xuyên suốt không? Hãy viết nó theo cơ sở tốt.
2. Các vectơ $(4, 1)$ và $(1, 3)$ nằm trong $L$. Chúng có tạo thành một cơ sở của $L$ không?
3. Dàn đối ngẫu của $\mathbb{Z}^n$ là gì? Dàn đối ngẫu của $2\mathbb{Z}^n$ là gì?
:::
