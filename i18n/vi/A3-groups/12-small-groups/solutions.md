---
title: Lời giải
source: content/A3-groups/12-small-groups/solutions.md
source_hash: "ba5e6501"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cls-tools
1. Trong $\mathbb{Z}/6$, $0$ có cấp 1, $3$ có cấp 2, $2$ và $4$ có cấp 3, và $1$ và $5$ có cấp 6. Phân bố là $1{:}1 \ 2{:}1 \ 3{:}2 \ 6{:}2$. Trong $S_3$ ba chuyển vị có cấp 2 và hai 3-chu trình có cấp 3, nên phân bố là $1{:}1 \ 2{:}3 \ 3{:}2$.
2. Mọi phần tử khác $0$ đều có cấp 2, nên phân bố là $1{:}1 \ 2{:}7$.
3. Với $8 = 2^3$ có $p(3) = 3$ nhóm: $\mathbb{Z}/8$, $\mathbb{Z}/4 \times \mathbb{Z}/2$ và $(\mathbb{Z}/2)^3$. Với $12 = 2^2 \cdot 3$ có $p(2) \cdot p(1) = 2$ nhóm: $\mathbb{Z}/4 \times \mathbb{Z}/3 \cong \mathbb{Z}/12$ và $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/3 \cong \mathbb{Z}/2 \times \mathbb{Z}/6$.
:::

::: answer chk:cls-prime-squares
1. Trong $\mathbb{Z}/25$ bốn bội $5, 10, 15, 20$ có cấp 5, và 20 phần tử khác $0$ còn lại có cấp 25. Phân bố là $1{:}1 \ 5{:}4 \ 25{:}20$. Trong $\mathbb{Z}/5 \times \mathbb{Z}/5$ mọi phần tử khác $0$ đều có cấp 5, nên phân bố là $1{:}1 \ 5{:}24$.
2. $U(10) = \{1, 3, 7, 9\}$ và $3^2 = 9$, $3^4 = 81 = 1$, nên $3$ có cấp 4 và $U(10) \cong \mathbb{Z}/4$. Trong $U(12) = \{1, 5, 7, 11\}$ các bình phương $25$, $49$ và $121$ đều bằng $1$, nên $U(12) \cong \mathbb{Z}/2 \times \mathbb{Z}/2$.
3. Có $p^2 - 1$ phần tử cấp $p$, và mỗi nhóm con cấp $p$ chứa $p - 1$ phần tử trong số đó. Hai nhóm con cấp $p$ khác nhau chỉ giao nhau tại $0$. Vậy có $(p^2 - 1)/(p - 1) = p + 1$ nhóm con.
:::

::: answer chk:cls-pq
1. $21 = 3 \cdot 7$ với $3 \mid 6$, $39 = 3 \cdot 13$ với $3 \mid 12$, và $55 = 5 \cdot 11$ với $5 \mid 10$ có một nhóm không abel. Với $15$, $33$ và $35$ ta có $3 \nmid 4$, $3 \nmid 10$ và $5 \nmid 6$, nên mọi nhóm có các cấp này đều cyclic.
2. $s r s^{-1} = r^{-1} = r^4$, nên $k = -1$, hay $k = 4$.
3. $U(11)$ là nhóm cyclic cấp 10. Phần tử cấp 2 là $10 = -1$. Các phần tử cấp 5 là $3, 4, 5, 9$: chẳng hạn $3^5 = 243 = 22 \cdot 11 + 1$.
:::

