---
title: "Mã Reed-Solomon"
source: content/D5-coding-theory/07-reed-solomon-bch/02-rsb-rs.md
source_hash: "42b0ef03"
translator: agent
reviewed_by: ""
---

::: definition def:rsb-rs (Mã Reed-Solomon)
Cho $1 \le k \le n \le q$, và cho $\alpha_1, \dots, \alpha_n$ là các phần tử phân biệt của $\mathbb{F}_q$. **Mã Reed-Solomon** $\operatorname{RS}_q[n, k]$ với các điểm này là mã giá trị của các đa thức bậc nhỏ hơn $k$.
:::

::: lean def:rsb-rs
:::

Ký hiệu này không cho thấy các điểm. Các điểm quan trọng đối với các từ, nhưng không ảnh hưởng tới các tham số.

::: theorem thm:rsb-rs-mds (Mã Reed-Solomon là mã MDS)
Cho $1 \le k \le n \le q$. Với mọi cách chọn các điểm, $\operatorname{RS}_q[n, k]$ là một mã $[n, k, n - k + 1]_q$. Vậy nó là một mã MDS.
:::

::: proof
Cho $f \ne 0$ có bậc nhỏ hơn $k$. Theo @thm:pring-roots, nó có nhiều nhất $k - 1$ nghiệm, nên từ mã của nó có ít nhất $n - k + 1 \ge 1$ chữ cái khác không. Vậy không có $f \ne 0$ nào cho từ không. Ánh xạ lấy giá trị là tuyến tính, nên nó là đơn ánh, và số chiều bằng $k$. Khoảng cách tối thiểu là trọng số nhỏ nhất (@thm:lcod-min-weight), nên $d \ge n - k + 1$. Cận Singleton (@thm:cbd-singleton) cho $d \le n - k + 1$.
:::

::: lean thm:rsb-rs-mds
:::

Trong @fig:rsb-mds, hai từ mã ở gần nhau nhất trong mức có thể.

::: figure fig:rsb-mds {fig=d5-rsb-mds width=0.62}
Hai đa thức bậc nhỏ hơn 4 trên $\mathbb{F}_{13}$. Chúng bằng nhau tại ba điểm được đánh dấu và không bằng nhau ở chỗ nào khác, nên các từ mã của chúng có khoảng cách $12 - 3 = 9$.
:::

Cái giá của khoảng cách này là kích thước của bảng chữ cái, vì $q \ge n$. Một mã Reed-Solomon sửa được $\lfloor (n - k)/2 \rfloor$ lỗi theo @thm:chan-correct-detect. Nó cũng sửa được $n - k$ lỗi xóa, vì $k$ chữ cái bất kỳ xác định thông điệp nhờ phép nội suy.

::: example ex:rsb-rs256 (Các byte)
Mã $\operatorname{RS}_{256}[255, 223]$ có $d = 33$. Các chữ cái của nó là các byte. Nó mang 223 byte trong 255 byte và sửa được 16 byte sai, với từ 1 đến 8 bit sai trong mỗi byte. Với cùng $n$, $k$ và $q$, lập luận đếm của @thm:cbd-varshamov chỉ hứa hẹn một mã có $d \ge 21$ và không hơn.
:::

## Ma trận sinh

