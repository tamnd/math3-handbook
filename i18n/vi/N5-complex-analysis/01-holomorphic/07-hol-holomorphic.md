---
title: Hàm chỉnh hình
source: content/N5-complex-analysis/01-holomorphic/07-hol-holomorphic.md
source_hash: "9cb3dbd2"
translator: agent
reviewed_by: ""
---

Một đạo hàm phức tại một điểm nói lên rất ít: $|z|^2$ có đạo hàm phức tại $0$ và không ở đâu khác. Các hàm mà giải tích phức nghiên cứu có đạo hàm phức tại mọi điểm của một tập mở. Chúng là đối tượng chính của cuốn sách này.

::: definition def:hol-holomorphic (Hàm chỉnh hình)
Cho $U \subseteq \mathbb{C}$ mở. Một hàm $f \colon U \to \mathbb{C}$ là một **hàm chỉnh hình** trên $U$ khi nó khả vi phức tại mọi điểm của $U$. Ta viết $H(U)$ cho tập các hàm chỉnh hình trên $U$. Một hàm chỉnh hình tại một điểm $a$ khi nó chỉnh hình trên một đĩa $D(a, r)$ nào đó.
:::

::: lean def:hol-holomorphic
:::

::: definition def:hol-entire (Hàm nguyên)
Một **hàm nguyên** là một hàm chỉnh hình trên toàn bộ $\mathbb{C}$.
:::

::: lean def:hol-entire
:::

Các đa thức là hàm nguyên, và một hàm hữu tỉ $p/q$ chỉnh hình trên tập mở nơi $q \neq 0$. Hàm của @ex:hol-exponential-cr là hàm nguyên. Theo @prop:hol-rules, tổng, tích và hợp của các hàm chỉnh hình là chỉnh hình, và thương cũng vậy ở những nơi mẫu số không có không điểm. Vậy $H(U)$ là một vành, và là một không gian vectơ trên $\mathbb{C}$. Theo @sec:hol-complex-derivative, các hàm $\bar z$, $\operatorname{Re} z$ và $|z|$ không chỉnh hình trên bất kỳ tập mở nào.

## Hàm hằng

Một hàm thực có đạo hàm bằng $0$ trên một khoảng là hàm hằng theo định lý giá trị trung bình. Trong mặt phẳng, khoảng trở thành một miền, và chứng minh đi theo các đường của @prop:hol-region-polygonal.

::: theorem thm:hol-zero-derivative (Đạo hàm bằng không trên một miền)
Cho $U$ là một miền và $f \in H(U)$ với $f' = 0$ trên $U$. Khi đó $f$ là hàm hằng.
:::

::: proof
Viết $f = u + iv$. Theo @thm:hol-cauchy-riemann, $u_x + i v_x = f' = 0$ và $v_y - i u_y = f' = 0$, nên cả bốn đạo hàm riêng của $u$ và $v$ triệt tiêu trên $U$. Cho $[p, q]$ là một đoạn trong $U$ song song với trục thực. Trên đoạn đó $u$ là một hàm của $x$ có đạo hàm $u_x = 0$, nên theo định lý giá trị trung bình của N1 ta có $u(p) = u(q)$, và điều tương tự đúng với $v$. Với các đoạn song song với trục ảo, ta dùng $u_y = v_y = 0$. Theo @prop:hol-region-polygonal, hai điểm bất kỳ của $U$ được nối bởi một đường gồm các đoạn như vậy, nên $f$ nhận cùng một giá trị tại hai điểm đó.
:::

::: lean thm:hol-zero-derivative
:::

Miền là quan trọng: hàm của @ex:hol-not-region có $f' = 0$ nhưng không phải hàm hằng. @thm:hol-zero-derivative có một loạt hệ quả, vì nhiều điều kiện trên một hàm chỉnh hình buộc đạo hàm của nó triệt tiêu.

::: proposition prop:hol-modulus-constant (Môđun hoặc phần thực không đổi)
Cho $U$ là một miền và $f \in H(U)$. Nếu $\operatorname{Re} f$ không đổi, hoặc $\operatorname{Im} f$ không đổi, hoặc $|f|$ không đổi trên $U$, thì $f$ là hàm hằng.
:::