::: answer chk:cls-order-eight
1. Phép đồng nhất có cấp 1, phép quay nửa vòng và bốn phép phản xạ có cấp 2, và các phép quay một phần tư vòng $90^\circ$ và $270^\circ$ có cấp 4. Phân bố là $1{:}1 \ 2{:}5 \ 4{:}2$.
2. $(i j)^2 = k^2 = -1$. $i j i^{-1} = k (-i) = -k i = -j$. $k j = -i$.
3. $U(24) = \{1, 5, 7, 11, 13, 17, 19, 23\}$. Mỗi bình phương bằng $1$ theo môđun 24: $25 = 24 + 1$, $49 = 2 \cdot 24 + 1$, $121 = 5 \cdot 24 + 1$, $169 = 7 \cdot 24 + 1$, $289 = 12 \cdot 24 + 1$, $361 = 15 \cdot 24 + 1$ và $529 = 22 \cdot 24 + 1$. Vậy phân bố là $1{:}1 \ 2{:}7$, và $U(24) \cong (\mathbb{Z}/2)^3$.
:::

::: answer chk:cls-order-twelve
1. Phép quay $r$ góc $60^\circ$ có cấp 6. Các phép quay có các cấp $1, 6, 3, 2, 3, 6$, và sáu phép phản xạ có cấp 2. Vậy không có phần tử nào cấp 4.
2. $(b y)^2 = b (y b y^{-1}) y^2 = b b^{-1} y^2 = y^2$. Vì $y^2$ có cấp 2, $b y$ có cấp 4.
3. Trong $\mathbb{Z}/12$ và $\mathbb{Z}/2 \times \mathbb{Z}/6$ mọi nhóm con đều chuẩn tắc. Trong $A_4$ 2-nhóm con Sylow là chuẩn tắc, như @sec:cls-order-twelve chỉ ra. Trong $D_6$ có ba 2-nhóm con Sylow $\{e, r^3, s r^i, s r^{i+3}\}$ với $i = 0, 1, 2$. Trong $\mathrm{Dic}_3$, $b y b^{-1} = b^2 y$ không nằm trong $\langle y \rangle$. Vậy câu trả lời là $\mathbb{Z}/12$, $\mathbb{Z}/2 \times \mathbb{Z}/6$ và $A_4$.
:::

::: answer chk:cls-table
1. $D_5$, với phân bố $1{:}1 \ 2{:}5 \ 5{:}4$.
2. Trong các nhóm cấp 12, chỉ $\mathbb{Z}/12$ và $\mathrm{Dic}_3$ có một phần tử cấp 2, và chỉ $\mathbb{Z}/12$ có một phần tử cấp 12. Vậy nhóm đó là $\mathrm{Dic}_3$.
3. $D_3$, $D_5$, $D_7$ và $A_4$.
:::

::: answer chk:cls-beyond
1. Với $32 = 2^5$ có $p(5) = 7$ nhóm abel. Với $24 = 2^3 \cdot 3$ có $p(3) \cdot p(1) = 3$ nhóm.
2. $y x y^{-1} = x^{-1}$, và $x^{-1} \neq x$ vì $x$ có cấp 4. Vậy $y x \neq x y$.
3. Theo định lý nhị thức, $(1 + p)^k = 1 + k p + \binom{k}{2} p^2 + \dots \equiv 1 + k p \pmod{p^2}$. Số này bằng $1$ theo môđun $p^2$ đúng khi $p \mid k$, nên cấp của $1 + p$ là $p$.
:::

## Bài tập

::: solution exr:cls-name-units
1. Trong $U(7)$, $6$ có cấp 2, $2$ và $4$ có cấp 3, và $3$ và $5$ có cấp 6. Trong $U(9) = \{1, 2, 4, 5, 7, 8\}$, $8$ có cấp 2, $4$ và $7$ có cấp 3, và $2$ và $5$ có cấp 6. Cả hai có phân bố $1{:}1 \ 2{:}1 \ 3{:}2 \ 6{:}2$, nên cả hai đều là $\mathbb{Z}/6$.
2. Trong $U(15)$, các phần tử $4, 11, 14$ có cấp 2, và $2, 7, 8, 13$ có cấp 4. Trong $U(16)$, các phần tử $7, 9, 15$ có cấp 2, và $3, 5, 11, 13$ có cấp 4. Cả hai có phân bố $1{:}1 \ 2{:}3 \ 4{:}4$, nên cả hai đều là $\mathbb{Z}/4 \times \mathbb{Z}/2$.
:::

