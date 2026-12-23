---
title: Bài tập
source: content/N2-multivariable-calculus/09-lagrange/exercises.md
source_hash: "ed19f425"
translator: agent
reviewed_by: ""
---

::: exercise exr:lag-practice {level=1}
Dùng phương pháp của @sec:lag-theorem để tìm giá trị lớn nhất và giá trị nhỏ nhất, và các điểm tại đó chúng đạt được.

1. $f(x, y) = x^2 y$ trên đường tròn $x^2 + y^2 = 3$.
2. $f(x, y, z) = x - 2y + 2z$ trên mặt cầu $x^2 + y^2 + z^2 = 9$.
3. $f(x, y) = x^2 + y^2$ trên đường cong $x^4 + y^4 = 1$. So sánh với @ex:lag-quartic.
:::

::: exercise exr:lag-ellipse-distance {level=1}
Đường cong $x^2 + xy + y^2 = 3$ là một elip. Tìm các điểm của nó gần gốc tọa độ nhất và xa gốc tọa độ nhất, và hai khoảng cách đó.
:::

::: exercise exr:lag-can {level=1}
Một cái lon kín là một hình trụ bán kính $r$ và chiều cao $h$, có nắp và đáy. Thể tích của nó là một số cố định $V$. Chứng minh rằng diện tích bề mặt của nó nhỏ nhất khi $h = 2r$, tức là khi chiều cao bằng đường kính. Trước hết hãy chứng minh rằng diện tích nhỏ nhất tồn tại.
:::

::: exercise exr:lag-two-constraints-practice {level=1}
Tìm các giá trị cực trị của $f(x, y, z) = x + 2y$ trên đường cong là giao của mặt phẳng $x + y + z = 1$ với mặt trụ $y^2 + z^2 = 4$.
:::

::: exercise exr:lag-weighted-am-gm {level=2}
Cho $w_1, \dots, w_n$ là các số dương với $w_1 + \dots + w_n = 1$. Chứng minh rằng với mọi số dương $x_1, \dots, x_n$,
$$ x_1^{w_1} x_2^{w_2} \cdots x_n^{w_n} \le w_1 x_1 + w_2 x_2 + \dots + w_n x_n , $$
và dấu bằng chỉ xảy ra khi mọi $x_i$ bằng nhau. Làm theo chứng minh của @prop:lag-am-gm. Trường hợp $w_i = 1/n$ chính là mệnh đề đó.
:::

::: exercise exr:lag-plane-distance {level=2}
Cho $\mathbf{a} \ne \mathbf{0}$ trong $\mathbb{R}^n$, $b$ là một số, và $\mathbf{p}$ là một điểm. Dùng một nhân tử để tìm điểm của siêu phẳng $\mathbf{a} \cdot \mathbf{x} = b$ gần $\mathbf{p}$ nhất, và chứng minh rằng khoảng cách là $|\mathbf{a} \cdot \mathbf{p} - b| / \lVert \mathbf{a} \rVert$. So sánh với @prop:rn-distance-hyperplane.
:::

::: exercise exr:lag-snell {level=2}
Ánh sáng đi từ điểm $A = (0, a)$ phía trên đường thẳng $y = 0$ đến điểm $B = (d, -b)$ phía dưới nó, với $a, b, d > 0$. Tốc độ của nó là $v_1$ phía trên đường thẳng và $v_2$ phía dưới, và nó đi theo đường mất ít thời gian nhất, thẳng ở mỗi phía. Gọi $\theta_1$ và $\theta_2$ là góc của hai đoạn thẳng với phương thẳng đứng.

1. Viết thời gian $T$ như một hàm của $\theta_1$ và $\theta_2$, và viết điều kiện đường đi kết thúc tại $B$ thành một ràng buộc trên $\theta_1$ và $\theta_2$.
2. Chứng minh bằng một nhân tử rằng tại thời gian nhỏ nhất $\sin\theta_1 / v_1 = \sin\theta_2 / v_2$. Đây là định luật khúc xạ Snell.
:::

::: exercise exr:lag-entropy {level=2}
Với $p_1, \dots, p_n > 0$ và $p_1 + \dots + p_n = 1$, entropy là $H(\mathbf{p}) = -\sum_{i} p_i \ln p_i$.

