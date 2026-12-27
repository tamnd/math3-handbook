---
title: "Lời giải"
source: content/A15-finite-group-theory/03-schur-zassenhaus-hall/solutions.md
source_hash: "1caa66a3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:schz-opening
1. Ta có $168 = 8 \cdot 3 \cdot 7$. Vậy $d$ là tích của một vài trong các số 8, 3 và 7. Nó là 1, 3, 7, 8, 21, 24, 56 hoặc 168.
2. Các chỉ số là 5 và 3. Theo phần 2 của @lem:schz-coprime-index, $HK = G$, và $H \cap K$ có chỉ số 15, nên cấp của nó là 4.
3. Một phần tử $x \in N$ thỏa mãn $x^{|N|} = 1$. Ngược lại, cho $x^{|N|} = 1$. Khi đó cấp của $\langle x \rangle$ là ước của $|N|$, và phần 3 của @lem:schz-coprime-index cho $x \in N$.
:::

::: answer chk:schz-abelian
1. Trung bình của $0, 0, 3$ trong $\mathbb{Z}/7$ là $3/3 = 1$. Phần bù là nhóm con ổn định của 1. Nó gồm $x$, $2x + 6$ và $4x + 4$.
2. Ở đây $m = 2$, và ánh xạ $n \mapsto n^m$ đưa cả hai phần tử của $N$ đến 0. Vậy nó không phải là một song ánh. Với $T = \{0, 1\}$, ta được $d(1 + T, T) = 2$, và không có $n \in N$ nào sửa được điều này.
3. Một phần bù là một nhóm con cấp 2 khác $N$. Có đúng hai nhóm con như thế. Nhóm $G$ là abel, nên mỗi nhóm con chỉ liên hợp với chính nó. Vậy chúng chia thành hai lớp.
:::

::: answer chk:schz-theorem
1. Ở ba chỗ. Theo @lem:schz-coprime-index, một nhóm con cấp $m$ là một phần bù, nên chỉ cần xét các cấp. Phép quy nạp cần $|N \cap M|$ và $|N/Z|$ nguyên tố cùng nhau với $m$, và điều này đúng vì chúng là ước của $|N|$. Còn @thm:schz-abelian trong Trường hợp 2 cần $|Z|$ nguyên tố cùng nhau với $m$.
2. Một nhóm con cấp 4 là một phần bù của $N$, và tất cả các nhóm con cấp 4 liên hợp với nhau bởi các phần tử của $N$. Vậy số các nhóm con này là ước của 9. Nó là 1, 3 hoặc 9. Cả ba đều xảy ra. Các ví dụ là $\mathbb{Z}/36$, nhóm $S_3 \times \mathbb{Z}/3 \times \mathbb{Z}/2$, và $(\mathbb{Z}/3)^2 \rtimes \mathbb{Z}/4$, trong đó một phần tử sinh của $\mathbb{Z}/4$ tác động bởi $x \mapsto -x$.
3. Vì $G = NH$, mỗi nhóm con liên hợp với $H$ có dạng $nHn^{-1}$ với $n \in N$. Vậy số các nhóm con này là $|N : N_N(H)|$. Với $n \in N_N(H)$ và $h \in H$, hoán tử $[n, h]$ nằm trong $N$ và trong $H$, nên nó là 1. Do đó $N_N(H) = C_N(H)$.
:::

::: answer chk:schz-coprime
1. Theo phần 1 của @thm:schz-coprime-action, có một $p$-nhóm con Sylow $A$-bất biến, và $C_G(A) = 1$ hoán vị bắc cầu tất cả các nhóm con như thế. Vậy chỉ có một.
2. Nhóm $[G, A]$ gồm các bội của $4 - 1 = 3$, nên $[G, A] = \{0, 3, 6, 9, 12\}$. Một phần tử $x$ được giữ cố định nếu $3x = 0$, nên $C_G(A) = \{0, 5, 10\}$. Nhóm $G$ là tích của hai nhóm con này.
3. Giả thiết nói rằng $A$ giữ cố định mọi phần tử của $[G, A]$. Nó luôn giữ cố định mọi phần tử của $G/[G, A]$. Vậy @cor:schz-trivial-series áp dụng được cho $1 \le [G, A] \le G$.
:::

