---
title: Lời giải
source: content/A3-groups/05-sylow/solutions.md
source_hash: "371df53d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:syl-question
1. $40 = 8 \cdot 5$, nên một 2-nhóm con Sylow có cấp 8 và một 5-nhóm con Sylow có cấp 5.
2. Trong $\mathbb{Z}/12$ đó là $\{0, 4, 8\}$, có cấp 3. Trong $\mathbb{Z}/9$ đó là toàn bộ nhóm, vì $9 = 3^2$.
3. $n_2 = 5$, mỗi phép phản xạ cho một nhóm con $\{e, sr^i\}$, và $n_5 = 1$, nhóm con gồm các phép quay.
4. Với cấp 12, $n_3$ chia hết 4 và đồng dư với 1 modulo 3, nên $n_3 \in \{1, 4\}$. Với cấp 15, $n_3$ chia hết 5 và đồng dư với 1 modulo 3, nên $n_3 = 1$.
:::

::: answer chk:syl-existence
1. $20 = 4 \cdot 5$, nên $\binom{20}{4} \equiv 5 \equiv 1 \pmod 2$. Và $10 = 5 \cdot 2$, nên $\binom{10}{5} \equiv 2 \pmod 5$. Thật vậy, $\binom{20}{4} = 4845$ và $\binom{10}{5} = 252$.
2. $X$ có $\binom{6}{3} = 20$ phần tử, và $20 \equiv 2 \pmod 3$. Nhóm con ổn định của $A_3$ là $A_3$, vì $gA_3 = A_3$ khi và chỉ khi $g \in A_3$.
3. Nó là nhóm con ổn định của điểm $A$ của $X$ đối với tác động của $G$ lên $X$, và các nhóm con ổn định là nhóm con theo @prop:act-stabilizer-subgroup.
:::

::: answer chk:syl-conjugacy
1. Một liên hợp của một nhóm con cấp 7 là một nhóm con cấp 7, nên nhóm con này bằng mọi liên hợp của nó. Đây cũng là @cor:syl-normal-iff-unique, vì 7 là lũy thừa lớn nhất của 7 chia hết 21.
2. $48 = 16 \cdot 3$. Vậy $n_2$ chia hết 3 và là số lẻ: $n_2 \in \{1, 3\}$. Và $n_3$ chia hết 16 và đồng dư với 1 modulo 3: $n_3 \in \{1, 4, 16\}$.
3. $n_3 = [G : N_G(P)]$, nên $|N_G(P)| = 24/4 = 6$.
4. Giao của chúng là một nhóm con của mỗi nhóm, nên cấp của nó chia hết 5. Cấp đó không phải là 5, vì các nhóm con là phân biệt. Vậy cấp đó bằng 1.
:::

::: answer chk:syl-matrix
1. $(49 - 1)(49 - 7) = 48 \cdot 42 = 2016 = 7 \cdot 288$. Các 7-nhóm con Sylow có cấp 7, và $U_2(\mathbb{F}_7)$ là một trong số chúng.
2. Ánh xạ $b \mapsto \begin{bmatrix} 1 & b \\ 0 & 1 \end{bmatrix}$ là một song ánh từ $\mathbb{Z}/p$ vào $U_2(\mathbb{F}_p)$, và tích của các ma trận ứng với $b$ và $b'$ là ma trận ứng với $b + b'$. Vậy nó là một đẳng cấu.
3. $2^{4 \cdot 3/2} = 2^6 = 64$. Thật vậy, $|\mathrm{GL}_4(\mathbb{F}_2)| = 15 \cdot 14 \cdot 12 \cdot 8 = 20160 = 64 \cdot 315$.
:::

::: answer chk:syl-not-simple
1. $77 = 7 \cdot 11$ và $7 \nmid 10$, nên @prop:syl-order-pq-cyclic áp dụng được.
2. Không. Nhóm con cấp 7 là chuẩn tắc theo @cor:syl-normal-iff-unique, và nó không phải $\{e\}$ cũng không phải toàn bộ nhóm.
3. Cấp của một phần tử là một số duy nhất. Một phần tử cấp 3 nằm trong một nhóm con cấp 3, và một phần tử cấp 5 nằm trong một nhóm con cấp 5.
4. 105, 108, 112, 120, 132, 144 và 150.
:::

