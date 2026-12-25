---
title: "Thời gian giữa hai lần lật"
source: content/C8-classical-mechanics/06-rigid-bodies/06-rigb-quadrature.md
source_hash: "e96d0800"
translator: agent
reviewed_by: ""
---

Hai tích phân của ba phương trình để lại một phương trình với một ẩn. Nó cho biết cuốn sách chờ bao lâu trước khi lật.

## Một phương trình cho thành phần giữa

Cho $I_1 < I_2 < I_3$. Khử $\Omega_3$ khỏi @eq:rigb-integrals, rồi khử $\Omega_1$:
$$ \begin{aligned} I_1(I_3 - I_1)\Omega_1^2 &= 2EI_3 - \lvert\mathbf{M}\rvert^2 - I_2(I_3 - I_2)\Omega_2^2 , \\ I_3(I_3 - I_1)\Omega_3^2 &= \lvert\mathbf{M}\rvert^2 - 2EI_1 - I_2(I_2 - I_1)\Omega_2^2 . \end{aligned} $$ {#eq:rigb-eliminate}
Định nghĩa $A, B \ge 0$ bởi
$$ A^2 = \frac{2EI_3 - \lvert\mathbf{M}\rvert^2}{I_2(I_3 - I_2)} , \qquad B^2 = \frac{\lvert\mathbf{M}\rvert^2 - 2EI_1}{I_2(I_2 - I_1)} . $$ {#eq:rigb-ab}
Vậy $\Omega_1 = 0$ ở nơi $\lvert\Omega_2\rvert = A$, và $\Omega_3 = 0$ ở nơi $\lvert\Omega_2\rvert = B$. Phương trình thứ hai của @eq:rigb-euler-components, bình phương lên, trở thành
$$ \Omega_2'^2 = \sigma^2(A^2 - \Omega_2^2)(B^2 - \Omega_2^2) $$ {#eq:rigb-quadrature-ode}
với $\sigma$ của @eq:rigb-rate. Hơn nữa $A^2 - B^2$ có dấu của $2EI_2 - \lvert\mathbf{M}\rvert^2$, vì
$$ A^2 - B^2 = \frac{(I_3 - I_1)(2EI_2 - \lvert\mathbf{M}\rvert^2)}{I_2(I_3 - I_2)(I_2 - I_1)} . $$ {#eq:rigb-difference}

::: proposition prop:rigb-quadrature (Thành phần giữa như một tích phân eliptic)
Cho $I_1 < I_2 < I_3$, và cho $\boldsymbol{\Omega}$ là một nghiệm có $A, B > 0$.

1. Nếu $A \ne B$, đặt $a$ là số nhỏ hơn và $b$ là số lớn hơn trong hai số. Khi đó $\Omega_2$ dao động giữa $-a$ và $a$. Nó đơn điệu giữa hai điểm quay lại liên tiếp, và thời gian giữa chúng là
$$ T_f = \int_{-a}^{a}\frac{dx}{\sigma\sqrt{(b^2 - x^2)(a^2 - x^2)}} = \frac{2}{\sigma b}\,K\!\Bigl(\frac ab\Bigr) . $$ {#eq:rigb-flip-time}
Nghiệm có chu kỳ $2T_f$.
2. Nếu $A = B$, tức là $\lvert\mathbf{M}\rvert^2 = 2EI_2$, và nghiệm không là hằng số, thì $\Omega_2(t) = \pm A\tanh\bigl(\sigma A(t - t_0)\bigr)$. Nó không có điểm quay lại, và nó cần một thời gian vô hạn để đi từ $-A$ đến $A$.
:::

::: proof
Phần 1. Cho $A > B$, nên $a = B$, $b = A$; trường hợp còn lại là như vậy với $\Omega_1$ và $\Omega_3$ đổi chỗ. Theo @eq:rigb-eliminate, $\lvert\Omega_2\rvert \le a < b$, nên $\Omega_1$ không bao giờ triệt tiêu và giữ dấu của nó. Đặt $\Omega_2 = a\sin\alpha$ và $\Omega_3 = \pm\sqrt{I_2(I_2 - I_1)/(I_3(I_3 - I_1))}\;a\cos\alpha$. Phương trình thứ hai của @eq:rigb-eliminate nói rằng điều này làm được với một góc trơn $\alpha(t)$. Ta chọn dấu sao cho $\alpha' > 0$ tại một thời điểm. Khi đó @eq:rigb-euler-components cho
$$ \alpha' = \sigma\sqrt{b^2 - a^2\sin^2\alpha} > 0 $$
tại mọi thời điểm. Vậy $\alpha$ tăng không bị chặn. Thành phần $\Omega_2$ quay lại ở nơi $\alpha$ là một bội lẻ của $\pi/2$. Giữa hai góc như vậy thời gian là $\int_{-\pi/2}^{\pi/2}d\alpha/\alpha' = \frac{2}{\sigma b}K(a/b)$ với $K$ như trong @eq:nwtn-k. Phép thế $x = a\sin\alpha$ cho tích phân kia. Sau khi $\alpha$ tăng thêm $2\pi$, cả ba thành phần trở về.

Phần 2. Bây giờ $\Omega_2' = \pm\sigma(A^2 - \Omega_2^2)$, và dấu không đổi chừng nào $\Omega_1\Omega_3 \ne 0$. Theo @eq:rigb-eliminate, $\Omega_1\Omega_3 = 0$ nghĩa là $\lvert\Omega_2\rvert = A$ và $\Omega_1 = \Omega_3 = 0$, là một nghiệm hằng. Vậy dấu không bao giờ thay đổi, và các nghiệm của phương trình này có $\lvert\Omega_2\rvert < A$ là các nghiệm đã cho.
:::

::: lean prop:rigb-quadrature
:::

Nếu $A = 0$ hoặc $B = 0$, thì nghiệm là một phép quay dừng quanh trục thứ ba hoặc trục thứ nhất. Tích phân eliptic trong công thức thời gian là cùng một hàm như với con lắc trong Chương 1.

## Các con số cho cuốn sách

Một lần lật có nghĩa là chuyển động của $\Omega_2$ từ một điểm quay lại đến điểm tiếp theo, từ giá trị lớn nhất đến giá trị nhỏ nhất hoặc ngược lại. Vậy $T_f$ là thời gian giữa hai điểm quay lại liên tiếp.

::: example ex:rigb-flip (Xuất phát gần trục giữa)
Cho $I = (1, 2, 3)$ và $\boldsymbol{\Omega}(0) = (\varepsilon, 1, 0)$ với $\varepsilon > 0$. Khi đó $2E = \varepsilon^2 + 2$ và $\lvert\mathbf{M}\rvert^2 = \varepsilon^2 + 4$, nên @eq:rigb-ab cho $A^2 = 1 + \varepsilon^2$ và $B = 1$. Vì $\Omega_3(0) = 0$, điểm xuất phát là một điểm quay lại với giá trị lớn nhất $\Omega_2 = 1$. Điểm quay lại tiếp theo có $\Omega_2 = -1$. Nó đến sau
$$ T_f = \frac{2\sqrt3}{\sqrt{1 + \varepsilon^2}}\,K\!\Bigl(\frac{1}{\sqrt{1 + \varepsilon^2}}\Bigr) . $$ {#eq:rigb-flip-example}
Với $\varepsilon = 10^{-1}, 10^{-2}, 10^{-3}$ giá trị này là $12.76$, $20.75$ và $28.73$. Một điểm xuất phát gần trục hơn mười lần thêm vào khoảng $2\sqrt3\ln10 = 7.98$. Trong đơn vị thời gian mà $\Omega_2(0) = 1$, một vòng quay mất $2\pi$. Vậy ngay cả một sai số $10^{-3}$ cũng cho chưa đến năm vòng trước khi cuốn sách đã lật.
:::

@fig:rigb-flip cho thấy ba thành phần. Trong phần lớn thời gian cuốn sách quay gần như đều quanh trục giữa của nó, và sự thay đổi từ $1$ sang $-1$ thì ngắn.

::: figure fig:rigb-flip {fig=c8-rigb-flip width=0.9}
Các thành phần của $\boldsymbol{\Omega}$ với $I = (1, 2, 3)$ và $\boldsymbol{\Omega}(0) = (10^{-3}, 1, 0)$. Thành phần giữa nhảy qua lại giữa $1$ và $-1$. Các điểm quay lại của nó cách nhau $T_f = 28.73$.
:::

::: check chk:rigb-quadrature
1. Với $I = (1, 2, 3)$ và $\boldsymbol{\Omega}(0) = (1, 1, 1)$ hãy tìm $A$ và $B$. Thành phần nào không bao giờ triệt tiêu?
2. Điểm xuất phát $(0, 1, \varepsilon)$ cũng gần trục giữa. Bây giờ số nào lớn hơn trong $A$ và $B$, và vật quay quanh cái gì?
3. Vì sao $T_f \to \infty$ khi $\varepsilon \to 0$ không mâu thuẫn với tính không ổn định của trục giữa?
:::
