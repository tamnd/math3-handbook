---
title: Ứng dụng
source: content/N2-multivariable-calculus/09-lagrange/04-lag-applications.md
source_hash: "cb33ff1f"
translator: agent
reviewed_by: ""
---

Mục này dùng phương pháp cho bốn bài toán cổ điển. Trong mỗi bài, phần khó thường là bước 1, chứng minh rằng giá trị cực trị tồn tại, chứ không phải các phương trình.

## Hình hộp lớn nhất nằm trong một ellipsoid

Tìm hình hộp lớn nhất có các mặt song song với các mặt phẳng tọa độ nằm trong ellipsoid
$$ \frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1 , \qquad a, b, c > 0 . $$
Do tính đối xứng, hình hộp có tâm tại gốc tọa độ và đỉnh $(x, y, z)$ với $x, y, z > 0$ nằm trên ellipsoid, và thể tích của nó là $V = 8xyz$. Trên phần $E_+$ của ellipsoid với $x, y, z \ge 0$, là một tập compact, $V$ có giá trị lớn nhất. Trên mép của $E_+$, nơi một tọa độ bằng 0, thể tích bằng 0, nên giá trị lớn nhất đạt tại một điểm với $x, y, z > 0$. Một điểm như vậy là cực đại địa phương của $V$ trên toàn ellipsoid, và định lý áp dụng được tại đó, vì $\nabla g = (2x/a^2, 2y/b^2, 2z/c^2) \ne \mathbf{0}$.

Các phương trình là
$$ 8yz = \frac{2\lambda x}{a^2} , \qquad 8xz = \frac{2\lambda y}{b^2} , \qquad 8xy = \frac{2\lambda z}{c^2} . $$
Nhân chúng lần lượt với $x$, $y$ và $z$: mỗi vế trái trở thành $8xyz$, nên
$$ \frac{x^2}{a^2} = \frac{y^2}{b^2} = \frac{z^2}{c^2} . $$
Ba số bằng nhau này có tổng bằng 1, nên mỗi số bằng $\tfrac13$. Đỉnh là $(a, b, c)/\sqrt3$, và thể tích lớn nhất là
$$ V = \frac{8abc}{3\sqrt3} . $$
Ellipsoid có thể tích $\tfrac43 \pi abc$ (Chương 11 chứng minh điều này), nên hình hộp lớn nhất chiếm phần $2/(\sqrt3 \, \pi) \approx 0.368$ của nó, bất kể $a$, $b$ và $c$ là bao nhiêu. @fig:lag-box minh họa trường hợp $a = 2$, $b = \tfrac32$, $c = 1$, với $V = 8/\sqrt3 \approx 4.619$.

::: figure fig:lag-box {fig=n2-box-in-ellipsoid width=0.55}
Hình hộp lớn nhất nằm trong ellipsoid với các bán trục $2$, $\tfrac32$ và $1$. Đỉnh $(2, \tfrac32, 1)/\sqrt3$ của nó nằm trên ellipsoid, và thể tích của nó là $8/\sqrt3 \approx 4.619$.
:::

## Khoảng cách từ một điểm đến một đường cong

Tìm các điểm của parabol $y = x^2$ gần $\mathbf{p} = (0, 2)$ nhất, như vẽ trong @fig:lag-distance. Ta cực tiểu hóa bình phương khoảng cách $f(x, y) = x^2 + (y - 2)^2$, hàm có cùng các điểm cực tiểu với khoảng cách và có đạo hàm đơn giản hơn, với ràng buộc $g(x, y) = y - x^2 = 0$.

Parabol không bị chặn, nên bước 1 cần một lập luận. Gốc tọa độ nằm trên parabol, cách $\mathbf{p}$ một khoảng 2. Các điểm của parabol cách $\mathbf{p}$ không quá 2 lập thành một tập đóng và bị chặn $K$, khác rỗng. Vậy $f$ có giá trị nhỏ nhất trên $K$, và vì $f > 4$ bên ngoài $K$, đây là giá trị nhỏ nhất trên toàn parabol.

Gradient $\nabla g = (-2x, 1)$ không bao giờ bằng không. Các phương trình là
$$ 2x = -2\lambda x , \qquad 2(y - 2) = \lambda , \qquad y = x^2 . $$
Nếu $x = 0$, thì $y = 0$ và $\lambda = -4$. Nếu $x \ne 0$, thì $\lambda = -1$, nên $y = \tfrac32$ và $x = \pm \sqrt{3/2}$. Các giá trị là $f(0, 0) = 4$ và $f(\pm\sqrt{3/2}, \tfrac32) = \tfrac32 + \tfrac14 = \tfrac74$. Vậy các điểm gần nhất là $(\pm \sqrt{3/2}, \tfrac32)$, với khoảng cách $\sqrt7/2 \approx 1.323$.

