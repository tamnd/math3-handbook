---
title: Bài tập
source: content/D2-combinatorics/10-polya/exercises.md
source_hash: "570ec950"
translator: agent
reviewed_by: ""
---

::: exercise exr:pol-fixed-points {level=1}
Xét các vòng cổ có 8 hạt.

1. Với mỗi phép xoay $\rho^r$ với $0 \le r < 8$, tìm các chu trình của nó trên các vị trí và số từ nhị phân mà nó giữ cố định.
2. Dùng @thm:pol-burnside để đếm các vòng cổ nhị phân có 8 hạt, và kiểm tra đáp số bằng @eq:pol-necklaces.
3. Những phép xoay nào giữ cố định từ $01010101$? Kiểm tra @thm:pol-orbit-stabilizer cho từ này.
:::

::: exercise exr:pol-necklaces-five {level=1 compute=true}
1. Đếm các vòng cổ có 5 hạt với 3 màu.
2. Đếm các vòng cổ có 5 hạt trong đó 2 hạt đỏ, 2 hạt xanh và 1 hạt lục, bằng @thm:pol-polya và sau đó bằng một lập luận trực tiếp.
3. Chạy `Necklaces` và `BruteNecklaces` của `examples/D2/polya` với $k = 3$ và $n = 1, \dots, 7$, và so sánh.
:::

::: exercise exr:pol-bracelets-four {level=1}
1. Đếm các vòng tay có 4 hạt với 3 màu, và các vòng cổ có 4 hạt với 3 màu.
2. Tìm các cặp vòng cổ mà các phép phản xạ gộp lại thành một vòng tay.
3. Chứng minh rằng với $n \le 5$, mỗi vòng cổ nhị phân có $n$ hạt là ảnh gương của chính nó.
:::

::: exercise exr:pol-tetrahedron {level=2}
Các phép quay của một tứ diện đều tạo thành một nhóm hoán vị trên 4 đỉnh của nó.

1. Chứng minh rằng nhóm có 12 phép quay. Đó là phép đồng nhất, 8 phép quay một phần ba vòng quanh một trục đi qua một đỉnh và tâm của mặt đối diện, và 3 phép quay nửa vòng quanh các trục đi qua trung điểm của hai cạnh đối diện.
2. Tìm chỉ số chu trình của nhóm trên các đỉnh và trên 6 cạnh.
3. Đếm các cách tô các đỉnh và các cạnh bằng hai màu, và tìm bảng kê mẫu cho các đỉnh.
:::

::: exercise exr:pol-square-edges {level=2}
Nhóm $D_4$ tác động trên 4 cạnh của một hình vuông cũng như trên 4 đỉnh của nó.

1. Tìm kiểu chu trình của mỗi phần tử trong 8 phần tử trên các cạnh.
2. Chứng minh rằng chỉ số chu trình trên các cạnh là @eq:pol-square, mặc dù hai loại phép phản xạ đã đổi vai trò cho nhau.
3. Suy ra rằng số các cách tô các cạnh bằng $k$ màu sai khác $D_4$ bằng số các cách tô các đỉnh.
:::

::: exercise exr:pol-graphs-four {level=2}
1. Rút ra @eq:pol-pairs-4 từ @prop:pol-pairs-cycle-index.
2. Đặt $p_k = 1 + y^k$ vào @eq:pol-pairs-4 và khai triển, để được bảng kê của @fig:pol-graphs-4.
3. Giải thích vì sao $Z(S_4^{(2)})$ không phải là $Z(S_6)$, và vì sao $Z(S_6)$ tại $p_k = 1 + y^k$ cho $1 + y + \dots + y^6$.
:::

::: exercise exr:pol-congruences {level=2}
1. Chứng minh rằng $n$ chia hết $\sum_{d \mid n} \varphi(d) \, k^{n/d}$ với mọi $n, k \ge 1$.
2. Chứng minh rằng $n$ chia hết $\sum_{d \mid n} \mu(d) \, k^{n/d}$, với hàm Möbius của Chương 9.
3. Cho $p$ là một số nguyên tố. Dùng phần 2 với $n = p^2$ để chứng minh rằng $k^{p^2} \equiv k^p \pmod{p^2}$.
4. Dùng phần 1 với $n = 6$ để kiểm tra rằng $6$ chia hết $k^6 + k^3 + 2 k^2 + 2 k$ với mọi $k$.
:::

