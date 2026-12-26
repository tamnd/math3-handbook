---
title: "Graphon và mật độ"
source: content/D7-extremal-combinatorics/11-graph-limits/02-glim-graphons.md
source_hash: "6b3fbec6"
translator: agent
reviewed_by: ""
---

## Ma trận như một hàm

::: definition def:glim-graphon (Graphon)
Một **graphon** là một hàm Borel $W \colon [0, 1]^2 \to [0, 1]$ thỏa mãn $W(x, y) = W(y, x)$ với mọi $x, y$. Hai graphon bằng nhau hầu khắp nơi được coi là cùng một graphon.
:::

Hãy coi các điểm của $[0, 1]$ là các đỉnh của một đồ thị vô hạn, và coi $W(x, y)$ là xác suất của cạnh $xy$. Ta vẽ một graphon như một ma trận: biến $x$ chạy từ trên xuống dưới và biến $y$ chạy từ trái sang phải. Đôi khi ta cần các giá trị nằm ngoài $[0, 1]$, chẳng hạn cho hiệu của hai graphon. Một *hàm đối xứng bị chặn* là một hàm Borel bị chặn $U \colon [0, 1]^2 \to \mathbb{R}$ thỏa mãn $U(x, y) = U(y, x)$.

Mỗi đồ thị cho một graphon. Cho $G$ là một đồ thị có các đỉnh $1, \dots, n$. Chia $[0, 1]$ thành các khoảng $I_1, \dots, I_n$ có độ dài $\frac{1}{n}$, từ trái sang phải, với $I_i = [\frac{i-1}{n}, \frac{i}{n})$ và thêm điểm 1 vào $I_n$. Với $x \in I_i$ và $y \in I_j$, đặt $W_G(x, y) = 1$ nếu $ij$ là một cạnh của $G$, và đặt $W_G(x, y) = 0$ nếu không. @fig:glim-graphon cho một ví dụ.

::: figure fig:glim-graphon {fig=d7-glim-graphon width=1}
(a) Một đồ thị có các đỉnh $1, \dots, 5$ và các cạnh $12, 13, 23, 34, 45$. (b) Ma trận kề của đồ thị đó. (c) Graphon $W_G$, màu đen ở những chỗ có giá trị 1. Trục của $x$ hướng xuống dưới, và trục của $y$ hướng sang phải.
:::

Tổng quát hơn, cho $J_1, \dots, J_k$ là một phân hoạch của $[0, 1]$ thành các khoảng. Một hàm có giá trị không đổi trên mỗi khối $J_i \times J_j$ là một *hàm bậc thang* với các khối này. Hàm $W_G$ là một hàm bậc thang với $n^2$ khối $I_i \times I_j$ và với các giá trị 0 và 1. Hàm này bằng 0 trên các khối $I_i \times I_i$, vì $G$ không có khuyên.

## Mật độ của các đồ thị nhỏ

Nhắc lại từ @sec:szrl-quasirandom rằng $\hom(H, G)$ là số ánh xạ từ tập đỉnh của $H$ vào tập đỉnh của $G$ biến mỗi cạnh của $H$ thành một cạnh của $G$. Tổng số ánh xạ là $v(G)^{v(H)}$.

