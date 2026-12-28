---
title: "Các nhóm nhỏ đẳng cấu với nhau"
source: content/A15-finite-group-theory/08-projective-special-linear/06-pslq-isomorphisms.md
source_hash: "d7633f9f"
translator: agent
reviewed_by: ""
---

Các nhóm $\mathrm{PSL}_n(q)$ và các nhóm thay phiên là hai danh sách vô hạn các nhóm đơn. Ở đầu hai danh sách, một số nhóm trùng nhau. Khi đó một nhóm tác động theo hai cách tự nhiên, và một tác động bất ngờ thường có ích.

::: theorem thm:pslq-isomorphisms (Bốn nhóm thay phiên và đối xứng) {lean="none: không có trong Mathlib"}
$$
\mathrm{PSL}_2(2) \cong S_3, \qquad \mathrm{PSL}_2(3) \cong A_4, \qquad \mathrm{PSL}_2(4) \cong \mathrm{PSL}_2(5) \cong A_5, \qquad \mathrm{PSL}_2(9) \cong A_6 .
$$ {#eq:pslq-isomorphisms}
:::

::: proof
*q = 2 và q = 3.* Nhóm $\mathrm{PSL}_2(2)$ có cấp 6 và tác động trung thành lên 3 điểm, nên nó là $S_3$. Nhóm $\mathrm{PSL}_2(3)$ có cấp 12 và tác động trung thành lên 4 điểm, nên nó là một nhóm con chỉ số 2 của $S_4$. Nhóm thương có cấp 2, nên mỗi phần tử cấp 3 nằm trong nhóm con này. Nó là $A_4$, vì các 3-chu trình sinh ra $A_4$.

*q = 4 và q = 5.* Cả hai nhóm có cấp 60, và chúng là nhóm đơn theo @thm:pslq-simple. Theo @thm:tnsf-below-168, chúng đẳng cấu với $A_5$. Với $q = 4$, ta nhìn thấy được năm chữ cái: đó là các điểm của đường thẳng xạ ảnh (@prop:prim-pgl2).

*q = 9.* Ta tìm mười đối tượng mà $A_6$ tác động lên. Lấy sáu chữ cái $a_0, a_1, a_2, b_0, b_1, b_2$. Một *cách chia đôi* là một phân hoạch của các chữ cái thành hai tập, mỗi tập gồm ba chữ cái. Có $\binom{6}{3}/2 = 10$ cách chia đôi. Ta đặt tên cho chúng bằng các điểm của đường thẳng xạ ảnh trên $\mathbb{F}_9 = \{r + si\}$, như trong @ex:pslq-nine. Cho $\infty$ là cách chia đôi $\{a_0, a_1, a_2\}, \{b_0, b_1, b_2\}$, và cho $r + si$ là cách chia đôi có được từ $\infty$ khi ta đổi chỗ $a_r$ và $b_s$. Bây giờ xét ba hoán vị chẵn.

1. 3-chu trình $(a_0\, a_1\, a_2)$ giữ cố định $\infty$ và gửi $r + si$ tới $(r + 1) + si$. Vậy nó tác động như $x \mapsto x + 1$.
2. Theo cùng cách ấy, $(b_0\, b_1\, b_2)$ tác động như $x \mapsto x + i$.
3. Hoán vị $(a_0\, b_0)(a_1\, a_2)$ đổi chỗ $\infty$ và $0$, $1$ và $2$, $1 + i$ và $1 + 2i$, $2 + i$ và $2 + 2i$. Nó giữ cố định $i$ và $2i$. Đây là ánh xạ $x \mapsto -1/x$.

Chẳng hạn, $1 + i$ là cách chia đôi $\{b_1, a_0, a_2\}, \{a_1, b_0, b_2\}$. Hoán vị thứ ba gửi nó tới $\{b_1, b_0, a_1\}, \{a_2, a_0, b_2\}$. Đây là $1 + 2i$, và quả thật $-1/(1 + i) = (1 - i)\cdot(-1/2) = 1 - i = 1 + 2i$.

Hai ánh xạ đầu cho mọi phép tịnh tiến $x \mapsto x + b$, là ảnh của các ma trận $u_{12}(b)$. Nếu ta liên hợp chúng bởi $x \mapsto -1/x$, ta được ảnh của các ma trận $u_{21}(c)$. Theo @thm:pslq-generate, ba ánh xạ sinh ra $\mathrm{PSL}_2(9)$. Vậy đồng cấu từ $A_6$ vào nhóm các hoán vị của mười cách chia đôi có ảnh chứa $\mathrm{PSL}_2(9)$. Cả hai nhóm đều có 360 phần tử. Do đó đồng cấu này là một đẳng cấu từ $A_6$ lên $\mathrm{PSL}_2(9)$.
:::

## Nhóm đơn cấp 168

Trong Mục 8.1, ta đã hỏi $\mathrm{GL}_3(2)$ và $\mathrm{PSL}_2(7)$ có đẳng cấu không. Với $q = 2$, mọi định thức và mọi vô hướng khác 0 đều bằng 1, nên $\mathrm{GL}_3(2) = \mathrm{PSL}_3(2)$. Cả hai nhóm là nhóm đơn theo @thm:pslq-simple. Vậy định lý tiếp theo trả lời câu hỏi.

::: theorem thm:pslq-168 (Nhóm đơn cấp 168) {lean="none: không có trong Mathlib"}
Mỗi nhóm đơn cấp 168 đẳng cấu với $\mathrm{PSL}_2(7)$. Nói riêng, $\mathrm{GL}_3(2) \cong \mathrm{PSL}_2(7)$.
:::

::: proof
*Kế hoạch chứng minh.* Cho $G$ là một nhóm đơn cấp $168 = 2^3 \cdot 3 \cdot 7$. Nó tác động lên tám 7-nhóm con Sylow của nó. Ta đặt cho tám đối tượng này các tên $\infty, 0, 1, \dots, 6$ sao cho một phần tử cấp 7 là $x \mapsto x + 1$. Sau đó ta tìm một phần tử của $G$ tác động như $x \mapsto -1/x$. Hai ánh xạ này sinh ra $\mathrm{PSL}_2(7)$.

*Bước 1: tám điểm.* Số 7-nhóm con Sylow đồng dư với $1$ modulo 7 và chia hết 24 (@thm:syl-third). Nó khác 1, vì $G$ là nhóm đơn. Vậy nó bằng 8. Nhóm $G$ hoán vị chúng bằng phép liên hợp, và tác động này bắc cầu theo @thm:syl-second. Hạt nhân của tác động này là một nhóm con chuẩn tắc khác $G$, nên nó là 1. Do đó ta có thể xem $G$ là một nhóm con của $S_8$. Nhóm $G \cap A_8$ chuẩn tắc trong $G$, và chỉ số của nó nhiều nhất là 2. Vậy $G \le A_8$.

*Bước 2: nhóm con ổn định của một điểm.* Cho $P = \langle u \rangle$ là một 7-nhóm con Sylow, và khi xem nó là một điểm, ta gọi nó là $\infty$. Nhóm con ổn định của điểm này là $N_G(P)$, có cấp $168/8 = 21$. Vì $u \ne 1$ có cấp 7, nó di chuyển bảy điểm còn lại theo một chu trình. Chọn một trong các điểm đó làm $0$, và gọi $u^x(0)$ là điểm $x$, với $x \in \mathbb{F}_7$. Khi đó $u(x) = x + 1$. Với $k \in N_G(P)$, ta có $kuk^{-1} = u^a$ với một $a \ne 0$ nào đó. Vậy $k(x + 1) = k(x) + a$, và $k(x) = ax + b$ với $b = k(0)$. Các phần tử có $a = 1$ là 7 phần tử của $P$. Vậy các số $a$ xuất hiện tạo thành một nhóm con cấp $21/7 = 3$ của $\mathbb{F}_7^\times$. Đó là $Q = \{1, 2, 4\}$, và
$$
G_\infty = \{x \mapsto ax + b : a \in Q,\ b \in \mathbb{F}_7\} .
$$

*Bước 3: một phép đối hợp.* Nhóm $G_\infty$ bắc cầu trên các điểm khác $\infty$. Vậy $G$ là 2-bắc cầu, và có một $g \in G$ đổi chỗ $0$ và $\infty$. Nhóm con ổn định $G_{0,\infty}$ là $H = \langle h \rangle$ với $h(x) = 2x$, và $g^2 \in H$. Vậy $t = g^3$ đổi chỗ $0$ và $\infty$, và $t^2 = (g^2)^3 = 1$. Vì $t$ giữ nguyên tập $\{0, \infty\}$, nó chuẩn hóa $H$.

Ta khẳng định $tht^{-1} = h^{-1}$. Nhóm $H$ là một 3-nhóm con Sylow của $G$. Nó giữ cố định $0$ và $\infty$ và không giữ cố định điểm nào khác, nên $N_G(H)$ giữ nguyên tập $\{0, \infty\}$, và $N_G(H) = H \cup tH$ có cấp 6. Nếu khẳng định sai, thì $t$ giao hoán với $h$, và $H$ nằm trong tâm của $N_G(H)$. Khi đó, theo định lý Burnside (@thm:tnsf-burnside), $G$ có một nhóm con chuẩn tắc chỉ số 3. Điều này không thể xảy ra trong một nhóm đơn cấp 168.

*Bước 4: phép đối hợp này là* $x \mapsto -1/x$. Từ $th = h^{-1}t$, ta được $t(2x) = t(x)/2$, và do đó
$$
t(a) = t(1)/a, \qquad t(-a) = t(-1)/a \qquad (a \in Q) .
$$ {#eq:pslq-involution}
Với mỗi $j$, phần tử $h^jt$ cũng đổi chỗ $0$ và $\infty$, và $(h^jt)^2 = h^jh^{-j}t^2 = 1$. Nó gửi $1$ tới $2^jt(1)$. Vậy ta có thể thay $t$ bằng một $h^jt$ nào đó và giả sử $t(1) = 1$ hoặc $t(1) = -1$, vì mỗi phần tử của $\mathbb{F}_7^\times$ thuộc $Q$ hoặc thuộc $-Q$.

Giả sử $t(1) = 1$. Theo @eq:pslq-involution, $t$ giữ cố định 1 và đổi chỗ 2 và 4. Nó biến $-Q$ thành chính nó, nên $t(-1) = -c$ với $c \in Q$, và $t(-a) = -c/a$. Ánh xạ này giữ cố định $-a$ đúng khi $a^2 = c$, và phương trình này có một nghiệm duy nhất $a \in Q$. Vậy $t$ cũng đổi chỗ hai phần tử của $-Q$. Cùng với cặp $0$ và $\infty$, ta có ba chuyển vị, nên $t$ là hoán vị lẻ. Điều này mâu thuẫn với $G \le A_8$.

Vậy $t(1) = -1$, và $t(a) = -1/a$ với $a \in Q$. Vì $t^2 = 1$, ta cũng có $t(-1/a) = a$. Các phần tử $-1/a$ với $a \in Q$ là tất cả các phần tử của $-Q$. Vậy $t(x) = -1/x$ với mọi $x$.

*Bước 5: kết thúc.* Như trong chứng minh cho $q = 9$ ở trên, $x \mapsto x + 1$ và $x \mapsto -1/x$ sinh ra $\mathrm{PSL}_2(7)$. Vậy $\mathrm{PSL}_2(7) \le G$, và cả hai nhóm đều có 168 phần tử.
:::

::: example ex:pslq-matrices (Đẳng cấu viết bằng các ma trận)
Lấy trường $\mathbb{F}_8 = \mathbb{F}_2[\theta]$ với $\theta^3 = \theta + 1$ làm không gian $\mathbb{F}_2^3$, với cơ sở $1, \theta, \theta^2$. Cho $A$ là phép nhân với $\theta$, cho $B$ là ánh xạ $v \mapsto v^2$, và cho $C$ đổi chỗ $\theta$ và $\theta^2$ và giữ cố định 1:
$$
A = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix}, \qquad C = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix} .
$$
Khi đó $B(\theta v) = \theta^2v^2$, nên $BAB^{-1} = A^2$. Đây là hệ thức giữa $x \mapsto 2x$ và $x \mapsto x + 1$. Có một đẳng cấu $\mathrm{PSL}_2(7) \to \mathrm{GL}_3(2)$ với
$$
(x \mapsto x + 1) \mapsto A, \qquad (x \mapsto 2x) \mapsto B, \qquad (x \mapsto -1/x) \mapsto C .
$$
Một chương trình của chương này đã tìm ra $C$. Nó thử mọi phép đối hợp của $\mathrm{GL}_3(2)$ vào vị trí của $C$, và chỉ có phép đối hợp này cho một đồng cấu. Với $C$ này, ba cặp gồm một ánh xạ và ma trận của nó sinh ra một nhóm chỉ có 168 phần tử, và nhờ đó chúng xác định một đẳng cấu.
:::