::: exercise exr:pol-graph-counts {level=2 compute=true}
1. Chạy `GraphCount` của `examples/D2/polya` với $n \le 12$, và tìm tỉ số của $g_n$ với $2^{\binom{n}{2}}/n!$.
2. Chạy `BruteGraphs` với $n = 5$, và so sánh các số đếm theo số cạnh với `Inventory` của `Pairs(5)`.
3. Tìm $c_5 = 21$ từ các giá trị $g_1, \dots, g_5$ bằng công thức tích của @sec:pol-graphs.
:::

::: exercise exr:pol-polya-second-proof {level=3}
Bài tập này chứng minh @thm:pol-polya theo cách thứ hai. Cố định các số $a_1, \dots, a_k \ge 0$ có tổng $n = \lvert X \rvert$, và cho $Y_a$ là tập các cách tô màu có $a_i$ điểm màu $i$.

1. Chứng minh rằng $G$ tác động trên $Y_a$.
2. Cho $g \in G$ có kiểu chu trình $m$. Chứng minh rằng số các cách tô màu trong $Y_a$ được $g$ giữ cố định là hệ số của $y_1^{a_1} \cdots y_k^{a_k}$ trong $p_1^{m_1} \cdots p_n^{m_n}$, với các tổng lũy thừa @eq:pol-power-sum.
3. Áp dụng @thm:pol-burnside cho $Y_a$ với mỗi $a$, và suy ra @thm:pol-polya.
:::

::: exercise exr:pol-pairs-five {level=3 compute=true}
1. Liệt kê 7 kiểu chu trình của $S_5$ và tìm kiểu chu trình của mỗi kiểu trên 10 cặp.
2. Viết ra $Z(S_5^{(2)})$, và kiểm tra rằng nó cho $g_5 = 34$.
3. Chứng minh rằng số các đồ thị trên 5 đỉnh có $j$ cạnh là $1, 1, 2, 4, 6, 6, 6, 4, 2, 1, 1$ với $j = 0, \dots, 10$, và kiểm tra các giá trị bằng `Inventory(Pairs(5))`.
:::

::: exercise exr:pol-cube-colours {level=3}
1. Đếm các cách tô các mặt của một hình lập phương bằng 3 màu và bằng 4 màu, sai khác phép quay.
2. Chứng minh rằng số cách tô với $k$ màu là $(k^6 + 3 k^4 + 12 k^3 + 8 k^2)/24$, và công thức cho một số nguyên với mọi $k$.
3. Đếm các cách tô các mặt bằng 6 màu khác nhau, mỗi mặt một màu, bằng @thm:pol-polya và bằng một lập luận trực tiếp.
4. Đếm các cách tô các đỉnh có 4 đỉnh đen và 4 đỉnh trắng, và mô tả chúng.
:::

::: exercise exr:pol-necklaces-ones {level=3}
1. Chứng minh rằng số các vòng cổ nhị phân có $n$ hạt, trong đó $j$ hạt đen, là
$$ \frac{1}{n} \sum_{d \mid \gcd(n, j)} \varphi(d) \binom{n/d}{j/d} . $$
2. Tìm số này với $n = 6$ và $j = 3$, và liệt kê các vòng cổ.
3. Chứng minh rằng với $\gcd(n, j) = 1$, số này là $\frac{1}{n} \binom{n}{j}$, và giải thích điều này mà không dùng bổ đề Burnside.
4. So sánh phần 3 với $n = 2j + 1$ với [[cycle-lemma|bổ đề vòng]] của Chương 1 và với các số Catalan.
:::

::: exercise exr:pol-alcohols {level=3}
1. Giải thích chi tiết @eq:pol-radicals, kể cả nguyên tử hiđrô cỡ 0.
2. Tính $r_1, \dots, r_6$ từ phương trình.
3. Vẽ 8 gốc pentyl, và cho biết những gốc nào cho cùng một ankan.
4. Đếm các gốc trong đó mọi nguyên tử cacbon có nhiều nhất 2 láng giềng cacbon. Chúng là những gốc nào?
:::

