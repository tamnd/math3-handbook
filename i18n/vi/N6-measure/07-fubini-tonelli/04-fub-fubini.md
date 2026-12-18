---
title: Định lý Fubini
source: content/N6-measure/07-fubini-tonelli/04-fub-fubini.md
source_hash: "1eb8ba0a"
translator: agent
reviewed_by: ""
---

Với một hàm có cả hai dấu, ta tách nó thành $f = f^+ - f^-$ và dùng định lý Tonelli cho từng phần. Cách này dùng được khi các phần có tích phân hữu hạn, tức là khi $f$ khả tích.

::: theorem thm:fub-fubini (Định lý Fubini)
Cho $\mu$ và $\nu$ σ-hữu hạn, và cho $f$ khả tích trên $X \times Y$ theo $\mu \otimes \nu$. Khi đó:

1. với hầu hết mọi $x$, $f_x$ là $\nu$-khả tích, và với hầu hết mọi $y$, $f^y$ là $\mu$-khả tích;
2. các hàm $x \mapsto \int_Y f_x \, d\nu$ và $y \mapsto \int_X f^y \, d\mu$, xác định hầu khắp nơi, là khả tích;
3. ba tích phân bằng nhau:
$$ \int_{X \times Y} f \, d(\mu \otimes \nu) = \int_X \Big( \int_Y f(x, y) \, d\nu(y) \Big) d\mu(x) = \int_Y \Big( \int_X f(x, y) \, d\mu(x) \Big) d\nu(y) . $$ {#eq:fub-fubini}
:::

::: proof
Theo @thm:fub-tonelli cho $|f|$, $\int_X \big(\int_Y |f_x| \, d\nu\big) d\mu = \int |f| < \infty$. Vậy tích phân bên trong hữu hạn với $x$ nằm ngoài một tập không $N$ (@prop:lint-finite-ae), và $N = \{x : \int |f_x| \, d\nu = \infty\}$ đo được theo @thm:fub-tonelli. Với $x \notin N$, đặt
$$ g(x) = \int_Y f_x^+ \, d\nu - \int_Y f_x^- \, d\nu , $$
và đặt $g = 0$ trên $N$. Định lý Tonelli cho $f^+$ và $f^-$ chỉ ra rằng cả hai số hạng đo được và có tích phân hữu hạn, nên $g$ khả tích và $\int_X g \, d\mu = \int f^+ - \int f^- = \int f$. Thứ tự kia cũng như vậy.
:::

Cách thường dùng hai định lý là một phép kiểm tra hai bước.

1. Áp dụng định lý Tonelli cho $|f|$, theo thứ tự dễ hơn, và chỉ ra $\int\!\!\int |f| < \infty$.
2. Khi đó định lý Fubini cho phép dùng thứ tự nào cũng được cho $f$.

Bước đầu không cần đoán: định lý Tonelli cho giá trị thật của $\int |f|$, dù hữu hạn hay không.

::: example ex:fub-null-sections
Các chữ "hầu hết mọi" trong phần 1 là cần thiết. Trên $[0, 1] \times (0, 1]$ đặt $f(x, y) = \frac{1}{y}$ khi $x$ hữu tỉ và $f(x, y) = 0$ trong các trường hợp còn lại. Tập $\mathbb{Q} \times (0, 1]$ có độ đo $0$, nên $f = 0$ hầu khắp nơi và $\int f = 0$. Với $x$ hữu tỉ, lát cắt $f_x(y) = \frac1y$ không khả tích. Với các $x$ khác nó bằng $0$. Vậy tích phân bên trong bằng $0$ với hầu hết mọi $x$, và @eq:fub-fubini đúng.
:::

N2 đã chứng minh định lý Fubini cho tích phân Riemann trên một hộp (@thm:fubini-box). Ở đó, $f$ và mỗi lát cắt $f_x$ phải khả tích Riemann. Ở đây chỉ $f$ cần một điều kiện, và đó là điều kiện tự nhiên. Điều này cho các định lý Fubini và Tonelli ở dạng đầy đủ, như @rem:mult-lebesgue đã hứa.

## Độ đo đầy đủ

Độ đo Lebesgue trên $\mathbb{R}^2$ được định nghĩa trên nhiều tập hơn $\mathcal{L} \otimes \mathcal{L}$ (@sec:fub-product-measure). Các định lý vẫn đúng cho nó, với thêm một chữ "hầu hết mọi".

::: theorem thm:fub-complete (Fubini và Tonelli cho độ đo đầy đủ)
Cho $\mu$ và $\nu$ đầy đủ và σ-hữu hạn, và cho $\lambda$ là bổ sung của $\mu \otimes \nu$. Cho $f$ là $\lambda$-đo được, và $f \ge 0$ hoặc $\lambda$-khả tích. Khi đó với hầu hết mọi $x$ lát cắt $f_x$ là $\nu$-đo được, và với hầu hết mọi $y$ lát cắt $f^y$ là $\mu$-đo được. Nếu $f$ là $\lambda$-khả tích, thì $f_x$ là $\nu$-khả tích với hầu hết mọi $x$ và $f^y$ là $\mu$-khả tích với hầu hết mọi $y$. Các tích phân bên trong đo được ở nơi chúng xác định, và @eq:fub-tonelli hoặc @eq:fub-fubini đúng với $\lambda$ thay cho $\mu \otimes \nu$.
:::

@exr:fub-complete-proof cho chứng minh. Ý tưởng là một hàm $\lambda$-đo được $f$ bằng một hàm $\mathcal{A} \otimes \mathcal{B}$-đo được $g$ ngoài một tập $\lambda$-không, và các lát cắt của một tập không là tập không với hầu hết mọi $x$. Với $\mu = \nu = m$, định lý bao gồm mọi hàm đo được Lebesgue trên $\mathbb{R}^2$ mà $\ge 0$ hoặc khả tích.

::: check chk:fub-fubini
1. Cho $f(x, y) = (x - y) e^{-x - y}$ trên $(0, \infty)^2$. Chỉ ra rằng $f$ khả tích, và tìm $\int f$ bằng @eq:fub-fubini.
2. Trong chứng minh của @thm:fub-fubini, vì sao ta không thể định nghĩa $g(x) = \int f_x \, d\nu$ cho mọi $x$?
3. Cho $f$ khả tích trên $\mathbb{R}$ và $g$ khả tích trên $\mathbb{R}$. Chỉ ra rằng $h(x, y) = f(x) g(y)$ khả tích trên $\mathbb{R}^2$ với $\int h = \int f \int g$.
:::