::: answer chk:schz-hall
1. Các số là 1, 1 và 4. Nhóm con Hall ứng với $\{2, 3\}$ là $A_4$. Với $\{2, 5\}$, đó là $V_4 \times \mathbb{Z}/5$. Với $\{3, 5\}$, đó là bốn tích của một 3-nhóm con Sylow của $A_4$ với $\mathbb{Z}/5$.
2. Nhóm $H$ là một $\pi$-nhóm con Hall chuẩn tắc của $N_G(H)$. Theo phần 3 của @lem:schz-coprime-index, nó chứa mọi nhóm con của $N_G(H)$ có cấp $|H|$. Nếu $g$ chuẩn hóa $N_G(H)$, thì $gHg^{-1}$ là một nhóm con như thế, nên $gHg^{-1} = H$ và $g \in N_G(H)$.
3. Một $\{2, 3\}$-nhóm con $L$ lớn hơn có cấp là ước của 12, nên $|L| = 12$ và $U$ có chỉ số 2 trong $L$. Vậy $U$ chuẩn tắc trong $L$, và nhóm con cấp 3 duy nhất $\langle (1\ 2\ 3) \rangle$ của nó cũng chuẩn tắc trong $L$. Nhưng $A_5$ có đúng mười nhóm con cấp 3, và chúng liên hợp với nhau. Vậy chuẩn hóa tử của một nhóm con trong số chúng có cấp 6.
:::

::: answer chk:schz-converse
1. Chứng minh lấy ba phần bù có chỉ số đôi một nguyên tố cùng nhau để dùng @lem:schz-three-subgroups. Với $k = 2$ thì chỉ có hai. Nhóm $A_5$ với $A_4$ và $D_5$ cho thấy hai là không đủ.
2. Các chỉ số là 25, 9 và 4. Vậy nhóm có một 5-phần bù, một 3-phần bù và một 2-phần bù. Theo @thm:schz-converse, nó giải được.
3. Nhóm con ổn định $S_4$ của một điểm có chỉ số 5, nên nó là một 5-phần bù. Nhóm $S_5$ không giải được, nên phải thiếu một phần bù nào đó. Một 2-phần bù sẽ có cấp 15, và theo @ex:schz-no-fifteen thì không có nhóm con nào như thế, vì một nhóm con cấp lẻ của $S_5$ nằm trong $A_5$. Một 3-phần bù sẽ có cấp 40. Giao của nó với $A_5$ sẽ là một nhóm con cấp 20 hoặc 40, và $A_5$ không có nhóm con nào có một trong hai cấp ấy. Vậy các số nguyên tố là 2 và 3.
:::

::: answer chk:schz-systems
1. Các 2-phần bù là bốn 3-nhóm con Sylow, và các 3-phần bù là ba 2-nhóm con Sylow. Vậy có $4 \cdot 3 = 12$ hệ. Với hai nhóm con $P_2$ và $P_3$ bất kỳ như thế, ta có $P_2P_3 = P_3P_2$, vì $|P_2P_3| = 24$.
2. Đó là mười lăm 2-nhóm con Sylow. Với $P = \langle t \rangle \times \langle s \rangle$, chuẩn hóa tử là tích của chuẩn hóa tử của $\langle t \rangle$ trong $S_3$ và chuẩn hóa tử của $\langle s \rangle$ trong $D_5$, nên nó là $P$. Theo @thm:schz-carter, không có nhóm con Carter nào khác.
3. Cho $g \in N_G(H)$. Khi đó $C$ và $gCg^{-1}$ nằm trong $H$, và cả hai là các nhóm con Carter của $H$. Vậy có $h \in H$ với $gCg^{-1} = hCh^{-1}$. Do đó $h^{-1}g \in N_G(C) = C \le H$, và $g \in H$.
:::

::: answer chk:schz-supersolvable
1. Một dãy chính là $1 < Z < Q_8 < \mathrm{SL}_2(3)$ với $Z = \{1, -1\}$. Một phần tử cấp 3 hoán vị vòng quanh ba nhóm con cấp 4 của $Q_8$, nên không có nhóm con chuẩn tắc nào nằm giữa $Z$ và $Q_8$. Nhân tử $Q_8/Z$ có cấp 4, nên nhóm này không siêu giải được.
2. $q$-nhóm con Sylow là chuẩn tắc, vì số các $q$-nhóm con Sylow là ước của $p < q$ và đồng dư với 1 modulo $q$. Dãy $1 < \mathbb{Z}/q < G$ có các nhân tử cyclic.
3. Theo @thm:schz-huppert, mỗi nhóm con tối đại có chỉ số nguyên tố. Theo Bước 1 trong chứng minh của định lý này, $p$-nhóm con Sylow $P$ chuẩn tắc trong $G$. Cho $N \le P$ là một nhóm con chuẩn tắc tối tiểu của $G$. Cấp của nó là một số nguyên tố theo @prop:schz-chief-prime, nên cấp ấy là $p$.
:::