Gốc tọa độ cũng là nghiệm của các phương trình, nhưng nó không phải là cực tiểu. Dọc theo parabol, $f(x, x^2) = x^4 - 3x^2 + 4$, hàm này có cực đại địa phương tại $x = 0$. Các phương trình Lagrange tìm ra mọi điểm tại đó $f$ dừng dọc theo đường cong, và chỉ việc so sánh các giá trị mới phân loại được chúng.

::: figure fig:lag-distance {fig=n2-distance-to-curve width=0.5}
Parabol $y = x^2$ và điểm $\mathbf{p} = (0, 2)$. Đường tròn bán kính $\sqrt7/2$ quanh $\mathbf{p}$ tiếp xúc với parabol tại hai điểm gần nhất, và các đoạn thẳng từ $\mathbf{p}$ đến chúng vuông góc với parabol. Gốc tọa độ cũng là nghiệm của các phương trình, nhưng gần đó parabol chạy bên trong đường tròn nét đứt bán kính 2: đó là một cực đại địa phương của khoảng cách.
:::

Hình vẽ cho thấy ý nghĩa hình học. Tại một điểm gần nhất $\mathbf{q}$, phương trình $\nabla f = \lambda \nabla g$ nói rằng $\mathbf{q} - \mathbf{p}$ vuông góc với đường cong. Điều này đúng với mọi đường cong trơn và mọi điểm $\mathbf{p}$ không nằm trên nó. Đó là lý do đường ngắn nhất từ một điểm đến một con đường gặp con đường đó theo một góc vuông.

## Bất đẳng thức giữa các trung bình

Trung bình cộng của các số dương $x_1, \dots, x_n$ là $(x_1 + \dots + x_n)/n$, và trung bình nhân của chúng là $(x_1 x_2 \cdots x_n)^{1/n}$.

::: proposition prop:lag-am-gm (Bất đẳng thức giữa các trung bình)
Với mọi số dương $x_1, \dots, x_n$,
$$ (x_1 x_2 \cdots x_n)^{1/n} \le \frac{x_1 + \dots + x_n}{n} , $$
và dấu bằng chỉ xảy ra khi $x_1 = x_2 = \dots = x_n$.
:::

::: proof
Cố định $s > 0$, và đặt $P(\mathbf{x}) = x_1 x_2 \cdots x_n$ trên tập $T$ các điểm có mọi $x_i \ge 0$ và $x_1 + \dots + x_n = s$. Tập $T$ đóng và bị chặn, nên $P$ có giá trị lớn nhất trên $T$. Giá trị này dương, vì $P(s/n, \dots, s/n) > 0$, nên nó đạt tại một điểm $\mathbf{a}$ có mọi $a_i > 0$, vì nếu không thì $P$ bằng 0 ở đó. Khi đó $\mathbf{a}$ là một cực đại địa phương của $P$ trên tập $x_1 + \dots + x_n = s$ trong tập mở $U = (0, \infty)^n$.

Ràng buộc $g(\mathbf{x}) = x_1 + \dots + x_n$ có $\nabla g = (1, \dots, 1) \ne \mathbf{0}$. Vì $\partial_i P(\mathbf{x}) = P(\mathbf{x})/x_i$ trên $U$, định lý Lagrange cho $P(\mathbf{a})/a_i = \lambda$ với mọi $i$. Vậy mọi $a_i$ đều bằng $P(\mathbf{a})/\lambda$, do đó bằng $s/n$, và $\mathbf{a}$ là điểm duy nhất của $T$ tại đó $P$ lớn nhất. Điều này cho $x_1 \cdots x_n \le (s/n)^n$ trên $T$, với dấu bằng chỉ tại $\mathbf{a}$. Lấy $s = x_1 + \dots + x_n$ và lấy căn bậc $n$.
:::

::: lean prop:lag-am-gm
:::

Chứng minh cho thấy khuôn mẫu của nhiều bất đẳng thức: để chứng minh $F \le G$, cố định $G$ và chứng tỏ bằng nhân tử rằng giá trị lớn nhất của $F$ không vượt quá $G$. @exr:lag-weighted-am-gm chứng minh một dạng có trọng số theo cách này.

## Trị riêng như các giá trị cực trị

