---
title: Chỉ số chu trình
source: content/D2-combinatorics/10-polya/03-pol-cycle-index.md
source_hash: "b1aeccbf"
translator: agent
reviewed_by: ""
---

Theo @eq:pol-colour-count, các cách tô màu sai khác $G$ chỉ phụ thuộc vào số chu trình của mỗi phần tử của $G$. Định lý Pólya ở mục sau cần thêm một chút: số chu trình của mỗi độ dài. Mục này đưa các số đó vào một đa thức và tính nó cho các nhóm của chương.

## Kiểu chu trình

Cho $g$ là một hoán vị của một tập $X$ có $n$ phần tử. Theo D1, $X$ chia thành các chu trình của $g$ theo đúng một cách. Gọi $m_j(g)$ là số chu trình độ dài $j$. Vectơ $m(g) = (m_1, \dots, m_n)$ là [kiểu chu trình]{.idx} của $g$, và $\sum_j j \, m_j = n$. Vậy kiểu chu trình là một phân hoạch số nguyên của $n$ có $m_j$ phần bằng $j$. Số chu trình là $c(g) = \sum_j m_j$.

::: definition def:pol-cycle-index (Chỉ số chu trình)
Cho $G$ là một nhóm hoán vị trên một tập có $n$ phần tử, và cho $p_1, p_2, \dots, p_n$ là các biến. **Chỉ số chu trình** của $G$ là đa thức
$$ Z(G) = \frac{1}{\lvert G \rvert} \sum_{g \in G} p_1^{m_1(g)} p_2^{m_2(g)} \cdots p_n^{m_n(g)} . $$
:::

::: lean def:pol-cycle-index
:::

Mỗi phần tử cho một đơn thức bậc $c(g)$, với trọng số $n$ khi $p_j$ được tính là $j$. Phép đồng nhất cho $p_1^n$. Các hệ số là các số hữu tỉ dương có tổng bằng 1. Với mọi $p_j = k$, mỗi đơn thức trở thành $k^{c(g)}$. Vậy @eq:pol-colour-count nói rằng số các cách tô màu $X$ bằng $k$ màu sai khác $G$ là giá trị của $Z(G)$ tại $p_1 = p_2 = \dots = k$.

