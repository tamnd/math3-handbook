---
title: "Tam giác mỏng"
source: content/G17-geometric-group-theory/04-hyperbolic-groups/02-hypg-slim.md
source_hash: "9851c5d7"
translator: agent
reviewed_by: ""
---

Với $r \geq 0$, lân cận $r$ của một tập $A$ là $N_r(A) = \{ p : d(p, A) \leq r \}$. Một tam giác trắc địa với các đỉnh $x, y, z$ gồm ba đường trắc địa $[x, y]$, $[y, z]$ và $[z, x]$, là các cạnh của nó.

::: definition def:hypg-slim (Tam giác mỏng)
Cho $\delta \geq 0$. Một **tam giác mỏng** với hằng số $\delta$ là một tam giác trắc địa trong đó mỗi cạnh nằm trong lân cận $\delta$ của hợp của hai cạnh kia.
:::

::: definition def:hypg-hyperbolic (Không gian hyperbolic)
Một không gian mêtric trắc địa là $\delta$-hyperbolic nếu mọi tam giác trắc địa của nó đều mỏng với hằng số $\delta$. Nó là một **không gian hyperbolic theo Gromov** nếu nó là $\delta$-hyperbolic với một $\delta \geq 0$ nào đó.
:::

Theo @prop:hypg-plane, mặt phẳng $\mathbb{H}^2$ là hyperbolic với $\delta = \log(1 + \sqrt2)$. Một không gian bị chặn là hyperbolic, với hằng số là đường kính của nó. Mặt phẳng Euclid không hyperbolic.

::: example ex:hypg-tree (Các cây)
Cho $T$ là một cây với các cạnh có độ dài $1$. Giữa hai điểm có đúng một đường đi không quay lui, và nó là đường trắc địa duy nhất. Trong một tam giác, các đường đi $[x, y]$ và $[x, z]$ có phần đầu chung $[x, m]$. Đường đi từ $y$ đến $m$ rồi tiếp đến $z$ không quay lui, nên nó là $[y, z]$. Vậy mỗi cạnh nằm trong hợp của hai cạnh kia, và $T$ là $0$-hyperbolic.
:::

::: example ex:hypg-lattice (Lưới không hyperbolic)
Lấy đồ thị Cayley của $\mathbb{Z}^2$ với các phần tử sinh $(1, 0)$ và $(0, 1)$, và các đỉnh $(0, 0)$, $(2n, 0)$, $(0, 2n)$ của một tam giác. Cho cạnh từ $(2n, 0)$ đến $(0, 2n)$ đi qua $(2n, 2n)$. Độ dài của cạnh này là $4n$, bằng khoảng cách giữa hai đầu của nó, nên nó là một đường trắc địa. Điểm $(n, 2n)$ trên cạnh đó cách cạnh nằm trên trục thẳng đứng một khoảng $n$, và cách cạnh còn lại một khoảng $2n$. Vậy không có $\delta$ nào dùng được cho mọi $n$.
:::

Xét một đa giác với $n \geq 3$ cạnh trắc địa trong một không gian $\delta$-hyperbolic. Khi đó mỗi cạnh nằm trong lân cận $(n - 2)\delta$ của hợp của các cạnh còn lại. Điều này suy ra bằng quy nạp: một đường chéo cắt ra một tam giác chứa cạnh này và một cạnh kề với nó. Với tứ giác, hằng số là $2\delta$.

## Tích Gromov

Hai đường trắc địa xuất phát từ cùng một điểm $o$ đi cùng nhau bao lâu? Trong một cây, câu trả lời là một công thức.

::: definition def:hypg-gromov-product (Tích Gromov)
Cho $X$ là một không gian mêtric và $o, y, z \in X$. **Tích Gromov** của $y$ và $z$ tại $o$ là
$$ (y \mid z)_o = \tfrac12 \bigl( d(o, y) + d(o, z) - d(y, z) \bigr) . $$
:::

Theo bất đẳng thức tam giác, $0 \leq (y \mid z)_o \leq \min(d(o, y), d(o, z))$, và $(o \mid z)_y + (y \mid z)_o = d(o, y)$. Vậy mỗi tam giác có một kiềng ba chân với cùng ba khoảng cách giữa các đầu: các chân của nó có độ dài $(y \mid z)_o$, $(o \mid z)_y$ và $(o \mid y)_z$ (@fig:hypg-product). Trong một cây, tam giác chính là kiềng ba chân này, và $(y \mid z)_o$ là độ dài phần chung của $[o, y]$ và $[o, z]$.