::: solution exr:cls-name-shapes
1. Các phép quay là phép đồng nhất và các phép quay nửa vòng quanh ba trục đi qua tâm của các mặt đối diện. Các phép quay nửa vòng có cấp 2, nên nhóm là $\mathbb{Z}/2 \times \mathbb{Z}/2$.
2. Đặt $r = (1\ 2\ 3\ 4)$ và $s = (1\ 3)$. Khi đó $s r s^{-1} = (3\ 2\ 1\ 4) = r^{-1}$, và $s \notin \langle r \rangle$. Vậy nhóm là $\{r^i s^j\}$, cấp 8, và không abel. Nó có các phần tử $s$ và $r^2$ cấp 2, nên nó không phải $Q_8$, và nó là $D_4$ theo @thm:cls-order-eight.
3. Cột thứ nhất của một ma trận khả nghịch là một trong 3 vectơ khác $0$, và cột thứ hai là một trong 2 vectơ nằm ngoài bao tuyến tính của cột thứ nhất. Vậy nhóm có 6 phần tử. Các ma trận $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ không giao hoán, nên nhóm là $D_3 \cong S_3$ theo @prop:cls-2p.
:::

::: solution exr:cls-profiles-ten
$D_5$ có phân bố $1{:}1 \ 2{:}5 \ 5{:}4$, và $\mathbb{Z}/10$ có phân bố $1{:}1 \ 2{:}1 \ 5{:}4 \ 10{:}4$. Trong $\mathbb{Z}/2 \times \mathbb{Z}/5$, cấp của $(a, b)$ là bội chung nhỏ nhất của các cấp của $a$ và $b$. Vậy $(1, 0)$ có cấp 2, bốn phần tử $(0, b)$ với $b \neq 0$ có cấp 5, và bốn phần tử $(1, b)$ với $b \neq 0$ có cấp 10. Phân bố là phân bố của $\mathbb{Z}/10$, và $(1, 1)$ là một phần tử sinh, nên $\mathbb{Z}/2 \times \mathbb{Z}/5 \cong \mathbb{Z}/10$.
:::

::: solution exr:cls-count-orders
Các cấp 22 và 26 mỗi cấp có hai nhóm, $\mathbb{Z}/2p$ và $D_p$, theo @prop:cls-2p. Cấp 25 có hai nhóm, $\mathbb{Z}/25$ và $\mathbb{Z}/5 \times \mathbb{Z}/5$, theo @prop:cls-p-squared. Các cấp 33 và 35 mỗi cấp có một nhóm, theo phần 1 của @thm:cls-pq, vì $3 \nmid 10$ và $5 \nmid 6$. Cấp 39 có hai nhóm, theo phần 2, vì $3 \mid 12$.
:::

::: solution exr:cls-order-nine
Mọi phần tử khác $e$ đều có cấp 3, nên $H = \langle a \rangle$ có cấp 3 và chỉ số 3. Số nguyên tố 3 là số nguyên tố nhỏ nhất chia hết 9, nên $H$ chuẩn tắc theo @cor:act-smallest-prime-index. Với $b \in G$, ánh xạ $c_b(h) = b h b^{-1}$ khi đó là một tự đẳng cấu của $H$. Vì $b^3 = e$, ta được $c_b^3 = c_{b^3} = \mathrm{id}$, nên cấp của $c_b$ chia hết 3. Một tự đẳng cấu của $H \cong \mathbb{Z}/3$ biến một phần tử sinh thành một phần tử sinh, nên $\operatorname{Aut}(H)$ có hai phần tử $x \mapsto x$ và $x \mapsto -x$ (@prop:hom-aut-cyclic). Cấp của $c_b$ chia hết cả 2 và 3, nên $c_b$ là ánh xạ đồng nhất, và $b a = a b$. Vì $a$ và $b$ tùy ý, $G$ là abel.
:::