::: answer chk:schz-computing
1. Thương là $\langle x \mid x^2 \rangle$. Trong $\mathbb{Z}/4$, lấy $g = 1$. Khi đó $g + g = 2$ là vectơ 1, và phương trình là $2v + 1 = 0$ trong $\mathbb{F}_2$, không có nghiệm. Trong $\mathbb{Z}/2 \times \mathbb{Z}/2$, lấy $g = (0, 1)$. Phương trình là $2v = 0$, và cả hai $v$ đều là nghiệm.
2. Theo @eq:schz-linear-rules, $(v_1g_1)^2 = v_1 + g_1 \cdot v_1$, vì $g_1^2 = 1$. Biểu thức này bằng 0 khi và chỉ khi $g_1$ giữ cố định $v_1$. Vậy $v_1$ là 1 hoặc $(1\ 2)(3\ 4)$.
3. Một dãy chính có một nhân tử cấp 3, một nhân tử cấp 5 và hai nhân tử cấp 2. Chỉ với nhân tử cấp 3 thì số nguyên tố mới không thuộc $\pi$. Trong bước đó, cấp của $K$ giảm từ 60 xuống 20.
:::

## Bài tập

::: solution exr:schz-dihedral-hall
Cấp 30 là tích của ba số nguyên tố khác nhau. Vậy mỗi ước $d$ nguyên tố cùng nhau với $30/d$, và mọi nhóm con đều là một nhóm con Hall. Nhóm này giải được, nên với mỗi $\pi$ các $\pi$-nhóm con Hall tạo thành một lớp liên hợp. Cho $r$ là một phép quay cấp 15 và $s$ là một phép phản xạ. Khi không có số nguyên tố 2, các nhóm con Hall là các nhóm con $\langle r^{15/e} \rangle$ cấp $e \in \{1, 3, 5, 15\}$, mỗi cấp một nhóm con. Khi có số nguyên tố 2, chúng là các nhóm $\langle r^{15/e}, r^is \rangle$ cấp $2e$. Nhóm này chứa $e$ phép phản xạ $r^js$ với $j \equiv i$ modulo $15/e$. Vậy có $15/e$ nhóm như thế:

| $\pi$ | $\varnothing$ | 3 | 5 | 3, 5 | 2 | 2, 3 | 2, 5 | 2, 3, 5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cấp | 1 | 3 | 5 | 15 | 2 | 6 | 10 | 30 |
| số nhóm con | 1 | 1 | 1 | 1 | 15 | 5 | 3 | 1 |

Tổng cộng có 28 nhóm con.
:::

::: solution exr:schz-order-fifteen
Số 5-nhóm con Sylow là ước của 3 và đồng dư với 1 modulo 5, nên nó là 1. Số 3-nhóm con Sylow là ước của 5 và đồng dư với 1 modulo 3, nên nó cũng là 1. Hai nhóm con chuẩn tắc cấp 3 và cấp 5 có giao là 1, nên mọi phần tử của nhóm này giao hoán với mọi phần tử của nhóm kia. Tích của một phần tử cấp 3 và một phần tử cấp 5 có cấp 15.

Cấp của một hoán vị là bội chung nhỏ nhất của các độ dài của các chu trình của nó. Để có cấp 15, phải có một chu trình độ dài 15, hoặc có các chu trình với độ dài là bội của 3 và bội của 5. Trong trường hợp thứ hai có ít nhất $3 + 5 = 8$ điểm. Vậy $S_7$ và nhóm con $A_5$ của nó không có nhóm con nào cấp 15, còn $S_8$ thì có. Số $n$ nhỏ nhất là 8.
:::

::: solution exr:schz-dihedral-complement
Cho $r$ sinh ra các phép quay và cho $s$ là một phép phản xạ. Một phần bù có cấp 2 và không chứa phép quay nào khác 1. Vậy các phần bù là $n$ nhóm $\langle r^is \rangle$. Vì $srs^{-1} = r^{-1}$, ta có $r^k(r^is)r^{-k} = r^{i + 2k}s$. Với $n$ lẻ, số 2 khả nghịch modulo $n$, nên $k = (j - i)/2$ đưa $\langle r^is \rangle$ đến $\langle r^js \rangle$. Với $n$ chẵn, cùng công thức ấy cho thấy $i$ chẵn thì vẫn chẵn, $i$ lẻ thì vẫn lẻ. Phép liên hợp bởi $s$ cho $r^{-i}s$, với cùng tính chẵn lẻ. Vậy có hai lớp, mỗi lớp gồm $n/2$ phần bù. Trong trường hợp đó, $n$ không nguyên tố cùng nhau với chỉ số 2.
:::

