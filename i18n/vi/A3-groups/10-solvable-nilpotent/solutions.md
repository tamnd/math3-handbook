---
title: Lời giải
source: content/A3-groups/10-solvable-nilpotent/solutions.md
source_hash: "fe6c9037"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:solv-solvable
1. Trong $D_4$, nhóm con hoán tử là $\{e, r^2\}$, nhóm này abel, nên dãy dẫn xuất là $D_4 \supseteq \{e, r^2\} \supseteq \{e\}$. Trong $\mathbb{Z}/2 \times S_3$, các hoán tử được tính theo từng tọa độ, nên nhóm con hoán tử là $\{0\} \times A_3$, và dãy dẫn xuất có các cấp $12, 3, 1$.
2. $A_4$ giải được với dãy dẫn xuất $12, 4, 1$, và $\mathbb{Z}/5$ abel, nên $A_4 \times \mathbb{Z}/5$ giải được (@cor:solv-product). Nhóm $A_5 \times \mathbb{Z}/2$ không giải được, vì nó chứa một bản sao của $A_5$ và $A_5' = A_5$.
3. Đây là @prop:solv-derived-criterion. Nếu $G^{(i)} \subseteq G_i$ thì $G^{(i+1)} \subseteq G_i'$, và $G_i' \subseteq G_{i+1}$ vì $G_i/G_{i+1}$ abel.
:::

::: answer chk:solv-closure
1. $S_4$ giải được, nên mỗi nhóm con của nó đều giải được theo phần 1 của @thm:solv-closure.
2. Với $n \geq 5$, các hoán vị chẵn của $1, \dots, 5$ tạo thành một bản sao của $A_5$ bên trong $S_n$. Nếu $S_n$ giải được thì bản sao này cũng giải được theo phần 1.
3. $75 = 5^2 \cdot 3$ có dạng $p^2 q$, nên áp dụng được @cor:solv-pq.
:::

::: answer chk:solv-galois
1. Lấy $p = 3$. Nó chia hết $-6$ và $3$, không chia hết hệ số cao nhất 1, và $9$ không chia hết $3$.
2. Đạo hàm $5x^4 - 6$ triệt tiêu tại $x = \pm (6/5)^{1/4} \approx \pm 1.0466$. Các giá trị tại đó xấp xỉ $8.02 > 0$ và $-2.02 < 0$. Cũng như với $x^5 - 4x + 2$, đa thức này có ba nghiệm thực.
3. Nhóm Galois là một nhóm con của $S_4$. Vì $S_4$ giải được nên mọi nhóm con của nó cũng giải được (@thm:solv-closure).
:::

::: answer chk:solv-nilpotent
1. Dãy tâm dưới là $D_4 \supseteq \{e, r^2\} \supseteq \{e\}$. Dãy tâm trên là $\{e\} \subseteq \{e, r^2\} \subseteq D_4$, vì $D_4/\{e, r^2\}$ có cấp 4 và abel.
2. $\gamma_2 = S_4' = A_4$. Nhóm con $\gamma_3 = [S_4, A_4]$ chuẩn tắc trong $S_4$ và nằm trong $A_4$. Nó chứa 3-chu trình $[(1\ 2), (1\ 2\ 3)]$, nên nó chứa mọi 3-chu trình, vì chúng liên hợp với nhau trong $S_4$, và $\gamma_3 = A_4$. Dãy này không bao giờ đạt tới $\{e\}$, nên $S_4$ không lũy linh.
3. $16 = 2^4$, nên $D_{16}$ có lớp lũy linh 4 theo @ex:solv-dihedral.
:::

::: answer chk:solv-finite-nilpotent
1. Không. Các nhóm con $\mathbb{Z}/4 \times \langle \tau \rangle$, với ba chuyển vị $\tau$ của $S_3$, là ba 2-nhóm con Sylow khác nhau, nên chúng không chuẩn tắc.
2. Theo @thm:solv-finite-nilpotent, $G \cong P_3 \times P_5$ với $|P_3| = 9$ và $|P_5| = 5$. Cả hai đều abel (@cor:act-order-p-squared), nên $G$ abel.
3. $(1\ 2)$ cấp 2 và $(1\ 2\ 3)$ cấp 3. Hai tích của chúng trong $S_4$ là hai chuyển vị khác nhau $(1\ 3)$ và $(2\ 3)$.
:::