::: answer chk:syl-frattini
1. Lấy $x = (1\ 2)$, phần tử này giữ cố định 4. Khi đó $h = (1\ 4)(1\ 2) = (1\ 2\ 4)$ là hoán vị chẵn, và $(1\ 2\ 4)(1\ 2) = (1\ 4)$.
2. $P$ là $p$-nhóm con Sylow duy nhất của $H$, theo @cor:syl-normal-iff-unique. Với $g \in G$, liên hợp $gPg^{-1}$ nằm trong $H$, vì $H$ chuẩn tắc, và nó là một $p$-nhóm con Sylow của $H$. Vậy $gPg^{-1} = P$.
3. Nó nói rằng $G = G \, N_G(P)$, điều này đúng với mọi nhóm con. Lập luận chỉ có nội dung khi $H$ nhỏ hơn $G$.
:::

## Bài tập

::: solution exr:syl-small-groups
1. Như trong @ex:syl-examples: $n_2 = 3$ với các nhóm con $\{e, (1\ 2)\}$, $\{e, (1\ 3)\}$, $\{e, (2\ 3)\}$, và $n_3 = 1$ với $A_3$. Ở đây 3 chia hết 3 và là số lẻ, còn 1 chia hết 2.
2. $|D_5| = 10$. Các 2-nhóm con Sylow là $\{e, sr^i\}$ với $i = 0, \dots, 4$, nên $n_2 = 5$, số này chia hết 5 và là số lẻ. 5-nhóm con Sylow là $\langle r \rangle$, nên $n_5 = 1$.
3. $\mathbb{Z}/12$ là cyclic, nên nó có một nhóm con duy nhất cho mỗi cấp. 2-nhóm con Sylow là $\{0, 3, 6, 9\}$ và 3-nhóm con Sylow là $\{0, 4, 8\}$.
:::

::: solution exr:syl-admissible-orders
1. $20 = 4 \cdot 5$: $n_2 \in \{1, 5\}$ và $n_5 = 1$. 5-nhóm con Sylow là chuẩn tắc.
2. $42 = 2 \cdot 3 \cdot 7$: $n_2 \in \{1, 3, 7, 21\}$, $n_3 \in \{1, 7\}$ và $n_7 = 1$. 7-nhóm con Sylow là chuẩn tắc.
3. $63 = 9 \cdot 7$: $n_3 \in \{1, 7\}$ và $n_7 = 1$. 7-nhóm con Sylow là chuẩn tắc.
4. $100 = 4 \cdot 25$: $n_2 \in \{1, 5, 25\}$ và $n_5 = 1$. 5-nhóm con Sylow là chuẩn tắc.
:::

::: solution exr:syl-gl2-f2
Đặt $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, $B = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}$, $C = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ và $D = \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$. Mỗi ma trận $A$, $B$, $C$ có bình phương bằng $I$, nên các 2-nhóm con Sylow là $\{I, A\}$, $\{I, B\}$ và $\{I, C\}$, và $n_2 = 3$. Ma trận $D$ có $D^2 = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$ và $D^3 = I$, nên 3-nhóm con Sylow là $\{I, D, D^2\}$. Nhóm con $U_2(\mathbb{F}_2)$ là $\{I, A\}$.
:::

::: solution exr:syl-order-45
$45 = 9 \cdot 5$. Số $n_3$ chia hết 5 và đồng dư với 1 modulo 3; vì $5 \equiv 2$, nên $n_3 = 1$. Số $n_5$ chia hết 9 và đồng dư với 1 modulo 5; vì $3 \equiv 3$ và $9 \equiv 4$, nên $n_5 = 1$. Cả hai nhóm con Sylow đều chuẩn tắc theo @cor:syl-normal-iff-unique.
:::

