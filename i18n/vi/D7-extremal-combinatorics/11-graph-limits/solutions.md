---
title: "Lời giải"
source: content/D7-extremal-combinatorics/11-graph-limits/solutions.md
source_hash: "13369cd1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:glim-opening
1. Các hàng là $0001$, $0011$, $0101$ và $1110$. Có 4 cạnh: $14$, $23$, $24$ và $34$. Số này khớp với $\frac{n^2}{4}$ khi $n = 4$.
2. Các cạnh $12$, $13$ và $23$ có các xác suất $\frac{1}{2}$, $\frac{1}{3}$ và $\frac{2}{3}$. Các cạnh này độc lập với nhau, nên đáp số là $\frac{1}{9}$.
3. Mỗi phần tử của ma trận là 0 hoặc 1 và cách $\frac{1}{2}$ một khoảng đúng bằng $\frac{1}{2}$. Do đó khoảng cách $L^1$ là $\frac{1}{2}$ với mọi đồ thị.
:::

::: answer chk:glim-graphons
1. Đồ thị có một tam giác, cho 6 ánh xạ, nên $t(K_3, G) = \frac{6}{125}$. Các bậc là $2, 2, 3, 2, 1$. Một ánh xạ của $P$ là một cách chọn đỉnh giữa và chọn hai đỉnh kề của đỉnh đó, có lặp lại. Do đó $t(P, G) = \frac{4 + 4 + 9 + 4 + 1}{125} = \frac{22}{125}$.
2. Hình sao: theo @eq:glim-product-density, hình sao có mật độ $\frac{1}{5} \cdot \left( \frac{1}{2} \right)^4 = \frac{1}{80}$, còn chu trình độ dài 4 có mật độ $\frac{1}{81}$.
3. Đồ thị mới có $m n$ đỉnh. Một ánh xạ từ $H$ vào đồ thị này là một ánh xạ từ $H$ vào $G$ cùng với một trong $m$ lựa chọn cho mỗi đỉnh của $H$. Do đó $\hom$ tăng lên $m^{v(H)}$ lần, và tổng số ánh xạ cũng vậy. (Nếu các nhóm là các khoảng, thì đồ thị mới còn có cùng graphon $W_G$.)
:::