::: solution exr:cls-order-21
Trong $G$ phép nhân là $(a, i)(c, j) = (a + 2^i c, \ i + j)$.

1. $2^3 = 8 = 1$ trong $U(7)$ và $2 \neq 1$, nên $2$ có cấp 3, và $j \mapsto (x \mapsto 2^j x)$ là một đồng cấu từ $\mathbb{Z}/3$ vào $\operatorname{Aut}(\mathbb{Z}/7)$. $G$ không abel, vì $(0, 1)(1, 0) = (2, 1)$ và $(1, 0)(0, 1) = (1, 1)$.
2. Đặt $k = 2^j$. Khi đó $(a, j)^3 = ((1 + k + k^2) a, \ 3j) = ((1 + k + k^2) a, 0)$. Nếu $j \neq 0$, thì $k \neq 1$ và $(k - 1)(1 + k + k^2) = k^3 - 1 = 0$ trong $\mathbb{Z}/7$, nên $1 + k + k^2 = 0$, và $(a, j)$ có cấp 3. Sáu phần tử $(a, 0)$ với $a \neq 0$ có cấp 7. Phân bố là $1{:}1 \ 3{:}14 \ 7{:}6$.
3. Trong $G'$ phép nhân là $(a, i)(c, j) = (a + 4^i c, \ i + j)$. Đặt $f(a, j) = (a, 2j)$. Khi đó $f(a, i) f(c, j) = (a + 2^{2i} c, \ 2i + 2j) = f(a + 4^i c, \ i + j)$, nên $f$ là một đồng cấu. Nó là một song ánh, vì $2$ khả nghịch theo môđun 3. Vậy $G' \cong G$.
:::

::: solution exr:cls-tell-twelve
$D_6$ có 7 phần tử cấp 2 (phép quay nửa vòng và sáu phép phản xạ), 2 phần tử cấp 3, và tâm $\{e, r^3\}$. $A_4$ có 3 phần tử cấp 2, 8 phần tử cấp 3, và tâm $\{e\}$. $\mathrm{Dic}_3$ có 1 phần tử cấp 2, 2 phần tử cấp 3, và tâm $\{e, y^2\}$. Số phần tử cấp 2 phân biệt được cả ba nhóm. Số phần tử cấp 3 và tâm chỉ tách $A_4$ khỏi hai nhóm kia.
:::

::: solution exr:cls-two-p
Một phần tử cấp 2 sinh ra một nhóm con cấp 2, đó là một 2-nhóm con Sylow, và mỗi nhóm con như vậy chứa đúng một phần tử cấp 2. Vậy số phần tử cấp 2 là $n_2$. Theo @thm:syl-third, $n_2$ chia hết $p$, nên $n_2 = 1$ hoặc $n_2 = p$.

Cho $t$ là phần tử cấp 2 duy nhất. Với mỗi $g$, phần tử $g t g^{-1}$ có cấp 2, nên nó bằng $t$, và $t$ nằm trong tâm. Theo @thm:act-cauchy có một phần tử $r$ cấp $p$. Khi đó $(r t)^j = r^j t^j$, và nó bằng $e$ chỉ khi $p \mid j$ và $2 \mid j$. Vậy $r t$ có cấp $2p$, và $G$ là cyclic.
:::

::: solution exr:cls-matrices
1. $A$ là phép quay $90^\circ$ và $B$ là phép phản xạ qua trục thứ nhất. $B A B^{-1} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} = A^{-1}$, nên nhóm là $\{A^i B^j\}$ với 8 phần tử, các phép đối xứng của một hình vuông. Đó là $D_4$, với phân bố $1{:}1 \ 2{:}5 \ 4{:}2$: $A^2$, $B$, $AB$, $A^2 B$ và $A^3 B$ có cấp 2, và $A$ và $A^3$ có cấp 4.
2. $I^2 = J^2 = -1$, $I J = \begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}$ với $(I J)^2 = -1$, và $J I J^{-1} = I^{-1}$. Vậy nhóm là $\{\pm 1, \pm I, \pm J, \pm I J\}$, với một phần tử $-1$ cấp 2 và sáu phần tử cấp 4. Phân bố là $1{:}1 \ 2{:}1 \ 4{:}6$, và nhóm là $Q_8$.
:::

