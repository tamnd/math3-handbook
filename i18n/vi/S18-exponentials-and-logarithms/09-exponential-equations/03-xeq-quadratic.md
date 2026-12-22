---
title: "Phương trình bậc hai trá hình"
source: content/S18-exponentials-and-logarithms/09-exponential-equations/03-xeq-quadratic.md
source_hash: "06adf213"
translator: agent
reviewed_by: ""
---

Phương trình $4^x - 6 \cdot 2^x + 8 = 0$ có hai lũy thừa với các cơ số khác nhau, và một hằng số. Ta không thể viết nó dưới dạng $b^s = b^t$, và lấy lôgarit không giúp được gì với một tổng. Nhưng $4^x = \left(2^2\right)^x = \left(2^x\right)^2$. Vậy phương trình là một phương trình bậc hai theo số $2^x$.

## Đặt ẩn phụ $u = b^x$

::: example ex:xeq-four-two
Giải $4^x - 6 \cdot 2^x + 8 = 0$.

Đặt $u = 2^x$. Khi đó $4^x = u^2$, và phương trình trở thành
$$ u^2 - 6u + 8 = 0, \qquad (u - 2)(u - 4) = 0. $$
Theo tính chất tích bằng không, $u = 2$ hoặc $u = 4$. Bây giờ quay về $x$. Từ $2^x = 2$ ta được $x = 1$, và từ $2^x = 4$ ta được $x = 2$. Thử lại: $4 - 12 + 8 = 0$ và $16 - 24 + 8 = 0$. @fig:xeq-two-steps cho thấy hai bước.
:::

::: figure fig:xeq-two-steps {fig=s18-xeq-two-steps width=0.95}
Hai bước của @ex:xeq-four-two. (a) Parabol $y = u^2 - 6u + 8$ cắt trục $u$ tại $u = 2$ và $u = 4$. (b) Đường cong $u = 2^x$ cắt các đường thẳng $u = 2$ và $u = 4$ tại $x = 1$ và $x = 2$.
:::

Phương pháp có hai bước, và bước thứ hai rất dễ bị quên. Phương trình bậc hai cho các giá trị của $u$, không phải của $x$. Mỗi giá trị của $u$ là một phương trình mũ mới $b^x = u$.

::: proposition prop:xeq-substitution (Đếm số nghiệm)
Cho $b > 0$ với $b \ne 1$, và cho các số $A \ne 0$, $B$ và $C$. Các nghiệm của
$$ A \cdot b^{2x} + B \cdot b^x + C = 0 $$
là các số $x$ có $b^x = u$, trong đó $u$ là một nghiệm dương của $A u^2 + B u + C = 0$. Mỗi nghiệm dương cho đúng một nghiệm $x$, và một nghiệm $u \le 0$ không cho nghiệm nào.
:::

::: proof
Vì $b^{2x} = \left(b^x\right)^2$, một số $x$ là nghiệm của phương trình khi và chỉ khi $u = b^x$ là một nghiệm của $A u^2 + B u + C = 0$. Các giá trị của $b^x$ đều dương, nên một nghiệm $u \le 0$ không bao giờ có dạng $b^x$. Với một nghiệm $u > 0$ có đúng một $x$ với $b^x = u$, theo @thm:expf-range. Hai nghiệm khác nhau cho hai số $x$ khác nhau, vì $x \mapsto b^x$ là một hàm số.
:::

Vậy phương trình có nhiều nhất hai nghiệm, bằng số nghiệm dương của phương trình bậc hai. Cũng ý tưởng đó đã giải các phương trình trùng phương của S15 với $u = x^2$ (@def:qf-biquadratic). Ở đó ta loại các nghiệm âm $u$ vì một bình phương không bao giờ âm. Ở đây ta loại chúng vì một lũy thừa $b^x$ không bao giờ âm hay bằng không.

::: example ex:xeq-reject
Giải $9^x - 3^x - 6 = 0$.

Với $u = 3^x$, phương trình là $u^2 - u - 6 = (u - 3)(u + 2) = 0$, nên $u = 3$ hoặc $u = -2$. Nghiệm $u = -2$ cho $3^x = -2$, phương trình này vô nghiệm. Nghiệm $u = 3$ cho $x = 1$. Vậy nghiệm duy nhất là $x = 1$. @fig:xeq-reject cho thấy vì sao nghiệm thứ hai bị mất.
:::

