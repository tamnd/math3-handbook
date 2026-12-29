---
title: "Ellipsoid có thể tích lớn nhất"
source: content/G26-convex-geometry/09-john-ellipsoid/02-jhne-ellipsoid.md
source_hash: "298ba4d5"
translator: agent
reviewed_by: ""
---

## Ellipsoid

Cho $\mathcal{E} = MB + b$ là một ellipsoid với một ma trận khả nghịch $M$. Ma trận $MM^T$ xác định dương, nên định lý phổ (@thm:spectral-real) cho một căn bậc hai xác định dương $A = (MM^T)^{1/2}$. Ma trận $Q = A^{-1}M$ có $QQ^T = A^{-1} M M^T A^{-1} = I$, nên $Q$ là ma trận trực giao và $QB = B$. Do đó $MB = AQB = AB$. Vậy ta luôn có thể viết
$$ \mathcal{E} = AB + b = \{ x : |A^{-1}(x - b)| \le 1 \} , \qquad A \text{ xác định dương}, $$
và khi đó $\operatorname{vol}(\mathcal{E}) = \kappa_n \det A$ (@thm:det-volume). Với $y \in B$ và một vectơ $u$, ta có $\langle Ay + b, u \rangle = \langle y, Au \rangle + \langle b, u \rangle \le |Au| + \langle b, u \rangle$, và dấu bằng xảy ra với $y = Au/|Au|$ khi $Au \ne 0$. Vậy
$$ h_{\mathcal{E}}(u) = |Au| + \langle b, u \rangle . $$ {#eq:jhne-support}
Công thức này vẫn đúng khi $A$ chỉ nửa xác định dương, và khi đó $AB + b$ là một vật thể lồi dẹt. Theo @prop:cbod-support-rules, $AB + b \subseteq K$ khi và chỉ khi $|Au| + \langle b, u \rangle \le h_K(u)$ với mọi $u \in S^{n-1}$.

## Định thức

Chứng minh tính duy nhất dựa trên một tính chất của định thức.

::: lemma lem:jhne-det-concave (Bất đẳng thức Minkowski cho định thức) {lean="none: Mathlib có Matrix.det và Matrix.PosSemidef, và không có bất đẳng thức cho định thức của một tổng"}
Cho $A$ và $C$ là các ma trận $n \times n$ nửa xác định dương. Khi đó
$$ \det(A + C)^{1/n} \ge (\det A)^{1/n} + (\det C)^{1/n} . $$
Nếu $A$ xác định dương, dấu bằng chỉ xảy ra khi $C = tA$ với một $t \ge 0$ nào đó.
:::

::: proof
Nếu $\det A = \det C = 0$, vế phải bằng $0$ và $\det(A + C) \ge 0$. Trong trường hợp còn lại, ta có thể đổi chỗ $A$ và $C$ và giả thiết rằng $A$ xác định dương. Đặt $S = A^{1/2}$, một ma trận xác định dương. Ma trận $S^{-1} C S^{-1}$ nửa xác định dương, nên nó có các trị riêng $\lambda_1, \dots, \lambda_n \ge 0$ (@thm:spectral-real). Vì $A + C = S(I + S^{-1}CS^{-1})S$, quy tắc tích (@thm:det-product) cho
$$ \det(A + C) = \det A \prod_{i=1}^n (1 + \lambda_i) , \qquad \det C = \det A \prod_{i=1}^n \lambda_i . $$
Chia điều cần chứng minh cho $(\det A)^{1/n} \prod_i (1 + \lambda_i)^{1/n}$. Nó trở thành
$$ \prod_{i=1}^n \Big( \frac{1}{1 + \lambda_i} \Big)^{1/n} + \prod_{i=1}^n \Big( \frac{\lambda_i}{1 + \lambda_i} \Big)^{1/n} \le \frac{1}{n} \sum_{i=1}^n \frac{1}{1 + \lambda_i} + \frac{1}{n} \sum_{i=1}^n \frac{\lambda_i}{1 + \lambda_i} = 1 , $$
trong đó bất đẳng thức là bất đẳng thức giữa trung bình cộng và trung bình nhân (@prop:lag-am-gm) cho mỗi tích. Xét trường hợp dấu bằng. Nếu có một $\lambda_i = 0$, thì tích thứ hai bằng $0$, và tích thứ nhất chỉ bằng $1$ khi mọi $\lambda_i = 0$, nên $C = 0$. Nếu mọi $\lambda_i > 0$, dấu bằng trong bất đẳng thức giữa các trung bình buộc $\lambda_1 = \dots = \lambda_n = t$. Khi đó $S^{-1} C S^{-1} = tI$ và $C = tA$.
:::

## Sự tồn tại và tính duy nhất

::: theorem thm:jhne-ellipsoid (Ellipsoid lớn nhất) {lean="none: Mathlib không có ellipsoid có thể tích lớn nhất"}
Cho $K \subseteq \mathbb{R}^n$ là một vật thể lồi có điểm trong. Có đúng một ellipsoid có thể tích lớn nhất nằm trong $K$. Nó là **ellipsoid John** $\mathcal{E}_K$ của $K$.
:::

Kế hoạch của chứng minh:

1. Các cặp $(A, b)$ với $A$ nửa xác định dương và $AB + b \subseteq K$ lập thành một tập lồi compact, và $\det A$ có một giá trị lớn nhất dương trên tập này.
2. Hai ellipsoid lớn nhất có cùng ma trận $A$, theo @lem:jhne-det-concave.
3. Nếu tâm của chúng khác nhau, bao lồi của hai ellipsoid chứa một ellipsoid lớn hơn.

::: proof
*Bước 1.* Gọi $\mathcal{P}$ là tập các cặp $(A, b)$ gồm một ma trận đối xứng nửa xác định dương $A$ và một vectơ $b$ sao cho $|Au| + \langle b, u \rangle \le h_K(u)$ với mọi $u \in S^{n-1}$. Theo @eq:jhne-support, đây là các cặp với $AB + b \subseteq K$. Tập $\mathcal{P}$ lồi, vì chuẩn là hàm lồi và các ma trận nửa xác định dương lập thành một nón lồi. Nó đóng, vì mỗi điều kiện liên tục theo $(A, b)$ và $x^T A x \ge 0$ là một điều kiện đóng với mỗi $x$. Chọn $R$ với $K \subseteq RB$. Với $(A, b) \in \mathcal{P}$, điểm $b$ nằm trong $K$, nên $|b| \le R$, và $|Au| \le h_K(u) - \langle b, u \rangle \le 2R$ với mỗi vectơ đơn vị $u$. Vậy $\mathcal{P}$ bị chặn, và nó compact (@thm:heine-borel). Hàm $\det$ liên tục, nên nó có một giá trị lớn nhất $D$ trên $\mathcal{P}$ (@thm:extreme-value-rn). Vì $K$ có một điểm trong $z$, có một hình cầu $z + rB$ nằm trong $K$, và $(rI, z) \in \mathcal{P}$ cho $D \ge r^n > 0$. Một cặp với $\det A = D$ có $A$ xác định dương, nên nó cho một ellipsoid. Mỗi ellipsoid trong $K$ là $AB + b$ với $(A, b) \in \mathcal{P}$, và thể tích của nó là $\kappa_n \det A \le \kappa_n D$. Vậy có một ellipsoid lớn nhất.

*Bước 2.* Cho $(A_1, b_1)$ và $(A_2, b_2)$ trong $\mathcal{P}$ cùng có định thức $D$. Trung điểm $(A, b)$ của chúng nằm trong $\mathcal{P}$, và @lem:jhne-det-concave cho
$$ (\det A)^{1/n} \ge \det(A_1/2)^{1/n} + \det(A_2/2)^{1/n} = D^{1/n} . $$
Vì $D$ là giá trị lớn nhất, dấu bằng xảy ra, nên $A_2 = tA_1$ với một $t \ge 0$ nào đó. Hai định thức bằng nhau cho $t = 1$.

*Bước 3.* Vậy $A_1 = A_2 = A$. Giả sử $b_1 \ne b_2$. Tập $K$ lồi, nên nó chứa bao lồi $H$ của $AB + b_1$ và $AB + b_2$. Đặt $m = (b_1 + b_2)/2$ và $w = A^{-1}(b_2 - b_1)/2 \ne 0$. Ánh xạ $L(x) = A^{-1}(x - m)$ mang $H$ đến bao lồi của $B - w$ và $B + w$, và bao lồi này chứa $B + [-w, w]$, vì $y + tw = \frac{1 - t}{2}(y - w) + \frac{1 + t}{2}(y + w)$ với $|t| \le 1$. Đặt $s = |w|$, $e = w/s$ và $F = I + s e e^T$, một ma trận xác định dương với $\det F = 1 + s$. Với một vectơ đơn vị $u$, đặt $a = |\langle u, e \rangle| \le 1$. Khi đó
$$ h_{FB}(u)^2 = |Fu|^2 = (1 + s)^2 a^2 + 1 - a^2 \le (1 + sa)^2 = h_{B + [-w, w]}(u)^2 , $$
vì hiệu của hai vế là $2s(a - a^2) \ge 0$. Vậy $FB \subseteq B + [-w, w]$ (@prop:cbod-support-rules), và $L^{-1}(FB) = AFB + m$ là một ellipsoid trong $K$ có thể tích $\kappa_n (1 + s) \det A > \kappa_n D$. Điều này không thể xảy ra, nên $b_1 = b_2$.
:::

Bước 3 là cần thiết: hai ma trận trùng nhau, và hai vị trí vẫn có vẻ đều có thể xảy ra. Trong mặt phẳng, lấy $A = I$ và $b_{1,2} = (\mp 1/2, 0)$. Bao lồi của hai hình tròn là một hình sân vận động, và nó chứa hình elip $x^2/(3/2)^2 + y^2 \le 1$ của bước này với $s = 1/2$. Diện tích $3\pi/2$ của hình elip lớn hơn diện tích $\pi$ của mỗi hình tròn, như @fig:jhne-two cho thấy.

::: figure fig:jhne-two {fig=g26-jhne-two width=0.85}
Hai hình tròn đơn vị có tâm $(\pm 1/2, 0)$, bao lồi của chúng, và hình elip có các bán trục $3/2$ và $1$ nằm trong bao lồi. Hình elip có diện tích lớn hơn, bằng $3\pi/2$.
:::

Định lý có hai hệ quả trực tiếp. Cho $T$ là một ánh xạ afin khả nghịch. Nó mang các ellipsoid trong $K$ lên các ellipsoid trong $TK$ và nhân mỗi thể tích với $|\det T|$, nên
$$ \mathcal{E}_{TK} = T \mathcal{E}_K . $$ {#eq:jhne-affine}
Vậy có một ảnh afin của $K$ với $\mathcal{E}_K = B$: lấy $T(x) = A^{-1}(x - b)$ cho $\mathcal{E}_K = AB + b$. Nếu $K = -K$, thì $-\mathcal{E}_K$ là một ellipsoid trong $K$ có cùng thể tích, nên $-\mathcal{E}_K = \mathcal{E}_K$, và tâm của $\mathcal{E}_K$ là $0$.

## Ellipsoid nhỏ nhất

Ở đây một ellipsoid là $\{ x : |Ax - b| \le 1 \}$ với $A$ xác định dương. Nó là $A^{-1}(B + b)$, có thể tích $\kappa_n / \det A$. Mỗi ellipsoid có dạng này. Thật vậy, viết nó là $MB + c$ với $M = PQ$, trong đó $P$ xác định dương và $Q$ trực giao, như ở trên. Khi đó $|M^{-1}(x - c)| = |P^{-1}(x - c)|$, nên $A = P^{-1}$ và $b = P^{-1}c$.

::: corollary cor:jhne-lowner (Ellipsoid nhỏ nhất) {lean="none: Mathlib không có ellipsoid có thể tích nhỏ nhất"}
Cho $K \subseteq \mathbb{R}^n$ là một vật thể lồi có điểm trong. Có đúng một ellipsoid có thể tích nhỏ nhất chứa $K$. Nó là **ellipsoid Löwner** của $K$.
:::

::: proof
Gọi $\mathcal{Q}$ là tập các cặp $(A, b)$, với $A$ nửa xác định dương, sao cho $|Ax - b| \le 1$ với mọi $x \in K$. Tập này lồi, vì $(A, b) \mapsto |Ax - b|$ là hàm lồi với mỗi $x$, và nó đóng. Chọn $z$ và $r$ với $z + rB \subseteq K$. Với một vectơ đơn vị $u$, các điểm $z \pm ru$ cho $|2rAu| \le |A(z + ru) - b| + |A(z - ru) - b| \le 2$, nên $|Au| \le 1/r$, và $|b| \le |Az| + 1 \le |z|/r + 1$. Vậy $\mathcal{Q}$ compact, và $\det$ có một giá trị lớn nhất $D$ trên nó. Nếu $K \subseteq RB$, thì $(I/R, 0) \in \mathcal{Q}$, nên $D > 0$. Các ellipsoid bao quanh $K$ là các tập của các cặp trong $\mathcal{Q}$ với $A$ xác định dương, và thể tích nhỏ nhất ứng với $\det A$ lớn nhất. Vậy có một ellipsoid nhỏ nhất.

Cho $(A_1, b_1)$ và $(A_2, b_2)$ cùng có $\det = D$. Như trong bước 2 ở trên, trung điểm và @lem:jhne-det-concave cho $A_1 = A_2 = A$. Giả sử $b_1 \ne b_2$ và đặt $b = (b_1 + b_2)/2$. Với $x \in K$, các vectơ $p = Ax - b_1$ và $q = Ax - b_2$ khác nhau và $|p|, |q| \le 1$. Khi đó $|p + q|^2 = 2|p|^2 + 2|q|^2 - |p - q|^2 < 4$, nên $|Ax - b| = |p + q|/2 < 1$. Hàm liên tục $x \mapsto |Ax - b|$ có một giá trị lớn nhất $\rho < 1$ trên tập compact $K$, và $\rho > 0$. Khi đó $(A/\rho, b/\rho) \in \mathcal{Q}$ với $\det = D/\rho^n > D$. Điều này không thể xảy ra, nên $b_1 = b_2$.
:::

Khi $K = -K$, cả hai ellipsoid có tâm $0$, và chúng gắn với nhau qua phép lấy tập cực, theo một nghĩa chính xác (@exr:jhne-polar-ellipsoids).

::: check chk:jhne-ellipsoid

1. Viết hình elip $\{ (x, y) : x^2 + xy + y^2 \le 1 \}$ dưới dạng $AB$ với $A$ xác định dương, và tìm diện tích của nó.
2. Kiểm tra @lem:jhne-det-concave cho $A = \operatorname{diag}(1, 4)$ và $C = \operatorname{diag}(4, 1)$.
3. Vì sao ellipsoid John của hình vuông $[-1, 1]^2$ có tâm tại $0$?
:::
