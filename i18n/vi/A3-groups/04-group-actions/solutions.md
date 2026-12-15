---
title: Lời giải
source: content/A3-groups/04-group-actions/solutions.md
source_hash: "bdfac493"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:act-actions
1. Nói chung là không. Nó cho $g \cdot (h \cdot x) = g^{-1}h^{-1}x = (hg)^{-1}x$, trong khi $(gh) \cdot x = (gh)^{-1} x = h^{-1}g^{-1}x$. Hai vế bằng nhau với mọi $g$ và $h$ chỉ khi $G$ abel.
2. $0 \cdot x = x$, và $j \cdot (k \cdot x) = x + k + j = (j + k) \cdot x$. Chỉ có $k = 0$ giữ cố định mọi $x$, nên hạt nhân là $\{0\}$.
3. $r \mapsto (1\ 2\ 3\ 4)$ và $s \mapsto (2\ 4)$.
4. Các đường chéo là $\{1, 3\}$ và $\{2, 4\}$. Phép quay $r$ hoán đổi chúng, còn $r^2$, $s = (2\ 4)$ và $r^2 s = (1\ 3)$ giữ nguyên từng đường chéo. Vậy hạt nhân là $\{e, r^2, s, r^2 s\}$, có cấp 4.
:::

::: answer chk:act-orbits
1. $\{1, 3\}$, $\{2, 4, 5\}$ và $\{6\}$.
2. Mỗi phép phản xạ qua một đường chéo giữ cố định hai đỉnh đối diện, nên $G_1 = \{e, s\}$ với $s = (2\ 4)$, và $G_2 = \{e, r^2 s\}$ với $r^2 s = (1\ 3)$. Vì $r \cdot 1 = 2$, phần 2 cho $G_2 = r G_1 r^{-1} = \{e, rsr^{-1}\}$, và thật vậy $rsr^{-1} = r^2 s$.
3. Có: các lũy thừa của $r$ đã đưa 1 tới mọi đỉnh. Tác động của $\langle r^2 \rangle$ không bắc cầu; các quỹ đạo của nó là $\{1, 3\}$ và $\{2, 4\}$.
:::

::: answer chk:act-orbit-stabilizer
1. $12/4 = 3$.
2. Quỹ đạo là tập cả 3 trục, vì các phép quay một phần tư vòng quanh các trục kia đưa trục thẳng đứng tới mỗi trục nằm ngang. Nhóm con ổn định gồm 4 phép quay quanh trục thẳng đứng, 2 phép quay nửa vòng quanh các trục mặt nằm ngang và 2 phép quay nửa vòng quanh các trục cạnh nằm ngang, tức là 8 phần tử, và $24 = 3 \cdot 8$.
3. Không. Quỹ đạo sẽ có 6 điểm, mà 6 không chia hết 8 (@cor:act-orbit-divides).
:::

::: answer chk:act-cayley
1. Cộng 2 đưa $0, 1, 2, 3$ tới $2, 3, 0, 1$, nên nó là $(1\ 3)(2\ 4)$.
2. Hạt nhân là giao của các liên hợp của $H$. Chúng là $\langle (1\ 2) \rangle$, $\langle (1\ 3) \rangle$ và $\langle (2\ 3) \rangle$, giao nhau tại $\{e\}$. Vậy tác động là trung thành, và $S_3$ tác động lên ba lớp kề của nó như toàn bộ $S_3$.
3. Chỉ số 2 là số nguyên tố nhỏ nhất chia hết 10, nên @cor:act-smallest-prime-index (hoặc @prop:hom-index-two) áp dụng được. Một nhóm con chỉ số 5 có cấp 2, và trong $D_5$ nhóm con $\{e, s\}$ không chuẩn tắc, vì $rsr^{-1} = r^2 s \neq s$.
:::

