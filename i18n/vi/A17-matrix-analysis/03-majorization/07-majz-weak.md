---
title: Tính trội yếu và các tích
source: content/A17-matrix-analysis/03-majorization/07-majz-weak.md
source_hash: "1ef504e7"
translator: agent
reviewed_by: ""
---

Nhiều bất đẳng thức về các giá trị kỳ dị cho các bất đẳng thức của tính trội nhưng không có sự bằng nhau của các tổng toàn bộ. Mục này nghiên cứu quan hệ yếu hơn này.

::: definition def:majz-weak (Tính trội yếu) {lean="none: Mathlib không có tính trội"}
Cho $x, y \in \mathbb{R}^n$. Khi đó $x$ **bị trội yếu bởi** $y$, viết là $x \prec_w y$, khi $S_k(x) \le S_k(y)$ với $k = 1, \dots, n$. Quan hệ này là **tính trội yếu**. Một ma trận vuông có các phần tử $\ge 0$ mà mọi tổng hàng và mọi tổng cột đều nhiều nhất bằng $1$ là một **ma trận dưới ngẫu nhiên kép**.
:::

Vậy $x \prec y$ có nghĩa là $x \prec_w y$ và $S_n(x) = S_n(y)$. Nếu $x \le u$ theo từng phần tử, thì $S_k(x) \le S_k(u)$ theo @eq:majz-max-form, vì không tổng nào trên một tập $I$ trở nên nhỏ hơn. Vậy $x \le u \prec y$ kéo theo $x \prec_w y$. Định lý sau nói rằng mọi trường hợp của tính trội yếu đều có dạng này.

::: theorem thm:majz-weak (Tính trội yếu) {lean="none: Mathlib không có tính trội"}
Với $x, y \in \mathbb{R}^n$, các điều sau tương đương.

1. $x \prec_w y$.
2. Có một $u \in \mathbb{R}^n$ với $x \le u$ theo từng phần tử và $u \prec y$.
3. $\sum_i \varphi(x_i) \le \sum_i \varphi(y_i)$ với mọi hàm lồi và tăng $\varphi : \mathbb{R} \to \mathbb{R}$.

Nếu $y$ có các phần tử $\ge 0$ và $S$ là dưới ngẫu nhiên kép, thì $Sy \prec_w y$. Nếu $x$ và $y$ có các phần tử $\ge 0$ và $x \prec_w y$, thì $x = Sy$ với một ma trận dưới ngẫu nhiên kép $S$ nào đó.
:::

::: proof
1 kéo theo 2. Đặt $a = x^\downarrow$ và $b = y^\downarrow$. Với số thực $t$, cho $h(t) = \sum_i \max(a_i, t)$. Hàm này liên tục và tăng, $h(a_n) = S_n(x) \le S_n(y)$, và $h(t) \ge nt$. Theo @thm:intermediate-value, có một $t^* \ge a_n$ với $h(t^*) = S_n(y)$. Đặt $u_i = \max(a_i, t^*)$. Khi đó $a \le u$, và $u$ giảm. Gọi $p$ là số các chỉ số $i$ với $a_i \ge t^*$. Khi đó $u_i = a_i$ với $i \le p$ và $u_i = t^*$ với $i > p$. Với $k \le p$, ta được $S_k(u) = S_k(a) \le S_k(b)$. Với $p \le k \le n$, xét $g(k) = S_k(b) - S_k(u)$. Ta có $g(p) \ge 0$ và $g(n) = 0$, và các bước $g(k) - g(k - 1) = b_k - t^*$ với $k > p$ giảm. Nếu $g(k) < 0$ với một $p < k < n$ nào đó, thì một bước nào đó cho tới $k$ là âm, nên mọi bước sau đó đều âm, và $g(n) < g(k) < 0$, điều này sai. Vậy $u \prec b$. Với $x$ theo một thứ tự bất kỳ, gọi $Q$ là một ma trận hoán vị với $x = Qa$. Khi đó $x \le Qu$ và $Qu \prec y$ theo @prop:majz-order.

2 kéo theo 3. Vì $\varphi$ tăng, $\sum_i \varphi(x_i) \le \sum_i \varphi(u_i)$, và @thm:majz-hlp cho $\sum_i \varphi(u_i) \le \sum_i \varphi(y_i)$.

