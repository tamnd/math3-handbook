---
title: Định lý Tonelli
source: content/N6-measure/07-fubini-tonelli/03-fub-tonelli.md
source_hash: "23a28c23"
translator: agent
reviewed_by: ""
---

Thể tích dưới một mặt có thể tìm bằng các lát theo hướng nào cũng được. @fig:fub-tonelli cho thấy khối dưới $f(x, y) = \frac12 + x^2 y$ trên hình vuông đơn vị. Lát tại một $x$ cố định có diện tích
$$ A(x) = \int_0^1 \Big(\frac12 + x^2 y\Big) \, dy = \frac12 + \frac{x^2}{2} , $$
và lát tại một $y$ cố định có diện tích $B(y) = \frac12 + \frac{y}{3}$. Cả hai đều cho thể tích khi lấy tích phân: $\int_0^1 A = \frac12 + \frac16 = \frac23$ và $\int_0^1 B = \frac12 + \frac16 = \frac23$.

::: figure fig:fub-tonelli {fig=n6-fub-tonelli width=0.95}
Khối dưới $z = \frac12 + x^2 y$ trên hình vuông đơn vị. Trái: các lát tại $x$ cố định, với diện tích $A(x) = \frac12 + \frac{x^2}{2}$. Phải: các lát tại $y$ cố định, với diện tích $B(y) = \frac12 + \frac{y}{3}$. Cả $\int_0^1 A$ và $\int_0^1 B$ đều là thể tích $\frac23$.
:::

Với một hàm $f \ge 0$ và các độ đo σ-hữu hạn, thứ tự không bao giờ quan trọng, và không cần điều kiện khả tích nào.

::: theorem thm:fub-tonelli (Định lý Tonelli)
Cho $\mu$ và $\nu$ σ-hữu hạn, và cho $f : X \times Y \to [0, \infty]$ là $\mathcal{A} \otimes \mathcal{B}$-đo được. Khi đó $x \mapsto \int_Y f_x \, d\nu$ là $\mathcal{A}$-đo được, $y \mapsto \int_X f^y \, d\mu$ là $\mathcal{B}$-đo được, và trong $[0, \infty]$
$$ \int_{X \times Y} f \, d(\mu \otimes \nu) = \int_X \Big( \int_Y f(x, y) \, d\nu(y) \Big) d\mu(x) = \int_Y \Big( \int_X f(x, y) \, d\mu(x) \Big) d\nu(y) . $$ {#eq:fub-tonelli}
:::

::: proof
Với $f = \mathbf{1}_E$ các tích phân bên trong là $\nu(E_x)$ và $\mu(E^y)$, và @eq:fub-tonelli chính là @thm:fub-product-measure. Cả hai vế của @eq:fub-tonelli cộng tính theo $f$ và giữ phép nhân với hằng số $c \ge 0$ (@thm:lint-additive và các quy tắc sau @def:lint-nonnegative), nên nó đúng cho các hàm đơn giản $f \ge 0$. Với $f$ tổng quát, lấy các hàm đơn giản $\varphi_n \ge 0$ tăng tới $f$ (@thm:mfn-simple-approx). Với mỗi $x$, $\int \varphi_n(x, y) \, d\nu(y)$ tăng tới $\int f(x, y) \, d\nu(y)$ theo @thm:mct-monotone, nên giới hạn đo được theo $x$ (@thm:mfn-limits). Dùng @thm:mct-monotone một lần nữa cho tích phân bên ngoài và cho vế trái của @eq:fub-tonelli. Thứ tự kia cũng như vậy.
:::

Với các độ đo đếm trên $\mathbb{N}$, định lý Tonelli nói rằng một chuỗi kép các số hạng $a_{mn} \ge 0$ có thể cộng theo hàng hoặc theo cột, với cùng một kết quả trong $[0, \infty]$. Các bài kiểm thử Go của @sec:fub-counterexamples kiểm tra điều này với $a_{mn} = 2^{-m} 3^{-n}$.

::: example ex:fub-frullani
Với $0 < a < b$,
$$ \int_0^\infty \frac{e^{-ax} - e^{-bx}}{x} \, dx = \ln \frac{b}{a} . $$
Hàm dưới dấu tích phân không có nguyên hàm sơ cấp theo $x$, nhưng nó là một tích phân theo một biến thứ hai: $\frac{e^{-ax} - e^{-bx}}{x} = \int_a^b e^{-xy} \, dy$. Hàm $e^{-xy}$ liên tục và dương trên $(0, \infty) \times [a, b]$, nên định lý Tonelli đổi được thứ tự:
$$ \int_0^\infty \int_a^b e^{-xy} \, dy \, dx = \int_a^b \int_0^\infty e^{-xy} \, dx \, dy = \int_a^b \frac{dy}{y} = \ln \frac{b}{a} . $$
Với $a = 1$ và $b = 2$ giá trị là $\ln 2 \approx 0.6931$.
:::

::: check chk:fub-tonelli
1. Tìm $\int_0^1 \int_0^1 (x + y)^2 \, dx \, dy$ theo cả hai thứ tự.
2. Dùng định lý Tonelli để chỉ ra rằng $\int_0^1 \int_0^1 \frac{dx \, dy}{(x + y)^{3/2}}$ hữu hạn.
3. Vì sao chứng minh của @thm:fub-tonelli cần $f \ge 0$?
:::