::: answer chk:solv-outlook
1. $100 = 2^2 \cdot 5^2$ theo Burnside, $105 = 3 \cdot 5 \cdot 7$ theo Feit-Thompson, và $225 = 3^2 \cdot 5^2$ theo cả hai. Cấp $120 = 2^3 \cdot 3 \cdot 5$ không được định lý nào bao hàm, và $S_5$ có cấp này và không giải được.
2. Một nhóm đơn không abel thì không giải được (@lem:solv-simple). Theo Feit-Thompson, cấp của nó chẵn, và theo Burnside, cấp đó có ít nhất ba thừa số nguyên tố phân biệt.
3. $60 = 2^2 \cdot 3 \cdot 5$ chẵn và có ba thừa số nguyên tố phân biệt, nên không định lý nào áp dụng được.
:::

## Bài tập

::: solution exr:solv-derived-small
$S_3' = A_3$, vì $S_3/A_3$ abel còn $S_3$ thì không, và $A_3' = \{e\}$: các cấp $6, 3, 1$. Với $D_4$ và $Q_8$, nhóm con hoán tử là tâm, có cấp 2: các cấp $8, 2, 1$. Cả ba nhóm đều có độ dài dẫn xuất 2.
:::

::: solution exr:solv-which-solvable
1. Giải được, vì là tích của các nhóm giải được (@cor:solv-product).
2. Không giải được: nó chứa $\{e\} \times A_5$, và $A_5$ không giải được.
3. Giải được, như mọi nhóm nhị diện.
4. Giải được: $\mathrm{GL}_2(\mathbb{F}_2)$ có cấp 6 và đẳng cấu với $S_3$.
5. Không giải được: $A_6$ là nhóm đơn và không abel, nên $A_6' = A_6$ (@thm:solv-sn).
:::

::: solution exr:solv-central-d4
Xem @chk:solv-nilpotent. Dãy dưới $D_4 \supseteq \{e, r^2\} \supseteq \{e\}$ và dãy trên $\{e\} \subseteq \{e, r^2\} \subseteq D_4$ dùng cùng ba nhóm con, và lớp lũy linh bằng 2.
:::

::: solution exr:solv-abelian-class
Lớp lũy linh không vượt quá 1 khi và chỉ khi $\gamma_2 = G' = \{e\}$, tức là khi $G$ abel. Lớp lũy linh bằng 0 khi và chỉ khi $\gamma_1 = G = \{e\}$, nên chỉ có nhóm tầm thường có lớp lũy linh 0.
:::

::: solution exr:solv-dihedral
Theo các tính toán trước @ex:solv-dihedral, mọi hoán tử của $D_n$ đều là một lũy thừa của $r^2$, và $[r, s] = r^2$. Vậy $D_n' = \langle r^2 \rangle$. Với $n$ lẻ, $r^2$ sinh ra $\langle r \rangle$, và $|D_n'| = n$. Với $n$ chẵn, $|D_n'| = n/2$. Nhóm $D_n'$ là cyclic, nên $D_n'' = \{e\}$. Vì $D_n$ không abel khi $n \geq 3$, ta có $D_n' \neq \{e\}$, và độ dài dẫn xuất bằng 2.
:::

::: solution exr:solv-p2q
1. $12 = 2^2 \cdot 3$, $18 = 3^2 \cdot 2$, $20 = 2^2 \cdot 5$ và $45 = 3^2 \cdot 5$ đều có dạng $p^2 q$.
2. Trong $\mathbb{Z}/12$, mọi nhóm con đều chuẩn tắc. Trong $D_6$, 3-nhóm con Sylow $\langle r^2 \rangle$ chuẩn tắc, và có ba 2-nhóm con Sylow. Trong $A_4$, 2-nhóm con Sylow $V$ chuẩn tắc, và có bốn 3-nhóm con Sylow.
:::

