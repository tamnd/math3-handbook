---
title: "Các khoảng trống đầu tiên"
source: content/T8-diophantine-approximation/02-continued-fractions-revisited/03-dcfr-spectrum.md
source_hash: "1e58b3d3"
translator: agent
reviewed_by: ""
---

Những số nào là giá trị của $1/k(\xi)$? Theo định lý Hurwitz, không giá trị nào nhỏ hơn $\sqrt5$. Ta sẽ thấy rằng từ đó trở đi các giá trị không lấp đầy một khoảng.

::: definition def:dcfr-lagrange-spectrum (Phổ Lagrange)
**Phổ Lagrange** là tập các số $1/k(\xi)$, trong đó $\xi$ chạy qua các số vô tỉ có $k(\xi) > 0$.
:::

Theo @ex:dcfr-constants, phổ này chứa $\sqrt5$, $\sqrt8$, $\sqrt{221}/5$ và $\sqrt{12}$. Từ phổ ở đây có nghĩa là một tập các giá trị. Nó không liên quan gì đến phổ của một toán tử.

## Dạng toàn phương

Markov đi đến cùng các số đó từ một câu hỏi khác. Cho $f(x, y) = \alpha x^2 + \beta xy + \gamma y^2$ có các hệ số thực và biệt thức $D = \beta^2 - 4\alpha\gamma > 0$. Tại các điểm nguyên, $\lvert f\rvert$ có thể nhỏ đến mức nào so với $\sqrt D$?

::: definition def:dcfr-markov-spectrum (Phổ Markov)
Với một dạng $f$ như trên, gọi $m(f)$ là cận dưới đúng của $\lvert f(x, y)\rvert$ trên các điểm nguyên $(x, y) \neq (0, 0)$. **Phổ Markov** là tập các số $\sqrt D/m(f)$ trên mọi $f$ có $D > 0$ và $m(f) > 0$.
:::

Giới hạn dưới $k(\xi)$ chỉ xét các $q$ lớn, còn $m(f)$ xét mọi điểm nguyên. Với các dạng có hệ số nguyên, điều này không tạo ra khác biệt nào.

::: proposition prop:dcfr-form (Số vô tỉ bậc hai và các dạng) {lean="none: Mathlib has no approximation constant"}
Cho $f(x, y) = Ax^2 + Bxy + Cy^2$ có các hệ số nguyên, và cho $D = B^2 - 4AC > 0$ không chính phương. Nếu $f(\xi, 1) = 0$, thì $k(\xi) = m(f)/\sqrt D$. Vậy $1/k(\xi)$ nằm trong phổ Markov với mỗi số vô tỉ bậc hai $\xi$.
:::

::: proof
Gọi $\xi'$ là nghiệm kia. Khi đó $A \neq 0$, $f(p, q) = A(p - q\xi)(p - q\xi')$ và $\lvert A\rvert\,\lvert\xi - \xi'\rvert = \sqrt D$. Các giá trị của $\lvert f\rvert$ tại các điểm nguyên khác $0$ là các số nguyên dương, nên $m(f) \geq 1$ và cận dưới đúng này đạt được.

Trước hết, gọi $p$ là số nguyên gần $q\xi$ nhất, với $q \geq 1$. Vì $p - q\xi' = q(\xi - \xi') + (p - q\xi)$, nên
$$ m(f) \leq \lvert f(p, q)\rvert \leq \lVert q\xi\rVert\,\bigl(q\sqrt D + \lvert A\rvert\bigr) . $$
Chia cho $\sqrt D + \lvert A\rvert/q$ và cho $q \to \infty$. Ta được $k(\xi) \geq m(f)/\sqrt D$.

Với bất đẳng thức kia, ta lặp lại giá trị nhỏ nhất vô hạn lần. Cho $\lvert f(x_0, y_0)\rvert = m(f)$, và cho $T + U\sqrt D > 1$ với $T^2 - DU^2 = 1$ (@thm:pell-existence). Từ $\sqrt D = \pm(2A\xi + B)$ và $A\xi^2 + B\xi + C = 0$, ta được $\sqrt D\,\xi = \pm(-B\xi - 2C)$. Vậy tập các số $x - y\xi$ với $x, y$ nguyên đóng kín đối với phép nhân với $\sqrt D$, và với $\varepsilon = T - U\sqrt D$. Với $n \geq 1$, đặt $x_n - y_n\xi = \varepsilon^n(x_0 - y_0\xi)$. Phương trình liên hợp là $x_n - y_n\xi' = \varepsilon^{-n}(x_0 - y_0\xi')$. Nhân hai phương trình này và $A$ với nhau, ta thấy $f(x_n, y_n) = f(x_0, y_0)$.

