---
title: Bài tập
source: content/A3-groups/04-group-actions/exercises.md
source_hash: "efb631d4"
translator: agent
reviewed_by: ""
---

::: exercise exr:act-orbits-examples {level=1}
Tìm các quỹ đạo của mỗi tác động, và nhóm con ổn định của điểm đã cho. Kiểm tra định lý quỹ đạo-nhóm con ổn định khi nhóm là hữu hạn.

1. Nhóm cyclic sinh bởi $g = (1\ 2\ 3)(4\ 5)$ trong $S_6$, tác động lên $\{1, \dots, 6\}$; điểm 1.
2. Nhóm các phép quay của mặt phẳng quanh gốc tọa độ, tác động lên $\mathbb{R}^2$; điểm $(1, 0)$.
3. $\mathrm{GL}_2(\mathbb{R})$ tác động lên $\mathbb{R}^2$ bởi $A \cdot v = Av$; điểm $(1, 0)$.
4. $D_4$ tác động lên bốn cạnh của hình vuông; cạnh trên.
:::

::: exercise exr:act-classes-d4 {level=1}
Trong $D_4$, tìm các tâm hóa tử $C_{D_4}(r)$, $C_{D_4}(r^2)$ và $C_{D_4}(s)$. Kiểm tra rằng chỉ số của mỗi tâm hóa tử bằng kích thước của lớp tương ứng trong @ex:act-classes.
:::

::: exercise exr:act-tetrahedron {level=1}
Tìm cấp của nhóm các phép quay của một tứ diện đều theo ba cách: từ tác động của nó lên 4 đỉnh, lên 4 mặt và lên 6 cạnh. Mỗi lần, hãy mô tả nhóm con ổn định.
:::

::: exercise exr:act-check-action {level=1}
Quy tắc nào sau đây xác định một tác động của nhóm lên tập hợp?

1. $G$ lên tập các tập con của nó, $g \cdot A = gA = \{ga : a \in A\}$.
2. $G$ lên chính nó, $g \cdot x = x g^{-1}$.
3. $(\mathbb{R}, +)$ lên $\mathbb{R}^2$, $t \cdot (x, y) = (x + t, y)$.
4. $(\mathbb{R}, +)$ lên $\mathbb{R}^2$, $t \cdot (x, y) = (x + ty, y)$.
5. $\mathbb{R}^{\times}$ lên $\mathbb{R}$, $a \cdot x = a^2 x$. Tác động này có trung thành không?
:::

::: exercise exr:act-necklaces-count {level=2}
Dùng @eq:act-necklaces để đếm các vòng cổ gồm 5 hạt với 3 màu, và gồm 6 hạt với 3 màu. Với trường hợp đầu, kiểm tra đáp số bằng lập luận cho số nguyên tố sau @ex:act-necklaces.
:::

::: exercise exr:act-cube-faces {level=2}
Dùng bổ đề Burnside và các lớp trong @ex:act-cube-colourings.

1. Có bao nhiêu cách sơn các mặt của một hình lập phương bằng sáu màu khác nhau, mỗi mặt một màu, sai khác một phép quay?
2. Có bao nhiêu cách sơn ba mặt màu đỏ và ba mặt màu xanh, sai khác một phép quay? Mô tả các mẫu.
:::

::: exercise exr:act-normalizers-s4 {level=2}
Trong $S_4$, tìm các chuẩn hóa tử của $\langle (1\ 2\ 3) \rangle$ và $\langle (1\ 2\ 3\ 4) \rangle$, và tâm hóa tử của $(1\ 2)$. Dùng @prop:act-class-size để đếm các liên hợp của mỗi nhóm con trong ba nhóm con $\langle (1\ 2\ 3) \rangle$, $\langle (1\ 2\ 3\ 4) \rangle$ và $\langle (1\ 2) \rangle$, và đối chiếu các số đếm với @fig:act-classes-s4.
:::

::: exercise exr:act-order-p-cubed {level=2}
Cho $G$ là một nhóm không abel cấp $p^3$, với $p$ là số nguyên tố.

1. Chứng minh rằng $|Z(G)| = p$.
2. Chứng minh rằng $G/Z(G)$ abel và không cyclic. Suy ra $G/Z(G) \cong \mathbb{Z}/p \times \mathbb{Z}/p$.
3. Kiểm tra cả hai khẳng định với $D_4$ và $Q_8$.
:::

::: exercise exr:act-heisenberg {level=2}
Cho $p$ là một số nguyên tố, và cho $H$ là nhóm các ma trận
$$ \begin{pmatrix} 1 & a & c \\ 0 & 1 & b \\ 0 & 0 & 1 \end{pmatrix} , \qquad a, b, c \in \mathbb{Z}/p , $$
với phép nhân.

1. Chứng minh rằng $|H| = p^3$ và $H$ không abel.
2. Chứng minh rằng tâm gồm các ma trận với $a = b = 0$.
3. Chứng minh rằng mỗi lớp nằm ngoài tâm có $p$ phần tử, và viết phương trình lớp.
4. Với $p = 2$, so sánh với phương trình lớp của $D_4$.
:::

::: exercise exr:act-cube-axes-s3 {level=2}
Các phép quay của một hình lập phương hoán vị ba trục mặt của nó, tức là các đường thẳng đi qua tâm của hai mặt đối diện. Điều này cho một đồng cấu từ nhóm phép quay vào $S_3$.

1. Chứng minh rằng đồng cấu này là toàn ánh.
2. Chứng minh rằng hạt nhân của nó có bốn phần tử, và gọi tên chúng.
3. Đọc kết quả trong $S_4$, nhờ @ex:act-cube-s4: nhóm con chuẩn tắc nào của $S_4$ là hạt nhân, và nhóm thương nào là $S_3$?
:::