::: solution exr:syl-pq-examples
1. $3 \nmid 4$, $3 \nmid 10$ và $5 \nmid 6$, nên @prop:syl-order-pq-cyclic áp dụng được cho $15$, $33$ và $35$.
2. Với $21 = 3 \cdot 7$, số đếm $n_7 = 1$ vẫn đúng. Nhưng $n_3$ chia hết 7 và $7 \equiv 1 \pmod 3$, nên $n_3 = 7$ được cho phép, và chứng minh không thể kết luận rằng nhóm con cấp 3 là chuẩn tắc.
3. Với một số nguyên tố $q > 3$, điều kiện là $3 \nmid q - 1$, tức là $q \equiv 2 \pmod 3$: $q = 5, 11, 17, 23, \dots$. Với $q = 2$, nhóm $S_3$ cấp 6 không cyclic, và với $q = 3$, nhóm $\mathbb{Z}/3 \times \mathbb{Z}/3$ cấp 9 không cyclic.
:::

::: solution exr:syl-not-simple-orders
1. $20 = 4 \cdot 5$: $n_5$ chia hết 4 và đồng dư với 1 modulo 5, nên $n_5 = 1$, và 5-nhóm con Sylow là chuẩn tắc.
2. $80 = 16 \cdot 5$: $n_5 \in \{1, 16\}$. Nếu $n_5 = 16$, có $16 \cdot 4 = 64$ phần tử cấp 5. Một 2-nhóm con Sylow có 16 phần tử, không phần tử nào có cấp 5, nên nó gồm đúng 16 phần tử còn lại, và $n_2 = 1$. Trong cả hai trường hợp, có một nhóm con Sylow là chuẩn tắc.
3. $105 = 3 \cdot 5 \cdot 7$: $n_5 \in \{1, 21\}$ và $n_7 \in \{1, 15\}$. Nếu cả hai đều lớn hơn 1, có $21 \cdot 4 = 84$ phần tử cấp 5 và $15 \cdot 6 = 90$ phần tử cấp 7, và $84 + 90 > 105$.
:::

::: solution exr:syl-units
$U(13)$ là tập 12 lớp khác không modulo 13. 2-nhóm con Sylow của nó là $\{1, 5, 8, 12\}$: $5^2 = 25 \equiv 12$, $5^3 \equiv 60 \equiv 8$ và $5^4 \equiv 1$, nên nhóm con này cyclic, sinh bởi 5. 3-nhóm con Sylow của nó là $\{1, 3, 9\}$.

$U(28) = \{1, 3, 5, 9, 11, 13, 15, 17, 19, 23, 25, 27\}$. Các phần tử thỏa $x^2 \equiv 1 \pmod{28}$ là $1, 13, 15, 27$: chẳng hạn $13^2 = 169 = 6 \cdot 28 + 1$. Chúng tạo thành 2-nhóm con Sylow, nhóm con này không cyclic vì nó không có phần tử cấp 4. 3-nhóm con Sylow là $\{1, 9, 25\}$, vì $9^2 = 81 \equiv 25$ và $9^3 \equiv 225 \equiv 1$.
:::

::: solution exr:syl-gl2-f3
1. $U_2(\mathbb{F}_3)$ gồm các ma trận $\begin{bmatrix} 1 & b \\ 0 & 1 \end{bmatrix}$ với $b = 0, 1, 2$. Phép liên hợp bởi ma trận hoán đổi $W$, ma trận là nghịch đảo của chính nó, đổi chỗ cả các hàng lẫn các cột, nên liên hợp gồm các ma trận $\begin{bmatrix} 1 & 0 \\ b & 1 \end{bmatrix}$ với $b = 0, 1, 2$.
2. Mỗi 3-nhóm con Sylow trong 4 nhóm con đó có 2 phần tử cấp 3, và hai nhóm con bất kỳ trong số đó chỉ giao nhau tại $I$. Vậy $G$ có 8 phần tử cấp 3.
3. $48 = 16 \cdot 3$, nên $n_2$ chia hết 3 và là số lẻ: $n_2 \in \{1, 3\}$. Giá trị 3 được cho phép.
:::

