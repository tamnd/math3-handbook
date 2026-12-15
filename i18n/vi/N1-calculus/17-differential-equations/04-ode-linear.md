---
title: Phương trình tuyến tính cấp một
source: content/N1-calculus/17-differential-equations/04-ode-linear.md
source_hash: "8f4f85b8"
translator: agent
reviewed_by: ""
---

Một phương trình có dạng
$$ y' + p(x)\, y = q(x) , $$ {#eq:ode-linear}
với các hàm $p$ và $q$ trên một khoảng $I$, là một **phương trình vi phân tuyến tính** cấp một. Nó tuyến tính vì $y$ và $y'$ chỉ xuất hiện với lũy thừa bậc một và không nhân với nhau. Nếu $q = 0$, phương trình là thuần nhất. Các phương trình $y' = ky$ và $y' = y - x$ là tuyến tính; $y' = y^2$ thì không.

Chứng minh của @thm:exp-ode-unique nhân $y' - ky$ với $e^{-kx}$ và tìm ra một đạo hàm. Cách làm đó cũng dùng được ở đây. Cho $P$ là một nguyên hàm của $p$. Theo quy tắc tích và quy tắc dây chuyền,
$$ \big( e^{P(x)} y \big)' = e^{P(x)} \big( y' + p(x) y \big) . $$
Vậy sau khi nhân với $e^{P(x)}$, vế trái của @eq:ode-linear là đạo hàm của $e^{P} y$. Thừa số $e^{P(x)}$ là một **thừa số tích phân**.

::: theorem thm:linear-first-order (Phương trình tuyến tính cấp một)
Cho $p$ và $q$ liên tục trên một khoảng $I$, cho $x_0 \in I$ và $y_0 \in \mathbb{R}$, và đặt $P(x) = \int_{x_0}^x p(t)\,dt$. Bài toán $y' + p(x)y = q(x)$, $y(x_0) = y_0$ có đúng một nghiệm trên $I$, cụ thể là
$$ y(x) = e^{-P(x)} \left( y_0 + \int_{x_0}^x e^{P(t)} q(t)\,dt \right) . $$ {#eq:ode-linear-solution}
:::

::: proof
Theo @thm:ftc-first, $P$ khả vi với $P' = p$, và hàm $Q(x) = \int_{x_0}^x e^{P(t)} q(t)\,dt$ khả vi với $Q' = e^{P} q$, vì $e^{P} q$ liên tục. Vậy $y = e^{-P}(y_0 + Q)$ khả vi, và
$$ y' = -p\, e^{-P} (y_0 + Q) + e^{-P} e^{P} q = -p\,y + q . $$
Ngoài ra $y(x_0) = e^0 (y_0 + 0) = y_0$. Bây giờ cho $z$ là một nghiệm bất kỳ trên $I$. Khi đó $(e^{P} z)' = e^{P}(z' + pz) = e^{P} q = Q'$, nên $e^{P} z - Q$ là hằng số trên $I$ theo @prop:zero-derivative-constant. Tại $x_0$ giá trị của nó là $y_0$. Vậy $e^{P} z = y_0 + Q$, và $z = y$.
:::

::: lean thm:linear-first-order
:::

Khác với nghiệm của $y' = y^2$ trong @ex:ode-separable-blowup, nghiệm của một phương trình tuyến tính tồn tại trên toàn bộ khoảng mà trên đó $p$ và $q$ liên tục. Công thức @eq:ode-linear-solution cũng cho thấy cấu trúc của mọi nghiệm. Với một hằng số $C$ bất kỳ thay cho $y_0$, nó cho một nghiệm riêng cộng với $Ce^{-P}$, và các hàm $Ce^{-P}$ là các nghiệm của phương trình thuần nhất. Hiệu của hai nghiệm của @eq:ode-linear là nghiệm của phương trình thuần nhất, giống như với một hệ phương trình tuyến tính trong đại số.

::: example ex:ode-linear-direction (Phương trình của trường hướng)
Phương trình $y' = y - x$ của @fig:ode-direction-field là $y' - y = -x$, với $p = -1$ và $q = -x$. Một thừa số tích phân là $e^{-x}$, và $(e^{-x} y)' = -x e^{-x}$. Tích phân từng phần cho $\int -x e^{-x}\,dx = (x + 1) e^{-x} + C$, nên $e^{-x} y = (x + 1)e^{-x} + C$ và
$$ y = x + 1 + Ce^x . $$
Đây là các đường cong của @fig:ode-direction-field, và $C = 0$ cho đường thẳng $y = x + 1$.
:::

::: example ex:ode-forced (Một phương trình có ngoại lực)
Giải $y' + y = \sin x$. Ở đây $P = x$, và trước hết ta tìm một nghiệm có dạng $a \sin x + b \cos x$. Đạo hàm của nó là $a \cos x - b \sin x$, nên $y' + y = (a - b)\sin x + (a + b)\cos x$. Biểu thức này bằng $\sin x$ khi $a - b = 1$ và $a + b = 0$, nên $a = \tfrac12$ và $b = -\tfrac12$. Mọi nghiệm là
$$ y(x) = \tfrac12 (\sin x - \cos x) + Ce^{-x}, \qquad C = y(0) + \tfrac12 . $$
Số hạng $Ce^{-x}$ ghi nhớ giá trị ban đầu, và nó mờ dần. Sau vài đơn vị của $x$ mọi nghiệm đi theo nghiệm tuần hoàn $\tfrac12(\sin x - \cos x)$, như @fig:ode-integrating-factor cho thấy. Tại $x = 5$ số hạng ghi nhớ nhỏ hơn $e^{-5}|C| = 0.0067\,|C|$.
:::

::: figure fig:ode-integrating-factor {fig=n1-integrating-factor width=0.8}
Các nghiệm của $y' + y = \sin x$ trên $[0, 12]$ với $y(0) = -2, -1, 0, 1, 2$, và nghiệm tuần hoàn $\tfrac12(\sin x - \cos x)$ (vẽ bằng màu). Hiệu giữa một nghiệm và nghiệm tuần hoàn là $Ce^{-x}$, nên mọi đường cong đều tiến sát đường cong màu.
:::

Một mô hình loại này là một căn phòng được mặt trời sưởi ấm, có nhiệt độ $y$ đi theo nhiệt độ bên ngoài với một độ trễ. Một mô hình khác là định luật làm nguội của Newton $T' = -k(T - A)$ cho một vật trong một căn phòng có nhiệt độ $A$ (@exr:ode-cooling).

::: check chk:ode-linear
1. Giải $y' + 2y = 4$, $y(0) = 0$.
2. Giải $y' - y/x = x$ trên $(0, \infty)$. Dùng thừa số tích phân $1/x$.
3. Dựa vào @ex:ode-forced, giải thích vì sao mỗi nghiệm của $y' + y = \sin x$ thỏa mãn $\left| y(x) - \tfrac12 (\sin x - \cos x) \right| = \left| y(0) + \tfrac12 \right| e^{-x}$.
:::
