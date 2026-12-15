---
title: "Tách một hàm số"
source: content/S17-functions-and-graphs/05-composite-functions/04-fcomp-split.md
source_hash: "47f05656"
translator: agent
reviewed_by: ""
---

Cho đến giờ ta đã dựng một hàm hợp từ hai cỗ máy cho trước. Thường thì công việc đi theo chiều ngược lại. Ta nhìn thấy một công thức và nhận ra một dãy cỗ máy đơn giản bên trong nó. Cách nhìn này giúp vẽ đồ thị, tìm tập giá trị và giải phương trình.

## Hàm số bên trong và hàm số bên ngoài

Để tách một công thức, hãy hỏi: máy tính bỏ túi sẽ tính gì cuối cùng? Phép toán đó là hàm số bên ngoài, và biểu thức mà nó tác động lên là hàm số bên trong.

::: example ex:fcomp-split (Tìm các cỗ máy)
(a) Với $F(x) = (2x + 1)^5$, bước cuối cùng là lũy thừa bậc năm. Vậy $F = g \circ f$ với $f(x) = 2x + 1$ và $g(u) = u^5$.

(b) Với $G(x) = \sqrt{x^2 + 9}$, bước cuối cùng là lấy căn. Vậy $G = g \circ f$ với $f(x) = x^2 + 9$ và $g(u) = \sqrt u$.

(c) Với $H(x) = \frac{1}{(x - 3)^2}$ có ba bước: trừ đi 3, bình phương, và lấy nghịch đảo. Vậy $H = k \circ g \circ f$ với $f(x) = x - 3$, $g(u) = u^2$ và $k(v) = \frac1v$. Ta cũng có thể dùng hai cỗ máy: $f(x) = x - 3$ và $q(u) = \frac{1}{u^2}$.
:::

Một cách tách không phải là duy nhất. Phần (c) cho thấy hai cách tách của một hàm số. Cũng có một cách tách tầm thường $F = F \circ \mathrm{id}$, nhưng nó không giúp được gì. Một cách tách tốt dùng những cỗ máy mà ta biết rõ.

Các phép biến đổi kết hợp của Chương 2 có một mô tả ngắn gọn dưới dạng một cách tách. Cho $f$ là một hàm số, và cho $a \ne 0$, $b \ne 0$, $h$ và $k$ là các số.

::: proposition prop:fcomp-combined (Các phép biến đổi kết hợp như một dãy cỗ máy)
Đặt $B(x) = b(x - h)$ và $A(u) = au + k$. Khi đó $a f\big(b(x - h)\big) + k = (A \circ f \circ B)(x)$ với mọi $x$ mà $b(x - h)$ thuộc tập xác định của $f$.
:::

::: proof
Theo @thm:fcomp-assoc và @def:fcomp-composition, $(A \circ f \circ B)(x) = A\Big(f\big(B(x)\big)\Big) = A\Big(f\big(b(x - h)\big)\Big) = a f\big(b(x - h)\big) + k$. Tập xác định của $A \circ f \circ B$ chứa đúng các $x$ mà $B(x)$ thuộc tập xác định của $f$, vì $A$ và $B$ nhận mọi đầu vào thực.
:::

Vậy mỗi hàm số trong @thm:tr-combined là hàm số ban đầu $f$ với một cỗ máy bậc nhất đứng trước nó và một cỗ máy bậc nhất đứng sau nó. Cỗ máy $B$ trước $f$ dịch đồ thị sang ngang và kéo giãn nó theo chiều ngang. Cỗ máy $A$ sau $f$ dịch và kéo giãn nó theo chiều dọc.

## Giải phương trình bằng cách đặt ẩn phụ

Một phương trình có dạng $g(f(x)) = c$ được tách thành hai bước dễ hơn. Trước hết giải phương trình bên ngoài $g(u) = c$ để tìm $u$. Rồi giải các phương trình bên trong $f(x) = u$ với mỗi nghiệm $u$.

::: proposition prop:fcomp-solve (Giải bên ngoài, rồi bên trong)
Gọi $u_1, u_2, \dots, u_m$ là tất cả các nghiệm của $g(u) = c$. Một số $x$ thuộc tập xác định của $f$ là nghiệm của $g(f(x)) = c$ khi và chỉ khi $f(x) = u_i$ với một $i$ nào đó.
:::

