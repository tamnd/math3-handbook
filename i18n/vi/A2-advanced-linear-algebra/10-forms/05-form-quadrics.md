---
title: Mặt bậc hai và phép kiểm tra đạo hàm cấp hai
source: content/A2-advanced-linear-algebra/10-forms/05-form-quadrics.md
source_hash: "3fed2d3f"
translator: agent
reviewed_by: ""
---

## Đường cônic và mặt bậc hai

Một mặt bậc hai trong $\mathbb{R}^n$ là tập nghiệm của $x^{\mathsf T}Ax + 2b^{\mathsf T}x + c = 0$, với $A$ đối xứng và khác không. Nếu $Ax_0 = -b$ có nghiệm, phép tịnh tiến $x = x_0 + y$ loại bỏ phần tuyến tính và còn lại $y^{\mathsf T}Ay = k$ với $k = -c - b^{\mathsf T}x_0$. Một mặt bậc hai như vậy có tâm $x_0$. Một phép đổi tuyến tính của $y$ sau đó đưa dạng về $y_1^2 + \dots + y_p^2 - y_{p+1}^2 - \dots - y_{p+q}^2$. Vậy ký số $(p, q)$ và dấu của $k$ quyết định hình dạng, sai khác một ánh xạ tuyến tính.

| Ký số | $Q = 1$ | $Q = 0$ | $Q = -1$ |
| --- | --- | --- | --- |
| $(2, 0)$ | elip | một điểm | rỗng |
| $(1, 1)$ | hyperbol | hai đường thẳng cắt nhau | hyperbol |
| $(1, 0)$ | hai đường thẳng song song | một đường thẳng | rỗng |
| $(3, 0)$ | elipxoit | một điểm | rỗng |
| $(2, 1)$ | hyperboloid một tầng | mặt nón | hyperboloid hai tầng |

Ký số $(0, 2)$ cho cùng các hình dạng như $(2, 0)$ khi thay $k$ bằng $-k$, và điều tương tự đúng với $(1, 2)$ và $(2, 1)$. Khi $Ax_0 = -b$ không có nghiệm, $A$ suy biến và mặt bậc hai là một parabol hoặc một paraboloid (@exr:form-parabola). @fig:form-quadrics vẽ ba mặt có ký số $(2, 1)$.

::: figure fig:form-quadrics {fig=a2-form-quadrics width=0.95}
Các mặt bậc hai $x^2 + y^2 - z^2 = k$ có ký số $(2, 1)$. Bên trái: $k = 1$, hyperboloid một tầng. Ở giữa: $k = 0$, mặt nón của các vectơ đẳng hướng. Bên phải: $k = -1$, hyperboloid hai tầng. Mỗi mặt được vẽ bằng các đường tròn nằm ngang của nó (tô màu) và các đường cong của nó trong mặt phẳng $y = 0$ (màu đen).
:::

Mặt nón ở giữa ngăn cách hai mặt còn lại. Bên trong nó $Q < 0$, và bên ngoài nó $Q > 0$. Trong vật lý, với dạng $x^2 + y^2 - t^2$, đây là nón ánh sáng, và các vectơ bên trong nó là các vectơ kiểu thời gian.

## Phép kiểm tra đạo hàm cấp hai

Cho $f : \mathbb{R}^n \to \mathbb{R}$ có các đạo hàm riêng cấp hai liên tục, và cho $a$ là một điểm tới hạn, với $\nabla f(a) = 0$. Ma trận Hesse $H$ là ma trận đối xứng của các đạo hàm riêng $\partial^2f/\partial x_i\partial x_j$ tại $a$. Định lý Taylor cho
$$ f(a + h) = f(a) + \tfrac12h^{\mathsf T}Hh + r(h), \qquad r(h)/\lVert h \rVert^2 \to 0 \text{ khi } h \to 0 . $$ {#eq:form-taylor}
Vậy gần $a$, hàm số trông giống dạng toàn phương của nó, và ký số của $H$ quyết định loại của điểm đó.

- Nếu ký số là $(n, 0)$, thì $a$ là một cực tiểu địa phương ngặt.
- Nếu nó là $(0, n)$, thì $a$ là một cực đại địa phương ngặt.
- Nếu $n_+ > 0$ và $n_- > 0$, thì $a$ là một điểm yên ngựa: $f$ nhận các giá trị lớn hơn và nhỏ hơn $f(a)$ trong mọi lân cận của $a$.
- Nếu $H$ suy biến và các trường hợp kia không áp dụng được, phép kiểm tra không cho câu trả lời.

Với trường hợp thứ nhất, cho $\lambda > 0$ là trị riêng nhỏ nhất của $H$. Khi đó $h^{\mathsf T}Hh \ge \lambda\lVert h \rVert^2$, và $|r(h)| < \frac{\lambda}{4}\lVert h \rVert^2$ với $h \neq 0$ nhỏ, nên $f(a + h) > f(a)$. Với một điểm yên ngựa, lấy $u$ với $u^{\mathsf T}Hu > 0$ và $w$ với $w^{\mathsf T}Hw < 0$. Dọc theo các đường thẳng $a + tu$ và $a + tw$, hàm số tăng và giảm với $t \neq 0$ nhỏ. Trong trường hợp cuối, cả $x^4 + y^2$ và $-x^4 + y^2$ đều có ma trận Hesse $\operatorname{diag}(0, 2)$ tại gốc tọa độ, nhưng hàm thứ nhất có cực tiểu ở đó còn hàm thứ hai thì không.

::: example ex:form-double-well (Giếng kép)
Cho $f(x, y) = x^4 - 2x^2 + y^2$. Khi đó $\nabla f = (4x^3 - 4x, 2y)$, bằng không tại $(0, 0)$ và $(\pm1, 0)$, và $H = \operatorname{diag}(12x^2 - 4, 2)$. Tại $(\pm1, 0)$ ma trận Hesse là $\operatorname{diag}(8, 2)$, với ký số $(2, 0)$, nên cả hai điểm đều là cực tiểu với $f = -1$. Tại gốc tọa độ nó là $\operatorname{diag}(-4, 2)$, với ký số $(1, 1)$, một điểm yên ngựa. @fig:form-hessian vẽ các đường mức.
:::

::: figure fig:form-hessian {fig=a2-form-hessian width=0.8}
Các đường mức của $f(x, y) = x^4 - 2x^2 + y^2$ trong @ex:form-double-well. Các đường cong gần hai cực tiểu (các chấm tô màu) gần với các hình elip, là các đường mức của một dạng xác định dương. Gần điểm yên ngựa (chấm đen) chúng gần với các hyperbol của một dạng có ký số $(1, 1)$, và đường mức $f = 0$ tự cắt chính nó tại đó.
:::

Với $n$ biến, phép kiểm tra cần ký số của một ma trận $n \times n$, và @alg:form-inertia cho ký số đó với các phần tử trụ chính xác và không cần trị riêng. Các đạo hàm riêng hỗn hợp cho các phần tử ngoài đường chéo, và khi đó riêng dấu của các phần tử đường chéo không quyết định được gì (@exr:form-mixed-hessian).

::: check chk:form-quadrics
Gọi tên đường cônic $3x^2 + 2xy + 3y^2 = 1$ và mặt bậc hai $x^2 - y^2 - z^2 = 1$.
:::