## Hai nhóm cấp 20160

Với cấp 168, có đúng một nhóm đơn. Một nhóm đơn có luôn được xác định bởi cấp của nó không? Phản ví dụ đầu tiên có cấp $20160 = 8!/2$.

::: proposition prop:pslq-20160 (Hai nhóm đơn cùng cấp) {lean="none: không có trong Mathlib"}
Các nhóm đơn $A_8$, $\mathrm{PSL}_4(2)$ và $\mathrm{PSL}_3(4)$ có $20160$ phần tử. Mọi phép đối hợp của $\mathrm{PSL}_3(4)$ đều liên hợp với nhau, nhưng $A_8$ và $\mathrm{PSL}_4(2)$ có nhiều hơn một lớp phép đối hợp. Vậy $\mathrm{PSL}_3(4)$ không đẳng cấu với nhóm nào trong hai nhóm ấy.
:::

::: proof
Các nhóm này là nhóm đơn theo @thm:alt-an-simple và @thm:pslq-simple, và các cấp có được từ @thm:pslq-orders.

Một phép đối hợp của $\mathrm{PSL}_3(4)$ đến từ một ma trận $g \in \mathrm{SL}_3(4)$ không phải là ma trận vô hướng, với $g^2 = \lambda 1$. Khi đó $\lambda^3 = \det(g^2) = 1$, nên $\lambda 1 \in \mathrm{SL}_3(4)$. Ma trận $\lambda g$ cho cùng một phép đối hợp, và $(\lambda g)^2 = \lambda^31 = 1$. Vậy ta có thể giả sử $g^2 = 1$. Trong đặc số 2, điều này có nghĩa là $(g - 1)^2 = 0$. Vậy ảnh của $g - 1$ nằm trong hạt nhân, và vì $n = 3$, ảnh có số chiều 1. Do đó $g$ là một phép co dịch. Mọi phép co dịch đều liên hợp với nhau theo @thm:pslq-perfect.