::: solution exr:syl-dihedral
1. $|D_n| = 2n$ với $n$ lẻ. Mỗi phần tử có cấp là một lũy thừa của $p$ đều là một phép quay, vì các phép phản xạ có cấp 2. Vậy các $p$-nhóm con Sylow nằm trong nhóm cyclic $\langle r \rangle$, nhóm này chỉ có một nhóm con với mỗi cấp. Vậy $n_p = 1$. Lũy thừa lớn nhất của 2 chia hết $2n$ là 2, và mỗi phép phản xạ trong $n$ phép phản xạ cho một nhóm con $\{e, sr^i\}$ cấp 2.
2. $|D_6| = 12 = 4 \cdot 3$. Phép quay $r^3$ giao hoán với mọi phần tử, vì $sr^3 = r^{-3}s = r^3 s$. Vậy $\{e, r^3, sr^i, sr^{i+3}\}$ là một nhóm con cấp 4 với $i = 0, 1, 2$, và đây là ba nhóm con phân biệt. Theo @thm:syl-third, $n_2 \in \{1, 3\}$, nên $n_2 = 3$, và mỗi nhóm con này là chuẩn hóa tử của chính nó, vì $[D_6 : N] = 3$ cho $|N| = 4$.
:::

::: solution exr:syl-compute
1. Gọi `Admissible(n, p)` với mỗi $n$ và mỗi $p$ trong `Primes(n)`. Với $p = 2$, số giá trị nhiều nhất là 12, đạt được tại $n = 630 = 2 \cdot 315$ và $n = 990 = 2 \cdot 495$: các phần lẻ 315 và 495 đều có 12 ước, và tất cả các ước đó đều lẻ, nên tất cả đều được cho phép.
2. `Open(999)` trả về 92 cấp, từ 12 đến 992. Các cấp 60, 168, 360, 504 và 660 nằm trong số đó.
:::

::: solution exr:syl-binomial-proof
1. $\binom{n}{p^k} = \frac{n (n - 1) \cdots (n - p^k + 1)}{p^k (p^k - 1) \cdots 1}$. Thừa số $n / p^k = m$ đến từ các số hạng đầu tiên, và các số hạng còn lại ghép cặp thành $(n - i)/(p^k - i)$ với $1 \leq i < p^k$.
2. Vì $i < p^k$, ta có $v < k$. Viết $n - i = p^v (n/p^v - i/p^v)$. Ở đây $n/p^v$ là bội của $p$, vì $p^k$ chia hết $n$ và $v < k$, còn $i/p^v$ thì không. Vậy $n/p^v - i/p^v$ không phải là bội của $p$. Điều tương tự cũng đúng với $p^k - i$.
3. Đặt $a_i = (n - i)/p^v$ và $b_i = (p^k - i)/p^v$. Cả hai đều đồng dư với $-i/p^v$ modulo $p$, nên $a_i \equiv b_i \not\equiv 0$.
4. Gọi $A$ và $B$ lần lượt là tích của các $a_i$ và tích của các $b_i$. Phần 1 cho $\binom{n}{p^k} B = m A$, và $A \equiv B \not\equiv 0 \pmod p$ theo phần 3 và bổ đề Euclid. Vậy $\binom{n}{p^k} B \equiv m B$, và ta có thể giản ước $B$, vì $p \nmid B$: $\binom{n}{p^k} \equiv m \pmod p$.
:::

::: solution exr:syl-normalizer-overgroup
Đặt $M = N_G(H)$, khi đó $H$ chuẩn tắc trong $M$. $P$ là một $p$-nhóm con Sylow của $H$, vì $P \subseteq N_G(P) \subseteq H$. Theo @prop:syl-frattini áp dụng trong nhóm $M$, $M = H \, N_M(P)$. Nhưng $N_M(P) \subseteq N_G(P) \subseteq H$, nên $M \subseteq H$. Vì $H \subseteq M$, nên $M = H$. Với $H = N_G(P)$, đây chính là @prop:syl-normalizer-self.
:::

