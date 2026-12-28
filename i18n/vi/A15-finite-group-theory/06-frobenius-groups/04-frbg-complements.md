---
title: "Những nhóm nào là phần bù"
source: content/A15-finite-group-theory/06-frobenius-groups/04-frbg-complements.md
source_hash: "805f7bbe"
translator: agent
reviewed_by: ""
---

Trong một nhóm Frobenius, mỗi phần tử $h \ne 1$ của phần bù $H$ di chuyển mọi phần tử của $N \setminus \{1\}$. Điều này cho biết bao nhiêu về $H$? Các nhóm cyclic xuất hiện trong @ex:frbg-affine, và $Q_8$ xuất hiện trong Mục 6.1. Mục này chứng minh rằng một tích như $\mathbb{Z}/3 \times \mathbb{Z}/3$ không bao giờ xuất hiện, và $S_3$ cũng vậy.

## Một tổng trên một phân hoạch

Công cụ là một phép đếm đơn giản. Giả sử một nhóm $U$ là hợp của ít nhất hai nhóm con khác 1 là $U_1, \dots, U_k$, và các nhóm con khác nhau trong số đó chỉ giao nhau tại 1. Ta gọi đây là một phân hoạch của nhóm $U$. Ví dụ, $S_3$ có một phân hoạch thành $A_3$ và ba nhóm con cấp 2.

::: lemma lem:frbg-partition-sum (Tổng trên một phân hoạch) {lean="none: không có trong Mathlib"}
Cho một nhóm hữu hạn $U$ có một phân hoạch thành $k$ nhóm con $U_1, \dots, U_k$, với $k \ge 2$. Cho $U$ tác động bằng các tự đẳng cấu lên một nhóm abel $V$, viết theo lối cộng. Giả sử với mỗi $i$, phần tử 0 là phần tử duy nhất của $V$ được mọi phần tử của $U_i$ giữ cố định. Khi đó $(k - 1)v = 0$ với mọi $v \in V$.
:::

::: proof
Cho $v \in V$. Tổng $\sum_{u \in U_i} uv$ được $U_i$ giữ cố định, nên nó bằng 0. Cộng các đẳng thức này với mọi $i$. Trong tổng chung, mỗi $u \ne 1$ xuất hiện một lần, và 1 xuất hiện $k$ lần. Vậy
$$
0 = \sum_{i=1}^{k} \sum_{u \in U_i} uv = \sum_{u \in U} uv + (k - 1)v .
$$
Tổng trên $U$ được $U$ giữ cố định. Nói riêng, $U_1$ giữ cố định nó, nên nó bằng 0. Do đó $(k - 1)v = 0$.
:::

## Các nhóm con Sylow

::: theorem thm:frbg-complement-sylow (Các nhóm con Sylow của một phần bù Frobenius) {lean="none: các nhóm Frobenius không có trong Mathlib"}
Cho $H$ là một phần bù Frobenius trong một nhóm hữu hạn $G$.

1. Cho $p$ và $q$ là các số nguyên tố, có thể bằng nhau. Mọi nhóm con cấp $pq$ của $H$ là cyclic.
2. Một $p$-nhóm con Sylow của $H$ là cyclic nếu $p$ lẻ. Với $p = 2$, nó là cyclic hoặc là một nhóm quaternion suy rộng.
3. Nếu $|H|$ lẻ, thì $H$ là một nhóm metacyclic. Nó có dạng nêu trong @thm:tnsf-metacyclic.
:::

::: proof
*Phần 1.* Cho $U \le H$ có cấp $pq$ và giả sử $U$ không cyclic. Trước hết ta tìm một nhóm abel mà $U$ tác động lên. Sau đó ta dùng @lem:frbg-partition-sum.

Cho $r$ là một ước nguyên tố của $|N|$. Nhóm $U$ tác động lên $N$ bằng phép liên hợp, và $|U|$ nguyên tố cùng nhau với $|N|$. Một nhóm cấp $pq$ là giải được. Vậy ta có thể dùng @thm:schz-coprime-action, và có một $r$-nhóm con Sylow $R$ của $N$ sao cho $uRu^{-1} = R$ với mọi $u \in U$. Tập
$$
V = \{z \in Z(R) : z^r = 1\}
$$
là một nhóm abel. Nó không tầm thường theo @prop:act-p-group-center. Nó là nhóm con đặc trưng của $R$, nên $U$ tác động lên nó. Không có phần tử $u \ne 1$ nào của $U$ giữ cố định một phần tử khác 1 của $V$.

Tiếp theo ta tìm một phân hoạch của $U$. Mọi phần tử $u \ne 1$ của $U$ có cấp nguyên tố, vì một phần tử cấp $pq$ sẽ sinh ra $U$, và với $p = q$ thì một phần tử cấp $p^2$ cũng vậy. Vậy $U$ là hợp của các nhóm con có cấp nguyên tố của nó, và các nhóm con khác nhau trong số đó giao nhau tại 1. Có bao nhiêu nhóm con như thế? Nếu $p = q$, có $(p^2 - 1)/(p - 1) = p + 1$ nhóm con. Nếu $p < q$, chỉ có một nhóm con cấp $q$, theo các định lý Sylow. $pq - q = q(p - 1)$ phần tử còn lại có cấp $p$, và chúng nằm trong $q$ nhóm con. Tổng cộng có $q + 1$ nhóm con.

