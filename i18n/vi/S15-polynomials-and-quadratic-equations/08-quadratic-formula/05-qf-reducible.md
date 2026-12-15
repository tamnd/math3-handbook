---
title: "Các phương trình trở thành phương trình bậc hai"
source: content/S15-polynomials-and-quadratic-equations/08-quadratic-formula/05-qf-reducible.md
source_hash: "38695178"
translator: agent
reviewed_by: ""
---

Một số phương trình không phải là phương trình bậc hai, nhưng một chữ mới làm cho chúng thành phương trình bậc hai. Ta giải phương trình bậc hai theo chữ mới, rồi quay lại $x$. Mỗi bước quay lại có thể cho hai nghiệm, một nghiệm hoặc không có nghiệm nào, nên ở cuối ta phải cẩn thận.

## Phương trình trùng phương

Phương trình $x^4 - 5x^2 + 4 = 0$ có bậc 4. Nhưng nó chỉ có các lũy thừa bậc chẵn của $x$, và $x^4 = \left(x^2\right)^2$. Vậy nó là một phương trình bậc hai theo $x^2$.

::: definition def:qf-biquadratic (Phương trình trùng phương)
Một **phương trình trùng phương** là một phương trình $ax^4 + bx^2 + c = 0$ với các số $a$, $b$, $c$ và $a \ne 0$.
:::

Để giải nó, đặt $t = x^2$. Khi đó $ax^4 + bx^2 + c = at^2 + bt + c$. Giải $at^2 + bt + c = 0$ để tìm $t$. Sau đó, với mỗi nghiệm $t$, giải $x^2 = t$: nó cho hai giá trị của $x$ nếu $t > 0$, một giá trị nếu $t = 0$, và không có giá trị nào nếu $t < 0$.

::: example ex:qf-biquadratic
Giải $x^4 - 5x^2 + 4 = 0$.

Đặt $t = x^2$: $t^2 - 5t + 4 = 0$, tức là $(t - 1)(t - 4) = 0$. Vậy $t = 1$ hoặc $t = 4$.

Từ $x^2 = 1$: $x = 1$ hoặc $x = -1$. Từ $x^2 = 4$: $x = 2$ hoặc $x = -2$. Phương trình có bốn nghiệm: $-2$, $-1$, $1$, $2$ (@fig:qf-biquadratic).
:::

::: figure fig:qf-biquadratic {fig=s15-qf-biquadratic width=0.8}
Đồ thị của $y = x^4 - 5x^2 + 4$. Nó cắt trục $x$ tại $-2$, $-1$, $1$ và $2$. Đồ thị đối xứng qua trục $y$, vì $x$ và $-x$ cho cùng một giá trị $x^2$.
:::

Các nghiệm đi thành từng cặp $\pm x$, vì trong phương trình chỉ có $x^2$.

::: example ex:qf-biquadratic-reject
Giải $x^4 + 3x^2 - 4 = 0$.

Đặt $t = x^2$: $t^2 + 3t - 4 = 0$, tức là $(t - 1)(t + 4) = 0$. Vậy $t = 1$ hoặc $t = -4$.

Từ $x^2 = 1$: $x = \pm 1$. Phương trình $x^2 = -4$ không có nghiệm, vì một bình phương không bao giờ âm. Vậy phương trình có hai nghiệm $1$ và $-1$.
:::

::: example ex:qf-biquadratic-none
Giải $x^4 + 5x^2 + 6 = 0$.

Đặt $t = x^2$: $t^2 + 5t + 6 = 0$, nên $t = -2$ hoặc $t = -3$. Cả hai đều âm, nên không có $x$ nào. Phương trình không có nghiệm.

Ta có thể thấy ngay điều này: $x^4 \ge 0$ và $5x^2 \ge 0$, nên vế trái ít nhất bằng 6.
:::

::: pitfall pit:qf-stop-at-t
Các nghiệm của phương trình theo $t$ không phải là đáp số. Câu hỏi yêu cầu tìm $x$. Trong @ex:qf-biquadratic, đáp số “$t = 1$ hoặc $t = 4$” mới chỉ là một nửa công việc.
:::

Một phương trình trùng phương có thể có 0, 1, 2, 3 hoặc 4 nghiệm. Ví dụ, $x^4 - x^2 = 0$ cho $t = 0$ hoặc $t = 1$, và do đó có ba nghiệm $0$, $1$, $-1$. Còn $x^4 + x^2 = 0$ cho $t = 0$ hoặc $t = -1$, và do đó có một nghiệm $0$.

## Các phép đặt ẩn phụ khác

Cùng ý tưởng này dùng được mỗi khi một biểu thức xuất hiện trong phương trình dưới dạng chính nó và dưới dạng bình phương của nó.

::: example ex:qf-substitution
Giải $\left(x^2 + x\right)^2 - 8\left(x^2 + x\right) + 12 = 0$.

Đặt $t = x^2 + x$: $t^2 - 8t + 12 = 0$, tức là $(t - 2)(t - 6) = 0$.

Từ $x^2 + x = 2$: $x^2 + x - 2 = 0$, nên $(x - 1)(x + 2) = 0$, và $x = 1$ hoặc $x = -2$.

Từ $x^2 + x = 6$: $x^2 + x - 6 = 0$, nên $(x - 2)(x + 3) = 0$, và $x = 2$ hoặc $x = -3$.

Các nghiệm là $-3$, $-2$, $1$, $2$.
:::