::: solution exr:cls-compute
Một vòng lặp qua `All()` in ra 28 hàng. Mỗi phân bố, tâm và số nhóm con đều khớp với bảng, chẳng hạn `Dic_3` cho `1:1 2:1 3:2 4:6 6:2`, tâm 2 và 8 nhóm con. Phép thử `TestPairwise` của gói chạy `Isomorphism` trên các cặp cùng cấp, và nó không tìm ra đẳng cấu nào. Với phần 3, liệt kê 12 phần tử của $U(21)$ thành $0, \dots, 11$ và điền bảng bằng phép nhân theo môđun 21. `Isomorphism` tìm ra một ánh xạ vào $\mathbb{Z}/2 \times \mathbb{Z}/6$ và không tìm ra ánh xạ nào vào $\mathbb{Z}/12$. Điều này khớp với $U(21) \cong U(3) \times U(7) \cong \mathbb{Z}/2 \times \mathbb{Z}/6$ và với phân bố $1{:}1 \ 2{:}3 \ 3{:}2 \ 6{:}6$.
:::

::: solution exr:cls-pq-choice
$U(q)$ là cyclic cấp $q - 1$ theo @prop:fab-field-cyclic, nên nó có đúng một nhóm con cấp $p$ (@thm:cos-cyclic-subgroups). Nhóm con đó là $\langle b \rangle$, và nó chứa $c$, nên $c = b^j$ với $1 \leq j < p$. Cho $G_b$ và $G_c$ là hai nhóm. Định nghĩa $f : G_c \to G_b$ bởi $f(a, s) = (a, j s)$. Trong $G_c$, $(a, s)(a', t) = (a + c^s a', \ s + t)$. Khi đó
$$ f(a, s) f(a', t) = (a + b^{j s} a', \ j s + j t) = (a + c^s a', \ j (s + t)) = f((a, s)(a', t)) . $$
Vậy $f$ là một đồng cấu, và nó là một song ánh, vì $j$ khả nghịch theo môđun $p$.
:::

::: solution exr:cls-abelian-p-cubed
Trong $\mathbb{Z}/p^3$ các nghiệm của $p x = 0$ là $p$ bội của $p^2$. Trong $\mathbb{Z}/p^2 \times \mathbb{Z}/p$ chúng là các cặp $(u, v)$ với $u$ là một bội của $p$, cho $p \cdot p = p^2$ phần tử. Trong $(\mathbb{Z}/p)^3$ mọi phần tử đều là nghiệm, nên có $p^3$ nghiệm. Một đẳng cấu biến nghiệm của $p x = 0$ thành nghiệm, nên ba nhóm đôi một không đẳng cấu. Theo @thm:fab-structure, một nhóm abel cấp $p^3$ là một tích của các nhóm cyclic có cấp là lũy thừa của số nguyên tố. Cấp của chúng là các lũy thừa của $p$ có tích bằng $p^3$, nên các số mũ tạo thành một trong các phân hoạch $3$, $2 + 1$ và $1 + 1 + 1$, và các phân hoạch này cho ba nhóm.
:::

::: solution exr:cls-dic3-order
Quan hệ $x a x^{-1} = a^{-1}$ cho $x a^m = a^{-m} x$, nên bạn có thể chuyển mọi $x$ trong một từ sang bên phải mọi $a$. Ngoài ra $x^4 = a^6 = e$, nên $x^{-1} = x^3$, và $x^2 = a^3$ đưa mỗi lũy thừa của $x$ về $a^{3m} x^n$ với $n \leq 1$. Sau đó $a^6 = e$ rút gọn lũy thừa của $a$. Vậy mọi phần tử có dạng $a^m x^n$ với $0 \leq m < 6$ và $n \leq 1$, và $|G| \leq 12$. Theo @sec:cls-order-twelve, định lý von Dyck cho một đồng cấu từ $G$ vào $\mathrm{Dic}_3$ với $a \mapsto b y^2$ và $x \mapsto y$. Ảnh của nó chứa $y$ và $b = (b y^2) y^{-2}$, nên nó là toàn ánh, và $|G| \geq 12$. Vậy $|G| = 12$, và đồng cấu là một đẳng cấu.
:::

