---
title: "Lời giải"
source: content/A15-finite-group-theory/10-onan-scott/solutions.md
source_hash: "64f8712e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:onan-opening
1. Không. Năm hàng là các khối, vì một phần tử $(a, b)$ gửi hàng $i$ tới hàng $a(i)$.
2. Không, vì $|A_5 \times A_5| = 3600 > 1200$.
3. Các lũy thừa nguyên tố: 2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27 và 29.
:::

::: answer chk:onan-socle
1. Chỉ có $1$ và $V_4$. Nhóm con ổn định $S_3$ hoán vị bắc cầu ba phần tử cấp 2.
2. Mọi nhóm con chứa $G_x$ là $G_x$-bất biến. Vậy phần 2 nói rằng $A_{n-1}$ là một nhóm con tối đại của $A_n$, và đây lại là @cor:prim-maximal.
3. $|\operatorname{Aut}(A_5)|^2 \cdot 2 = 120^2 \cdot 2 = 28800$.
:::

::: answer chk:onan-subdirect
1. Có hai nhóm. Các thương chung của $\mathbb{Z}/4$ và $\mathbb{Z}/6$ là $1$ và $\mathbb{Z}/2$. Chúng cho cả tích và nhóm gồm các cặp $(a, b)$ với $a \equiv b \pmod 2$.
2. Hai khối, $\{1, 3\}$ và $\{2, 4, 5\}$.
3. Không. Hai nhóm này đơn và không đẳng cấu với nhau.
:::

::: answer chk:onan-affine
1. Có 6 nhóm bậc 13, một nhóm cho mỗi ước của 12. Có 2 nhóm bậc 4, đó là $A_4$ và $S_4$, vì các nhóm con bất khả quy của $\mathrm{GL}_2(2) \cong S_3$ có các cấp 3 và 6.
2. Nhóm $S_3 \times S_2$ cấp 12.
3. Các bậc là 5, 6 và 10.
:::

::: answer chk:onan-diagonal
1. Đó là 60, vì $|T| \ge 60$ và $k \ge 2$.
2. Phân hoạch $\{1, 3\}$, $\{2, 4\}$, nếu nhóm đỉnh được sinh bởi $(1\ 2\ 3\ 4)$.
3. $360^2 \cdot 4 \cdot 2 = 1036800$.
:::

::: answer chk:onan-product
1. Bậc là 125. Nhóm con ổn định $S_4 \wr S_3$ có cấp $24^3 \cdot 6 = 82944$.
2. $D_5$ nguyên thủy trên 5 điểm và không chính quy, và $S_2$ bắc cầu trên hai tọa độ. Các phép quay cho một nhóm con chuẩn tắc abel $(\mathbb{Z}/5)^2$, nên kiểu là kiểu afin.
3. Kiểu afin. Nếu $V = \operatorname{Soc}(H)$, thì $V \times V$ là một nhóm con chuẩn tắc abel của nhóm nguyên thủy $H \wr S_2$.
:::

::: answer chk:onan-twisted
1. Đồng cấu $S_5 \to \operatorname{Aut}(A_5)$, $g \mapsto c_g$, mở rộng $\varphi$. Theo phần 2 của @thm:onan-twisted, tác động không nguyên thủy.
2. Không. Nó nằm trong nhóm con ổn định của một điểm, nhóm này đẳng cấu với $A_6$.
3. Ở Bước 1, qua @lem:onan-maximal-invariant, và Bước 2 dùng Bước 1. Bước 3 dùng $C_G(N) = 1$, điều đã được chứng minh cho các nhóm nguyên thủy. Những dòng đầu của chứng minh cũng dùng giả thiết này: chỉ có một nhóm con chuẩn tắc tối tiểu, nên $G$ hoán vị bắc cầu các nhân tử.
:::

::: answer chk:onan-theorem
1. Với 60: kiểu hầu đơn và kiểu đường chéo. Với 49: kiểu afin, kiểu hầu đơn và kiểu tích, chẳng hạn $S_7 \wr S_2$.
2. Ta có $k = 4$ và $|N_x| = 60^4/60^2 = 60^2$. Số này khác 1 và khác 60, nên kiểu là kiểu tích. Với $l = 4$, bậc sẽ là một lũy thừa bậc bốn, mà 3600 không phải là lũy thừa bậc bốn. Vậy $l = 2$ và $m = 2$.
3. Chỉ kiểu afin, vì trong các kiểu khác đế không giải được.
:::