::: proof
Viết $f = u + iv$. Nếu $u$ không đổi thì $u_x = u_y = 0$, nên theo @eq:hol-cauchy-riemann ta có $v_y = 0$ và $v_x = 0$, và $f' = u_x + i v_x = 0$. Áp dụng @thm:hol-zero-derivative. Trường hợp của $v$ cũng vậy.

Cho $|f|^2 = u^2 + v^2 = c$ trên $U$. Nếu $c = 0$ thì $f = 0$. Nếu không, lấy đạo hàm theo $x$ và $y$ và dùng @eq:hol-cauchy-riemann để thay $v_x$ bởi $-u_y$ và $v_y$ bởi $u_x$:
$$ u u_x - v u_y = 0, \qquad v u_x + u u_y = 0 . $$
Đây là một hệ tuyến tính theo $(u_x, u_y)$ với định thức $u^2 + v^2 = c \neq 0$. Vậy $u_x = u_y = 0$ trên $U$, và $u$ không đổi theo @thm:hol-zero-derivative, áp dụng như trong trường hợp thứ nhất.
:::

::: lean prop:hol-modulus-constant
:::

Vậy một hàm chỉnh hình trên một miền có giá trị nằm trên một đường tròn là hàm hằng, và @exr:hol-line-constant chứng tỏ điều tương tự cho giá trị nằm trên một đường thẳng. Một hàm chỉnh hình nhận giá trị thực trên một miền là hàm hằng. Các hàm chỉnh hình cứng nhắc theo một cách mà các hàm khả vi thực không có.

## Phần thực và phần ảo điều hòa

Cho $f = u + iv$ chỉnh hình trên $U$, và tạm giả sử $u$ và $v$ có các đạo hàm riêng cấp hai liên tục. Lấy đạo hàm phương trình thứ nhất của @eq:hol-cauchy-riemann theo $x$ và phương trình thứ hai theo $y$:
$$ u_{xx} = v_{yx}, \qquad u_{yy} = -v_{xy} . $$
Theo định lý Schwarz (@thm:schwarz), các đạo hàm riêng hỗn hợp của $v$ bằng nhau, nên $u_{xx} + u_{yy} = 0$. Cùng lập luận đó đúng cho $v$.

::: corollary cor:hol-harmonic-parts (Phần thực và phần ảo là điều hòa)
Cho $f = u + iv \in H(U)$, và giả sử $u$ và $v$ có các đạo hàm riêng cấp hai liên tục. Khi đó $u$ và $v$ điều hòa trên $U$: mỗi hàm là một [[harmonic-function|hàm điều hòa]] theo nghĩa của N2 (@def:harmonic), với $\Delta u = \Delta v = 0$.
:::

::: lean cor:hol-harmonic-parts
:::

Chương 4 chứng tỏ rằng giả thiết về các đạo hàm cấp hai đúng cho mọi hàm chỉnh hình: một hàm chỉnh hình có đạo hàm mọi cấp. Khi đó phần thực của mỗi hàm chỉnh hình là điều hòa. Chương 8 đi theo chiều ngược lại và, với một hàm điều hòa $u$ trên một đĩa, tìm một hàm điều hòa $v$ sao cho $u + iv$ chỉnh hình.

::: example ex:hol-find-conjugate (Một hàm chỉnh hình có phần thực cho trước)
Cho $u = x^2 - y^2 + x$, một hàm điều hòa. Ta tìm $v$ với $v_y = u_x = 2x + 1$ và $v_x = -u_y = 2y$. Phương trình thứ nhất cho $v = 2xy + y + g(x)$, và phương trình thứ hai khi đó cho $2y + g'(x) = 2y$, nên $g$ là một hằng số $C$. Khi đó $u + iv = z^2 + z + iC$.
:::

::: check chk:hol-holomorphic
1. Hàm $f(z) = 1/(z^2 + 1)$ chỉnh hình trên tập mở nào?
2. Cho $f$ chỉnh hình trên một miền và $f^2$ không đổi. Chứng tỏ rằng $f$ là hàm hằng.
3. Hàm $u = x^2 + y^2$ có phải là phần thực của một hàm chỉnh hình không?
:::
