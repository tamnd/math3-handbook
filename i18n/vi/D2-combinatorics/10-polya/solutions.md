---
title: Lời giải
source: content/D2-combinatorics/10-polya/solutions.md
source_hash: "4f60b4bd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pol-groups
1. $\rho^3 \rho^3 = \rho^6 = \rho^0$, nên tập này đóng với phép nhân, và mỗi phần tử là nghịch đảo của chính nó. Quỹ đạo của $001001$ là $\{001001, 100100, 010010\}$, và nhóm con ổn định của nó là $\{\rho^0, \rho^3\}$. Quả thật $3 \cdot 2 = 6$.
2. Quỹ đạo là $\{0110, 0011, 1001, 1100\}$, và nhóm con ổn định là $\{e, \tau_3\}$, trong đó $\tau_3$ đổi chỗ các vị trí $0, 3$ và các vị trí $1, 2$. Quả thật $4 \cdot 2 = 8 = \lvert D_4 \rvert$.
3. Một phép quay có thể đưa một mặt tới mỗi mặt trong 4 mặt, và có 3 phép quay giữ một mặt tại chỗ. Vậy có $4 \cdot 3 = 12$ phép quay.
:::

::: answer chk:pol-burnside
1. $N_3(4) = (81 + 9 + 2 \cdot 3)/4 = 24$.
2. Theo @eq:pol-bracelets, $\frac{1}{2} \cdot 8 + \frac{1}{2} \cdot 2^3 = 8$, bằng $N_2(5) = (32 + 4 \cdot 2)/5 = 8$.
3. Có $\gcd(8, 12) = 4$ chu trình, mỗi chu trình gồm 3 vị trí, nên nó giữ cố định $2^4 = 16$ từ.
:::

::: answer chk:pol-cycle-index
1. $Z(C_6) = \frac{1}{6} (p_1^6 + p_2^3 + 2 p_3^2 + 2 p_6)$ và $Z(D_6) = \frac{1}{2} Z(C_6) + \frac{1}{4} (p_2^3 + p_1^2 p_2^2)$.
2. Kiểu chu trình là $m = (0, 1, 1, 0, 0)$, với $z_m = 2 \cdot 3 = 6$, nên có $120/6 = 20$ hoán vị như vậy.
3. $\frac{1}{24} (3^8 + 6 \cdot 3^2 + 3 \cdot 3^4 + 8 \cdot 3^4 + 6 \cdot 3^4) = \frac{7992}{24} = 333$.
:::

::: answer chk:pol-polya
1. $\frac{1}{3} \bigl( (b + w)^3 + 2 (b^3 + w^3) \bigr) = b^3 + b^2 w + b w^2 + w^3$, với các vòng cổ $000$, $001$, $011$ và $111$, trong đó $0$ là trắng và $1$ là đen, đọc từ $w^3$ đến $b^3$.
2. Hệ số của $b^3 w^3$ là 2. Ba mặt đen gặp nhau tại một đỉnh, hoặc hai trong số chúng đối diện nhau và mặt thứ ba nối chúng, tạo thành một dải quanh hình lập phương.
3. Theo từng số hạng: $70 + 6 \cdot 2 + 3 \cdot 6 + 8 \cdot 4 + 6 \cdot 6 = 168$, và $168/24 = 7$.
:::

::: answer chk:pol-graphs
1. Cặp $\{4, 5\}$ được giữ cố định, các cặp $\{1, 2\}, \{2, 3\}, \{1, 3\}$ tạo thành một chu trình độ dài 3, và 6 cặp có một đỉnh trong mỗi chu trình tạo thành một chu trình độ dài 6.
2. Hệ số của $y^3$: $20$ từ $(1 + y)^6$, $9 \cdot 4$ từ $9 (1 + y)^2 (1 + y^2)^2$, $8 \cdot 2$ từ $8 (1 + y^3)^2$ và $0$ từ số hạng cuối. Vậy $(20 + 36 + 16)/24 = 3$.
3. Hệ số của $x^4$ trong $(1 - x)^{-1} (1 - x^2)^{-1} (1 - x^3)^{-2}$ là 5, nên $c_4 = 11 - 5 = 6$: đường đi, hình sao, chu trình độ dài 4, tam giác có thêm một cạnh treo, chu trình độ dài 4 có một đường chéo và $K_4$.
:::