1. Chứng minh rằng điểm duy nhất tại đó $\nabla H = \lambda \nabla g$, với $g = p_1 + \dots + p_n$, là $p_1 = \dots = p_n = 1/n$, và tìm $H$ tại đó.
2. Mở rộng $H$ lên tập đóng gồm các điểm có mọi $p_i \ge 0$ bằng quy ước $0 \ln 0 = 0$, và chứng minh rằng nó liên tục trên tập đó. Chứng minh bằng quy nạp theo $n$ rằng giá trị lớn nhất của nó là $\ln n$. Ở bước quy nạp, chứng minh rằng giá trị lớn nhất không đạt tại một điểm có một $p_i = 0$ nào đó.
:::

::: exercise exr:lag-multiplier-rate {level=2}
Với mỗi bài toán, tìm giá trị lớn nhất $M(c)$ như một hàm của $c > 0$, tìm nhân tử $\lambda(c)$ tại điểm cực đại, và kiểm tra @prop:lag-multiplier-rate, tức là $M'(c) = \lambda(c)$.

1. $f(x, y) = x + y$ trên đường tròn $x^2 + y^2 = c$.
2. $f(x, y) = xy$ trên đường thẳng $x + y = c$, với $x, y > 0$.
:::

::: exercise exr:lag-disc-practice {level=2}
Tìm giá trị lớn nhất và giá trị nhỏ nhất của $f(x, y) = x^2 - y^2 + y$ trên hình tròn đơn vị đóng. Cho biết nhân tử tại mỗi điểm trên mép là nghiệm của các phương trình, và kiểm tra dấu của chúng theo @prop:lag-boundary-sign. Điểm tới hạn bên trong là loại điểm gì?
:::

::: exercise exr:lag-second-eigenvalue {level=3}
Cho $A$ là một ma trận đối xứng thực cỡ $n \times n$ và $Q(\mathbf{x}) = \mathbf{x} \cdot A\mathbf{x}$. Gọi $\mathbf{v}_1$ là một vectơ đơn vị tại đó $Q$ đạt giá trị lớn nhất $\lambda_1$ trên mặt cầu đơn vị, như trong @prop:rayleigh-quotient-extremum.

1. Chứng minh rằng $Q$ có giá trị lớn nhất $\lambda_2$ trên tập $\{\lVert \mathbf{x} \rVert = 1, \ \mathbf{x} \cdot \mathbf{v}_1 = 0\}$, và rằng hai ràng buộc có các gradient độc lập trên tập đó.
2. Gọi $\mathbf{u}$ là một điểm tại đó $\lambda_2$ đạt được. Chứng minh rằng $A\mathbf{u} = \lambda_2 \mathbf{u}$. Dùng $\mathbf{v}_1 \cdot A\mathbf{u} = A\mathbf{v}_1 \cdot \mathbf{u}$.
3. Tìm $\lambda_1$, $\mathbf{v}_1$, $\lambda_2$ và $\mathbf{u}$ với
$$ A = \begin{pmatrix} 4 & 1 & 0 \\ 1 & 4 & 0 \\ 0 & 0 & 2 \end{pmatrix} . $$
:::

::: exercise exr:lag-degenerate {level=3}
Cho $f(x, y) = x^2 + y^2$ và $g(x, y) = (x - 1)^3 - y^2$.

1. Chứng minh rằng giá trị nhỏ nhất của $f$ trên đường cong $g = 0$ là 1, tại điểm $(1, 0)$.
2. Chứng minh rằng hệ $\nabla f = \lambda \nabla g$, $g = 0$ hoàn toàn không có nghiệm.
3. Chứng minh rằng tại $(1, 0)$ có các số $\mu$ và $\lambda$, không đồng thời bằng 0, với $\mu \nabla f = \lambda \nabla g$. Chứng minh rằng quy tắc yếu hơn này đúng tại mỗi cực trị địa phương của $f$ trên $\{g = c\}$, với các hàm $C^1$ $f$ và $g$ trên một tập mở của $\mathbb{R}^n$, dù $\nabla g$ có bằng không tại đó hay không.
:::

::: exercise exr:lag-lean {level=3 lean=true}
Mathlib phát biểu quy tắc Lagrange ở dạng yếu của @exr:lag-degenerate. Với một ràng buộc, đó là `IsLocalExtrOn.exists_multipliers_of_hasStrictFDerivAt_1d`. Giả sử `f` có cực trị địa phương tại `a` trên tập `{x | g x = g a}`, và `f` và `g` có các đạo hàm `f'` và `g'` tại `a`. Khi đó có các số `μ` và `ν`, không đồng thời bằng 0, với `μ • g' + ν • f' = 0`. Ở đây `f'` và `g'` là các ánh xạ tuyến tính từ không gian `E` vào `ℝ`, không phải gradient, và `HasStrictFDerivAt` là một dạng mạnh của tính khả vi mà mọi hàm $C^1$ đều có. Hãy chứng minh trong Lean dạng của @thm:lagrange-one-constraint: nếu thêm `g' ≠ 0`, thì `f' = c • g'` với một số thực `c` nào đó.
:::

