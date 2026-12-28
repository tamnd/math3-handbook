---
title: "Lời giải"
source: content/A15-finite-group-theory/07-fitting-subgroups/solutions.md
source_hash: "84b17154"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gfit-opening
1. Phần tử $(1\ 3)(2\ 4)$ giao hoán với $(1\ 2)(3\ 4)$ và không nằm trong nhóm con này. Lớp của $(1\ 2)(3\ 4)$ trong $S_4$ có ba phần tử, nên tâm hóa tử có cấp $24/3 = 8$.
2. Ở đây $Z(N) = N$ có cấp 7 và $\operatorname{Aut}(N)$ có cấp 6. Vậy $|G|$ là một bội của 7 và là ước của 42, tức là 7, 14, 21 hoặc 42.
3. Nhóm $A_3 \times \mathbb{Z}/2$, là một nhóm cyclic cấp 6. Các nhóm con chuẩn tắc khác có cấp 6 đẳng cấu với $S_3$.
:::

::: answer chk:gfit-fitting
1. Ta có $O_2 = V_4 \times 1$ cấp 4 và $O_3 = 1 \times A_3$ cấp 3. Vậy $F(A_4 \times S_3)$ có cấp 12.
2. Với $G \ne 1$, dãy là $1 < G$, và với $G = 1$, dãy chỉ có một số hạng. Đây là các nhóm lũy linh hữu hạn.
3. Nhóm $G/F(G)$ nhúng vào $\operatorname{Aut}(\mathbb{Z}/5)$, nhóm này có cấp 4. Vậy $|G|$ là 5, 10 hoặc 20. Các ánh xạ $x \mapsto ax + b$ của $\mathbb{F}_5$ với $a$ nằm trong một nhóm con của $\mathbb{F}_5^\times$ cho thấy cả ba trường hợp đều xảy ra.
:::

::: answer chk:gfit-subnormal
1. Một chuỗi là $\langle (1\ 2)(3\ 4) \rangle \trianglelefteq V_4 \trianglelefteq S_4$. Nhóm thứ nhất không chuẩn tắc trong $S_4$, nên cần hai bước.
2. Nhóm $A_5$ là đơn, nên một nhóm con á chuẩn tắc thực sự nằm trong nhóm con chuẩn tắc $1$.
3. Tích $(1\ 2)(2\ 3) = (1\ 2\ 3)$ có cấp 3. Vậy $\langle x, y \rangle$ là một bản sao của $S_3$ và không lũy linh. Theo định lý Baer, $x \notin F(S_5)$.
:::

::: answer chk:gfit-components
1. Hai, đó là $A_5 \times 1$ và $1 \times A_5$. Tầng có cấp 3600.
2. Không, vì nó không hoàn hảo. Nhóm con hoán tử của nó là $Q_8$.
3. Dùng phần 1 của @thm:gfit-layer với $U = N$. Trường hợp $K \le N$ không thể xảy ra, vì một nhóm hoàn hảo khác $1$ không giải được.
:::

::: answer chk:gfit-generalized
1. $F^* = A_5 \times A_3$ có cấp 180.
2. Nhóm $G/F^*(G)$ nhúng vào $\operatorname{Aut}(\mathbb{Z}/3)$, nhóm này có cấp 2. Vậy $|G|$ là 3 hoặc 6. Các nhóm là $\mathbb{Z}/3$ và $S_3$, vì $\mathbb{Z}/6$ là nhóm con Fitting của chính nó.
3. Không. Nếu nó tác động như $a \in A_6$, thì $a^{-1}(1\ 2)$ sẽ giao hoán với cả $A_6$. Nhưng tâm hóa tử của $A_6$ trong $S_6$ là $1$, và $(1\ 2)$ là lẻ.
:::

::: answer chk:gfit-p-solvable
1. Với mọi số nguyên tố $p > 5$, vì khi đó $S_5$ là một $p'$-nhóm. Với $p \in \{2, 3, 5\}$, bước $A_5$ không phải là $p$-nhóm và cũng không phải là $p'$-nhóm.
2. $O_{3'}(S_4) = V_4$ và $O_{3',3}(S_4) = A_4$. Bước tiếp theo có cấp 2.
3. Ta có $N_G(R) = A_4 \times R$, và nhóm này không có nhóm con chuẩn tắc cấp lẻ nào ngoài $1$. Vậy $O_{2'}(N_G(R)) = 1$. Điều này phù hợp với định lý, vì $O_{2'}(G) = 1 \times A_3$ chứa nó.
:::

