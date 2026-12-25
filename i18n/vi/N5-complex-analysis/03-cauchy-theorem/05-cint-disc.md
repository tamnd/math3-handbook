---
title: Định lý Cauchy trong một đĩa
source: content/N5-complex-analysis/03-cauchy-theorem/05-cint-disc.md
source_hash: "421ff4bb"
translator: agent
reviewed_by: ""
---

Định lý Goursat và cách xây dựng nguyên hàm trong @sec:cint-primitives khớp với nhau. Trên một tập [[star-shaped|hình sao]] đối với một điểm, các tích phân dọc các tam giác có một đỉnh tại điểm đó triệt tiêu, và do đó tồn tại một nguyên hàm. Điều này cho định lý Cauchy với đĩa, nửa mặt phẳng, tập lồi và các tập hình sao khác.

## Định lý

::: theorem thm:cint-cauchy-disc (Định lý Cauchy cho tập hình sao) {lean="none: thư viện này chỉ có định lý cho một đĩa, chưa có cho một tập hình sao"}
Cho $U$ là một tập mở có hình sao đối với một điểm $c$, chẳng hạn một đĩa hoặc một tập mở lồi. Cho $f$ chỉnh hình trên $U$, hoặc liên tục trên $U$ và chỉnh hình trên $U \setminus \{p\}$ với một điểm $p$. Khi đó $f$ có một nguyên hàm trên $U$, và
$$ \oint_\gamma f(z) \, dz = 0 $$ {#eq:cint-cauchy}
với mỗi đường cong đóng trơn từng khúc $\gamma$ trong $U$.
:::

::: proof
Cho $T \subseteq U$ là một tam giác có $c$ là một đỉnh. Theo @thm:cint-goursat, ở dạng nào trong hai dạng của nó cũng vậy, $\oint_{\partial T} f = 0$. Vậy @cor:cint-primitive-star cho nguyên hàm $F(z) = \int_{[c, z]} f(w) \, dw$. Khi đó @eq:cint-cauchy suy ra từ @thm:cint-primitive-integral.
:::

Đây là **định lý Cauchy** ở dạng đầu tiên. @fig:cint-star vẽ một tập hình sao và các đoạn thẳng từ tâm của nó xác định nguyên hàm. Một đĩa có hình sao đối với tâm của nó, và một tập lồi có hình sao đối với mỗi điểm của nó.

::: figure fig:cint-star {fig=n5-cint-star width=0.45}
Một tập có hình sao đối với điểm $c$ nhưng không lồi. Biên là đường cong $r = 1 + 0.35 \cos 5\theta$ quanh $c$, với $r$ nằm giữa $0.65$ và $1.35$. Mỗi đoạn thẳng từ $c$ tới một điểm của tập nằm trong tập, và nguyên hàm tại $z$ là tích phân dọc $[c, z]$.
:::

Mặt phẳng có vết cắt $\mathbb{C} \setminus (-\infty, 0]$ có hình sao đối với mỗi số thực dương. Đĩa thủng $0 < |z| < 1$ không có hình sao đối với điểm nào, vì đoạn thẳng từ $c$ tới $-c$ đi qua $0$. Hàm $1/z$ chứng tỏ rằng định lý không đúng ở đó.

::: example ex:cint-cauchy-examples (Những ứng dụng đầu tiên)
Hàm $1/z$ chỉnh hình trên đĩa $D(2, \frac32)$, đĩa này chứa đường tròn $C(2, 1)$. Vậy $\oint_{C(2, 1)} dz/z = 0$. Hàm $f(z) = \frac{\sin z}{z}$ với $z \ne 0$, với $f(0) = 1$, liên tục trên $\mathbb{C}$ và chỉnh hình trên $\mathbb{C} \setminus \{0\}$. Theo dạng thứ hai của định lý, tích phân của nó dọc mọi đường cong đóng cũng bằng $0$.
:::

## Một chứng minh bằng định lý Green

Chứng minh của chính Cauchy năm 1846 dùng định lý Green. Nó cần đạo hàm liên tục, điều mà chứng minh của Goursat không cần. Đổi lại nó dùng được cho mọi miền mà định lý Green áp dụng được, có hình sao hay không. Với các [[wirtinger-derivatives|đạo hàm Wirtinger]], ở đây là $\frac{\partial f}{\partial \bar z} = \frac12 \big( \frac{\partial f}{\partial x} + i \frac{\partial f}{\partial y} \big)$ của @def:hol-wirtinger, nó được phát biểu như sau.

::: proposition prop:cint-green (Định lý Cauchy bằng định lý Green) {lean="none: thư viện này chỉ có công thức cho hình chữ nhật, chưa có cho miền có biên trơn từng khúc"}
Cho $D$ là một miền bị chặn mà biên $\partial D$ gồm hữu hạn đường cong đóng trơn từng khúc, định hướng như trong @thm:green-general. Cho $f$ có các đạo hàm riêng liên tục trên một tập mở chứa $D$ và $\partial D$. Khi đó
$$ \oint_{\partial D} f(z) \, dz = 2i \iint_D \frac{\partial f}{\partial \bar z} \, dA . $$ {#eq:cint-green}
Nếu $f$ chỉnh hình, tích phân bằng $0$.
:::

::: proof
Viết $f = u + iv$. Theo @eq:cint-real-parts và định lý Green,
$$ \oint_{\partial D} f \, dz = \iint_D \big( -v_x - u_y \big) \, dA + i \iint_D \big( u_x - v_y \big) \, dA . $$
Hàm dưới dấu tích phân ở vế phải là $i(u_x - v_y) - (v_x + u_y) = i \big( (u_x + i v_x) + i (u_y + i v_y) \big) = i (f_x + i f_y)$. Đó là $2i \, \partial f / \partial \bar z$. Với $f$ chỉnh hình, các phương trình Cauchy-Riemann $u_x = v_y$ và $u_y = -v_x$ đúng (@thm:hol-cauchy-riemann), nên $\partial f / \partial \bar z = 0$.
:::

Với $f(z) = \bar z$ ta có $\partial f / \partial \bar z = 1$, và @eq:cint-green cho $\oint_{\partial D} \bar z \, dz = 2i \operatorname{area}(D)$. Với đĩa đơn vị đây là giá trị $2\pi i$ của @ex:cint-path-dependence.

Chương 4 chứng minh rằng mọi hàm chỉnh hình đều có đạo hàm liên tục, nên rốt cuộc giả thiết của @prop:cint-green không tốn gì. Nhưng chứng minh đó dựa trên @thm:cint-cauchy-disc, và do đó dựa trên định lý Goursat.

::: check chk:cint-disc
1. Tập $\{ z : |z| < 2 \} \setminus [1, 2)$ có hình sao không? Đối với những điểm nào?
2. Tính $\oint_{C(0, 3)} (z^4 + e^z) \, dz$ và $\oint_{C(3, 1)} \frac{dz}{z^2 + 1}$.
3. Dùng @eq:cint-green để tính $\oint_{C(0, 1)} z \bar z^2 \, dz$.
:::