::: answer chk:pol-trees
1. $1 + p_1 t + \frac{1}{2} (p_1^2 + p_2) t^2 + \frac{1}{6} (p_1^3 + 3 p_1 p_2 + 2 p_3) t^3 + \dots$, và hệ số cuối là $Z(S_3)$.
2. Với $R = 1 + x + x^2 + 2 x^3 + \dots$, các hệ số của $x^3$ trong $R^3$, $R(x) R(x^2)$ và $R(x^3)$ là $13$, $3$ và $1$. Vậy $r_4 = (13 + 9 + 2)/6 = 4$. Đó là bốn gốc butyl. Liên kết tự do nằm ở đầu của một mạch 4 nguyên tử hoặc ở nguyên tử thứ hai của mạch, hoặc ở đầu hay ở tâm của một mạch phân nhánh.
3. Các ankan được đánh dấu cho 4, các cặp gốc cho 3 và các cặp bằng nhau cho 1, nên $a_4 = 4 - (3 - 1) = 2$.
:::

## Bài tập

::: solution exr:pol-fixed-points
1. $\rho^r$ có $\gcd(r, 8)$ chu trình độ dài $8/\gcd(r, 8)$. Vậy $\rho^0$ giữ cố định 256 từ, $\rho^4$ giữ cố định 16 từ, $\rho^2$ và $\rho^6$ mỗi phép giữ cố định 4 từ, và bốn phép xoay lẻ mỗi phép giữ cố định 2 từ.
2. $(256 + 16 + 2 \cdot 4 + 4 \cdot 2)/8 = 288/8 = 36$. @eq:pol-necklaces cũng cho $(256 + 2^4 + 2 \cdot 2^2 + 4 \cdot 2)/8 = 36$.
3. Các phép xoay chẵn $\rho^0, \rho^2, \rho^4, \rho^6$. Quỹ đạo là $\{01010101, 10101010\}$, và $2 \cdot 4 = 8$.
:::

::: solution exr:pol-necklaces-five
1. $(3^5 + 4 \cdot 3)/5 = 51$.
2. Hệ số của $r^2 b^2 g$ trong $\frac{1}{5} (p_1^5 + 4 p_5)$ là $\frac{1}{5} \cdot \frac{5!}{2! \, 2! \, 1!} = 6$. Trực tiếp: một phép xoay khác $e$ có một chu trình gồm 5 vị trí, nên nó chỉ giữ cố định các từ một màu. Vậy mỗi từ trong 30 từ nằm trong một quỹ đạo gồm 5 từ, và có $30/5 = 6$ quỹ đạo.
3. Cả hai đều cho $3, 6, 11, 24, 51, 130, 315$.
:::

::: solution exr:pol-bracelets-four
1. Vòng tay: $Z(D_4)$ tại $k = 3$ là $(81 + 6 + 27 + 54)/8 = 21$. Vòng cổ: $(81 + 9 + 2 \cdot 3)/4 = 24$.
2. Với mỗi màu $a$ và hai màu còn lại $c, c'$, các vòng cổ $a a c c'$ và $a a c' c$ là ảnh gương của nhau và không phải là phép xoay của nhau. Đó là 3 cặp.
3. Theo @eq:pol-necklaces và @eq:pol-bracelets, cả hai số đếm đều là $2, 3, 4, 6, 8$ với $n = 1, \dots, 5$. Một vòng tay là một hoặc hai vòng cổ, nên hai số đếm bằng nhau nghĩa là nó luôn là một vòng cổ.
:::

::: solution exr:pol-tetrahedron
1. Quỹ đạo của một mặt có 4 mặt, và có 3 phép quay giữ một mặt tại chỗ, nên có 12 phép quay. Danh sách có $1 + 8 + 3 = 12$ phép quay, nên nó đầy đủ.
2. Trên các đỉnh: $\frac{1}{12} (p_1^4 + 8 p_1 p_3 + 3 p_2^2)$. Trên các cạnh: một phép quay một phần ba vòng di chuyển các cạnh thành hai chu trình độ dài 3, và một phép quay nửa vòng giữ cố định hai cạnh trên trục của nó và đổi chỗ bốn cạnh còn lại thành từng cặp, nên ta được $\frac{1}{12} (p_1^6 + 8 p_3^2 + 3 p_1^2 p_2^2)$.
3. Các đỉnh: $(16 + 32 + 12)/12 = 5$, với bảng kê $b^4 + b^3 w + b^2 w^2 + b w^3 + w^4$. Các cạnh: $(64 + 32 + 48)/12 = 12$.
:::