Các thông điệp $1, x, \dots, x^{k-1}$ cho một ma trận sinh của $\operatorname{RS}_q[n, k]$,
$$ G = \begin{bmatrix} 1 & 1 & \cdots & 1 \\ \alpha_1 & \alpha_2 & \cdots & \alpha_n \\ \vdots & \vdots & & \vdots \\ \alpha_1^{k-1} & \alpha_2^{k-1} & \cdots & \alpha_n^{k-1} \end{bmatrix} . $$ {#eq:rsb-generator}
Một ma trận có dạng này là một ma trận Vandermonde (@fig:rsb-vandermonde).

::: proposition prop:rsb-vandermonde (Định thức Vandermonde)
Cho $F$ là một trường, $k \ge 1$ và $\alpha_1, \dots, \alpha_k \in F$. Ma trận $V$ có phần tử $\alpha_i^j$ ở cột $i$ và hàng $j = 0, \dots, k - 1$ có định thức
$$ \det V = \prod_{1 \le i < j \le k} (\alpha_j - \alpha_i) . $$ {#eq:rsb-vandermonde}
Vậy $V$ khả nghịch đúng khi các $\alpha_i$ phân biệt.
:::

::: proof
Đặt $w_j(x) = (x - \alpha_1) \cdots (x - \alpha_j)$ với $j = 0, \dots, k - 1$, trong đó $w_0 = 1$. Đa thức này bằng $x^j$ cộng với một tổ hợp của $1, \dots, x^{j-1}$. Vậy ta có thể cộng các bội của những hàng phía trên vào hàng $j$ và được hàng $w_j(\alpha_1), \dots, w_j(\alpha_k)$. Hãy làm điều này từ hàng cuối đi lên. Định thức không thay đổi. Trong ma trận mới, $w_j(\alpha_i) = 0$ với $i \le j$, nên đó là một ma trận tam giác trên. Các phần tử trên đường chéo của nó là $w_{i-1}(\alpha_i) = \prod_{l < i} (\alpha_i - \alpha_l)$, và tích của chúng chính là khẳng định. Tích này khác không đúng khi không có nhân tử nào bằng không.
:::

::: lean prop:rsb-vandermonde
:::

Vậy $k$ cột bất kỳ của $G$ đều độc lập. Theo @prop:cbd-mds-columns, điều này chứng minh @thm:rsb-rs-mds lần thứ hai. Với $\operatorname{RS}_{16}[15, 5]$, chương trình còn rút ngẫu nhiên 1000 bộ năm cột và lần nào cũng thấy hạng bằng 5.

::: figure fig:rsb-vandermonde {fig=d5-rsb-vandermonde width=0.95}
Ma trận sinh của $\operatorname{RS}_{16}[15, 5]$ với các điểm $\alpha^0, \dots, \alpha^{14}$, trong đó $\alpha^4 = \alpha + 1$. Một ô mang số $e$ là phần tử $\alpha^e$. Phần tử ở hàng $j$ và cột $i$ là $\alpha^{ij}$.
:::

## Hệ số nhân và mã đối ngẫu

Mã đối ngẫu của một mã Reed-Solomon cần thêm một bậc tự do, là một thừa số cho mỗi vị trí.

::: definition def:rsb-grs (Mã Reed-Solomon tổng quát)
Cho $1 \le k \le n \le q$, cho $\alpha_1, \dots, \alpha_n \in \mathbb{F}_q$ phân biệt, và cho $v_1, \dots, v_n \in \mathbb{F}_q$ khác không. **Mã Reed-Solomon tổng quát** có số chiều $k$ với các điểm và các hệ số nhân này, hay mã GRS, là
$$ \{ (v_1 f(\alpha_1), \dots, v_n f(\alpha_n)) : f \in \mathbb{F}_q[x], \ \deg f < k \} . $$
:::

::: lean def:rsb-grs
:::

Mã này tương đương với $\operatorname{RS}_q[n, k]$ theo nghĩa của @def:lcod-equivalent. Vậy nó cũng là một mã $[n, k, n - k + 1]_q$.

::: theorem thm:rsb-grs-dual (Mã đối ngẫu của một mã GRS) {lean="none: chứng minh cần tổng các giá trị của một đa thức tại các nút với trọng số Lagrange, và một phép đếm số chiều; chứng minh dài"}
Cho $1 \le k < n$, và xét mã GRS có số chiều $k$ với các điểm $\alpha_i$ và các hệ số nhân $v_i$. Mã đối ngẫu của nó là mã GRS có số chiều $n - k$ với cùng các điểm đó và các hệ số nhân
$$ u_i = \Bigl( v_i \prod_{j \ne i} (\alpha_i - \alpha_j) \Bigr)^{-1} \qquad (1 \le i \le n) . $$ {#eq:rsb-dual-multipliers}
:::

::: proof
Cho $\deg f < k$ và $\deg g < n - k$. Tích $p = fg$ có bậc nhiều nhất là $n - 2$. Theo @prop:dual-lagrange, áp dụng cho $n$ điểm,
$$ p(x) = \sum_{i=1}^{n} p(\alpha_i) \prod_{j \ne i} \frac{x - \alpha_j}{\alpha_i - \alpha_j} . $$
So sánh các hệ số của $x^{n-1}$. Ở vế trái, hệ số này bằng 0. Ở vế phải, nó bằng $\sum_i p(\alpha_i) \prod_{j \ne i} (\alpha_i - \alpha_j)^{-1}$, tức là $\sum_i v_i f(\alpha_i) \cdot u_i g(\alpha_i)$. Vậy mọi từ của mã thứ hai đều trực giao với mọi từ của mã thứ nhất. Cả mã thứ hai lẫn mã đối ngẫu đều có số chiều $n - k$ (@thm:lcod-dual-dimension), nên chúng bằng nhau.
:::

Vậy ma trận có các phần tử $u_i \alpha_i^j$ với $0 \le j < n - k$ là một ma trận kiểm tra của mã GRS. Chương 8 tính các hội chứng từ ma trận này.

::: example ex:rsb-dual (Bốn điểm trên trường có năm phần tử)
Lấy các điểm $0, 1, 2, 4$ trong $\mathbb{F}_5$ và $v_i = 1$. Với điểm 0, tích là $(-1)(-2)(-4) = -8 = 2$, nên $u_1 = 3$. Các hệ số nhân còn lại là $2, 1, 4$. Với $k = 2$, ma trận sinh và ma trận kiểm tra là
$$ G = \begin{bmatrix} 1 & 1 & 1 & 1 \\ 0 & 1 & 2 & 4 \end{bmatrix}, \qquad H = \begin{bmatrix} 3 & 2 & 1 & 4 \\ 0 & 2 & 2 & 1 \end{bmatrix} . $$
Tích của hàng thứ nhất của $G$ với các hàng của $H$ là $10 = 0$ và $5 = 0$. Tích của hàng thứ hai là $20 = 0$ và $10 = 0$.
:::

::: check chk:rsb-rs
1. Mã $\operatorname{RS}_{16}[15, 7]$ sửa được bao nhiêu lỗi và bao nhiêu lỗi xóa?
2. Mã $\operatorname{RS}_q[n, n]$ là mã nào, và khoảng cách tối thiểu cùng mã đối ngẫu của nó là gì?
3. Cho $n = q$, tức mọi phần tử của $\mathbb{F}_q$ đều là điểm, và cho $v_i = 1$. Dùng $\prod_{a \ne 0} a = -1$ để tìm mọi $u_i$. Mã đối ngẫu của $\operatorname{RS}_q[q, k]$ với $1 \le k < q$ là mã nào?
:::
