---
title: "Các nhóm con Hall"
source: content/A15-finite-group-theory/03-schur-zassenhaus-hall/05-schz-hall.md
source_hash: "287e768b"
translator: agent
reviewed_by: ""
---

Một $p$-nhóm con Sylow có cấp là lũy thừa lớn nhất của $p$ trong cấp của nhóm. Nếu ta đòi hỏi các lũy thừa lớn nhất của nhiều số nguyên tố cùng một lúc thì sao? Trong $A_5$, không có nhóm con nào cấp 15. Trong các nhóm giải được, câu trả lời tốt không kém định lý Sylow.

::: definition def:schz-hall (Nhóm con Hall) {lean="none: Mathlib không có các nhóm con Hall"}
Cho $\pi$ là một tập các số nguyên tố. Một **nhóm con Hall** ứng với $\pi$, hay *$\pi$-nhóm con Hall*, của một nhóm hữu hạn $G$ là một nhóm con $H$ sao cho $|H|$ là một $\pi$-số và $|G : H|$ là một $\pi'$-số.
:::

Vậy $|H|$ là tích của các lũy thừa lớn nhất $p^a$ trong $|G|$ của các số nguyên tố $p \in \pi$. Các $p$-nhóm con Hall chính là các $p$-nhóm con Sylow. Một nhóm con $H$ là một nhóm con Hall ứng với một $\pi$ nào đó khi và chỉ khi $|H|$ nguyên tố cùng nhau với $|G : H|$. Một $p'$-nhóm con Hall được gọi là một *$p$-phần bù*, vì một $p$-nhóm con Sylow $P$ và một $p$-phần bù $H$ thỏa mãn $P \cap H = 1$ và $PH = G$ theo @lem:schz-coprime-index. Ở đây không nhóm nào trong hai nhóm nhất thiết phải chuẩn tắc.

::: lemma lem:schz-hall-quotient (Các nhóm con Hall của các thương) {lean="none: không có trong Mathlib"}
Cho $H$ là một $\pi$-nhóm con Hall của $G$, và cho $N \trianglelefteq G$. Khi đó $HN/N$ là một $\pi$-nhóm con Hall của $G/N$, và $H \cap N$ là một $\pi$-nhóm con Hall của $N$.
:::

::: proof
Cấp của $HN/N \cong H/(H \cap N)$ là ước của $|H|$. Chỉ số của nó trong $G/N$ là $|G : HN|$, một ước của $|G : H|$. Cấp của $H \cap N$ là ước của $|H|$. Chỉ số của nó trong $N$ là $|N : H \cap N| = |HN : H|$, và số này cũng là ước của $|G : H|$.
:::

## Định lý Hall

::: theorem thm:schz-hall (Định lý Hall) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm hữu hạn giải được, và cho $\pi$ là một tập các số nguyên tố.

1. $G$ có một $\pi$-nhóm con Hall.
2. Nếu $H$ là một $\pi$-nhóm con Hall và $U$ là một $\pi$-nhóm con của $G$, thì $U \le gHg^{-1}$ với một $g \in G$ nào đó.
3. Tất cả các $\pi$-nhóm con Hall của $G$ liên hợp với nhau.
:::

::: proof
Phần 3 suy ra từ phần 2, vì hai $\pi$-nhóm con Hall có cùng cấp. Ta chứng minh phần 1 và phần 2 bằng quy nạp theo $|G|$. Với $G = 1$, cả hai phần đều hiển nhiên. Cho $G \ne 1$, và cho $M$ là một nhóm con chuẩn tắc tối tiểu của $G$. Như trong chứng minh của @thm:schz-conjugacy, $M$ là một $p$-nhóm abel sơ cấp với một số nguyên tố $p$, vì $G$ giải được. Kế hoạch là giải bài toán trong $G/M$, rồi dùng định lý Schur-Zassenhaus nếu $p \notin \pi$.

