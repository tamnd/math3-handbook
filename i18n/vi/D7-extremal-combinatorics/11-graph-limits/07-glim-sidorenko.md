---
title: "Giả thuyết Sidorenko"
source: content/D7-extremal-combinatorics/11-graph-limits/07-glim-sidorenko.md
source_hash: "c3ac51f9"
translator: agent
reviewed_by: ""
---

## Một bất đẳng thức cho mọi graphon

Trong @ex:glim-product, graphon $xy$ có nhiều chu trình độ dài 4 hơn hằng số có cùng mật độ cạnh. Điều này đúng với mọi graphon. Dùng bất đẳng thức Cauchy-Schwarz hai lần, ta có
$$ t(C_4, W) = \int \Big( \int_0^1 W(x, z) W(y, z) \, dz \Big)^2 dx \, dy \ge \Big( \int_0^1 d_W(z)^2 \, dz \Big)^2 \ge \Big( \int_0^1 d_W(z) \, dz \Big)^4 = t(K_2, W)^4 . $$ {#eq:glim-four-cycle}
@fig:glim-sidorenko cho thấy nhiều graphon. Những đồ thị $H$ nào khác có tính chất này?

::: figure fig:glim-sidorenko {fig=d7-glim-sidorenko width=0.7}
Mật độ cạnh $p$ (sang phải) và mật độ của chu trình độ dài 4 (lên trên) với 400 hàm bậc thang ngẫu nhiên có từ 2 đến 5 khối, với $W(x, y) = xy$ tại $(\frac{1}{4}, \frac{1}{81})$ và với graphon của $K_2$ tại $(\frac{1}{2}, \frac{1}{8})$. Mọi điểm đều nằm trên hoặc ở phía trên đường cong $p^4$, là đường cong ứng với các hằng số.
:::

::: definition def:glim-sidorenko (Tính chất Sidorenko)
Một đồ thị $H$ có **tính chất Sidorenko** nếu với mọi graphon $W$
$$ t(H, W) \ge t(K_2, W)^{e(H)} . $$ {#eq:glim-sidorenko}
Ở đây $0^0 = 1$, nên một đồ thị không có cạnh có tính chất này.
:::

Vế phải là $t(H, p)$ với hằng số $p = t(K_2, W)$. Vì vậy tính chất này nói rằng trong số mọi graphon có mật độ cạnh $p$, hằng số là graphon có mật độ đồng cấu của $H$ nhỏ nhất. Các đỉnh cô lập của $H$ không làm thay đổi gì ở cả hai vế. Với $p = 0$ và $e(H) \ge 1$, bất đẳng thức là tầm thường. Theo @thm:glim-sampling và @thm:glim-counting, tính chất này đúng với mọi graphon khi và chỉ khi $t(H, G) \ge t(K_2, G)^{e(H)}$ với mọi đồ thị hữu hạn $G$ có ít nhất một đỉnh.

Một đồ thị có chứa chu trình lẻ thì không có tính chất này: graphon của $K_2$ có mật độ cạnh $\frac{1}{2}$ và mỗi đồ thị $H$ không phải là đồ thị hai phía có mật độ 0 trong graphon này (@exr:glim-bipartite). A. Sidorenko đưa ra giả thuyết rằng không có trở ngại nào khác [@sidorenko1993]. Đây là **giả thuyết Sidorenko**: mọi đồ thị hai phía đều có tính chất Sidorenko. @sec:glim-status mô tả tình trạng của giả thuyết này.

::: example ex:glim-path-holder (Đường đi có ba cạnh)
Cho $L$ là đường đi có ba cạnh, cho $W$ là một graphon với $p = t(K_2, W) > 0$, và đặt $d = d_W$. Nếu lấy tích phân theo hai đầu mút của đường đi, ta được $t(L, W) = \int d(x) W(x, y) d(y) \, dx \, dy$. Bây giờ viết $W = f g$ với
$$ f = \big( d(x) W(x, y) d(y) \big)^{1/3} , \qquad g = \Big( \frac{W(x, y)^2}{d(x) d(y)} \Big)^{1/3} , $$
và $g = 0$ tại những điểm có $d(x) d(y) = 0$. Tại những điểm đó $W = 0$, trừ trên một tập có độ đo 0. Bất đẳng thức Hölder (@thm:lsp-holder) với các số mũ $3$ và $\frac{3}{2}$ cho $p = \int W \le t(L, W)^{1/3} \big( \int g^{3/2} \big)^{2/3}$. Ở đây $g^{3/2} = \frac{W(x, y)}{\sqrt{d(x) d(y)}}$, và theo bất đẳng thức Cauchy-Schwarz
$$ \int \frac{W(x, y)}{\sqrt{d(x) d(y)}} \, dx \, dy \le \Big( \int \frac{W(x, y)}{d(x)} \, dx \, dy \Big)^{1/2} \Big( \int \frac{W(x, y)}{d(y)} \, dx \, dy \Big)^{1/2} \le 1 , $$
trong đó các tích phân được lấy trên các điểm có $d(x) d(y) > 0$. Do đó $t(L, W) \ge p^3$.
:::

Cách làm này cần một ý tưởng mới cho mỗi đồ thị. Phương pháp tiếp theo có tính hệ thống.

## Lôgarit

Ta so sánh tích phân $t(H, W)$ với một mật độ xác suất $f$ mà ta có thể chọn. Một *mật độ xác suất* trên $[0, 1]^m$ là một hàm Borel $f \ge 0$ thỏa mãn $\int f = 1$.

::: lemma lem:glim-log (Hai kết quả về lôgarit)
Cho $f$ và $g$ là các mật độ xác suất trên $[0, 1]^m$.

1. Tích phân $\int_{\{g > 0\}} g \log g$ tồn tại, và thuộc $[0, \infty]$.
2. Cho $F \ge 0$ là một hàm Borel trên $[0, 1]^m$ thỏa mãn $\int F < \infty$ và $F > 0$ trên $\{f > 0\}$. Khi đó tích phân ở vế phải tồn tại trong $[-\infty, \infty)$, và
$$ \log \int F \ge \int_{\{f > 0\}} f \log \frac{F}{f} . $$ {#eq:glim-log}
:::

::: proof
Ta dùng $\log u \le u - 1$ với $u > 0$. Khi thay $u$ bằng $\frac{1}{u}$, ta được $u \log u \ge u - 1$.

*Phần 1.* Trên $\{g > 0\}$, ta có $g \log g \ge g - 1$. Do đó phần âm có tích phân hữu hạn, và tích phân ít nhất là $1 - \lvert \{g > 0\} \rvert \ge 0$.

*Phần 2.* Đặt $c = \int F$, là một số dương. Trên $\{f > 0\}$, ta có $f \log \frac{F}{c f} \le f \big( \frac{F}{cf} - 1 \big) = \frac{F}{c} - f$. Tích phân của vế phải không vượt quá $1 - 1 = 0$. Do đó $\int_{\{f > 0\}} f \log \frac{F}{f} - \log c \le 0$.
:::

Phần 2 là bất đẳng thức Jensen cho lôgarit.

Cho $W$ là một graphon với $p = t(K_2, W) > 0$. Hàm $m(x) = \frac{d_W(x)}{p}$ là một mật độ xác suất trên $[0, 1]$. Ta chọn một cạnh ngẫu nhiên: cặp $(x, y)$ có mật độ $\frac{W(x, y)}{p}$. Khi đó cả $x$ và $y$ đều có mật độ $m$, và khi biết $x$, điểm $y$ có mật độ
$$ \kappa(y \mid x) = \frac{W(x, y)}{d_W(x)} \quad \text{nếu } d_W(x) > 0 , \qquad \kappa(y \mid x) = 0 \quad \text{nếu } d_W(x) = 0 . $$ {#eq:glim-kernel}

::: proposition prop:glim-sidorenko-basic (Cây, chu trình chẵn, đồ thị hai phía đầy đủ)
Các đồ thị sau có tính chất Sidorenko: mọi rừng, mọi chu trình có độ dài chẵn, và mọi đồ thị hai phía đầy đủ $K_{r,s}$ với $r, s \ge 1$. Hợp rời của các đồ thị có tính chất này cũng có tính chất này.
:::

::: proof
Khẳng định cuối suy ra từ @eq:glim-disjoint-union. Cho $p = t(K_2, W) > 0$.

*Cây.* Theo khẳng định cuối, để có kết quả cho rừng, chỉ cần xét các cây. Cho $T$ là một cây có ít nhất một cạnh, và gọi $D(v) \ge 1$ là bậc của đỉnh $v$. Trên tập mà mọi $m(x_v)$ đều dương, đặt
$$ f(x) = p^{-e(T)} \prod_{uv \in E(T)} W(x_u, x_v) \prod_{v \in V(T)} m(x_v)^{1 - D(v)} , $$
và đặt $f = 0$ ở ngoài tập này. Ta lấy tích phân theo $x_l$, trong đó $l$ là một lá có đỉnh kề $u$. Chỉ có $W(x_u, x_l)$ phụ thuộc vào $x_l$, và tích phân của nhân tử này là $d_W(x_u) = p \, m(x_u)$. Do đó kết quả là hàm $f$ của cây $T - l$. Ta có thể bỏ dần các lá cho đến khi còn lại một đỉnh $v$, và $v$ có thể là đỉnh bất kỳ. Hàm $f$ của cây có một đỉnh là $m(x_v)$. Do đó $f$ là một mật độ xác suất, và mỗi $x_v$ có mật độ $m$. Với $F = \prod_{uv} W(x_u, x_v)$, ta có $\frac{F}{f} = p^{e(T)} \prod_v m(x_v)^{D(v) - 1}$ trên $\{f > 0\}$. Theo @lem:glim-log
$$ \log t(T, W) \ge e(T) \log p + \sum_{v} \big( D(v) - 1 \big) \int_{\{m > 0\}} m \log m \ge e(T) \log p . $$

*Chu trình chẵn.* Với $k \ge 2$, gọi $W_k(x, y)$ là tích phân, theo các đỉnh trong, của tích các giá trị của $W$ trên các cạnh của một đường đi có $k$ cạnh từ $x$ đến $y$. Hai đường đi như vậy tạo thành chu trình $C_{2k}$. Do đó $t(C_{2k}, W) = \int W_k^2 \ge \left( \int W_k \right)^2 \ge (p^k)^2$, theo kết quả cho đường đi.

*Đồ thị hai phía đầy đủ.* Cố định các điểm $x_1, \dots, x_r$ của một phía. Khi đó $s$ điểm của phía bên kia độc lập với nhau, nên
$$ t(K_{r,s}, W) = \int \Big( \int_0^1 \prod_{i=1}^r W(x_i, y) \, dy \Big)^s dx \ge \Big( \int_0^1 d_W(y)^r \, dy \Big)^s \ge p^{rs} . $$
Cả hai bước đều là bất đẳng thức Jensen, cho các hàm $u^s$ và $u^r$.
:::

## Một đỉnh kề với toàn bộ phía bên kia

::: theorem thm:glim-cfs (Conlon, Fox và Sudakov)
Cho $H$ là một đồ thị hai phía với các phía $A$ và $B$, và giả sử một đỉnh $a_0 \in A$ kề với mọi đỉnh của $B$. Khi đó $H$ có tính chất Sidorenko.
:::

@fig:glim-dominating-vertex cho thấy một đồ thị như vậy.

::: figure fig:glim-dominating-vertex {fig=d7-glim-dominating-vertex width=1}
Cách chọn các điểm trong chứng minh của @thm:glim-cfs, với $A = \{a_0, a_1, a_2\}$ và $B = \{b_1, b_2, b_3, b_4\}$, trong đó $a_1$ kề với $b_1, b_2, b_3$ còn $a_2$ kề với $b_3, b_4$. (a) Chọn $x_{a_0}$. (b) Khi biết $x_{a_0}$, chọn các điểm của $B$ một cách độc lập. (c) Với mỗi đỉnh $a \ne a_0$ của $A$, chọn $x_a$ khi biết các điểm của tập đỉnh kề $N(a)$, như một bản sao mới của $x_{a_0}$. Các cạnh mới có màu đỏ, và các điểm chưa được chọn là các vòng tròn màu xám.
:::

::: proof
Kế hoạch: ta chọn các điểm $x_a$, $y_b$ theo thứ tự trong hình, sao cho mỗi cạnh của $H$ là một cạnh ngẫu nhiên của $W$. Cách chọn này cho một mật độ $f$. Sau đó @lem:glim-log so sánh $f$ với tích của các giá trị của $W$, và mỗi số hạng còn lại đều có dấu xác định.

*Chuẩn bị.* Ta có thể bỏ các đỉnh cô lập khỏi $H$, và giả sử rằng $B$ khác rỗng. Khi đó mỗi tập $N(a)$ đều khác rỗng, và $N(a_0) = B$. Đặt $n_a = \lvert N(a) \rvert$, nên $e(H) = \sum_a n_a$. Cho $W$ là một graphon với $p = t(K_2, W) > 0$, và cho $m$ và $\kappa$ như ở trên. Với một tập khác rỗng $S \subseteq B$ và $y \in [0, 1]^S$, đặt
$$ g_S(y) = \int_0^1 m(x) \prod_{b \in S} \kappa(y_b \mid x) \, dx . $$
Đây là mật độ của $(y_b)_{b \in S}$ nếu ta chọn $x$ theo mật độ $m$ rồi chọn mọi $y_b$ một cách độc lập theo mật độ $\kappa(\cdot \mid x)$. Nói riêng, $\int g_S = 1$. Nếu $S \subseteq S'$ và ta lấy tích phân của $g_{S'}$ theo các $y_b$ với $b \notin S$, ta được $g_S$.

*Mật độ.* Với $x \in [0, 1]^A$ và $y \in [0, 1]^B$, gọi $y_{N(a)}$ là phần của $y$ có các chỉ số thuộc $N(a)$, và đặt
$$ f(x, y) = m(x_{a_0}) \prod_{b \in B} \kappa(y_b \mid x_{a_0}) \ \prod_{a \ne a_0} \frac{m(x_a) \prod_{b \in N(a)} \kappa(y_b \mid x_a)}{g_{N(a)}(y_{N(a)})} . $$ {#eq:glim-coupling}
Một thương có mẫu số bằng 0 được coi là bằng 0. Tích phân theo $x_a$ của thương ứng với $a$ bằng 1 nếu $g_{N(a)}(y_{N(a)}) > 0$. Tích phân theo $x_{a_0}$ của phần đầu là $g_B(y)$. Trên tập các $y$ thỏa mãn $g_{N(a)}(y_{N(a)}) = 0$, tích phân của $g_B$ bằng 0, vì $g_{N(a)}$ là phần còn lại của $g_B$ sau khi lấy tích phân theo các biến khác. Do đó $\int f = 1$. Tương tự, ta thấy: nếu $(x, y)$ có mật độ $f$, thì $y$ có mật độ $g_B$, phần $y_{N(a)}$ có mật độ $g_{N(a)}$, và cặp $(x_a, y_{N(a)})$ có mật độ $m(x_a) \prod_{b \in N(a)} \kappa(y_b \mid x_a)$. Do đó mỗi $x_a$ có mật độ $m$.

*Phép so sánh.* Đặt $F(x, y) = \prod_{ab \in E(H)} W(x_a, y_b)$, khi đó $\int F = t(H, W)$. Giả sử $f(x, y) > 0$. Khi đó $m(x_a) > 0$ với mọi $a \in A$, và $W(x_a, y_b) = p \, m(x_a) \, \kappa(y_b \mid x_a) > 0$ với mọi cạnh $ab$. Do đó
$$ F = p^{e(H)} \prod_{a \in A} \Big( m(x_a)^{n_a} \prod_{b \in N(a)} \kappa(y_b \mid x_a) \Big) , \qquad \frac{F}{f} = p^{e(H)} \prod_{a \in A} m(x_a)^{n_a - 1} \prod_{a \ne a_0} g_{N(a)}(y_{N(a)}) . $$
Ta lấy lôgarit và lấy tích phân theo mật độ $f$. Theo Phần 1 của @lem:glim-log cho $m$ và cho $g_{N(a)}$, mỗi số hạng, trừ hằng số $e(H) \log p$, có tích phân thuộc $[0, \infty]$. Do đó tích phân của tổng là tổng của các tích phân, và Phần 2 cho
$$ \log t(H, W) \ge e(H) \log p + \sum_{a \in A} (n_a - 1) \int_{\{m > 0\}} m \log m + \sum_{a \ne a_0} \int_{\{g_{N(a)} > 0\}} g_{N(a)} \log g_{N(a)} \ge e(H) \log p . $$
Đây là @eq:glim-sidorenko.
:::

Chứng minh dùng $a_0$ ở đâu? Nếu không có đỉnh này, ta sẽ cần một mật độ cho các điểm của $B$ sao cho mỗi nhóm $y_{N(a)}$ có mật độ $g_{N(a)}$. Khi có một đỉnh $a_0$ kề với toàn bộ $B$, mật độ $g_B$ làm được điều này đồng thời cho mọi $a$. Trong đồ thị của hình lập phương 3 chiều, không có đỉnh nào kề với mọi đỉnh của phía bên kia. Với đồ thị đó, có một cách khác (@exr:glim-cube).

::: check chk:glim-sidorenko
1. Những đồ thị nào sau đây có tính chất Sidorenko theo @prop:glim-sidorenko-basic hoặc @thm:glim-cfs: đường đi có 10 cạnh, chu trình độ dài 5, đồ thị $K_{3,3}$ bỏ đi một cạnh, và chu trình độ dài 6 có thêm một đường chéo dài?
2. Cho $W$ là một graphon mà mọi bậc $d_W(x)$ đều bằng $p$. Chứng minh rằng $t(T, W) = p^{e(T)}$ với mọi cây $T$.
3. Cho $G$ là một đồ thị có 100 đỉnh và 1000 cạnh. Tìm một cận dưới cho $t(K_{2,3}, G)$ và cho số đồng cấu từ $K_{2,3}$ vào $G$.
:::