3 kéo theo 1. Cố định $k$, đặt $c = b_k$ và $\varphi(t) = \max(t - c, 0)$, một hàm lồi và tăng. Khi đó $\sum_i \varphi(y_i) = \sum_{i \le k}(b_i - c) = S_k(y) - kc$, và $\sum_i \varphi(x_i) \ge \sum_{i \le k} (a_i - c) = S_k(x) - kc$, vì $\varphi(t) \ge t - c$ và $\varphi \ge 0$. Vậy $S_k(x) \le S_k(y)$.

Khẳng định thứ nhất về ma trận. Cho $x = Sy$, và cho $b = Ry$ giảm với một ma trận hoán vị $R$. Khi đó $x = (SR^{-1})b$, và $SR^{-1}$ là dưới ngẫu nhiên kép. Cố định $1 \le k \le n$ và một tập $I$ có $k$ phần tử, và đặt $w_j = \sum_{i \in I} (SR^{-1})_{ij}$. Khi đó $0 \le w_j \le 1$ và $\sum_j w_j \le k$. Đồng nhất thức @eq:majz-weights đúng với các $w_j$ này. Hai tổng đầu tiên của nó $\le 0$ như trước, và bây giờ số hạng cuối của nó $\le 0$, vì $b_k \ge 0$. Vậy $\sum_{i \in I} x_i \le S_k(y)$, và @eq:majz-max-form cho $S_k(x) \le S_k(y)$.

Khẳng định thứ hai về ma trận. Lấy $u$ với $a \le u \prec b$ như trên, và lấy một ma trận ngẫu nhiên kép $D$ với $u = Db$ theo @thm:majz-doubly-stochastic. Đặt $c_i = a_i/u_i$ nếu $u_i > 0$, và $c_i = 0$ nếu $u_i = 0$, và khi đó cũng có $a_i = 0$. Khi đó $0 \le c_i \le 1$ và $a = \operatorname{diag}(c)Db$. Ma trận $\operatorname{diag}(c)D$ có các phần tử $\ge 0$, các tổng hàng $c_i \le 1$ và các tổng cột nhiều nhất bằng các tổng cột của $D$. Với $x = Qa$ và $b = Ry$, ma trận $S = Q\operatorname{diag}(c)DR$ là dưới ngẫu nhiên kép và $x = Sy$.
:::

Các dấu là quan trọng trong cả hai khẳng định về ma trận. Với $n = 1$, $(-1) \prec_w (0)$, nhưng $S(0) = (0)$ với mỗi $S$. Và $(0)(-1) = (0)$ không bị trội yếu bởi $(-1)$.

::: corollary cor:majz-weak-image (Ảnh qua các hàm lồi) {lean="none: Mathlib không có tính trội"}
Cho $I$ là một khoảng, cho $g : I \to \mathbb{R}$ là một hàm lồi, và viết $g(x) = (g(x_1), \dots, g(x_n))$ với $x \in I^n$.

1. Nếu $x, y \in I^n$ và $x \prec y$, thì $g(x) \prec_w g(y)$.
2. Nếu $g$ cũng tăng, và $x, y \in I^n$ với $x \prec_w y$, thì $g(x) \prec_w g(y)$.
:::

::: proof
Phần 1. Cố định $k$, gọi $c$ là phần tử lớn thứ $k$ của $g(y)$, và đặt $\varphi(t) = \max(t - c, 0)$. Khi đó $\varphi \circ g$ lồi trên $I$, vì $\varphi$ tăng và lồi: $\varphi(g((1 - s)p + sq)) \le \varphi((1 - s)g(p) + sg(q)) \le (1 - s)\varphi(g(p)) + s\varphi(g(q))$. Theo @cor:majz-convex-interval, $\sum_i \varphi(g(x_i)) \le \sum_i \varphi(g(y_i))$. Bây giờ bước “3 kéo theo 1” ở trên cho $S_k(g(x)) \le S_k(g(y))$.

Phần 2. Lấy $u$ với $x \le u \prec y$ từ định lý. Theo phần 3 của @prop:majz-order, các phần tử của $u$ nằm giữa phần tử nhỏ nhất và phần tử lớn nhất của $y$, nên $u \in I^n$. Khi đó $g(x) \le g(u)$ theo từng phần tử, và phần 1 cho $S_k(g(x)) \le S_k(g(u)) \le S_k(g(y))$.
:::

## Các tích