::: figure fig:hypg-product {fig=g17-hypg-product width=1.0}
(a) Một tam giác trong mô hình đĩa. Ba điểm được đánh dấu chia các cạnh thành các đoạn có độ dài là các tích Gromov. (b) Kiềng ba chân với cùng các khoảng cách giữa các đầu.
:::

::: example ex:hypg-words (Phần đầu chung của các từ)
Trong nhóm tự do $F(a, b)$, cho $g = ab^2a$, $h = ab^{-1}a$ và $k = ab^2b$, tất cả đều là từ rút gọn. Đồ thị Cayley là một cây. Vậy $(g \mid h)_1 = 1$, là độ dài của phần đầu chung $a$, và $(g \mid k)_1 = 3$ ứng với $ab^2$. Để thử lại, $g^{-1}k = a^{-1}b$ cho $\frac12(4 + 4 - 2) = 3$.
:::

::: lemma lem:hypg-product (Tích và khoảng cách)
Cho $X$ là $\delta$-hyperbolic và $o, y, z \in X$.

1. Ta có $(y \mid z)_o \leq d(o, [y, z]) \leq (y \mid z)_o + 2\delta$.
2. Nếu $p \in [o, y]$ và $q \in [o, z]$ cách $o$ cùng một khoảng $t \leq (y \mid z)_o$, thì $d(p, q) \leq 4\delta$.
:::

::: proof
1. Cho $p \in [y, z]$. Khi đó $d(o, y) \leq d(o, p) + d(p, y)$ và $d(o, z) \leq d(o, p) + d(p, z)$. Cộng lại, ta được $(y \mid z)_o \leq d(o, p)$. Cạnh $[y, z]$ là hợp của hai phần đóng của nó: phần cách $[o, y]$ không quá $\delta$ và phần cách $[o, z]$ không quá $\delta$. Phần thứ nhất chứa $y$, phần thứ hai chứa $z$, và $[y, z]$ liên thông. Vậy có $p \in [y, z]$ và các điểm $u \in [o, y]$, $v \in [o, z]$ với $d(p, u) \leq \delta$ và $d(p, v) \leq \delta$. Bây giờ ta có
$$ d(y, z) = d(y, p) + d(p, z) \leq d(y, u) + d(v, z) + 2\delta \leq d(o, y) + d(o, z) - 2d(o, p) + 4\delta , $$
vì $d(y, u) = d(o, y) - d(o, u)$ và $d(o, u) \geq d(o, p) - \delta$, và tương tự với $v$. Vậy $d(o, p) \leq (y \mid z)_o + 2\delta$.

2. Cũng theo cách đó, có một điểm $p_0 \in [o, y]$ cách một điểm $q_0 \in [o, z]$ nào đó và cách một điểm của $[y, z]$ không quá $\delta$. Đặt $e_1 = d(o, p_0) + d(p_0, z) - d(o, z)$ và $e_2 = d(y, p_0) + d(p_0, z) - d(y, z)$. Cả hai nằm trong $[0, 2\delta]$, và $2(y \mid z)_o = 2d(o, p_0) - e_1 + e_2$. Vậy $\lvert d(o, p_0) - (y \mid z)_o \rvert \leq \delta$.

Giả sử $t > d(o, p_0)$. Khi đó $a = d(p, p_0) = t - d(o, p_0) \leq \delta$, và $\lvert d(o, q_0) - t \rvert \leq \delta + a$. Vậy $d(p, q) \leq d(p, p_0) + d(p_0, q_0) + d(q_0, q) \leq a + \delta + \delta + a \leq 4\delta$.

Giả sử $t \leq d(o, p_0)$. Trong tam giác $o, p_0, q_0$, điểm $p$ cách một điểm $u$ của $[o, q_0]$ hoặc của $[p_0, q_0]$ không quá $\delta$. Nếu $u \in [o, q_0]$, thì $\lvert d(o, u) - t \rvert \leq \delta$ và $d(p, q) \leq 2\delta$. Nếu $u \in [p_0, q_0]$, đặt $a = d(p, p_0)$ và $b = d(p, q_0)$. Khi đó $a + b \leq 2\delta + d(p_0, q_0) \leq 3\delta$ và $d(q_0, q) = \lvert d(o, q_0) - t \rvert \leq a + \delta$. Vậy $d(p, q) \leq b + a + \delta \leq 4\delta$.
:::