::: solution exr:schz-chief-factors
Các nhóm con chuẩn tắc của $S_4$ là $1$, $V_4$, $A_4$ và $S_4$. Chúng tạo thành một chuỗi, nên có đúng một dãy chính, với các nhân tử $V_4$, $\mathbb{Z}/3$ và $\mathbb{Z}/2$. Trong một dãy hợp thành, thành viên có chỉ số 2 là $A_4$. Trong $A_4$, nhóm con chuẩn tắc duy nhất có chỉ số nguyên tố là $V_4$. Tiếp theo là một trong ba nhóm con cấp 2 của $V_4$. Vậy có đúng ba dãy hợp thành.

Cho $r$ là một phép quay cấp 6 trong $D_6$. Một nhóm con chuẩn tắc chứa một phép phản xạ thì chứa lớp liên hợp gồm ba phép phản xạ của nó, và do đó chứa $r^2$. Điều này cho $\langle r^2, s \rangle$, $\langle r^2, rs \rangle$ và $D_6$. Các nhóm con chuẩn tắc còn lại là $1$, $\langle r^3 \rangle$, $\langle r^2 \rangle$ và $\langle r \rangle$. Vậy các nhóm con chuẩn tắc tối tiểu là $\langle r^3 \rangle$ cấp 2 và $\langle r^2 \rangle$ cấp 3. Phía trên $\langle r^3 \rangle$ chỉ có $\langle r \rangle$. Phía trên $\langle r^2 \rangle$ có ba nhóm con chuẩn tắc cấp 6. Vậy $D_6$ có đúng bốn dãy chính. Các nhân tử của chúng có cấp 2, 3, 2 với dãy thứ nhất và 3, 2, 2 với ba dãy còn lại.
:::

::: solution exr:schz-normal-hall
Cho $\alpha$ là một tự đẳng cấu của $G$. Nhóm $\alpha(H)$ có cấp $|H|$. Theo phần 3 của @lem:schz-coprime-index, nó nằm trong $H$, nên $\alpha(H) = H$. Bây giờ cho $H$ là một nhóm con Hall chuẩn tắc của $N \trianglelefteq G$. Phép liên hợp bởi $g \in G$ là một tự đẳng cấu của $N$. Vậy nó biến nhóm con đặc trưng $H$ thành chính $H$.
:::

::: solution exr:schz-hall-normal
1. Theo @thm:schz-hall, $G$ có một $\pi$-nhóm con Hall $H$, và theo @lem:schz-hall-quotient, $HN/N$ là một $\pi$-nhóm con Hall của $G/N$. Các $\pi$-nhóm con Hall khác của $G/N$ liên hợp với nó, nên chúng là các nhóm $gHg^{-1}N/N$. Cho $L$ là một $\pi$-nhóm con Hall của $N$. Theo @thm:schz-hall, $L$ nằm trong một $\pi$-nhóm con Hall $H$ của $G$. Vậy $L \le H \cap N$, và cả hai nhóm là các $\pi$-nhóm con Hall của $N$ có cùng cấp. Do đó $L = H \cap N$.
2. Theo phần 1, các ánh xạ $H \mapsto HN/N$ và $H \mapsto H \cap N$ từ các $\pi$-nhóm con Hall của $G$ đến các $\pi$-nhóm con Hall của $G/N$ và của $N$ là toàn ánh. Chúng tương thích với phép liên hợp bởi $G$, và $G$ bắc cầu trên tập thứ nhất. Vậy tất cả các thớ của một ánh xạ như thế có cùng cỡ, và số ảnh là ước của $\nu(G)$.
3. Cho $H = \langle (1\ 2) \rangle$ và $U = \langle (1\ 3) \rangle$. Khi đó $H$ là một 2-nhóm con Hall của $S_3$, và $H \cap U = 1$ không phải là một 2-nhóm con Hall của $U$.
:::

