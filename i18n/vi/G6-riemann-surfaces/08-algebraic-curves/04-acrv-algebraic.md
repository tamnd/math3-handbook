---
title: "Ảnh là đại số"
source: content/G6-riemann-surfaces/08-algebraic-curves/04-acrv-algebraic.md
source_hash: "36d14f96"
translator: agent
reviewed_by: ""
---

Một phép nhúng cho một tập con compact $\varphi_D(X)$ của $\mathbb{P}^n$. Bây giờ ta chứng minh rằng tập đó là tập các không điểm chung của một họ đa thức. Trước hết ta nói một đường cong trong $\mathbb{P}^n$ là gì.

## Đường cong xạ ảnh trơn

Một đa thức thuần nhất $G$ theo $X_0, \dots, X_n$ có một tập không điểm xác định tốt trong $\mathbb{P}^n$. Gradient $\nabla G = (\partial G/\partial X_0, \dots, \partial G/\partial X_n)$ của nó tại một điểm $q$ được xác định sai khác một nhân tử khác không bởi cách chọn tọa độ của $q$.

::: definition def:acrv-projective-curve (Đường cong đại số xạ ảnh trơn)
Cho $n \geq 1$. Một **đường cong đại số xạ ảnh trơn** trong $\mathbb{P}^n$ là một tập con liên thông $C \subseteq \mathbb{P}^n$ có nhiều hơn một điểm sao cho

1. tập $C$ bằng tập các không điểm chung của một tập các đa thức thuần nhất, tập này có thể rỗng;
2. với mỗi $q \in C$, có $n - 1$ đa thức thuần nhất triệt tiêu trên $C$ và có các gradient độc lập tuyến tính tại $q$.
:::

::: lean def:acrv-projective-curve
:::

Với $n = 1$, điều kiện thứ hai là rỗng, và $C = \mathbb{P}^1$ là trường hợp duy nhất. Một đường cong phẳng xạ ảnh trơn của @def:rsurf-projective-curve là một ví dụ với $n = 2$, vì nó liên thông theo @prop:brc-plane-curve-genus.

::: lemma lem:acrv-curve-surface (Một đường cong trơn là một mặt) {lean="none: chứng minh cần các bản đồ trên một đường cong xạ ảnh trơn theo định lý hàm ẩn, và Mathlib không có cấu trúc đa tạp phức trên không gian xạ ảnh"}
Một đường cong đại số xạ ảnh trơn $C$ là một mặt Riemann compact, trên đó gần mỗi điểm có một thương $X_j/X_k$ các tọa độ là một bản đồ. Phép bao hàm $C \to \mathbb{P}^n$ là một phép nhúng.
:::

::: proof
Cho $q \in C$, và chọn $k$ với $X_k(q) \neq 0$. Ta dùng các tọa độ afin $x_j = X_j/X_k$, $j \neq k$. Cho $G_1, \dots, G_{n - 1}$ như trong điều kiện 2. Theo công thức Euler @eq:rsurf-euler, mỗi $\nabla G_i(q)$ trực giao với vectơ tọa độ $(X_0(q), \dots, X_n(q))$, tức là $\sum_j X_j \, \partial G_i/\partial X_j = 0$ tại $q$. Vậy các đạo hàm theo $X_k$ là tổ hợp của các đạo hàm còn lại, với cùng các hệ số cho mọi $i$. Do đó ma trận Jacobi của $G_1, \dots, G_{n - 1}$ theo $n$ tọa độ afin có hạng $n - 1$ tại $q$.

Theo @thm:implicit-function, dùng như trong chứng minh của @thm:rsurf-affine-curve, các không điểm chung của $G_1, \dots, G_{n - 1}$ gần $q$ là ảnh $Z$ của một đĩa qua một ánh xạ chỉnh hình $\psi$. Một trong các tọa độ $x_j$ là tham số của đĩa. Gần $q$ ta có $C \subseteq Z$, và $C$ gồm các điểm $\psi(t)$ tại đó các hàm $H \circ \psi$ bằng $0$, với các đa thức $H$ của điều kiện 1. Nếu một trong các hàm chỉnh hình này không đồng nhất bằng $0$ gần tham số của $q$ thì $q$ là một điểm cô lập của $C$. Điều này không thể xảy ra, vì $C$ liên thông và có nhiều hơn một điểm. Vậy $C = Z$ gần $q$, và $x_j$ là một bản đồ. Các phép đổi bản đồ là chỉnh hình, vì trên $Z$ mỗi thương các tọa độ là một hàm chỉnh hình của tham số. Là một tập con đóng của $\mathbb{P}^n$, $C$ compact, Hausdorff và có một cơ sở đếm được. Một trong các tọa độ là một bản đồ, nên phép bao hàm là một phép dìm.
:::