::: solution exr:solv-s4-series
1. Một chuyển vị là nghịch đảo của chính nó, nên $[(1\ 2), (1\ 3)] = ((1\ 2)(1\ 3))^2$. Tích $(1\ 2)(1\ 3)$ là một 3-chu trình, và bình phương của nó cũng vậy. Một liên hợp của một hoán tử là một hoán tử, và mọi 3-chu trình đều liên hợp với nhau trong $S_4$, nên $S_4'$ chứa mọi 3-chu trình. Chúng sinh ra $A_4$ (@prop:alt-three-cycles-generate), nên $A_4 \subseteq S_4'$. Vì $S_4/A_4$ abel, $S_4' \subseteq A_4$.
2. Hoán tử của hai hoán vị chẵn là một hoán vị chẵn, và một phép tính ngắn cho thấy $[(1\ 2\ 3), (1\ 2\ 4)]$ là tích của hai chuyển vị rời nhau. Vì $A_4/V$ có cấp 3 và abel, $A_4' \subseteq V$. Theo @lem:solv-derived-normal áp dụng cho phép liên hợp bởi các phần tử của $S_4$, $A_4'$ chuẩn tắc trong $S_4$, nên nó chứa cả ba tích của hai chuyển vị rời nhau. Do đó $A_4' = V$.
:::

::: solution exr:solv-heisenberg-class
1. Bằng quy nạp: $(na, nb + \binom{n}{2} ac, nc)(a, b, c) = ((n+1)a, (n+1)b + (\binom{n}{2} + n) ac, (n+1)c)$, và $\binom{n}{2} + n = \binom{n+1}{2}$.
2. Với $n = p$ lẻ, $p$ chia hết $\binom{p}{2} = p(p-1)/2$, nên $x^p = e$ với mọi $x$.
3. Trong $H_2$, $(1, 0, 1)^2 = (0, 1, 0) \neq e$, nên $(1, 0, 1)$ có cấp 4. Các phần tử cấp 4 là $(1, b, 1)$, gồm hai phần tử. Một nhóm cấp 8 không abel và có đúng hai phần tử cấp 4 là $D_4$, vì $Q_8$ có sáu phần tử như vậy.
:::

::: solution exr:solv-upper-d8
1. $r^j$ giao hoán với $s$ khi và chỉ khi $r^{2j} = e$, tức là khi $j = 0$ hoặc $j = 4$. Không có phép phản xạ nào nằm trong tâm, vì $r \, r^j s = r^{j+1} s$ và $r^j s \, r = r^{j-1} s$ khác nhau.
2. $D_8/\{e, r^4\}$ là một nhóm nhị diện cấp 8 có tâm sinh bởi ảnh của $r^2$, nên $Z_2 = \langle r^2 \rangle$, có cấp 4. Nhóm thương $D_8/\langle r^2 \rangle$ có cấp 4, nên nó abel, và $Z_3 = D_8$.
3. Dãy dưới là $D_8 \supseteq \langle r^2 \rangle \supseteq \langle r^4 \rangle \supseteq \{e\}$. Hai dãy dùng cùng các nhóm con theo thứ tự ngược nhau.
:::

::: solution exr:solv-generate-s5
1. Đặt $\tau = (a\ b)$. Có một lũy thừa $\sigma^k$ với $1 \leq k \leq 4$ biến $a$ thành $b$. Vì 5 là số nguyên tố, $\sigma^k$ vẫn là một 5-chu trình. Đánh số các điểm sao cho $\sigma^k = (1\ 2\ 3\ 4\ 5)$ và $a = 1$, $b = 2$.
2. Theo @exr:alt-two-generators, $(1\ 2)$ và $(1\ 2\ 3\ 4\ 5)$ sinh ra $S_5$, và cả hai đều nằm trong $\langle \sigma, \tau \rangle$.
3. Lũy thừa duy nhất của $(1\ 2\ 3\ 4)$ biến 1 thành 3 là $(1\ 3)(2\ 4)$, đây không phải một 4-chu trình. Bước 1 không còn đúng vì 4 không phải số nguyên tố. Hai hoán vị này sinh ra nhóm nhị diện của hình vuông với các đỉnh $1, 2, 3, 4$, có cấp 8.
:::

::: solution exr:solv-compute
1. Nhóm có cấp 20, dãy dẫn xuất $20, 5, 1$ và dãy tâm dưới $20, 5$, sau đó dãy dừng ở cấp 5. Nhóm này giải được và không lũy linh.
2. Nhóm có cấp 21, dãy dẫn xuất $21, 7, 1$ và dãy tâm dưới $21, 7$. Nhóm này giải được và không lũy linh.
3. Chương trình cho cấp 60 và dãy dẫn xuất $60$ với $G' = G$. Nhóm đó là $A_5$, vì nó gồm các hoán vị chẵn của năm điểm và có cấp 60.
:::