Trong $A_8$, các phép đối hợp $(1\,2)(3\,4)$ và $(1\,2)(3\,4)(5\,6)(7\,8)$ có kiểu chu trình khác nhau. Trong $\mathrm{PSL}_4(2) = \mathrm{SL}_4(2)$, các ma trận $g = 1 + E_{12}$ và $g = 1 + E_{13} + E_{24}$ là các phép đối hợp, và $g - 1$ có hạng lần lượt là 1 và 2. Các ma trận $g$ liên hợp với nhau cho cùng một hạng.
:::

Các nhóm $A_8$ và $\mathrm{PSL}_4(2)$ đẳng cấu. Chương 9 chứng minh điều này, và Dickson cho một đẳng cấu [@dickson1901, § 268]. Không còn sự trùng nhau nào khác. Lấy hai nhóm $\mathrm{PSL}_n(q)$ khác nhau và đều là nhóm đơn, hoặc lấy một nhóm như thế và một nhóm thay phiên. Schreier và van der Waerden đã chứng minh rằng chúng chỉ đẳng cấu trong các trường hợp ta đã gặp ở đây [@schreierwaerden1928]. @fig:pslq-isomorphisms cho thấy các trường hợp nhỏ.

::: figure fig:pslq-isomorphisms {fig=a15-pslq-isomorphisms width=0.95}
Các nhóm $\mathrm{PSL}_2(q)$ với $q \le 13$, $\mathrm{PSL}_3(q)$ với $q \le 4$ và $\mathrm{PSL}_4(2)$ cùng với cấp của chúng, và một số nhóm thay phiên và nhóm đối xứng. Một đoạn thẳng nối các nhóm đẳng cấu. Một đoạn nét đứt có dấu chéo nối hai nhóm cùng cấp nhưng không đẳng cấu. Tên của các nhóm không phải là nhóm đơn có màu xám.
:::

::: check chk:pslq-isomorphisms
1. Nhóm $\mathrm{PSL}_2(9)$ tác động lên sáu chữ cái. Nhóm con ổn định của một chữ cái có cấp bao nhiêu, và nó đẳng cấu với nhóm nào?
2. Chứng minh của @thm:pslq-168 dùng việc $G$ là nhóm đơn ở những chỗ nào? Tìm bốn chỗ.
3. Vì sao $1 + E_{13} + E_{24}$ trong $\mathrm{SL}_4(2)$ không phải là một phép co dịch?
:::
