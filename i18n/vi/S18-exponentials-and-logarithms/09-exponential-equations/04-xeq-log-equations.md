---
title: "Phương trình lôgarit"
source: content/S18-exponentials-and-logarithms/09-exponential-equations/04-xeq-log-equations.md
source_hash: "28456dba"
translator: agent
reviewed_by: ""
---

Trong một phương trình mũ, ẩn nằm ở số mũ. Trong mục này, ẩn nằm bên trong một lôgarit. Những phương trình như vậy đến từ cùng những câu hỏi nhưng đọc theo chiều ngược lại, chẳng hạn “ở độ to nào thì mức âm là 70 đêxiben?”.

::: definition def:xeq-log-equation
Một **phương trình lôgarit** là một phương trình mà ẩn $x$ nằm trong biểu thức dưới dấu lôgarit hoặc trong cơ số của một lôgarit, chẳng hạn $\log_2 (x + 1) = 5$ hay $\log_x 16 = 2$.
:::

## Một lôgarit: quay về lũy thừa

Định nghĩa của lôgarit cho ta bước cơ bản. Với $b > 0$, $b \ne 1$ và mọi số $c$,
$$ \log_b y = c \iff y = b^c. $$
Vế phải tự động dương, nên nó đã chứa sẵn điều kiện $y > 0$.

::: example ex:xeq-one-log
Giải $\log_2 (x + 1) = 5$.

Phương trình tương đương với $x + 1 = 2^5 = 32$, nên $x = 31$. Thử lại: $\log_2 32 = 5$.
:::

::: example ex:xeq-unknown-base
Giải $\log_x 16 = 2$.

Một cơ số phải dương và khác 1, nên ta cần $x > 0$ và $x \ne 1$. Phương trình nói rằng $x^2 = 16$, nên $x = 4$ hoặc $x = -4$. Chỉ có $x = 4$ là một cơ số được phép. Nghiệm là $x = 4$.
:::

## Tập xác định trước tiên

Khi có hai lôgarit trở lên, ta dùng các quy tắc lôgarit để gộp chúng thành một, như trong @thm:logl-product. Nhưng các quy tắc chỉ đúng với các số dương. Một phương trình sau khi gộp có thể có tập xác định lớn hơn phương trình ban đầu, và khi đó nó có thể có những nghiệm mà phương trình ban đầu không có. Đó là các nghiệm thừa, như trong S15 khi ta bình phương hai vế của một phương trình (@prop:zp-squaring).

::: example ex:xeq-false-root
Giải $\log_2 x + \log_2 (x - 2) = 3$.

Tập xác định: các lôgarit cần $x > 0$ và $x - 2 > 0$, nên $x > 2$.

Trên tập xác định này, quy tắc tích cho $\log_2 \left(x(x - 2)\right) = 3$, nên $x(x - 2) = 8$, tức là $x^2 - 2x - 8 = (x - 4)(x + 2) = 0$. Các nghiệm là $x = 4$ và $x = -2$.

Đối chiếu với tập xác định: $4 > 2$, nhưng $-2$ không thuộc tập xác định. Vậy nghiệm duy nhất là $x = 4$. Thử lại: $\log_2 4 + \log_2 2 = 2 + 1 = 3$.
:::

$x = -2$ từ đâu ra? Nó là nghiệm của phương trình sau khi gộp $\log_2 \left(x(x - 2)\right) = 3$, vì $(-2)(-4) = 8$. Biểu thức sau khi gộp xác định với $x < 0$ và với $x > 2$, nhưng tổng ban đầu chỉ xác định với $x > 2$. @fig:xeq-domains cho thấy hai đồ thị.

::: figure fig:xeq-domains {fig=s18-xeq-domains width=0.85}
Đồ thị của $y = \log_2 \left(x(x - 2)\right)$ có hai nhánh, trên $x < 0$ và trên $x > 2$. Đồ thị của $y = \log_2 x + \log_2 (x - 2)$ chỉ là nhánh bên phải. Đường thẳng $y = 3$ cắt nhánh bên phải tại $x = 4$ và cắt nhánh bên trái tại nghiệm thừa $x = -2$.
:::

