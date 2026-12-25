---
title: "Bài tập"
source: content/D7-extremal-combinatorics/11-graph-limits/exercises.md
source_hash: "f9998a7d"
translator: agent
reviewed_by: ""
---

::: exercise exr:glim-two-blocks {level=1}
Cho $W$ là hàm bậc thang có hai khối độ dài $\frac{1}{2}$ và các giá trị $w_{11} = 1$, $w_{12} = w_{21} = \frac{1}{2}$ và $w_{22} = 0$. Tìm $t(K_2, W)$ và $t(K_3, W)$.
:::

::: exercise exr:glim-constant {level=1}
Cho $0 \le p \le 1$. Tìm $t(H, W)$ với hằng số $W = p$ và với mọi đồ thị $H$. Với những $H$ nào, số này như nhau với mọi $p$?
:::

::: exercise exr:glim-path-c5 {level=1}
Cho $P$ là đường đi có hai cạnh. Có bao nhiêu ánh xạ từ $P$ vào chu trình $C_5$ biến các cạnh thành các cạnh? Bao nhiêu ánh xạ trong số đó là đơn ánh? Tìm $t(P, C_5)$.
:::

::: exercise exr:glim-complete-bipartite {level=1}
Vẽ graphon của $K_{n,n}$ khi mọi đỉnh của một phía đứng trước các đỉnh của phía bên kia. Đồ thị nào có hai đỉnh và có cùng graphon này? Tìm các mật độ của $K_2$, $C_4$ và $K_3$.
:::

::: exercise exr:glim-cut-l1 {level=2}
1. Chứng minh rằng $\lVert U \rVert_\square \le \lVert U \rVert_1$ với mọi hàm đối xứng bị chặn $U$, và đẳng thức xảy ra khi $U \ge 0$.
2. Cho $n = 2^k$. Các hàng và các cột của ma trận $u$ có tên là các vectơ 0-1 độ dài $k$, và $u_{ij} = (-1)^{i \cdot j}$ với $i \cdot j = i_1 j_1 + \dots + i_k j_k$. Cho $U$ là hàm bậc thang có $n$ khối cùng độ dài và có các giá trị này. Chứng minh rằng $\lVert U \rVert_1 = 1$ và $\lVert U \rVert_\square \le \frac{1}{\sqrt{n}}$.
:::

::: exercise exr:glim-cut-functions {level=2}
1. Cho $f$ và $g$ là các hàm Borel trên $[0, 1]$ có giá trị trong $[-1, 1]$. Chứng minh rằng $\big\lvert \int f(x) \, U(x, y) \, g(y) \, dx \, dy \big\rvert \le 4 \lVert U \rVert_\square$ với mọi hàm đối xứng bị chặn $U$.
2. Tìm $U \ne 0$, $f$ và $g$ để có đẳng thức.
:::

::: exercise exr:glim-distance-zero {level=2}
1. Cho $U = 1$ trên $[0, \frac{1}{2}]^2$ và trên $[\frac{1}{2}, 1]^2$, và $U = 0$ ở những nơi khác. Cho $W(x, y) = 1$ nếu chữ số nhị phân thứ hai của $x$ và của $y$ bằng nhau, và $W(x, y) = 0$ nếu không. Chứng minh rằng $\delta_\square(U, W) = 0$, và tìm $\lVert U - W \rVert_1$.
2. Cho $U(x, y) = xy$ và $W(x, y) = \{2x\}\{2y\}$, trong đó $\{z\}$ là phần lẻ của $z$. Chứng minh rằng $\delta_\square(U, W) = 0$, nhưng $\lVert U - W^\varphi \rVert_\square > 0$ với mỗi phép sắp xếp lại $\varphi$. (Chia $[0, 1]$ thành $2n$ khoảng bằng nhau và hoán vị các khoảng này.)
:::

::: exercise exr:glim-stars {level=2}
Cho $K_{1,r}$ là hình sao có $r \ge 1$ cạnh.

1. Chứng minh rằng $t(K_{1,r}, W) = \int_0^1 d_W(x)^r \, dx$.
2. Với $r \ge 2$, chứng minh rằng $t(K_{1,r}, W) = t(K_2, W)^r$ khi và chỉ khi $d_W$ bằng một hằng số hầu khắp nơi.
3. Tìm $t(K_{1,r}, W)$ với graphon $W(x, y) = 1$ khi $x + y \ge 1$ và bằng 0 nếu không.
:::

::: exercise exr:glim-c4-equality {level=2}
Cho $W$ là một graphon thỏa mãn $t(C_4, W) = p^4$ với $p = t(K_2, W)$. Chứng minh rằng $W = p$ hầu khắp nơi. (Dùng đẳng thức trong cả hai bước của @eq:glim-four-cycle, và tính $t(C_4, U)$ với $U = W - p$. Sau đó chứng minh rằng từ $t(C_4, U) = 0$ suy ra $U = 0$.)
:::