::: lean exr:lag-lean
:::

::: exercise exr:lag-second-order {level=3}
Cho $f$ và $g$ thuộc lớp $C^2$ trên một tập mở của $\mathbb{R}^n$, $\mathbf{a}$ là một điểm với $g(\mathbf{a}) = c$ và $\nabla f(\mathbf{a}) = \lambda \nabla g(\mathbf{a})$, và đặt $L = f - \lambda (g - c)$.

1. Cho $\boldsymbol{\gamma}$ là một đường cong $C^2$ nhận giá trị trong $\{g = c\}$, với $\boldsymbol{\gamma}(0) = \mathbf{a}$ và $\boldsymbol{\gamma}'(0) = \mathbf{v}$. Chứng minh rằng
$$ \frac{d^2}{dt^2} f(\boldsymbol{\gamma}(t)) \Big|_{t=0} = \mathbf{v} \cdot H_L(\mathbf{a}) \, \mathbf{v} , $$
trong đó $H_L$ là ma trận Hesse (@def:hessian) của $L$ như một hàm của $\mathbf{x}$, với $\lambda$ cố định. Hãy lấy đạo hàm hai lần cả đẳng thức $g(\boldsymbol{\gamma}(t)) = c$.
2. Suy ra rằng nếu $\mathbf{v} \cdot H_L(\mathbf{a}) \mathbf{v} < 0$, thì $f(\boldsymbol{\gamma}(t))$ có cực đại địa phương ngặt tại $t = 0$.
3. Kiểm tra phần 1 với $f = xy$ và $g = x^2 + y^2 = 2$ tại $(1, 1)$, với $\boldsymbol{\gamma}(t) = \big(\sqrt2 \cos(\pi/4 + t), \sqrt2 \sin(\pi/4 + t)\big)$.
:::

::: exercise exr:lag-isoperimetric-polygon {level=4 source=heath1921}
Zenodorus, một nhà hình học Hy Lạp thế kỷ thứ hai trước Công nguyên, đã chứng minh rằng trong các đa giác $n$ cạnh có chu vi cho trước, đa giác đều có diện tích lớn nhất. Tác phẩm của ông đã thất lạc, nhưng Theon xứ Alexandria và Pappus đã lưu giữ nội dung của nó. Bài tập này chứng minh hai trường hợp bằng nhân tử. Cho $n \ge 3$.

1. Một đa giác nội tiếp đường tròn đơn vị và chứa tâm có các góc ở tâm $\theta_1, \dots, \theta_n$ trong $[0, \pi]$ với $\theta_1 + \dots + \theta_n = 2\pi$, và diện tích của nó là $A = \tfrac12 \sum_i \sin\theta_i$. Chứng minh rằng $A$ có giá trị lớn nhất trên tập các góc này, rằng giá trị đó không đạt tại một điểm có một $\theta_i = 0$ hoặc $\theta_i = \pi$ nào đó, và rằng tại đó mọi $\theta_i$ bằng nhau. Vậy $n$-giác đều có diện tích lớn nhất, bằng $\tfrac{n}{2} \sin(2\pi/n)$.
2. Một đa giác có đường tròn nội tiếp bán kính $r$ có diện tích $A = r^2 \sum_i \tan\alpha_i$ và chu vi $p = 2r \sum_i \tan\alpha_i$. Ở đây $\alpha_i$ là một nửa góc ở tâm chắn cạnh thứ $i$, nên $0 < \alpha_i < \pi/2$ và $\alpha_1 + \dots + \alpha_n = \pi$. Chứng minh rằng $A = p^2 / (4 \sum_i \tan\alpha_i)$.
3. Chứng minh rằng $F(\boldsymbol{\alpha}) = \sum_i \tan\alpha_i$ có giá trị nhỏ nhất trên tập này, tại một điểm có mọi $\alpha_i > 0$, và rằng khi đó mọi $\alpha_i$ bằng nhau. Suy ra $A \le p^2 / (4n \tan(\pi/n))$, với dấu bằng chỉ xảy ra cho $n$-giác đều.
4. Chứng minh rằng $n \tan(\pi/n) > \pi$, nên mỗi đa giác như vậy có diện tích nhỏ hơn hình tròn có cùng chu vi, và rằng cận này dần tới diện tích $p^2/(4\pi)$ của hình tròn đó khi $n \to \infty$.
:::
