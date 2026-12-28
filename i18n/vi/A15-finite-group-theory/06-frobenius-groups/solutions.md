---
title: "Lời giải"
source: content/A15-finite-group-theory/06-frobenius-groups/solutions.md
source_hash: "4490d6ec"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:frbg-opening
1. Lập phương của $s + ti$ là $s - ti$. Với $x = 1 - i$, ta được $x^3 = 1 + i$ và $(1 + i)(1 + i) + 1 = 2i + 1 = 1 - i$. Vậy $1 - i$ là điểm bất động.
2. Các phần tử chung là các ánh xạ $x \mapsto ax + b$ với $a \ne 0$ là một bình phương. Có $4 \cdot 9 = 36$ phần tử như thế.
3. Với $n$ lẻ. Khi đó mỗi phép phản xạ giữ cố định một đỉnh, và chỉ các phép quay khác 1 không có đỉnh bất động. Với $n$ chẵn, $n/2$ phép phản xạ qua các đường thẳng đi qua trung điểm của các cạnh cũng không có đỉnh bất động. Cùng với $n$ phép quay, có $3n/2$ phần tử, và $3n/2$ không là ước của $2n$.
:::

::: answer chk:frbg-descriptions
1. Chỉ nhóm thứ hai. Trong $D_6$, phép quay cấp 2 giao hoán với mọi phần tử, và trong tích, các phần tử của $\mathbb{Z}/3$ cũng vậy. Theo @lem:frbg-centralizers, một phần tử như thế sẽ nằm trong $N \cap H = 1$. Nhóm gồm mọi ánh xạ $x \mapsto ax + b$ của $\mathbb{F}_7$ là một trường hợp của @ex:frbg-affine.
2. Ta có $|N||H| = 56$, và $|H|$ là ước của $|N| - 1$. Với $|H| = 2, 4, 8, 14, 28$, điều này sai. Vậy $|N| = 8$ và $|H| = 7$.
3. Tương tự, $|N| = 13$ và $|H| = 3$. Các phần tử cấp 3 là các phần tử nằm ngoài $N$, nên có $39 - 13 = 26$ phần tử như thế.
:::

::: answer chk:frbg-theorem
1. Với $g \notin H$, giao $H \cap gHg^{-1}$ là nhóm $V_4$ gồm phép đồng nhất và các tích của hai chuyển vị rời nhau. Vậy điều kiện được thỏa mãn khi và chỉ khi $M$ chứa nhóm này, tức là với $M = V_4$ và $M = H$.
2. Phần tử $r^3$ nằm trong tâm. Mỗi liên hợp trong ba liên hợp của $H$ chứa hai phép phản xạ, và các phép phản xạ này khác nhau. Vậy các liên hợp giao nhau tại $M$, và ta áp dụng được định lý. Tập $N$ gồm mọi phần tử khác sáu phép phản xạ. Nó là nhóm $\langle r \rangle$, và $|N| = |G : H||M| = 3 \cdot 2$.
3. Trong Bước 1, ta cần $hDh^{-1} = D$ với $h \in H$. Trong Bước 3, ta cần các đặc trưng của nhóm thương $H/M$.
:::

::: answer chk:frbg-complements
1. Chỉ $\mathbb{Z}/15$. Các nhóm $\mathbb{Z}/4 \times \mathbb{Z}/2$ và $D_4$ chứa một nhóm $V_4$, và $S_3$ là một nhóm không cyclic cấp $2 \cdot 3$. Nhóm $\mathbb{Z}/15$ đẳng cấu với $\mathbb{F}_{16}^\times$, nên nó là một phần bù theo @ex:frbg-affine.
2. Số các 5-nhóm con Sylow là ước của 9 và đồng dư với 1 modulo 5, nên nó là 1. Số các 3-nhóm con Sylow là ước của 5 và đồng dư với 1 modulo 3, nên nó là 1. Do đó $H$ là tích trực tiếp của các nhóm con Sylow của nó. Chúng cyclic theo @thm:frbg-complement-sylow, và các cấp của chúng nguyên tố cùng nhau. Vậy $H$ là cyclic.
3. Các cấp chẵn: 2, 4, 6 và 8.
:::

::: answer chk:frbg-automorphisms
1. Với các số $n$ lẻ. Một tự đẳng cấu có dạng $x \mapsto ax$ với một phần tử khả nghịch $a$, và nó không có điểm bất động nếu $a - 1$ cũng là một phần tử khả nghịch. Với $n$ lẻ, lấy $a = -1$. Với $n$ chẵn, số $a$ là lẻ, nên $a - 1$ chẵn và không khả nghịch.
2. Các tự đẳng cấu là sáu hoán vị của ba phần tử khác 0. Ba hoán vị trong số đó đổi chỗ hai phần tử và giữ cố định phần tử thứ ba. Vậy có hai tự đẳng cấu không có điểm bất động, đó là các tự đẳng cấu cấp 3.
3. Mọi lũy thừa của $\alpha$ khác 1 đều không có điểm bất động, vì 5 là một số nguyên tố. Vậy các quỹ đạo của $\langle \alpha \rangle$ trên $G \setminus \{1\}$ có năm phần tử, và $|G|$ đồng dư với 1 modulo 5.
:::