::: answer chk:glim-cut-distance
1. Một khối có tích phân $\frac{1}{4}$. Với $I, J \subseteq \{1, 2\}$, tổng các giá trị trên $I \times J$ là $\pm 1$ hoặc $0$. Do đó chuẩn lát cắt là $\frac{1}{4}$.
2. Theo @thm:glim-counting, mật độ cạnh nằm giữa $0.49$ và $0.51$, và mật độ tam giác khác $\frac{1}{8}$ không quá $3 \cdot 0.01 = 0.03$.
3. Hiệu $W_{G'} - W_G$ không âm, nên tích phân lớn nhất là tích phân trên toàn bộ hình vuông. Hiệu này bằng 1 trên $2m$ khối có diện tích $\frac{1}{n^2}$.
:::

::: answer chk:glim-compactness
1. Giá trị trung bình của $x$ trên hai nửa là $\frac{1}{4}$ và $\frac{3}{4}$. Do đó các giá trị của $W_{\mathcal{P}}$ là $\frac{1}{16}$, $\frac{3}{16}$, $\frac{3}{16}$ và $\frac{9}{16}$. Trung bình của các giá trị này là $\frac{1}{4} = t(K_2, W)$.
2. Ánh xạ $\varphi$ đổi chỗ các chữ số thứ $1$ và thứ $n$ là một phép sắp xếp lại, và $W_1^\varphi = W_n$ hầu khắp nơi. Do đó $\delta_\square(W_n, W_1) = 0$. Với $n \ne m$, gọi $S$ là tập các $x$ có hai chữ số thứ $n$ và thứ $m$ là $0$ và $0$, và gọi $T$ là tập các $y$ có hai chữ số đó là $0$ và $1$. Trên $S \times T$, ta có $W_n = 1$ và $W_m = 0$, và diện tích là $\frac{1}{16}$. Do đó không có dãy con nào hội tụ theo chuẩn lát cắt.
3. Trong bổ đề yếu, ở chỗ năng lượng không vượt quá 1. Trong bước 3, ở chỗ các giá trị của các hàm bậc thang cần một dãy con hội tụ. Trong các bước 3 và 4, để dùng định lý hội tụ bị chặn và sự hội tụ của martingale.
:::

::: answer chk:glim-sampling
1. Theo @eq:glim-sample-density, xác suất là $t(K_3, W) = \frac{1}{27}$. Giá trị kỳ vọng của số cạnh là $\binom{n}{2} \cdot \frac{1}{4}$.
2. Mỗi đỉnh thuộc một trong hai phía, mỗi phía với xác suất $\frac{1}{2}$, một cách độc lập. Mọi cạnh giữa hai phía đều có mặt, và không có cạnh nào khác. Do đó đây là một đồ thị hai phía đầy đủ có hai phía với kích thước ngẫu nhiên.
3. Không. Các mật độ cạnh tiến đến $\frac{1}{2}$ với cả hai loại. Nhưng mật độ tam giác tiến đến $\frac{1}{4}$ với $n$ chẵn, và bằng 0 với $n$ lẻ.
:::

::: answer chk:glim-applications
1. Khi đó một khối mà $Z$ chiếm một tỉ lệ nhỏ nhưng dương sẽ giữ lại các cạnh của nó, và bước “một ánh xạ $\theta$ vào các khối tốt cho $t(H, W) > 0$” sẽ không còn đúng. Trong các khối như vậy, các điểm ngẫu nhiên $x_u, x_v$ có thể gần như luôn luôn cho một cặp ở ngoài $Z$, nên phần còn lại của $G_k$ vẫn có thể chứa $H$.
2. Đó là graphon của $K_3$: ba khoảng độ dài $\frac{1}{3}$, với 0 trên các khối đường chéo và 1 ở những nơi khác. Mật độ cạnh là $\frac{2}{3}$, và mật độ tam giác là $\frac{6}{27} = \frac{2}{9}$.
3. Theo @prop:glim-quasirandom, áp dụng cho $p = \frac{1}{2}$, các đồ thị hội tụ đến hằng số $\frac{1}{2}$. Do đó giới hạn là $\frac{1}{8}$.
:::

::: answer chk:glim-sidorenko
1. Đường đi là một cây, nên nó có tính chất này. Chu trình độ dài 5 không phải là đồ thị hai phía, nên nó không có tính chất này. Trong $K_{3,3}$ bỏ đi một cạnh, hai đỉnh của mỗi phía vẫn kề với toàn bộ phía bên kia, nên @thm:glim-cfs áp dụng được. Trong chu trình độ dài 6 với các đỉnh $1, \dots, 6$ và đường chéo $14$, đỉnh 1 kề với 2, 4 và 6, là toàn bộ một phía, nên @thm:glim-cfs áp dụng được.
2. Lấy tích phân theo điểm của một lá. Ta được nhân tử $p$, và còn lại một cây có ít hơn một cạnh. Sau $e(T)$ bước, kết quả là $p^{e(T)}$.
3. Ở đây $p = \frac{2000}{10\,000} = \frac{1}{5}$, nên $t(K_{2,3}, G) \ge \left( \frac{1}{5} \right)^6 = 0.000064$. Có $100^5 = 10^{10}$ ánh xạ, nên ít nhất $640\,000$ ánh xạ trong số đó là đồng cấu.
:::

::: answer chk:glim-status
1. Với một rừng $F$, đẳng thức xảy ra với mỗi graphon có mọi bậc bằng nhau, chẳng hạn với graphon của $K_2$, và graphon này không phải là hằng số.
2. Lấy tích phân của $W(x, y) W(y, z) W(z, x)$. Các tích phân của $r_1$, $r_2$ và $r_1 r_2$ bằng 0, và $r_1^2 = r_2^2 = 1$. Do đó một tích của ba số hạng của $W$ có tích phân bằng 0, trừ khi cả ba số hạng thuộc cùng một loại. Còn lại $\frac{1}{8} + \frac{1}{64} - \frac{1}{64} = \frac{1}{8}$, và $t(K_2, W) = \frac{1}{2}$.
3. Các biến $\xi_i$ là các điểm $x_i$, và $\lambda_{ij}$ quyết định $ij$ có phải là một cạnh hay không. Đồ thị đối xứng, nên các hàng và các cột dùng cùng các điểm. Biến $\alpha$ không xuất hiện, vì $W$ cố định.
:::

::: answer chk:glim-computing
1. Theo thứ tự trên chu trình, $S_v = \{1, v - 1\}$ với $3 \le v \le 6$, nên các tập này có không quá 2 phần tử. Nếu ba đỉnh của một phía đứng trước, thì $S_4$ chứa cả ba đỉnh đó.
2. Với $J = \{1, 2\}$, tổng của cả hai hàng đều bằng 0, nên $I$ là rỗng và phép tìm kiếm kết thúc với 0. Với $J = \{1\}$, phép tìm kiếm tìm được $I = \{1\}$ cho dấu dương và $I = \{2\}$ cho dấu âm, và giá trị $\frac{1}{4}$, chính là chuẩn lát cắt. Đó là lý do phép tìm kiếm dùng nhiều điểm bắt đầu ngẫu nhiên.
3. Ta có $t(K_2, G) = \frac{2 e(G)}{400}$, và giá trị trung bình của $e(G)$ là $\frac{190}{4}$. Do đó giá trị trung bình cần tìm là $\frac{95}{400} = 0.2375$. Nhân tử $1 - \frac{1}{20}$ là do đường chéo.
:::

## Bài tập

::: solution exr:glim-two-blocks
Ta có $t(K_2, W) = \frac{1}{4} \left( 1 + \frac{1}{2} + \frac{1}{2} + 0 \right) = \frac{1}{2}$. Với tam giác, có 8 cách chọn các khối. Nếu cả ba điểm nằm trong khối thứ nhất, thì tích là 1. Nếu có đúng một điểm nằm trong khối thứ hai, trường hợp này xảy ra theo 3 cách, thì tích là $1 \cdot \frac{1}{2} \cdot \frac{1}{2}$. Trong các trường hợp còn lại, có ít nhất hai điểm nằm trong khối thứ hai, và tích là 0. Do đó $t(K_3, W) = \frac{1}{8} \left( 1 + \frac{3}{4} \right) = \frac{7}{32}$.
:::

::: solution exr:glim-constant
Hàm dưới dấu tích phân là hằng số $p^{e(H)}$, nên $t(H, W) = p^{e(H)}$. Số này như nhau với mọi $p$ khi và chỉ khi $H$ không có cạnh. Khi đó số này bằng 1.
:::

::: solution exr:glim-path-c5
Chọn đỉnh giữa theo 5 cách và mỗi đầu mút theo 2 cách. Ta được $5 \cdot 2 \cdot 2 = 20$ ánh xạ. Hai đầu mút khác nhau trong $5 \cdot 2 \cdot 1 = 10$ ánh xạ, và đó là các đơn ánh. Do đó $t(P, C_5) = \frac{20}{125} = \frac{4}{25}$.
:::

::: solution exr:glim-complete-bipartite
Graphon bằng 0 trên $[0, \frac{1}{2})^2$ và trên $[\frac{1}{2}, 1]^2$, và bằng 1 ở những nơi khác. Đó là graphon của $K_2$. Do đó $t(K_2, W) = \frac{2}{4} = \frac{1}{2}$. Trong 16 ánh xạ từ chu trình độ dài 4 vào $K_2$ có 2 đồng cấu, nên $t(C_4, W) = \frac{1}{8}$. Tam giác không có đồng cấu nào như vậy, nên $t(K_3, W) = 0$.
:::

::: solution exr:glim-cut-l1
1. Với mọi $S$ và $T$, ta có $\lvert \int_{S \times T} U \rvert \le \int_{S \times T} \lvert U \rvert \le \lVert U \rVert_1$. Nếu $U \ge 0$, thì $S = T = [0, 1]$ cho đẳng thức.
2. Ta có $\lvert U \rvert = 1$ ở mọi nơi, nên $\lVert U \rVert_1 = 1$. Với hai cột khác nhau $j$ và $l$, ta có $\sum_i u_{ij} u_{il} = \sum_i (-1)^{i \cdot (j + l)} = 0$, vì $j$ và $l$ khác nhau ở một vị trí nào đó, và khi đổi chữ số của $i$ ở vị trí này thì dấu thay đổi. Với $j = l$, tổng này là $n$. Do đó với các tập tên $I$ và $J$, ta có
$$ \Big\lvert \sum_{i \in I} \sum_{j \in J} u_{ij} \Big\rvert \le \lvert I \rvert^{1/2} \Big( \sum_i \Big( \sum_{j \in J} u_{ij} \Big)^2 \Big)^{1/2} = \lvert I \rvert^{1/2} \big( n \lvert J \rvert \big)^{1/2} \le n^{3/2} . $$
Theo @eq:glim-cut-steps, ta chia cho $n^2$ và được $\lVert U \rVert_\square \le \frac{1}{\sqrt{n}}$.
:::

::: solution exr:glim-cut-functions
1. Viết $f = f^+ - f^-$ và $g = g^+ - g^-$ với các phần dương và các phần âm, có giá trị trong $[0, 1]$. Tích phân là tổng của bốn tích phân có dấu, và theo Phần 1 của @lem:glim-cut-functions, mỗi tích phân trong số đó có giá trị tuyệt đối không vượt quá $\lVert U \rVert_\square$.
2. Cho $U$ là hàm bậc thang có hai khối độ dài $\frac{1}{2}$ và có các giá trị $1$ trên các khối đường chéo và $-1$ trên các khối còn lại. Cho $f = g = 1$ trên $[0, \frac{1}{2})$ và $f = g = -1$ ở những nơi khác. Khi đó $f(x) U(x, y) g(y) = 1$ ở mọi nơi, nên tích phân bằng 1. Chuẩn lát cắt là $\frac{1}{4}$, theo câu hỏi thứ nhất của @sec:glim-cut-distance.
:::

::: solution exr:glim-distance-zero
1. Cho $\varphi$ đổi chỗ hai khoảng $[\frac{1}{4}, \frac{1}{2})$ và $[\frac{1}{2}, \frac{3}{4})$ bằng phép tịnh tiến. Ánh xạ này đổi chỗ hai chữ số nhị phân đầu tiên của $x$. Đẳng thức $U(x, y) = 1$ có nghĩa là các chữ số đầu tiên bằng nhau, sai khác một tập có độ đo 0. Do đó $U^\varphi = W$ hầu khắp nơi, và $\delta_\square(U, W) = 0$. Các hàm $U$ và $W$ khác nhau nếu $x$ và $y$ trùng nhau ở đúng một trong hai chữ số. Xác suất của điều này là $\frac{1}{2}$, nên $\lVert U - W \rVert_1 = \frac{1}{2}$.
2. Chia $[0, 1)$ thành các khoảng $K_l = [\frac{l-1}{2n}, \frac{l}{2n})$ với $1 \le l \le 2n$. Cho $\varphi$ tịnh tiến $K_{2l-1}$ đến $K_l$ và $K_{2l}$ đến $K_{n+l}$ với $1 \le l \le n$. Với $x \in K_{2l-1} \cup K_{2l} = [\frac{l-1}{n}, \frac{l}{n})$, số $\{2\varphi(x)\}$ nằm trong cùng khoảng $[\frac{l-1}{n}, \frac{l}{n})$. Do đó $\lvert \{2 \varphi(x)\} - x \rvert \le \frac{1}{n}$ và $\lvert W^\varphi(x, y) - xy \rvert \le \frac{2}{n}$. Từ đó $\delta_\square(U, W) \le \frac{2}{n}$ với mọi $n$.

   Bây giờ giả sử $\lVert U - W^\varphi \rVert_\square = 0$ với một phép sắp xếp lại $\varphi$. Khi đó $U = W^\varphi$ hầu khắp nơi. Ta lấy tích phân theo $y$. Vì $\int_0^1 \{2 \varphi(y)\} \, dy = \int_0^1 \{2y\} \, dy = \frac{1}{2}$, ta được $x = \{2\varphi(x)\}$ với hầu hết mọi $x$. Do đó $\varphi(x) = \frac{x}{2}$ hoặc $\varphi(x) = \frac{x + 1}{2}$. Gọi $A$ là tập các $x$ thuộc trường hợp thứ nhất. Vì $\varphi$ bảo toàn độ đo, ta có $\lvert A \rvert = \lvert \varphi^{-1}([0, \frac{1}{2})) \rvert = \frac{1}{2}$. Tập $S = \{ \frac{x}{2} : x \in A \}$ có độ đo $\frac{1}{4}$. Nhưng $\varphi^{-1}(S)$ là $A$, sai khác một tập có độ đo 0, nên có độ đo $\frac{1}{2}$. Đây là một mâu thuẫn.
:::

::: solution exr:glim-stars
1. Với điểm $x$ của tâm hình sao được cố định, các điểm của $r$ lá độc lập với nhau, và mỗi tích phân theo một lá cho $d_W(x)$.
2. Đặt $q = \int_0^1 d_W = t(K_2, W)$. Theo bất đẳng thức Jensen, cho hàm $u^{r/2}$ và cho hàm $u^2$, ta có $\int d_W^r \ge \left( \int d_W^2 \right)^{r/2} \ge q^r$. Nếu hai đầu của dãy bất đẳng thức này bằng nhau, thì $\int d_W^2 = q^2$, nghĩa là $\int (d_W - q)^2 = 0$. Do đó $d_W = q$ hầu khắp nơi. Nếu $d_W$ là hằng số, thì cả hai vế đều là $q^r$.
3. Ta có $d_W(x) = x$, nên mật độ là $\int_0^1 x^r \, dx = \frac{1}{r+1}$.
:::

::: solution exr:glim-c4-equality
Cả hai bước trong @eq:glim-four-cycle đều là đẳng thức. Bước thứ hai cho $\int d_W^2 = p^2 = \left( \int d_W \right)^2$. Do đó $\int (d_W - p)^2 = 0$, và $d_W = p$ hầu khắp nơi. Với $U = W - p$, điều này có nghĩa là $\int U(x, y) \, dy = 0$ với hầu hết mọi $x$.

Ta thay $W = p + U$ vào $t(C_4, W)$ và khai triển tích. Mỗi số hạng ứng với một tập $E$ các cạnh của chu trình độ dài 4 mang nhân tử $U$, còn các cạnh khác mang $p$. Nếu $E$ khác rỗng và không phải là toàn bộ chu trình, thì có một đỉnh nằm trên đúng một cạnh của $E$, và tích phân theo điểm của đỉnh này bằng 0. Do đó $p^4 = t(C_4, W) = p^4 + t(C_4, U)$, và $t(C_4, U) = 0$.

Đặt $K(x, y) = \int_0^1 U(x, z) U(y, z) \, dz$. Khi đó $\int K^2 = t(C_4, U) = 0$, nên $K = 0$ hầu khắp nơi. Với một tập $S$, ta có
$$ \int_0^1 \Big( \int_S U(x, z) \, dx \Big)^2 dz = \int_{S \times S} K = 0 . $$
Do đó $\int_S U(x, z) \, dx = 0$ với hầu hết mọi $z$, và $\int_{S \times T} U = 0$ với mọi tập $S$ và $T$. Vậy $\lVert U \rVert_\square = 0$, và $U = 0$ hầu khắp nơi, như ta đã thấy sau @def:glim-cut-norm.
:::

::: solution exr:glim-triangle-fails
Trong 8 cách chọn các khối, có 2 cách đặt cả ba điểm vào một khối, với tích $a^3$. Trong 6 cách còn lại, hai điểm nằm trong một khối và điểm thứ ba nằm trong khối kia, với tích $a b^2$. Do đó
$$ t(K_3, W) = \frac{2a^3 + 6ab^2}{8} = \frac{(a+b)^3 + (a-b)^3}{8} = p^3 + \Big( \frac{a-b}{2} \Big)^3 . $$
Với mỗi $p$ thỏa mãn $0 < p < 1$, lấy $a = p - \eta$ và $b = p + \eta$ với một số $\eta > 0$ nhỏ. Khi đó mật độ tam giác là $p^3 - \eta^3 < p^3$.
:::

::: solution exr:glim-bipartite
Nếu $H$ không phải là đồ thị hai phía, thì không có đồng cấu nào từ $H$ vào $K_2$. Do đó $t(H, K_2) = 0$, và $H$ có ít nhất một cạnh. Nhưng $t(K_2, K_2)^{e(H)} = 2^{-e(H)} > 0$. Vậy $H$ không có tính chất này.

Bây giờ cho $W(x, y) = \mathbf{1}_S(x) \mathbf{1}_S(y)$ và $s = \lvert S \rvert$. Gọi $r$ là số đỉnh không cô lập của $H$. Hàm dưới dấu tích phân bằng 1 nếu các điểm của mọi đỉnh này thuộc $S$, và bằng 0 nếu không, nên $t(H, W) = s^r$. Tổng các bậc là $2 e(H)$, nên $r \le 2 e(H)$. Vì $0 \le s \le 1$, ta được $t(H, W) = s^r \ge s^{2 e(H)} = t(K_2, W)^{e(H)}$.
:::

::: solution exr:glim-c6
1. Một đồng cấu từ $C_k$ vào $G$ là một hành trình đóng có $k$ bước. Số các hành trình này là vết của $A^k$, trong đó $A$ là ma trận kề, và vết này là $\sum_i \lambda_i^k$. Chia cho $n^k$.
2. Gọi $\mathbf{1}$ là vectơ có mọi tọa độ bằng 1. Theo định lý phổ, ta có $\lambda_1 \ge \frac{\mathbf{1}^{\mathsf T} A \mathbf{1}}{n} = \frac{2 e(G)}{n} = n \, t(K_2, G) \ge 0$. Mọi số hạng $\lambda_i^6$ đều lớn hơn hoặc bằng 0, nên $t(C_6, G) \ge \left( \frac{\lambda_1}{n} \right)^6 \ge t(K_2, G)^6$. Như ta đã thấy sau @def:glim-sidorenko, nếu bất đẳng thức đúng với mọi đồ thị thì nó cũng đúng với mọi graphon.
3. Đặt $q_i = \lambda_i^2$. Số $q_i$ lớn nhất không vượt quá $\left( \sum_i q_i^2 \right)^{1/2}$. Do đó $\sum_i q_i^3 \le \left( \sum_i q_i^2 \right)^{1/2} \sum_i q_i^2 = \left( \sum_i \lambda_i^4 \right)^{3/2}$. Đây là $t(C_6, G)^2 \le t(C_4, G)^3$. Với một graphon $W$, lấy các đồ thị $G_n$ thỏa mãn $\delta_\square(G_n, W) \to 0$ (@thm:glim-sampling). Cả hai mật độ đều hội tụ theo @thm:glim-counting.
:::

::: solution exr:glim-weak
1. Cho $R$ là một tích của hai phần của $\mathcal{P}$ có diện tích dương. Tập này là hợp của các khối của $\mathcal{P}'$. Do đó $\int_R W_{\mathcal{P}'} = \int_R W = \int_R W_{\mathcal{P}}$. Vì $W_{\mathcal{P}}$ là hằng số trên $R$, ta cũng có $\int_R W_{\mathcal{P}'} W_{\mathcal{P}} = \int_R W_{\mathcal{P}}^2$. Tổng theo mọi $R$ cho $\int W_{\mathcal{P}'} W_{\mathcal{P}} = q(\mathcal{P})$, và do đó $\int (W_{\mathcal{P}'} - W_{\mathcal{P}})^2 = q(\mathcal{P}') - 2 q(\mathcal{P}) + q(\mathcal{P})$.
2. Gọi $\mathcal{P}'$ là phân hoạch mới. Các tập $S$ và $T$ là hợp của các phần của phân hoạch này, nên $\int_{S \times T} W = \int_{S \times T} W_{\mathcal{P}'}$. Theo bất đẳng thức Cauchy-Schwarz, ta có
$$ \varepsilon^2 < \Big( \int_{S \times T} (W_{\mathcal{P}'} - W_{\mathcal{P}}) \Big)^2 \le \lvert S \rvert \lvert T \rvert \int (W_{\mathcal{P}'} - W_{\mathcal{P}})^2 \le q(\mathcal{P}') - q(\mathcal{P}) . $$
3. Bắt đầu với $\mathcal{P}_0$. Chừng nào $\lVert W - W_{\mathcal{P}} \rVert_\square > \varepsilon$, thì vẫn có các tập $S$ và $T$ như trong Phần 2, và ta chia mỗi phần thành không quá 4 phần. Sau $s$ bước, ta có $1 \ge q(\mathcal{P}) \ge s \varepsilon^2$, vì $0 \le W_{\mathcal{P}} \le 1$. Do đó quá trình dừng sau không quá $\frac{1}{\varepsilon^2}$ bước, với không quá $m_0 \, 4^{1/\varepsilon^2}$ phần. Chứng minh chỉ dùng các trung bình và bất đẳng thức Cauchy-Schwarz, và không dùng phát biểu nào về giới hạn. Vậy không có vòng luẩn quẩn.
:::

::: solution exr:glim-not-l1-compact
Cho $D_k$ là hàm $U$ trong Phần 2 của @exr:glim-cut-l1 với $n = 2^k$, và đặt $W_k = \frac{1}{2} (1 + D_k)$. Đây là một graphon có các giá trị 0 và 1. Với mọi phép sắp xếp lại $\varphi$, ta có $\lVert W_k^\varphi - \frac{1}{2} \rVert_\square = \frac{1}{2} \lVert D_k \rVert_\square \le \frac{1}{2} \cdot 2^{-k/2}$ và $\lVert W_k^\varphi - \frac{1}{2} \rVert_1 = \frac{1}{2}$.

Giả sử $\lVert W_{k_j}^{\varphi_j} - U \rVert_1 \to 0$ với một dãy con. Khi đó sự hội tụ cũng đúng theo chuẩn lát cắt, và $\lVert U - \frac{1}{2} \rVert_\square \le \lVert U - W_{k_j}^{\varphi_j} \rVert_\square + \lVert W_{k_j}^{\varphi_j} - \frac{1}{2} \rVert_\square \to 0$. Do đó $U = \frac{1}{2}$ hầu khắp nơi. Nhưng khi đó $\lVert W_{k_j}^{\varphi_j} - U \rVert_1 = \frac{1}{2}$ với mọi $j$, mâu thuẫn.
:::

::: solution exr:glim-disjoint-copies
1. Theo @eq:glim-disjoint-union, ta có $t(kH, W) = t(H, W)^k$, và $e(kH) = k \, e(H)$. Với các số $u, v \ge 0$, ta có $u^k \ge v^k$ khi và chỉ khi $u \ge v$. Dùng điều này với $u = t(H, W)$ và $v = t(K_2, W)^{e(H)}$.
2. Một ánh xạ từ $V(H)$ vào $V(G) \times V(G')$ là một cặp ánh xạ, và là một đồng cấu vào $G \times G'$ khi và chỉ khi cả hai ánh xạ đều là đồng cấu. Do đó $t(H, G \times G') = t(H, G) \, t(H, G')$, và đẳng thức tương tự đúng với $K_2$. Gọi $G^k$ là tích của $k$ bản sao của $G$. Giả thiết cho $G^k$ nói rằng $t(H, G)^k \ge c \, t(K_2, G)^{k e(H)}$. Ta lấy căn bậc $k$ và cho $k \to \infty$. Vì $c^{1/k} \to 1$, ta được $t(H, G) \ge t(K_2, G)^{e(H)}$ với mọi đồ thị $G$. Như ta đã thấy sau @def:glim-sidorenko, từ đó suy ra tính chất cần chứng minh.
:::

::: solution exr:glim-growing
1. Gọi $P_n$ là hàm bậc thang trên các khối $I_i \times I_j$ với giá trị $\left( \frac{\min(i, j)}{\max(i, j)} \right)^s$ khi $i \ne j$ và 0 khi $i = j$. Các phần tử của ma trận của $G_n$ với $i < j$ độc lập với nhau, và giá trị trung bình của chúng là các giá trị của $P_n$. Do đó cận @eq:glim-sample-tail đúng với cùng chứng minh, và hầu chắc chắn $\lVert W_{G_n} - P_n \rVert_\square \to 0$. Bây giờ cho $0 < x < y \le 1$, và cho $x \in I_i$ và $y \in I_j$, trong đó $i$ và $j$ phụ thuộc vào $n$. Khi đó $\frac{i}{n} \to x$ và $\frac{j}{n} \to y$. Với $n$ lớn, ta có $i < j$, và $P_n(x, y) = \left( \frac{i}{j} \right)^s \to \left( \frac{x}{y} \right)^s = W(x, y)$. Theo tính đối xứng, $P_n \to W$ hầu khắp nơi, và theo @cor:mct-bounded, ta có $\lVert P_n - W \rVert_1 \to 0$. Từ đó suy ra khẳng định, vì $\lVert P_n - W \rVert_\square \le \lVert P_n - W \rVert_1$.
2. Theo @thm:glim-counting, giới hạn là
$$ t(K_2, W) = 2 \int_0^1 \int_0^y \Big( \frac{x}{y} \Big)^s dx \, dy = 2 \int_0^1 \frac{y}{s+1} \, dy = \frac{1}{s+1} . $$
Giới hạn này bằng $\frac{1}{2}$ khi $s = 1$, ứng với đồ thị lớn dần của @sec:glim-opening. Khi $s \to 0$, nó tiến đến 1: gần như mọi cặp đều là cạnh. Khi $s \to \infty$, nó tiến đến 0: một đỉnh mới chủ yếu được nối với các đỉnh không cũ hơn nhiều, và số đỉnh này nhỏ.
:::

::: solution exr:glim-cube
1. Ánh xạ này đổi chỗ $010$ với $100$ và $011$ với $101$. Gọi $x_1, x_2, x_3, x_4$ là các điểm của $000, 001, 110, 111$. Giữa bốn đỉnh này có các cạnh từ $000$ đến $001$ và từ $110$ đến $111$. Các đỉnh $100$ và $101$ kề nhau, $100$ kề với $000$ và $110$, còn $101$ kề với $001$ và $111$. Tích phân theo các điểm $u$ và $v$ của $100$ và $101$ là
$$ k = \int W(u, x_1) W(u, x_3) W(u, v) W(v, x_2) W(v, x_4) \, du \, dv . $$
Các điểm của $010$ và $011$ cho cùng tích phân đó, và không có cạnh nào nối hai cặp này. Do đó có $2 + 5 + 5 = 12$ cạnh, và công thức đúng.
2. Đặt $w = W(x_1, x_2) W(x_3, x_4)$. Khi đó $\int w = p^2$. Tích phân $\int w k$ ứng với đồ thị gồm các đường đi $x_1 u x_3$ và $x_2 v x_4$ cùng các cạnh $x_1 x_2$, $uv$ và $x_3 x_4$. Đây là $R$, với $a, b, c = x_1, u, x_3$ và $a', b', c' = x_2, v, x_4$. Bất đẳng thức Cauchy-Schwarz cho $\sqrt{w}$ và $\sqrt{w} \, k$ cho $t(R, W)^2 = \left( \int w k \right)^2 \le \int w \cdot \int w k^2 = p^2 \, t(Q_3, W)$.
3. Ánh xạ đổi chỗ $a$ với $c$ và $a'$ với $c'$ là một đối xứng của $R$ và giữ cố định $b$ và $b'$. Gọi $y$ và $y'$ là các điểm của $b$ và $b'$, và đặt $l(y, y') = \int W(y, u) W(u, v) W(v, y') \, du \, dv$. Khi đó $t(R, W) = \int W(y, y') \, l(y, y')^2 \, dy \, dy'$ và $t(C_4, W) = \int W(y, y') \, l(y, y') \, dy \, dy'$. Theo bất đẳng thức Cauchy-Schwarz, $t(C_4, W)^2 \le p \, t(R, W)$. Cùng với @eq:glim-four-cycle, ta có
$$ t(Q_3, W) \ge \frac{t(R, W)^2}{p^2} \ge \frac{t(C_4, W)^4}{p^4} \ge \frac{p^{16}}{p^4} = p^{12} . $$
Với $p = 0$, bất đẳng thức là tầm thường. Vậy $Q_3$ có tính chất Sidorenko.
4. Mỗi phía của $Q_3$ có 4 đỉnh, và mỗi đỉnh có bậc 3. Do đó không có đỉnh nào kề với toàn bộ một phía.
:::

::: solution exr:glim-ten-graphs
Mẫu đầu tiên của một bộ sinh số ngẫu nhiên với hạt giống 1 cho hàng thứ hai.

| đồ thị | $K_2$ | $P_2$ | $P_3$ | $K_{1,3}$ | $K_3$ |
| --- | --- | --- | --- | --- | --- |
| mẫu | 0.2812 | 0.1047 | 0.0388 | 0.0429 | 0.0489 |
| giới hạn | 0.2500 | 0.0833 | 0.0278 | 0.0313 | 0.0370 |

| đồ thị | $C_4$ | $C_5$ | $C_6$ | $K_4$ | $K_{2,3}$ |
| --- | --- | --- | --- | --- | --- |
| mẫu | 0.0194 | 0.0070 | 0.0026 | 0.0057 | 0.0044 |
| giới hạn | 0.0123 | 0.0041 | 0.0014 | 0.0039 | 0.0023 |

Ở đây $P_e$ là đường đi có $e$ cạnh. Trong mẫu này, các điểm lớn hơn bình thường, và cả mười mật độ cùng lúc đều quá lớn: cùng 100 điểm đó xuất hiện trong mọi mật độ.

Trung bình trên nhiều mẫu không phải là giới hạn, vì các ánh xạ không phải là đơn ánh có một giá trị trung bình khác. Với $K_2$, các ánh xạ như vậy cho 0, nên giá trị trung bình là $0.99 \cdot \frac{1}{4} = 0.2475$. Với $C_4$, các ánh xạ có bốn đỉnh khác nhau cho $0.99 \cdot 0.98 \cdot 0.97 \cdot \frac{1}{81} \approx 0.01162$. Các ánh xạ đồng nhất một cặp đỉnh đối diện cho $2 \cdot \frac{0.99 \cdot 0.98}{100} \cdot \frac{1}{12} \approx 0.00162$, và các ánh xạ đồng nhất cả hai cặp cho $\frac{0.99}{100^2} \cdot \frac{1}{4} \approx 0.00002$. Giá trị trung bình vào khoảng $0.0133$, lớn hơn $\frac{1}{81} \approx 0.0123$. Hiệu này tiến đến 0 với cấp $\frac{1}{n}$.
:::

::: solution exr:glim-lean-walks
Số hành trình có một cạnh là tổng của mọi bậc, và số hành trình có hai cạnh là tổng bình phương của các bậc. Do đó khẳng định là bất đẳng thức Cauchy-Schwarz cho các bậc. Đây cũng là trường hợp $r = 2$ của @exr:glim-stars cho $W_G$: bất đẳng thức $t(K_{1,2}, G) \ge t(K_2, G)^2$ có nghĩa là $\frac{w_2}{n^3} \ge \frac{w_1^2}{n^4}$, với $w_1$ và $w_2$ là số các hành trình có một cạnh và có hai cạnh.

```lean
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Combinatorics.SimpleGraph.Finite
import Mathlib.Tactic

open Finset

variable {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]

def walks1 : Finset (V × V) := univ.filter fun e => G.Adj e.1 e.2

def walks2 : Finset (V × V × V) :=
  univ.filter fun t => G.Adj t.2.1 t.1 ∧ G.Adj t.2.1 t.2.2

theorem degree_sum (v : V) : G.degree v = ∑ w, if G.Adj v w then 1 else 0 := by
  rw [← G.card_neighborFinset_eq_degree, G.neighborFinset_eq_filter, card_filter]

theorem card_walks1 : (walks1 G).card = ∑ v, G.degree v := by
  simp only [walks1, card_filter, Fintype.sum_prod_type, degree_sum]

theorem card_walks2 : (walks2 G).card = ∑ v, G.degree v ^ 2 := by
  simp only [walks2, card_filter, Fintype.sum_prod_type, degree_sum]
  rw [sum_comm]
  refine sum_congr rfl fun v _ => ?_
  rw [sq, sum_mul_sum]
  refine sum_congr rfl fun u _ => sum_congr rfl fun w _ => ?_
  split_ifs <;> simp_all

theorem walks (G : SimpleGraph V) [DecidableRel G.Adj] :
    (walks1 G).card ^ 2 ≤ Fintype.card V * (walks2 G).card := by
  rw [card_walks1, card_walks2]
  exact sq_sum_le_card_mul_sum_sq
```

Trong `walks2`, phần tử thứ nhất của bộ ba là $u$, phần tử thứ hai là $v$ và phần tử thứ ba là $w$, và điều kiện $uv$ được viết là `G.Adj v u`.
:::