::: answer chk:act-class-equation
1. $Z(Q_8) = \{1, -1\}$, và các lớp khác là $\{i, -i\}$, $\{j, -j\}$ và $\{k, -k\}$. Vậy $8 = 2 + 2 + 2 + 2$.
2. $C_{D_4}(s) = \{e, r^2, s, r^2 s\}$, có chỉ số 2, và lớp của $s$ là $\{s, r^2 s\}$.
3. Không. Khi đó $G/Z(G)$ sẽ có cấp 3, nên nó cyclic, và $G$ sẽ abel (@exr:hom-center-cyclic-quotient). Nhưng khi đó $Z(G) = G$ có cấp 27.
4. Kích thước của mọi lớp chia hết cấp của nhóm, theo @prop:act-class-size, mà 3 không chia hết 10.
:::

::: answer chk:act-counting
1. $(16 + 2 + 4 + 2)/4 = 6$. Đây cũng là số đếm cho lưới, vì một phép quay một phần tư vòng của lưới di chuyển bốn ô theo một chu trình độ dài 4, giống như phép quay của một vòng cổ.
2. $(81 + 3 + 9 + 3)/4 = 96/4 = 24$.
3. Phần tử đơn vị có 4 chu trình trên các mặt. 8 phép quay một phần ba vòng quanh một trục đi qua một đỉnh và mặt đối diện có 2 chu trình. 3 phép quay nửa vòng quanh các trục đi qua trung điểm của hai cạnh đối diện có 2 chu trình. Vậy số đếm là $(16 + 8 \cdot 4 + 3 \cdot 4)/12 = 60/12 = 5$: số mặt đỏ, từ 0 đến 4, quyết định cách tô màu.
:::

::: answer chk:act-cauchy
1. Có, theo định lý Cauchy, vì 7 chia hết 35. Định lý Cauchy không giải quyết câu hỏi cho 35, vì 35 không phải số nguyên tố. Chương 5 chứng minh rằng mọi nhóm cấp 35 đều cyclic, nên câu trả lời là có.
2. Một quỹ đạo kích thước 2 là $\{(a, a^{-1}), (a^{-1}, a)\}$ với một phần tử $a$ thỏa $a \neq a^{-1}$, tức là một phần tử có cấp lớn hơn 2.
3. Một số lẻ, vì số đếm đồng dư với $-1$ modulo 2. Nhóm cyclic $\mathbb{Z}/10$ có 1 phần tử cấp 2, và $D_5$ có 5.
:::

## Bài tập

::: solution exr:act-orbits-examples
1. Các quỹ đạo là $\{1, 2, 3\}$, $\{4, 5\}$ và $\{6\}$. Nhóm có cấp 6, và $g^k$ giữ cố định 1 khi và chỉ khi $3 \mid k$, nên nhóm con ổn định là $\{e, g^3\} = \{e, (4\ 5)\}$. Khi đó $6 = 3 \cdot 2$.
2. Các quỹ đạo là các đường tròn tâm tại gốc tọa độ và chính gốc tọa độ. Nhóm con ổn định của $(1, 0)$ chỉ gồm phần tử đơn vị.
3. Các quỹ đạo là $\{0\}$ và $\mathbb{R}^2 \setminus \{0\}$. Nhóm con ổn định của $(1, 0)$ là tập các ma trận khả nghịch $\begin{pmatrix} 1 & b \\ 0 & d \end{pmatrix}$ với $d \neq 0$.
4. Một quỹ đạo, gồm cả bốn cạnh. Nhóm con ổn định của cạnh trên gồm phần tử đơn vị và phép phản xạ qua trục thẳng đứng, và $8 = 4 \cdot 2$.
:::

::: solution exr:act-classes-d4
$C_{D_4}(r) = \langle r \rangle$, có chỉ số 2; lớp của $r$ là $\{r, r^3\}$. $C_{D_4}(r^2) = D_4$, có chỉ số 1, vì $r^2$ nằm trong tâm. $C_{D_4}(s) = \{e, r^2, s, r^2 s\}$, có chỉ số 2; lớp của $s$ là $\{s, r^2 s\}$.
:::

