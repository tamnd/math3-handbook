---
title: "Đa tạp xạ ảnh là đầy đủ"
source: content/G7-algebraic-varieties/03-morphisms-rational-maps/05-mrat-complete.md
source_hash: "e74ddf85"
translator: agent
reviewed_by: ""
---

## Một thứ thay cho tính compact

Trong tôpô Zariski mọi đa tạp là compact theo nghĩa các phủ mở, kể cả $\mathbb{A}^1$. Vậy khái niệm này không phân biệt $\mathbb{A}^1$ với $\mathbb{P}^1$. Tôpô học có một cách mô tả khác về các không gian compact: $K$ là compact khi và chỉ khi với mọi không gian $Y$ phép chiếu $K \times Y \to Y$ chuyển các tập đóng thành các tập đóng. Cách này dùng được cho các đa tạp.

::: definition def:mrat-complete (Đa tạp đầy đủ) {lean="none: Mathlib has no product of quasi-projective varieties with its Zariski topology, which the definition of a complete variety needs"}
Một đa tạp tựa xạ ảnh $X$ là một **đa tạp đầy đủ** nếu với mọi đa tạp tựa xạ ảnh $Y$ phép chiếu $X \times Y \to Y$ chuyển các tập đóng thành các tập đóng.
:::

Đường thẳng $\mathbb{A}^1$ không đầy đủ. Hypebol $xy = 1$ là đóng trong $\mathbb{A}^1 \times \mathbb{A}^1$, và ảnh của nó qua $(x, y) \mapsto y$ là $\mathbb{A}^1 \setminus \{ 0 \}$, không đóng. Điểm của hypebol trên $y = 0$ bị thiếu vì nó đã đi ra vô cực. Trong $\mathbb{P}^1 \times \mathbb{A}^1$ nó có mặt (@fig:mrat-elimination). Phương trình trở thành $xy = x_0$, và trên $y = 0$ nó có nghiệm $[x_0 : x] = [0 : 1]$.

::: figure fig:mrat-elimination {fig=g7-mrat-elimination width=0.95}
Hai tập đóng trên đường thẳng với tọa độ $y$, và các ảnh của chúng trên đó. Bên trái, parabol $y = x^2 - 1$ trên $\mathbb{C}$, được vẽ với $x$ thực, đạt tới mọi điểm của đường thẳng. Bên phải, hypebol $xy = 1$ trong $\mathbb{A}^1 \times \mathbb{A}^1$ không đạt tới điểm $0$. Các mũi tên cho thấy điểm bị thiếu ở đâu: ở vô cực.
:::

## Định lý

::: theorem thm:mrat-complete (Đa tạp xạ ảnh là đầy đủ) {lean="none: Mathlib has no product of quasi-projective varieties and no elimination theory, which the main theorem of elimination needs"}
Cho $X$ là một đa tạp xạ ảnh và $Y$ là một đa tạp tựa xạ ảnh. Nếu $Z \subseteq X \times Y$ là đóng thì ảnh của nó qua phép chiếu $X \times Y \to Y$ là đóng trong $Y$.
:::

::: proof
*Các bước quy về.* Cho $X \subseteq \mathbb{P}^n$. Khi đó $X \times Y$ là đóng trong $\mathbb{P}^n \times Y$, nên ta có thể giả sử $X = \mathbb{P}^n$. Một tập con của $Y$ là đóng nếu giao của nó với mỗi tập của một phủ mở là đóng trong tập đó. Vậy theo @prop:mrat-affine-basis ta có thể giả sử rằng $Y$ là một tập con đóng của một $\mathbb{A}^m$ nào đó. Khi đó $Z$ là tập không điểm chung trong $\mathbb{P}^n \times Y$ của các đa thức
$$ F_1(x, y), \dots, F_r(x, y) , \qquad F_j \text{ thuần nhất bậc } d_j \text{ theo } x = (x_0, \dots, x_n) , $$
với các hệ số trong $k[Y]$. Đây là phần 4 của @prop:mrat-product, và hữu hạn phương trình là đủ theo định lý cơ sở Hilbert.