::: solution exr:schz-s5-hall
Ta có $120 = 8 \cdot 3 \cdot 5$. Nhóm con ổn định $S_4$ của một điểm có cấp 24 và chỉ số 5, nên nó là một nhóm con Hall ứng với $\{2, 3\}$. Một nhóm con Hall $H$ ứng với $\{2, 5\}$ sẽ có cấp 40 và chỉ số 3. Tác động lên ba lớp kề của nó là một đồng cấu $S_5 \to S_3$, và cấp của ảnh là một bội của 3 và nhiều nhất là 6. Vậy hạt nhân là một nhóm con chuẩn tắc có chỉ số từ 3 đến 6. Nhưng các nhóm con chuẩn tắc của $S_5$ là $1$, $A_5$ và $S_5$, với các chỉ số 120, 2 và 1. Một nhóm con Hall ứng với $\{3, 5\}$ sẽ có cấp 15. Theo @exr:schz-order-fifteen, nó không tồn tại.
:::

::: solution exr:schz-minimal-normal-solvable
Nhóm con $N$ của nhóm giải được $G$ là giải được, nên nhóm con hoán tử $N'$ của nó khác $N$. Nhóm $N'$ đặc trưng trong $N$, nên nó chuẩn tắc trong $G$. Vì $N$ là tối tiểu, $N' = 1$, và $N$ là abel. Cho $p$ là một ước nguyên tố của $|N|$. Các phần tử $x \in N$ với $x^p = 1$ tạo thành một nhóm con của nhóm abel $N$. Nhóm con này đặc trưng trong $N$ và khác 1, theo định lý Cauchy. Vậy nó là $N$. Do đó $N$ là abel và $x^p = 1$ với mọi $x \in N$.
:::

::: solution exr:schz-sylow-tower
Ta quy nạp theo $k$. Theo Bước 1 của chứng minh, $p_1$-nhóm con Sylow $T_1$ chuẩn tắc trong $G$. Các nhóm con tối đại của $G/T_1$ có dạng $M/T_1$ với $M$ là một nhóm con tối đại của $G$, nên chúng có chỉ số nguyên tố. Các ước nguyên tố của $|G/T_1|$ là $p_2, \dots, p_k$. Vậy theo giả thiết quy nạp, $G/T_1$ có một dãy như thế, và các nghịch ảnh của nó trong $G$ nối tiếp dãy $1 < T_1$.

Cho $G$ siêu giải được. Theo @thm:schz-huppert, các nhóm con tối đại của nó có chỉ số nguyên tố. Nếu $|G|$ lẻ, thì mọi phần tử có cấp lẻ. Nếu không, thì $p_k = 2$, và $T_{k-1}$ có cấp lẻ, và $G/T_{k-1}$ là một 2-nhóm. Một phần tử cấp lẻ có ảnh tầm thường trong thương này, nên nó nằm trong $T_{k-1}$. Vậy $T_{k-1}$ là tập các phần tử cấp lẻ.

Với câu hỏi cuối cùng, cho một phần tử sinh $g$ của $\mathbb{Z}/3$ tác động lên $V = (\mathbb{Z}/5)^2$ bằng ma trận $\begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}$, ma trận này thỏa mãn $g^2 + g + 1 = 0$ và $g^3 = 1$. Đa thức $X^2 + X + 1$ không có nghiệm trong $\mathbb{F}_5$: các giá trị của nó tại 0, 1, 2, 3, 4 là 1, 3, 2, 3, 1. Vậy không có đường thẳng bất biến nào, và $V$ là một nhóm con chuẩn tắc tối tiểu của $V \rtimes \mathbb{Z}/3$. Nhóm này có cấp 75 và có dãy $1 < V < G$. Nhưng nó có một nhân tử chính cấp 25, nên nó không siêu giải được.
:::

::: solution exr:schz-transitive-automorphisms
Mọi phần tử khác 1 có cùng một cấp $n$. Nếu $p$ là một ước nguyên tố của $n$, thì $x^{n/p}$ có cấp $p$, nên $n = p$. Theo định lý Cauchy, không có số nguyên tố nào khác là ước của $|G|$, và $G$ là một $p$-nhóm. Tâm của nó đặc trưng và chứa một phần tử khác 1. Các tự đẳng cấu đưa phần tử này đến mọi phần tử khác 1 còn lại, nên $Z(G) = G$. Do đó $G$ là abel, và $x^p = 1$ với mọi $x$.

Ngược lại, một $p$-nhóm abel sơ cấp là một không gian vectơ trên $\mathbb{F}_p$. Mỗi vectơ trong hai vectơ $x, y$ khác 0 có thể mở rộng thành một cơ sở. Ánh xạ tuyến tính biến cơ sở thứ nhất thành cơ sở thứ hai là một tự đẳng cấu với $x \mapsto y$.
:::