::: answer chk:onan-uses
1. $S_1 \times S_6$, $S_2 \times S_5$, $S_3 \times S_4$ và $\mathrm{AGL}_1(7)$.
2. Kiểu HS.
3. Nó tựa nguyên thủy. Các nhóm con chuẩn tắc duy nhất khác $1$ là $A_5$ và $S_5$, và $A_5C = S_5$, nên $A_5$ bắc cầu. Nó không nguyên thủy, vì $C < S_2 \times S_3 < S_5$.
:::

## Bài tập

::: solution exr:onan-natural-types
1. Với $n = 2, 3, 4$, kiểu là kiểu afin, với các đế $S_2$, $A_3$ và $V_4$. Với $n \ge 5$, đế là $A_n$, và kiểu là kiểu hầu đơn.
2. Nhóm này 2-bắc cầu theo @prop:prim-pgl2, nên nó nguyên thủy. Bậc 8 nhỏ hơn 60, nên kiểu đường chéo và kiểu tích vòng hoa xoắn là không thể. Nếu $8 = |Y|^l$ với $l \ge 2$, thì $|Y| = 2$, nhưng kiểu tích cần $|Y| \ge 5$. Giả sử kiểu là kiểu afin. Khi đó nhóm con ổn định của một điểm tác động như một nhóm các ánh xạ tuyến tính của $\mathbb{F}_2^3$. Ánh xạ $x \mapsto -x$ có cấp 2 và giữ cố định các điểm $0$ và $\infty$, và không giữ cố định điểm nào khác, vì $2x = 0$ chỉ với $x = 0$. Cho $A$ là một ánh xạ tuyến tính của $\mathbb{F}_2^3$ với $A^2 = 1$. Khi đó $(A - 1)^2 = 0$, nên ảnh của $A - 1$ nằm trong hạt nhân của nó, và hạt nhân có số chiều ít nhất là 2. Vậy $A$ giữ cố định ít nhất 4 vectơ, một mâu thuẫn. Do đó kiểu là kiểu hầu đơn.
:::

::: solution exr:onan-two-minimal-sixty
Theo @thm:prim-two-minimal, một nhóm con chuẩn tắc tối tiểu $M$ chính quy và không abel. Vậy $|X| = |M| \ge 60$ theo @prop:syl-not-simple. Cho $|X| = 60$. Khi đó $M$ là nhóm đơn cấp 60, và $M \cong A_5$ theo @thm:tnsf-below-168. Theo @prop:onan-two-minimal và Trường hợp C1 trong chứng minh của @thm:onan-scott, $G$ nằm giữa $T^2$ và $W(T, 2)$ với $T = A_5$. Cả hai nhân tử đều chuẩn tắc trong $G$, nên nhóm đỉnh là $1$. Trong bảng của @ex:onan-a5-sixty, có đúng hai nhóm có tính chất này, với các cấp 3600 và 7200.
:::

::: solution exr:onan-cube-degree
Bậc là $m^3$, cấp là $6h^3$, và nhóm con ổn định của một điểm có cấp $6(h/m)^3$. Với $m = 2$, nhóm bắc cầu duy nhất là chính quy. Với $m = 3$, nhóm $S_3$ nguyên thủy và không chính quy. Vậy bậc nhỏ nhất là 27.
:::

::: solution exr:onan-solvable
Trong mọi kiểu trừ kiểu afin, đế chứa một nhóm đơn không abel. Một nhóm giải được không có nhóm con nào như thế (@thm:solv-closure). Với bậc 4, nhóm lớn nhất là $S_4$ cấp 24. Với bậc 7, đó là $\mathrm{AGL}_1(7)$ cấp 42, vì một nhóm kiểu afin bậc 7 nằm trong nó.
:::

::: solution exr:onan-goursat-count
Cho $D$ có ảnh qua hai phép chiếu lần lượt là các nhóm con $A$ và $B$ của $S_3$. Theo bổ đề, $D$ được cho bởi $A_0 \trianglelefteq A$, $B_0 \trianglelefteq B$ và một đẳng cấu $\theta \colon A/A_0 \to B/B_0$. Ta đếm theo thương $Q = A/A_0$. Nhóm $S_3$ có sáu nhóm con: $1$, ba nhóm cấp 2, $A_3$ và $S_3$.

