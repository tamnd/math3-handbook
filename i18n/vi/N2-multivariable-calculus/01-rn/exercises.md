---
title: Bài tập
source: content/N2-multivariable-calculus/01-rn/exercises.md
source_hash: "5c2c657a"
translator: agent
reviewed_by: ""
---

::: exercise exr:rn-norms-practice {level=1}
Cho $\mathbf{x} = (1, -2, 0, 2)$ và $\mathbf{y} = (3, 0, -1, 1)$ trong $\mathbb{R}^4$.

1. Tính $\lVert \mathbf{x} \rVert$, $\lVert \mathbf{x} \rVert_1$ và $\lVert \mathbf{x} \rVert_\infty$, và tương tự cho $\mathbf{y}$.
2. Tính khoảng cách $d(\mathbf{x}, \mathbf{y})$, và các khoảng cách giữa $\mathbf{x}$ và $\mathbf{y}$ theo chuẩn 1 và theo chuẩn max.
3. Tính $\mathbf{x} \cdot \mathbf{y}$ và góc giữa $\mathbf{x}$ và $\mathbf{y}$.
:::

::: exercise exr:rn-cauchy-schwarz-practice {level=1}
1. Kiểm tra bất đẳng thức Cauchy-Schwarz với $\mathbf{x} = (2, 1, -2)$ và $\mathbf{y} = (1, 3, 1)$.
2. Tìm giá trị lớn nhất của $x + 2y + 2z$ trên mặt cầu $x^2 + y^2 + z^2 = 1$, và điểm mà tại đó giá trị này đạt được.
3. Chứng minh rằng $(a + b + c)^2 \le 3(a^2 + b^2 + c^2)$ với mọi số thực $a$, $b$ và $c$.
:::

::: exercise exr:rn-lines-planes {level=1}
1. Cho một phương trình tham số của đường thẳng qua $(1, 2, 3)$ và $(2, 0, 4)$. Xác định xem nó có cắt mặt phẳng $x + y + z = 3$ và mặt phẳng $2x + y + z = 3$ hay không, và tìm các giao điểm nếu có.
2. Tìm một phương trình pháp tuyến của mặt phẳng qua $(1, 1, 0)$, $(0, 1, 1)$ và $(1, 0, 1)$.
3. Tìm khoảng cách từ gốc tọa độ tới siêu phẳng $x_1 - x_2 + 2x_3 - 3x_4 + x_5 = 8$ của $\mathbb{R}^5$, và chân đường vuông góc.
:::

::: exercise exr:rn-unit-spheres {level=1}
1. Vẽ các tập $\lVert \mathbf{x} \rVert_1 = 2$, $\lVert \mathbf{x} \rVert = 2$ và $\lVert \mathbf{x} \rVert_\infty = 2$ trong mặt phẳng, trên cùng một hình.
2. Vẽ tập các điểm của mặt phẳng có khoảng cách theo chuẩn max tới $(1, 1)$ không vượt quá $\tfrac12$.
3. Những điểm nào của $\mathbb{R}^2$ có $\lVert \mathbf{x} \rVert_\infty = \lVert \mathbf{x} \rVert$?
:::

::: exercise exr:rn-operator-practice {level=1}
Với mỗi ma trận, tính các cận @eq:rn-entry-bounds cho chuẩn toán tử, rồi tính chuẩn đó.

1. $\begin{bmatrix} 0 & 2 \\ -3 & 0 \end{bmatrix}$. Tìm ảnh của $\mathbf{e}_1$ và $\mathbf{e}_2$.
2. $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$.
3. Ma trận cỡ $1 \times 3$ $\begin{bmatrix} 1 & 2 & 2 \end{bmatrix}$.
:::

::: exercise exr:rn-reverse-triangle {level=2}
Cho $\nu$ là một chuẩn trên $\mathbb{R}^n$.

1. Chứng minh bất đẳng thức tam giác đảo $|\nu(\mathbf{x}) - \nu(\mathbf{y})| \le \nu(\mathbf{x} - \mathbf{y})$ với mọi $\mathbf{x}$ và $\mathbf{y}$.
2. Suy ra rằng nếu $\nu(\mathbf{x}_k - \mathbf{a}) \to 0$ thì $\nu(\mathbf{x}_k) \to \nu(\mathbf{a})$.
3. Với chuẩn Euclid, tìm mọi $\mathbf{x}$ và $\mathbf{y}$ mà phần 1 là một đẳng thức.
:::