::: exercise exr:glim-triangle-fails {level=2}
Cho $W$ là hàm bậc thang có hai khối độ dài $\frac{1}{2}$, có giá trị $a$ trên hai khối đường chéo và $b$ trên hai khối còn lại, và đặt $p = \frac{a+b}{2}$. Chứng minh rằng $t(K_3, W) = p^3 + \left( \frac{a - b}{2} \right)^3$. Với những $p$ nào thỏa mãn $0 < p < 1$, có một graphon như vậy có mật độ cạnh $p$ và có ít tam giác hơn hằng số $p$?
:::

::: exercise exr:glim-bipartite {level=2}
Chứng minh rằng một đồ thị có tính chất Sidorenko là đồ thị hai phía. Cũng chứng minh rằng với mọi đồ thị $H$ có $e(H) \ge 1$, mọi graphon $W$ có dạng $W(x, y) = \mathbf{1}_S(x) \mathbf{1}_S(y)$ đều thỏa mãn @eq:glim-sidorenko.
:::

::: exercise exr:glim-c6 {level=2}
Cho $G$ là một đồ thị có $n$ đỉnh, và gọi $\lambda_1 \ge \dots \ge \lambda_n$ là các trị riêng của ma trận kề của đồ thị này (@thm:spectral-real).

1. Chứng minh rằng $t(C_6, G) = \frac{1}{n^6} \sum_i \lambda_i^6$ và $t(C_4, G) = \frac{1}{n^4} \sum_i \lambda_i^4$.
2. Chứng minh rằng $\lambda_1 \ge n \, t(K_2, G)$, và suy ra rằng $C_6$ có tính chất Sidorenko.
3. Chứng minh rằng $t(C_6, W)^2 \le t(C_4, W)^3$ với mọi graphon $W$.
:::

::: exercise exr:glim-weak {level=3}
Chứng minh @lem:glim-weak theo các bước sau. Với một phân hoạch hữu hạn $\mathcal{P}$ của $[0, 1]$ thành các tập Borel, đặt $q(\mathcal{P}) = \int W_{\mathcal{P}}^2$.