- Với $Q = 1$, có 6 cặp $(A, A_0)$, nên có $6 \cdot 6 = 36$ nhóm.
- Với $Q \cong \mathbb{Z}/2$, có 4 cặp, gồm ba cặp với $|A| = 2$ và cặp $(S_3, A_3)$. Có đúng một đẳng cấu, nên có $4 \cdot 4 = 16$ nhóm.
- Với $Q \cong \mathbb{Z}/3$, có cặp $(A_3, 1)$, với 2 đẳng cấu, nên có 2 nhóm.
- Với $Q \cong S_3$, có cặp $(S_3, 1)$, với $|\operatorname{Aut}(S_3)| = 6$ đẳng cấu, nên có 6 nhóm.

Tổng là 60. Phép kiểm thử `TestGoursat` tìm thấy cùng con số đó. Các tích trực tiếp con của $S_3$ và $S_3$ có $A = B = S_3$. Có $1 + 1 + 6 = 8$ nhóm như thế.
:::

::: solution exr:onan-normal-products
Cho $R$ chuẩn tắc trong $N$, và cho $I$ là tập mọi $i$ sao cho có một phần tử nào đó của $R$ có tọa độ $r_i \ne 1$. Khi đó $R \le \prod_{i \in I} T_i$. Cho $i \in I$, và cho $r \in R$ có $r_i \ne 1$. Tâm của $T_i$ là $1$, nên có $t \in T_i$ với $[t, r_i] \ne 1$. Phần tử $[t, r] = (trt^{-1})r^{-1}$ nằm trong $R$. Tọa độ của nó ở vị trí $i$ là $[t, r_i]$, và các tọa độ khác là $1$. Vậy $R \cap T_i \ne 1$. Nhóm này chuẩn tắc trong nhóm đơn $T_i$, nên $T_i \le R$. Do đó $R = \prod_{i \in I} T_i$.

Trong $(\mathbb{Z}/p)^2$, mọi hoán tử là $1$. Nhóm con chéo là một nhóm con chuẩn tắc không phải là tích của các nhân tử.
:::