::: solution exr:act-tetrahedron
Trên các đỉnh: quỹ đạo có 4 điểm. Nhóm con ổn định của một đỉnh gồm 3 phép quay quanh trục đi qua đỉnh đó và tâm của mặt đối diện, nên cấp là $4 \cdot 3 = 12$. Trên các mặt, phép đếm cũng như vậy, với cùng các trục. Trên các cạnh: quỹ đạo có 6 điểm. Nhóm con ổn định của một cạnh gồm phần tử đơn vị và phép quay nửa vòng quanh trục đi qua trung điểm của cạnh đó và trung điểm của cạnh đối diện. Vậy cấp là $6 \cdot 2 = 12$.
:::

::: solution exr:act-check-action
1. Là một tác động: $eA = A$ và $g(hA) = (gh)A$.
2. Là một tác động, như trong @pit:act-right-multiplication.
3. Là một tác động: $0$ không di chuyển gì, và di chuyển một đoạn $t$ rồi một đoạn $s$ là di chuyển một đoạn $s + t$.
4. Là một tác động: $s \cdot (t \cdot (x, y)) = (x + ty + sy, y) = (s + t) \cdot (x, y)$. Mỗi $t$ tác động bằng một phép trượt.
5. Là một tác động, vì $a^2 b^2 x = (ab)^2 x$ và $1^2 x = x$. Nó không trung thành: $-1$ tác động như ánh xạ đồng nhất, và hạt nhân là $\{1, -1\}$.
:::

::: solution exr:act-necklaces-count
$N(5, 3) = (3^5 + 4 \cdot 3)/5 = 255/5 = 51$, đúng là công thức cho số nguyên tố $(k^p + (p - 1)k)/p$. $N(6, 3) = (3^6 + 3 + 3^2 + 3^3 + 3^2 + 3)/6 = 780/6 = 130$.
:::

::: solution exr:act-cube-faces
1. Một phép quay khác phần tử đơn vị di chuyển một mặt nào đó, nên nó không giữ cố định cách tô màu nào có sáu màu khác nhau. Bổ đề Burnside cho $6!/24 = 720/24 = 30$.
2. Phần tử đơn vị giữ cố định $\binom{6}{3} = 20$ cách tô màu. Trong một cách tô màu được giữ cố định, các mặt đỏ là hợp của các chu trình, tổng cộng 3 mặt. Các phép quay một phần tư vòng có các chu trình kích thước $1, 1, 4$: không có. Các phép quay nửa vòng quanh trục mặt có $1, 1, 2, 2$: mỗi phép 4, tổng cộng 12. Các phép quay quanh trục đỉnh có $3, 3$: mỗi phép 2, tổng cộng 16. Các phép quay nửa vòng quanh trục cạnh có $2, 2, 2$: không có. Vậy số đếm là $(20 + 12 + 16)/24 = 2$: hoặc ba mặt đỏ gặp nhau tại một đỉnh, hoặc có hai mặt đỏ đối diện nhau.
:::