::: solution exr:schz-commutator-group
1. Với $x, g \in G$ và $a \in A$, quy tắc của @lem:pgrp-commutator-rules trong $G \rtimes A$ là $[xg, a] = x[g, a]x^{-1}\,[x, a]$. Vậy $x[g, a]x^{-1} = [xg, a]\,[x, a]^{-1} \in [G, A]$, và $[G, A]$ chuẩn tắc. Với $b \in A$, ta có $b([g, a]) = [b(g), bab^{-1}]$, nên nó là $A$-bất biến. Theo $[g, a] = g\,a(g)^{-1}$, nhóm $A$ giữ cố định mọi phần tử của $G/N$ khi và chỉ khi tất cả các $[g, a]$ nằm trong $N$, nghĩa là khi và chỉ khi $[G, A] \le N$.
2. Ở đây $a(g) = aga^{-1}$, và $g\,a(g)^{-1} = gag^{-1}a^{-1}$ là hoán tử thông thường. Vậy $[G, A] = G'$.
3. Cho $A = \mathbb{Z}/2$ tác động lên $\mathbb{Z}/4$ bởi $x \mapsto -x$. Khi đó $[G, A]$ gồm các phần tử $x - (-x) = 2x$, nên nó là $\{0, 2\}$. Nhóm $A$ giữ cố định cả hai phần tử, nên $[[G, A], A] = 1$.
:::

::: solution exr:schz-self-centralizing
Cho $g \in G$ và $x \in N$. Cả $x$ và $gxg^{-1}$ nằm trong $N$, nên $\alpha$ giữ cố định chúng. Do đó $\alpha(g)\,x\,\alpha(g)^{-1} = \alpha(gxg^{-1}) = gxg^{-1}$. Vậy $g^{-1}\alpha(g)$ giao hoán với $x$ với mọi $x \in N$, và nó nằm trong $C_G(N) \le N$. Điều này nói rằng $\alpha(g) \in gN$, nên $\alpha$ giữ cố định mọi phần tử của $G/N$. Nó cũng giữ cố định mọi phần tử của $N$. Nhóm $\langle \alpha \rangle$ tác động lên $G$ bằng một tác động nguyên tố cùng nhau, và @cor:schz-trivial-series với $1 \le N \le G$ cho $\alpha = 1$.

Trong $D_4$, cho $N = \langle r \rangle$ là nhóm các phép quay. Khi đó $C_G(N) = N$. Phép liên hợp bởi $r$ giữ cố định mọi phần tử của $N$, và nó đưa $s$ đến $rsr^{-1} = r^2s$. Vậy nó không tầm thường. Cấp của nó là 2, không nguyên tố cùng nhau với 8.
:::

::: solution exr:schz-supersolvable-closure
Cho $1 = G_0 \le \dots \le G_n = G$ là một dãy các nhóm con chuẩn tắc của $G$ với các nhân tử cyclic.

*Nhóm con.* Với $H \le G$, các nhóm $H \cap G_i$ chuẩn tắc trong $H$. Thương $(H \cap G_i)/(H \cap G_{i-1})$ đẳng cấu với một nhóm con của $G_i/G_{i-1}$, nên nó là cyclic.

*Thương.* Với $N \trianglelefteq G$, các nhóm $G_iN/N$ chuẩn tắc trong $G/N$. Thương $G_iN/G_{i-1}N$ là một ảnh của $G_i/G_{i-1}$, nên nó là cyclic.

*Tích.* Cho $H_0 \le \dots \le H_m = H$ là một dãy như thế của $H$. Khi đó các nhóm $G_i \times 1$, tiếp theo là các nhóm $G \times H_j$, tạo thành một dãy như thế của $G \times H$.

*Mở rộng.* Cho $N$ cyclic và chuẩn tắc, và cho $G/N$ siêu giải được. Khi đó các nghịch ảnh trong $G$ của một dãy của $G/N$, cùng với 1, tạo thành một dãy của $G$ với các nhân tử cyclic.

Nếu $N$ chỉ siêu giải được, thì phát biểu này sai. Nhóm $A_4$ có nhóm con chuẩn tắc $V_4$ với $A_4/V_4 \cong \mathbb{Z}/3$. Cả hai là abel, nhưng $A_4$ không siêu giải được.
:::