::: answer chk:gfit-almost-simple
1. Chỉ $S_5$ và $S_6$. Hai nhóm kia có $F^* = A_5 \times \mathbb{Z}/2$ và $F^* = A_5 \times A_5$, và các nhóm này không đơn.
2. Theo @thm:gfit-power, nó là $120^2 \cdot 2 = 28800$.
3. Đó là $12|34|56$, $13|26|45$, $14|25|36$, $15|23|46$, $16|24|35$.
:::

::: answer chk:gfit-radical
1. $R = 1 \times S_4$ có cấp 24. Các lớp khác có cấp 60, 2 và 1.
2. Vì $60^k \le |G| < 60$, ta có $k = 0$. Vậy $G = R(G)$ giải được.
3. $R = 1$, $k = 1$ và $K = G$.
:::

::: answer chk:gfit-computing
1. Cho $a = (1\ 2\ 3\ 4)$ và $b = (1\ 2)$. Phần tử $axa^{-1}$ giữ cố định 4 khi và chỉ khi $x$ giữ cố định $a^{-1}(4) = 3$. Phần tử $bxb^{-1}$ giữ cố định 4 với mọi $x \in H$. Vậy vòng thứ nhất để lại các phần tử giữ cố định 3 và 4, đó là $1$ và $(1\ 2)$. Vòng thứ hai bỏ đi $(1\ 2)$, vì $a(1\ 2)a^{-1} = (2\ 3)$ không còn nằm trong tập. Lõi là $1$.
2. Theo @cor:gfit-socle, nó là đế của $G$ và là một tích trực tiếp của các nhóm đơn không abel.
3. Với hai hàng đầu tiên. Trong các hàng này, $|R(G)| = |G|$.
:::

## Bài tập

::: solution exr:gfit-dihedral
Nhóm $\langle r \rangle$ các phép quay là cyclic và chuẩn tắc, nên $\langle r \rangle \le F(D_n)$. Chỉ số của nó là 2, nên $F(D_n)$ là $\langle r \rangle$ hoặc $D_n$.

Nếu $n$ là một lũy thừa của 2, thì $D_n$ là một 2-nhóm, và nó lũy linh. Vậy $F(D_n) = D_n$.

Nếu một số nguyên tố lẻ $q$ là ước của $n$, thì $x = r^{n/q}$ có cấp $q$. Với một phép phản xạ $s$, ta có $sxs^{-1} = x^{-1} \ne x$. Trong một nhóm lũy linh hữu hạn, hai phần tử có cấp nguyên tố cùng nhau giao hoán với nhau, vì nhóm là tích trực tiếp của các nhóm con Sylow của nó. Vậy $D_n$ không lũy linh, và $F(D_n) = \langle r \rangle$.
:::

::: solution exr:gfit-direct-product
Nhóm $F(G) \times F(H)$ là một nhóm con chuẩn tắc lũy linh của $G \times H$, nên nó nằm trong $F(G \times H)$. Với bao hàm thức còn lại, cho $N = F(G \times H)$. Phép chiếu $G \times H \to G$ là toàn ánh. Vậy ảnh của $N$ là một nhóm con chuẩn tắc lũy linh của $G$, và nó nằm trong $F(G)$. Tương tự, ảnh trong $H$ nằm trong $F(H)$. Do đó $N \le F(G) \times F(H)$.
:::

::: solution exr:gfit-two-core
$p$-nhóm con Sylow của $F(G)$ là $O_p(G)$. Vậy theo @exr:gfit-direct-product, ta có $O_p(G \times H) = O_p(G) \times O_p(H)$. Bây giờ $O_2(S_4) = V_4$, $O_3(S_4) = 1$, $O_2(S_3) = 1$ và $O_3(S_3) = A_3$. Do đó $O_2(S_4 \times S_3) = V_4 \times 1$ có cấp 4, và $O_3(S_4 \times S_3) = 1 \times A_3$ có cấp 3. Nhóm con Fitting có cấp 12.
:::

::: solution exr:gfit-not-quasisimple
Tâm là $1 \times \mathbb{Z}/2$, và thương theo nó là $A_5$, một nhóm đơn. Nhưng $[G, G] = A_5 \times 1 \ne G$, nên $G$ không hoàn hảo.