*Sự tồn tại.* Theo giả thiết quy nạp, $G/M$ có một $\pi$-nhóm con Hall $K/M$. Chỉ số $|G : K|$ là một $\pi'$-số. Nếu $p \in \pi$, thì $|K|$ là một $\pi$-số, và $K$ là một $\pi$-nhóm con Hall của $G$. Nếu $p \notin \pi$, thì $|M|$ nguyên tố cùng nhau với $|K : M|$. Theo @thm:schz-abelian, $M$ có một phần bù $H$ trong $K$. Cấp $|K : M|$ của nó là một $\pi$-số, và chỉ số $|G : K|\,|M|$ của nó là một $\pi'$-số.

*Các nhóm con.* Cho $H$ và $U$ như trong phần 2. Theo @lem:schz-hall-quotient, $HM/M$ là một $\pi$-nhóm con Hall của $G/M$. Theo giả thiết quy nạp, $\pi$-nhóm $UM/M$ nằm trong một liên hợp của nó. Ta thay $H$ bằng một liên hợp của nó, và có thể giả sử $U \le HM$. Nếu $p \in \pi$, thì $HM$ là một $\pi$-nhóm. Chỉ số của $H$ trong $HM$ là một $\pi$-số và là ước của $\pi'$-số $|G : H|$. Vậy $HM = H$ và $U \le H$. Nếu $p \notin \pi$, thì $H$ là một phần bù của nhóm abel $M$ trong $HM$, và $|M|$ nguyên tố cùng nhau với $|H|$ và với $|U|$. Theo @cor:schz-into-complement, áp dụng trong $HM$, $U$ nằm trong một liên hợp của $H$.
:::

Vậy trong một nhóm giải được, các $\pi$-nhóm con tối đại tạo thành đúng một lớp liên hợp, với mỗi tập $\pi$ các số nguyên tố.

::: example ex:schz-hall-s4 (Một nhóm cấp 60)
Cho $G = S_3 \times D_5$ như trong @sec:schz-opening, và cho $\pi$ là một tập các số nguyên tố. Một $\pi$-nhóm con Hall của một tích $G_1 \times G_2$ là một tích của các $\pi$-nhóm con Hall của các nhân tử, theo @lem:schz-hall-quotient. Vậy ta liệt kê được ngay các nhóm con này:

| $\pi$ | cấp | các $\pi$-nhóm con Hall | số lượng |
| --- | --- | --- | --- |
| $\{2\}$ | 4 | $\langle t \rangle \times \langle s \rangle$ | 15 |
| $\{3\}$ | 3 | $\mathbb{Z}/3 \times 1$ | 1 |
| $\{5\}$ | 5 | $1 \times \mathbb{Z}/5$ | 1 |
| $\{2, 3\}$ | 12 | $S_3 \times \langle s \rangle$ | 5 |
| $\{2, 5\}$ | 20 | $\langle t \rangle \times D_5$ | 3 |
| $\{3, 5\}$ | 15 | $\mathbb{Z}/3 \times \mathbb{Z}/5$ | 1 |

Ở đây $t$ là một trong ba phép phản xạ của $S_3 = D_3$, và $s$ là một trong năm phép phản xạ của $D_5$. @fig:schz-hall cho thấy mười lăm 2-nhóm con Sylow nằm trong các nhóm con Hall khác như thế nào. Nhóm $S_4$ kém thú vị hơn. Các nhóm con Hall của nó là 1, bốn 3-nhóm con Sylow, ba 2-nhóm con Sylow và $S_4$.
:::

::: figure fig:schz-hall {fig=a15-schz-hall width=0.85}
Các 2-nhóm con Sylow $\langle t \rangle \times \langle s \rangle$ của $S_3 \times D_5$ là 15 chấm, mỗi $t$ cho một hàng và mỗi $s$ cho một cột. Một cột ứng với một nhóm con Hall cấp 12, và một hàng ứng với một nhóm con Hall cấp 20. Mỗi chấm nằm trong đúng một hàng và đúng một cột, vì mỗi 2-nhóm con Sylow là giao của hai nhóm con Hall cấp 12 và 20 chứa nó.
:::