::: solution exr:schz-hall-number
Ta quy nạp theo $|G|$. Cho $\nu(G)$ là số các $\pi$-nhóm con Hall. Cho $M$ là một nhóm con chuẩn tắc tối tiểu của $G$. Nó là một $r$-nhóm abel sơ cấp với một số nguyên tố $r$. Như trong @exr:schz-hall-normal, ánh xạ $H \mapsto HM/M$ là toàn ánh lên tập các $\pi$-nhóm con Hall của $G/M$, và mọi thớ của nó có cùng cỡ $f$. Vậy $\nu(G) = f\,\nu(G/M)$. Phát biểu đúng cho $\nu(G/M)$ theo giả thiết quy nạp, và còn phải xét $f$. Thớ của $HM/M$ gồm các $\pi$-nhóm con Hall của $HM$.

Nếu $r \in \pi$, thì $HM = H$ và $f = 1$. Cho $r \notin \pi$. Khi đó thớ gồm các phần bù của $M$ trong $HM$. Chúng liên hợp với nhau bởi các phần tử của $M$, và theo câu hỏi 3 của @chk:schz-theorem, $f = |M : C_M(H)|$. Nhóm $H$ tác động lên $M$ bằng một tác động nguyên tố cùng nhau. Theo @cor:schz-abelian-split, $M = [M, H] \times C_M(H)$, nên $f = |[M, H]|$.

Theo định lý Maschke, @thm:msk-maschke, $\mathbb{F}_r[H]$-môđun $[M, H]$ là một tổng trực tiếp của các môđun bất khả quy $W$. Trên mỗi môđun ấy, có một phần tử của $H$ không tác động như phép đồng nhất, vì $C_M(H)$ chỉ giao với $[M, H]$ tại 1. Ta chứng minh rằng $|W|$ đồng dư với 1 modulo một số nguyên tố trong $\pi$. Nhóm $\bar{H} = H/C_H(W)$ giải được và khác 1. Vậy nó có một nhóm con chuẩn tắc tối tiểu $Q$, và $Q$ là một $p$-nhóm với $p \in \pi$. Không gian $C_W(Q)$ được $\bar{H}$ biến thành chính nó, vì $Q$ chuẩn tắc. Nó không phải là $W$, vì $Q \ne 1$ tác động trung thành. Vậy nó là 0. Theo @prop:act-fixed-points-mod-p, $|W| \equiv |C_W(Q)| = 1$ modulo $p$. Số $f$ là tích của các số $|W|$, và mỗi số này là một lũy thừa của một số nguyên tố.
:::

::: solution exr:schz-order-sixty
Cho $P$ là 5-nhóm con Sylow chuẩn tắc. Nhóm $\bar{G} = G/P$ có cấp 12. Số 3-nhóm con Sylow của nó là 1 hoặc 4. Nếu số này là 4, thì $\bar{G}$ có $4 \cdot 2 = 8$ phần tử cấp 3. Bốn phần tử còn lại phải tạo thành 2-nhóm con Sylow duy nhất. Vậy $\bar{G}$ có một nhóm con Sylow chuẩn tắc $S$. Cả $S$ và $\bar{G}/S$ có cấp là lũy thừa của một số nguyên tố, nên chúng giải được. Theo @thm:solv-closure, $\bar{G}$ giải được, và khi đó $G$ cũng giải được, vì $P$ là cyclic.

Một nhóm con cấp 15 chứa nhóm con chuẩn tắc $P$, theo @lem:schz-hall-quotient với $\pi = \{3, 5\}$. Vậy các nhóm con này ứng với các nhóm con cấp 3 của $\bar{G}$, và có 1 hoặc 4 nhóm con như thế. Cả hai đều xảy ra: 1 với $S_3 \times D_5$ và 4 với $A_4 \times \mathbb{Z}/5$.
:::

::: solution exr:schz-permuting
Cho $I$ là một tập các chỉ số dưới. Ta chứng minh bằng quy nạp theo $|I|$ rằng tích $P_I$ của các $P_i$ với $i \in I$ là một nhóm con có cấp là tích của các $|P_i|$. Với $|I| = 1$, điều này hiển nhiên. Cho $I = J \cup \{j\}$. Với mỗi nhân tử $P_i$ của $P_J$, ta có $P_iP_j = P_jP_i$, nên $P_JP_j = P_jP_J$. Do đó $P_JP_j$ là một nhóm con. Theo @lem:schz-coprime-index, cấp của nó là $|P_J|\,|P_j|$. Bây giờ lấy $I$ là tập tất cả các chỉ số dưới trừ $i$. Khi đó $P_I$ có cấp $|G|/|P_i|$. Vậy $G$ có một phần bù với mỗi số nguyên tố, và nó giải được theo @thm:schz-converse.