::: solution exr:solv-series-proof
1. $H \cap G_{i+1} = (H \cap G_i) \cap G_{i+1}$, và $G_{i+1}$ chuẩn tắc trong $G_i$, nên nó chuẩn tắc trong $H \cap G_i$. Ánh xạ $H \cap G_i \to G_i/G_{i+1}$, $x \mapsto x G_{i+1}$, là một đồng cấu với hạt nhân $H \cap G_{i+1}$. Theo định lý đẳng cấu thứ nhất, $(H \cap G_i)/(H \cap G_{i+1})$ đẳng cấu với ảnh của nó, một nhóm con của một nhóm abel.
2. $G_i N$ là một nhóm con vì $N$ chuẩn tắc. Với $g \in G_i$, ta có $g G_{i+1} N g^{-1} = G_{i+1} N$, và các phần tử của $N$ nằm trong $G_{i+1}N$, nên $G_{i+1}N$ chuẩn tắc trong $G_i N$. Theo định lý tương ứng và định lý đẳng cấu thứ ba, $(G_i N/N)/(G_{i+1}N/N) \cong G_i N / G_{i+1} N$. Ánh xạ $G_i \to G_i N/G_{i+1} N$, $g \mapsto g G_{i+1} N$, là toàn ánh và có hạt nhân chứa $G_{i+1}$, nên nhân tử là một nhóm thương của $G_i/G_{i+1}$ và abel.
:::

::: solution exr:solv-order-p-cubed
1. $Z(G) \neq \{e\}$ theo @prop:act-p-group-center, và $Z(G) \neq G$. Nếu $|Z(G)| = p^2$ thì $G/Z(G)$ có cấp $p$ và cyclic, và khi đó $G$ sẽ abel (@exr:hom-center-cyclic-quotient). Vậy $|Z(G)| = p$.
2. $G/Z(G)$ có cấp $p^2$, nên nó abel (@cor:act-order-p-squared), và $G' \subseteq Z(G)$. Vì $G$ không abel, $G' \neq \{e\}$, nên $G' = Z(G)$. Khi đó $\gamma_2 = Z(G)$ và $\gamma_3 = [G, Z(G)] = \{e\}$, và lớp lũy linh bằng 2.
3. Trong $D_4$ và $Q_8$, tâm và nhóm con hoán tử là cùng một nhóm con cấp 2. Trong $H_p$, cả hai đều là $\{(0, b, 0)\}$, có cấp $p$.
:::

::: solution exr:solv-maximal-normal
1. $M \subsetneq N_G(M)$, và không có nhóm con nào nằm thực sự giữa $M$ và $G$, nên $N_G(M) = G$.
2. Theo định lý tương ứng, các nhóm con của $G/M$ là ảnh của các nhóm con nằm giữa $M$ và $G$, nên $G/M$ chỉ có hai nhóm con. Mọi phần tử khác phần tử đơn vị đều sinh ra $G/M$, nên nhóm này cyclic, và một nhóm cyclic có đúng hai nhóm con thì có cấp nguyên tố (@thm:cos-cyclic-subgroups).
3. $\langle (1\ 2) \rangle$ có chỉ số 3 trong $S_3$, nên nó tối đại, và nó không chuẩn tắc.
:::

::: solution exr:solv-every-order
Viết $|G| = p_1^{a_1} \cdots p_k^{a_k}$ và $d = p_1^{e_1} \cdots p_k^{e_k}$ với $e_j \leq a_j$. Theo @prop:jh-p-group-series, nhóm con Sylow $P_j$ có một nhóm con $Q_j$ cấp $p_j^{e_j}$. Qua đẳng cấu $G \cong P_1 \times \dots \times P_k$ của @thm:solv-finite-nilpotent, $Q_1 \times \dots \times Q_k$ là một nhóm con cấp $d$. Nhóm $A_4$ không có nhóm con cấp 6 (@prop:cos-a4-no-six).
:::