::: solution exr:pol-square-edges
1. Phép đồng nhất cho $p_1^4$, các phép xoay một phần tư vòng cho $p_4$ và phép xoay nửa vòng cho $p_2^2$. Một phép phản xạ qua một đường chéo đổi chỗ các cạnh thành hai cặp, $p_2^2$. Một phép phản xạ qua đường thẳng đi qua trung điểm của hai cạnh đối diện giữ cố định hai cạnh đó và đổi chỗ hai cạnh còn lại, $p_1^2 p_2$.
2. Tổng là $p_1^4 + 2 p_4 + 3 p_2^2 + 2 p_1^2 p_2$, chia cho 8. Trên các đỉnh, các phép phản xạ qua đường chéo cho $p_1^2 p_2$ và các phép còn lại cho $p_2^2$.
3. Hai số đếm là cùng một đa thức tại $p_j = k$.
:::

::: solution exr:pol-graphs-four
1. Một phép chuyển vị giữ cố định cặp nằm trong nó và cặp gồm hai điểm bất động của nó, và di chuyển 4 cặp còn lại thành hai chu trình độ dài 2. Hai phép chuyển vị rời nhau giữ cố định các cặp nằm trong chúng và cho $2 \binom{2}{2} = 2$ chu trình độ dài 2 giữa chúng. Một chu trình độ dài 3 cho một chu trình độ dài 3 bên trong và một chu trình độ dài 3 với điểm bất động. Một chu trình độ dài 4 cho một chu trình độ dài 4 và một chu trình độ dài 2. Với các số $1, 6, 3, 8, 6$ của các kiểu chu trình, kết quả là @eq:pol-pairs-4.
2. $\frac{1}{24} \bigl( (1 + y)^6 + 9 (1 + y)^2 (1 + y^2)^2 + 8 (1 + y^3)^2 + 6 (1 + y^2)(1 + y^4) \bigr) = 1 + y + 2 y^2 + 3 y^3 + 2 y^4 + y^5 + y^6$.
3. $S_6$ hoán vị 6 cặp theo mọi $720$ cách, nhưng nhóm cặp chỉ có $24$ phần tử. Dưới $S_6$, hai tập các cặp tương đương khi chúng có cùng cỡ, nên các lớp là 7 cỡ.
:::

::: solution exr:pol-congruences
1. Tổng là $n N_k(n)$, và $N_k(n)$ là một số nguyên.
2. Tổng là $n M_k(n)$, và theo @thm:mob-lyndon-count, $M_k(n)$ đếm các từ Lyndon.
3. Các ước của $p^2$ có $\mu(d) \ne 0$ là $1$ và $p$, nên tổng là $k^{p^2} - k^p$.
4. Với $\varphi(1), \varphi(2), \varphi(3), \varphi(6) = 1, 1, 2, 2$, tổng của phần 1 là $k^6 + k^3 + 2 k^2 + 2 k$.
:::

::: solution exr:pol-graph-counts
1. Tỉ số xấp xỉ $1.238$ với $n = 10$, $1.129$ với $n = 11$ và $1.072$ với $n = 12$.
2. Cả hai đều cho $1, 1, 2, 4, 6, 6, 6, 4, 2, 1, 1$ với $0, \dots, 10$ cạnh.
3. Hệ số của $x^5$ trong $\prod_{n \le 4} (1 - x^n)^{-c_n}$ với $c_1, \dots, c_4 = 1, 1, 2, 6$ là 13. Thừa số $(1 - x^5)^{-c_5}$ thêm vào $c_5$, nên $c_5 = 34 - 13 = 21$.
:::

::: hint exr:pol-polya-second-proof
Một hoán vị của các điểm giữ nguyên số điểm của mỗi màu. Ở phần 2, một cách tô màu được $g$ giữ cố định gán cho mỗi chu trình một màu, và đơn thức ứng với cách chọn đó trong tích khai triển là trọng số của nó. Ở phần 3, nhân số đếm cho $Y_a$ với $y_1^{a_1} \cdots y_k^{a_k}$ và lấy tổng theo $a$.
:::

::: hint exr:pol-pairs-five
Các kiểu chu trình của $S_5$ cho các số hạng sau. $1^5$ cho $p_1^{10}$ (1 hoán vị); $2\,1^3$ cho $p_1^4 p_2^3$ (10); $2^2\,1$ cho $p_1^2 p_2^4$ (15); $3\,1^2$ cho $p_1 p_3^3$ (20); $3\,2$ cho $p_1 p_3 p_6$ (20); $4\,1$ cho $p_2 p_4^2$ (30); $5$ cho $p_5^2$ (24). Tại $p_k = 2$, tổng là $4080/120 = 34$.
:::

