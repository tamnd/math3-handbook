---
title: "Tor"
source: content/A10-homological-algebra/05-ext-tor/02-exto-tor.md
source_hash: "fd421853"
translator: agent
reviewed_by: ""
---

## Các hàm tử dẫn xuất của tích tensor

Trong chương này $R$ là một vành, và một môđun là một môđun trái khi không nói gì khác. Với một môđun phải $M$, hàm tử $M \otimes_R -$ từ các môđun trái đến các nhóm abel là khớp phải (@thm:tnsm-right-exact), và có đủ môđun xạ ảnh.

::: definition def:exto-tor (Hàm tử Tor)
Cho $M$ là một $R$-môđun phải và $N$ là một $R$-môđun trái. **Hàm tử Tor** bậc $i$ là hàm tử dẫn xuất trái của $M \otimes_R -$:
$$ \operatorname{Tor}_i^R(M, N) = L_i(M \otimes_R -)(N) = H_i(M \otimes_R Q) , $$ {#eq:exto-tor}
trong đó $Q \to N$ là một giải thức xạ ảnh.
:::

::: lean def:exto-tor
:::

Vậy $\operatorname{Tor}_0^R(M, N) \cong M \otimes_R N$. Một dãy khớp ngắn $0 \to N' \to N \to N'' \to 0$ cho dãy khớp dài
$$ \cdots \to \operatorname{Tor}_1^R(M, N) \to \operatorname{Tor}_1^R(M, N'') \xrightarrow{\ \delta\ } M \otimes_R N' \to M \otimes_R N \to M \otimes_R N'' \to 0 , $$ {#eq:exto-tor-long}
theo đối ngẫu của @thm:drvf-long-exact. Một đồng cấu $M \to M'$ cho $M \otimes_R Q \to M' \otimes_R Q$, nên $\operatorname{Tor}_i^R$ là một hàm tử của cả hai biến.

Có một dãy khớp dài thứ hai. Cho $0 \to M' \to M \to M'' \to 0$ là khớp. Mỗi $Q_n$ là xạ ảnh, do đó phẳng (@prop:injf-projective-flat). Vậy $0 \to M' \otimes_R Q \to M \otimes_R Q \to M'' \otimes_R Q \to 0$ là một dãy khớp các phức, và @thm:lexh-long-exact cho
$$ \cdots \to \operatorname{Tor}_1^R(M, N) \to \operatorname{Tor}_1^R(M'', N) \xrightarrow{\ \delta\ } M' \otimes_R N \to M \otimes_R N \to M'' \otimes_R N \to 0 . $$ {#eq:exto-tor-long-first}

## Tính cân bằng

Ta cũng có thể lấy giải thức của $M$. Định lý tiếp theo nói rằng kết quả là như nhau, và rằng các môđun phẳng là đủ. Một *giải thức phẳng* của $N$ là một phức $Q$ các môđun phẳng với $Q_n = 0$ với $n < 0$ và một tựa đẳng cấu $Q \to N$. Một hàm tử của hai biến có thể lấy dẫn xuất theo mỗi biến, với cùng một kết quả, là một **song hàm tử cân bằng**.

::: theorem thm:exto-tor-balance (Tính cân bằng của Tor) {lean="none: Mathlib có Tor qua một giải thức xạ ảnh của một trong hai biến, nhưng không có sự cân bằng của hai cách ở dạng này"}
Cho $P \to M$ là một giải thức phẳng của môđun phải $M$, và $Q \to N$ là một giải thức phẳng của môđun trái $N$. Khi đó các cấu xạ
$$ P \otimes_R N \leftarrow P \otimes_R Q \to M \otimes_R Q $$ {#eq:exto-tor-balance}
là các tựa đẳng cấu. Vậy $\operatorname{Tor}_i^R(M, N) \cong H_i(P \otimes_R N) \cong H_i(M \otimes_R Q)$ với mọi $i$. Với $P$ cố định, đẳng cấu thứ nhất tự nhiên theo $N$, và với $Q$ cố định, hợp thành tự nhiên theo $M$. Một cấu xạ nâng của một đồng cấu lên các giải thức cũng cho một hình vuông giao hoán.
:::

::: proof
Phức $P \otimes_R Q$ là phức toàn phần của phức kép $P_p \otimes_R Q_q$, và $M \otimes_R Q$ là phức toàn phần của một phức kép có một cột. Cố định $q$. Vì $Q_q$ phẳng, $- \otimes_R Q_q$ là một hàm tử khớp, nên $P \otimes_R Q_q \to M \otimes_R Q_q$ là một tựa đẳng cấu (@prop:chcx-exact-functors). Điều này đúng trên mọi hàng.

Mọi số hạng ở các bậc $\leq 0$. Đọc các phức kép trong phạm trù đối của phạm trù các nhóm abel. Ở đó chúng nằm ở các bậc $\geq 0$, và các dấu của phức toàn phần không đổi, vì $(-1)^{-p} = (-1)^p$. Vậy @cor:chcx-rows-qis áp dụng được, và $P \otimes_R Q \to M \otimes_R Q$ là một tựa đẳng cấu. Theo cùng cách, với các cột, $P \otimes_R Q \to P \otimes_R N$ là một tựa đẳng cấu, vì mỗi $P_p$ phẳng.

Nếu $Q$ là một giải thức xạ ảnh, $H_i(M \otimes_R Q)$ là $\operatorname{Tor}_i^R(M, N)$ theo định nghĩa. Vậy $H_i(P \otimes_R N) \cong \operatorname{Tor}_i^R(M, N)$ với mọi $P$ phẳng. Với $P$ này cố định, khẳng định thứ nhất cho điều cần chứng minh với mọi $Q$ phẳng. Với các giải thức xạ ảnh, mỗi đồng cấu có một cấu xạ nâng (@thm:resl-comparison). Các cấu xạ trong @eq:exto-tor-balance giao hoán với các cấu xạ nâng của các đồng cấu của $M$ và $N$, và điều này cho các khẳng định cuối.
:::

Trong @fig:exto-balance đường đi là một bậc thang. Với $i = 1$ lấy một chu trình trong $P_1 \otimes N$. Nâng nó lên $P_1 \otimes Q_0$, đưa nó đến $P_0 \otimes Q_0$, nâng kết quả lên $P_0 \otimes Q_1$, và đưa nó đến $M \otimes Q_1$.

::: figure fig:exto-balance {fig=a10-exto-balance width=0.95}
Phức kép $P_p \otimes_R Q_q$ với hai cạnh $P_p \otimes_R N$ và $M \otimes_R Q_q$. Các hàng và các cột là khớp khi ta thêm các cạnh. Vậy một lớp có thể đi từ cạnh này sang cạnh kia dọc theo một đường chéo.
:::

Nếu $R$ giao hoán, mọi $\operatorname{Tor}_i^R(M, N)$ là các $R$-môđun, và việc đổi chỗ các nhân tử cho $\operatorname{Tor}_i^R(M, N) \cong \operatorname{Tor}_i^R(N, M)$.

## Bài kiểm tra tính phẳng

::: theorem thm:exto-flat (Tính phẳng qua Tor) {lean="none: thư viện này chưa phát biểu các điều kiện với Tor"}
Với một $R$-môđun trái $N$ các khẳng định sau tương đương.

1. $N$ phẳng.
2. $\operatorname{Tor}_i^R(M, N) = 0$ với mọi môđun phải $M$ và mọi $i > 0$.
3. $\operatorname{Tor}_1^R(R/I, N) = 0$ với mọi iđêan phải hữu hạn sinh $I$ của $R$.
4. Ánh xạ $I \otimes_R N \to N$, $r \otimes n \mapsto rn$, là đơn ánh với mọi iđêan phải hữu hạn sinh $I$.
:::

::: proof
*1 suy ra 2.* Môđun $N$ ở bậc $0$ là một giải thức phẳng của chính nó. Dùng @thm:exto-tor-balance.

*2 suy ra 3*, vì 3 là một trường hợp đặc biệt. *3 tương đương với 4* theo @eq:exto-tor-long-first với $0 \to I \to R \to R/I \to 0$, vì $\operatorname{Tor}_1^R(R, N) = 0$ và $R \otimes_R N = N$.

*4 suy ra 1.* Trước hết, cho $I$ là một iđêan phải bất kỳ, và cho $\sum_j a_j \otimes n_j$ đi đến $0$ trong $N$. Cho $I_0$ là iđêan sinh bởi hữu hạn các $a_j$. Trong $I_0 \otimes_R N$ cùng tổng đó đi đến $0$ trong $N$, nên nó bằng $0$ ở đó, và do đó trong $I \otimes_R N$. Vậy $I \otimes_R N \to N$ là đơn ánh với mọi iđêan phải $I$.

Cho $N^+ = \operatorname{Hom}_{\mathbb{Z}}(N, \mathbb{Q}/\mathbb{Z})$ là [[character-module|môđun đặc trưng]], một $R$-môđun phải. Theo phép liên hợp của @thm:chcx-adjunction, phần 1, $\operatorname{Hom}_R(A, N^+) \cong (A \otimes_R N)^+$, tự nhiên theo môđun phải $A$. Vậy phép hạn chế $\operatorname{Hom}_R(R, N^+) \to \operatorname{Hom}_R(I, N^+)$ là đối ngẫu của $I \otimes_R N \to N$. Ánh xạ này là đơn ánh, nên đối ngẫu của nó là toàn ánh (@prop:injf-character). Theo tiêu chuẩn Baer (@thm:injf-baer) $N^+$ là một môđun phải nội xạ.

Bây giờ cho $A \to B$ là một ánh xạ đơn ánh giữa các môđun phải. Khi đó $\operatorname{Hom}_R(B, N^+) \to \operatorname{Hom}_R(A, N^+)$ là toàn ánh. Nó là đối ngẫu của $A \otimes_R N \to B \otimes_R N$, nên ánh xạ này là đơn ánh theo @prop:injf-character. Do đó $N$ phẳng.
:::

A6 có bài kiểm tra bằng các môđun đặc trưng trên một vành giao hoán (@prop:injf-lambek). Ở đây $R$ là một vành bất kỳ.

## Tor trên các số nguyên và trên Z/4

::: proposition prop:exto-tor-z (Tor của các nhóm abel) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $A$ và $B$ là các nhóm abel.

1. $\operatorname{Tor}_i^{\mathbb{Z}}(A, B) = 0$ với $i \geq 2$.
2. $\operatorname{Tor}_1^{\mathbb{Z}}(\mathbb{Z}/n, B) \cong {}_nB$ với $n \geq 1$, và $\operatorname{Tor}_1^{\mathbb{Z}}(\mathbb{Q}/\mathbb{Z}, B)$ đẳng cấu với nhóm con xoắn của $B$.
3. $\operatorname{Tor}_1^{\mathbb{Z}}(A, B)$ là một nhóm xoắn, và nó là $0$ nếu $A$ hay $B$ không xoắn.
:::

::: proof
Cho $F \to B$ là toàn ánh với $F$ tự do, và cho $K$ là hạt nhân của nó. Nhóm $K$ không xoắn, nên nó phẳng (@thm:injf-flat-torsion-free). Vậy $K \to F$ là một giải thức phẳng của $B$, điều này cho phần 1, và $\operatorname{Tor}_1(A, B)$ là hạt nhân của $A \otimes K \to A \otimes F$.

Với phần 2, lấy tích tensor của giải thức $\mathbb{Z} \xrightarrow{n} \mathbb{Z}$ của $\mathbb{Z}/n$ với $B$. Hạt nhân của $n$ trên $B$ là ${}_nB$. Dãy $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ và $\operatorname{Tor}_1(\mathbb{Q}, B) = 0$ cho thấy $\operatorname{Tor}_1(\mathbb{Q}/\mathbb{Z}, B)$ là hạt nhân của $B \to \mathbb{Q} \otimes B$. Theo @thm:injf-localization-tensor đây là tập các $b$ với $nb = 0$ với $n \neq 0$ nào đó.

Với phần 3, các nhóm không xoắn là phẳng, nên @thm:exto-flat và tính cân bằng cho khẳng định thứ hai. Hàm tử $\mathbb{Q} \otimes -$ là khớp, nên $\mathbb{Q} \otimes \operatorname{Tor}_1(A, B)$ là hạt nhân của $(\mathbb{Q} \otimes A) \otimes K \to (\mathbb{Q} \otimes A) \otimes F$. Nhóm $\mathbb{Q} \otimes A$ phẳng, nên hạt nhân này là $\operatorname{Tor}_1(\mathbb{Q} \otimes A, B) = 0$. Do đó mỗi phần tử của $\operatorname{Tor}_1(A, B)$ bị một số nguyên khác không triệt tiêu.
:::

Tên Tor là viết tắt của từ tiếng Anh torsion, nghĩa là xoắn. Trong @sec:exto-opening hạt nhân của $6$ trên $\mathbb{Z}/4$ là $\operatorname{Tor}_1(\mathbb{Z}/6, \mathbb{Z}/4)$, và nó có $\gcd(6, 4) = 2$ phần tử.

::: example ex:exto-tor-z4 (Tor không bao giờ kết thúc)
Cho $R = \mathbb{Z}/4$. Phức $\cdots \xrightarrow{2} R \xrightarrow{2} R \xrightarrow{2} R$ là một giải thức tự do của $\mathbb{Z}/2$. Lấy tích tensor của nó với $\mathbb{Z}/2$. Mọi ánh xạ trở thành $0$, nên
$$ \operatorname{Tor}_i^{\mathbb{Z}/4}(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2 \qquad \text{với mọi } i \geq 0 . $$
Trên $\mathbb{Z}$ các nhóm là $\mathbb{Z}/2$ với $i = 0, 1$ và $0$ với $i \geq 2$. Vậy chỉ số trên $R$ là quan trọng.
:::

::: check chk:exto-tor
1. Tìm $\operatorname{Tor}_1^{\mathbb{Z}}(\mathbb{Z}/12, \mathbb{Z}/8 \oplus \mathbb{Z})$.
2. Cho $I$ là một iđêan phải và $J$ là một iđêan trái của $R$. Chỉ ra rằng $\operatorname{Tor}_1^R(R/I, R/J) \cong (I \cap J)/IJ$.
3. Vì sao $\operatorname{Tor}_i^R(M, N) = 0$ với $i > 0$ khi $M$ phẳng?
:::
