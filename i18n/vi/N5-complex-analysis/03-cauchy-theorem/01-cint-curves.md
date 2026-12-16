---
title: Đường cong trong mặt phẳng
source: content/N5-complex-analysis/03-cauchy-theorem/01-cint-curves.md
source_hash: "419598f9"
translator: agent
reviewed_by: ""
---

N2, Chương 12 lấy tích phân các trường vectơ dọc mỗi [[piecewise-smooth-curve|đường cong trơn từng khúc]] trong $\mathbb{R}^n$. Trong chương này mặt phẳng là $\mathbb{C}$, và một đường cong là một hàm biến thực nhận giá trị phức. Mục này cố định ký hiệu và các phép toán trên đường cong mà các mục sau dùng.

## Đường cong như hàm phức

Một đường cong trong $\mathbb{C}$ là một ánh xạ liên tục $\gamma \colon [a, b] \to \mathbb{C}$. Ta viết $\gamma(t) = x(t) + i y(t)$ với các hàm thực $x$ và $y$, sao cho $\gamma$ là đường cong $t \mapsto (x(t), y(t))$ của $\mathbb{R}^2$. Đường cong thuộc lớp $C^1$ khi $x$ và $y$ thuộc lớp đó, và khi ấy đạo hàm của nó là
$$ \gamma'(t) = x'(t) + i y'(t) = \lim_{h \to 0} \frac{\gamma(t + h) - \gamma(t)}{h} , $$ {#eq:cint-curve-derivative}
với $h$ thực. Đó là vectơ vận tốc của N2, viết dưới dạng một số phức. Đường cong trơn từng khúc khi có một phân hoạch $a = t_0 < t_1 < \dots < t_k = b$ sao cho $\gamma$ thuộc lớp $C^1$ trên mỗi $[t_{j-1}, t_j]$, với các đạo hàm một phía tại các đầu mút (@def:piecewise-smooth-curve). Nó là một [[closed-curve|đường cong đóng]] khi $\gamma(a) = \gamma(b)$. Ảnh $\gamma([a, b])$ là vết của $\gamma$, và ta viết nó là $\gamma^*$. Theo @thm:mcont-compact-image vết là một tập compact.

Từ đây trở đi, một đường cong là trơn từng khúc trừ khi ta nói khác. Các quy tắc đạo hàm của hàm biến thực nhận giá trị phức là các quy tắc của hàm thực, áp dụng cho phần thực và phần ảo. Quy tắc tích đúng, và quy tắc dây chuyền $\frac{d}{dt} F(\gamma(t)) = F'(\gamma(t)) \gamma'(t)$ cũng đúng với một hàm $F$ có đạo hàm phức tại $\gamma(t)$, với chứng minh của N1.

Bốn đường cong được dùng đi dùng lại.

- Đoạn thẳng $[z_0, z_1]$ là $\gamma(t) = z_0 + t(z_1 - z_0)$ với $0 \le t \le 1$, với $\gamma'(t) = z_1 - z_0$.
- Đường tròn $C(c, r)$ với tâm $c$ và bán kính $r > 0$ là $\gamma(t) = c + r e^{it}$ với $0 \le t \le 2\pi$, đi một lần ngược chiều kim đồng hồ. Ở đây $e^{it} = \cos t + i \sin t$, và $\gamma'(t) = i r e^{it}$ theo Chương 2.
- Đường gấp khúc $[z_0, z_1, \dots, z_m]$ đi lần lượt dọc các đoạn $[z_{j-1}, z_j]$. Nó đóng khi $z_m = z_0$.
- Biên $\partial T$ của một tam giác $T$ với các đỉnh $z_0, z_1, z_2$ là đường gấp khúc đóng $[z_0, z_1, z_2, z_0]$.

Tam giác ở đây là một tập đóng, bao lồi của ba đỉnh của nó, nên nó chứa cả phần trong lẫn biên của nó. Hướng của $\partial T$ phụ thuộc vào thứ tự các đỉnh, và một thay đổi thứ tự có thể đảo ngược nó.