::: figure fig:xeq-reject {fig=s18-xeq-reject width=0.6}
Đường cong $u = 3^x$ cắt đường thẳng $u = 3$ một lần, tại $x = 1$. Nó không bao giờ cắt đường thẳng $u = -2$, vì mọi giá trị của $3^x$ đều dương.
:::

::: pitfall pit:xeq-stop-at-u (Dừng lại ở $u$)
Ben giải $4^x - 6 \cdot 2^x + 8 = 0$ và viết “các nghiệm là 2 và 4”. Đó là các giá trị của $u = 2^x$, không phải của $x$. Thay $x = 4$ vào phương trình: $256 - 96 + 8 = 168$, không phải 0. Luôn kết thúc bằng các phương trình $2^x = 2$ và $2^x = 4$.
:::

## Những dạng ẩn giấu

Phép đặt ẩn phụ dùng được mỗi khi các lũy thừa viết được qua $b^x$ và bình phương của nó. Hãy tìm $b^{2x}$, tìm $b^{x + k} = b^k \cdot b^x$, và tìm $b^{-x} = \frac{1}{b^x}$.

::: example ex:xeq-shifted
Giải $2^{2x + 1} - 5 \cdot 2^x + 2 = 0$.

Vì $2^{2x + 1} = 2 \cdot \left(2^x\right)^2$, phép đặt $u = 2^x$ cho $2u^2 - 5u + 2 = (2u - 1)(u - 2) = 0$. Vậy $u = \frac{1}{2}$ hoặc $u = 2$, và $x = -1$ hoặc $x = 1$.
:::

::: example ex:xeq-reciprocal
Giải $e^x + e^{-x} = 4$.

Với $u = e^x$ ta có $e^{-x} = \frac{1}{u}$. Nhân phương trình $u + \frac{1}{u} = 4$ với $u > 0$: $u^2 - 4u + 1 = 0$. Công thức nghiệm cho $u = 2 + \sqrt{3}$ hoặc $u = 2 - \sqrt{3}$. Cả hai đều dương, vì $\sqrt{3} < 2$. Vậy có hai nghiệm, $x = \ln\left(2 + \sqrt{3}\right) \approx 1.317$ và $x = \ln\left(2 - \sqrt{3}\right) \approx -1.317$.

Hai nghiệm là hai số đối nhau, vì $\left(2 + \sqrt{3}\right)\left(2 - \sqrt{3}\right) = 1$. Đây không phải là ngẫu nhiên: vế trái không đổi khi thay $x$ bởi $-x$. @fig:xeq-symmetric cho thấy đường cong.
:::

::: figure fig:xeq-symmetric {fig=s18-xeq-symmetric width=0.65}
Đường cong $y = e^x + e^{-x}$ đối xứng qua trục $y$, với điểm thấp nhất tại $(0, 2)$. Đường thẳng $y = 4$ cắt nó tại $x \approx -1.317$ và $x \approx 1.317$.
:::

Biệt thức của phương trình bậc hai cho ta biết thêm. Với $e^x + e^{-x} = k$ ta được $u^2 - ku + 1 = 0$, với biệt thức $k^2 - 4$. Với $-2 < k < 2$, biệt thức âm, nên không có nghiệm thực $u$ nào. Với $k \le -2$ có các nghiệm thực, nhưng tích của chúng là $1$ và tổng của chúng là $k$, nên cả hai đều âm, mà $u = e^x$ không bao giờ âm. Vậy phương trình vô nghiệm khi $k < 2$. Điều này chứng minh rằng $e^x + e^{-x} \ge 2$ với mọi $x$, như @fig:xeq-symmetric cho thấy.

::: check chk:xeq-quadratic
1. Giải $4^x - 3 \cdot 2^x + 2 = 0$.
2. Giải $25^x + 5^x - 2 = 0$.
3. Giải $3^x + 3^{2 - x} = 10$.
4. Với những số $k$ nào thì $4^x - 2^x = k$ có đúng một nghiệm?
:::