::: exercise exr:pol-frobenius {level=4 source=frobenius1887}
Cuốn sách năm 1897 của Burnside ghi nhận @thm:pol-burnside là của bài báo này của Frobenius. Một nhóm hoán vị $G$ trên $X$ là bắc cầu nếu nó có một quỹ đạo trên $X$. Nó là 2-bắc cầu nếu nó có một quỹ đạo trên các cặp có thứ tự $(x, x')$ gồm hai điểm khác nhau, với $g \cdot (x, x') = (g(x), g(x'))$.

1. Chứng minh rằng số quỹ đạo của $G$ trên mọi cặp có thứ tự $X \times X$ là trung bình của $\operatorname{fix}(g)^2$ trên $g \in G$.
2. Suy ra rằng trung bình của $\operatorname{fix}(g)^2$ ít nhất là 2 khi $\lvert X \rvert \ge 2$, và nó bằng 2 khi và chỉ khi $G$ là 2-bắc cầu.
3. Kiểm tra phần 2 cho $S_n$, và chứng minh rằng $C_n$ không 2-bắc cầu với $n \ge 4$ bằng cách tính trung bình.
4. Chứng minh rằng phương sai của số điểm bất động của một phần tử ngẫu nhiên của một nhóm bắc cầu $G$ bằng số quỹ đạo trên các cặp có thứ tự gồm hai điểm khác nhau.
:::

::: exercise exr:pol-redfield {level=4 source=redfield1927}
J. H. Redfield đã tìm ra định lý của Pólya mười năm trước Pólya, trong một bài báo về các lớp phân bố dưới hai nhóm. Cho $G$ và $H$ là các nhóm hoán vị trên các tập $X$ và $W$, mỗi tập có $n$ phần tử, và cho $G \times H$ tác động trên các song ánh $f : X \to W$ bởi $(g, h) \cdot f = h \circ f \circ g^{-1}$.

1. Chứng minh rằng đây là một tác động, và các song ánh $f$ với $h \circ f = f \circ g$ chỉ tồn tại khi $g$ và $h$ có cùng kiểu chu trình $m$. Chứng minh rằng khi đó có $z_m$ song ánh như vậy.
2. Suy ra công thức Redfield: số quỹ đạo là $\sum_m z_m \, c_m(G) \, c_m(H)$, trong đó $c_m(G)$ là hệ số của $p_1^{m_1} \cdots p_n^{m_n}$ trong $Z(G)$.
3. Kiểm tra công thức với $G = H = C_3$, và liệt kê các quỹ đạo.
4. Cho $H = S_{a_1} \times \dots \times S_{a_k}$ hoán vị các vị trí của $k$ khối có cỡ $a_i$. Chứng minh rằng công thức đếm các cách tô $X$ có $a_i$ điểm màu $i$ sai khác $G$.
:::

::: exercise exr:pol-polya-trees {level=4 source=polya1937}
Bài báo năm 1937 của Pólya cũng tìm ra tốc độ tăng của số $h_n$ các cây có gốc. Cho $\rho$ là bán kính hội tụ của $H(x)$.

1. Chứng minh rằng $h_n \le C_{n-1}$, số Catalan, và suy ra $\rho \ge 1/4$.
2. Mỗi cây có gốc với $n$ đỉnh có nhiều nhất $n!$ cách gán nhãn. Dùng số đếm $n^{n-1}$ của Cayley cho các cây có gốc được gán nhãn để chứng minh rằng $\rho \le 1/e$.
3. Tính $h_n$ với $n \le 40$ bằng hệ thức truy hồi của Chương 7, và ước lượng $1/\rho$ từ các tỉ số $h_{n+1}/h_n$. Pólya đã chứng minh rằng $h_n \sim C \, \rho^{-n} n^{-3/2}$, với $1/\rho = 2.9557\ldots$; dùng điều này để cải thiện ước lượng.
:::

::: exercise exr:pol-cayley-isomers {level=4 source=cayley1875}
A. Cayley đã đếm các ankan theo tâm của các cây của chúng. Tâm của một cây là tập các đỉnh có khoảng cách lớn nhất đến một đỉnh khác là nhỏ nhất. Nó là một đỉnh hoặc hai đỉnh kề nhau.

1. Chứng minh rằng tâm của một cây là một đỉnh hoặc một cạnh. (Bỏ đi mọi lá và dùng quy nạp.)
2. Giải thích cách đếm các cây có một đỉnh trung tâm và các cây có một cạnh trung tâm từ các gốc có chiều cao bị chặn.
3. Chạy `Alkanes` của `examples/D2/polya` với $n \le 13$, và so sánh với bảng của Cayley, có các tổng với $n = 12$ và $n = 13$ là 357 và 799.
4. Tìm số đồng phân của $\mathrm{C}_8 \mathrm{H}_{18}$ có một nguyên tử cacbon với 4 láng giềng cacbon.
:::