## Một điều kiện với bốn điểm

::: proposition prop:hypg-four-points (Điều kiện bốn điểm)
Cho $X$ là một không gian mêtric và $\eta \geq 0$. Xét bất đẳng thức
$$ (x \mid z)_o \geq \min\bigl( (x \mid y)_o, (y \mid z)_o \bigr) - \eta . $$ {#eq:hypg-four-points}

1. Nếu $X$ là $\delta$-hyperbolic, thì @eq:hypg-four-points đúng với $\eta = 3\delta$ cho mọi $o, x, y, z \in X$.
2. Nếu $X$ là không gian trắc địa và @eq:hypg-four-points đúng với $\eta$ cho mọi $o, x, y, z \in X$, thì $X$ là $4\eta$-hyperbolic.
:::

::: proof
1. Theo @lem:hypg-product, có $p \in [x, z]$ với $d(o, p) \leq (x \mid z)_o + 2\delta$. Điểm này cách một điểm $w$ của $[x, y]$ hoặc $[y, z]$ không quá $\delta$. Khi đó $d(o, w) \leq (x \mid z)_o + 3\delta$, và cũng theo bổ đề đó, $d(o, w)$ ít nhất là $(x \mid y)_o$ hoặc ít nhất là $(y \mid z)_o$.

2. Cho $p$ nằm trên cạnh $[x, y]$ của một tam giác $x, y, z$. Vì $(y \mid z)_x + (x \mid z)_y = d(x, y)$, ta có $d(x, p) \leq (y \mid z)_x$ hoặc $d(y, p) \leq (x \mid z)_y$. Hai trường hợp này tương tự nhau, nên giả sử $t = d(x, p) \leq (y \mid z)_x$. Cho $q \in [x, z]$ cách $x$ một khoảng $t$. Khi đó $(p \mid y)_x = t$ và $(z \mid q)_x = t$. Ta dùng bất đẳng thức hai lần tại $x$:
$$ (y \mid q)_x \geq \min\bigl( (y \mid z)_x, t \bigr) - \eta = t - \eta , \qquad (p \mid q)_x \geq \min\bigl( t, (y \mid q)_x \bigr) - \eta \geq t - 2\eta . $$
Nhưng $(p \mid q)_x = t - \frac12 d(p, q)$. Vậy $d(p, q) \leq 4\eta$.
:::

Điều kiện này có một dạng không cần điểm gốc. Nếu ta thay định nghĩa của các tích vào @eq:hypg-four-points và đặt lại tên các điểm, ta được
$$ d(x, y) + d(z, t) \leq \max\bigl( d(x, z) + d(y, t), \; d(x, t) + d(y, z) \bigr) + 2\eta \qquad \text{với mọi } x, y, z, t . $$ {#eq:hypg-four-sums}
Có ba cách chia bốn điểm thành hai cặp, nên có ba tổng khoảng cách. Vậy $\eta$ nhỏ nhất bằng một nửa của hiệu lớn nhất có thể có giữa tổng lớn nhất và tổng lớn thứ hai. Trong một cây, hai tổng lớn nhất luôn bằng nhau. Mục 4.9 tính $\eta$ cho các không gian mêtric hữu hạn. Trong chương này, “$\delta$-hyperbolic” luôn nói về các tam giác mỏng, và khi đó @eq:hypg-four-points đúng với $3\delta$.

::: check chk:hypg-slim
1. Tính $(g \mid h)_1$ trong $\mathbb{Z}^2$ với $g = (n, 0)$ và $h = (0, n)$, và với $g = (n, n)$ và $h = (n, 0)$.
2. Với bốn điểm $(0, 0), (n, 0), (0, n), (n, n)$ của $\mathbb{Z}^2$, ba tổng trong @eq:hypg-four-sums là gì, và chúng cần $\eta$ nào?
3. Một đường tròn có độ dài $1$ có hyperbolic không? Các đường tròn có độ dài $1, 2, 3, \dots$, nối với nhau tại một điểm chung, có tạo thành một không gian hyperbolic không?
:::