1. Cho $\mathcal{P}'$ là một phân hoạch mịn hơn $\mathcal{P}$. Chứng minh rằng $q(\mathcal{P}') = q(\mathcal{P}) + \int (W_{\mathcal{P}'} - W_{\mathcal{P}})^2$.
2. Giả sử $\lvert \int_{S \times T} (W - W_{\mathcal{P}}) \rvert > \varepsilon$ với các tập $S$ và $T$ nào đó. Chia mỗi phần của $\mathcal{P}$ theo $S$ và theo $T$. Chứng minh rằng $q$ tăng thêm nhiều hơn $\varepsilon^2$.
3. Hoàn thành chứng minh. Tại sao không có vòng luẩn quẩn, mặc dù @thm:glim-compactness dùng bổ đề này?
:::

::: exercise exr:glim-not-l1-compact {level=3}
Tìm các graphon $W_1, W_2, \dots$ sao cho với mọi dãy con $(W_{n_j})$, không tồn tại một graphon $U$ và các phép sắp xếp lại $\varphi_j$ thỏa mãn $\lVert W_{n_j}^{\varphi_j} - U \rVert_1 \to 0$. (Dùng @exr:glim-cut-l1, và các graphon chỉ có các giá trị 0 và 1.)
:::

::: exercise exr:glim-disjoint-copies {level=3}
1. Cho $kH$ là hợp rời của $k \ge 1$ bản sao của $H$. Chứng minh rằng $kH$ có tính chất Sidorenko khi và chỉ khi $H$ có tính chất này.
2. Cho $H$ là một đồ thị có $e(H) \ge 1$, và giả sử có một $c > 0$ thỏa mãn $t(H, G) \ge c \, t(K_2, G)^{e(H)}$ với mọi đồ thị $G$ có ít nhất một đỉnh. Chứng minh rằng $H$ có tính chất Sidorenko. (Với các đồ thị $G$ và $G'$, cho $G \times G'$ là đồ thị có tập đỉnh $V(G) \times V(G')$, trong đó $(u, u')$ kề với $(v, v')$ nếu $uv$ và $u'v'$ là các cạnh. Tìm $t(H, G \times G')$.)
:::

::: exercise exr:glim-growing {level=3}
Cho $s > 0$. Các đỉnh $1, 2, 3, \dots$ lần lượt xuất hiện, và đỉnh $j$ được nối với mỗi đỉnh cũ hơn $i < j$ với xác suất $\left( \frac{i}{j} \right)^s$, trong đó mọi lựa chọn đều độc lập. Cho $G_n$ là đồ thị trên $n$ đỉnh đầu tiên, và cho $W(x, y) = \left( \frac{\min(x, y)}{\max(x, y)} \right)^s$ với $x, y > 0$, và bằng 0 ở những nơi khác.

1. Chứng minh rằng hầu chắc chắn $\lVert W_{G_n} - W \rVert_\square \to 0$. (So sánh $W_{G_n}$ với hàm bậc thang của các xác suất, như trong phần (a) của chứng minh của @thm:glim-sampling.)
2. Tìm giới hạn của $t(K_2, G_n)$. Với $s$ nào, giới hạn này bằng $\frac{1}{2}$? Điều gì xảy ra khi $s \to 0$ và khi $s \to \infty$?
:::

::: exercise exr:glim-cube {level=4 source=hatami2010}
Đồ thị của hình lập phương 3 chiều $Q_3$ có các đỉnh $000, 001, \dots, 111$, và hai đỉnh kề nhau nếu chúng khác nhau ở một chữ số. Hatami chứng minh rằng mọi đồ thị siêu lập phương đều có tính chất Sidorenko [@hatami2010]. Hãy chứng minh điều này cho $Q_3$. Cho $W$ là một graphon với $p = t(K_2, W) > 0$. Cho $R$ là đồ thị có các đỉnh $a, b, c, a', b', c'$ và 7 cạnh $ab, bc, a'b', b'c', aa', bb', cc'$: hai hình vuông có một cạnh chung.

1. Ánh xạ đổi chỗ hai chữ số đầu là một đối xứng của $Q_3$. Ánh xạ này giữ cố định bốn đỉnh $000, 001, 110, 111$. Cố định các điểm của bốn đỉnh này, và chứng minh rằng $t(Q_3, W) = \int_{[0,1]^4} W(x_1, x_2) W(x_3, x_4) \, k(x_1, x_2, x_3, x_4)^2 \, dx$, trong đó $k$ là một tích phân theo hai biến.
2. Dùng bất đẳng thức Cauchy-Schwarz, suy ra rằng $t(Q_3, W) \ge \dfrac{t(R, W)^2}{p^2}$.
3. Chứng minh tương tự rằng $t(R, W) \ge \dfrac{t(C_4, W)^2}{p}$, và hoàn thành chứng minh.
4. Tại sao @thm:glim-cfs không áp dụng được cho $Q_3$?
:::

::: exercise exr:glim-ten-graphs {level=2 compute=true}
Dùng `Sample`, `Product` và `Density` của `examples/D7/limits`. Lấy các mẫu $G$ có 100 điểm từ $W(x, y) = xy$ và tính $t(H, G)$ cho các đường đi có 1, 2 và 3 cạnh, $K_{1,3}$, $K_3$, $C_4$, $C_5$, $C_6$, $K_4$ và $K_{2,3}$. So sánh với @eq:glim-product-density. Trung bình trên nhiều mẫu có bằng giới hạn không?
:::

::: exercise exr:glim-lean-walks {level=2 lean=true}
Một *hành trình có một cạnh* trong một đồ thị hữu hạn là một cặp có thứ tự gồm hai đỉnh kề nhau, và một *hành trình có hai cạnh* là một bộ ba $(u, v, w)$ sao cho $uv$ và $vw$ là các cạnh. Chứng minh trong Lean với Mathlib rằng với một đồ thị có $n$ đỉnh, bình phương của số hành trình có một cạnh không vượt quá $n$ lần số hành trình có hai cạnh. Kết quả này suy ra từ @exr:glim-stars như thế nào?
:::

## Cùng trao đổi

- Giải thích cho một người bạn tại sao một bức ảnh chỉ có các chấm đen và trắng có thể trông như màu xám, và điều này liên quan gì đến giới hạn của các đồ thị ngẫu nhiên.
- Khoảng cách lát cắt bỏ qua tên của các điểm. Ở những chỗ nào trong chương này, các định lý sẽ sai nếu thay $\delta_\square(U, W)$ bằng $\lVert U - W \rVert_\square$?
- *Dạy lại cho người khác.* Đưa cho mỗi học sinh một số ngẫu nhiên giữa 0 và 1. Cho mỗi cặp có các số $x$ và $y$ bắt tay nhau nếu một số ngẫu nhiên thứ ba nhỏ hơn $xy$. Đếm số cái bắt tay và số tam giác, rồi so sánh với $\frac{1}{4}$ và $\frac{1}{27}$ của số mọi cặp và của số mọi bộ ba học sinh, không kể thứ tự.
- Dự án nhỏ: Lấy một mạng có thật. Sắp xếp các đỉnh của mạng theo bậc, và vẽ các giá trị trung bình của ma trận trên một lưới có 10 hàng. Viết ra một graphon gần với hình vẽ, lấy các mẫu từ graphon đó, và so sánh các mật độ của các đồ thị nhỏ.
