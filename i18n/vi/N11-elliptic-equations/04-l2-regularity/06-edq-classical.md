---
title: "Cuối cùng cũng có nghiệm cổ điển"
source: content/N11-elliptic-equations/04-l2-regularity/06-edq-classical.md
source_hash: "c1fdb9bc"
translator: agent
reviewed_by: ""
---

## Vòng tròn khép lại

N9 tìm một hàm thuộc lớp $C^2$ với $-\Delta u = f$ trong $U$ và $u = g$ trên $\partial U$. Với phần lớn các miền, N9 không thể nói có một hàm như vậy trơn tới biên hay không. Bây giờ ta có thể. Cho $C^\infty(\bar U)$ là tập các hàm trong $C^\infty(U)$ mà các đạo hàm mọi cấp của chúng thác triển liên tục lên $\bar U$.

::: corollary cor:edq-classical (Bài toán Dirichlet với dữ liệu trơn)
Cho $U$ bị chặn với biên thuộc lớp $C^\infty$. Cho các hệ số của $L$ thuộc $C^\infty(\bar U)$, và cho $u = 0$ là nghiệm yếu duy nhất của $Lu = 0$ trong $H_0^1(U)$. Với mọi $f, G \in C^\infty(\bar U)$ có đúng một $u \in C^\infty(\bar U)$ với
$$ Lu = f \ \text{ trong } U , \qquad u = G \ \text{ trên } \partial U . $$ {#eq:edq-classical}
Với $L = -\Delta$ và $f = 0$, đó là nghiệm Perron ứng với các giá trị biên $G$.
:::

::: proof
*Sự tồn tại.* Theo @prop:ewk-dirichlet-data có một nghiệm yếu $u \in H^1(U)$ của $Lu = f$ với $z = u - G \in H_0^1(U)$. Khi đó $z$ là một nghiệm yếu của $Lz = f - LG$, và vế phải thuộc $C^\infty(\bar U)$. Vậy $z \in C^\infty(\bar U)$ theo @cor:edq-smooth, và $z = 0$ trên $\partial U$ theo @thm:esb-trace-kernel. Do đó $u = z + G$ thỏa mãn @eq:edq-classical, vì với các hàm trơn, phương trình yếu chính là phương trình ban đầu.

*Tính duy nhất.* Hiệu của hai nghiệm thuộc $H_0^1(U)$ theo @prop:esb-zero-boundary, và nó là một nghiệm yếu của $Lz = 0$ theo @prop:ewk-classical. Vậy nó bằng $0$. Trong trường hợp $L = -\Delta$, $f = 0$, hàm $u$ điều hòa, liên tục trên $\bar U$ và bằng $G$ trên $\partial U$. Vậy nó là nghiệm Perron theo @thm:pgn-perron.
:::

Điều kiện về tính duy nhất đúng khi $b = 0$, $c \ge 0$ (@thm:ewk-existence). Chương 5 bỏ được điều kiện đối với $b$. Nếu dữ liệu chỉ có hữu hạn đạo hàm, thì $u$ cũng có hữu hạn đạo hàm. Với $\partial U$ thuộc lớp $C^{k+2}$, $f \in H^k(U)$ và $k > \frac n2$, nghiệm thuộc lớp $C^2$ tới biên, theo @thm:esm-embedding. Cách đếm này lãng phí. Chương 6 thu được $u \in C^{2,\gamma}(\bar U)$ từ $f \in C^{0,\gamma}(\bar U)$ và một biên thuộc lớp $C^{2,\gamma}$, với $0 < \gamma < 1$.

## Hàm Green của một miền trơn

N9 đã dẫn ra công thức @eq:pgn-green-solution,
$$ u(x) = \int_U G(x, y) f(y) \, dy - \int_{\partial U} g(y) \, \partial_\nu G(x, y) \, dS(y) , $$
với một giả thiết: nghiệm $u$ và hàm hiệu chỉnh $h_x$ trong hàm Green phải thuộc lớp $C^2$ ra tới bên ngoài biên. Với một miền trơn, ta có thể bỏ giả thiết này.

Hàm hiệu chỉnh $h_x$ là hàm điều hòa trong $U$ với các giá trị $\Phi(y - x)$ trên $\partial U$, trong đó $\Phi$ bây giờ là nghiệm cơ bản của N9 chứ không phải là ánh xạ của @sec:edq-boundary. Với $x \in U$ cố định, cho $\eta \in C_c^\infty(U)$ bằng $1$ ở gần $x$. Khi đó hàm $y \mapsto (1 - \eta(y)) \, \Phi(y - x)$ thuộc $C^\infty(\bar U)$ và có cùng các giá trị biên. Vậy $h_x \in C^\infty(\bar U)$ theo @cor:edq-classical, và điều tương tự đúng với $u$ nếu $f$ và $g$ trơn. Chứng minh trong N9 chỉ dùng đồng nhất thức Green thứ hai. Đồng nhất thức này đúng với các hàm thuộc lớp $C^2$ trên $\bar U$, theo @cor:esb-green. Vậy công thức đúng với mọi miền bị chặn có biên trơn và mọi dữ liệu trơn.

::: example ex:edq-square (Hình vuông không trơn)
Cho $U = (0, 1)^2$, và cho $u$ là nghiệm yếu của $-\Delta u = 1$ với $u = 0$ trên $\partial U$. Mọi dữ liệu đều trơn hết mức có thể, trừ biên. Giả sử $u$ thuộc lớp $C^2$ trên $\bar U$. Trên cạnh dưới $u(x_1, 0) = 0$, nên $\partial_{11} u = 0$ ở đó, và trên cạnh trái $\partial_{22} u = 0$ vì cùng lý do. Tại góc, cả hai đều bằng $0$, nên $-\Delta u = 0$ ở đó. Nhưng $-\Delta u = 1$ trong $U$. Vậy $u$ không thuộc lớp $C^2$ trên $\bar U$.

Ở bên trong $U$, hàm này trơn. Nó cũng trơn tới từng cạnh mở, vì các chứng minh của ta có tính địa phương. Mục tiếp theo chứng tỏ rằng $u \in H^2(U)$. Góc làm hỏng các cận cho $C^2$, nhưng không làm hỏng các cận cho $H^2$.
:::

::: check chk:edq-classical
1. Trong @ex:edq-square hãy thay $f = 1$ bằng $f = \sin \pi x_1 \sin \pi x_2$. Hàm $u$ có thuộc lớp $C^\infty$ trên $\bar U$ không?
2. Cho $U$ là đĩa đơn vị và $f = 1$, với giá trị biên bằng không. Hãy tìm $u$ và xác nhận hệ quả.
3. Vì sao giá trị biên $G$ được cho như một hàm trên $\bar U$ chứ không chỉ trên $\partial U$?
:::