::: solution exr:solv-below-sixty
1. Các tích của ba số nguyên tố phân biệt là $30 = 2 \cdot 3 \cdot 5$, $42 = 2 \cdot 3 \cdot 7$, rồi $66$ và lớn hơn, và $2^2 \cdot 3 \cdot 5 = 60$. Vậy các cấp đó là 30 và 42.
2. $n_3$ chia hết 10 và đồng dư $1 \bmod 3$, nên $n_3 \in \{1, 10\}$, và $n_5 \in \{1, 6\}$. Nếu $n_3 = 10$ và $n_5 = 6$ thì $G$ có $20$ phần tử cấp 3 và $24$ phần tử cấp 5, nhiều hơn 30. Vậy có một nhóm con Sylow $N$ chuẩn tắc, cấp 3 hoặc 5. Khi đó $G/N$ có cấp 10 hoặc 6, nên nó giải được (@cor:solv-pq), và $G$ giải được (@thm:solv-closure).
3. $n_7$ chia hết 6 và đồng dư $1 \bmod 7$, nên $n_7 = 1$. Nhóm con chuẩn tắc cấp 7 có nhóm thương cấp 6, và $G$ giải được.
4. Một cấp nhỏ hơn 60 là 1, một lũy thừa của số nguyên tố, một tích $p^a q^b$, 30 hoặc 42. Các nhóm có cấp là lũy thừa của số nguyên tố đều lũy linh, nên giải được. Burnside bao hàm $p^a q^b$, còn phần 2 và phần 3 bao hàm 30 và 42.
:::

::: solution exr:solv-burnside-proof
1. Tâm hóa tử của $z$ chứa $Q$, nên số phần tử $[G : C_G(z)]$ của lớp của $z$ chia hết $[G : Q] = p^a$.
2. Nếu lớp chỉ có một phần tử thì $z \in Z(G)$, nên $Z(G) \neq \{e\}$. Hoặc $Z(G) \neq G$, một nhóm con chuẩn tắc khác $\{e\}$ và $G$, hoặc $G$ là nhóm abel có cấp không phải số nguyên tố. Trong cả hai trường hợp, $G$ không đơn. Nếu lớp có $p^k > 1$ phần tử thì bổ đề áp dụng được.
3. Quy nạp theo $|G|$. Nếu $a = 0$ hoặc $b = 0$ thì $G$ là một $p$-nhóm hoặc một $q$-nhóm và lũy linh, do đó giải được. Ngược lại, $G$ không đơn theo phần 2, nên nó có một nhóm con chuẩn tắc $N$ khác $\{e\}$ và $G$. Cả $N$ và $G/N$ đều có cấp nhỏ hơn và có dạng $p^{a'} q^{b'}$, nên chúng giải được theo giả thiết quy nạp, và $G$ giải được theo phần 3 của @thm:solv-closure.
:::

::: solution exr:solv-hall
1. $A_4 \times \{0\}$ có cấp 12, $\langle (1\ 2\ 3) \rangle \times \mathbb{Z}/5$ có cấp 15, và $V \times \mathbb{Z}/5$ có cấp 20.
2. Tác động lên ba lớp kề cho một đồng cấu $A_5 \to S_3$. Hạt nhân của nó chuẩn tắc. Ảnh có nhiều nhất 6 phần tử, nên hạt nhân không phải $\{e\}$. Tác động là bắc cầu, nên ảnh không tầm thường, và hạt nhân không phải $A_5$. Điều này mâu thuẫn với @thm:alt-a5-simple.
3. Một nhóm con cấp 15 có chỉ số 4, và tác động lên các lớp kề của nó cho $A_5 \to S_4$ với hạt nhân cấp ít nhất $60/24 > 1$ và ảnh không tầm thường. Định lý Hall cần một nhóm giải được, mà $A_5$ không giải được.
:::

::: solution exr:solv-twice-odd
1. Theo định lý Cauchy (@thm:act-cauchy), $G$ có một phần tử $t$ cấp 2. Phép nhân trái với $t$ không có điểm bất động, vì $tx = x$ cho $t = e$, và nó có cấp 2. Vậy nó chia $2m$ phần tử thành $m$ cặp $\{x, tx\}$, và nó là tích của $m$ chuyển vị rời nhau.
2. Vì $m$ lẻ, $t$ tác động như một hoán vị lẻ. Dấu của tác động là một đồng cấu toàn ánh $G \to \{\pm 1\}$, và hạt nhân của nó là một nhóm con chuẩn tắc chỉ số 2, có cấp $m$.
3. Hạt nhân có cấp lẻ $m$, nên nó giải được theo @thm:solv-feit-thompson. Nhóm thương có cấp 2. Theo phần 3 của @thm:solv-closure, $G$ giải được.
:::