::: answer chk:frbg-nilpotent
1. Chẳng hạn vectơ $(1, 1, -2)$.
2. Có, chẳng hạn $\mathbb{Z}/45 \rtimes \mathbb{Z}/2$ với $x \mapsto -x$. Tổng quát, $|H|$ là ước của $9 - 1$ và của $5 - 1$, nên nó là 2 hoặc 4. Cấp 4 xảy ra với $N = \mathbb{F}_9 \times \mathbb{F}_5$, trong đó một phần tử sinh của $H$ tác động lên mỗi nhân tử bằng phép nhân với một phần tử cấp 4.
3. Trong Bước 2, ở chỗ $Q \rtimes \langle \alpha \rangle$ phải là một nhóm Frobenius. Để có điều này, mọi lũy thừa của $\alpha$ khác 1 phải không có điểm bất động trên $Q$. Trong Bước 1, nó cho thấy một thu hẹp của $\alpha$ là tầm thường hoặc lại có cùng cấp nguyên tố ấy.
:::

::: answer chk:frbg-near-fields
1. Cả $1 + i$ và $1 - i$ đều không là bình phương. Vậy $(1 + i) \circ (1 - i) = (1 + i)^3(1 - i) = (1 - i)^2 = -2i = i$. Tương tự, $(1 - i) \circ (1 + i) = (1 + i)^2 = 2i = -i$.
2. Không. Số điểm của một nhóm hữu hạn 2-bắc cầu chính xác là một lũy thừa của một số nguyên tố.
3. Nếu $-1 = 1$, không có gì phải chứng minh. Nếu không, ánh xạ $\alpha(a) = a \circ (-1)$ là một tự đẳng cấu của $(K, +)$. Quy tắc 4 cho $(-1) \circ (-1) = -(1 \circ (-1)) = 1$, nên $\alpha^2 = 1$. Với $a \ne 0$, đẳng thức $a \circ (-1) = a = a \circ 1$ là sai, nên $\alpha$ không có điểm bất động. Theo @prop:frbg-order-two, $\alpha(a) = -a$.
:::

::: answer chk:frbg-exceptional
1. Hai nhóm con đầu. Nhóm $\langle (1\ 2\ 3) \rangle$ có cấp nguyên tố, và $V_4$ chuẩn tắc. Hai 2-nhóm con Sylow giao nhau tại $V_4$, và một nhóm như thế là chuẩn hóa tử của chính nó.
2. Đó là $1_G + \Theta_1 - \chi_4$. Trên lớp của $r$, giá trị của nó là $1 + \varphi + 1 = 2 + \varphi$, và $1 + 1 - \chi_2(r) = 2 + \varphi$. Trên lớp của $r^2$, cả hai giá trị là $3 - \varphi$. Trên mọi lớp khác, cả hai là 0.
3. Bậc là $|G : L| = 6$. Các giá trị tại các lớp của 1, $r$, $r^2$, $(1\ 2)(3\ 4)$ và $(1\ 2\ 3)$ là 6, 1, 1, 2 và 0. Vậy chuẩn là $(36 + 12 + 12 + 15 \cdot 4)/60 = 2$. Chuẩn của $1_L$ là 1. Hàm $1_L$ không bằng 0 ở ngoài $A^\#$.
:::

::: answer chk:frbg-computing
1. Đánh số các đỉnh bằng $\mathbb{Z}/5$, và cho $r(x) = x + 1$ và $s(x) = -x$. Nhóm con ổn định của 0 là $H = \{1, s\}$. Các quỹ đạo khác của nó là $\{1, 4\}$ và $\{2, 3\}$, mỗi quỹ đạo có $|H|$ điểm. Với $y = 1$, lấy $u_y = r$. Lớp kề $rH$ chứa $r$ và $rs$, và $rs(x) = 1 - x$ giữ cố định 3. Vậy $m = r$. Nhóm $\langle r \rangle$ bắc cầu, nên $N = \langle r \rangle$.
2. Lớp kề chứa đúng một phần tử của $N$, và phần tử này khác 1. Các phần tử của $N \setminus \{1\}$ không có điểm bất động, và mọi phần tử nằm ngoài $N$ có một điểm bất động.
3. Cấp 42: $d = 2$ với $N = \mathbb{Z}/21$, và $d = 6$ với $N = \mathbb{Z}/7$. Cấp 54: $d = 2$ với một trong ba nhóm abel cấp 27.
:::

## Bài tập

::: solution exr:frbg-dihedral
Với $n$ lẻ. Cho $R$ là nhóm các phép quay và $s$ là một phép phản xạ. Khi đó $sxs^{-1} = x^{-1}$ với $x \in R$. Với $n$ lẻ, không có $x \ne 1$ nào trong $R$ thỏa mãn $x = x^{-1}$. Vậy $D_n$ là một nhóm Frobenius với hạt nhân $R$ theo @prop:frbg-descriptions.

Có phần bù nào khác không? Theo @exr:frbg-fitting, mỗi hạt nhân chứa nhóm con chuẩn tắc abel $R$. Một hạt nhân không phải là chính $D_n$, và $R$ có chỉ số 2. Vậy $R$ là hạt nhân duy nhất, và mỗi phần bù có cấp 2. Các phần bù là $n$ nhóm $\langle s \rangle$ với $s$ là một phép phản xạ.

Nếu $n$ chẵn, phép quay $r^{n/2}$ giao hoán với mọi phần tử. Theo @lem:frbg-centralizers, một phần tử giao hoán với mọi phần tử của một nhóm Frobenius nằm trong $N \cap H = 1$. Vậy $D_n$ không phải là một nhóm Frobenius.
:::