::: solution exr:act-normalizers-s4
$N(\langle (1\ 2\ 3) \rangle)$ là nhóm các hoán vị của $\{1, 2, 3\}$, có cấp 6, nên có $24/6 = 4$ liên hợp; chúng chứa 8 chu trình độ dài 3, mỗi liên hợp hai chu trình. $N(\langle (1\ 2\ 3\ 4) \rangle)$ là bản sao của $D_4$ sinh bởi $(1\ 2\ 3\ 4)$ và $(1\ 3)$, có cấp 8, nên có 3 liên hợp, chứa 6 chu trình độ dài 4. $C((1\ 2)) = \{e, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$, có cấp 4, nên có $24/4 = 6$ liên hợp của $\langle (1\ 2) \rangle$, mỗi liên hợp ứng với một chuyển vị. Với một nhóm con cấp 2, chuẩn hóa tử là tâm hóa tử của phần tử sinh của nó.
:::

::: solution exr:act-order-p-cubed
1. Theo @prop:act-p-group-center, $|Z(G)|$ là $p$, $p^2$ hoặc $p^3$. Nó không là $p^3$, vì $G$ không abel. Nếu nó là $p^2$, thì $G/Z(G)$ sẽ có cấp $p$ và cyclic, và $G$ sẽ abel theo @exr:hom-center-cyclic-quotient.
2. $G/Z(G)$ có cấp $p^2$, nên nó abel theo @cor:act-order-p-squared, và nó không cyclic theo @exr:hom-center-cyclic-quotient. Vậy mọi phần tử khác phần tử đơn vị đều có cấp $p$. Chọn $a \neq e$ và $b \notin \langle a \rangle$. Hai nhóm con $\langle a \rangle$ và $\langle b \rangle$ cấp $p$ chỉ giao nhau tại $e$, nên $(i, j) \mapsto a^i b^j$ là một đồng cấu $\mathbb{Z}/p \times \mathbb{Z}/p \to G/Z(G)$ với hạt nhân tầm thường. Cả hai vế đều có $p^2$ phần tử, nên nó là một đẳng cấu.
3. $Z(D_4) = \{e, r^2\}$, và $D_4/Z(D_4)$ có bốn phần tử cấp nhiều nhất là 2. $Z(Q_8) = \{1, -1\}$, và $Q_8/\{1, -1\}$ là nhóm bốn Klein (@chk:hom-quotients).
:::

::: solution exr:act-heisenberg
Viết $M(a, b, c)$ cho ma trận đó. Nhân ra ta được $M(a, b, c) M(a', b', c') = M(a + a', b + b', c + c' + ab')$.

1. Có $p$ lựa chọn cho mỗi $a$, $b$, $c$. $M(1, 0, 0) M(0, 1, 0) = M(1, 1, 1)$, nhưng $M(0, 1, 0) M(1, 0, 0) = M(1, 1, 0)$.
2. Công thức tích cho thấy $M(a, b, c)$ giao hoán với $M(x, y, z)$ khi và chỉ khi $ay = xb$. Điều này đúng với mọi $x, y$ khi và chỉ khi $a = b = 0$.
3. Một phép tính cho $M(x, y, z) M(a, b, c) M(x, y, z)^{-1} = M(a, b, c + xb - ya)$. Nếu $(a, b) \neq (0, 0)$, thì $xb - ya$ nhận mọi giá trị trong $\mathbb{Z}/p$, nên lớp của $M(a, b, c)$ là tập $p$ ma trận $M(a, b, c')$. Có $p^2 - 1$ lớp như vậy, và $p^3 = p + (p^2 - 1) p$.
4. Với $p = 2$: $8 = 2 + 2 + 2 + 2$, giống như $D_4$, với phương trình lớp $8 = 1 + 1 + 2 + 2 + 2$ khi gộp hai lớp nằm trong tâm lại với nhau. Thật ra $H \cong D_4$ khi $p = 2$.
:::

::: solution exr:act-cube-axes-s3
1. Một phép quay một phần tư vòng quanh trục thẳng đứng hoán đổi hai trục nằm ngang và giữ cố định trục thẳng đứng, nên ảnh chứa một chuyển vị. Một phép quay một phần ba vòng quanh một trục đỉnh hoán vị ba trục theo một chu trình độ dài 3. Một chuyển vị và một chu trình độ dài 3 sinh ra $S_3$.
2. Theo định lý đẳng cấu thứ nhất, hạt nhân có $24/6 = 4$ phần tử. Phần tử đơn vị và ba phép quay nửa vòng quanh các trục mặt giữ nguyên từng trục, nên chúng là hạt nhân.
3. Trên bốn đường chéo, ba phép quay nửa vòng quanh các trục mặt tác động như tích của hai chuyển vị rời nhau, theo @ex:act-cube-s4. Vậy hạt nhân là nhóm con chuẩn tắc $V$, và $S_4/V \cong S_3$, như trong @ex:hom-s4-mod-v.
:::

::: solution exr:act-necklaces-compute
1. Với $n = 1, \dots, 12$ các số đếm là $2, 3, 4, 6, 8, 14, 20, 36, 60, 108, 188, 352$, và chúng khớp với @eq:act-necklaces. Sinh $\mathbb{Z}/n$ bởi phép quay $i \mapsto i + 1 \bmod n$, lấy `Elements`, áp dụng `Induced` với $k = 2$ cho từng phần tử, và gọi `CountOrbits`.
2. Thêm phép phản xạ $i \mapsto -i \bmod n$ làm phần tử sinh thứ hai. Có 13 vòng tay. Các vòng cổ của hai xâu $001011$ và $001101$, với ba hạt tối màu không phân bố đều, là ảnh gương của nhau và trở thành một vòng tay. Mọi vòng cổ khác đều là ảnh gương của chính nó.
:::

::: solution exr:act-smallest-prime-proof
1. $K \subseteq H$, nên $[G : K] = [G : H][H : K] = p \, [H : K]$. Nhóm $G/K$ đẳng cấu với một nhóm con của $S_p$, nên $[G : K]$ chia hết $p!$ theo định lý Lagrange.
2. Chia cho $p$: $[H : K]$ chia hết $(p - 1)!$. Và $[H : K]$ chia hết $|H|$, số này chia hết $|G|$.
3. Một số nguyên tố chia hết $[H : K]$ thì chia hết $(p - 1)!$, nên nó nhỏ hơn $p$, và nó chia hết $|G|$. Không có số nguyên tố nào như vậy, vì $p$ là số nguyên tố nhỏ nhất chia hết $|G|$. Vậy $[H : K] = 1$ và $H = K$, là chuẩn tắc vì nó là một hạt nhân.
:::

::: solution exr:act-index-two-odd
1. Gọi $\lambda_t$ là hoán vị $x \mapsto tx$. Nó không có điểm bất động, vì $tx = x$ cho $t = e$, và $\lambda_t^2 = \lambda_{t^2}$ là ánh xạ đồng nhất. Vậy nó hoán đổi $2m$ phần tử theo $m$ cặp $\{x, tx\}$, và nó là tích của $m$ chuyển vị rời nhau.
2. Dấu của nó là $(-1)^m = -1$. Vậy $\operatorname{sgn} \circ \lambda : G \to \{1, -1\}$ là một đồng cấu toàn ánh, và hạt nhân của nó là chuẩn tắc với chỉ số 2.
3. Với $m > 1$ hạt nhân có cấp $m$, với $1 < m < 2m$, nên nó là một nhóm con chuẩn tắc khác $\{e\}$ và $G$. Trong $D_5$ nó là nhóm các phép quay.
:::

::: solution exr:act-cauchy-count
Trong chứng minh, các bộ được giữ cố định là $(a, \dots, a)$ với $a^p = e$. Số lượng của chúng đồng dư với 0 modulo $p$. Một trong số đó là $(e, \dots, e)$, và các bộ còn lại ứng với các phần tử cấp $p$, nên số lượng của chúng đồng dư với $-1$. Mỗi nhóm con cấp $p$ chứa $p - 1$ phần tử cấp $p$, và hai nhóm con như vậy chỉ giao nhau tại $e$. Với $s$ nhóm con, $s(p - 1) \equiv -1$, nên $-s \equiv -1$ và $s \equiv 1 \pmod p$. Trong $S_4$ có $6 + 3 = 9$ phần tử cấp 2 trong 9 nhóm con, và $9 \equiv 1 \pmod 2$. Có 8 phần tử cấp 3 trong 4 nhóm con, và $8 \equiv -1$, $4 \equiv 1 \pmod 3$.
:::

::: solution exr:act-union-conjugates
Đặt $m = [G : H] \geq 2$. Theo @prop:act-class-size, $H$ có $[G : N_G(H)]$ liên hợp, và số này nhiều nhất là $m$, vì $H \subseteq N_G(H)$. Mỗi liên hợp có $|H|$ phần tử, và tất cả đều chứa $e$. Vậy hợp có nhiều nhất $m(|H| - 1) + 1 = |G| - m + 1 < |G|$ phần tử.
:::

::: solution exr:act-stabilizer-conjugate
1. Nếu $h \in G_x$, thì $(ghg^{-1}) \cdot (g \cdot x) = g \cdot (h \cdot x) = g \cdot x$, nên $g G_x g^{-1} \subseteq G_{g \cdot x}$. Áp dụng điều này cho $g^{-1}$ và điểm $g \cdot x$ để có bao hàm thức kia.
2. Nếu $g \cdot x = x$, thì $(hgh^{-1}) \cdot (h \cdot x) = h \cdot x$. Vậy $h \cdot X^g \subseteq X^{hgh^{-1}}$, và bao hàm thức kia suy ra khi dùng $h^{-1}$. Ánh xạ $x \mapsto h \cdot x$ là một song ánh, nên hai tập có cùng kích thước.
3. Hạt nhân là giao của mọi nhóm con ổn định $G_y$. Khi tác động là bắc cầu, mọi $y$ đều bằng $g \cdot x$ với một $g$ nào đó, và $G_{g \cdot x} = g G_x g^{-1}$ theo phần 1.
:::

::: solution exr:act-polya
1. Một cách tô màu được $g$ giữ cố định khi và chỉ khi nó không đổi trên mỗi chu trình của $g$, nên $g$ giữ cố định $k^{c_1(g) + c_2(g) + \cdots}$ cách tô màu. Đó là số hạng ứng với $g$ khi mọi $x_i = k$. Áp dụng bổ đề Burnside.
2. Từ danh sách trong @ex:act-cube-colourings:
$$ Z = \tfrac{1}{24} \left( x_1^6 + 6 x_1^2 x_4 + 3 x_1^2 x_2^2 + 8 x_3^2 + 6 x_2^3 \right) . $$
3. Các hệ số của $r^3 b^3$ trong năm số hạng là $20$, $0$, $4$, $2$ và $0$. Vậy hệ số là $(20 + 3 \cdot 4 + 8 \cdot 2)/24 = 48/24 = 2$, đáp số của @exr:act-cube-faces.
4. Tập $X_j$ các cách tô màu có $j$ mặt đỏ được mọi phép quay giữ nguyên. Một cách tô màu trong $X_j$ được $g$ giữ cố định thì có màu đỏ trên một số chu trình của $g$ và màu xanh trên các chu trình còn lại, với $j$ mặt đỏ. Trong $\prod_i (r^i + b^i)^{c_i(g)}$ mỗi nhân tử ứng với một chu trình, và việc chọn $r^i$ hoặc $b^i$ tô chu trình đó màu đỏ hoặc xanh. Vậy hệ số của $r^j b^{n - j}$ là $|X_j^g|$. Lấy trung bình theo $g$ và áp dụng bổ đề Burnside cho $X_j$.
:::

::: solution exr:act-commuting-probability
1. Với $G$ tác động lên chính nó bằng phép liên hợp, các quỹ đạo là $k$ lớp, và các điểm bất động của $x$ tạo thành $C_G(x)$. Bổ đề Burnside cho $\sum_x |C_G(x)| = k \, |G|$. Tổng này đếm các cặp giao hoán, nên xác suất là $k/|G|$.
2. $G/Z(G)$ không cyclic, theo @exr:hom-center-cyclic-quotient. Vậy cấp của nó không là 1 và không là số nguyên tố (@cor:cos-prime-order), nên nó ít nhất là 4.
3. Có $|Z(G)|$ lớp kích thước 1, và mỗi lớp khác có ít nhất 2 phần tử, nên có nhiều nhất $(|G| - |Z(G)|)/2$ lớp như vậy. Do đó
$$ \frac{k}{|G|} \leq \frac{1}{2} + \frac{|Z(G)|}{2 |G|} \leq \frac{1}{2} + \frac{1}{8} = \frac{5}{8} . $$
4. $D_4$ và $Q_8$ có cấp 8 và 5 lớp, nên xác suất là $5/8$. $S_3$ có 3 lớp, cho $3/6 = 1/2$, và $S_4$ có 5 lớp, cho $5/24$.
:::