## Chiếu xuống một đường thẳng

Cho $\varphi \colon X \to \mathbb{P}^n$ chỉnh hình và không là hằng, đặt $C = \varphi(X)$, và cho $L_0, L_1$ là hai dạng tuyến tính theo các $X_j$. Nếu $L_0$ không triệt tiêu trên toàn bộ $C$, thương $L_1/L_0$ cho một hàm phân hình $f = (L_1/L_0) \circ \varphi$ trên $X$. Đó là phép chiếu $C$ xuống $\mathbb{P}^1$ từ không gian con $L_0 = L_1 = 0$. Nếu $C$ không gặp không gian con này, phép chiếu thỏa mãn một phương trình có bậc tốt nhất có thể.

::: lemma lem:acrv-projection (Phương trình của một phép chiếu) {lean="none: chứng minh dùng bậc của một ánh xạ chỉnh hình và các hàm đối xứng của một thớ, mà Mathlib không có"}
Cho $\varphi$, $C$, $L_0$, $L_1$ như trên, và giả sử $L_0$ không bằng $0$ trên toàn bộ $C$, và $L_0$ và $L_1$ không có không điểm chung trên $C$. Khi đó $f$ không là hằng. Gọi $d$ là bậc của nó. Với mỗi dạng tuyến tính $M$, có một đa thức thuần nhất
$$ G = M^d + c_1(L_0, L_1) \, M^{d - 1} + \dots + c_d(L_0, L_1) , $$ {#eq:acrv-projection}
với $c_j$ thuần nhất bậc $j$ theo hai biến, triệt tiêu trên $C$. Nếu $L_0(q) \neq 0$ tại một điểm $q \in \mathbb{P}^n$, và $p_1, \dots, p_d$ là các điểm của thớ $f^{-1}(t)$ trên $t = (L_1/L_0)(q)$, lặp lại theo bội, thì
$$ \frac{G}{L_0^d}(q) = \prod_{i = 1}^d \Big( \frac{M}{L_0}(q) - \frac{M}{L_0}(\varphi(p_i)) \Big) . $$ {#eq:acrv-projection-product}
:::

::: proof
Giả sử $f$ là một hằng số $c$. Khi đó $L_1 = c L_0$ trên $C$, nên $L_0$ không có không điểm nào trên $C$. Khi đó mọi hàm $(X_j/L_0) \circ \varphi$ chỉnh hình trên $X$, do đó là hằng, và $\varphi$ là hằng. Điều này bị loại trừ.

Đặt $h = (M/L_0) \circ \varphi$. Một cực điểm $p$ của $h$ là một không điểm của $L_0$ trên $C$. Tại đó $L_1 \neq 0$, nên $p$ là một cực điểm của $f$, và $h/f = (M/L_1) \circ \varphi$ bị chặn gần mỗi cực điểm của $f$. Theo phần 2 của @lem:acrv-symmetric, các hàm đối xứng của các giá trị của $h$ trên các thớ của $f$ là các đa thức theo $t$ có bậc nhiều nhất $j$. Nhân hàm thứ $j$ với $(-1)^j$, và gọi kết quả là $\tilde{c}_j(t)$. Khi đó $c_j(L_0, L_1) = L_0^j \, \tilde{c}_j(L_1/L_0)$ là một đa thức thuần nhất bậc $j$. Với $t$ nằm ngoài một tập hữu hạn, @eq:acrv-projection-product chính là định nghĩa của các $\tilde{c}_j$. Khi $t$ dần tới một trong các điểm còn lại $t_0 \in \mathbb{C}$, các điểm của thớ trên $t$ dần tới các điểm của thớ trên $t_0$ kèm bội của chúng, theo @thm:rsurf-local-normal-form. Cả hai vế đều liên tục, nên @eq:acrv-projection-product đúng với mỗi $t \in \mathbb{C}$. Đẳng thức này cho thấy $G = 0$ tại các điểm $q \in C$ với $L_0(q) \neq 0$, vì khi đó $q = \varphi(p_i)$ với một $i$ nào đó. Các điểm còn lại của $C$ là hữu hạn ảnh của các không điểm của $L_0$, và $G$ triệt tiêu tại đó do tính liên tục.
:::

Tích bằng $0$ khi có một $\varphi(p_i)$ có cùng hình chiếu với $q$ và cùng giá trị của $M/L_0$. Chứng minh tiếp theo chọn $M$ sao cho điều này không xảy ra (@fig:acrv-projection).

::: figure fig:acrv-projection {fig=g6-acrv-projection width=0.95}
Một phép chiếu có thể tạo ra điểm kỳ dị. (a) Đường bậc ba xoắn $(s, s^2, s^3)$ với $|s| \leq 1.35$, và đường thẳng nét đứt đi qua hai điểm $s = \pm 1$ của nó. Đường cong màu xám là hình chiếu của nó xuống mặt phẳng đáy. (b) Phép chiếu theo phương của đường thẳng này. Hai điểm có cùng ảnh, và ảnh $y^2 = x^3 + x^2$ với $x = s^2 - 1$, $y = s^3 - s$ có hai nhánh tại đó.
:::

## Định lý

::: theorem thm:acrv-algebraic (Mặt Riemann compact là đường cong đại số) {lean="none: chứng minh dùng các phép nhúng vào không gian xạ ảnh bởi các ước rất dồi dào, điều này dựa trên định lý Riemann-Roch mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact.

1. Với mỗi ánh xạ chỉnh hình $\varphi \colon X \to \mathbb{P}^n$ không là hằng, $\varphi(X)$ là tập các không điểm chung của các đa thức thuần nhất triệt tiêu trên nó.
2. Nếu $\varphi$ là một phép nhúng thì $C = \varphi(X)$ là một đường cong đại số xạ ảnh trơn, và $\varphi \colon X \to C$ là song chỉnh hình.
3. Nếu $X$ có giống $g$ thì $X$ song chỉnh hình với một đường cong đại số xạ ảnh trơn trong $\mathbb{P}^{g + 1}$.
:::

::: proof
*Phần 1.* Đặt $C = \varphi(X)$ và cho $q \notin C$. Ta cần một đa thức thuần nhất $G$ triệt tiêu trên $C$ và không triệt tiêu tại $q$. Ta chọn ba dạng tuyến tính. Mỗi điều kiện dưới đây loại đi các không điểm của hữu hạn dạng tuyến tính khác không trên không gian các dạng tuyến tính, nên có thể thỏa mãn được.

- Chọn $L_0$ với $L_0(q) \neq 0$ và $L_0 \neq 0$ tại một điểm của $C$. Khi đó $L_0$ có hữu hạn không điểm trên $C$.
- Chọn $L_1$ khác $0$ tại mọi không điểm đó. Ta được $f$, $d$ và $t = (L_1/L_0)(q)$ như trong @lem:acrv-projection, và thớ $p_1, \dots, p_d$ trên $t$.
- Các điểm $\varphi(p_i)$ khác $q$. Chọn $M$ với $(M/L_0)(\varphi(p_i)) \neq (M/L_0)(q)$ với mỗi $i$.

Với $M$ này, vế phải của @eq:acrv-projection-product khác $0$. Vậy $G(q) \neq 0$.

*Phần 2.* Là ảnh của $X$, $C$ liên thông, và nó có nhiều hơn một điểm. Điều kiện 1 của @def:acrv-projective-curve là phần 1. Đặt $q = \varphi(p)$. Chọn $L_0$ với $L_0(q) \neq 0$. Vì $\varphi$ là một phép dìm, có một hàm $(X_j/L_0) \circ \varphi$ có đạo hàm khác không tại $p$. Vậy ta có thể chọn $L_1$ không có không điểm chung với $L_0$ trên $C$ và sao cho $f$ có đạo hàm khác không tại $p$. Thớ của $f$ trên $f(p)$ gồm $p_1 = p$, với bội $1$, và các điểm $p_2, \dots, p_d$ khác $p$. Vì $\varphi$ đơn ánh, $\varphi(p_i) \neq q$ với $i \geq 2$. Cho $M$ là một dạng tuyến tính với
$$ (M/L_0)(\varphi(p_i)) \neq (M/L_0)(q) , \qquad i = 2, \dots, d . $$ {#eq:acrv-good-form}
Trong @eq:acrv-projection, ta lấy đạo hàm $G$ như một đa thức theo $L_0, L_1, M$. Theo @eq:acrv-projection-product, tại $q$ đạo hàm theo $M$ bằng $L_0(q)^{d - 1}$ nhân với đạo hàm của $\prod_i (T - (M/L_0)(\varphi(p_i)))$ tại $T = (M/L_0)(q)$. Đây là một nghiệm đơn, nên đạo hàm là một số $e \neq 0$. Theo quy tắc dây chuyền, $\nabla G(q)$ bằng $e \nabla M$ cộng một tổ hợp của $\nabla L_0$ và $\nabla L_1$.

Các dạng $L_0, L_1$ độc lập, vì $f$ không là hằng. Các dạng $M$ thỏa mãn @eq:acrv-good-form là các dạng nằm ngoài hữu hạn không gian con thực sự. Vậy ta có thể lần lượt chọn $M_1, \dots, M_{n - 1}$, mỗi dạng thỏa mãn @eq:acrv-good-form và nằm ngoài không gian sinh bởi $L_0, L_1$ và các dạng đã chọn trước nó. Các gradient tại $q$ của $n - 1$ đa thức ứng với chúng là độc lập. Đó là điều kiện 2.

Theo @lem:acrv-curve-surface, $C$ là một mặt Riemann với các thương tọa độ làm bản đồ, nên $\varphi \colon X \to C$ chỉnh hình. Nó là song ánh, nên nó song chỉnh hình theo @thm:rsurf-local-normal-form.

*Phần 3.* Đây là phần 2 áp dụng cho phép nhúng vào $\mathbb{P}^{g + 1}$ của @thm:acrv-very-ample.
:::

Chứng minh không dùng bao đóng của một tập không điểm afin nào. Nó cũng đúng khi $C$ nằm trong một siêu phẳng. Với $n = 1$, không có gì để chọn trong phần 2.

::: corollary cor:acrv-rational-functions (Các hàm trên đường cong) {lean="none: chứng minh dùng định lý rằng một mặt Riemann compact là một đường cong đại số, mà Mathlib không có"}
Cho $X$ được nhúng vào $\mathbb{P}^n$ thành $C$. Mỗi hàm phân hình trên $C$ là thu hẹp của một thương $R/S$ của hai đa thức thuần nhất cùng bậc, trong đó $S$ không bằng $0$ trên toàn bộ $C$.
:::

::: proof
Cho $L_0$, $L_1$, $f$ và $d$ như trong chứng minh phần 2 tại một điểm nào đó. Chọn một thớ của $f$ trên một điểm của $\mathbb{C}$ gồm $d$ điểm khác nhau. Các điểm này có ảnh khác nhau trong $\mathbb{P}^n$, nên có một dạng tuyến tính $M$ sao cho $w = (M/L_0) \circ \varphi$ nhận $d$ giá trị khác nhau tại đó. Theo @thm:acrv-primitive, mỗi hàm phân hình là một biểu thức hữu tỉ của $L_1/L_0$ và $M/L_0$. Khử mẫu số bằng một lũy thừa của $L_0$.
:::

Với $n = 2$, phương trình có thể viết tường minh.

::: lemma lem:acrv-plane-image (Các phép nhúng vào mặt phẳng) {lean="none: chứng minh dùng định lý rằng một mặt Riemann compact là một đường cong đại số và phương trình của một phép chiếu, mà Mathlib không có"}
Cho $\varphi \colon X \to \mathbb{P}^2$ là một phép nhúng của một mặt Riemann compact, và cho $L_0, L_1$ và $d$ như trong @lem:acrv-projection. Khi đó $\varphi(X)$ là một đường cong phẳng xạ ảnh trơn bậc $d$.
:::

::: proof
Cho $M$ là một dạng tuyến tính độc lập với $L_0, L_1$, và cho $G$ là đa thức @eq:acrv-projection bậc $d$.

*Tập không điểm của $G$ là $C$.* Cho $G(q) = 0$. Nếu $L_0(q) \neq 0$ thì theo @eq:acrv-projection-product, có một $\varphi(p_i)$ có cùng giá trị của $L_1/L_0$ và $M/L_0$ như $q$, nên $q = \varphi(p_i)$. Nếu $L_1(q) \neq 0$, đổi vai trò của $L_0$ và $L_1$. Cách đổi này cho cùng một $G$: chia cho $L_1^d$, cả hai đa thức đều bằng tích của các $(M/L_1)(q) - (M/L_1)(\varphi(p_i))$ trên thớ, tại những nơi $L_0$ và $L_1$ cùng khác $0$. Nếu $L_0(q) = L_1(q) = 0$ thì $M(q) \neq 0$ và $G(q) = M(q)^d \neq 0$.

*Hai cách chọn cho cùng một đường cong và cùng một đa thức.* Gọi $P(x, y)$ là $G$ với $L_0 = 1$, $L_1 = x$, $M = y$. Trên một thớ của $f$ gồm $d$ điểm khác nhau, hàm $w = (M/L_0) \circ \varphi$ có $d$ giá trị khác nhau, vì $L_1/L_0$ và $M/L_0$ xác định một điểm. Đa thức của @thm:acrv-primitive ứng với $f$ và $w$ có bậc $d$ theo $y$ và chia hết $P$, và $P$ có hạng tử cao nhất $y^d$. Vậy $P$ là đa thức này, sai khác một hằng số. Cho $G'$ ứng với một cách chọn khác $L_0', L_1', M'$. Bậc của $G'$ là số không điểm của $L_0'$ trên $C$, tính cả bội. Số này bằng bậc của ước của $L_0'/L_0$ cộng với số tương ứng của $L_0$, nên nó bằng $d$. Đa thức $G'$ triệt tiêu trên $C$, nên với $L_0 = 1$ nó là một bội của $P$, có bậc nhiều nhất $d$. Vậy $G'$ là một hằng số nhân với $G$.

*Gradient.* Đặt $q = \varphi(p)$. Như trong phần 2 của @thm:acrv-algebraic, có một cách chọn $L_0', L_1'$ để $f'$ có đạo hàm khác không tại $p$. Mọi $M'$ độc lập với chúng đều thỏa mãn @eq:acrv-good-form, vì các điểm khác của thớ có cùng giá trị của $L_1'/L_0'$ và khác $q$. Vậy $\nabla G'(q) \neq 0$, và $\nabla G(q) \neq 0$.
:::

## Hai định lý tổng quát

@thm:acrv-algebraic là một trường hợp của hai định lý về các không gian phức có số chiều bất kỳ. Ta phát biểu chúng mà không chứng minh, và không chứng minh nào trong chương này dùng đến chúng. Định lý Chow nói rằng mỗi tập con đóng của $\mathbb{P}^n$ mà địa phương là tập không điểm của các hàm chỉnh hình thì là tập không điểm của các đa thức thuần nhất [@chow1949]. Định lý Serre, mang tên GAGA theo tên bài báo, so sánh các bó mạch lạc trên một đa tạp xạ ảnh với các bó giải tích mạch lạc trên nó. Hai lý thuyết trùng nhau [@serre1956].

::: check chk:acrv-algebraic
1. Với $X = \mathbb{P}^1$ và $\varphi = (1 : z : z^2)$, lấy $L_0 = X_0$, $L_1 = X_2$ và $M = X_1$. Tìm $d$ và đa thức $G$.
2. Vì sao trong ví dụ này không thể dùng cách chọn $L_0 = X_0$, $L_1 = X_1$?
3. Tìm hai đa thức thuần nhất triệt tiêu trên đường bậc ba xoắn $(1 : z : z^2 : z^3)$ và có các gradient độc lập tại $(1 : 0 : 0 : 0)$.
:::