Ở đây $0 < \varepsilon < 1$, nên $x_n - y_n\xi \to 0$ mà không bằng $0$. Do đó $\lvert y_n\rvert \to \infty$, và $\lvert x_n - y_n\xi\rvert = \lVert y_n\xi\rVert$ với $n$ lớn. Khi đó
$$ m(f) = \lvert A\rvert\,\lVert y_n\xi\rVert\,\bigl\lvert y_n(\xi - \xi') + (x_n - y_n\xi)\bigr\rvert, $$
và vế phải là $\lvert y_n\rvert\,\lVert y_n\xi\rVert\sqrt D$ cộng với một số hạng tiến đến $0$. Vậy $k(\xi) \leq m(f)/\sqrt D$.
:::

Chẳng hạn, $x^2 - xy - y^2$ có $D = 5$ và nhận giá trị $1$, nên ta lại được $k(\varphi) = 1/\sqrt5$. Dạng $5x^2 - 9xy - 7y^2$ có $D = 221$ và nghiệm $[\overline{2; 2, 1, 1}]$. Theo @ex:dcfr-constants, giá trị nhỏ nhất của $\lvert f\rvert$ là $5$, chẳng hạn tại $(1, 0)$.

Với các số không phải là số bậc hai, $1/k(\xi)$ cũng nằm trong phổ Markov [@cusickflahive1989, Chapter 3]. Ta không cần điều này.

## Hai giá trị nhỏ nhất

::: theorem thm:dcfr-first-two (Hai giá trị nhỏ nhất) {lean="none: Mathlib has no approximation constant"}
Cho $\xi$ vô tỉ, và cho $\varphi = \frac{1+\sqrt5}{2}$.

1. Nếu $\xi$ tương đương với $\varphi$, thì $1/k(\xi) = \sqrt5$.
2. Nếu $\xi$ tương đương với $\sqrt2$, thì $1/k(\xi) = \sqrt8$.
3. Trong mọi trường hợp khác, $1/k(\xi) \geq \frac{17}{6} > \sqrt8$.

Vậy $\sqrt5$ là phần tử nhỏ nhất của phổ Lagrange, $\sqrt8$ là phần tử tiếp theo, và giữa chúng không có phần tử nào.
:::

Kế hoạch của chứng minh như sau. Nếu các thương riêng lớn không xuất hiện, thì từ một chỗ nào đó trở đi danh sách chỉ gồm $1$ và $2$. Hoặc danh sách là hằng, và ta biết giá trị, hoặc nó có một số $2$ bên cạnh một số $1$ vô hạn lần. Khi đó ta ước lượng tổng của @prop:dcfr-constant tại các chỗ ấy.

::: proof
Hai khẳng định đầu suy ra từ @cor:dcfr-same-constant và @ex:dcfr-constants. Bây giờ cho $\xi$ không tương đương với $\varphi$ và cũng không tương đương với $\sqrt2$. Ta viết $S_n = x_{n+1} + q_{n-1}/q_n$, nên $1/k(\xi) = \limsup S_n$.

Nếu $a_{n+1} \geq 3$ với vô hạn $n$, thì $S_n > x_{n+1} > 3$ với các $n$ này, và $1/k(\xi) \geq 3$.

Nếu không, $a_n \leq 2$ từ một chỗ nào đó trở đi. Nếu mọi $a_n$ với $n$ lớn đều là $1$, thì một thương đầy đủ của $\xi$ là $[1; 1, 1, \dots] = \varphi$, và $\xi$ tương đương với $\varphi$. Nếu mọi $a_n$ với $n$ lớn đều là $2$, thì một thương đầy đủ là $[2; 2, 2, \dots] = 1 + \sqrt2$, và $\xi$ tương đương với $\sqrt2$. Cả hai trường hợp đều bị loại. Vậy cả $1$ và $2$ đều xuất hiện vô hạn lần, và có vô hạn $n$ thỏa mãn $a_{n+1} = 2$ và $a_{n+2} = 1$.

Với một $n$ lớn như vậy, ta có $x_{n+2} < 2$, nên $x_{n+1} = 2 + 1/x_{n+2} > \frac52$. Ngoài ra $q_n/q_{n-1} = [a_n; a_{n-1}, \dots, a_1] < a_n + 1 \leq 3$, nên $q_{n-1}/q_n > \frac13$. Do đó $S_n > \frac52 + \frac13 = \frac{17}{6}$ vô hạn lần, và $1/k(\xi) \geq \frac{17}{6}$. Cuối cùng, $\bigl(\frac{17}{6}\bigr)^2 = \frac{289}{36} > 8$.
:::

Giá trị thứ ba là $\sqrt{221}/5$ (@exr:dcfr-third). Markov đã tìm ra mọi giá trị nhỏ hơn $3$, và mục tiếp theo mô tả chúng (@fig:dcfr-spectrum).

::: figure fig:dcfr-spectrum {fig=t8-dcfr-spectrum width=1.0}
Trên: các giá trị nhỏ hơn $3$, với $m = 1, 2, 5, 13, 29, \dots$, trong mục tiếp theo. Chúng dồn về $3$. Dưới: một phần dài hơn của đường thẳng. Từ $6$ trở đi, mọi số đều là một giá trị của $1/k(\xi)$ (@rem:dcfr-hall-ray). Giữa $3$ và $6$, hình chỉ vẽ $\sqrt{12}$ và $\sqrt{13}$.
:::

::: check chk:dcfr-spectrum
1. Tìm $1/k(\xi)$ với $\xi = \frac{1}{7 + \varphi}$ và với $\xi = \sqrt2 + \frac12$. Với số thứ hai, dùng @prop:dcfr-form.
2. Chứng tỏ rằng mọi số trong phổ Lagrange lớn hơn $3$ và nhỏ hơn $4$ đều đến từ một $\xi$ có $a_n \leq 3$ với mọi $n$ lớn.
3. Chứng minh của @thm:dcfr-first-two dùng ở đâu việc $n$ lớn?
:::