::: solution exr:onan-lattice-graph
Cho $x = (y, y)$. Nhóm con ổn định của nó là $S_{m-1} \wr S_2$. Các quỹ đạo là $\{x\}$, $2(m-1)$ điểm có đúng một tọa độ là $y$, và $(m-1)^2$ điểm không có tọa độ nào là $y$. Vậy hạng là 3. Trong đồ thị thứ nhất, hai điểm được nối nếu chúng khác nhau ở đúng một tọa độ. Đồ thị này liên thông, vì ta có thể thay đổi lần lượt từng tọa độ. Trong đồ thị thứ hai, hai điểm được nối nếu chúng khác nhau ở cả hai tọa độ. Cho $m \ge 3$, và cho $(i, j)$ và $(i', j)$ là hai điểm với $i \ne i'$. Chọn $i''$ khác $i$ và $i'$, và $j'' \ne j$. Khi đó $(i'', j'')$ được nối với cả hai điểm. Điều tương tự đúng với các điểm khác nhau ở tọa độ thứ hai. Vậy đồ thị thứ hai liên thông với $m \ge 3$, và nhóm là nguyên thủy. Với $m = 2$, đồ thị có hai cạnh, một cạnh từ $(1, 1)$ tới $(2, 2)$ và một cạnh từ $(1, 2)$ tới $(2, 1)$. Nó không liên thông, và nhóm không nguyên thủy.
:::

::: solution exr:onan-cube-corners
Ta viết các đỉnh là $(y_1, y_2, y_3)$ với các tọa độ 0 và 1. Nhóm con ổn định của $o = (0, 0, 0)$ là $S_3$, nhóm này hoán vị các tọa độ. Các quỹ đạo của nó có các cỡ 1, 3, 3, 1: đó là các đỉnh có 0, 1, 2 và 3 tọa độ bằng 1. Một khối chứa $o$ là một hợp của các quỹ đạo, và cỡ của nó chia hết 8. Vậy một khối khác $\{o\}$ và khác cả tập có một trong ba dạng.

- $\{o, (1, 1, 1)\}$. Đây là một khối. Hệ khối gồm bốn cặp đỉnh đối diện.
- $o$ và các đỉnh có hai tọa độ bằng 1. Đây là một khối. Hệ khối gồm hai tập: các đỉnh có tổng chẵn và các đỉnh có tổng lẻ.
- $o$ và các đỉnh có một tọa độ bằng 1. Đây không phải là một khối: phép đổi tọa độ thứ nhất biến tập này thành $\{(1,0,0), (0,0,0), (1,1,0), (1,0,1)\}$, tập này giao với tập ban đầu nhưng không bằng nó.

Vậy có đúng hai hệ khối ngoài các hệ khối tầm thường.
:::

::: solution exr:onan-two-transitive
Cho $G$ là 2-bắc cầu, nên nó nguyên thủy. Ta loại trừ ba kiểu. Trong mỗi trường hợp, ta tìm hai điểm khác $x$ sao cho không phần tử nào của $G_x$ biến điểm thứ nhất thành điểm thứ hai.

*Kiểu tích.* $G$ nằm trong $\operatorname{Sym}(Y) \wr S_l$ với $l \ge 2$. Nhóm này giữ nguyên số tọa độ mà tại đó hai điểm của $Y^l$ khác nhau. Số này có thể là 1 hoặc 2.

Với hai kiểu còn lại, ta dùng việc $|T|$ có hai ước nguyên tố khác nhau, vì một nhóm có cấp là lũy thừa của một số nguyên tố không thể vừa không abel vừa đơn. Vậy $T$ có các phần tử $t$ và $u$ có cấp là hai số nguyên tố khác nhau.

*Kiểu tích vòng hoa xoắn.* Đế $N$ chính quy, và ta đồng nhất $X$ với $N$ và $x$ với $1$. Khi đó $G_x$ tác động lên $N$ bằng các tự đẳng cấu, và chúng giữ nguyên cấp của các phần tử.

*Kiểu đường chéo.* Cho $x = [1, \dots, 1]$. Giả sử $(a, \sigma) \in \operatorname{Aut}(T) \times S_k$ biến $[t, 1, \dots, 1]$ thành $[u, 1, \dots, 1]$. Điểm thứ nhất đi tới điểm có $a(t)$ ở vị trí $j = \sigma(1)$ và $1$ ở các vị trí khác. Vậy có $s \in T$ sao cho $us, s, \dots, s$ là các tọa độ này. Nếu $j = 1$, thì $s = 1$ và $u = a(t)$. Cho $j \ne 1$. Khi đó $s = a(t)$ và $us = 1$, nên $u = a(t)^{-1}$. Trong cả hai trường hợp, $t$ và $u$ có cùng cấp, một mâu thuẫn.
:::

::: solution exr:onan-squarefree
Trong kiểu tích, bậc là $|Y|^l$ với $l \ge 2$, và nó có ước chính phương. Trong kiểu đường chéo và kiểu tích vòng hoa xoắn, bậc là một lũy thừa của $|T|$. Nếu nó không có ước chính phương, thì $|T|$ cũng vậy, và mọi nhóm con Sylow của $T$ là cyclic. Theo @thm:tnsf-metacyclic, khi đó nhóm $T$ giải được, một mâu thuẫn. Trong kiểu afin, bậc là $p^d$, và nó không có ước chính phương chỉ khi $d = 1$. Còn lại kiểu hầu đơn.
:::

::: solution exr:onan-degree-two-p
Số $2p$ không có ước chính phương và không phải là số nguyên tố. Theo @exr:onan-squarefree, kiểu là kiểu hầu đơn. Vậy đế là một nhóm đơn không abel, và $G$ không giải được. Với $p = 2$, điều này sai: $S_4$ và $A_4$ nguyên thủy bậc 4 và giải được.
:::

::: solution exr:onan-diagonal-stabilizer
1. Điểm $t \in T$ là $[t, 1]$. Phần tử $(a, 1)$ gửi nó tới $[a(t), 1]$. Khi thêm phép đổi chỗ hai tọa độ, nó đi tới $[1, a(t)] = [a(t)^{-1}, 1] = [a(t^{-1}), 1]$.
2. Hạng là số quỹ đạo. Với $A_5$, các quỹ đạo được cho bởi các cấp 1, 2, 3 và 5. Hai lớp các phần tử cấp 5 bị $(1\ 2)$ đổi chỗ. Vậy hạng là 4. Trong $A_6$, các phần tử có các cấp 1, 2, 3, 4 và 5. Các phần tử cấp 2 tạo thành một lớp của $S_6$, các phần tử cấp 4 cũng vậy, và các phần tử cấp 5 cũng vậy. Các 3-chu trình và các tích của hai 3-chu trình bị một tự đẳng cấu đổi chỗ (@ex:gfit-a6). Vậy $\operatorname{Aut}(A_6)$ có năm quỹ đạo, và hạng là 5.
3. Cấp là $60^3 \cdot 2 \cdot 6 = 2592000$. Nhóm con ổn định của một điểm có cấp $120 \cdot 6 = 720$.
:::

::: solution exr:onan-socle-five
Cho $N = T_1 \times T_2$ với $T = A_5$ và $k = 2$. Theo @thm:onan-scott, kiểu là kiểu đường chéo, kiểu tích hoặc kiểu tích vòng hoa xoắn.

*Kiểu đường chéo.* Có năm nhóm bậc 60 theo @ex:onan-a5-sixty.

*Kiểu tích vòng hoa xoắn.* Điều này không thể xảy ra. Chứng minh của @prop:onan-inner chỉ dùng giả thuyết cho nhóm $T$ của đế. Với $T = A_5$, giả thuyết đúng, vì $\operatorname{Out}(A_5)$ có cấp 2 (@thm:gfit-aut-symmetric, @exr:gfit-aut-a5). Vậy một đế chính quy sẽ có $k \ge 6$.

*Kiểu tích.* Ở đây $l = 2$ và $m = 1$. Nhóm $H$ là $A_5$ hoặc $S_5$, và nó tác động lên các lớp kề của một nhóm con tối đại $Q$ với $A_5 \not\le Q$. Ta cần $S = Q \cap A_5$. Một nhóm nguyên thủy kiểu hầu đơn bậc 5 có ít nhất 60 phần tử, nên nó chứa $A_5$. Vậy theo @cor:onan-maximal-symmetric, $Q$ liên hợp với $H \cap S_4$, $H \cap (S_2 \times S_3)$ hoặc $H \cap \mathrm{AGL}_1(5)$. Do đó $S$ là $A_4$, một nhóm cấp 6 hoặc $D_5$. Vậy $|Y|$ là 5, 10 hoặc 6, và bậc tương ứng là 25, 100 hoặc 36.

Cố định một trong ba tác động này. Nhóm $N_x = S \times S$ có cùng $S$ cho $T_1$ và $T_2$. Cho $M = S_5 \wr S_2$ tác động lên $Y^2$. Nó chuẩn hóa $N$. Chuẩn hóa tử của $N$ trong $\operatorname{Sym}(Y^2)$ nhúng vào $\operatorname{Aut}(N) \cong S_5 \wr S_2$, vì tâm hóa tử của $N$ là $1$: theo @thm:prim-centralizer, nó đẳng cấu với $N_N(S \times S)/(S \times S)$, và $S$ là chuẩn hóa tử của chính nó trong $A_5$. Vậy $M$ là chuẩn hóa tử đó. Các nhóm $G$ của ta là các nhóm nguyên thủy với $N \le G \le M$, sai khác phép liên hợp trong $M$. Nhóm thương $M/N$ là $\mathbb{Z}/2 \wr S_2 \cong D_4$. Nhóm $G$ phải đổi chỗ $T_1$ và $T_2$, nên $G/N$ không nằm trong nhóm cơ sở $B = (\mathbb{Z}/2)^2$. Nhóm $D_4$ có các nhóm con sau không nằm trong $B$, sai khác phép liên hợp: một nhóm cấp 2, nhóm cyclic cấp 4, một nhóm cấp 4 nữa, và $D_4$. Vậy có nhiều nhất bốn nhóm.

Cả bốn nhóm đều nguyên thủy. Cho $J$ là một nhóm con $G_x$-bất biến của $N$ chứa $S \times S$ và lớn hơn nó. Khi đó nó chứa $(h_1, h_2)$ với, chẳng hạn, $h_1 \notin S$. Vì $h_1$ không chuẩn hóa $S$, có $u \in S$ với $h_1uh_1^{-1} \notin S$. Hoán tử của $(h_1, h_2)$ và $(u, 1)$ nằm trong $J \cap T_1$, nhưng không nằm trong $S$. Nhóm $S$ tối đại trong $A_5$, nên $T_1 \le J$. Vì $G_x$ đổi chỗ các nhân tử, $J = N$. Bây giờ hãy dùng @lem:onan-maximal-invariant.

Vậy có $5 + 3 \cdot 4 = 17$ nhóm: bốn nhóm cho mỗi bậc trong các bậc 25, 36 và 100, và năm nhóm cho bậc 60. Phép kiểm thử `TestProducts` xác nhận rằng mười hai nhóm kia là nguyên thủy.
:::

::: solution exr:onan-cyclic-regular
1. Giả sử $g = (h_1, \dots, h_l)\sigma$ là một chu trình có độ dài $m^l$.

*$\sigma$ là một $l$-chu trình.* Nếu không, có một tập $O$ gồm $j$ vị trí với $1 \le j < l$ và $\sigma(O) = O$. Khi đó $g$ tác động lên các điểm của $Y^O$ và lên các điểm của $Y^{O'}$ với phần bù $O'$. Cả hai tác động của $\langle g \rangle$ đều bắc cầu, nên $g$ tác động như các chu trình có độ dài $m^j$ và $m^{l-j}$. Cấp của $g$ là số lớn hơn trong hai số này. Số này nhỏ hơn $m^l$, một mâu thuẫn.

*Lũy thừa $g^l$.* Nó có dạng $(b_1, \dots, b_l)$. Vì $g$ giao hoán với $g^l$, ta được $b_{\sigma(i)} = h_{\sigma(i)}b_ih_{\sigma(i)}^{-1}$. Vậy mọi $b_i$ có cùng kiểu chu trình. Vì $g$ là một chu trình duy nhất, $g^l$ có nhiều nhất $l$ quỹ đạo trên $Y^l$. Giả sử $b_1$ có ít nhất hai quỹ đạo trên $Y$. Khi đó mỗi $b_i$ cũng vậy, và $g^l$ có ít nhất $2^l > l$ quỹ đạo, một mâu thuẫn. Vậy mọi $b_i$ là các $m$-chu trình. Khi đó $g^l$ có cấp $m$, và nó có ít nhất $m^l/m \ge 3^{l-1} > l$ quỹ đạo, lại là một mâu thuẫn.

2. Một nhóm kiểu tích nằm trong $\operatorname{Sym}(Y) \wr S_l$ với $|Y| \ge 5$ và $l \ge 2$, nên ta áp dụng được phần 1. Với kiểu tích vòng hoa xoắn, hãy đồng nhất $X$ với đế chính quy $T^k$, trong đó $k \ge 2$. Theo @thm:prim-holomorph và @thm:gfit-power, các phần tử của $G$ có dạng $(t_i) \mapsto (n_ia_i(t_{\sigma^{-1}(i)}))$ với $a_i \in \operatorname{Aut}(T)$. Vậy $G$ nằm trong $\operatorname{Sym}(T) \wr S_k$ với tác động tích, và ta áp dụng được phần 1 với $m = |T|$.

3. Nếu nhóm là 2-bắc cầu, hãy dùng @exr:onan-two-transitive. Nếu bậc là một số nguyên tố, hãy dùng @exr:onan-squarefree. Ta chỉ cần định lý đã thừa nhận cho kiểu đường chéo.
:::

::: solution exr:onan-trivial-twist
1. Với $\varphi$ tầm thường, điều kiện là $f(ab) = f(a)$ với $b \in L$. Vậy $f$ là hằng trên mỗi lớp kề $r_iL$, và $f \mapsto (f(r_1), \dots, f(r_k))$ là một đẳng cấu từ nhóm cơ sở đến $T^k$. Cho $a \in K$ và $ar_iL = r_jL$. Khi đó $a^{-1}r_j \in r_iL$, nên $(a \cdot f)(r_j) = f(a^{-1}r_j) = f(r_i)$. Vậy $a$ chuyển phần tử ở vị trí $i$ tới vị trí $j$.
2. Cho $N$ là nhóm cơ sở. Các hàm hằng tạo thành một nhóm con $J \cong T$ của $N$, và $K$ giao hoán với mọi phần tử của $J$. Nếu $k \ge 2$, thì $1 \ne J \ne N$, và $J$ là $K$-bất biến. Nếu $k = 1$, hãy lấy một nhóm con của $J = N$ khác $1$ và khác $N$. Trong cả hai trường hợp, $G$ không nguyên thủy theo phần 3 của @lem:onan-maximal-invariant.
:::

::: solution exr:onan-agl-maximal
*Nhóm này nằm trong $A_8$.* Phép tịnh tiến theo một vectơ $v \ne 0$ là tích của bốn chuyển vị, nên nó chẵn. Nhờ các phép biến đổi hàng, mỗi ma trận trong $\mathrm{GL}_3(2)$ là một tích của các ma trận $E$ cộng một tọa độ vào một tọa độ khác. Một ánh xạ $E$ như thế giữ cố định bốn vectơ có một tọa độ nhất định bằng 0, và nó đổi chỗ bốn vectơ còn lại theo từng cặp. Vậy nó cũng chẵn.

*Nó tối đại trong $A_8$.* Ta có $|\mathrm{AGL}_3(2)| = 8 \cdot 168 = 1344$, và chỉ số trong $A_8$ là $20160/1344 = 15$. Cho $J$ là một nhóm với $\mathrm{AGL}_3(2) < J < A_8$. Chỉ số của $J$ trong $A_8$ là một ước thực sự của 15, nên nó là 3 hoặc 5. Nhóm đơn $A_8$ tác động trung thành lên các lớp kề của $J$. Vậy $20160 \le 5!$, điều này sai.

Nó không tối đại trong $S_8$, vì $A_8$ nằm ở giữa.
:::

::: solution exr:onan-random-pairs
Chương trình `Small` có các phần tử sinh của mọi nhóm nguyên thủy thuộc các bậc từ 5 đến 12. Các số 11, 9, 8 và 6 cho các bậc từ 9 đến 12 phù hợp với [@oeisa000019], và `Find` cho các kiểu. Nhiệm vụ còn lại là xác định xem một liên hợp của một nhóm $P$ có chứa các hoán vị $a$ và $b$ không. Điều này có nghĩa là có $c, d \in P$ và $g \in S_n$ với $gag^{-1} = c$ và $gbg^{-1} = d$.

Thử mọi $g$ thì mất quá nhiều thời gian. Nhưng ta có thể đưa một cặp về một dạng chuẩn. Bắt đầu tại một điểm $x$ và đánh số các điểm theo thứ tự mà $a$ và $b$ đi tới chúng. Hai hoán vị, viết theo các số này, chỉ phụ thuộc vào cặp, sai khác phép liên hợp, và vào cách chọn $x$. Đoạn văn bản nhỏ nhất trên mọi $x$ trong một quỹ đạo mô tả quỹ đạo đó.

```go file=examples/A15/onan/pairs.go region=form
// follow numbers the points of the orbit of x under a and b in the order in
// which a and b reach them, and describes a and b in these numbers. It stops
// when the text differs from the start of want, if want is not empty.
func follow(a, b perm.Perm, x int, want []byte) (orbit []int, text []byte) {
    at := make([]int, len(a)) // the number of a point plus 1
    at[x] = 1
    orbit = append(orbit, x)
    for i := 0; i < len(orbit); i++ {
        for _, y := range [2]int{a[orbit[i]], b[orbit[i]]} {
            if at[y] == 0 {
                orbit = append(orbit, y)
                at[y] = len(orbit)
            }
            text = append(text, byte('A'+at[y]))
            if n := len(text); len(want) > 0 && (n > len(want) || text[n-1] != want[n-1]) {
                return orbit, nil
            }
        }
    }
    return orbit, text
}

// Form returns a text that is the same for the pairs (a, b) and (c, d) of
// permutations if and only if one g has gag^{-1} = c and gbg^{-1} = d. It
// keeps the smallest description of each orbit.
func Form(a, b perm.Perm) string {
    var orbits []string
    done := make([]bool, len(a))
    for x := range a {
        if done[x] {
            continue
        }
        orbit, best := follow(a, b, x, nil)
        for _, y := range orbit {
            done[y] = true
            if _, s := follow(a, b, y, nil); string(s) < string(best) {
                best = s
            }
        }
        orbits = append(orbits, string(best))
    }
    slices.Sort(orbits)
    return strings.Join(orbits, "|")
}
```

Kiểu dữ liệu `Finder` so sánh dạng của $(a, b)$ với dạng của các cặp $(c, d)$ trong $P$. Chỉ cần xét các cặp có cùng các kiểu chu trình, và $c$ chỉ chạy qua các phần tử đại diện của các lớp liên hợp của $P$. Bảng sau có kết quả cho 20000 cặp ngẫu nhiên bậc 8.

| Nhóm | Kiểu | Số cặp |
| --- | --- | --- |
| $\mathrm{AGL}_1(8)$ | kiểu afin | 9 |
| $\mathrm{A\Gamma L}_1(8)$ | kiểu afin | 69 |
| $\mathrm{AGL}_3(2)$ | kiểu afin | 572 |
| $\mathrm{PSL}_2(7)$ | kiểu hầu đơn | 38 |
| $\mathrm{PGL}_2(7)$ | kiểu hầu đơn | 168 |

Có một cách kiểm tra các số này. Cho $R$ là chuẩn hóa tử của $P$ trong $S_n$. Số liên hợp của $P$ là $n!/|R|$, và mỗi liên hợp chứa một cặp ngẫu nhiên với xác suất $(|P|/n!)^2$. Vậy số trung bình các liên hợp chứa cặp đó là $|P|^2/(|R| \, n!)$. Với $\mathrm{PGL}_2(7)$, số này là $336/40320 = 1/120$, tức là khoảng 167 trong số 20000 cặp. Với $\mathrm{AGL}_3(2)$, nó là $1/30$, tức là khoảng 667 cặp. Ở đây một số cặp nằm trong nhiều liên hợp, nên số cặp tìm thấy ít hơn.
:::

::: solution exr:onan-lean-goursat
1. Các nhóm $A_0$ và $B_0$ của @lem:onan-goursat chuẩn tắc, nên mỗi nhóm là tầm thường hoặc là cả nhân tử. Vì $A/A_0 \cong B/B_0$, có hai trường hợp. Hoặc $A_0 = A$ và $B_0 = B$, và khi đó $D = A \times B$. Hoặc $A_0 = 1$ và $B_0 = 1$, và khi đó $D$ là đồ thị của $\theta$.
2. Chứng minh trong Lean xét riêng các trường hợp $A_0 = A$ và $B_0 = B$, và không dùng đẳng cấu giữa các thương.

```lean
import Mathlib

/-- A subgroup of a product of two simple groups that maps onto both factors is
the whole product or the graph of an isomorphism. -/
theorem goursat_simple {A B : Type*} [Group A] [Group B] [IsSimpleGroup A]
    [IsSimpleGroup B] (D : Subgroup (A × B))
    (hA : Function.Surjective (Prod.fst ∘ D.subtype))
    (hB : Function.Surjective (Prod.snd ∘ D.subtype)) :
    D = ⊤ ∨ ∃ e : A ≃* B, D = e.toMonoidHom.graph := by
  -- `D.goursatFst` is the group A_0 of the lemma, and `D.goursatSnd` is B_0.
  have hA₀ : D.goursatFst.Normal := Subgroup.normal_goursatFst hA
  have hB₀ : D.goursatSnd.Normal := Subgroup.normal_goursatSnd hB
  rcases hA₀.eq_bot_or_eq_top with h | h
  · rcases hB₀.eq_bot_or_eq_top with h' | h'
    · -- Both are trivial, so both projections are injective.
      right
      refine Subgroup.exists_mulEquiv_eq_graph ⟨?_, hA⟩ ⟨?_, hB⟩
      · rintro ⟨⟨a, b⟩, hx⟩ ⟨⟨a', b'⟩, hy⟩ (rfl : a = a')
        have : b⁻¹ * b' ∈ D.goursatSnd := by
          simpa [Subgroup.mem_goursatSnd] using D.mul_mem (D.inv_mem hx) hy
        rw [h', Subgroup.mem_bot, inv_mul_eq_one] at this
        simp [this]
      · rintro ⟨⟨a, b⟩, hx⟩ ⟨⟨a', b'⟩, hy⟩ (rfl : b = b')
        have : a⁻¹ * a' ∈ D.goursatFst := by
          simpa [Subgroup.mem_goursatFst] using D.mul_mem (D.inv_mem hx) hy
        rw [h, Subgroup.mem_bot, inv_mul_eq_one] at this
        simp [this]
    · -- B_0 = B, so D contains 1 × B, and D is the whole product.
      left
      refine eq_top_iff.2 fun ⟨a, b⟩ _ => ?_
      obtain ⟨⟨⟨a', b'⟩, hx⟩, (rfl : a' = a)⟩ := hA a
      have : b'⁻¹ * b ∈ D.goursatSnd := h' ▸ Subgroup.mem_top _
      simpa using D.mul_mem hx (Subgroup.mem_goursatSnd.1 this)
  · left
    refine eq_top_iff.2 fun ⟨a, b⟩ _ => ?_
    obtain ⟨⟨⟨a', b'⟩, hx⟩, (rfl : b' = b)⟩ := hB b
    have : a'⁻¹ * a ∈ D.goursatFst := h ▸ Subgroup.mem_top _
    simpa using D.mul_mem hx (Subgroup.mem_goursatFst.1 this)
```
:::