## Đường cong ngược và đường cong nối

Đường cong ngược của $\gamma \colon [a, b] \to \mathbb{C}$ là $-\gamma$, với $(-\gamma)(t) = \gamma(a + b - t)$. Nó có cùng vết và đi theo chiều kia. Nếu $\gamma_1$ kết thúc tại nơi $\gamma_2$ bắt đầu, đường cong nối $\gamma_1 + \gamma_2$ đi dọc $\gamma_1$ rồi dọc $\gamma_2$, như trong N2. @fig:cint-curves vẽ cả hai phép toán.

::: figure fig:cint-curves {fig=n5-cint-curves width=1}
(a) Đoạn thẳng $\gamma_1 = [0, 2]$ và nửa trên của đường tròn $C(1, 1)$ từ $2$ tới $0$, gọi là $\gamma_2$. Nối lại, chúng tạo thành đường cong đóng $\gamma_1 + \gamma_2$, có độ dài $2 + \pi \approx 5.142$. (b) Cùng cung tròn đó và đường ngược $-\gamma_2$ của nó, đi từ $0$ tới $2$ trên cùng vết. Đường ngược được vẽ hơi lệch vào bên trong cung, để có thể thấy cả hai.
:::

Với các đường cong đóng ta cũng cho phép các tổng hình thức như $\gamma_1 + \gamma_2$ khi $\gamma_1$ và $\gamma_2$ không gặp nhau. Các chu trình của @sec:cint-general cho các tổng này một ý nghĩa. Cho tới lúc đó, một tổng các đường cong là một đường cong nối.

## Tham số hóa lại

Cho $\varphi \colon [c, d] \to [a, b]$ là một song ánh thuộc lớp $C^1$ với $\varphi' > 0$. Khi đó $\gamma \circ \varphi$ là một phép tham số hóa lại của $\gamma$. Nó đi qua cùng các điểm theo cùng thứ tự, với một tốc độ khác. Ví dụ, $C(0, 1)$ là $e^{it}$ trên $[0, 2\pi]$, và $e^{2\pi i s}$ trên $[0, 1]$ là một phép tham số hóa lại của nó, với $\varphi(s) = 2\pi s$. Khi $\varphi' < 0$ đường cong hợp đi theo chiều kia, và nó là một phép tham số hóa lại của $-\gamma$.

Đường cong $e^{2it}$ trên $[0, 2\pi]$ không phải là một phép tham số hóa lại của $C(0, 1)$. Nó đi quanh đường tròn hai lần, và chỉ số của @sec:cint-index phân biệt hai đường cong này.

## Độ dài

Độ dài của một đường cong trơn từng khúc là
$$ L(\gamma) = \int_a^b |\gamma'(t)| \, dt = \sum_{j=1}^{k} \int_{t_{j-1}}^{t_j} \sqrt{x'(t)^2 + y'(t)^2} \, dt , $$ {#eq:cint-length}
tức là [[arc-length|độ dài cung]] của N2. Đoạn thẳng $[z_0, z_1]$ có độ dài $|z_1 - z_0|$, và đường tròn $C(c, r)$ có độ dài $\int_0^{2\pi} |i r e^{it}| \, dt = 2\pi r$. Độ dài của một đường gấp khúc là tổng độ dài các đoạn của nó.

Một phép tham số hóa lại không làm thay đổi độ dài, nhờ phép đổi biến $t = \varphi(s)$. Đường cong ngược có cùng độ dài, và $L(\gamma_1 + \gamma_2) = L(\gamma_1) + L(\gamma_2)$.

::: check chk:cint-curves
1. Viết đoạn thẳng từ $1$ tới $i$ và đường tròn bán kính $2$ quanh $-1$ dưới dạng hàm của $t$, và tính đạo hàm của chúng.
2. $\gamma(t) = e^{-it}$ trên $[0, 2\pi]$ là một phép tham số hóa lại của $C(0, 1)$ hay của $-C(0, 1)$?
3. Tìm độ dài biên của tam giác với các đỉnh $0$, $3$ và $4i$.
:::