## Những gì sai trong các nhóm khác

Khi không có tính giải được, mỗi phần của định lý đều có thể sai. Ta đã thấy rằng $A_5$ không có nhóm con Hall nào ứng với $\{2, 5\}$ và không có nhóm con Hall nào ứng với $\{3, 5\}$. Vậy phần 1 sai.

Phần 2 có thể sai mặc dù các nhóm con Hall tồn tại. Với $\{2, 3\}$, nhóm $A_5$ có nhóm con Hall $A_4$, là nhóm con ổn định của điểm 5. Nhóm $U = \langle (1\ 2\ 3), (1\ 2)(4\ 5) \rangle$ đẳng cấu với $S_3$ và có cấp 6. Nó không nằm trong liên hợp nào của $A_4$, vì nó không giữ cố định điểm nào.

Phần 3 cũng có thể sai.

::: example ex:schz-two-classes (Đẳng cấu nhưng không liên hợp)
Nhóm $G = \mathrm{GL}_3(2)$ có cấp $7 \cdot 6 \cdot 4 = 168 = 24 \cdot 7$. Nó tác động lên không gian $V = \mathbb{F}_2^3$. Không gian này có bảy vectơ khác 0 và bảy mặt phẳng qua 0. Đó là các điểm và các đường thẳng của mặt phẳng Fano trong @fig:schz-two-classes. Trên cả hai tập, $G$ đều bắc cầu. Vậy nhóm con ổn định $H$ của một điểm và nhóm con ổn định $K$ của một đường thẳng có chỉ số 7 và cấp 24. Chúng là các nhóm con Hall ứng với $\{2, 3\}$.

Chúng đẳng cấu với nhau. Ánh xạ $g \mapsto (g^{\mathsf{T}})^{-1}$ là một tự đẳng cấu của $G$. Nếu $g$ giữ cố định vectơ $v$, thì $(g^{\mathsf{T}})^{-1}$ biến mặt phẳng $\{w : v^{\mathsf{T}}w = 0\}$ thành chính nó. Vậy tự đẳng cấu này biến một nhóm con ổn định của một điểm thành một nhóm con ổn định của một đường thẳng.

Chúng không liên hợp với nhau. Mọi liên hợp của $H$ giữ cố định một điểm. Cho $K$ là nhóm con ổn định của mặt phẳng $W$. Một ánh xạ tuyến tính khả nghịch của $W$ mở rộng được lên $V$ sao cho nó đưa một vectơ cho trước nằm ngoài $W$ đến một vectơ cho trước khác cũng nằm ngoài $W$. Vậy $K$ hoán vị bắc cầu ba điểm trên đường thẳng của nó và hoán vị bắc cầu bốn điểm còn lại. Do đó $K$ không giữ cố định điểm nào.
:::

::: figure fig:schz-two-classes {fig=a15-schz-two-classes width=0.95}
Mặt phẳng Fano với bảy điểm và bảy đường thẳng, trong đó một đường thẳng được vẽ thành một đường tròn. Bên trái: nhóm con ổn định của điểm tô đặc có các quỹ đạo gồm 1 điểm và 6 điểm. Bên phải: nhóm con ổn định của đường thẳng đậm có các quỹ đạo gồm 3 điểm và 4 điểm. Vậy hai nhóm con cấp 24 này không liên hợp với nhau.
:::

::: check chk:schz-hall
1. Tìm số nhóm con Hall ứng với $\{2, 3\}$, $\{2, 5\}$ và $\{3, 5\}$ trong $A_4 \times \mathbb{Z}/5$.
2. Cho $H$ là một $\pi$-nhóm con Hall của một nhóm giải được $G$. Chứng minh rằng $N_G(N_G(H)) = N_G(H)$.
3. Chứng minh rằng nhóm con $U$ của $A_5$ ở trên là một $\{2, 3\}$-nhóm con tối đại của $A_5$.
:::
