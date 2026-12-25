---
title: "Bao hình"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/03-phj-envelopes.md
source_hash: "88944615"
translator: agent
reviewed_by: ""
---

Với một phương trình tuyến tính, ta cộng các nghiệm đã biết để dựng nghiệm mới. Với một phương trình phi tuyến, tổng không dùng được, nhưng có một cách khác. Phương trình @eq:phj-general chỉ chứa giá trị và độ dốc của $u$ tại một điểm. Hãy lấy một họ nghiệm. Một hàm mà tại mỗi điểm có cùng giá trị và cùng độ dốc với một thành viên nào đó của họ cũng là một nghiệm.

::: proposition prop:phj-envelope (Bao hình của nghiệm là một nghiệm) {lean="none: needs the chain rule with the condition on the derivative in the parameter, a computation not done here"}
Cho $N \subseteq \mathbb{R}^n$ và $A \subseteq \mathbb{R}^m$ là các tập mở, và cho $u(x; a)$ thuộc lớp $C^1$ trên $N \times A$. Với mỗi $a \in A$, giả sử $u(\cdot; a)$ giải $F(\nabla u, u, x) = 0$ trên $N$. Cho $\phi \colon N \to A$ thuộc lớp $C^1$ với
$$ \frac{\partial u}{\partial a_k}(x; \phi(x)) = 0 \qquad (x \in N, \; 1 \le k \le m) . $$ {#eq:phj-envelope}
Khi đó $v(x) = u(x; \phi(x))$ là một nghiệm $C^1$ của cùng phương trình. Tại mỗi điểm $x$, hàm $v$ có cùng giá trị và cùng gradient với $u(\cdot; a)$, trong đó $a = \phi(x)$.
:::

::: proof
Theo quy tắc dây chuyền, $v_{x_i}(x) = u_{x_i}(x; \phi(x)) + \sum_k u_{a_k}(x; \phi(x)) \, (\phi_k)_{x_i}(x)$, và tổng bằng $0$. Vậy $\nabla v(x) = \nabla u(x; a)$ với $a = \phi(x)$, và $F(\nabla v, v, x) = F(\nabla u(x; a), u(x; a), x) = 0$.
:::

Hàm $v$ là một **bao hình của nghiệm**. Nếu $u(\cdot; \cdot)$ thuộc lớp $C^2$ và ma trận các đạo hàm cấp hai theo $a$ khả nghịch tại một điểm nơi @eq:phj-envelope đúng, thì định lý hàm ẩn cho $\phi$ ở gần điểm đó.

Ở nơi một họ trơn đạt cực đại hoặc cực tiểu theo $a$ tại một điểm bên trong $A$, đạo hàm của nó theo $a$ bằng $0$. Chẳng hạn, các mặt sóng phẳng $x_1 \cos \theta + x_2 \sin \theta$ giải $|\nabla u| = 1$, và cực đại $|x|$ của chúng theo $\theta$ cũng vậy khi $x \ne 0$. Vậy cực tiểu trên một họ nghiệm thường là một nghiệm. Công thức của @sec:phj-hopf-lax là một cực tiểu như thế.

## Phương trình Clairaut

Phương trình
$$ u = xu' + f(u') $$ {#eq:phj-clairaut}
cho một hàm một biến, với $f$ thuộc lớp $C^1$, là phương trình Clairaut. Với mỗi số $a$, đường thẳng $u = ax + f(a)$ là một nghiệm, như ta thấy ngay khi đặt $u' = a$. Điều kiện @eq:phj-envelope là $x + f'(a) = 0$.

::: example ex:phj-clairaut (Các tiếp tuyến của một parabol)
Cho $f(a) = -\frac{a^2}{4}$. Các đường thẳng là $u = ax - \frac{a^2}{4}$, và điều kiện cho $a = 2x$. Bao hình là $u = 2x^2 - x^2 = x^2$. Các đường thẳng là các tiếp tuyến của parabol này, như @fig:phj-envelope cho thấy. Phương trình $u = xu' - \frac14 u'^2$ chính là $(u' - 2x)^2 = 4(x^2 - u)$. Vậy gần một điểm nằm dưới parabol có đúng hai nghiệm đi qua nó, đó là hai tiếp tuyến. Phía trên parabol không có nghiệm nào.
:::

::: figure fig:phj-envelope {fig=n9-phj-envelope width=0.7}
Các đường thẳng $u = ax - \frac{a^2}{4}$ với $a = -3, -\frac52, \dots, 3$, tất cả đều là nghiệm của $u = xu' - \frac14 u'^2$, và bao hình $u = x^2$ của chúng. Mỗi đường thẳng có cùng giá trị và cùng hệ số góc với bao hình tại điểm $x = \frac a2$.
:::

Một nghiệm cũng có thể đi theo parabol một đoạn rồi rời nó theo một tiếp tuyến. Hàm này thuộc lớp $C^1$, và nó thỏa mãn phương trình ở mọi nơi. Vậy giá trị tại một điểm của parabol không xác định một nghiệm $C^1$. Ở đó ta không thể giải @eq:phj-clairaut theo $u'$, vì $F_p = x + f'(p)$ bằng $0$ đúng trên bao hình.

Ngoài các đường thẳng và các bao hình, không có nghiệm $C^2$ nào khác. Đạo hàm của @eq:phj-clairaut là $(x + f'(u'))u'' = 0$. Ở nơi thừa số thứ nhất khác $0$, $u'$ là hằng và $u$ là một đường thẳng.

Với nhiều biến hơn, họ mặt phẳng $u(x; a) = a \cdot x + f(a)$ giải $u = x \cdot \nabla u + f(\nabla u)$, và các bao hình của họ này cho những nghiệm cong (@exr:phj-clairaut-plane).

::: check chk:phj-envelopes
1. Hãy tìm bao hình của các đường thẳng $u = ax + \frac1a$, $a > 0$, khi $x > 0$. Nó giải phương trình nào?
2. Các hàm $u(x, t; a) = ax - \frac{a^2}{2}t$ giải $u_t + \frac12 (u_x)^2 = 0$. Hãy tìm bao hình của chúng khi $t > 0$.
:::