Trong $A_5$, hai nhóm con như thế có tích cấp 12, 15 hoặc 20. Các cấp 15 và 20 không xảy ra. Với các số nguyên tố 2 và 3, nhóm con $A_4$ là tích của $V_4$ với bất kỳ nhóm con cấp 3 nào của nó. Vậy cặp duy nhất là 2 và 3.
:::

::: solution exr:schz-nilpotent-numbers
1. Cho số nguyên tố $q$ là ước của $n$ và của $p^k - 1$, trong đó $p^k > 1$ là ước của $n$. Khi đó $q \ne p$, và $p^kq$ là ước của $n$. Cấp của $\mathrm{GL}_k(p)$ là $\prod_{i=0}^{k-1}(p^k - p^i)$, và nhân tử với $i = 0$ là $p^k - 1$. Theo định lý Cauchy, $\mathrm{GL}_k(p)$ chứa một phần tử cấp $q$. Vậy $\mathbb{Z}/q$ tác động lên $(\mathbb{Z}/p)^k$ một cách không tầm thường. Nhóm $\bigl((\mathbb{Z}/p)^k \rtimes \mathbb{Z}/q\bigr) \times \mathbb{Z}/m$ với $m = n/(p^kq)$ có cấp $n$. Nó có hai phần tử với các cấp nguyên tố cùng nhau $p$ và $q$ mà không giao hoán. Vậy nó không lũy linh, theo @cor:solv-coprime-commute, và $n$ không phải là một số lũy linh.
2. Có 386 số lũy linh nhỏ hơn 1000, nếu ta tính cả số 1. Số 1 và các lũy thừa của số nguyên tố chiếm 194 số trong đó, nên 192 số không thuộc hai loại ấy. Chúng bắt đầu với 15, 33, 35, 45, 51, 65, 69, 77. Một số lũy linh chẵn không có ước nguyên tố lẻ $p$ nào, vì 2 là ước của $p - 1$. Vậy các số chẵn là các lũy thừa của 2. Các số này khớp với danh sách trong [@oeisa056867].
3. Một nhóm lũy linh là tích của các nhóm con Sylow của nó. Nếu $n$ là một số lũy linh và không là bội của $p^3$ với bất kỳ số nguyên tố $p$ nào, thì các nhóm con Sylow này có cấp $p$ hoặc $p^2$. Vậy chúng là abel, và mọi nhóm cấp $n$ đều abel. Nếu $p^3$ là ước của $n$, thì có một nhóm không abel cấp $p^3$, và tích của nó với một nhóm cyclic có cấp $n$. Vậy ta cần các số lũy linh không có ước là lũy thừa bậc ba của một số nguyên tố. Có 365 số như thế nhỏ hơn 1000. Số lũy linh nhỏ nhất không phải là lũy thừa của số nguyên tố và không thuộc loại này là $135 = 27 \cdot 5$.

Chương trình dùng phép kiểm tra sau cho một số. Lời gọi `Primes(n)` cho danh sách `ps` các ước nguyên tố của $n$.

```go file=examples/A15/hall/hall.go region=nilpotent
for _, p := range ps {
    for q := p; n%q == 0; q *= p {
        for _, r := range ps {
            if (q-1)%r == 0 {
                return false
            }
        }
    }
}
return true
```
:::

::: solution exr:schz-lean-complement
Cấp 4 nguyên tố cùng nhau với chỉ số 3. Vậy định lý trong Mathlib cho một phần bù $H$. Cấp của $G$ là $4\,|H|$ và cũng là $4 \cdot 3$, do đó $|H| = 3$.

```lean
import Mathlib

theorem exists_subgroup_of_card_three {G : Type*} [Group G]
    (N : Subgroup G) [N.Normal] (h4 : Nat.card N = 4) (h3 : N.index = 3) :
    ∃ H : Subgroup G, Nat.card H = 3 ∧ N ⊓ H = ⊥ ∧ N ⊔ H = ⊤ := by
  have hc : Nat.Coprime (Nat.card N) N.index := by
    rw [h4, h3]
    norm_num
  -- the Schur-Zassenhaus theorem gives a complement H of N
  obtain ⟨H, hH⟩ := Subgroup.exists_right_complement'_of_coprime hc
  refine ⟨H, ?_, hH.disjoint.eq_bot, hH.sup_eq_top⟩
  -- both |N| |H| and |N| |G : N| are the order of G
  have h1 := hH.card_mul_card
  have h2 := N.card_mul_index
  rw [h4] at h1 h2
  rw [h3] at h2
  omega
```
:::