Với các đỉnh của một hình vuông dưới $D_4$, phép đồng nhất cho $p_1^4$. Các phép xoay đi một và ba vị trí là các chu trình độ dài 4, và phép xoay đi hai vị trí có hai chu trình độ dài 2. Hai phép phản xạ có trục đi qua hai đỉnh đối diện, và chúng giữ cố định hai đỉnh và đổi chỗ hai đỉnh còn lại. Hai phép phản xạ còn lại có trục đi qua trung điểm của hai cạnh đối diện, và chúng đổi chỗ các đỉnh thành hai cặp. Vậy
$$ Z(D_4) = \tfrac{1}{8} \bigl( p_1^4 + 2 p_4 + 3 p_2^2 + 2 p_1^2 p_2 \bigr) , $$ {#eq:pol-square}
và có $(16 + 4 + 12 + 16)/8 = 6$ cách tô các đỉnh bằng hai màu sai khác $D_4$.

## Nhóm cyclic và nhóm nhị diện

::: proposition prop:pol-cyclic-cycle-index (Nhóm cyclic) {lean="none: needs the cycle type of a rotation of `ZMod n`"}
$$ Z(C_n) = \frac{1}{n} \sum_{d \mid n} \varphi(d) \, p_d^{n/d} . $$
:::

::: proof
Theo chứng minh của @thm:pol-necklaces, $\rho^r$ có $\gcd(r, n)$ chu trình độ dài $n/\gcd(r, n)$, và có $\varphi(d)$ phép xoay với $\gcd(r, n) = n/d$.
:::

::: proposition prop:pol-dihedral-cycle-index (Nhóm nhị diện) {lean="none: rests on the cyclic case and the reflections"}
Với $n \ge 3$,
$$ Z(D_n) = \frac{1}{2} Z(C_n) + \begin{cases} \tfrac{1}{2} \, p_1 \, p_2^{(n-1)/2} & n \text{ lẻ} , \\ \tfrac{1}{4} \bigl( p_2^{n/2} + p_1^2 \, p_2^{(n-2)/2} \bigr) & n \text{ chẵn} . \end{cases} $$
:::

::: proof
Các phép xoay cho $\frac{n}{2n} Z(C_n)$. Các chu trình của các phép phản xạ có trong chứng minh của @thm:pol-bracelets.
:::

Với mọi $p_j = k$, hai mệnh đề cho lại @eq:pol-necklaces và @eq:pol-bracelets. Với $n = 4$, công thức nhị diện chính là @eq:pol-square.

## Nhóm đối xứng

Chỉ số chu trình của $S_n$ cần số các hoán vị có mỗi kiểu chu trình. Với một kiểu chu trình $m = (m_1, \dots, m_n)$ có $\sum_j j \, m_j = n$, đặt
$$ z_m = 1^{m_1} m_1! \; 2^{m_2} m_2! \cdots n^{m_n} m_n! . $$

::: lemma lem:pol-cycle-type-count (Các hoán vị có một kiểu chu trình cho trước)
Số các hoán vị của $[n]$ có kiểu chu trình $m$ là $n!/z_m$. Do đó
$$ Z(S_n) = \sum_{m} \frac{p_1^{m_1} p_2^{m_2} \cdots p_n^{m_n}}{z_m} , $$ {#eq:pol-symmetric}
trong đó tổng chạy trên các kiểu chu trình $m$ có $\sum_j j \, m_j = n$.
:::

::: proof
Viết một mẫu gồm các cặp ngoặc rỗng: $m_1$ cặp ngoặc có một chỗ, rồi $m_2$ cặp ngoặc có hai chỗ, và cứ thế. Điền $n$ chỗ bằng các số $1, \dots, n$ theo một trong $n!$ thứ tự, và đọc mỗi cặp ngoặc như một chu trình. Mọi hoán vị có kiểu chu trình $m$ đều xuất hiện. Nó xuất hiện $z_m$ lần: mỗi chu trình độ dài $j$ có thể bắt đầu ở bất kỳ chỗ nào trong $j$ chỗ của nó, và $m_j$ chu trình độ dài $j$ có thể đến theo bất kỳ thứ tự nào trong $m_j!$ thứ tự.
:::

::: lean lem:pol-cycle-type-count
:::

Với $n = 3$, các kiểu chu trình là $(3, 0, 0)$, $(1, 1, 0)$ và $(0, 0, 1)$, với $z_m = 6$, $2$ và $3$. Vậy
$$ Z(S_3) = \tfrac{1}{6} \bigl( p_1^3 + 3 p_1 p_2 + 2 p_3 \bigr) , \qquad Z(S_4) = \tfrac{1}{24} \bigl( p_1^4 + 6 p_1^2 p_2 + 3 p_2^2 + 8 p_1 p_3 + 6 p_4 \bigr) . $$ {#eq:pol-s3-s4}
Với mọi $p_j = k$, $Z(S_n)$ đếm các cách tô $n$ vị trí bằng $k$ màu sai khác mọi hoán vị của các vị trí. Một cách tô như vậy được xác định bởi số vị trí của mỗi màu, nên nó là một đa tập cỡ $n$ lấy từ $k$ màu. Vậy $Z(S_n)$ tại $p_j = k$ bằng $\binom{n + k - 1}{n}$, một số đếm của D1. @sec:pol-trees quay lại $Z(S_n)$ như một hàm sinh.

## Các phép quay của hình lập phương

24 phép quay của một hình lập phương thuộc năm loại, theo trục của chúng. @fig:pol-cube-rotations vẽ một phép quay của mỗi loại.

::: figure fig:pol-cube-rotations {fig=d2-pol-cube-rotations width=1.0}
Năm loại phép quay của một hình lập phương, với một trục của mỗi loại vẽ bằng nét đứt. Từ trái sang phải, đó là phép đồng nhất và các phép quay một phần tư vòng quanh trục đi qua tâm của hai mặt đối diện. Tiếp theo là các phép quay nửa vòng quanh cùng trục đó và các phép quay một phần ba vòng quanh một đường chéo chính. Cuối cùng là các phép quay nửa vòng quanh trục đi qua trung điểm của hai cạnh đối diện. Số dưới mỗi hình lập phương là số phép quay của loại đó, và các mặt tô màu là các mặt mà phép quay giữ cố định.
:::

1. Phép đồng nhất: 1 phép quay.
2. Một phép quay $90$ hoặc $270$ độ quanh một trục đi qua tâm của hai mặt đối diện: 3 trục và 2 góc, nên có 6 phép quay.
3. Một phép quay $180$ độ quanh cùng các trục đó: 3 phép quay.
4. Một phép quay $120$ hoặc $240$ độ quanh một đường chéo chính, đi qua hai đỉnh đối diện: 4 trục và 2 góc, nên có 8 phép quay.
5. Một phép quay $180$ độ quanh một trục đi qua trung điểm của hai cạnh đối diện: 6 trục, nên có 6 phép quay.

Các loại gồm $1 + 6 + 3 + 8 + 6 = 24$ phép quay, đúng bằng cấp đã tìm ở @sec:pol-groups. Vậy danh sách là đầy đủ.

::: proposition prop:pol-cube (Các phép quay của hình lập phương) {lean="none: needs the rotation group of the cube as a permutation group"}
Các chỉ số chu trình của nhóm các phép quay của một hình lập phương trên các mặt, các đỉnh và các cạnh của nó là
$$ \begin{aligned} Z_{\text{mặt}} &= \tfrac{1}{24} \bigl( p_1^6 + 6 p_1^2 p_4 + 3 p_1^2 p_2^2 + 8 p_3^2 + 6 p_2^3 \bigr) , \\ Z_{\text{đỉnh}} &= \tfrac{1}{24} \bigl( p_1^8 + 6 p_4^2 + 3 p_2^4 + 8 p_1^2 p_3^2 + 6 p_2^4 \bigr) , \\ Z_{\text{cạnh}} &= \tfrac{1}{24} \bigl( p_1^{12} + 6 p_4^3 + 3 p_2^6 + 8 p_3^4 + 6 p_1^2 p_2^5 \bigr) . \end{aligned} $$ {#eq:pol-cube}
:::

::: proof
Xét lần lượt năm loại. Một phép quay một phần tư vòng quanh trục qua tâm hai mặt giữ cố định hai mặt trên trục và di chuyển bốn mặt bên thành một chu trình độ dài 4. Nó di chuyển 4 đỉnh của mặt trên thành một chu trình độ dài 4 và 4 đỉnh của mặt dưới thành một chu trình khác. Nó di chuyển các cạnh thành ba chu trình độ dài 4: 4 cạnh trên, 4 cạnh dưới và 4 cạnh thẳng đứng. Một phép quay nửa vòng quanh trục qua tâm hai mặt là bình phương của các chu trình này: mỗi chu trình độ dài 4 trở thành hai chu trình độ dài 2.

Một phép quay một phần ba vòng quanh một đường chéo chính giữ cố định hai đỉnh trên trục. Ba mặt tại một trong hai đỉnh đó tạo thành một chu trình độ dài 3, và ba mặt tại đỉnh kia cũng vậy. 6 đỉnh còn lại tạo thành hai chu trình độ dài 3, và 12 cạnh tạo thành bốn chu trình độ dài 3. Một phép quay nửa vòng quanh trục qua trung điểm hai cạnh giữ cố định hai cạnh trên trục và đổi chỗ 10 cạnh còn lại thành từng cặp. Nó không giữ tại chỗ mặt nào và đỉnh nào, nên các mặt tạo thành ba chu trình độ dài 2 và các đỉnh tạo thành bốn chu trình độ dài 2.
:::

Với mọi $p_j = 2$, ba chỉ số chu trình cho 10 cách tô các mặt, 23 cách tô các đỉnh và 218 cách tô các cạnh bằng hai màu. Với $p_j = 3$, các mặt cho
$$ \tfrac{1}{24} \bigl( 729 + 6 \cdot 27 + 3 \cdot 81 + 8 \cdot 9 + 6 \cdot 27 \bigr) = \tfrac{1368}{24} = 57 . $$
`CubeRotations` trong `examples/D2/polya` dựng 24 phép quay từ hai phép quay một phần tư vòng, dưới dạng các hoán vị của các mặt, các đỉnh và các cạnh, và các phép kiểm thử của nó kiểm tra @eq:pol-cube và các số đếm này.

::: check chk:pol-cycle-index
1. Viết ra $Z(C_6)$ và $Z(D_6)$.
2. Tìm kiểu chu trình của hoán vị $(1\,2)(3\,4\,5)$ của $[5]$, và số các hoán vị của $[5]$ có cùng kiểu chu trình.
3. Đếm các cách tô các đỉnh của một hình lập phương bằng ba màu.
:::