Nếu khai triển các biểu thức trong ngoặc, ta sẽ được một phương trình bậc 4 với mọi lũy thừa của $x$. Phép đặt ẩn phụ tránh được điều đó.

::: example ex:qf-root-substitution
Giải $x - 5\sqrt{x} + 6 = 0$.

Căn $\sqrt{x}$ cần $x \ge 0$. Đặt $t = \sqrt{x} \ge 0$, nên $x = t^2$: $t^2 - 5t + 6 = 0$, và $t = 2$ hoặc $t = 3$. Cả hai đều không nhỏ hơn 0. Từ $\sqrt{x} = 2$: $x = 4$. Từ $\sqrt{x} = 3$: $x = 9$.

Thử lại: $4 - 5 \cdot 2 + 6 = 0$ và $9 - 5 \cdot 3 + 6 = 0$.
:::

## Phương trình chứa phân thức

::: example ex:qf-fraction
Giải $x + \dfrac{6}{x} = 5$.

Phân thức cần $x \ne 0$. Nhân cả hai vế với $x$: $x^2 + 6 = 5x$, tức là $x^2 - 5x + 6 = 0$. Vậy $x = 2$ hoặc $x = 3$. Không số nào bằng 0, nên cả hai đều là nghiệm. Thử lại: $2 + 3 = 5$ và $3 + 2 = 5$. @fig:qf-fraction cho thấy hai nghiệm là các giao điểm.
:::

::: figure fig:qf-fraction {fig=s15-qf-fraction width=0.75}
Đồ thị của $y = x + \frac{6}{x}$ với $x > 0$, và đường thẳng $y = 5$. Chúng gặp nhau tại $x = 2$ và $x = 3$, các nghiệm của $x + \frac{6}{x} = 5$. Điểm thấp nhất của đường cong ở $x = \sqrt{6}$, với $y = 2\sqrt{6} \approx 4.9$.
:::

Nhân với $x$ là một bước an toàn chỉ khi $x \ne 0$. Khi mẫu số chứa $x$, một nghiệm của phương trình mới có thể làm cho mẫu số cũ bằng 0. Số đó không phải là nghiệm của phương trình cũ.

::: example ex:qf-fraction-false
Giải $\dfrac{x^2}{x - 1} = \dfrac{1}{x - 1}$.

Các phân thức cần $x \ne 1$. Nhân với $x - 1$: $x^2 = 1$, nên $x = 1$ hoặc $x = -1$. Nhưng $x = 1$ làm cho mẫu số bằng 0, nên nó không phải là nghiệm. Nghiệm duy nhất là $x = -1$.

Thử lại: $\frac{1}{-2} = \frac{1}{-2}$.
:::

::: pitfall pit:qf-domain-first
Hãy viết ra các giá trị bị loại trừ trước khi nhân. Ở cuối, hãy bỏ đi mọi giá trị thử bị loại trừ. Nếu quên bước kiểm tra này, ta sẽ có một “nghiệm” làm cho một mẫu số bằng 0.
:::

## Phương trình chứa căn bậc hai

::: example ex:qf-root-equation
Giải $x = \sqrt{x + 6}$.

Bình phương hai vế: $x^2 = x + 6$, nên $x^2 - x - 6 = 0$, và $(x - 3)(x + 2) = 0$. Các giá trị thử là $3$ và $-2$.

Thử lại $x = 3$: $\sqrt{9} = 3$. Nó là một nghiệm. Thử lại $x = -2$: $\sqrt{4} = 2$, không phải $-2$. Nó không phải là nghiệm. Nghiệm duy nhất là $x = 3$.
:::

Số $-2$ đến từ đâu? Theo @prop:zp-squaring, $x^2 = \left(\sqrt{x + 6}\right)^2$ đúng khi và chỉ khi $x = \sqrt{x + 6}$ hoặc $x = -\sqrt{x + 6}$. Số $-2$ là nghiệm của phương trình thứ hai: $-\sqrt{4} = -2$. @fig:qf-root-curve cho thấy đường thẳng $y = x$ và hai đường cong $y = \sqrt{x + 6}$ và $y = -\sqrt{x + 6}$.

::: figure fig:qf-root-curve {fig=s15-qf-root-curve width=0.75}
Đường thẳng $y = x$ gặp đường cong phía trên $y = \sqrt{x + 6}$ tại $(3, 3)$ và đường cong phía dưới $y = -\sqrt{x + 6}$ tại $(-2, -2)$. Sau khi bình phương, phương trình không phân biệt được hai đường cong, nên nó cho cả hai điểm. Chỉ điểm thứ nhất cho một nghiệm của $x = \sqrt{x + 6}$.
:::

::: pitfall pit:qf-no-check
Sau khi bình phương, việc thử lại không phải là tùy chọn: nó là một phần của lời giải. Một căn bậc hai không bao giờ âm, nên một giá trị thử làm cho vế kia âm không bao giờ là nghiệm.
:::

::: check chk:qf-reducible
1. Giải: (a) $x^4 - 13x^2 + 36 = 0$ (b) $x^4 - 2x^2 - 8 = 0$ (c) $2x^4 + 7x^2 + 3 = 0$.
2. Giải $x - \dfrac{12}{x} = 1$.
3. Giải $x + 2 = \sqrt{4x + 13}$, và thử lại cả hai giá trị thử.
4. Cho một phương trình trùng phương có đúng các nghiệm $-3$ và $3$.
:::