::: solution exr:syl-p-subgroup-normalizer
1. Với $q \in Q$ ta có $qP = Pq$, vì $q$ chuẩn hóa $P$. Vậy $QP = PQ$, và khi đó $(QP)(QP) = Q(PQ)P = Q(QP)P = QP$, và $(QP)^{-1} = P^{-1}Q^{-1} = PQ = QP$. Vậy $QP$ là một nhóm con. Theo @prop:cos-product-formula, $|QP| = |Q| \, |P| / |Q \cap P|$, một lũy thừa của $p$.
2. $QP$ là một $p$-nhóm con chứa $P$. Cấp của nó là một lũy thừa của $p$ chia hết $|G|$, nên nó không vượt quá $p^k = |P|$. Do đó $QP = P$, và $Q \subseteq P$.
3. Một điểm bất động $Q$ của tác động của $P$ thỏa mãn $P \subseteq N_G(Q)$. Theo phần 2, với vai trò của $P$ và $Q$ đổi chỗ cho nhau, $P \subseteq Q$. Cả hai đều có cấp $p^k$, nên $P = Q$. Vậy $P$ là điểm bất động duy nhất, và $n_p \equiv 1 \pmod p$ theo @prop:act-fixed-points-mod-p.
:::

::: solution exr:syl-p2q
1. $n_p$ chia hết $q$ và $n_p \equiv 1 \pmod p$. Vì $1 < q < p$, số $q$ không đồng dư với 1 modulo $p$. Vậy $n_p = 1$, và $p$-nhóm con Sylow là chuẩn tắc.
2. $n_q$ chia hết $p^2$, nên $n_q \in \{1, p, p^2\}$. Vì $1 < p < q$, ta có $p \not\equiv 1 \pmod q$. Vậy $n_q > 1$ cho $n_q = p^2$, và $q$ chia hết $p^2 - 1 = (p - 1)(p + 1)$. Vì $0 < p - 1 < q$, bổ đề Euclid cho $q \mid p + 1$. Vì $q > p$, nên $q = p + 1$. Hai số nguyên tố hơn kém nhau 1 là 2 và 3.
3. Khi đó cấp là $2^2 \cdot 3 = 12$, và trường hợp 1 trong chứng minh của @prop:syl-not-simple cho thấy $n_3 = 1$ hoặc $n_2 = 1$.
:::

::: solution exr:syl-a5-counts
1. $n_5 \in \{1, 6\}$, và $n_5 = 1$ sẽ cho một nhóm con chuẩn tắc cấp 5. Vậy $n_5 = 6$, với $6 \cdot 4 = 24$ phần tử cấp 5.
2. $n_3 \in \{1, 4, 10\}$, và $n_3 \neq 1$. Nếu $n_3 = 4$, phép liên hợp trên bốn 3-nhóm con Sylow cho một đồng cấu $G \to S_4$. Hạt nhân của nó chuẩn tắc, khác $G$ vì tác động là bắc cầu, và khác $\{e\}$ vì $60 > 24$. Điều này mâu thuẫn với tính đơn, nên $n_3 = 10$.
3. $n_2 \in \{1, 3, 5, 15\}$. Nếu $n_2 = 3$, tác động cho một đồng cấu $G \to S_3$, với hạt nhân không phải $G$ cũng không phải $\{e\}$, vì $60 > 6$. Trong $A_5$, @ex:syl-counts đã tìm được $n_5 = 6$ và $n_3 = 10$.
:::

::: solution exr:syl-order-132
Giả sử $G$ là nhóm đơn cấp 132. Khi đó $n_{11} \in \{1, 12\}$ cho $n_{11} = 12$, và do đó có $12 \cdot 10 = 120$ phần tử cấp 11. Tiếp theo, $n_3 \in \{1, 4, 22\}$ cho $n_3 \geq 4$, và do đó có ít nhất $8$ phần tử cấp 3. Nếu $n_3 = 22$, có 44 phần tử như vậy, và $120 + 44 > 132$. Vậy $n_3 = 4$, với 8 phần tử cấp 3, và còn lại 4 phần tử. Một 2-nhóm con Sylow có 4 phần tử, không phần tử nào có cấp 3 hoặc 11, nên nó gồm đúng 4 phần tử này, và $n_2 = 1$. Điều này mâu thuẫn với tính đơn.
:::