::: solution exr:cls-twelve-no-six
1. Mỗi 3-nhóm con Sylow trong bốn nhóm có hai phần tử cấp 3, và hai nhóm con bất kỳ trong số đó chỉ giao nhau tại $e$. Vậy có 8 phần tử cấp 3 trong chúng, và mọi phần tử cấp 3 đều sinh ra một 3-nhóm con Sylow.
2. Một 2-nhóm con Sylow có 4 phần tử, và không phần tử nào trong số đó có cấp 3. Vậy nó gồm bốn phần tử có cấp khác 3. Mỗi 2-nhóm con Sylow là tập này, nên $n_2 = 1$, và nó chuẩn tắc.
3. Cho $g$ có cấp 6 và $P = \langle g^2 \rangle$, cấp 3. Phần tử $g$ giao hoán với $g^2$, nên $\langle g \rangle \subseteq N_G(P)$, và $|N_G(P)| \geq 6$. Nhưng $|N_G(P)| = 12 / n_3 = 3$ theo @thm:syl-third. Đây là một mâu thuẫn.
:::

::: solution exr:cls-abelianization
Với các nhóm abel $\mathbb{Z}/12$ và $\mathbb{Z}/2 \times \mathbb{Z}/6$, $G' = \{e\}$ và $G/G' = G$.

Với $A_4$, nhóm thương theo $V = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$ có cấp 3, nên nó là abel, và $A_4' \subseteq V$ theo @prop:hom-abelianization. $A_4'$ chuẩn tắc và khác $\{e\}$. Phép liên hợp bởi $(1\ 2\ 3)$ dời ba phần tử cấp 2 của $V$ theo một chu trình, nên không có nhóm con cấp 2 nào chuẩn tắc. Vậy $A_4' = V$ và $A_4 / A_4' \cong \mathbb{Z}/3$.

Với $D_6$, $s r s^{-1} r^{-1} = r^{-2}$, nên $\langle r^2 \rangle \subseteq D_6'$. Trong $D_6 / \langle r^2 \rangle$ ảnh của $r$ và $s$ có cấp 2 và giao hoán, vì $s r s^{-1} = r^{-1} = r \cdot r^{-2}$. Vậy nhóm thương là abel, $D_6' = \langle r^2 \rangle$ có cấp 3, và $D_6 / D_6' \cong \mathbb{Z}/2 \times \mathbb{Z}/2$.

Với $\mathrm{Dic}_3$, $y b y^{-1} b^{-1} = b^{-2} = b$, nên $\langle b \rangle \subseteq \mathrm{Dic}_3'$. Nhóm thương theo $\langle b \rangle$ là ảnh của $\langle y \rangle$, tức là $\mathbb{Z}/4$ và abel. Vậy $\mathrm{Dic}_3' = \langle b \rangle$ và $\mathrm{Dic}_3 / \mathrm{Dic}_3' \cong \mathbb{Z}/4$.

Các nhóm thương $\mathbb{Z}/3$, $\mathbb{Z}/2 \times \mathbb{Z}/2$ và $\mathbb{Z}/4$ đôi một không đẳng cấu, nên chúng phân biệt được $A_4$, $D_6$ và $\mathrm{Dic}_3$.
:::

::: solution exr:cls-sixteen-compute
Các phân bố là:

