---
title: "Phép lặp và điểm bất động"
source: content/S17-functions-and-graphs/05-composite-functions/05-fcomp-iterate.md
source_hash: "2cbcef88"
translator: agent
reviewed_by: ""
---

Một cỗ máy có thể đứng thành một dãy với các bản sao của chính nó. Khi đó đầu ra của mỗi bản sao đi vào bản sao tiếp theo. Máy tính bỏ túi cho thấy điều này: gõ một số và bấm nút căn bậc hai lặp đi lặp lại. Trong mục này ta nghiên cứu những dãy như vậy.

## Phép lặp

::: definition def:fcomp-iterate (Phép lặp)
Cho $f$ là một hàm số. Đặt $f^1 = f$, và với mỗi $n \ge 1$ đặt $f^{n + 1} = f \circ f^n$. Hàm số $f^n$ là phép lặp thứ $n$ của $f$. Ta cũng đặt $f^0 = \mathrm{id}$.
:::

Vậy $f^2 = f \circ f$ và $f^3 = f \circ f \circ f$, và $f^n(x)$ là kết quả của $n$ lần chạy cỗ máy $f$ trên đầu vào $x$. Các giá trị của các **phép lặp** của $f$ tại một giá trị ban đầu $x_0$ tạo thành một danh sách $x_0, x_1, x_2, \dots$ với $x_{n + 1} = f(x_n)$. Khi đó $x_n = f^n(x_0)$.

::: example ex:fcomp-iterates (Phép lặp của một hàm số bậc nhất)
Cho $f(x) = 2x + 1$. Khi đó $f^2(x) = 2(2x + 1) + 1 = 4x + 3$ và $f^3(x) = 2(4x + 3) + 1 = 8x + 7$. Từ $x_0 = 0$ các giá trị lặp là $0, 1, 3, 7, 15, \dots$ Mỗi giá trị nhỏ hơn một lũy thừa của 2 đúng 1 đơn vị: $f^n(0) = 2^n - 1$.
:::

::: pitfall pit:fcomp-iterate-power (Phép lặp không phải là lũy thừa)
Trong cuốn sách này $f^2(x)$ có nghĩa là $f(f(x))$. Nó không có nghĩa là $\big(f(x)\big)^2$. Với $f(x) = 2x + 1$, $f^2(x) = 4x + 3$, nhưng $\big(f(x)\big)^2 = 4x^2 + 4x + 1$. Tại $x = 1$, giá trị thứ nhất là 7 và giá trị thứ hai là 9. Một số sách dùng $f^2$ để chỉ bình phương của $f$ trong những trường hợp đặc biệt. Ta luôn viết bình phương với dấu ngoặc.
:::

## Điểm bất động

::: definition def:fcomp-fixed (Điểm bất động)
Một số $p$ thuộc tập xác định của $f$ là một điểm bất động của $f$ khi $f(p) = p$.
:::

Các **điểm bất động** của $f$ là những đầu vào mà cỗ máy không thay đổi. Nếu $p$ là một điểm bất động, thì $f^2(p) = f(f(p)) = f(p) = p$, và tương tự $f^n(p) = p$ với mọi $n$. Vậy các giá trị lặp từ một điểm bất động đứng yên ở đó.

::: proposition prop:fcomp-fixed-graph (Điểm bất động trên đồ thị)
Một số $p$ là một điểm bất động của $f$ khi và chỉ khi điểm $(p, p)$ nằm trên đồ thị của $f$. Vậy các điểm bất động của $f$ là các tọa độ thứ nhất của những điểm mà đồ thị của $f$ cắt đường thẳng $y = x$.
:::

::: proof
Điểm $(p, p)$ nằm trên đồ thị của $f$ khi và chỉ khi $p$ thuộc tập xác định của $f$ và $f(p) = p$. Các điểm của đường thẳng $y = x$ chính là các điểm $(p, p)$.
:::

Để tìm điểm bất động bằng đại số, hãy giải phương trình $f(x) = x$. Với $f(x) = x^2$, phương trình cho $x^2 - x = 0$, nên các điểm bất động là 0 và 1. Với $f(x) = x + 1$, không có điểm bất động nào: đường thẳng $y = x + 1$ song song với $y = x$.

## Phép lặp của một hàm số bậc nhất

Với các hàm số bậc nhất, ta có thể viết mọi phép lặp bằng một công thức. Điểm bất động là tâm của công thức.

::: theorem thm:fcomp-linear-iterate (Phép lặp của một hàm số bậc nhất)
Cho $f(x) = ax + b$ với $a \ne 1$, và đặt $p = \frac{b}{1 - a}$. Khi đó $p$ là điểm bất động duy nhất của $f$, và với mọi $x$ và mọi $n \ge 1$,
$$ f^n(x) - p = a^n (x - p). $$
:::

::: proof
Phương trình $ax + b = x$ giống với $(1 - a)x = b$. Vì $a \ne 1$, nó có đúng một nghiệm, $x = \frac{b}{1 - a} = p$. Vậy $p$ là điểm bất động duy nhất, và $ap + b = p$.

Bây giờ trừ $p = ap + b$ khỏi $f(x) = ax + b$. Ta được $f(x) - p = a(x - p)$ với mọi $x$, đó là công thức với $n = 1$. Giả sử công thức đúng với một $n \ge 1$ nào đó. Áp dụng trường hợp $n = 1$ cho số $f^n(x)$:
$$ f^{n + 1}(x) - p = f\big(f^n(x)\big) - p = a\big(f^n(x) - p\big) = a \cdot a^n (x - p) = a^{n + 1}(x - p). $$
Vậy công thức đúng với $n + 1$. Theo quy nạp, nó đúng với mọi $n \ge 1$.
:::