Cho $A$ là một ma trận đối xứng thực cỡ $n \times n$ và $Q(\mathbf{x}) = \mathbf{x} \cdot A\mathbf{x} = \sum_{j,k} a_{jk} x_j x_k$ là dạng toàn phương của nó (@def:quadratic-form). Đại số tuyến tính đã chứng minh rằng $A$ có các trị riêng thực và một cơ sở trực chuẩn gồm các vectơ riêng (@thm:spectral-real), và rằng thương Rayleigh $Q(\mathbf{x})/\mathbf{x} \cdot \mathbf{x}$ nằm giữa trị riêng nhỏ nhất và trị riêng lớn nhất (@thm:rayleigh). Nhân tử cho điều thứ hai, và một phần của điều thứ nhất, từ giải tích.

::: proposition prop:rayleigh-quotient-extremum (Các giá trị cực trị của thương Rayleigh)
Cho $A$ là một ma trận đối xứng thực cỡ $n \times n$, và $Q(\mathbf{x}) = \mathbf{x} \cdot A\mathbf{x}$. Trên mặt cầu đơn vị $\lVert \mathbf{x} \rVert = 1$, dạng $Q$ có giá trị lớn nhất $\lambda_{\max}$ và giá trị nhỏ nhất $\lambda_{\min}$. Mỗi điểm tại đó một trong hai giá trị này đạt được là một vectơ riêng của $A$, với trị riêng $\lambda_{\max}$ hoặc $\lambda_{\min}$. Mọi trị riêng thực của $A$ đều nằm giữa $\lambda_{\min}$ và $\lambda_{\max}$.
:::

::: proof
Mặt cầu đơn vị đóng và bị chặn, và $Q$ liên tục, nên hai giá trị cực trị tồn tại. Lấy ràng buộc $g(\mathbf{x}) = \mathbf{x} \cdot \mathbf{x} = 1$, với $\nabla g = 2\mathbf{x}$, khác không trên mặt cầu. Các đạo hàm riêng của $Q$ là
$$ \partial_i Q(\mathbf{x}) = \sum_k a_{ik} x_k + \sum_j a_{ji} x_j = 2 (A\mathbf{x})_i , $$
vì $a_{ji} = a_{ij}$, nên $\nabla Q = 2A\mathbf{x}$. Tại một điểm $\mathbf{u}$ mà $Q$ đạt cực trị trên mặt cầu, định lý Lagrange cho $2A\mathbf{u} = 2\lambda \mathbf{u}$. Vậy $\mathbf{u}$ là một vectơ riêng, và trị riêng của nó là $\lambda = \lambda \, \mathbf{u} \cdot \mathbf{u} = \mathbf{u} \cdot A\mathbf{u} = Q(\mathbf{u})$, chính là giá trị cực trị. Nếu $\mu$ là một trị riêng thực với vectơ riêng đơn vị $\mathbf{w}$, thì $\mu = Q(\mathbf{w})$ nằm giữa $\lambda_{\min}$ và $\lambda_{\max}$.
:::

::: lean prop:rayleigh-quotient-extremum
:::

Vậy một ma trận đối xứng thực có một trị riêng thực và một vectơ riêng thực, và ta không cần đến số phức để thấy điều này. Vectơ riêng của trị riêng lớn nhất là hướng mà dạng toàn phương lớn nhất. @fig:lag-rayleigh minh họa điều này với
$$ A = \begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix} , \qquad Q(\cos t, \sin t) = \tfrac72 + \tfrac32 \cos 2t + 2 \sin 2t . $$
Biên độ của biểu thức cuối là $\sqrt{9/4 + 4} = \tfrac52$, nên $Q$ chạy giữa $\tfrac72 - \tfrac52 = 1$ và $\tfrac72 + \tfrac52 = 6$ trên đường tròn, và 1 và 6 là các trị riêng của $A$. @exr:lag-second-eigenvalue tìm các trị riêng khác bằng cách thêm ràng buộc.

::: figure fig:lag-rayleigh {fig=n2-rayleigh-sphere width=0.85}
(a) Đường tròn đơn vị và các đường mức $Q = 6$ và $Q = 1$ của $Q(\mathbf{x}) = \mathbf{x} \cdot A\mathbf{x}$. Chúng tiếp xúc với đường tròn tại các vectơ riêng $\pm \mathbf{v}_1 = \pm(2, 1)/\sqrt5$ và $\pm \mathbf{v}_2 = \pm(1, -2)/\sqrt5$. (b) Các giá trị của $Q$ dọc theo đường tròn, nằm giữa các trị riêng 1 và 6.
:::

::: check chk:lag-applications
1. Tìm giá trị lớn nhất của $xyz$ với $x, y, z \ge 0$ và $x + y + z = 6$.
2. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $2x^2 + 2xy + 2y^2$ trên đường tròn đơn vị, và các điểm tại đó chúng đạt được.
:::