::: exercise exr:rn-diagonal-norm {level=2}
1. Cho $D$ là ma trận đường chéo cỡ $n \times n$ với các phần tử đường chéo $d_1, \dots, d_n$. Chứng minh rằng $\lVert D \rVert = \max_i |d_i|$, không dùng giá trị kỳ dị.
2. Chứng minh rằng $\lVert Q \rVert = 1$ với mọi ma trận trực giao $Q$, và $\lVert QA \rVert = \lVert A \rVert$ với mọi ma trận $A$ cỡ $n \times m$.
3. Suy ra chuẩn toán tử của $Q D$ với một ma trận trực giao $Q$ và một ma trận đường chéo $D$.
:::

::: exercise exr:rn-is-it-a-norm {level=2}
Xác định những hàm nào sau đây trên $\mathbb{R}^2$ là chuẩn. Chứng minh các quy tắc của chuẩn, hoặc chỉ ra một quy tắc không thỏa mãn.

1. $\nu(x, y) = 2|x| + 3|y|$.
2. $\nu(x, y) = \sqrt{x^2 + 4y^2}$.
3. $\nu(x, y) = |x - y|$.
4. $\nu(x, y) = \big(\sqrt{|x|} + \sqrt{|y|}\big)^2$.
5. $\nu(x, y) = \max(|x|, |x + y|)$.
:::

::: exercise exr:rn-norm-constants {level=2}
1. Tìm các hằng số tốt nhất $c$ và $C$ với $c \lVert \mathbf{x} \rVert \le \nu(\mathbf{x}) \le C \lVert \mathbf{x} \rVert$ cho chuẩn $\nu(x, y) = \sqrt{x^2 + 4y^2}$ của mặt phẳng. Vẽ hai hình cầu đơn vị.
2. Chứng tỏ rằng $\lVert \mathbf{x} \rVert_1 \le n \lVert \mathbf{x} \rVert_\infty$ với mọi $\mathbf{x}$ trong $\mathbb{R}^n$, và hằng số $n$ không thể làm nhỏ hơn.
3. Với những $\mathbf{x}$ nào trong $\mathbb{R}^n$ thì $\lVert \mathbf{x} \rVert_1 = \sqrt n \, \lVert \mathbf{x} \rVert$?
:::

::: exercise exr:rn-distance-sets {level=2}
1. Cho $\mathbf{p}$ và $\mathbf{q}$ là hai điểm khác nhau của $\mathbb{R}^n$. Chứng minh rằng các điểm $\mathbf{x}$ với $d(\mathbf{x}, \mathbf{p}) = d(\mathbf{x}, \mathbf{q})$ tạo thành một siêu phẳng, và cho vectơ pháp tuyến và một điểm của nó.
2. Tìm khoảng cách giữa hai siêu phẳng song song $\mathbf{a} \cdot \mathbf{x} = b_1$ và $\mathbf{a} \cdot \mathbf{x} = b_2$, tức là khoảng cách nhỏ nhất giữa một điểm của siêu phẳng thứ nhất và một điểm của siêu phẳng thứ hai.
:::

::: exercise exr:rn-operator-compute {level=2 compute=true}
Viết một chương trình ước lượng chuẩn toán tử của $A = \begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}$. Tính $\lVert A\mathbf{u}_k \rVert$ với các vectơ đơn vị $\mathbf{u}_k = (\cos(\pi k/m), \sin(\pi k/m))$, $k = 0, 1, \dots, m - 1$, và lấy giá trị lớn nhất.

1. In ra ước lượng với $m = 4, 16, 64, 256$, và so sánh nó với giá trị đúng tính từ các trị riêng của $A$.
2. Vì sao các góc từ 0 tới $\pi$ là đủ, mà không cần từ 0 tới $2\pi$?
3. Chứng tỏ rằng sai số của ước lượng giảm như $1/m^2$, không phải như $1/m$. Viết $\lVert A\mathbf{u} \rVert^2$ dưới dạng hàm của góc và xét nó gần điểm cực đại.
:::

::: exercise exr:rn-max-row-sum {level=3}
Một chuẩn $\nu$ trên $\mathbb{R}^n$ và một chuẩn $\mu$ trên $\mathbb{R}^m$ cho một chuẩn toán tử $\lVert A \rVert_{\nu, \mu} = \sup \{ \mu(A\mathbf{x}) : \nu(\mathbf{x}) \le 1 \}$ của một ma trận cỡ $m \times n$.