::: hint exr:pol-cube-colours
Phần 1 cho 57 và 240. Ở phần 2, một phép quay một phần tư vòng và một phép quay nửa vòng quanh một trục qua cạnh đều cho $k^3$, và tính nguyên suy ra từ phép đếm. Ở phần 3, hệ số của $y_1 \cdots y_6$ chỉ đến từ $p_1^6$, và nó bằng $6!/24 = 30$. Phần 4 cho $168/24 = 7$.
:::

::: hint exr:pol-necklaces-ones
Đặt $p_d = 1 + y^d$ vào @prop:pol-cyclic-cycle-index. Hệ số của $y^j$ trong $(1 + y^d)^{n/d}$ là $\binom{n/d}{j/d}$ khi $d \mid j$, và bằng 0 trong trường hợp ngược lại. Với $n = 6$ và $j = 3$, tổng là $(20 + 2 \cdot 2)/6 = 4$: $000111$, $001011$, $001101$ và $010101$. Khi $\gcd(n, j) = 1$, không phép xoay nào khác $e$ giữ cố định một từ có $j$ hạt đen. Với $n = 2j + 1$, số này là số Catalan $C_j$.
:::

::: hint exr:pol-alcohols
Ba liên kết tự do của gốc cây tạo thành một đa tập gồm 3 đối tượng của $\mathcal{R}$, và nguyên tử hiđro là đối tượng cỡ 0. Các giá trị là $1, 1, 2, 4, 8, 17$. 8 gốc pentyl: 3 gốc từ mạch 5 nguyên tử, 4 gốc từ 2-metylbutan và 1 gốc từ neopentan. Ở phần 4, các nguyên tử cacbon tạo thành một mạch với liên kết tự do tại một trong các nguyên tử của nó, nên có $\lceil n/2 \rceil$ gốc như vậy.
:::

::: hint exr:pol-frobenius
Ở phần 1, $(g, g)$ giữ cố định $(x, x')$ khi và chỉ khi $g$ giữ cố định cả hai điểm, nên $g$ giữ cố định $\operatorname{fix}(g)^2$ cặp. Các cặp đường chéo $(x, x)$ tạo thành ít nhất một quỹ đạo, và các cặp gồm hai điểm khác nhau tạo thành ít nhất một quỹ đạo nữa. Với $C_n$, chỉ $e$ có điểm bất động, và trung bình của $\operatorname{fix}(g)^2$ là $n^2/n = n$. Ở phần 4, theo @thm:pol-burnside, trung bình của $\operatorname{fix}(g)$ là 1.
:::

::: hint exr:pol-redfield
Một song ánh với $h f = f g$ ánh xạ mỗi chu trình của $g$ lên một chu trình của $h$ có cùng độ dài. Nó được xác định bởi chu trình ảnh và ảnh của một điểm của mỗi chu trình. Áp dụng @thm:pol-burnside cho $G \times H$, nhóm có $\lvert G \rvert \lvert H \rvert$ phần tử. Với $C_3$, công thức cho $6 \cdot \frac{1}{9} + 3 \cdot \frac{4}{9} = 2$: các phép xoay và các phép phản xạ của $\{0, 1, 2\}$.
:::

::: hint exr:pol-polya-trees
Một cây phẳng có $n$ đỉnh, khi quên thứ tự, cho một cây có gốc, và mọi cây có gốc đều xuất hiện. Ở phần 2, $h_n \ge n^{n-1}/n!$, và theo công thức Stirling, $n^{n-1}/n!$ tăng như $e^n$. Các tỉ số $h_{n+1}/h_n$ tiến tới $1/\rho$ từ phía dưới, với sai số cấp $1/n$, và với $n^{-3/2}$, tỉ số là $\rho^{-1} (1 - 3/(2n) + \dots)$.
:::

::: hint exr:pol-cayley-isomers
Bỏ đi mọi lá của một cây có ít nhất 3 đỉnh làm giảm mỗi khoảng cách lớn nhất đi 1 và giữ nguyên tâm. Một cây có một đỉnh trung tâm là một đa tập các gốc có cùng chiều cao lớn nhất, có ít nhất hai gốc như vậy; một cây có một cạnh trung tâm là một cặp gốc có chiều cao bằng nhau. Có 18 đồng phân của $\mathrm{C}_8 \mathrm{H}_{18}$, và 11 cây có 8 đỉnh với bậc nhiều nhất 3, nên 7 đồng phân có một nguyên tử cacbon với 4 láng giềng cacbon.
:::