Nhóm con chuẩn tắc $A_5 \times 1$ là đơn và không abel, nên nó là một thành phần. Một thành phần khác sẽ giao hoán với nó và do đó nằm trong nhóm abel $1 \times \mathbb{Z}/2$. Vậy nó là thành phần duy nhất.
:::

::: solution exr:gfit-subnormal-nilpotent
Cho $S$ là lũy linh với một chuỗi $S = S_0 \trianglelefteq S_1 \trianglelefteq \dots \trianglelefteq S_m = G$. Ta chứng minh $S \le F(S_i)$ bằng quy nạp theo $i$. Với $i = 0$, ta có $F(S) = S$. Cho $S \le F(S_i)$ với $i < m$. Nhóm $F(S_i)$ đặc trưng trong $S_i$, và $S_i$ chuẩn tắc trong $S_{i+1}$. Vậy $F(S_i)$ là một nhóm con chuẩn tắc lũy linh của $S_{i+1}$ (@lem:prim-characteristic), và $S \le F(S_i) \le F(S_{i+1})$. Với $i = m$, ta được $S \le F(G)$.
:::

::: solution exr:gfit-star-quotients
1. Nếu $G$ giải được, thì mỗi thương $H$ giải được và không có thành phần nào. Vậy $F^*(H) = F(H)$.

   Với chiều ngược lại, ta quy nạp theo $|G|$. Nhóm $G = 1$ giải được. Cho $G \ne 1$. Theo @thm:gfit-bender, ta có $F^*(G) \ne 1$, nên $F(G) = F^*(G) \ne 1$. Mỗi thương của $G/F(G)$ là một thương của $G$, nên $G/F(G)$ giải được theo giả thiết quy nạp. Vì $F(G)$ cũng giải được, $G$ giải được (@thm:solv-closure).
2. Cho $V$ là nhóm gồm 25 phép tịnh tiến. Nó là một nhóm con chuẩn tắc abel, nên $V \le F(G)$. Một ánh xạ $v \mapsto Av + b$ giao hoán với phép tịnh tiến theo $w$ khi và chỉ khi $Aw = w$. Nếu điều này đúng với mọi $w$, thì $A = I$. Vậy $C_G(V) = V$. Một thành phần của $G$ sẽ giao hoán với $F(G)$, do đó với $V$, và nó sẽ nằm trong $V$. Điều này không thể xảy ra vì $V$ là abel. Vậy $E(G) = 1$ và $F^*(G) = F(G)$. Thương $G/V \cong \mathrm{SL}_2(5)$ không giải được, nên $G$ không giải được.
:::

::: solution exr:gfit-cyclic
Cho $F = F(G)$. Nó là abel, nên $F \le C_G(F)$, và $C_G(F) \le F$ theo @thm:gfit-solvable. Vậy $C_G(F) = F$, và $G/F$ nhúng vào $\operatorname{Aut}(F)$ theo @eq:gfit-action. Nhóm tự đẳng cấu của một nhóm cyclic là abel (@prop:hom-aut-cyclic). Vậy $G/F$ là abel, và $G' \le F$ là cyclic.
:::