1. Chứng minh rằng chuẩn toán tử ứng với chuẩn max ở cả hai phía là tổng hàng lớn nhất: $\lVert A \rVert_{\infty, \infty} = \max_i \sum_j |a_{ij}|$.
2. Chứng minh rằng chuẩn toán tử ứng với chuẩn 1 ở cả hai phía là tổng cột lớn nhất: $\lVert A \rVert_{1, 1} = \max_j \sum_i |a_{ij}|$.
3. Tính cả hai cho phép trượt $S$ của @ex:rn-shear-norm và so sánh với $\lVert S \rVert$.
:::

::: exercise exr:rn-two-by-two {level=3}
Cho $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, đặt $s = a^2 + b^2 + c^2 + d^2$, và đặt $\Delta = ad - bc$.

1. Chứng minh rằng
$$ \lVert A \rVert^2 = \frac{s + \sqrt{s^2 - 4\Delta^2}}{2} . $$
Dùng các trị riêng của $A^{\mathsf T} A$ cùng vết và định thức của nó.
2. Kiểm tra công thức với phép trượt $S$ của @ex:rn-shear-norm.
3. Suy ra rằng $\lVert A \rVert = \lVert A \rVert_F / \sqrt 2$ đúng khi $A$ là một bội của một ma trận trực giao.
:::

::: exercise exr:rn-norms-compact {level=3}
Hãy cho một chứng minh thứ hai của cận dưới trong @thm:norms-equivalent. Dùng sự kiện một hàm liên tục trên một tập đóng và bị chặn của $\mathbb{R}^n$ có giá trị nhỏ nhất (@thm:extreme-value-rn trong Chương 2), áp dụng trên mặt cầu đơn vị $\{\mathbf{x} : \lVert \mathbf{x} \rVert = 1\}$. Trước hết chứng tỏ rằng mỗi chuẩn $\nu$ là liên tục: $|\nu(\mathbf{x}) - \nu(\mathbf{y})| \le C \lVert \mathbf{x} - \mathbf{y} \rVert$.
:::

::: exercise exr:rn-equality-triangle {level=3}
1. Chứng minh rằng với chuẩn Euclid, $\lVert \mathbf{x} + \mathbf{y} \rVert = \lVert \mathbf{x} \rVert + \lVert \mathbf{y} \rVert$ chỉ khi một vectơ là một bội không âm của vectơ kia.
2. Chứng tỏ rằng điều này không đúng với chuẩn max và với chuẩn 1: hãy cho các vectơ $\mathbf{x}$ và $\mathbf{y}$ của mặt phẳng không là bội của nhau, có dấu bằng trong bất đẳng thức tam giác.
3. Suy ra rằng không có ma trận khả nghịch $B$ cỡ $2 \times 2$ nào cho $\lVert B\mathbf{x} \rVert = \lVert \mathbf{x} \rVert_\infty$ với mọi $\mathbf{x}$ trong $\mathbb{R}^2$. Vậy chuẩn max không phải là chuẩn Euclid trong một hệ tọa độ khác, mặc dù hai chuẩn này tương đương.
:::

::: exercise exr:rn-triangle-lean {level=2 lean=true}
Trong Mathlib, không gian $\mathbb{R}^3$ của sách là `EuclideanSpace ℝ (Fin 3)`, và chuẩn $\lVert \mathbf{x} \rVert$ được viết là `‖x‖`. Chứng minh bất đẳng thức tam giác $\lVert \mathbf{x} + \mathbf{y} \rVert \le \lVert \mathbf{x} \rVert + \lVert \mathbf{y} \rVert$ với $\mathbf{x}$ và $\mathbf{y}$ trong không gian này. Sau đó chứng minh bất đẳng thức tam giác đảo của @exr:rn-reverse-triangle trong đó.
:::

::: lean exr:rn-triangle-lean
:::

::: exercise exr:rn-minkowski {level=4 source=minkowski1896}
Cho $K$ là một tập con của $\mathbb{R}^n$. Chứng minh rằng $K$ là hình cầu đơn vị $\{\nu \le 1\}$ của một chuẩn $\nu$ khi và chỉ khi $K$ có năm tính chất sau:

1. $K$ bị chặn;
2. $K$ chứa một hình cầu $\lVert \mathbf{x} \rVert \le r$ với $r > 0$;
3. $K$ đối xứng: $-\mathbf{x} \in K$ với mọi $\mathbf{x} \in K$;
4. $K$ lồi: nó chứa đoạn thẳng nối hai điểm bất kỳ của nó;
5. $K$ chứa mọi điểm $\mathbf{x}$ có $t\mathbf{x} \in K$ với mọi $0 < t < 1$.

Với chiều ngược lại, đặt $\nu(\mathbf{x}) = \inf \{ t > 0 : \mathbf{x} / t \in K \}$, hàm cỡ của $K$.
:::