Với các danh sách có các phần tử $\ge 0$, có cùng một thứ tự như vậy cho các tích.

::: definition def:majz-log (Tính trội theo lôgarit) {lean="none: Mathlib không có tính trội"}
Cho $x, y \in [0, \infty)^n$. Khi đó $x$ **bị trội yếu theo lôgarit bởi** $y$, viết là $x \prec_{w \log} y$, khi
$$ x^\downarrow_1 x^\downarrow_2 \cdots x^\downarrow_k \le y^\downarrow_1 y^\downarrow_2 \cdots y^\downarrow_k \qquad (k = 1, \dots, n) . $$ {#eq:majz-log}
Nếu các tích đầy đủ cũng bằng nhau, ta viết $x \prec_{\log} y$. Quan hệ này là **tính trội theo lôgarit**.
:::

Với các danh sách dương, $x \prec_{w \log} y$ nói rằng $\log x \prec_w \log y$, trong đó lôgarit được lấy theo từng phần tử. Định nghĩa cũng cho phép các phần tử bằng không, và khi đó không có lôgarit.

::: proposition prop:majz-log (Tính trội theo lôgarit) {lean="none: Mathlib không có tính trội"}
Cho $x, y \in [0, \infty)^n$ với $x \prec_{w \log} y$. Cho $f : [0, \infty) \to \mathbb{R}$ là một hàm tăng, và giả sử $t \mapsto f(e^t)$ lồi trên $\mathbb{R}$. Khi đó $f(x) \prec_w f(y)$. Nói riêng, $x^p \prec_w y^p$ với mỗi $p > 0$, trong đó $x^p = (x_1^p, \dots, x_n^p)$, và $x \prec_w y$.
:::

::: proof
Đặt $a = x^\downarrow$ và $b = y^\downarrow$. Vì $f$ tăng, $f(a)$ và $f(b)$ giảm, nên $S_k(f(x)) = \sum_{i \le k} f(a_i)$, và điều tương tự đúng với $y$. Gọi $m$ là số phần tử dương của $a$, nên $a_1, \dots, a_m > 0$ và các phần tử khác bằng $0$. Khi đó $b_1 \cdots b_m \ge a_1 \cdots a_m > 0$, nên $b_1, \dots, b_m > 0$.

Cho $k \le m$, và đặt $\alpha_i = \log a_i$ và $\beta_i = \log b_i$ với $i \le k$. Các danh sách này trong $\mathbb{R}^k$ giảm, và lôgarit của @eq:majz-log cho $\alpha \prec_w \beta$. Hàm $g(t) = f(e^t)$ lồi và tăng trên $\mathbb{R}$. Theo phần 2 của @cor:majz-weak-image với $I = \mathbb{R}$, các tổng đầy đủ thỏa mãn $\sum_{i \le k} f(a_i) \le \sum_{i \le k} f(b_i)$.

Cho $k > m$. Khi đó $a_i = 0$ với $m < i \le k$, và $f(0) \le f(b_i)$, vì $b_i \ge 0$. Cộng các bất đẳng thức này vào trường hợp $k = m$, và trường hợp này là rỗng khi $m = 0$.

Với $f(t) = t^p$, trong đó $0^p = 0$, hàm $f(e^t) = e^{pt}$ lồi theo @prop:convex-second-derivative, và $f$ tăng. Trường hợp $p = 1$ cho $x \prec_w y$.
:::

Ví dụ, $x = (2, 2, 0)$ và $y = (4, 1, 1)$ thỏa mãn $2 \le 4$, $4 \le 4$ và $0 \le 4$, nên $x \prec_{w \log} y$, và quả thật $x \prec_w y$. Chương 5 áp dụng mệnh đề này cho các giá trị tuyệt đối của các trị riêng và cho các giá trị kỳ dị của một ma trận.

::: check chk:majz-weak
1. Tìm vectơ $u$ của chứng minh với $x = (3, 1, 0)$ và $y = (4, 2, 2)$.
2. Chỉ ra rằng $(1, 1) \prec_w (2, 0)$ nhưng $(1, 1) \prec_{w \log} (2, 0)$ không đúng.
3. Chỉ ra rằng ma trận $\begin{pmatrix} 1/2 & 1/2 \\ 0 & 1/3 \end{pmatrix}$ là dưới ngẫu nhiên kép, và kiểm tra khẳng định thứ nhất về ma trận với $y = (3, 6)$.
:::
