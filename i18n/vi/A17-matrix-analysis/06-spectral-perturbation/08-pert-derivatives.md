---
title: Đạo hàm của các trị riêng và các vectơ riêng
source: content/A17-matrix-analysis/06-spectral-perturbation/08-pert-derivatives.md
source_hash: "3a0bb0f3"
translator: agent
reviewed_by: ""
---

Các cận của các Mục 6.2 đến 6.7 đúng với mọi nhiễu, nhỏ hay lớn. Với một nhiễu nhỏ của một trị riêng đơn, ta có thể nói nhiều hơn. Trị riêng dịch chuyển dọc theo một đường trơn, và đạo hàm cấp một của nó có một công thức ngắn. Công cụ của ta là định lý hàm ẩn của N3 (@thm:bder-implicit-function). Tại một trị riêng kép, đường trơn có thể không tồn tại, và phần cuối của mục này chỉ ra điều đó với hai tham số.

## Vectơ riêng trái và vectơ riêng phải

Một trị riêng $\lambda_0$ của $A \in M_n$ là trị riêng đơn khi [[algebraic-multiplicity|bội đại số]] của nó bằng $1$, tức là khi $\lambda_0$ là một nghiệm đơn của đa thức đặc trưng. Một vectơ riêng phải là một vectơ $x \ne 0$ với $Ax = \lambda_0 x$. Một vectơ riêng trái là một vectơ $y \ne 0$ với $y^*A = \lambda_0 y^*$, tức là $A^*y = \bar\lambda_0 y$. Các vectơ riêng trái tồn tại, vì $\det(A^* - \bar\lambda_0 I)$ là liên hợp phức của $\det(A - \lambda_0 I) = 0$.

::: lemma lem:pert-left-right (Vectơ riêng trái và vectơ riêng phải của một trị riêng đơn) {lean="none: Mathlib có các vectơ riêng và bội của một nghiệm, nhưng không có liên hệ này giữa chúng"}
Cho $\lambda_0$ là một trị riêng đơn của $A \in M_n$ với một vectơ riêng phải $x_0$ và một vectơ riêng trái $y_0$.

1. Mỗi $x \in \mathbb{C}^n$ với $(A - \lambda_0 I)x = 0$ là một bội của $x_0$, và mỗi $y \in \mathbb{C}^n$ với $y^*(A - \lambda_0 I) = 0$ là một bội của $y_0$.
2. $y_0^*x_0 \ne 0$.
:::

::: proof
Với $n = 1$ mọi vectơ là các số, và cả hai khẳng định đều đúng. Cho $n \ge 2$. Đặt $u_1 = x_0/\lVert x_0 \rVert$, mở rộng nó thành một cơ sở trực chuẩn $u_1, \dots, u_n$ của $\mathbb{C}^n$ (@alg:cip-gram-schmidt), và gọi $U$ là ma trận unita có các cột $u_j$. Khi đó $U^*AUe_1 = U^*Au_1 = \lambda_0 e_1$, nên
$$ U^*AU = \begin{pmatrix} \lambda_0 & w^* \\ 0 & C \end{pmatrix} $$
với $w \in \mathbb{C}^{n-1}$ và $C \in M_{n-1}$. Theo @lem:inv-block-det, $\det(zI - A) = \det(zI - U^*AU) = (z - \lambda_0)\det(zI - C)$. Vì $\lambda_0$ là một nghiệm đơn, $\det(\lambda_0 I - C) \ne 0$, nên $C - \lambda_0 I$ khả nghịch.

Cho $(A - \lambda_0 I)x = 0$, và viết $U^*x = (\xi, v)$ với $\xi \in \mathbb{C}$ và $v \in \mathbb{C}^{n-1}$. Các $n - 1$ hàng cuối của $(U^*AU - \lambda_0 I)U^*x = 0$ nói rằng $(C - \lambda_0 I)v = 0$. Vậy $v = 0$ và $x = \xi u_1$, một bội của $x_0$.