::: proposition prop:xeq-log-method (Phương pháp giải phương trình lôgarit)
Để giải một phương trình chứa lôgarit của các biểu thức theo $x$:

1. Tìm tập xác định: mọi biểu thức dưới dấu lôgarit phải dương, và mọi cơ số phải dương và khác 1.
2. Trên tập xác định, dùng các quy tắc để gộp các lôgarit, rồi dùng $\log_b y = c \iff y = b^c$.
3. Giải phương trình mới.
4. Chỉ giữ các nghiệm thuộc tập xác định. Chúng là các nghiệm của phương trình.
:::

::: proof
Trên tập xác định ở bước 1, các quy tắc lôgarit đúng, và $\log_b y = c \iff y = b^c$ đúng. Vậy với $x$ thuộc tập xác định, các phương trình ở bước 2 và bước 3 tương đương với phương trình ban đầu. Một nghiệm nằm ngoài tập xác định không phải là nghiệm, vì phương trình ban đầu không xác định ở đó.
:::

Việc kiểm tra ở bước 4 là một phần của lời giải, không phải một bước thêm. Nếu bỏ nó đi, đáp số có thể sai.

::: example ex:xeq-natural-log
Giải $\ln (x + 1) - \ln x = 1$.

Tập xác định: $x + 1 > 0$ và $x > 0$, nên $x > 0$. Quy tắc thương cho $\ln \frac{x + 1}{x} = 1$, nên $\frac{x + 1}{x} = e$. Khi đó $x + 1 = ex$, và $x = \frac{1}{e - 1} \approx 0.582$. Số này dương, nên nó là nghiệm.
:::

::: example ex:xeq-equal-logs
Giải $\log (2x + 3) = \log (x^2)$.

Tập xác định: $2x + 3 > 0$ và $x^2 > 0$, nên $x > -\frac{3}{2}$ và $x \ne 0$. Vì lôgarit là đơn ánh, $2x + 3 = x^2$, nên $x^2 - 2x - 3 = (x - 3)(x + 1) = 0$. Cả $x = 3$ và $x = -1$ đều thuộc tập xác định, nên cả hai đều là nghiệm. Thử lại $x = -1$: $\log 1 = 0$ ở cả hai vế.
:::

@ex:xeq-equal-logs cho thấy một nghiệm âm không phải lúc nào cũng là nghiệm thừa. Phép thử là tập xác định, không phải dấu của nghiệm.

## Phương trình bậc hai theo $\log x$

Phép đặt ẩn phụ của @sec:xeq-quadratic cũng dùng được với lôgarit. Ở đây mọi giá trị thực của $u$ đều được phép, vì $\log x$ nhận mọi giá trị thực.

::: example ex:xeq-log-quadratic
Giải $\left(\log x\right)^2 - 3 \log x + 2 = 0$.

Tập xác định: $x > 0$. Đặt $u = \log x$: $u^2 - 3u + 2 = (u - 1)(u - 2) = 0$. Vậy $\log x = 1$ hoặc $\log x = 2$, và $x = 10$ hoặc $x = 100$.
:::

::: pitfall pit:xeq-log-power (Bình phương của một lôgarit)
Ken đọc $\left(\log x\right)^2$ thành $\log \left(x^2\right) = 2 \log x$. Hai biểu thức này khác nhau. Với $x = 1000$, $\left(\log 1000\right)^2 = 3^2 = 9$, nhưng $\log \left(1000^2\right) = 2 \cdot 3 = 6$. Bình phương nằm trên lôgarit, không nằm trên $x$.
:::

::: check chk:xeq-log-equations
1. Giải $\log_3 (2x - 1) = 2$.
2. Giải $\log_6 x + \log_6 (x + 5) = 2$.
3. Giải $\ln x + \ln (x - 3) = \ln 10$.
4. Giải $\left(\log_2 x\right)^2 = \log_2 x + 6$.
:::