Theo @lem:frbg-partition-sum, trong cả hai trường hợp ta được $qv = 0$ với mọi $v \in V$, viết theo lối cộng. Nhưng $rv = 0$ cũng đúng, và $r \ne q$, vì $r$ là ước của $|N|$ và $q$ là ước của $|H|$. Vậy $V = 0$, mâu thuẫn.

*Phần 2.* Cho $P \ne 1$ là một $p$-nhóm con Sylow của $H$. Cho $z \in Z(P)$ có cấp $p$. Nếu $P$ có một nhóm con thứ hai $\langle y \rangle$ cấp $p$, thì $\langle y, z \rangle$ là một nhóm cấp $p^2$ không cyclic, trái với Phần 1. Vậy $P$ có đúng một nhóm con cấp $p$. Theo @thm:pgrp-unique-subgroup, nó là cyclic, hoặc $p = 2$ và nó là một nhóm quaternion suy rộng.

*Phần 3.* Nếu $|H|$ lẻ, mọi nhóm con Sylow của $H$ đều cyclic theo Phần 2, và ta áp dụng được @thm:tnsf-metacyclic.
:::

Điều kiện về các nhóm con cấp $pq$ dễ kiểm tra, và nó loại bỏ nhiều nhóm. Một phần bù không chứa $S_3$, không chứa $V_4$ và không chứa $A_4$. Nó có nhiều nhất một phần tử cấp 2, như mệnh đề tiếp theo cho thấy.

Một phần bù có cấp lẻ không nhất thiết là cyclic, dù mọi nhóm con cấp $pq$ của nó đều cyclic.

::: example ex:frbg-order-63 (Một phần bù cấp 63)
Trên trường $\mathbb{F}_{43}$, lấy các ma trận
$$
x = \begin{pmatrix} 4 & 0 & 0 \\ 0 & 16 & 0 \\ 0 & 0 & 41 \end{pmatrix}, \qquad y = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 6 & 0 & 0 \end{pmatrix} .
$$
Số 4 có cấp 7 modulo 43, và $16 = 4^2$, $41 = 4^4$. Vậy $x$ có cấp 7. Ma trận $y^3$ là ma trận vô hướng 6, có cấp 3, nên $y$ có cấp 9. Một phép tính ngắn cho $yxy^{-1} = x^2$. Vậy $x$ và $y$ sinh ra một nhóm $H$ cấp 63 không abel.

Một phần tử $h \ne 1$ của $H$ có một lũy thừa cấp 7 hoặc cấp 3. Nhóm $\langle x \rangle$ là một 7-nhóm con Sylow chuẩn tắc, nên các phần tử cấp 7 là các lũy thừa $x^k \ne 1$. Ma trận vô hướng $y^3$ nằm trong tâm, nên nó nằm trong mỗi 3-nhóm con Sylow. Các nhóm này là cyclic, nên các phần tử cấp 3 chỉ là $y^3$ và $y^{-3}$. Không ma trận đường chéo nào trong các ma trận $x^k$ và $y^{\pm 3}$ có giá trị riêng 1. Vậy $h$ chỉ giữ cố định vectơ 0. Do đó $\mathbb{F}_{43}^3 \rtimes H$ là một nhóm Frobenius, và phần bù của nó không cyclic.
:::

## Phần bù có cấp chẵn

::: proposition prop:frbg-even (Phần bù có cấp chẵn) {lean="none: Mathlib có bước chính là MonoidHom.FixedPointFree.commute_all_of_involutive"}
Cho $G$ là một nhóm Frobenius với hạt nhân $N$ và một phần bù $H$ có cấp chẵn. Khi đó $H$ có đúng một phần tử $t$ cấp 2, và $t \in Z(H)$. Ta có $tnt^{-1} = n^{-1}$ với mọi $n \in N$, và $N$ là abel.
:::

::: proof
Cho $t \in H$ có cấp 2. Xét ánh xạ $f : N \to N$ với $f(n) = n^{-1} \cdot tnt^{-1}$. Giả sử $f(n) = f(m)$. Khi đó $mn^{-1} = tmt^{-1} \cdot (tnt^{-1})^{-1} = t(mn^{-1})t^{-1}$. Vậy $mn^{-1}$ giao hoán với $t$, và $m = n$. Do đó $f$ là đơn ánh, và nó là song ánh vì $N$ hữu hạn.

Bây giờ cho $x \in N$. Viết $x = n^{-1}tnt^{-1}$. Vì $t^2 = 1$, ta được $txt^{-1} = tn^{-1}t^{-1} \cdot n = (n^{-1}tnt^{-1})^{-1} = x^{-1}$. Vậy phép liên hợp bởi $t$ biến mỗi phần tử của $N$ thành nghịch đảo của nó. Khi đó ánh xạ $x \mapsto x^{-1}$ là một tự đẳng cấu của $N$. Suy ra $xy = (y^{-1}x^{-1})^{-1} = yx$ với $x, y \in N$, và $N$ là abel.