| nhóm | phân bố | tâm | nhóm con |
| --- | --- | --- | --- |
| $\mathbb{Z}/16$ | $1{:}1 \ 2{:}1 \ 4{:}2 \ 8{:}4 \ 16{:}8$ | 16 | 5 |
| $\mathbb{Z}/8 \times \mathbb{Z}/2$ | $1{:}1 \ 2{:}3 \ 4{:}4 \ 8{:}8$ | 16 | 11 |
| $\mathbb{Z}/4 \times \mathbb{Z}/4$ | $1{:}1 \ 2{:}3 \ 4{:}12$ | 16 | 15 |
| $\mathbb{Z}/4 \times (\mathbb{Z}/2)^2$ | $1{:}1 \ 2{:}7 \ 4{:}8$ | 16 | 27 |
| $(\mathbb{Z}/2)^4$ | $1{:}1 \ 2{:}15$ | 16 | 67 |
| $D_4 \times \mathbb{Z}/2$ | $1{:}1 \ 2{:}11 \ 4{:}4$ | 4 | 35 |
| $Q_8 \times \mathbb{Z}/2$ | $1{:}1 \ 2{:}3 \ 4{:}12$ | 4 | 19 |
| `Twist(8, 2, 3)` | $1{:}1 \ 2{:}5 \ 4{:}6 \ 8{:}4$ | 2 | 15 |
| `Twist(8, 2, 5)` | $1{:}1 \ 2{:}3 \ 4{:}4 \ 8{:}8$ | 4 | 11 |
| `Twist(8, 2, 7)` $= D_8$ | $1{:}1 \ 2{:}9 \ 4{:}2 \ 8{:}4$ | 2 | 19 |
| `Twist(4, 4, 3)` | $1{:}1 \ 2{:}3 \ 4{:}12$ | 4 | 15 |

1. Có tám phân bố khác nhau. $\mathbb{Z}/8 \times \mathbb{Z}/2$ và `Twist(8, 2, 5)` có chung một phân bố. $\mathbb{Z}/4 \times \mathbb{Z}/4$, $Q_8 \times \mathbb{Z}/2$ và `Twist(4, 4, 3)` có chung một phân bố khác.
2. Trong cặp thứ nhất, các tâm có 16 và 4 phần tử. Trong bộ ba, $\mathbb{Z}/4 \times \mathbb{Z}/4$ có tâm gồm 16 phần tử còn hai nhóm kia có tâm gồm 4 phần tử, và $Q_8 \times \mathbb{Z}/2$ có 19 nhóm con so với 15 của `Twist(4, 4, 3)`. Vậy mười một nhóm đôi một không đẳng cấu. Ba nhóm nữa hoàn tất mười bốn nhóm cấp 16.
:::