::: definition def:glim-hom-density (Mật độ đồng cấu)
Cho $H$ là một đồ thị, và cho $U$ là một hàm đối xứng bị chặn. **Mật độ đồng cấu** của $H$ trong $U$ là
$$ t(H, U) = \int_{[0, 1]^{V(H)}} \ \prod_{ab \in E(H)} U(x_a, x_b) \ \prod_{a \in V(H)} dx_a . $$ {#eq:glim-hom-density}
Với một đồ thị $G$ có ít nhất một đỉnh, ta đặt $t(H, G) = \dfrac{\hom(H, G)}{v(G)^{v(H)}}$.
:::

Có một biến cho mỗi đỉnh của $H$ và một nhân tử cho mỗi cạnh. Do đó $t(H, G)$ là xác suất để một ánh xạ ngẫu nhiên từ $H$ vào $G$ biến các cạnh thành các cạnh. Với một graphon, ta chọn một điểm ngẫu nhiên $x_a$ cho mỗi đỉnh $a$ của $H$. Sau đó ta cho mỗi cạnh của $H$ có mặt với xác suất $W(x_a, x_b)$, trong đó mọi lựa chọn đều độc lập. Khi đó $t(H, W)$ là xác suất để mọi cạnh đều có mặt.

Nếu $H$ không có cạnh, thì tích là tích rỗng và $t(H, U) = 1$. Một đỉnh cô lập của $H$ ứng với tích phân theo một biến không xuất hiện, nên đỉnh đó không làm thay đổi gì. Nếu $H$ là hợp rời của $H_1$ và $H_2$, thì theo @thm:fub-fubini
$$ t(H, U) = t(H_1, U) \, t(H_2, U) . $$ {#eq:glim-disjoint-union}

::: proposition prop:glim-step-density (Mật độ của các hàm bậc thang)
Cho $U$ là một hàm bậc thang với các khối $J_i \times J_j$, trong đó $J_i$ có độ dài $\alpha_i$, và với các giá trị $u_{ij}$, trong đó $1 \le i, j \le k$. Khi đó
$$ t(H, U) = \sum_{\theta \colon V(H) \to \{1, \dots, k\}} \ \prod_{a \in V(H)} \alpha_{\theta(a)} \prod_{ab \in E(H)} u_{\theta(a) \theta(b)} . $$ {#eq:glim-step-density}
Nói riêng, $t(H, W_G) = t(H, G)$ với mỗi đồ thị $G$ có ít nhất một đỉnh.
:::

::: proof
Hình lập phương $[0, 1]^{V(H)}$ là hợp của các hình hộp $\prod_a J_{\theta(a)}$ theo mọi ánh xạ $\theta$. Trên một hình hộp như vậy, hàm dưới dấu tích phân có giá trị không đổi $\prod_{ab} u_{\theta(a)\theta(b)}$, và thể tích của hình hộp là $\prod_a \alpha_{\theta(a)}$. Với $U = W_G$, mọi $\alpha_i$ đều bằng $\frac{1}{n}$, và tích của các giá trị bằng 1 nếu $\theta$ biến các cạnh thành các cạnh, và bằng 0 nếu không. Do đó tổng là $n^{-v(H)} \hom(H, G)$.
:::

@fig:glim-density cho thấy tổng này với đường đi có hai cạnh. Có $2^3 = 8$ hình hộp.

::: figure fig:glim-density {fig=d7-glim-density width=1}
Mật độ của đường đi $P$ có các đỉnh $a, c, b$ và các cạnh $ac$, $cb$ trong một hàm bậc thang. (a) Hàm $W$, với các khối có độ dài $\frac{1}{3}$ và $\frac{2}{3}$. (b) Tám cách chọn khối cho $a$, $c$, $b$. Chiều rộng của một cột là thể tích của hình hộp, và chiều cao của cột là tích của hai giá trị của $W$. Diện tích phần màu đen là $t(P, W) = \frac{17}{54} \approx 0.315$.
:::

Với đường đi trong hình, có một cách ngắn hơn. *Bậc* của một điểm $x$ trong một graphon $W$ là
$$ d_W(x) = \int_0^1 W(x, y) \, dy . $$ {#eq:glim-degree}
Nếu ta cố định điểm $x$ của đỉnh ở giữa, thì hai cạnh độc lập với nhau, nên $t(P, W) = \int_0^1 d_W(x)^2 \, dx$. Trong hình, bậc là $\frac{1}{3} \cdot 1 + \frac{2}{3} \cdot \frac{1}{2} = \frac{2}{3}$ trên khoảng thứ nhất và $\frac{1}{3} \cdot \frac{1}{2} + \frac{2}{3} \cdot \frac{1}{2} = \frac{1}{2}$ trên khoảng thứ hai. Kết quả là $\frac{1}{3} \cdot \frac{4}{9} + \frac{2}{3} \cdot \frac{1}{4} = \frac{17}{54}$.

## Ba giới hạn

::: example ex:glim-product (Graphon xy)
Cho $W(x, y) = xy$. Biến $x_a$ xuất hiện trong một nhân tử cho mỗi cạnh tại $a$, nên tích phân tách thành một tích:
$$ t(H, W) = \int \prod_{a} x_a^{d(a)} \, dx = \prod_{a \in V(H)} \frac{1}{d(a) + 1} , $$ {#eq:glim-product-density}
trong đó $d(a)$ là bậc của $a$ trong $H$. Mật độ cạnh là $t(K_2, W) = \frac{1}{4}$. Mật độ của chu trình độ dài 4 là $\left( \frac{1}{3} \right)^4 = \frac{1}{81}$. Một đồ thị ngẫu nhiên có mật độ cạnh $\frac{1}{4}$ chỉ cho $\left( \frac{1}{4} \right)^4 = \frac{1}{256}$. Theo bất đẳng thức Cauchy-Schwarz, không graphon nào có mật độ cạnh này có thể xuống dưới số đó, và @sec:glim-sidorenko hỏi điều tương tự đúng với những đồ thị $H$ nào.
:::

::: example ex:glim-half-graph (Đồ thị nửa)
Đặt $W(x, y) = 1$ nếu $x + y \ge 1$ và $W(x, y) = 0$ nếu không. Đây là hình (b) của @fig:glim-opening. Mật độ cạnh là diện tích $\frac{1}{2}$ của một tam giác, và $d_W(x) = x$. Mật độ của tam giác $K_3$ là thể tích của tập các điểm $(x, y, z)$ trong hình lập phương thỏa mãn $x + y \ge 1$, $x + z \ge 1$ và $y + z \ge 1$. Đặt $x' = 1 - x$, và định nghĩa $y'$ và $z'$ theo cách tương tự. Khi đó cả ba tổng của hai trong các số này đều không vượt quá 1. Hoặc cả ba số đều không vượt quá $\frac{1}{2}$, trường hợp này cho $\frac{1}{8}$, hoặc đúng một trong ba số là một số $s > \frac{1}{2}$ và hai số còn lại không vượt quá $1 - s$. Do đó
$$ t(K_3, W) = \frac{1}{8} + 3 \int_{1/2}^1 (1 - s)^2 \, ds = \frac{1}{8} + \frac{1}{8} = \frac{1}{4} . $$

Các graphon của các đồ thị $F_n$ ở gần $W$. Cho $x \in I_i$ và $y \in I_j$. Nếu $i + j \ge n + 2$, thì $x + y \ge 1$, và cả hai hàm đều bằng 1 với $i \ne j$. Nếu $i + j \le n$, thì cả hai hàm bằng 0 ở ngoài một tập có độ đo 0. Hai hàm chỉ có thể khác nhau trên một nửa của mỗi khối trong $n$ khối với $i + j = n + 1$, và trên các khối với $i = j$ và $i + j \ge n + 2$, mà số khối loại này không quá $\frac{n}{2}$. Do đó $\lVert W_{F_n} - W \rVert_1 \le \frac{1}{2n} + \frac{1}{2n} = \frac{1}{n}$.

Đồ thị nửa $H_n$ của @sec:szrl-bounds có các đỉnh $a_1, \dots, a_n, b_1, \dots, b_n$, và $a_i$ kề với $b_j$ khi $i \le j$. Theo thứ tự $a_n, \dots, a_1, b_1, \dots, b_n$, ma trận của đồ thị này có hai khối trắng, còn hai khối kia trông giống $F_n$, nhưng không có các ô trắng trên đường chéo. Giới hạn của các đồ thị nửa có mật độ cạnh $\frac{1}{4}$ và không có tam giác. Nếu ta đồng nhất $a_{n+1-i}$ với $b_i$ cho mỗi $i$ và xóa các khuyên, ta được $F_n$. Đó là phép gấp trong tên gọi của đồ thị này.
:::

::: example ex:glim-growing (Đồ thị lớn dần)
Trong đồ thị lớn dần, xác suất để có cạnh giữa hai đỉnh $i < j$ là $\frac{i}{j}$. Nếu $\frac{i}{n}$ gần $x$ và $\frac{j}{n}$ gần $y$, thì xác suất này gần $\frac{x}{y}$. Vì vậy ta chờ đợi giới hạn
$$ W(x, y) = \frac{\min(x, y)}{\max(x, y)} , $$ {#eq:glim-growing}
với $W(0, 0) = 0$. @exr:glim-growing chứng minh điều này, theo khoảng cách của mục tiếp theo. Sau đây là hai mật độ và hàm bậc của $W$. Với cạnh, ta dùng tính đối xứng và lấy $x < y$:
$$ t(K_2, W) = 2 \int_0^1 \int_0^y \frac{x}{y} \, dx \, dy = 2 \int_0^1 \frac{y}{2} \, dy = \frac{1}{2} . $$
Với tam giác, có 6 thứ tự của ba điểm, và với $x < y < z$, tích là $\frac{x}{y} \cdot \frac{x}{z} \cdot \frac{y}{z} = \frac{x^2}{z^2}$. Do đó
$$ t(K_3, W) = 6 \int_0^1 \frac{1}{z^2} \int_0^z \int_0^y x^2 \, dx \, dy \, dz = 6 \int_0^1 \frac{1}{z^2} \cdot \frac{z^4}{12} \, dz = \frac{1}{6} . $$
Bậc là $d_W(x) = \int_0^x \frac{y}{x} \, dy + \int_x^1 \frac{x}{y} \, dy = \frac{x}{2} + x \log \frac{1}{x}$. Các đỉnh cuối cùng có bậc $\frac{1}{2}$, và bậc lớn nhất là $e^{-1/2} \approx 0.607$, tại $x = e^{-1/2}$.
:::

Các ví dụ này cho các số trong @eq:glim-three-triangles, nếu ta chấp nhận rằng các mật độ hội tụ khi các đồ thị tiến đến một graphon. Mục tiếp theo chứng minh điều đó.

::: pitfall pit:glim-homs-and-copies (Ánh xạ không phải là bản sao)
Số $t(H, G)$ đếm các ánh xạ, và các đỉnh khác nhau của $H$ có thể được biến thành cùng một đỉnh của $G$. Số ánh xạ không đơn ánh không vượt quá $\binom{v(H)}{2} n^{v(H) - 1}$. Vì vậy, với một dãy đồ thị có $n \to \infty$, sự khác biệt này biến mất trong giới hạn. Với một đồ thị cố định thì sự khác biệt là quan trọng. Chu trình độ dài 4 có mật độ $\frac{2}{16} = \frac{1}{8}$ trong $K_2$, mặc dù $K_2$ không chứa chu trình độ dài 4 nào.
:::

::: check chk:glim-graphons
1. Tìm $t(K_3, G)$ và $t(P, G)$ với đồ thị $G$ của @fig:glim-graphon, trong đó $P$ là đường đi có hai cạnh.
2. Cho $W(x, y) = xy$. Đồ thị nào có mật độ lớn hơn trong $W$: chu trình độ dài 4, hay hình sao có bốn cạnh?
3. Thay mỗi đỉnh của $G$ bằng $m$ đỉnh đôi một không kề nhau, và thay mỗi cạnh bằng tất cả $m^2$ cạnh giữa hai nhóm. Chứng minh rằng mọi mật độ đều giữ nguyên.
:::