::: solution exr:frbg-small-orders
Cho $n = |N|$ và $d = |H| \ge 2$. Khi đó $d$ là ước của $n - 1$ và $nd \le 21$, nên $d \le 4$.

Với $d = 2$, ta có $n \le 10$, và $N$ là một nhóm abel cấp lẻ, và phép liên hợp bởi phần tử khác 1 của $H$ biến mỗi phần tử của $N$ thành nghịch đảo của nó. Điều này cho $\mathbb{Z}/3$, $\mathbb{Z}/5$, $\mathbb{Z}/7$, $\mathbb{Z}/9$ và $(\mathbb{Z}/3)^2$.

Với $d = 3$, ta có $n \le 7$, nên $n = 4$ hoặc $n = 7$. Nhóm $\mathbb{Z}/4$ không có tự đẳng cấu nào cấp 3. Với $V_4$ và $\mathbb{Z}/7$, nhóm tự đẳng cấu có đúng một nhóm con cấp 3. Với $d = 4$, ta có $n = 5$, và $\operatorname{Aut}(\mathbb{Z}/5)$ là cyclic cấp 4.

| Cấp | Nhóm | $N$ | $H$ |
| --- | --- | --- | --- |
| 6 | $S_3$ | $\mathbb{Z}/3$ | $\mathbb{Z}/2$ |
| 10 | $D_5$ | $\mathbb{Z}/5$ | $\mathbb{Z}/2$ |
| 12 | $A_4$ | $(\mathbb{Z}/2)^2$ | $\mathbb{Z}/3$ |
| 14 | $D_7$ | $\mathbb{Z}/7$ | $\mathbb{Z}/2$ |
| 18 | $D_9$ | $\mathbb{Z}/9$ | $\mathbb{Z}/2$ |
| 18 | $(\mathbb{Z}/3)^2 \rtimes \mathbb{Z}/2$ | $(\mathbb{Z}/3)^2$ | $\mathbb{Z}/2$ |
| 20 | các ánh xạ $x \mapsto ax + b$ của $\mathbb{F}_5$ | $\mathbb{Z}/5$ | $\mathbb{Z}/4$ |
| 21 | nhóm trong @fig:frbg-partition | $\mathbb{Z}/7$ | $\mathbb{Z}/3$ |

Có tám nhóm.
:::

::: solution exr:frbg-count
*Phần 1.* Các phần tử không có điểm bất động là các phần tử của $N \setminus \{1\}$, nên có $|N| - 1$ phần tử như thế. Phần tử đơn vị giữ cố định mọi điểm. Còn lại $|G| - |N| = |N|(|H| - 1)$ phần tử, và chúng có đúng một điểm bất động.

*Phần 2.* Ta có $351 = 27 \cdot 13$. Số $|H|$ là ước của $|N| - 1$, nên $|H| < |N|$ và $|H|$ là 3, 9 hoặc 13. Với $|H| = 3$, ta có $|N| - 1 = 116$, và với $|H| = 9$, ta có $|N| - 1 = 38$. Cả hai trường hợp bị loại. Vậy $|N| = 27$ và $|H| = 13$. Có 26 phần tử không có điểm bất động và $27 \cdot 12 = 324$ phần tử có đúng một điểm bất động.

*Phần 3.* Các ánh xạ $x \mapsto ax + b$ của $\mathbb{F}_{27}$, trong đó $a$ là một trong 13 bình phương khác 0.
:::

::: solution exr:frbg-a4
*Nhóm con.* Cho $H = \langle (1\ 2\ 3) \rangle$. Nó có bốn liên hợp, một liên hợp cho mỗi điểm được giữ cố định. Hai liên hợp khác nhau giao nhau tại 1.

*Tác động.* $A_4$ tác động lên bốn điểm. Một phần tử khác 1 giữ cố định một điểm là một 3-chu trình, và nó chỉ giữ cố định một điểm.

*Tích nửa trực tiếp.* Nhóm con chuẩn tắc $V_4$ là một phần bù của $H$. Một 3-chu trình hoán vị ba phần tử của $V_4 \setminus \{1\}$ theo một chu trình. Vậy nó không giao hoán với phần tử nào trong số đó.

*Đẳng cấu.* Các ánh xạ $x \mapsto ax + b$ là các hoán vị của bốn phần tử của $\mathbb{F}_4$. Các ánh xạ $x \mapsto x + b$ với $b \ne 0$ là các tích của hai chuyển vị rời nhau. Các ánh xạ với $a \ne 1$ giữ cố định một phần tử và có cấp 3, nên chúng là các 3-chu trình. Vậy cả mười hai ánh xạ đều là hoán vị chẵn. Nếu ta đánh số các phần tử của $\mathbb{F}_4$ từ 1 đến 4, ta được một đẳng cấu đến $A_4$.
:::

::: solution exr:frbg-center
*Phần 1.* Cho $z \in Z(G)$. Chọn $n \ne 1$ trong $N$ và $h \ne 1$ trong $H$. Theo @lem:frbg-centralizers, $z$ nằm trong $C_G(n) \cap C_G(h)$, nên $z \in N \cap H = 1$.

*Phần 2.* Cho $h \ne 1$ trong $H$. Phép liên hợp bởi $h$ là một tự đẳng cấu không có điểm bất động của $N$. Theo phần 1 của @prop:frbg-automorphism, mỗi $x \in N$ có dạng $n^{-1}hnh^{-1}$. Đây là một hoán tử. Vậy $N \le G'$. Khi đó $G'/N$ là nhóm con hoán tử của $G/N$, và $G/N \cong H$. Do đó $G/G' \cong (G/N)/(G'/N) \cong H/H'$.
:::