Cho $t'$ là một phần tử cấp 2 bất kỳ của $H$. Phép liên hợp bởi $t'$ cũng biến mỗi phần tử của $N$ thành nghịch đảo của nó. Vậy $t't$ giao hoán với mọi phần tử của $N$, và $N \ne 1$. Do đó $t't = 1$ và $t' = t$. Với $h \in H$, phần tử $hth^{-1}$ có cấp 2, nên nó bằng $t$. Vậy $t \in Z(H)$.
:::

Vậy một hạt nhân không abel có phần bù cấp lẻ, và theo @thm:frbg-complement-sylow, phần bù này là một nhóm metacyclic.

## Một phần bù không giải được

::: example ex:frbg-sl25 (Nhóm SL2(5) làm phần bù)
Cho $p$ là một số nguyên tố, và cho $K$ là một nhóm con của $\mathrm{SL}_2(p)$ có cấp nguyên tố cùng nhau với $p$. Giả sử $g \in K$ giữ cố định một vectơ $v \ne 0$. Khi đó 1 là một giá trị riêng của $g$. Định thức là 1, nên cả hai giá trị riêng đều là 1, và $(g - 1)^2 = 0$. Suy ra $g^p = 1 + (g - 1)^p = 1$. Cấp của $g$ nguyên tố cùng nhau với $p$, nên $g = 1$. Do đó $\mathbb{F}_p^2 \rtimes K$ là một nhóm Frobenius nếu $K \ne 1$.

Bây giờ cho $p = 11$ và
$$
S = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad T = \begin{pmatrix} 3 & 1 \\ 0 & 4 \end{pmatrix} .
$$
Một chương trình cho thấy $S$ và $T$ sinh ra một nhóm con $K$ của $\mathrm{SL}_2(11)$ có cấp 120. Có một đẳng cấu từ $\mathrm{SL}_2(5)$ đến $K$ gửi các ma trận $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ và $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ trên $\mathbb{F}_5$ lần lượt tới $S$ và $T$. Vì 120 nguyên tố cùng nhau với 11, nhóm $\mathrm{SL}_2(5)$ là một phần bù Frobenius. Nhóm Frobenius $\mathbb{F}_{11}^2 \rtimes K$ có cấp $121 \cdot 120 = 14520$. Nó không giải được, vì $\mathrm{SL}_2(5)$ có nhóm thương $A_5$ (@prop:tnsf-a5-cover). Ngoài ra $K$ bắc cầu trên $120$ vectơ khác 0, vì mỗi quỹ đạo có 120 phần tử. Mục 6.7 sẽ trở lại điều này.
:::

@fig:frbg-complement cho thấy các nhóm con của $\mathrm{SL}_2(5)$. Mọi nhóm con khác 1 trong số đó đều là phần bù Frobenius, vì một nhóm con $U \ne 1$ của một phần bù cũng tác động mà không có điểm bất động.

::: figure fig:frbg-complement {fig=a15-frbg-complement width=0.9}
Mười hai lớp liên hợp các nhóm con của $\mathrm{SL}_2(5)$, cùng với cấp của chúng. Có một đường nối từ một lớp đến các lớp lớn hơn kế tiếp. Các nhóm trong khung tròn là cyclic, và các nhóm trong khung chữ nhật không abel. Các nhóm con Sylow có cấp 8, 3 và 5. Nhóm cấp 4 là cyclic, nên $V_4$ không xuất hiện.
:::

$\mathrm{SL}_2(5)$ điển hình đến mức nào? Zassenhaus đưa ra câu trả lời vào năm 1935 [@zassenhaus1935]. Phần ghi chú nói thêm về chứng minh của ông. Ta phát biểu kết quả mà không chứng minh. Nếu một phần bù Frobenius $H$ không giải được, thì nó có một nhóm con chuẩn tắc có chỉ số nhiều nhất là 2 đẳng cấu với $\mathrm{SL}_2(5) \times Z$. Ở đây $|Z|$ nguyên tố cùng nhau với 30, và mọi nhóm con Sylow của $Z$ đều cyclic. Allcock cho một danh sách đầy đủ các phần bù Frobenius, chia thành sáu loại, kèm một chứng minh [@allcock2018, Theorem 1.1 and Remark 3.12]. Danh sách này cũng trả lời một câu hỏi của hình học: đó cũng chính là các nhóm hữu hạn tác động lên một mặt cầu nào đó bằng các phép đẳng cự sao cho không có phần tử khác 1 nào có điểm bất động.

::: check chk:frbg-complements
1. Những nhóm nào trong các nhóm $\mathbb{Z}/4 \times \mathbb{Z}/2$, $S_3$, $\mathbb{Z}/15$ và $D_4$ là phần bù Frobenius?
2. Cho $H$ là một phần bù Frobenius cấp 45. Chứng minh rằng $H$ là cyclic.
3. Một nhóm Frobenius có hạt nhân không abel. @prop:frbg-even loại bỏ những cấp nào của $H$ trong các số từ 2 đến 9?
:::