::: proof
Cho $x$ thuộc tập xác định của $f$. Nếu $g(f(x)) = c$, thì số $u = f(x)$ là nghiệm của $g(u) = c$, nên $u$ là một trong các $u_i$. Ngược lại, nếu $f(x) = u_i$, thì $g(f(x)) = g(u_i) = c$.
:::

Các phương trình trùng phương của S15, Chương 8 (@def:qf-biquadratic) thuộc loại này, với hàm số bên trong $x^2$.

::: example ex:fcomp-biquadratic (Một phương trình trùng phương)
Giải $x^4 - 5x^2 + 4 = 0$.

Ở đây vế trái là $g(f(x))$ với $f(x) = x^2$ và $g(u) = u^2 - 5u + 4 = (u - 1)(u - 4)$. Phương trình bên ngoài $g(u) = 0$ có các nghiệm $u = 1$ và $u = 4$. Các phương trình bên trong $x^2 = 1$ và $x^2 = 4$ cho $x = \pm 1$ và $x = \pm 2$. Vậy có bốn nghiệm: $-2$, $-1$, 1 và 2.
:::

Hàm số bên trong có thể là bất kỳ hàm số nào. Khi cùng một biểu thức xuất hiện nhiều lần trong một phương trình, nó là một lựa chọn tốt cho hàm số bên trong.

::: example ex:fcomp-substitute (Một biểu thức lặp lại)
Giải $(x^2 - 2x)^2 - 2(x^2 - 2x) - 3 = 0$.

Biểu thức $x^2 - 2x$ xuất hiện hai lần. Đặt $f(x) = x^2 - 2x$ và $g(u) = u^2 - 2u - 3 = (u - 3)(u + 1)$. Phương trình bên ngoài cho $u = 3$ hoặc $u = -1$. @fig:fcomp-split cho thấy cả hai bước.

Phương trình bên trong $x^2 - 2x = 3$ cho $x^2 - 2x - 3 = 0$, tức là $(x - 3)(x + 1) = 0$. Vậy $x = 3$ hoặc $x = -1$. Phương trình bên trong $x^2 - 2x = -1$ cho $(x - 1)^2 = 0$, nên $x = 1$. Các nghiệm là $-1$, 1 và 3. Nếu ta khai triển phương trình, ta được một phương trình bậc 4. Cách tách tránh được điều đó.
:::

::: figure fig:fcomp-split {fig=s17-fcomp-split width=1}
(a) Hàm số bên ngoài $g(u) = u^2 - 2u - 3$ có các nghiệm $u = -1$ và $u = 3$. (b) Hàm số bên trong $f(x) = x^2 - 2x$ cắt đường thẳng $y = 3$ tại $x = -1$ và $x = 3$, và tiếp xúc với đường thẳng $y = -1$ tại $x = 1$.
:::

::: pitfall pit:fcomp-inner-range (Một nghiệm của phương trình bên ngoài có thể nằm ngoài tầm với)
Giải $x^4 + 3x^2 - 4 = 0$. Với $u = x^2$, phương trình bên ngoài là $u^2 + 3u - 4 = (u + 4)(u - 1) = 0$, nên $u = -4$ hoặc $u = 1$. Phương trình bên trong $x^2 = -4$ không có nghiệm thực, vì tập giá trị của $x^2$ là $[0, \infty)$. Chỉ có $x^2 = 1$ cho nghiệm, $x = \pm 1$. Một nghiệm của phương trình bên ngoài chỉ có ích khi nó nằm trong tập giá trị của hàm số bên trong.
:::

::: check chk:fcomp-split
1. Viết $\sqrt{3x - 2}$, $(x^2 + 1)^3$ và $\frac{2}{x + 5}$ dưới dạng $g \circ f$.
2. Viết $-2(x + 1)^2 + 3$ dưới dạng $A \circ f \circ B$ với $f(x) = x^2$ và $A$, $B$ là các hàm số bậc nhất.
3. Giải $x^4 - 10x^2 + 9 = 0$ và $x^4 + x^2 - 2 = 0$.
:::