Cho $y^*(A - \lambda_0 I) = 0$, và viết $U^*y = (\eta, v)$. Khi đó $(U^*y)^*(U^*AU - \lambda_0 I) = y^*(A - \lambda_0 I)U = 0$. Các $n - 1$ phần tử cuối của vectơ hàng này cho
$$ \bar\eta\, w^* + v^*(C - \lambda_0 I) = 0 , \qquad \text{nên} \qquad v^* = -\bar\eta\, w^*(C - \lambda_0 I)^{-1} . $$
Vậy $\eta$ xác định $v$, và $\eta = 0$ cho $y = 0$. Các nghiệm $y$ tạo thành một không gian con, và ánh xạ tuyến tính $y \mapsto \eta$ là đơn ánh trên không gian con đó. Vậy không gian con này có số chiều nhiều nhất là $1$, và nó được sinh bởi $y_0$. Điều này chứng minh phần 1. Với $y = y_0 \ne 0$ ta được $\eta \ne 0$, và $U^*x_0 = \lVert x_0 \rVert e_1$ cho
$$ y_0^*x_0 = (U^*y_0)^*(U^*x_0) = \bar\eta\,\lVert x_0 \rVert \ne 0 . $$
:::

Với một trị riêng kép, phần 2 có thể không đúng. Ma trận $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ có vectơ riêng phải $e_1$ và vectơ riêng trái $e_2$ của trị riêng $0$, và $e_2^*e_1 = 0$.

## Một trị riêng đơn là một hàm trơn

Định lý hàm ẩn của N3 là một định lý về các không gian Banach thực. Ta xem $M_n$ là một không gian định chuẩn thực có số chiều $2n^2$ với chuẩn toán tử, và xem $\mathbb{C}$ và $\mathbb{C}^n$ là các không gian định chuẩn thực có số chiều $2$ và $2n$. Vậy đạo hàm $D\lambda(A)$ dưới đây là một ánh xạ tuyến tính thực từ $M_n$ vào $\mathbb{C}$. Công thức cho thấy nó cũng tuyến tính phức.

::: theorem thm:pert-simple (Một trị riêng đơn là một hàm lớp $C^1$ của ma trận) {lean="none: Mathlib có định lý hàm ẩn, nhưng không có phát biểu nào về các trị riêng xem như các hàm của một ma trận"}
Cho $\lambda_0$ là một trị riêng đơn của $A_0 \in M_n$, với một vectơ riêng phải $x_0$ và một vectơ riêng trái $y_0$ được chuẩn hóa sao cho $y_0^*x_0 = 1$. Khi đó có một tập mở $U_0 \subseteq M_n$ với $A_0 \in U_0$ và các ánh xạ lớp $C^1$ $\lambda \colon U_0 \to \mathbb{C}$ và $x \colon U_0 \to \mathbb{C}^n$ với $\lambda(A_0) = \lambda_0$ và $x(A_0) = x_0$, sao cho với mỗi $A \in U_0$:

1. $\lambda(A)$ là một trị riêng đơn của $A$, và $Ax(A) = \lambda(A)x(A)$ với $y_0^*x(A) = 1$;
2. với mỗi $E \in M_n$ và mỗi vectơ riêng trái $y$ của $A$ ứng với $\lambda(A)$,
$$ D\lambda(A)E = \frac{y^*E\,x(A)}{y^*x(A)} . $$ {#eq:pert-simple}

Đặc biệt $D\lambda(A_0)E = y_0^*Ex_0$.
:::

::: proof
*Bước 1: các không gian và ánh xạ.* Đặt $X = M_n$, $Y = \mathbb{C} \times \mathbb{C}^n$ và $Z = \mathbb{C}^n \times \mathbb{C}$, xem như các không gian định chuẩn thực. Các cặp trong $Y$ và $Z$ có chuẩn bằng chuẩn lớn hơn của hai phần, như trong N3. Các không gian này hữu hạn chiều. Vậy chúng là các không gian Banach theo phần 1 của @cor:nsp-finite-dim, và mỗi ánh xạ tuyến tính giữa chúng bị chặn theo phần 3. Cho $F \colon X \times Y \to Z$ là
$$ F(A, (\lambda, x)) = \big( (A - \lambda I)x, \; y_0^*x - 1 \big) . $$
Khi đó $F(A_0, (\lambda_0, x_0)) = 0$.

*Bước 2: $F$ thuộc lớp $C^1$.* Các ánh xạ $(A, x) \mapsto Ax$ và $(\lambda, x) \mapsto \lambda x$ là song tuyến tính thực, với $\lVert Ax \rVert \le \lVert A \rVert \lVert x \rVert$ và $\lVert \lambda x \rVert = |\lambda| \lVert x \rVert$, nên chúng bị chặn. Các ánh xạ lấy ra $A$, $\lambda$ hoặc $x$ từ một điểm là tuyến tính và bị chặn, nên mỗi ánh xạ là đạo hàm của chính nó. Theo @cor:bder-product-rule, $F$ khả vi, và
$$ DF(A, (\lambda, x))(E, (\mu, h)) = \big( Ex + (A - \lambda I)h - \mu x, \; y_0^*h \big) . $$
Lấy hai điểm $(A, (\lambda, x))$ và $(A', (\lambda', x'))$ và một hướng $(E, (\mu, h))$ có chuẩn nhiều nhất là $1$. Hai giá trị của $DF$ chỉ khác nhau ở phần thứ nhất, một lượng $E(x - x') + (A - A' - (\lambda - \lambda')I)h - \mu(x - x')$. Độ dài của nó nhiều nhất là $2\lVert x - x' \rVert + \lVert A - A' \rVert + |\lambda - \lambda'|$. Vậy $DF$ liên tục, và $F$ là một ánh xạ lớp $C^1$ (@def:bder-c1).

*Bước 3: đạo hàm riêng theo $(\lambda, x)$ khả nghịch.* Tại điểm xuất phát,
$$ D_2F(A_0, (\lambda_0, x_0))(\mu, h) = \big( (A_0 - \lambda_0 I)h - \mu x_0, \; y_0^*h \big) . $$
Giả sử giá trị này bằng $0$. Nhân phần thứ nhất ở bên trái với $y_0^*$. Vì $y_0^*(A_0 - \lambda_0 I) = 0$ và $y_0^*x_0 = 1$, ta được $\mu = 0$. Khi đó $(A_0 - \lambda_0 I)h = 0$, nên $h = cx_0$ với một $c \in \mathbb{C}$ nào đó theo phần 1 của @lem:pert-left-right, và $0 = y_0^*h = c$. Vậy $D_2F(A_0, (\lambda_0, x_0))$ là đơn ánh. Nó là một ánh xạ tuyến tính thực giữa hai không gian thực có cùng số chiều $2n + 2$. Vậy nó là một song ánh, và ánh xạ ngược của nó tuyến tính và bị chặn.

*Bước 4: hàm ẩn.* @thm:bder-implicit-function cho một tập mở $U_1 \ni A_0$, một tập mở $W_0 \ni (A_0, (\lambda_0, x_0))$ và một ánh xạ lớp $C^1$ $g = (\lambda, x) \colon U_1 \to Y$ với $g(A_0) = (\lambda_0, x_0)$. Ánh xạ $A \mapsto (A, g(A))$ liên tục và $W_0$ mở, nên sau khi ta thu nhỏ $U_1$, $(A, g(A)) \in W_0$ với mọi $A \in U_1$. Khi đó định lý cho $F(A, g(A)) = 0$, tức là
$$ \big( A - \lambda(A)I \big)x(A) = 0 , \qquad y_0^*x(A) = 1 . $$
Phương trình thứ hai cho $x(A) \ne 0$. Vậy $\lambda(A)$ là một trị riêng của $A$ với vectơ riêng $x(A)$.

*Bước 5: trị riêng vẫn là trị riêng đơn.* Chọn $\varepsilon > 0$ với $2\varepsilon$ nhỏ hơn khoảng cách từ $\lambda_0$ đến mỗi trị riêng khác của $A_0$. Nếu $A_0$ không có trị riêng nào khác, thì $n = 1$, và mọi $\varepsilon > 0$ đều dùng được. Theo phần 2 của @cor:pert-continuity có một $\rho > 0$ với $d(\Lambda(A), \Lambda(A_0)) < \varepsilon$ mỗi khi $\lVert A - A_0 \rVert < \rho$. Ánh xạ $\lambda$ liên tục. Vậy có một tập mở $U_0 \subseteq U_1$ với $A_0 \in U_0$, với $\lVert A - A_0 \rVert < \rho$ và $|\lambda(A) - \lambda_0| < \varepsilon$ với mọi $A \in U_0$. Cố định $A \in U_0$, và ghép cặp các phần tử của $\Lambda(A)$ với các phần tử của $\Lambda(A_0)$ sao cho các phần tử được ghép với nhau cách nhau ít hơn $\varepsilon$. Cho $\beta$ là một phần tử của $\Lambda(A)$ với $|\beta - \lambda_0| < \varepsilon$, được ghép với $\alpha$. Khi đó $|\alpha - \lambda_0| < 2\varepsilon$, nên $\alpha$ là phần tử duy nhất $\lambda_0$ của $\Lambda(A_0)$. Vậy nhiều nhất một phần tử của $\Lambda(A)$ cách $\lambda_0$ ít hơn $\varepsilon$. Phần tử $\lambda(A)$ thỏa mãn điều đó, nên nó xuất hiện một lần trong $\Lambda(A)$, và nó là một trị riêng đơn. Điều này chứng minh phần 1.

*Bước 6: đạo hàm.* Cố định $A \in U_0$ và $E \in M_n$, và viết $\lambda' = D\lambda(A)E$ và $x' = Dx(A)E$. Đạo hàm riêng của $F$ theo $A$ là $D_1F(A, (\lambda, x))E = (Ex, 0)$. Theo @eq:bder-implicit-derivative, $D_2F(A, g(A))\,Dg(A) = -D_1F(A, g(A))$. Ta áp dụng nó cho $E$ và lấy phần thứ nhất:
$$ E\,x(A) + \big( A - \lambda(A)I \big)x' - \lambda' x(A) = 0 . $$
Nhân ở bên trái với $y^*$. Vì $y^*(A - \lambda(A)I) = 0$, ta được $y^*Ex(A) = \lambda'\, y^*x(A)$. Trị riêng $\lambda(A)$ là trị riêng đơn theo Bước 5, nên $y^*x(A) \ne 0$ theo phần 2 của @lem:pert-left-right. Chia hai vế, ta được @eq:pert-simple. Tại $A_0$ lấy $y = y_0$, với $y_0^*x_0 = 1$.
:::

Các ánh xạ $\lambda$ và $x$ có các đạo hàm riêng liên tục mọi cấp. Dùng các tọa độ thực. Theo quy tắc Cramer, mỗi phần tử của nghịch đảo của $D_2F(A, g(A))$ là một thương của hai đa thức theo các phần thực và các phần ảo của các phần tử của $A$ và $g(A)$. Mẫu số khác $0$. Vậy @eq:bder-implicit-derivative cho thấy $Dg$ có các đạo hàm riêng liên tục cấp $k$ mỗi khi $g$ có chúng, và quy nạp theo $k$ cho mọi cấp. Không chứng minh nào trong cuốn sách này dùng điều này.

::: example ex:pert-simple-triangular (Một ma trận không chuẩn tắc)
Cho $A_0 = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$ và $\lambda_0 = 1$. Vectơ riêng phải là $x_0 = e_1$. Vectơ riêng trái là nghiệm của $y^*(A_0 - I) = 0$, với $A_0 - I = \begin{pmatrix} 0 & 1 \\ 0 & 1 \end{pmatrix}$, nên $y_0 = (1, -1)$ và $y_0^*x_0 = 1$. Với $E = e_2e_1^*$, ma trận có một số $1$ duy nhất ở hàng $2$ và cột $1$, định lý cho $D\lambda(A_0)E = y_0^*e_2\,e_1^*x_0 = -1$. Ta kiểm tra điều này trực tiếp. Ma trận $A_0 + tE$ có đa thức đặc trưng $z^2 - 3z + 2 - t$, và trị riêng của nó gần $1$ là $\big(3 - \sqrt{1 + 4t}\big)/2$. Đạo hàm của nó tại $t = 0$ là $-\frac12 \cdot \frac{4}{2} = -1$.
:::

Theo @eq:pert-simple, $|D\lambda(A)E| \le \lVert E \rVert\,\lVert x \rVert \lVert y \rVert / |y^*x|$. Số $\lVert x \rVert \lVert y \rVert / |y^*x| \ge 1$ đo trị riêng có thể dịch chuyển nhanh đến đâu, và nó được gọi là số điều kiện của trị riêng. Trong @ex:pert-simple-triangular nó bằng $\sqrt 2$, và $|D\lambda(A_0)E| = 1 \le \sqrt 2\,\lVert E \rVert$. Với một ma trận [[normal-operator|chuẩn tắc]] ta có thể lấy $y = x$, và số này bằng $1$.

## Các ma trận Hermite

Với một ma trận Hermite, vectơ riêng trái và vectơ riêng phải trùng nhau, và các công thức trở nên ngắn hơn. Ta dùng một đường cong $t \mapsto A(t)$ gồm các ma trận Hermite. Đạo hàm của nó là $A'(t)$, cũng là một ma trận Hermite.

::: proposition prop:pert-hermitian-derivative (Đạo hàm dọc một đường cong Hermite) {lean="none: Mathlib không có đạo hàm của các trị riêng của một đường cong ma trận"}
Cho $J \subseteq \mathbb{R}$ là một khoảng mở, cho $t \mapsto A(t)$ là một ánh xạ lớp $C^1$ từ $J$ vào $H_n$, và cho $t_0 \in J$. Cho $A(t_0)$ có các trị riêng $\lambda_1 \ge \dots \ge \lambda_n$ với các vectơ riêng trực chuẩn $u_1, \dots, u_n$, và cho $\lambda_k$ là trị riêng đơn. Khi đó có một khoảng mở $J_0 \ni t_0$ sao cho với $t \in J_0$ trị riêng $\lambda_k(A(t))$ là trị riêng đơn và là một hàm lớp $C^1$ của $t$, với
$$ \frac{d}{dt}\lambda_k(A(t)) \Big|_{t = t_0} = u_k^*A'(t_0)u_k . $$ {#eq:pert-hermitian-value}
Có một ánh xạ lớp $C^1$ $t \mapsto x(t)$ trên $J_0$ với $A(t)x(t) = \lambda_k(A(t))x(t)$, $u_k^*x(t) = 1$ và $x(t_0) = u_k$, và
$$ x'(t_0) = \sum_{j \ne k} \frac{u_j^*A'(t_0)u_k}{\lambda_k - \lambda_j}\, u_j . $$ {#eq:pert-hermitian-vector}
Các vectơ đơn vị $v(t) = x(t)/\lVert x(t) \rVert$ thỏa mãn $v'(t_0) = x'(t_0)$, nên $v(t_0)^*v'(t_0) = 0$.
:::

::: proof
Đặt $A_0 = A(t_0)$. Vì $A_0^* = A_0$ và $\lambda_k$ thực, $u_k^*A_0 = (A_0u_k)^* = \lambda_k u_k^*$. Vậy $u_k$ vừa là một vectơ riêng phải vừa là một vectơ riêng trái, với $u_k^*u_k = 1$. @thm:pert-simple với $x_0 = y_0 = u_k$ cho $U_0$, $\lambda$ và $x$.

Chọn $\varepsilon > 0$ với $2\varepsilon$ nhỏ hơn $|\lambda_j - \lambda_k|$ với mọi $j \ne k$. Ánh xạ $t \mapsto A(t)$ liên tục, và $t \mapsto \lambda(A(t))$ cũng vậy trên tập mở mà ở đó $A(t) \in U_0$. Vậy có một khoảng mở $J_0 \ni t_0$ với $A(t) \in U_0$, $\lVert A(t) - A_0 \rVert < \varepsilon$ và $|\lambda(A(t)) - \lambda_k| < \varepsilon$ với $t \in J_0$. Theo các bất đẳng thức Weyl (@cor:man-weyl), $|\lambda_j(A(t)) - \lambda_j| < \varepsilon$ với mỗi $j$. Với $j \ne k$ điều này cho $|\lambda_j(A(t)) - \lambda_k| > \varepsilon$. Vậy $\lambda_k(A(t))$ là trị riêng duy nhất của $A(t)$ cách $\lambda_k$ ít hơn $\varepsilon$. Trị riêng $\lambda(A(t))$ nằm ở đó, nên $\lambda(A(t)) = \lambda_k(A(t))$, và nó là trị riêng đơn theo @thm:pert-simple.

Theo quy tắc dây chuyền, $t \mapsto \lambda(A(t))$ và $t \mapsto x(t) = x(A(t))$ khả vi, với các đạo hàm $D\lambda(A(t))A'(t)$ và $Dx(A(t))A'(t)$. Các đạo hàm này liên tục theo $t$, nên cả hai ánh xạ thuộc lớp $C^1$. Tại $t_0$, @eq:pert-simple với $y = x(A_0) = u_k$ cho @eq:pert-hermitian-value.

Với vectơ riêng, viết $\lambda(t) = \lambda_k(A(t))$ và lấy đạo hàm $A(t)x(t) = \lambda(t)x(t)$ tại $t_0$ theo quy tắc tích:
$$ A'(t_0)u_k + A_0x'(t_0) = \lambda'(t_0)u_k + \lambda_k x'(t_0) . $$
Nhân ở bên trái với $u_j^*$ với $j \ne k$. Vì $u_j^*u_k = 0$ và $u_j^*A_0 = \lambda_j u_j^*$, ta được $u_j^*A'(t_0)u_k = (\lambda_k - \lambda_j)\,u_j^*x'(t_0)$. Đạo hàm của $u_k^*x(t) = 1$ cho $u_k^*x'(t_0) = 0$. Bây giờ $x'(t_0) = \sum_j (u_j^*x'(t_0))\,u_j$ trong cơ sở trực chuẩn, và đây là @eq:pert-hermitian-vector.

Cuối cùng, $\lVert x(t) \rVert^2 = x(t)^*x(t)$ có đạo hàm $2\operatorname{Re}\big(x(t)^*x'(t)\big)$, và đạo hàm này bằng $2\operatorname{Re}\big(u_k^*x'(t_0)\big) = 0$ tại $t_0$. Vì $\lVert x(t_0) \rVert = 1$, quy tắc thương cho $v'(t_0) = x'(t_0)$. Vectơ này trực giao với $u_k = v(t_0)$.
:::

Công thức @eq:pert-hermitian-vector đúng với một cách chuẩn hóa: $u_k^*x(t) = 1$, với vectơ $u_k$ của điểm xuất phát. Với các vectơ đơn vị, nó chỉ đúng tại $t_0$, cho đường cong $v(t)$ của mệnh đề. Một vectơ riêng đơn vị chỉ được xác định sai khác một thừa số $e^{i\varphi(t)}$. Nếu ta nhân $v(t)$ với một thừa số như vậy với $\varphi(t_0) = 0$, thì đạo hàm tại $t_0$ có thêm số hạng $i\varphi'(t_0)u_k$. Vậy một công thức cho đạo hàm của một vectơ riêng đơn vị luôn dựa trên một cách chọn thừa số này.

::: example ex:pert-two-by-two (Hai trị riêng rời xa nhau)
Cho $A(t) = \begin{pmatrix} 1 & t \\ t & 2 \end{pmatrix}$ và $t_0 = 0$. Khi đó $\lambda_1 = 2$ với $u_1 = e_2$, $\lambda_2 = 1$ với $u_2 = e_1$, và $A'(0) = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. @eq:pert-hermitian-value cho các đạo hàm $e_2^*A'(0)e_2 = 0$ và $e_1^*A'(0)e_1 = 0$. Các trị riêng chính xác là $\big(3 \pm \sqrt{1 + 4t^2}\big)/2$. Các đạo hàm cấp một của chúng tại $0$ bằng $0$, và các đạo hàm cấp hai của chúng là $2$ và $-2$: hai trị riêng rời xa nhau. Với $k = 1$, @eq:pert-hermitian-vector cho $x'(0) = \frac{e_1^*A'(0)e_2}{2 - 1}\,e_1 = e_1$. Vectơ riêng chính xác với $e_2^*x(t) = 1$ là $x(t) = \big(t/(\lambda_1(A(t)) - 1), 1\big)$, và đạo hàm của nó tại $0$ là $(1, 0) = e_1$.
:::

## Hai tham số là quá nhiều

Tại một trị riêng kép định lý không nói gì, và một cách chọn trơn các trị riêng có thể không tồn tại. Đặt
$$ A(s, t) = \begin{pmatrix} s & t \\ t & -s \end{pmatrix} \qquad (s, t \in \mathbb{R}) . $$
Đa thức đặc trưng của nó là $z^2 - (s^2 + t^2)$, nên các trị riêng của nó là $\pm\sqrt{s^2 + t^2}$. Trên mặt phẳng các điểm $(s, t)$ chúng tạo thành nón kép của @fig:pert-cone. Tại gốc tọa độ trị riêng $0$ là trị riêng kép.

::: example ex:pert-cone (Không có trị riêng nào khả vi tại đỉnh)
Không có hàm $\mu$ nào trên một đĩa quanh $(0, 0)$ trong $\mathbb{R}^2$ sao cho $\mu(s, t)$ là một trị riêng của $A(s, t)$ với mỗi $(s, t)$ và $\mu$ khả vi tại $(0, 0)$. Ta không đòi hỏi $\mu$ liên tục.

Giả sử có một $\mu$ như vậy. Khi đó $\mu(0, 0) = 0$. Đặt $L = D\mu(0, 0)$, nên $L(s, t) = as + bt$ với các số thực $a$ và $b$ nào đó. Với một góc $\varphi$ và một $r > 0$ nhỏ, điểm $(r\cos\varphi, r\sin\varphi)$ cho $\mu = \pm r$. Vậy thương $\mu(r\cos\varphi, r\sin\varphi)/r$ bằng $1$ hoặc $-1$. Khi $r \to 0$ nó dần đến $\ell(\varphi) = L(\cos\varphi, \sin\varphi)$, theo định nghĩa của đạo hàm. Vậy $\ell(\varphi) \in \{1, -1\}$ với mỗi $\varphi$. Nhưng $\ell(\varphi) = a\cos\varphi + b\sin\varphi$ liên tục, và $\ell(\varphi + \pi) = -\ell(\varphi)$. Theo định lý giá trị trung gian (@thm:intermediate-value), $\ell$ bằng $0$ tại một điểm trong $[0, \pi]$. Đây là một mâu thuẫn.
:::

::: figure fig:pert-cone {fig=a17-pert-cone width=0.6}
Các trị riêng $\pm\sqrt{s^2 + t^2}$ của $A(s, t)$ tạo thành một nón kép. Trong mặt phẳng $s = 0$ chúng là hai đường thẳng màu cam $\pm t$, cắt nhau tại đỉnh. Trong mặt phẳng $s = 0.35$ chúng là hai đường cong màu xanh dương $\pm\sqrt{t^2 + 0.35^2}$, luôn cách nhau ít nhất $0.7$.
:::

Trên một đường thẳng đi qua gốc tọa độ, bức tranh khác đi. Với một $\varphi$ cố định, $A(r\cos\varphi, r\sin\varphi) = r\,A(\cos\varphi, \sin\varphi)$ có các trị riêng $r$ và $-r$, và đây là các hàm tuyến tính của $r$. Chúng cắt nhau tại $r = 0$. Các trị riêng được sắp thứ tự $|r|$ và $-|r|$ không khả vi tại đó, nhưng cách chọn cắt nhau thì khả vi. Định lý Rellich nói rằng với một tham số thực, một cách chọn như vậy luôn tồn tại.

::: theorem thm:pert-rellich (Rellich) {lean="none: chỉ phát biểu, không chứng minh"}
Cho $I$ là một khoảng mở với $0 \in I$, và cho $t \mapsto A(t)$ là một ánh xạ từ $I$ vào $H_n$ mà các phần tử là các hàm giải tích thực của $t$. Khi đó có một khoảng mở $I' \subseteq I$ với $0 \in I'$ có tính chất sau. Có các hàm giải tích thực nhận giá trị thực $\lambda_1, \dots, \lambda_n$ trên $I'$ và các ánh xạ giải tích thực $v_1, \dots, v_n$ từ $I'$ vào $\mathbb{C}^n$ sao cho với mỗi $t \in I'$:

1. $v_1(t), \dots, v_n(t)$ là một cơ sở trực chuẩn của $\mathbb{C}^n$;
2. $A(t)v_i(t) = \lambda_i(t)v_i(t)$ với $i = 1, \dots, n$.
:::

Một hàm giải tích thực là một hàm bằng tổng của một chuỗi lũy thừa hội tụ quanh mỗi điểm của khoảng của nó. Ta không chứng minh định lý Rellich, và không chứng minh nào trong cuốn sách này dùng nó. Ta phát biểu nó theo dạng của [@parusinskirainer2023, Theorem 2.1], tài liệu này dẫn Rellich [@rellich1937] cho định lý đó. Các hàm $\lambda_i$ không nhất thiết giữ thứ tự giảm dần: chúng có thể cắt nhau, như $r$ và $-r$. Với các vectơ riêng, không thể thay từ giải tích bằng $C^\infty$. Một đường cong các ma trận đối xứng lớp $C^\infty$ có thể có các vectơ riêng không có cách chọn liên tục nào tại $0$ [@parusinskirainer2023, Example 2.7]. Với hai tham số định lý không đúng, như @ex:pert-cone cho thấy, và [@parusinskirainer2023, Section 2.3] cho một ví dụ thứ hai, thuộc về Rellich.

::: check chk:pert-derivatives
1. Cho $A = \operatorname{diag}(3, 1)$ và $E = \begin{pmatrix} 1 & 2 \\ 2 & 0 \end{pmatrix}$. Tìm đạo hàm của $\lambda_1(A + tE)$ tại $t = 0$.
2. Vì sao ma trận $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, với $e_2^*e_1 = 0$, không mâu thuẫn với @lem:pert-left-right?
3. Trên đường thẳng $t = 0$, ma trận $A(s, 0)$ của @ex:pert-cone là $\operatorname{diag}(s, -s)$. Hãy cho một cách chọn các trị riêng của nó khả vi theo $s$. $\lambda_1(A(s, 0))$ có khả vi tại $s = 0$ không?
:::