::: exercise exr:act-necklaces-compute {level=2 compute=true}
Dùng gói của @alg:act-burnside.

1. Đếm các vòng cổ gồm $n$ hạt với 2 màu, với $n \leq 12$, bằng `CountOrbits` và `Induced`, và so sánh với @eq:act-necklaces.
2. Một vòng tay là một vòng cổ mà bạn cũng có thể lật lại, nên nhóm là $D_n$. Đếm các vòng tay gồm 6 hạt với 2 màu. Hai vòng cổ nào trong @fig:act-necklaces trở thành một vòng tay?
:::

::: exercise exr:act-smallest-prime-proof {level=3}
Chứng minh @cor:act-smallest-prime-index. Cho $H$ có chỉ số $p$, và cho $K$ là hạt nhân của tác động của $G$ lên $p$ lớp kề của $H$, như trong @prop:act-coset-action.

1. Chứng minh rằng $[G : K] = p \, [H : K]$ và $[G : K]$ chia hết $p!$.
2. Chứng minh rằng $[H : K]$ chia hết $(p - 1)!$, và mọi ước nguyên tố của $[H : K]$ chia hết $|G|$.
3. Suy ra $[H : K] = 1$, nên $H = K$ là chuẩn tắc.
:::

::: exercise exr:act-index-two-odd {level=3}
Cho $|G| = 2m$ với $m$ lẻ.

1. Theo định lý Cauchy, $G$ có một phần tử $t$ cấp 2. Chứng minh rằng trong tác động của $G$ lên chính nó bằng phép nhân trái, $t$ tác động như một tích của $m$ chuyển vị rời nhau.
2. Dùng dấu (@def:permutation-sign) để chứng minh rằng $G$ có một nhóm con chuẩn tắc chỉ số 2.
3. Suy ra không có nhóm nào cấp $2m$, với $m > 1$ lẻ, là nhóm đơn, và kiểm tra khẳng định với $D_5$.
:::

::: exercise exr:act-cauchy-count {level=3}
Cho $p$ là một số nguyên tố chia hết $|G|$. Dùng chứng minh của @thm:act-cauchy để chứng minh rằng số phần tử cấp $p$ trong $G$ đồng dư với $-1$ modulo $p$. Sau đó chứng minh rằng số nhóm con cấp $p$ đồng dư với $1$ modulo $p$. Kiểm tra cả hai số đếm với $S_4$ và $p = 2, 3$.
:::

::: exercise exr:act-union-conjugates {level=3}
Cho $H$ là một nhóm con của một nhóm hữu hạn $G$ với $H \neq G$. Chứng minh rằng hợp của các liên hợp $gHg^{-1}$ không phải là toàn bộ $G$. Đếm các phần tử của hợp bằng @prop:act-class-size.
:::

::: exercise exr:act-stabilizer-conjugate {level=3}
Cho $G$ tác động lên $X$, cho $x \in X$ và $g \in G$.

1. Chứng minh rằng $G_{g \cdot x} = g G_x g^{-1}$. Đây là phần 2 của @prop:act-stabilizer-subgroup.
2. Chứng minh rằng $X^{hgh^{-1}} = h \cdot X^g$, nên các phần tử liên hợp có cùng số điểm bất động.
3. Giả sử tác động là bắc cầu, và cho $N$ là hạt nhân. Chứng minh rằng $N$ là giao của các liên hợp của $G_x$.
:::

::: exercise exr:act-polya {level=4 source=polya1937}
Cho $G$ tác động lên một tập hữu hạn $C$ gồm $n$ ô. Với $g \in G$, gọi $c_i(g)$ là số chu trình độ dài $i$ của $g$ trên $C$. Chỉ số chu trình của $G$ là đa thức
$$ Z_G(x_1, \dots, x_n) = \frac{1}{|G|} \sum_{g \in G} x_1^{c_1(g)} x_2^{c_2(g)} \cdots x_n^{c_n(g)} . $$

1. Chứng minh rằng số cách tô màu $C$ bằng $k$ màu, sai khác $G$, là $Z_G(k, k, \dots, k)$.
2. Tìm chỉ số chu trình của nhóm các phép quay của hình lập phương tác động lên các mặt của nó.
3. Thay $x_i = r^i + b^i$ và tìm hệ số của $r^3 b^3$. So sánh với @exr:act-cube-faces.
4. Chứng minh rằng phép thay thế trong phần 3 đếm các cách tô màu có một số mặt đỏ cho trước, sai khác một phép quay. Áp dụng bổ đề Burnside cho tập các cách tô màu có đúng $j$ mặt đỏ.
:::

::: exercise exr:act-commuting-probability {level=4 source=gustafson1973}
Chọn ngẫu nhiên hai phần tử $x$ và $y$ của một nhóm hữu hạn $G$, độc lập và đều. Gọi $k$ là số lớp liên hợp của $G$.

1. Chứng minh rằng số cặp với $xy = yx$ là $\sum_x |C_G(x)| = k \, |G|$. Dùng bổ đề Burnside cho $G$ tác động lên chính nó bằng phép liên hợp.
2. Giả sử $G$ không abel. Chứng minh rằng $|Z(G)| \leq |G|/4$, dùng @exr:hom-center-cyclic-quotient.
3. Chứng minh rằng $k \leq |Z(G)| + (|G| - |Z(G)|)/2$, và suy ra xác suất để $x$ và $y$ giao hoán nhiều nhất là $5/8$.
4. Chứng minh rằng $D_4$ và $Q_8$ đạt cận $5/8$, và tìm xác suất cho $S_3$ và $S_4$.
:::