Định lí nói rằng mỗi lần chạy $f$ nhân khoảng cách tới $p$ với $|a|$. Với $|a| < 1$, khoảng cách co lại, và các giá trị lặp ngày càng gần $p$. Với $|a| > 1$, khoảng cách tăng lên, và các giá trị lặp đi ra xa $p$, trừ khi chúng bắt đầu tại $p$. Với $a < 0$, dấu của $x_n - p$ đổi ở mỗi bước, nên các giá trị lặp nhảy từ một phía của $p$ sang phía kia. @ex:fcomp-iterates có $a = 2$ và $p = -1$, và thật vậy $f^n(0) + 1 = 2^n$.

::: example ex:fcomp-tank (Một bể nước)
Một bể chứa 100 lít nước. Mỗi ngày một nửa lượng nước được dùng, rồi 10 lít được đổ thêm vào. Sau $n$ ngày trong bể có bao nhiêu nước?

Lượng nước $w$ tính bằng lít thay đổi theo cỗ máy $f(w) = \frac w2 + 10$. Ở đây $a = \frac12$ và $b = 10$, nên $p = \frac{10}{1/2} = 20$. Theo @thm:fcomp-linear-iterate, $f^n(100) - 20 = \frac{80}{2^n}$, nên sau $n$ ngày bể chứa $20 + \frac{80}{2^n}$ lít. Các lượng nước là 60, 40, 30, 25, 22.5, và cứ thế tiếp tục. Về lâu dài, bể chứa khoảng 20 lít. Một bể có 20 lít thì giữ nguyên ở 20: nó dùng 10 lít và nhận lại 10 lít.
:::

## Sơ đồ mạng nhện

Một sơ đồ mạng nhện cho thấy các giá trị lặp trên đồ thị. Vẽ đồ thị của $f$ và đường thẳng $y = x$. Bắt đầu tại điểm $(x_0, x_0)$ trên đường thẳng. Đi theo chiều dọc tới đồ thị của $f$; ta được điểm $(x_0, x_1)$, vì $x_1 = f(x_0)$. Đi theo chiều ngang tới đường thẳng $y = x$; ta được $(x_1, x_1)$. Lặp lại: theo chiều dọc tới đồ thị, theo chiều ngang tới đường thẳng. @fig:fcomp-cobweb cho thấy hai đường đi như vậy.

::: figure fig:fcomp-cobweb {fig=s17-fcomp-cobweb width=0.7}
Sơ đồ mạng nhện của $f(x) = \frac x2 + 1$, với đường thẳng $y = x$ (nét chấm). Từ $x_0 = 6$ các giá trị lặp là $6, 4, 3, 2.5, \dots$, và từ $x_0 = -2$ chúng là $-2, 0, 1, 1.5, \dots$ Cả hai đường đi đều tiến gần tới điểm bất động $(2, 2)$.
:::

Ở đó hàm số là $f(x) = \frac x2 + 1$, với điểm bất động $p = 2$. Các bước của đường đi ngày càng ngắn hơn, vì mỗi bước nhân khoảng cách tới 2 với $\frac12$. @fig:fcomp-away cho thấy hai trường hợp khác. Trong hình (a), $f(x) = 2x - 2$ có điểm bất động 2, và đường đi từ 2.5 đi ra xa. Trong hình (b), $f(x) = -\frac x2 + 3$ có điểm bất động 2, và đường đi từ 4 nhảy từ phía này sang phía kia và tiến gần tới 2 theo một đường xoắn ốc vuông.

::: figure fig:fcomp-away {fig=s17-fcomp-away width=1}
(a) $f(x) = 2x - 2$: từ $x_0 = 2.5$ các giá trị lặp $2.5, 3, 4, 6$ đi ra xa điểm bất động 2. (b) $f(x) = -\frac x2 + 3$: từ $x_0 = 4$ các giá trị lặp $4, 1, 2.5, 1.75, 2.125, \dots$ luân phiên ở hai phía của điểm bất động 2 và tiến gần tới nó.
:::

## Một cỗ máy tìm căn

Phép lặp có thể tính toán các số. Lấy $f(x) = \frac12\left(x + \frac2x\right)$ với $x > 0$. Một điểm bất động thỏa mãn $x = \frac12\left(x + \frac2x\right)$, nên $2x = x + \frac2x$, $x = \frac2x$ và $x^2 = 2$. Điểm bất động dương duy nhất là $\sqrt 2$. Từ $x_0 = 1$ các giá trị lặp là
$$ 1, \quad 1.5, \quad 1.41666\dots, \quad 1.4142156\dots, \quad 1.41421356\dots $$
và số cuối cùng trùng với $\sqrt 2 = 1.41421356\dots$ ở mọi chữ số được viết ra. Ở đây $f$ không phải là hàm số bậc nhất, nhưng các giá trị lặp tiến gần tới điểm bất động rất nhanh. Trong @exr:fcomp-heron bạn giải thích tại sao.

::: check chk:fcomp-iterate
1. Cho $f(x) = 3 - x$. Tìm $f^2(x)$ và $f^{100}(5)$.
2. Tìm các điểm bất động của $f(x) = x^2 - 6$ và của $f(x) = \frac x4 + 3$.
3. Cho $f(x) = \frac x3 + 2$. Tìm điểm bất động $p$ và một công thức cho $f^n(0)$.
:::