*Một điểm ngoài ảnh.* Cố định $q \in Y$. Các dạng $F_1(x, q), \dots, F_r(x, q)$ trong $S = k[x_0, \dots, x_n]$ có một không điểm chung trong $\mathbb{P}^n$ khi và chỉ khi $q$ nằm trong ảnh. Theo Nullstellensatz xạ ảnh (@thm:pvar-nullstellensatz), $q$ *không* nằm trong ảnh khi và chỉ khi với một $d$ nào đó
$$ S_d \subseteq \bigl( F_1(x, q), \dots, F_r(x, q) \bigr) . $$ {#eq:mrat-all-forms}
Với $d \ge 0$ cho $W_d \subseteq Y$ là tập các điểm $q$ thỏa mãn @eq:mrat-all-forms. Phần bù của ảnh là hợp của mọi $W_d$. Vậy chỉ cần chứng tỏ rằng mỗi $W_d$ là mở.

*Hạng của một ma trận.* Phần bậc $d$ của iđêan trong @eq:mrat-all-forms được sinh bởi các tích $x^\alpha F_j(x, q)$, trong đó $x^\alpha$ là một đơn thức bậc $d - d_j$. Hãy viết các hệ số của các tích này thành các hàng của một ma trận $A_d(q)$, với một cột cho mỗi đơn thức bậc $d$. Các phần tử của nó là các hàm trong $k[Y]$. Điểm $q$ nằm trong $W_d$ khi và chỉ khi các hàng sinh ra $S_d$, tức là khi $A_d(q)$ có hạng $N = \dim S_d$. Điều này có nghĩa là một định thức con cỡ $N \times N$ nào đó của $A_d(q)$ khác $0$. Mỗi định thức con là một phần tử của $k[Y]$, nên $W_d$ là một hợp của các tập mở chính.
:::

::: example ex:mrat-rank-matrix (Ma trận của hai dạng tuyến tính)
Cho $X = \mathbb{P}^1$ và $Y = \mathbb{A}^1$ với tọa độ $y$, và cho $Z$ được cho bởi $F_1 = yx_0 - x_1$ và $F_2 = x_0 - yx_1$. Với $d = 1$ các hàng của ma trận là các hệ số của $F_1$ và $F_2$ tại $x_0$ và $x_1$:
$$ A_1(y) = \begin{pmatrix} y & -1 \\ 1 & -y \end{pmatrix} , \qquad \det A_1(y) = 1 - y^2 . $$
Vậy $W_1$ là tập mở $y^2 \ne 1$. Với $y = \pm 1$ các dạng có không điểm chung $[1 : y]$. Do đó ảnh của $Z$ là $\{ 1, -1 \}$, tập không điểm của định thức.
:::

Chứng minh là một phương pháp khử. Ảnh là tập không điểm chung của mọi định thức con cỡ $N \times N$ của mọi ma trận $A_d$. Với $n = 1$ và hai dạng $F$ và $G$ một ma trận là đủ. Đó là ma trận Sylvester, có định thức là kết thức (@exr:mrat-resultant).

## Hệ quả

::: corollary cor:mrat-image (Ảnh của một đa tạp xạ ảnh) {lean="none: Mathlib has no completeness of projective varieties, so the closed image of a projective variety has no statement there"}
Cho $X$ là một đa tạp xạ ảnh và $\varphi : X \to Y$ là một cấu xạ đến một đa tạp tựa xạ ảnh. Khi đó $\varphi(X)$ là đóng trong $Y$.
:::

::: proof
Đồ thị của $\varphi$ là đóng trong $X \times Y$ theo @prop:mrat-graph, và $\varphi(X)$ là ảnh của nó trong $Y$.
:::

::: corollary cor:mrat-constant (Hàm chính quy trên một đa tạp xạ ảnh) {lean="none: Mathlib has no regular functions on projective varieties and no completeness theorem, so their constancy has no statement there"}
Cho $X$ là một đa tạp xạ ảnh và $f \in \mathcal{O}_X(X)$. Nếu $X$ bất khả quy, hoặc chỉ cần liên thông, thì $f$ là hằng. Nói chung $f$ là hằng trên mỗi thành phần liên thông của $X$.
:::

::: proof
Coi $f$ là một cấu xạ $X \to \mathbb{A}^1 \subseteq \mathbb{P}^1$. Theo @cor:mrat-image ảnh là đóng trong $\mathbb{P}^1$, và nó không chứa điểm ở vô cực. Các tập con đóng của $\mathbb{P}^1$ khác $\mathbb{P}^1$ là hữu hạn, nên ảnh là hữu hạn. Nếu $X$ liên thông thì ảnh liên thông, nên nó là một điểm. Một không gian bất khả quy là liên thông. Với khẳng định cuối cùng, hãy áp dụng điều này cho các thành phần liên thông. Mỗi thành phần là một hợp của một số trong hữu hạn thành phần bất khả quy, nên nó đóng trong $X$ và là xạ ảnh.
:::

::: corollary cor:mrat-affine-projective (Afin và xạ ảnh) {lean="none: Mathlib has no completeness of projective varieties and no morphisms to affine varieties as sets of points, so this corollary has no statement there"}
Một cấu xạ từ một đa tạp xạ ảnh bất khả quy đến một đa tạp afin là hằng. Một đa tạp tựa xạ ảnh vừa xạ ảnh vừa afin là một tập hữu hạn.
:::

::: proof
Các tọa độ của cấu xạ là các hàm chính quy, nên chúng là hằng theo @cor:mrat-constant. Với khẳng định thứ hai hãy áp dụng khẳng định thứ nhất cho phép nhúng của mỗi thành phần bất khả quy vào đa tạp afin.
:::

::: check chk:mrat-complete
1. Tập $\{ ([x_0 : x_1], y) : x_1y = x_0 \} \subseteq \mathbb{P}^1 \times \mathbb{A}^1$ là đóng. Ảnh của nó trong $\mathbb{A}^1$ là gì?
2. Với những $(a, b, c, e) \in \mathbb{A}^4$ nào các dạng tuyến tính $as + bt$ và $cs + et$ có một không điểm chung trong $\mathbb{P}^1$? Ma trận $A_1$ của chứng minh là gì?
3. Cho một hàm chính quy không là hằng trên đa tạp xạ ảnh $\{ [1 : 0], [0 : 1] \} \subseteq \mathbb{P}^1$.
:::
