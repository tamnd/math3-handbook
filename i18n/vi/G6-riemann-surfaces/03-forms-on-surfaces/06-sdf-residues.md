---
title: "Thặng dư"
source: content/G6-riemann-surfaces/03-forms-on-surfaces/06-sdf-residues.md
source_hash: "0f5705eb"
translator: agent
reviewed_by: ""
---

Hệ số của $1/z$ trong chuỗi Laurent của một vi phân không phụ thuộc vào bản đồ. Đó là thặng dư. Trên một mặt compact, tổng các thặng dư của một vi phân phân hình bằng $0$. Điều này hạn chế những nơi một hàm phân hình có thể có cực điểm.

## Thặng dư tại một điểm

::: definition def:sdf-residue (Thặng dư của một vi phân)
Cho $p \in X$, và cho $\omega$ là một vi phân chỉnh hình trên $U \setminus \{ p \}$ với $U$ là một lân cận của $p$. Cho $z$ là một bản đồ có tâm tại $p$ và $\omega = f(z) \, dz$ với chuỗi Laurent $f(z) = \sum_{n \in \mathbb{Z}} c_n z^n$ trên $0 < |z| < r$. **Thặng dư của vi phân phân hình** $\omega$ tại $p$ là
$$ \operatorname{Res}_p \omega = c_{-1} . $$ {#eq:sdf-residue}
Ta dùng cùng định nghĩa này khi $p$ là một điểm kỳ dị cốt yếu.
:::

::: lean def:sdf-residue
:::

::: proposition prop:sdf-residue-chart (Thặng dư không phụ thuộc vào bản đồ) {lean="none: Mathlib không có quy tắc đổi các hệ số Laurent dưới một phép đổi tọa độ chỉnh hình"}
Với mỗi $\rho > 0$ đủ nhỏ, $\operatorname{Res}_p \omega = \frac{1}{2 \pi i} \int_{|z| = \rho} \omega$, trong đó đường tròn được đi ngược chiều kim đồng hồ. Số $\operatorname{Res}_p \omega$ là như nhau với mọi bản đồ có tâm tại $p$.
:::

::: proof
Công thức này là @eq:res-residue-integral trong bản đồ $z$. Cho $w$ là một bản đồ khác có tâm tại $p$, và cho $c'_{-1}$ là hệ số tương ứng của $\omega$ trong $w$. Với $\rho$ nhỏ, đường tròn $|z| = \rho$ là một đường đi kín trong một đĩa thủng $0 < |w| < r'$. Số vòng quấn của nó quanh $0$ trong mặt phẳng $w$ bằng số không điểm của $w(z)$ trong $|z| < \rho$ (@thm:argp-argument-principle), và số này bằng $1$. Vậy theo @thm:res-residue-theorem trong bản đồ $w$, tích phân của $\omega$ dọc đường này là $2 \pi i \, c'_{-1}$. Do đó $c'_{-1} = c_{-1}$.
:::

Một hàm không có thặng dư trên một mặt: trong bản đồ $w = 2z$, hàm $1/z$ bằng $2/w$. Nhưng $dz/z = dw/w$.

Theo @prop:sdf-residue-chart, thặng dư của $dF$ bằng $0$ nếu $F$ chỉnh hình trên $U \setminus \{ p \}$, vì tích phân của $dF$ dọc một vòng bằng $0$. Với một hàm phân hình $f \neq 0$, công thức sau @eq:sdf-order-df cho
$$ \operatorname{Res}_p \frac{df}{f} = \operatorname{ord}_p f . $$ {#eq:sdf-residue-log}

## Định lý thặng dư

::: theorem thm:sdf-residue-theorem (Định lý thặng dư trên một mặt compact) {lean="none: Mathlib không có tích phân các dạng trên một mặt compact và không có định lý Stokes trên đa tạp"}
Cho $X$ là một mặt Riemann compact, $S \subset X$ là một tập hữu hạn, và $\omega$ là một vi phân chỉnh hình trên $X \setminus S$. Khi đó
$$ \sum_{p \in S} \operatorname{Res}_p \omega = 0 . $$ {#eq:sdf-residue-theorem}
Nói riêng, tổng các thặng dư của một vi phân phân hình trên $X$ bằng $0$.
:::

::: proof
Với mỗi $p \in S$, lấy một bản đồ $z_p$ có tâm tại $p$ và một đĩa đóng $D_p = \{ |z_p| \leq \rho \}$, đủ nhỏ để các đĩa rời nhau. Cho $M$ là $X$ bỏ đi phần trong của các đĩa. Nó compact với biên trơn, và theo @thm:sdf-closed thì $\omega$ đóng trên nó. Với định hướng biên, $M$ nằm bên trái $\partial M$, nên $\partial M$ chạy dọc mỗi đường tròn $|z_p| = \rho$ theo chiều kim đồng hồ (@fig:sdf-residues). Theo @eq:sdf-stokes và @prop:sdf-residue-chart,
$$ 0 = \int_M d\omega = \int_{\partial M} \omega = - \sum_{p \in S} \int_{|z_p| = \rho} \omega = - 2 \pi i \sum_{p \in S} \operatorname{Res}_p \omega . $$
Một vi phân phân hình trên mặt compact $X$ có hữu hạn cực điểm, nên phần thứ nhất áp dụng được cho nó.
:::

::: figure fig:sdf-residues {fig=g6-sdf-residues width=0.75}
Chứng minh định lý thặng dư trên một mặt giống $2$. Các đĩa quanh các cực điểm $p_1, p_2, p_3$ bị bỏ đi. Phần còn lại $M$ được tô đậm.
:::

Đây là **định lý thặng dư trên mặt Riemann compact**. Nếu $D \subseteq X$ là một miền compact bất kỳ có biên trơn, và $\omega$ chỉnh hình trên một lân cận của $D$ trừ tại hữu hạn điểm trong của $D$, thì cùng chứng minh đó cho
$$ \int_{\partial D} \omega = 2 \pi i \sum_{p \in D} \operatorname{Res}_p \omega . $$ {#eq:sdf-residue-region}

## Hai trường hợp

*Mặt cầu.* Cho $f$ chỉnh hình trên $\mathbb{C}$ trừ tại hữu hạn điểm, và $\omega = f(z) \, dz$. Tại $\infty$, với $w = 1/z$, ta có $\omega = - f(1/w) \, dw/w^2$. Nếu $f(z) = \sum c_n z^n$ với $|z|$ lớn thì $\operatorname{Res}_\infty \omega = - c_{-1}$, chính là số $\operatorname{Res}(f, \infty)$ của N5. Vậy @eq:sdf-residue-theorem trên $\mathbb{P}^1$ lại chính là @thm:res-sphere-sum.

*Xuyến.* Một hàm phân hình trên $\mathbb{C}/\Lambda$ là một hàm eliptic $f$, và $\operatorname{Res}_{[a]} (f \, dz) = \operatorname{Res}(f, a)$. Điều này cho @thm:ell-residue-sum.

::: proposition prop:sdf-elliptic-residue (Không có một cực điểm đơn duy nhất) {lean="none: chứng minh cần định lý thặng dư trên một hình bình hành, mà Mathlib không có"}
Cho $f$ là một hàm phân hình trên $\mathbb{C}/\Lambda$. Tổng các thặng dư của $f \, dz$ bằng $0$. Vậy $f$ không thể có đúng một cực điểm mà cực điểm đó là đơn.
:::

::: proof
Khẳng định thứ nhất là @thm:sdf-residue-theorem. Tại một cực điểm đơn, thặng dư của $f \, dz$ khác $0$, vì $dz$ không có không điểm. Vậy một cực điểm đơn duy nhất sẽ cho một tổng khác $0$.
:::

## Một ràng buộc về cực điểm

Cho $X$ compact, $f$ là một hàm phân hình và $\omega$ là một vi phân chỉnh hình trên $X$. Khi đó $f \omega$ là một vi phân phân hình, và
$$ \sum_{p \in X} \operatorname{Res}_p (f \omega) = 0 \quad \text{với mỗi } \omega \in \Omega(X) . $$ {#eq:sdf-pole-constraint}
Mỗi $\omega$ cho một phương trình tuyến tính đối với các phần chính của $f$ tại các cực điểm của nó. Trên $\mathbb{P}^1$ không có phương trình nào, vì $\Omega(\mathbb{P}^1) = 0$, và nhờ khai triển thành phân thức đơn giản, mỗi cách chọn phần chính tại hữu hạn điểm đều xảy ra (@prop:rsurf-sphere-functions).

::: example ex:sdf-two-poles (Hai cực điểm đơn trên $y^2 = x^5 - 1$)
Cho $f$ là một hàm phân hình trên mặt $X$ cho bởi $y^2 = x^5 - 1$, có đúng hai cực điểm, cả hai đều đơn, tại $p_1 = (x_1, y_1)$ và $p_2 = (x_2, y_2)$ với $y_1, y_2 \neq 0$. Gần $p_j$, hàm $x - x_j$ là một bản đồ, và $f = a_j/(x - x_j) + \cdots$ với $a_j \neq 0$. Các vi phân $dx/y$ và $x \, dx/y$ cho $a_1/y_1 + a_2/y_2 = 0$ và $a_1 x_1/y_1 + a_2 x_2/y_2 = 0$. Vậy $(x_1 - x_2) \, a_1/y_1 = 0$ và $x_1 = x_2$. Vì $p_1 \neq p_2$ nên $y_2 = - y_1$, và khi đó $a_1 = a_2$. Vậy hai cực điểm phải nằm trên cùng một điểm của mặt phẳng $x$. Hàm $1/(x - x_1)$ có các cực điểm như vậy.
:::

Chương 6 chứng minh rằng đây là ràng buộc duy nhất: các phần chính tại hữu hạn điểm của một mặt compact đến từ một hàm phân hình khi và chỉ khi @eq:sdf-pole-constraint đúng với mọi $\omega \in \Omega(X)$.

::: check chk:sdf-residues
1. Tìm thặng dư của $z^3 \, dz/(z^2 - 1)$ tại mọi điểm của $\mathbb{P}^1$, và kiểm tra tổng của chúng.
2. Một vi phân phân hình trên một mặt compact có thể có đúng một cực điểm, và cực điểm đó đơn, được không? Nó có thể có đúng một cực điểm, và cực điểm đó kép, được không?
3. Tìm mọi thặng dư của $x^2 \, dx/y$ trên $y^2 = x^5 - 1$.
:::
