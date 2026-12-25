---
title: "Một dây đàn được gảy"
source: content/N9-partial-differential-equations/06-wave-equation/01-pwv-opening.md
source_hash: "6fad9bcd"
translator: agent
reviewed_by: ""
---

## Phương trình

Một dây nằm dọc trục $x$ dưới lực căng $\tau$ và có khối lượng $\rho$ trên một đơn vị chiều dài. Gọi $u(x, t)$ là độ lệch của dây theo phương vuông góc với trục. Phần dây bên phải điểm $x$ kéo với lực $\tau$ theo hướng của dây. Khi độ dốc nhỏ, thành phần vuông góc với trục của lực này xấp xỉ bằng $\tau u_x$. Một đoạn $[x, x + \ell]$ có khối lượng $\rho\ell$, và định luật Newton cho
$$ \rho \ell \, u_{tt} \approx \tau u_x(x + \ell, t) - \tau u_x(x, t) . $$
Chia cho $\ell$ và cho $\ell \to 0$. Kết quả là phương trình sóng một chiều, như trong @eq:pcl-wave:
$$ u_{tt} = c^2 u_{xx} , \qquad c = \sqrt{\tau / \rho} . $$ {#eq:pwv-string}
Thương $\tau/\rho$ có đơn vị $\mathrm{m^2/s^2}$, nên $c$ là một tốc độ.

Phương trình có hai đạo hàm theo $t$. Vì vậy lúc đầu ta cho hai hàm, hình dạng $g$ và vận tốc $h$:
$$ u(x, 0) = g(x) , \qquad u_t(x, 0) = h(x) . $$ {#eq:pwv-data}
Một dây được gảy có $h = 0$. Búa của đàn piano cho $g = 0$ và một vận tốc $h$ tập trung gần một điểm.

## Hai thừa số

Cho $u$ thuộc lớp $C^2$. Các đạo hàm hỗn hợp $u_{xt}$ và $u_{tx}$ bằng nhau, nên
$$ (\partial_t - c \, \partial_x)(\partial_t + c \, \partial_x) u = u_{tt} - c^2 u_{xx} . $$ {#eq:pwv-factors}
Mỗi thừa số là một toán tử vận chuyển. Phương trình $v_t - cv_x = 0$ nói rằng $v$ là hằng trên các đường thẳng $x + ct = \text{hằng số}$, và $w_t + cw_x = 0$ nói rằng $w$ là hằng trên các đường thẳng $x - ct = \text{hằng số}$. Do đó với mọi $F$ và $G$ lớp $C^2$ trên $\mathbb{R}$, hàm
$$ u(x, t) = F(x + ct) + G(x - ct) $$ {#eq:pwv-two-waves}
là nghiệm của @eq:pwv-string. Sóng thứ nhất chạy sang trái với tốc độ $c$, sóng thứ hai chạy sang phải, và không sóng nào thay đổi hình dạng.

::: example ex:pwv-standing (Một sóng dừng)
Hai sóng bằng nhau chạy ngược chiều nhau có thể trông như không có gì di chuyển dọc theo dây. Theo công thức cộng
$$ \sin k(x + ct) + \sin k(x - ct) = 2 \sin kx \cos kct . $$
Các điểm có $\sin kx = 0$ đứng yên. Mọi điểm khác dao động với chu kỳ $\frac{2\pi}{kc}$. Với $k = \frac{\pi}{L}$, các điểm $0$ và $L$ đứng yên, và đây là một chuyển động của một dây dài $L$ với hai đầu cố định. Chu kỳ của nó là $\frac{2L}{c}$.

Âm thấp nhất của dây La trên đàn ghi ta có tần số $110 \, \mathrm{Hz}$, và dây dài $0.65 \, \mathrm{m}$. Vậy $c = 2 \cdot 0.65 \cdot 110 = 143$ mét mỗi giây.
:::

## Tốc độ bằng một

Trong $n$ chiều, phương trình sóng là $u_{tt} = c^2 \Delta u$. Ta có thể chọn đơn vị thời gian sao cho $c = 1$. Đặt $s = ct$ và $v(x, s) = u\big( x, \frac sc \big)$. Khi đó $v_s = \frac1c u_t$ và $v_{ss} = \frac{1}{c^2} u_{tt}$, nên
$$ v_{ss} = \Delta v , \qquad v(x, 0) = g(x) , \qquad v_s(x, 0) = \tfrac1c h(x) . $$ {#eq:pwv-scale}
Ngược lại, mỗi nghiệm $v$ của @eq:pwv-scale cho nghiệm $u(x, t) = v(x, ct)$ của phương trình với tốc độ $c$. Vậy một công thức cho tốc độ $1$ cho ta công thức cho tốc độ $c$: thay $t$ bằng $ct$ và $h$ bằng $\frac hc$. Khi số chiều bằng $1$, ta giữ $c$. Trong các chứng minh cho $\mathbb{R}^2$ và $\mathbb{R}^3$ ta lấy $c = 1$.

::: check chk:pwv-opening
1. Lực căng của một dây tăng lên bốn lần. Tốc độ $c$ thay đổi ra sao, và chu kỳ của sóng dừng trong @ex:pwv-standing thay đổi ra sao?
2. Hàm nào trong các hàm $(x - ct)^3$, $x^2 + c^2t^2$, $\sin x \sin t$ là nghiệm của @eq:pwv-string với mọi $c > 0$?
3. Trong $\mathbb{R}^3$, hàm $v = s$ là nghiệm của $v_{ss} = \Delta v$ với $v = 0$ và $v_s = 1$ tại $s = 0$. Hàm này cho nghiệm nào của phương trình với tốc độ $c$, và $h$ bằng bao nhiêu?
:::