::: solution exr:cls-p-cubed
1. $Z(G) \neq \{e\}$ theo @prop:act-p-group-center, và $Z(G) \neq G$. Nếu $|Z(G)| = p^2$, thì $G/Z(G)$ có cấp $p$, nên nó là cyclic, và $G$ là abel theo @exr:hom-center-cyclic-quotient. Vậy $|Z(G)| = p$. Khi đó $G/Z(G)$ có cấp $p^2$ và không cyclic, nên nó là $\mathbb{Z}/p \times \mathbb{Z}/p$ theo @prop:cls-p-squared.
2. $G/Z(G)$ là abel, nên $[x, y]$ có ảnh là phần tử đơn vị và nằm trong $Z(G)$. Đặt $c = [y, x]$, khi đó $y x y^{-1} = c x$ và $y^n x = c^n x y^n$. Bằng quy nạp, $(x y)^{n+1} = x^n y^n c^{n(n-1)/2} x y = x^{n+1} y^{n+1} c^{n(n+1)/2}$. Với $n = p$, $c^p = e$ và $p$ chia hết $p(p - 1)/2$, vì $p - 1$ chẵn. Vậy $(x y)^p = x^p y^p$. Vì $G/Z(G)$ có số mũ $p$, $x^p \in Z(G)$, nên $x \mapsto x^p$ là một đồng cấu vào $Z(G)$.
3. Đặt $z = [x, y]$. Nếu $z = e$, thì $x$ và $y$ giao hoán, và $G$, sinh bởi $x$, $y$ và $Z(G)$, là abel. Vậy $z \neq e$ và $Z(G) = \langle z \rangle$. Khi đó $\langle x, y \rangle$ chứa $Z(G)$ và ánh xạ lên $G/Z(G)$, nên nó bằng $G$. Các quan hệ $x^p = y^p = z^p = e$, $z = x y x^{-1} y^{-1}$ và $z$ nằm trong tâm cho phép bạn viết mọi từ thành $x^a y^b z^c$, nên nhóm được trình bày có nhiều nhất $p^3$ phần tử. Trong $U_3(\mathbb{F}_p)$, các ma trận $X$ với $a = 1$ và $Y$ với $b = 1$ có hoán tử là $Z$ với $c = 1$, và chúng thỏa mãn cùng các quan hệ đó (@exr:act-heisenberg). Theo định lý von Dyck, nhóm được trình bày ánh xạ lên $G$ và lên $U_3(\mathbb{F}_p)$, cả hai đều có cấp $p^3$. Vậy cả hai ánh xạ là đẳng cấu, và $G \cong U_3(\mathbb{F}_p)$.
4. Có một $a$ với $a^p \neq e$, và $a$ có cấp $p^2$, vì $G$ không cyclic. $N = \langle a \rangle$ có chỉ số $p$, nên nó chuẩn tắc. Ảnh của $x \mapsto x^p$ chứa $a^p \neq e$, nên nó là $Z(G) = \langle a^p \rangle$, và hạt nhân $K$ có cấp $p^2$. $K \cap N = \langle a^p \rangle$ có cấp $p$, nên có $b \in K$ với $b \notin N$, và $b$ có cấp $p$. Khi đó $N \cap \langle b \rangle = \{e\}$ và $G = N \rtimes \langle b \rangle$ (@thm:sdp-internal-semidirect). Vì $[b, a] \in Z(G) = \langle a^p \rangle$, $b a b^{-1} = a^{1 + jp}$, với $j \not\equiv 0 \pmod p$ vì $G$ không abel. Chọn $m$ với $m j \equiv 1 \pmod p$. Khi đó $b^m a b^{-m} = a^{(1 + jp)^m} = a^{1 + p}$, như ở @chk:cls-beyond, và $b^m$ cũng nằm trong $K$ và không nằm trong $N$. Vậy $G \cong \mathbb{Z}/p^2 \rtimes_\varphi \mathbb{Z}/p$ với $\varphi_1(x) = (1 + p) x$.
5. Trong nhóm ở phần 3 mọi phần tử khác $e$ đều có cấp $p$. Nhóm ở phần 4 có phần tử $a$ cấp $p^2$.
:::

::: solution exr:cls-abelian-counts
1. $1024 = 2^{10}$ cho $p(10) = 42$. $1728 = 2^6 \cdot 3^3$ cho $p(6) \cdot p(3) = 11 \cdot 3 = 33$. $2000 = 2^4 \cdot 5^3$ cho $p(4) \cdot p(3) = 5 \cdot 3 = 15$.
2. Phân tích $n = p_1^{e_1} \cdots p_r^{e_r}$ và nhân $p(e_1) \cdots p(e_r)$. Cấp có nhiều nhóm abel nhất là 1024, với 42 nhóm. Tiếp theo là 1728 với 33 nhóm, và 512, 1152 và 1536 với 30 nhóm mỗi cấp. Số đếm bằng 1 đúng khi mọi $e_i = 1$, tức là khi $n$ không có ước chính phương khác 1, và điều này xảy ra với 1215 cấp $n \leq 2000$, tính cả $n = 1$.
3. Tỉ lệ vào khoảng $42 / (4.9 \cdot 10^{10}) \approx 8.6 \cdot 10^{-10}$, ít hơn một phần tỉ.
:::