::: solution exr:syl-sylow-1872
1. Một nhóm hữu hạn $G$ đẳng cấu với một nhóm hoán vị $G'$, theo @thm:act-cayley. Một đẳng cấu biến các nhóm con thành các nhóm con cùng cấp và các liên hợp thành các liên hợp. Vậy mỗi khẳng định cho $G'$ kéo theo cùng khẳng định đó cho $G$.
2. Một $p$-nhóm con Sylow của $S_p$ có cấp $p$, vì $p$ là lũy thừa lớn nhất của $p$ chia hết $p!$. Các phần tử cấp $p$ trong $S_p$ là các chu trình độ dài $p$, và có $(p - 1)!$ chu trình như vậy. Mỗi nhóm con cấp $p$ chứa $p - 1$ chu trình trong số đó, và hai nhóm con như vậy chỉ giao nhau tại $e$. Vậy $n_p = (p - 1)!/(p - 1) = (p - 2)!$. Theo @thm:syl-third, $(p - 2)! \equiv 1 \pmod p$. Nhân với $p - 1 \equiv -1$: $(p - 1)! \equiv -1 \pmod p$.
3. Các bội của $p$ trong $\{1, \dots, p^2\}$ là $p, 2p, \dots, p \cdot p$. Mỗi bội đóng góp một thừa số $p$, và bội cuối cùng, $p^2$, đóng góp thêm một thừa số nữa. Các số còn lại nguyên tố cùng nhau với $p$ theo bổ đề Euclid. Vậy lũy thừa đó là $p^{p + 1}$.
4. Các $c_i$ di chuyển các khối rời nhau, nên chúng giao hoán với nhau, và các tích $c_1^{a_1} \cdots c_p^{a_p}$ với $0 \leq a_i < p$ là phân biệt. Chúng tạo thành một nhóm con $C$ cấp $p^p$ giữ nguyên từng khối. Hoán vị $t$ đưa khối $i$ tới khối $i + 1$, theo vòng, và $t c_i t^{-1} = c_{i+1}$, nên $tCt^{-1} = C$. Các lũy thừa $t^j$ với $0 < j < p$ di chuyển mọi khối, nên chúng không nằm trong $C$. Do đó các lớp kề $C, tC, \dots, t^{p-1}C$ là phân biệt, và $C \langle t \rangle = \bigcup_j t^j C$ là một nhóm con, vì $t$ chuẩn hóa $C$ và $t^p = e$. Cấp của nó là $p \cdot p^p = p^{p+1}$, theo phần 3 đây chính là cấp của một $p$-nhóm con Sylow.
:::

::: solution exr:syl-wielandt-general
1. $\binom{n}{p^j} = \frac{n}{p^j} \binom{n - 1}{p^j - 1}$, và $n/p^j = p^{k-j} m$. Trong $\binom{n - 1}{p^j - 1} = \prod_{i=1}^{p^j - 1} \frac{n - i}{i}$, phần 2 của @exr:syl-binomial-proof cho thấy $n - i$ và $i$ có cùng lũy thừa lớn nhất của $p$, vì $i < p^j \leq p^k$. Vậy tích các tử số và tích các mẫu số có cùng lũy thừa lớn nhất của $p$, và $p$ không chia hết thương của chúng.
2. Theo phần 1, $p^{k-j}$ chia hết $|X|$ nhưng $p^{k-j+1}$ thì không. Nếu $p^{k-j+1}$ chia hết kích thước của mọi quỹ đạo, thì nó sẽ chia hết $|X|$.
3. Cho $A$ nằm trong một quỹ đạo như vậy và gọi $H$ là nhóm con ổn định của nó. Khi đó $|G| = |G \cdot A| \, |H|$, và lũy thừa của $p$ trong $|G \cdot A|$ không vượt quá $p^{k-j}$, nên $p^j$ chia hết $|H|$. Như trong chứng minh của @thm:syl-first, $|H| \leq |A| = p^j$. Vậy $|H| = p^j$.
4. Quy nạp theo $k$; với $k = 0$ không có gì để chứng minh. Cho $|P| = p^k$ với $k \geq 1$. Tâm của nó khác $\{e\}$ (@prop:act-p-group-center), nên theo định lý Cauchy nó có một phần tử $z$ cấp $p$, và $Z = \langle z \rangle$ chuẩn tắc trong $P$. Với $1 \leq j \leq k$, nhóm $P/Z$ cấp $p^{k-1}$ có một nhóm con cấp $p^{j-1}$ theo giả thiết quy nạp, và nghịch ảnh của nhóm con đó qua $P \to P/Z$ là một nhóm con cấp $p^j$ theo @thm:hom-correspondence.
:::