::: solution exr:frbg-fitting
Vì $|H| = |G : N|$ là ước của $|N| - 1$, hai số này nguyên tố cùng nhau.

Cho $F$ là một nhóm con chuẩn tắc lũy linh của $G$, và giả sử $F$ không nằm trong $N$. Nhóm $F/(F \cap N) \cong FN/N$ không tầm thường, và cấp của nó là ước của $|G : N|$. Vậy $|F|$ có một ước nguyên tố $r$ là ước của $|G : N|$. Cho $y \in F$ có cấp $r$. Khi đó $y \notin N$, vì $r$ không là ước của $|N|$.

Nếu $F \cap N = 1$, thì mỗi phần tử của $F$ giao hoán với mỗi phần tử của $N$, vì mỗi hoán tử $[f, n]$ nằm trong $F \cap N$. Vậy $y$ giao hoán với một $n \ne 1$ nào đó trong $N$, và điều này mâu thuẫn với phần 1 của @lem:frbg-centralizers. Nếu $F \cap N \ne 1$, chọn $n \in F \cap N$ có cấp nguyên tố $s$. Khi đó $s \ne r$. Trong một nhóm lũy linh, hai phần tử có cấp là hai số nguyên tố khác nhau giao hoán với nhau, vì chúng nằm trong hai nhóm con Sylow khác nhau (@thm:solv-finite-nilpotent). Vậy $y$ giao hoán với $n$, và ta lại có một mâu thuẫn.

Vậy $F \le N$. Theo @cor:frbg-kernel, bản thân $N$ lũy linh. Do đó nó là nhóm con chuẩn tắc lũy linh lớn nhất.
:::

::: solution exr:frbg-normal-subgroups
Giả sử $M$ không nằm trong $N$. Khi đó $M$ chứa một phần tử nằm ngoài $N$, và phần tử này liên hợp với một $h \ne 1$ nào đó trong phần bù $H$. Vì $M$ chuẩn tắc, $h \in M$. Với $n \in N$, phần tử $nhn^{-1}$ nằm trong $M$. Theo phần 3 của @lem:frbg-centralizers, các phần tử này lấp đầy lớp kề $Nh$. Vậy $Nh \subseteq M$, và $N = Nh \cdot h^{-1} \subseteq M$.

Trong ví dụ, $N \cong \mathbb{Z}/13$ chỉ có các nhóm con 1 và $N$. Vậy các nhóm con chuẩn tắc là 1 và các nhóm con chuẩn tắc chứa $N$. Các nhóm con chứa $N$ tương ứng với các nhóm con của $G/N \cong \mathbb{F}_{13}^\times$, một nhóm cyclic cấp 12. Với mỗi ước $d$ của 12 có đúng một nhóm con như thế, đó là nhóm các ánh xạ với $a^d = 1$. Vậy có $1 + 6 = 7$ nhóm con chuẩn tắc, với các cấp 1, 13, 26, 39, 52, 78 và 156.
:::

::: solution exr:frbg-characters
*Phần 1.* Giả sử phép liên hợp bởi $h$ biến lớp của $n \in N$ thành chính nó. Khi đó $hnh^{-1} = mnm^{-1}$ với một $m \in N$ nào đó. Vậy $m^{-1}h$ giao hoán với $n$, và nó không nằm trong $N$. Theo phần 1 của @lem:frbg-centralizers, $n = 1$. Vậy chỉ lớp $\{1\}$ được giữ cố định.

Cho $X$ là bảng đặc trưng của $N$, xem như một ma trận vuông. Nó khả nghịch theo các hệ thức trực giao. Phép liên hợp bởi $h$ hoán vị các hàng và các cột của $X$. Vậy có các ma trận hoán vị $P$ và $Q$ với $PX = XQ$. Khi đó $P = XQX^{-1}$, và $P$ và $Q$ có cùng vết. Vết của một ma trận hoán vị là số điểm bất động. Vậy số đặc trưng bất khả quy được $h$ giữ cố định là 1. Đặc trưng $1_N$ được giữ cố định.

