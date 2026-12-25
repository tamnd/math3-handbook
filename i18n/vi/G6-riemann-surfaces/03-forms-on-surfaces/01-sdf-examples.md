---
title: "Bốn vi phân"
source: content/G6-riemann-surfaces/03-forms-on-surfaces/01-sdf-examples.md
source_hash: "ece699d3"
translator: agent
reviewed_by: ""
---

Tích phân $\int f(z) \, dz$ dọc một đường đi thay đổi khi ta đổi biến. Nếu $z = T(w)$ thì $f(z) \, dz = f(T(w)) \, T'(w) \, dw$. Vì vậy thứ cần lấy tích phân trên một mặt không phải là một hàm, mà là một biểu thức $f(z) \, dz$ trong mỗi bản đồ, với quy tắc đổi biến này giữa các bản đồ. Mục này tính bốn đối tượng như vậy trước khi đưa ra định nghĩa tổng quát.

## Quy tắc

Trong mục này, một vi phân trên một mặt Riemann $X$ là một quy tắc cho trong mỗi bản đồ $z$ của một tập bản đồ một biểu thức $f(z) \, dz$ với $f$ phân hình. Các biểu thức phải khớp nhau trên phần giao của hai bản đồ $z$ và $w$, trong đó
$$ f(z) \, dz = g(w) \, dw \quad \text{nghĩa là} \quad g(w) = f(z(w)) \, \frac{dz}{dw} . $$ {#eq:sdf-substitution}
Mục 3.3 làm điều này chính xác bằng các dạng của G4. Thừa số $dz/dw$ chỉnh hình và không có không điểm, vì các ánh xạ chuyển có đạo hàm khác không. Vậy $f$ và $g$ có cùng cấp tại mỗi điểm, và ta có thể nói đến các không điểm và các cực điểm của một vi phân.

## Xuyến và mặt cầu

Cho $\Lambda \subset \mathbb{C}$ là một dàn. Các bản đồ của $\mathbb{C}/\Lambda$ là các nghịch đảo địa phương của ánh xạ thương, và hai bản đồ như vậy sai khác nhau một hằng số $\lambda \in \Lambda$ trên mỗi thành phần liên thông của phần giao (@ex:rsurf-torus). Vì $d(z + \lambda) = dz$, biểu thức $dz$ là như nhau trong mọi bản đồ này.

::: proposition prop:sdf-torus-dz (Vi phân $dz$ trên xuyến) {lean="none: thư viện này chỉ có dàn, chưa có hình xuyến như một đa tạp phức"}
Vi phân $dz$ trên $\mathbb{C}$ cảm sinh một vi phân trên $\mathbb{C}/\Lambda$ không có không điểm và không có cực điểm. Mỗi vi phân trên $\mathbb{C}/\Lambda$ không có cực điểm đều có dạng $c \, dz$ với một hằng số $c \in \mathbb{C}$.
:::

::: proof
Khẳng định thứ nhất là nhận xét ở trên. Cho $\omega$ là một vi phân không có cực điểm. Trong các bản đồ của xuyến ta có $\omega = f \, dz$, và @eq:sdf-substitution với $dz/dw = 1$ nói rằng các hàm $f$ khớp nhau trên các phần giao. Vậy $f$ là một hàm chỉnh hình trên $\mathbb{C}/\Lambda$, và nó là hằng số theo @thm:rsurf-compact-constant.
:::

Trên mặt cầu, cùng biểu thức đó lại có cách hành xử khác.

::: proposition prop:sdf-sphere-dz (Vi phân $dz$ trên mặt cầu)
Vi phân $dz$ trên $\mathbb{C}$ mở rộng thành một vi phân trên $\mathbb{P}^1$. Trong bản đồ $w = 1/z$ tại $\infty$, nó là
$$ dz = - \frac{dw}{w^2} , $$ {#eq:sdf-sphere-dz}
nên nó không có không điểm, và cực điểm duy nhất của nó là một cực điểm kép tại $\infty$ (@fig:sdf-sphere-pole). Vi phân duy nhất trên $\mathbb{P}^1$ không có cực điểm là $0$.
:::

::: proof
Từ $z = 1/w$ ta được $dz/dw = -1/w^2$, đó là @eq:sdf-sphere-dz. Giả sử $f(z) \, dz$ không có cực điểm trên $\mathbb{P}^1$. Khi đó $f$ là hàm nguyên, và $-f(1/w)/w^2$ chỉnh hình gần $w = 0$. Vậy $|f(1/w)| \le C |w|^2$ gần $0$, tức là $|f(z)| \le C/|z|^2$ khi $|z|$ lớn. Theo định lý Liouville (@thm:cif-liouville), $f$ là hằng số, và hằng số đó bằng $0$.
:::

::: lean prop:sdf-sphere-dz
:::

::: figure fig:sdf-sphere-pole {fig=g6-sdf-sphere-pole width=0.85}
Vi phân $dz$ gần $\infty$. Tại mỗi điểm, mũi tên là hướng $v$ mà theo đó $dz$ nhận giá trị thực dương. (a) Trong bản đồ $z$, mọi mũi tên song song. (b) Trong bản đồ $w = 1/z$, mũi tên tại $w = r e^{i\theta}$ có góc $2\theta + \pi$, nên nó quay hai vòng dọc theo một đường tròn quanh $w = 0$.
:::

## Hai vi phân trên y² = x⁵ − 1

Cho $X$ là mặt compact $y^2 = x^5 - 1$ của Mục 1.7, với một điểm $\infty$ nằm trên $x = \infty$. Trên $X$ các hàm $x$ và $y$ là phân hình, và $2 y \, dy = 5 x^4 \, dx$.

::: example ex:sdf-genus-two ($dx/y$ và $x \, dx/y$)
Tại một điểm có $y \neq 0$, hàm $x$ là một bản đồ, nên $dx/y$ không có cực điểm và không có không điểm ở đó. Tại một nghiệm $a$ của $x^5 - 1$, hàm $y$ là một bản đồ gần $(a, 0)$ theo @eq:rsurf-branch-chart, và $dx/y = 2 \, dy/(5 x^4)$. Ở đây $x$ gần $a \neq 0$, nên một lần nữa không có cực điểm và không có không điểm. Mẫu số $y$ của $dx/y$ triệt tiêu tại $(a, 0)$, nhưng $dx$ cũng triệt tiêu tại đó.

Tại $\infty$ ta dùng bản đồ $v$ của @eq:rsurf-second-chart, với $x = 1/u$, $y = v/u^3$ và $v^2 = u - u^6$. Khi đó $dx = -du/u^2$ và $2 v \, dv = (1 - 6 u^5) \, du$, nên
$$ \frac{dx}{y} = - \frac{u \, du}{v} = - \frac{2 u \, dv}{1 - 6 u^5} , \qquad \frac{x \, dx}{y} = - \frac{du}{v} = - \frac{2 \, dv}{1 - 6 u^5} . $$ {#eq:sdf-genus-two-infinity}
Vì $u = v^2 + \cdots$, vi phân thứ nhất có một không điểm kép tại $\infty$, còn vi phân thứ hai không có không điểm cũng không có cực điểm ở đó. Vậy không vi phân nào trong hai vi phân này có cực điểm trên $X$. Không điểm duy nhất của $dx/y$ là không điểm kép tại $\infty$. Các không điểm của $x \, dx/y$ nằm tại $x = 0$, đó là hai điểm $(0, i)$ và $(0, -i)$, cả hai đều là không điểm đơn (@fig:sdf-zeros-poles).
:::

::: figure fig:sdf-zeros-poles {fig=g6-sdf-zeros-poles width=0.9}
Mặt $y^2 = x^5 - 1$ trên mặt cầu $x$, vẽ phẳng, với $\infty$ ở bên phải. Các dấu chéo là năm nghiệm của $x^5 - 1$, nơi hai lá gặp nhau. (a) Vi phân $dx/y$ có một không điểm kép, tại điểm duy nhất nằm trên $\infty$. (b) Vi phân $x \, dx/y$ có hai không điểm đơn, là các điểm $(0, \pm i)$ nằm trên $x = 0$. Cả hai đều không có cực điểm.
:::

Nếu $c_0 \, dx/y + c_1 x \, dx/y = 0$ thì $c_0 + c_1 x = 0$ tại vô hạn điểm, nên $c_0 = c_1 = 0$. Như vậy ta đã tìm được $0$, $1$ và $2$ vi phân độc lập không có cực điểm trên các mặt có giống $0$, $1$ và $2$.

::: check chk:sdf-examples
1. Viết $z \, dz$ và $dz/z$ trên $\mathbb{P}^1$ trong bản đồ $w = 1/z$, và tìm các không điểm và cực điểm của chúng.
2. Tìm các không điểm và cực điểm của $x^2 \, dx/y$ trên $y^2 = x^5 - 1$.
3. Cho $\Lambda' = 2 \Lambda$. Ánh xạ $F \colon \mathbb{C}/\Lambda \to \mathbb{C}/\Lambda'$, $[z] \mapsto [2z]$, là song chỉnh hình. Phép đổi biến $z' = 2z$ biến $dz'$ thành vi phân nào trên $\mathbb{C}/\Lambda$?
:::