::: solution exr:gfit-perfect-center
Cho $W/Z(G)$ là tâm của $G/Z(G)$. Khi đó $[G, W] = [W, G] \le Z(G)$, và do đó
$$
[[G, W], G] = 1 \quad \text{và} \quad [[W, G], G] = 1 .
$$ {#eq:gfit-perfect-center}
Theo @lem:pgrp-three-subgroups, ta được $[[G, G], W] = 1$. Vì $[G, G] = G$, nhóm $W$ nằm trong tâm của $G$. Vậy $W = Z(G)$.
:::

::: solution exr:gfit-wreath
Cho $B = T_1 \times \dots \times T_k$ là nhóm cơ sở của $W = T \wr S_k$. Mỗi $T_i$ chuẩn tắc trong $B$, và $B$ chuẩn tắc trong $W$. Vậy các nhóm đơn $T_i$ là các thành phần.

Cho $K$ là một thành phần khác. Theo @thm:gfit-layer, nó giao hoán với mỗi $T_i$, nên $K \le C_W(B)$. Một phần tử $b\sigma$ với $b \in B$ và $\sigma \ne 1$ biến một $T_i$ nào đó thành một nhân tử khác, nên có phần tử của $B$ không giao hoán với nó. Do đó $C_W(B) = Z(B) = 1$ và $K = 1$, mâu thuẫn.

Vậy $E(W) = B$. Nhóm $F(W)$ giao hoán với $E(W)$ theo @eq:gfit-ef, nên $F(W) \le C_W(B) = 1$. Do đó $F^*(W) = B$.
:::

::: solution exr:gfit-solvable-core
Một nhóm giải được là $p$-giải được. Nếu $O_{p'}(G) = 1$, thì phần 1 của @thm:gfit-hall-higman cho $C_G(O_p(G)) \le O_p(G)$.

Ngược lại, cho $C_G(O_p(G)) \le O_p(G)$. Các nhóm con chuẩn tắc $O_{p'}(G)$ và $O_p(G)$ có cấp nguyên tố cùng nhau, nên chúng có giao là $1$ và giao hoán với nhau (@lem:sdp-commute). Do đó $O_{p'}(G) \le C_G(O_p(G)) \le O_p(G)$, và $O_{p'}(G) = 1$.

Lập luận thứ hai không dùng rằng $G$ giải được, nên chiều này đúng với mọi nhóm hữu hạn. Chiều thứ nhất sai với $G = A_5$ và $p = 2$: cả $O_2(G)$ và $O_{2'}(G)$ đều là $1$, nhưng $C_G(1) = G$.
:::

::: solution exr:gfit-aut-a5
Phép liên hợp cho một đồng cấu $S_5 \to \operatorname{Aut}(A_5)$ với hạt nhân $C_{S_5}(A_5)$. Đây là một nhóm con chuẩn tắc của $S_5$ không chứa $A_5$, nên nó là $1$ theo @cor:alt-normal-sn.

Ánh xạ này là toàn ánh. Một phần tử cấp 3 trong $A_5$ là một 3-chu trình, vì hai 3-chu trình rời nhau cần sáu điểm. Vậy mỗi tự đẳng cấu $\alpha$ của $A_5$ biến các 3-chu trình thành các 3-chu trình. Theo phần 2 của @lem:gfit-transpositions, nó là phép liên hợp bởi một $g \in S_5$ nào đó. Nói riêng, $|\operatorname{Aut}(A_5)| = 120$.
:::

::: solution exr:gfit-normal-fitting
Nhóm $F(N)$ đặc trưng trong $N$, nên nó chuẩn tắc trong $G$ (@lem:prim-characteristic). Nó lũy linh, nên $F(N) \le N \cap F(G)$. Theo chiều kia, $N \cap F(G)$ là một nhóm con chuẩn tắc của $N$, và nó lũy linh vì là một nhóm con của $F(G)$. Vậy nó nằm trong $F(N)$.

Với $G = S_3$ và $H = \langle (1\ 2) \rangle$, ta có $F(H) = H$, nhưng $H \cap F(G) = H \cap A_3 = 1$.
:::

::: solution exr:gfit-s6-classes
1. Ta viết một lớp bằng các độ dài lớn hơn 1 của các chu trình.

   | Kiểu | Cấp | Cỡ | Kiểu | Cấp | Cỡ |
   | --- | --- | --- | --- | --- | --- |
   | $()$ | 1 | 1 | $(4)$ | 4 | 90 |
   | $(2)$ | 2 | 15 | $(4, 2)$ | 4 | 90 |
   | $(2, 2)$ | 2 | 45 | $(5)$ | 5 | 144 |
   | $(2, 2, 2)$ | 2 | 15 | $(6)$ | 6 | 120 |
   | $(3)$ | 3 | 40 | $(3, 2)$ | 6 | 120 |
   | $(3, 3)$ | 3 | 40 | | | |

   Một tự đẳng cấu giữ nguyên cấp của một phần tử và cỡ của một lớp. Vậy chỉ có thể đổi chỗ $(2)$ với $(2, 2, 2)$, $(3)$ với $(3, 3)$, $(4)$ với $(4, 2)$, $(6)$ với $(3, 2)$. Nhưng $\varphi$ biến nhóm con duy nhất $A_6$ có chỉ số 2 thành chính nó, nên nó giữ nguyên dấu. Các 4-chu trình là lẻ, còn các phần tử kiểu $(4, 2)$ là chẵn. Vậy còn lại ba cặp.
2. Theo @thm:gfit-s6, hai lớp của cặp thứ nhất được đổi chỗ.

   Giả sử $\varphi$ biến các 3-chu trình thành các 3-chu trình. Theo phần 2 của @lem:gfit-transpositions, có một $g \in S_6$ sao cho $\varphi(x) = gxg^{-1}$ với mọi $x \in A_6$. Cho $\psi(s) = g^{-1}\varphi(s)g$, nên $\psi$ là phép đồng nhất trên $A_6$. Với $s \in S_6$ và $x \in A_6$, ta được $\psi(s)x\psi(s)^{-1} = \psi(sxs^{-1}) = sxs^{-1}$. Vậy $s^{-1}\psi(s)$ giao hoán với mọi phần tử của $A_6$, và nó là $1$. Do đó $\varphi$ là phép liên hợp bởi $g$, nhưng $\varphi$ không phải là tự đẳng cấu trong. Vậy hai lớp của cặp thứ hai được đổi chỗ.

   Cho $c$ là một 6-chu trình. Khi đó $c^3$ có kiểu $(2, 2, 2)$, nên $\varphi(c)^3 = \varphi(c^3)$ là một chuyển vị. Lập phương của một 6-chu trình không phải là một chuyển vị. Vậy $\varphi(c)$ là một phần tử cấp 6 của kiểu kia $(3, 2)$.
:::

::: solution exr:gfit-all-subnormal
Cho $P$ là một nhóm con Sylow của $G$, và giả sử $N_G(P) \ne G$. Nhóm con $N_G(P)$ là á chuẩn tắc và thực sự, nên nó nằm trong một nhóm con chuẩn tắc thực sự $M$ của $G$. Khi đó $P \le M$ là một nhóm con Sylow của $M$. Lập luận Frattini (@prop:syl-frattini) cho $G = M \cdot N_G(P) = M$, mâu thuẫn. Vậy mỗi nhóm con Sylow đều chuẩn tắc, và $G$ lũy linh theo @thm:solv-finite-nilpotent.
:::

::: solution exr:gfit-involutions
1. Cho $x \in K$. Với mỗi $g \in G$, nhóm $\langle x, gxg^{-1} \rangle$ là một 2-nhóm, nên nó lũy linh. Theo @thm:gfit-baer, ta có $x \in F(G)$. 2-nhóm con Sylow của $F(G)$ là $O_2(G)$, và nó chứa mọi phần tử cấp 2 của $F(G)$. Vậy $K \subseteq O_2(G)$. Vì $K$ sinh ra $G$, ta được $G = O_2(G)$.
2. Cho $x, y \in K$ với $x \ne y$, và cho $z = xy$ có cấp $m$. Khi đó $xzx^{-1} = yx = z^{-1}$. Vậy $\langle z \rangle$ chuẩn tắc trong $\langle x, y \rangle = \langle z, x \rangle$, và cấp của nhóm này là ước của $2m$. Nếu $m$ là một lũy thừa của 2, thì nhóm này là một 2-nhóm, và ta có thể dùng phần 1. Với $x = y$, nhóm này có cấp 2.
:::

::: solution exr:gfit-complete
Cho $I = \operatorname{Inn}(T) \cong T$. Nhóm $A$ là hầu đơn, nên $F^*(A) = I$ theo @prop:gfit-almost-simple. Theo @thm:gfit-bender, $C_A(I) \le I$, nên $C_A(I) = Z(I) = 1$. Nói riêng, $Z(A) = 1$.

Cho $\beta$ là một tự đẳng cấu của $A$. Nó biến nhóm con đặc trưng $F^*(A) = I$ thành chính nó. Vì $t \mapsto c_t$ là một đẳng cấu từ $T$ đến $I$, có một $\alpha \in \operatorname{Aut}(T) = A$ sao cho $\beta(c_t) = c_{\alpha(t)}$ với mọi $t \in T$. Theo @eq:gfit-inner-conjugate, đây là $\alpha c_t \alpha^{-1}$.

Cho $\psi(a) = \alpha^{-1}\beta(a)\alpha$ với $a \in A$. Đây là một tự đẳng cấu của $A$ và là phép đồng nhất trên $I$. Với $a \in A$ và $i \in I$, ta có $aia^{-1} \in I$, nên $\psi(a)i\psi(a)^{-1} = \psi(aia^{-1}) = aia^{-1}$. Do đó $a^{-1}\psi(a)$ giao hoán với mọi phần tử của $I$, và nó là $1$. Vậy $\psi$ là phép đồng nhất, và $\beta$ là phép liên hợp bởi $\alpha$.
:::

::: solution exr:gfit-transitive-six
Một cách làm là xây dựng mọi nhóm con từ các nhóm con cyclic. Bắt đầu với $1$, và thêm vào mỗi nhóm con $H$ đã tìm được một phần tử $x$ nữa. Giữ lại một nhóm con từ mỗi lớp liên hợp. Cách này cho 56 lớp các nhóm con của $S_6$, và 16 lớp trong số đó gồm các nhóm bắc cầu. Phép kiểm thử `TestTransitiveSix` trong gói `fitting` tìm ra danh sách sau:

| $\lvert G \rvert$ | $\lvert F(G) \rvert$ | $\lvert F^*(G) \rvert$ | Số nhóm |
| --- | --- | --- | --- |
| 6 | 3 | 3 | 1 |
| 6 | 6 | 6 | 1 |
| 12 | 4 | 4 | 1 |
| 12 | 6 | 6 | 1 |
| 18 | 9 | 9 | 1 |
| 24 | 4 | 4 | 2 |
| 24 | 8 | 8 | 1 |
| 36 | 9 | 9 | 2 |
| 48 | 8 | 8 | 1 |
| 60 | 1 | 60 | 1 |
| 72 | 9 | 9 | 1 |
| 120 | 1 | 60 | 1 |
| 360 | 1 | 360 | 1 |
| 720 | 1 | 360 | 1 |

Trong bốn hàng, $F(G) = 1$. Khi đó $F^*(G)$ là một tích của các nhóm đơn không abel, và cấp 60 hoặc 360 của nó chỉ cho phép một nhân tử. Vậy bốn nhóm này là hầu đơn theo @prop:gfit-almost-simple. Mười hai nhóm còn lại có $F(G) \ne 1$ và không phải là hầu đơn.
:::

::: solution exr:gfit-lean
1. Các cấp 4 và 9 nguyên tố cùng nhau, nên $M \cap N = 1$ và $|MN| = 36$. Vậy $G = MN$ là tích của hai nhóm con chuẩn tắc lũy linh, và nó lũy linh theo @thm:gfit-fitting. Trong trường hợp này ta không cần định lý tổng quát: $M$ và $N$ giao hoán với nhau, nên $G \cong M \times N$.
2. Chứng minh trong Lean đi theo cách thứ hai này.

```lean
import Mathlib

/-- A group of order 36 with normal subgroups of orders 4 and 9 is nilpotent. -/
theorem nilpotent_of_card_36 {G : Type*} [Group G] [Finite G]
    (h : Nat.card G = 36) (M N : Subgroup G) [M.Normal] [N.Normal]
    (hM : Nat.card M = 4) (hN : Nat.card N = 9) : Group.IsNilpotent G := by
  -- M and N are a 2-group and a 3-group, so they are nilpotent.
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have : Group.IsNilpotent M :=
    (IsPGroup.of_card (n := 2) (by rw [hM]; norm_num) : IsPGroup 2 M).isNilpotent
  have : Group.IsNilpotent N :=
    (IsPGroup.of_card (n := 2) (by rw [hN]; norm_num) : IsPGroup 3 N).isNilpotent
  -- The orders are coprime, so M and N meet in 1 and commute.
  have hc : M.IsComplement' N :=
    Subgroup.isComplement'_of_coprime (by rw [hM, hN, h]) (by rw [hM, hN]; decide)
  have hcomm : ∀ (m : M) (n : N), Commute (m : G) (n : G) := fun m n =>
    Subgroup.commute_of_normal_of_disjoint M N inferInstance inferInstance
      hc.disjoint m n m.2 n.2
  -- So (m, n) ↦ mn is a homomorphism of M × N onto G.
  let f : M × N →* G := MonoidHom.noncommCoprod M.subtype N.subtype hcomm
  refine Group.nilpotent_of_surjective f fun g => ?_
  obtain ⟨p, hp⟩ := hc.surjective g
  exact ⟨p, hp⟩
```
:::