*Phần 2.* Theo phần 1, các đặc trưng $\lambda^h$ với $h \in H$ đôi một khác nhau: từ $\lambda^h = \lambda^k$ suy ra $\lambda^{h'} = \lambda$ với $h' = hk^{-1}$ hoặc $h' = k^{-1}h$, nên $h' = 1$. Theo @def:indr-induced-character, thu hẹp của $\operatorname{Ind}_N^G\lambda$ trên $N$ là tổng của mọi $\lambda^h$ với $h \in H$. Theo @thm:indr-frobenius-reciprocity,
$$
\langle \operatorname{Ind}_N^G\lambda, \operatorname{Ind}_N^G\lambda \rangle_G = \Bigl\langle \lambda, \sum_{h \in H} \lambda^h \Bigr\rangle_N = 1 .
$$
Vậy đặc trưng này bất khả quy.

*Phần 3.* Cho $\chi$ là một đặc trưng bất khả quy của $G$, và cho $\lambda$ là một thành phần bất khả quy của thu hẹp của nó trên $N$. Nếu ta chọn được $\lambda \ne 1_N$, thì $\langle \operatorname{Ind}_N^G\lambda, \chi \rangle = \langle \lambda, \operatorname{Res}_N^G\chi \rangle > 0$. Cả hai đặc trưng đều bất khả quy, nên $\chi = \operatorname{Ind}_N^G\lambda$. Nếu không, thu hẹp là $\chi(1)1_N$. Khi đó $N$ nằm trong hạt nhân của $\chi$, và $\chi$ là một đặc trưng của $G/N$.

*Phần 4.* Nhóm thương $G/N \cong \mathbb{Z}/3$ có ba đặc trưng bậc 1. Sáu đặc trưng của $N \cong \mathbb{Z}/7$ khác $1_N$ tạo thành hai quỹ đạo, mỗi quỹ đạo gồm ba đặc trưng. Vậy có hai đặc trưng bậc 3. Tổng các bình phương là $3 \cdot 1 + 2 \cdot 9 = 21$.
:::

::: solution exr:frbg-complement-two
Cho $G$ là một nhóm Frobenius với $|H| = 2$ và $H = \langle t \rangle$. Theo @prop:frbg-even, phép liên hợp bởi $t$ biến mỗi phần tử của $N$ thành nghịch đảo của nó, và $N$ là abel. Số $|H| = 2$ là ước của $|N| - 1$, nên $|N|$ lẻ.

Ngược lại, cho $A \ne 1$ là một nhóm abel cấp lẻ. Khi đó $a \mapsto a^{-1}$ là một tự đẳng cấu cấp 2 của $A$. Nếu $a = a^{-1}$, thì $a^2 = 1$ và $a = 1$. Vậy $A \rtimes \langle t \rangle$ là một nhóm Frobenius theo @prop:frbg-descriptions.

Theo @exr:frbg-fitting, nhóm $A$ được xác định bởi $G$. Vậy ta phải đếm các nhóm abel cấp $225 = 9 \cdot 25$. Có hai nhóm cấp 9 và hai nhóm cấp 25. Vậy có bốn nhóm cấp 450.
:::

::: solution exr:frbg-order-three
*Phần 1.* Theo phần 4 của @prop:frbg-automorphism, $x\alpha(x)\alpha^2(x) = 1$. Vậy $\alpha^2(x) = \alpha(x)^{-1}x^{-1}$. Với $x^{-1}$ thay cho $x$, cùng công thức ấy cho $x^{-1}\alpha(x)^{-1}\alpha^2(x)^{-1} = 1$. Vậy $\alpha^2(x) = x^{-1}\alpha(x)^{-1}$. So sánh hai kết quả, ta được $\alpha(x)^{-1}x^{-1} = x^{-1}\alpha(x)^{-1}$. Vậy $x^{-1}$ và $\alpha(x)^{-1}$ giao hoán với nhau, và $x$ và $\alpha(x)$ cũng vậy.

*Phần 2, quy về trường hợp $\gamma_4(G) = 1$.* Giả sử $\gamma_3(G) \ne 1$. Vì $G$ lũy linh, $\gamma_4(G) \ne \gamma_3(G)$. Nhóm $\gamma_4(G)$ là nhóm con đặc trưng, nên $\alpha$ cảm sinh một tự đẳng cấu không có điểm bất động của $G/\gamma_4(G)$, theo phần 3 của @prop:frbg-automorphism. Nó không tầm thường, nên cấp của nó là 3. Ta thay $G$ bằng $G/\gamma_4(G)$. Vậy $\gamma_4(G) = 1$, và $\gamma_3(G) \ne 1$ nằm trong tâm. Theo @thm:pgrp-lower-central, ta có $[\gamma_2(G), \gamma_2(G)] \le \gamma_4(G) = 1$.

Theo @lem:pgrp-commutator-rules và @thm:pgrp-lower-central, các ánh xạ $b$ và $t$ được xác định tốt và song tuyến tính. Ngoài ra $b(ax, ay) = ab(x, y)$ và $t(aw, az) = at(w, z)$, vì $\alpha$ là một tự đẳng cấu.

*Phần 2, ánh xạ $b$.* Theo phần 1, $b(x, ax) = 0$ với mọi $x \in A_1$. Thay $x$ bằng $x + y$. Khi đó $b(x, ay) + b(y, ax) = 0$, nên $b(x, ay) = -b(y, ax) = b(ax, y)$. Dùng quy tắc này và $a^3 = 1$:
$$
a^2b(x, y) = b(a^2x, a^2y) = b(a^4x, y) = b(ax, y) .
$$

*Phần 2, ánh xạ $t$.* Cho $w \in \gamma_2(G)$ và $z \in G$, và viết $w' = \alpha(w)$, $z' = \alpha(z)$. Theo phần 1, $[wz, w'z'] = 1$. Ta khai triển hoán tử này bằng @lem:pgrp-commutator-rules. Các hoán tử trong $\gamma_3(G)$ nằm trong tâm, $[w, w'] = 1$ và $[z, z'] = 1$. Vậy
$$
1 = [wz, w'z'] = [z, w'z'] \cdot [w, w'z'] = [z, w'] \cdot [w, z'] .
$$
Viết theo lối cộng, $t(w, az) = t(aw, z)$. Như với $b$, suy ra cả hai vế là $a^2t(w, z)$.

*Phần 3.* Ta có $T(ax, y, z) = t(a^2b(x, y), z)$. Dùng quy tắc cho $t$ hai lần, ta được $a^4T(x, y, z) = aT(x, y, z)$. Tương tự, $T(x, ay, z) = aT(x, y, z)$. Ngoài ra $T(x, y, az) = a^2T(x, y, z)$.

Trong đồng nhất thức Hall-Witt, mỗi nhân tử là một liên hợp của một phần tử của $\gamma_3(G)$, nên phép liên hợp không có tác dụng gì. Viết theo lối cộng, ba nhân tử là $-T(z, x, y)$, $-T(y, z, x)$ và $-T(x, y, z)$. Do đó
$$
T(x, y, z) + T(y, z, x) + T(z, x, y) = 0 .
$$
Thay $x$ bằng $ax$. Trong ba số hạng này, biến $x$ lần lượt đứng ở vị trí thứ nhất, thứ ba và thứ hai, nên
$$
aT(x, y, z) + a^2T(y, z, x) + aT(z, x, y) = 0 .
$$
Trừ đi $a$ lần phương trình trước. Ta được $(a^2 - a)T(y, z, x) = 0$, nên phần tử $v = aT(y, z, x)$ thỏa mãn $av = v$. Vì $\alpha$ không có điểm bất động trên $\gamma_3(G) = A_3$, ta được $v = 0$ và $T(y, z, x) = 0$. Nhưng $\gamma_3(G)$ được sinh bởi các giá trị của $T$. Vậy $\gamma_3(G) = 1$, mâu thuẫn.
:::

::: solution exr:frbg-sl23
*Phần 1.* Ta có $S^2 = U^2 = -1$ và $SU = \begin{pmatrix} 0 & 2 \\ 2 & 0 \end{pmatrix} = -US$. Vậy $\pm 1, \pm S, \pm U, \pm SU$ tạo thành một nhóm quaternion. Vết của $T$ là $4 = -1$ và định thức của nó là $3 - 2 = 1$. Vậy $T^2 + T + 1 = 0$, và $T^3 = 1$. Một phép tính cho $TST^{-1} = U$, $TUT^{-1} = SU$ và $T(SU)T^{-1} = S$. Vậy phép liên hợp bởi $T$ biến $Q$ thành chính nó.

*Phần 2.* Nhóm $K = Q \rtimes \langle T \rangle$ có cấp 24. Trong $\mathrm{SL}_2(3)$, nhóm cũng có cấp 24, cho $Q_1$ là 2-nhóm con Sylow và $t$ là một phần tử cấp 3. Theo gợi ý, $Q_1$ chuẩn tắc và là một nhóm quaternion. Nếu $t$ giao hoán với mọi phần tử của $Q_1$, nó sẽ sinh ra một nhóm con chuẩn tắc của $\mathrm{SL}_2(3)$. Nhưng $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ sinh ra hai 3-nhóm con Sylow khác nhau, nên không có 3-nhóm con Sylow nào chuẩn tắc. Vậy $t$ hoán vị ba nhóm con cấp 4 của $Q_1$ mà không giữ cố định nhóm con nào: nếu nó giữ cố định một nhóm con, nó sẽ giữ cố định cả ba, và nó sẽ giao hoán với mọi phần tử của $Q_1$.

Cho $x \in Q_1$ có cấp 4, và đặt $y = txt^{-1}$. Khi đó $tyt^{-1} = \pm xy$. Nếu dấu là $-1$, lấy $-x$ thay cho $x$, trong đó $-1$ là phần tử cấp 2. Khi đó $y$ trở thành $-y$, và $t(-y)t^{-1} = xy = (-x)(-y)$. Vậy ta có thể giả thiết $tyt^{-1} = xy$. Bây giờ $S \mapsto x$, $U \mapsto y$ và $T \mapsto t$ xác định một đẳng cấu $K \cong \mathrm{SL}_2(3)$.

*Phần 3.* Ta có $K \le \mathrm{SL}_2(5)$, vì cả ba định thức là 1. Cấp 24 nguyên tố cùng nhau với 5. Theo phần đầu của @ex:frbg-sl25, $\mathbb{F}_5^2 \rtimes K$ là một nhóm Frobenius, có cấp $25 \cdot 24 = 600$. Các quỹ đạo của $K$ trên 24 vectơ khác 0 có 24 phần tử, nên có đúng một quỹ đạo. Vậy nhóm là 2-bắc cầu trên 25 vectơ. Cấp của nó là $25 \cdot 24$, nên nó 2-bắc cầu chính xác (@lem:prim-one-point-more).

Câu trả lời cho câu hỏi cuối là không. Gần trường này có nhóm nhân đẳng cấu với $K$. Gần trường của @ex:frbg-dickson với $q = 5$ là một gần trường khác. Các bình phương khác 0 trong $\mathbb{F}_{25}$ tạo thành một nhóm cyclic cấp 12 dưới $\circ$, và $K$ không có phần tử nào cấp 12. Thật vậy, bình phương của một phần tử như thế sẽ có cấp 6, còn lũy thừa bậc bốn của nó sẽ có cấp 3 và giao hoán với một phần tử cấp 4. Nhưng một phần tử cấp 3 của $K$ hoán vị các nhóm con cấp 4 mà không giữ cố định nhóm con nào.
:::

::: solution exr:frbg-prime-near-field
Nhóm $(K, +)$ có cấp nguyên tố, nên nó được sinh bởi $1 \ne 0$. Với $c \in K$, ánh xạ $x \mapsto x \circ c$ là cộng tính. Cho $x = 1 + \dots + 1$ với $m$ số hạng. Khi đó $x \circ c = c + \dots + c$ với $m$ số hạng. Cho $c$ là tổng của $k$ số hạng 1. Khi đó $x \circ c$ là tổng của $mk$ số hạng 1. Vậy $m \mapsto 1 + \dots + 1$ xác định một đẳng cấu $\mathbb{F}_p \to K$ đối với cả hai phép toán.
:::

::: solution exr:frbg-sharply-three
*Phần 1.* Cho $(y_1, y_2)$ và $(z_1, z_2)$ là các cặp gồm hai điểm khác nhau của $X \setminus \{x\}$. Có đúng một $g \in G$ với $gx = x$, $gy_1 = z_1$ và $gy_2 = z_2$. Nó nằm trong nhóm con ổn định của $x$.

*Phần 2.* Theo phần 1 và @thm:frbg-sharply, $|X| - 1$ là một lũy thừa của một số nguyên tố. (Với $|X| = 3$, nó là 2.) Nếu $|X| - 1 = q$ là một lũy thừa của một số nguyên tố, thì $\mathrm{PGL}_2(q)$ là 3-bắc cầu chính xác trên $q + 1$ điểm theo @prop:prim-pgl2. Vậy các cỡ là các cỡ ứng với $q \in \{2, 3, 4, 5, 7, 8, 9, 11\}$, tức là 3, 4, 5, 6, 8, 9, 10 và 12.
:::

::: solution exr:frbg-conjugate-complements
Cho $N_i$ là hạt nhân ứng với $H_i$. Theo @exr:frbg-fitting, cả $N_1$ và $N_2$ là nhóm con chuẩn tắc lũy linh lớn nhất của $G$. Vậy $N_1 = N_2 = N$. Cả $H_1$ và $H_2$ là phần bù của $N$ trong $G$. Các cấp $|N|$ và $|G : N|$ nguyên tố cùng nhau. Nhóm $N$ lũy linh theo @cor:frbg-kernel, nên nó giải được. Theo @thm:schz-conjugacy, $H_2 = nH_1n^{-1}$ với một $n \in N$ nào đó.
:::

::: solution exr:frbg-partitions
*Phần 1.* Cho $G$ là một nhóm Frobenius với hạt nhân $N$ và phần bù $H$. Các nhóm con $N$ và $gHg^{-1}$ khác 1. Theo định nghĩa của hạt nhân, mỗi phần tử nằm ngoài $N$ nằm trong một liên hợp của $H$, và $N \cap gHg^{-1} = 1$. Hai liên hợp khác nhau của $H$ giao nhau tại 1.

*Phần 2.* Lấy ba nhóm cyclic sinh bởi một 4-chu trình, bốn nhóm cấp 3 và sáu nhóm sinh bởi một chuyển vị. Mỗi tích của hai chuyển vị rời nhau, chẳng hạn $(1\ 3)(2\ 4) = (1\ 2\ 3\ 4)^2$, là bình phương của một 4-chu trình, và nó chỉ nằm trong một trong các nhóm cyclic cấp 4. Các nhóm con chứa $3 \cdot 3 + 4 \cdot 2 + 6 \cdot 1 = 23$ phần tử khác nhau và khác 1. Vậy chúng tạo thành một phân hoạch, với các cấp 4, 3 và 2.

*Phần 3.* Cho $x$ và $y$ là các phần tử khác 1 nằm trong hai nhóm con khác nhau $U_1$ và $U_2$ của phân hoạch. Cho $m$ là cấp của $x$. Khi đó $xy$ không nằm trong $U_1$ và cũng không nằm trong $U_2$, nên nó nằm trong một nhóm con thứ ba $U_3$. Vì $U$ là abel, $(xy)^m = x^my^m = y^m$. Phần tử này nằm trong $U_3 \cap U_2 = 1$. Vậy $y^m = 1$, và cấp của $y$ là ước của cấp của $x$. Do tính đối xứng, hai cấp bằng nhau.

Hai phần tử $x, x' \ne 1$ của cùng một nhóm con có cùng cấp với một phần tử $y \ne 1$ của một nhóm con khác. Vậy mọi phần tử khác 1 có cùng cấp. Mỗi phần tử khác 1 có một lũy thừa có cấp nguyên tố, nên cấp chung này là một số nguyên tố $p$.
:::

::: solution exr:frbg-self-centralizing
Cho $L = N_G(A)$. Nhóm $L/A$ tác động trung thành lên $A$, vì $C_G(A) = A$. Nó có cấp 2, và $\operatorname{Aut}(A)$ là cyclic cấp 4. Vậy phần tử cấp 2 của nó biến mỗi phần tử của $A$ thành nghịch đảo của phần tử ấy, và $L \cong D_5$. Nhóm $A$ có cấp nguyên tố, nên nó là một nhóm con TI. Ta dùng $\alpha = \chi_1 - \chi_2$ và $\beta = 1_L + \lambda - \chi_1$ trên $L$. Cả hai bằng 0 ở ngoài $A^\#$.

*Phần 1.* Theo @prop:frbg-exceptional, $\operatorname{Ind}\alpha = \Theta_1 - \Theta_2$ với hai đặc trưng bất khả quy khác nhau có cùng bậc $f$. Theo luật thuận nghịch, $\langle \operatorname{Ind}\alpha, 1_G \rangle = \langle \alpha, 1_L \rangle = 0$, nên không đặc trưng nào trong hai đặc trưng này là $1_G$. Bậc $f$ khác 1, vì $G$ đơn và không abel, nên $1_G$ là đặc trưng bậc 1 duy nhất của nó.

Theo @thm:frbg-isometry, $\operatorname{Ind}\beta$ có chuẩn 3, và $\langle \operatorname{Ind}\alpha, \operatorname{Ind}\beta \rangle = \langle \alpha, \beta \rangle = -1$. Ngoài ra $\langle \operatorname{Ind}\beta, 1_G \rangle = \langle \beta, 1_L \rangle = 1$. Vậy $\operatorname{Ind}\beta$ là một tổng có dấu của $1_G$ và hai đặc trưng bất khả quy khác. Cho $u$ và $v$ là các hệ số của $\Theta_1$ và $\Theta_2$ trong đó. Chúng là $0$, $1$ hoặc $-1$, và $u - v = -1$. Vậy $(u, v) = (0, 1)$ hoặc $(u, v) = (-1, 0)$. Do đó
$$
\operatorname{Ind}\beta = 1_G + \Theta_2 + \delta\Psi \quad \text{hoặc} \quad \operatorname{Ind}\beta = 1_G - \Theta_1 + \delta\Psi
$$
với $\delta = \pm 1$ và một đặc trưng bất khả quy $\Psi$ khác $1_G$, $\Theta_1$ và $\Theta_2$. Giá trị tại 1 là 0. Trong trường hợp thứ nhất, $1 + f + \delta\Psi(1) = 0$, nên $\delta = -1$ và $\Psi(1) = f + 1$. Trong trường hợp thứ hai, $\delta\Psi(1) = f - 1 > 0$, nên $\delta = 1$ và $\Psi(1) = f - 1$.

*Phần 2.* Cho $\Phi$ là một đặc trưng bất khả quy của $G$, và xét thu hẹp của nó trên $L$. Cho $m_1$ và $m_2$ là các bội của $\chi_1$ và $\chi_2$, và cho $k$ là tổng các bội của $1_L$ và $\lambda$. Theo luật thuận nghịch,
$$
\langle \Phi, \operatorname{Ind}\alpha \rangle = m_1 - m_2, \qquad \langle \Phi, \operatorname{Ind}\beta \rangle = k - m_1 .
$$
Nếu $\Phi$ không phải là một trong bốn đặc trưng trên, cả hai số này là 0. Vậy $m_1 = m_2 = k$, và $\Phi(1) = 2m_1 + 2m_2 + k = 5k$.

*Phần 3.* Với $\Phi = \Psi$, ta có $m_1 = m_2$ và $k = m_1 + \delta$. Vậy $\Psi(1) = 5m_1 + \delta$. Trong trường hợp thứ nhất, $f = \Psi(1) - 1 = 5m_1 - 2$, đồng dư với 3 modulo 5. Trong trường hợp thứ hai, $f = \Psi(1) + 1 = 5m_1 + 2$.

Với $A_5$, ta có $f = 3$ và $\Psi(1) = 4$, và bậc còn lại là 5.
:::

::: solution exr:frbg-dickson-tables
Chương trình nằm trong `examples/A15/frobenius`. Hàm `Dickson(p)` dựng bảng từ trường có $p^2$ phần tử, và `Check` kiểm tra mọi quy tắc trên mọi bộ ba. Số phần tử thuộc mỗi cấp như sau.

| Cấp | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $q = 5$ | 1 | 1 | 2 | 2 | 2 | 12 | 4 | 0 |
| $q = 7$ | 1 | 1 | 2 | 10 | 2 | 4 | 20 | 8 |
| $K$ của @exr:frbg-sl23 | 1 | 1 | 8 | 6 | 8 | 0 | 0 | 0 |

Luật phân phối trái không đúng với 8640 trong 15625 bộ ba nếu $q = 5$, và với 72576 trong 117649 bộ ba nếu $q = 7$. Các phần tử $c$ trong phần 4 là các phần tử của trường nguyên tố $\mathbb{F}_q$. Với chúng, $c \circ x = cx$ với mọi $x$, vì $c^q = c$. Chương trình cho thấy không có phần tử nào khác.
:::

::: solution exr:frbg-lean-inverts
```lean
import Mathlib.GroupTheory.FixedPointFree

variable {G : Type*} [Group G] [Finite G] (φ : G →* G)

theorem inverts (h1 : ∀ g, φ g = g → g = 1) (h2 : ∀ g, φ (φ g) = g) (g : G) :
    φ g = g⁻¹ := by
  -- write g as x / φ x
  obtain ⟨x, hx⟩ := MonoidHom.FixedPointFree.commutatorMap_surjective (φ := φ) h1 g
  rw [MonoidHom.commutatorMap_apply] at hx
  rw [← hx, map_div, h2, inv_div]

theorem commutes (h1 : ∀ g, φ g = g → g = 1) (h2 : ∀ g, φ (φ g) = g) (a b : G) :
    a * b = b * a := by
  -- compare the images of a⁻¹ and b⁻¹
  have h := map_mul φ a⁻¹ b⁻¹
  rw [inverts φ h1 h2, inverts φ h1 h2, inverts φ h1 h2] at h
  rw [mul_inv_rev, inv_inv, inv_inv] at h
  exact h.symm
```

Định lý thứ nhất dùng song ánh $x \mapsto x\varphi(x)^{-1}$. Nếu $g = x\varphi(x)^{-1}$, thì $\varphi(g) = \varphi(x)x^{-1} = g^{-1}$.
:::
