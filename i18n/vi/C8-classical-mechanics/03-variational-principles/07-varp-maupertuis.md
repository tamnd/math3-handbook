---
title: "Các nguyên lý Maupertuis và Fermat"
source: content/C8-classical-mechanics/03-variational-principles/07-varp-maupertuis.md
source_hash: "689b9c50"
translator: agent
reviewed_by: ""
---

Nguyên lý Hamilton cố định thời gian của chuyển động. Một nguyên lý cũ hơn cố định năng lượng và để thời gian tự do. Ta chứng minh nó cho mỗi Lagrangian không phụ thuộc vào thời gian, và ta so sánh nó với nguyên lý Fermat trong quang học.

## Tác dụng rút gọn

::: definition def:varp-reduced-action (Tác dụng rút gọn)
Cho $L$ là một Lagrangian trơn trên $TQ$ không phụ thuộc vào thời gian, và cho $p_i = \partial L/\partial v^i$. Tác dụng rút gọn của một đường cong trơn $\gamma \colon [a, b] \to Q$ là
$$ S_0(\gamma) = \int_a^b \sum_i p_i \, (q^i)' \, dt = \int_\gamma \sum_i p_i \, dq^i , $$ {#eq:varp-reduced-action}
với $p_i$ lấy tại $(\gamma, \gamma')$.
:::

::: lean def:varp-reduced-action
:::

Số $\sum_i p_i v^i$ là đạo hàm của $L$ tại $v$ theo hướng $v$ của thớ, nên nó không phụ thuộc vào bản đồ. Với hàm năng lượng (@def:lagm-energy-function), ở đây viết là $H_L = \sum_i p_i v^i - L$, nó là $L + H_L$. Với một hệ tự nhiên nó là $\lvert v \rvert_g^2$, gấp đôi động năng.

::: theorem thm:varp-maupertuis (Nguyên lý Maupertuis) {lean="none: chứng minh thay đổi khoảng thời gian cùng với đường cong trên một đa tạp, điều chưa được làm trong Lean"}
Cho $\gamma \colon [a, b] \to Q$ là một chuyển động có năng lượng $E$. Cho $\gamma_s \colon [a_s, b_s] \to Q$, với $\lvert s \rvert < \varepsilon$, là các đường cong có $\gamma_0 = \gamma$, tất cả bắt đầu tại $\gamma(a)$, kết thúc tại $\gamma(b)$ và có năng lượng $E$ tại mỗi thời điểm. Cho $a_s$ và $b_s$ trơn theo $s$, với $a_s < b_s$, và cho $\gamma_s(a_s + u(b_s - a_s))$ trơn theo $(s, u)$ với $0 \le u \le 1$. Khi đó $S_0(\gamma_s)$ có đạo hàm $0$ tại $s = 0$.
:::

::: proof
Viết $\theta(s) = b_s - a_s$ và $\beta_s(u) = \gamma_s(a_s + u\,\theta(s))$. Trên mỗi $\gamma_s$ hàm dưới dấu tích phân của $S_0$ là $L + E$. Vậy
$$ S_0(\gamma_s) = A(s, \theta(s)) + E\,\theta(s) , \qquad A(s, \theta) = \int_0^1 L\big(\beta_s, \tfrac1\theta \beta_s'\big) \, \theta \, du . $$ {#eq:varp-maupertuis-split}
Với $\theta = \theta(0) = b - a$ cố định, số $A(s, \theta)$ là tác dụng của đường cong $t \mapsto \beta_s((t - a)/\theta)$ trên $[a, b]$. Các đường cong này là một biến phân của $\gamma$ với hai đầu cố định. Vậy $\partial_s A = 0$ tại $s = 0$ theo @thm:varp-hamilton-principle. Với $s = 0$ cố định và $v = \beta_0'/\theta$,
$$ \frac{\partial}{\partial\theta} \big( L(\beta_0, \tfrac1\theta \beta_0')\,\theta \big) = L - \sum_i p_i v^i = -E . $$
Vậy $\partial_\theta A = -E$ tại $\theta = b - a$. Đạo hàm của $S_0(\gamma_s)$ tại $s = 0$ là $0 - E\theta'(0) + E\theta'(0) = 0$.
:::

Đây là **nguyên lý Maupertuis**. Tên của nó có trước phát biểu đúng của nó, như phần ghi chú kể lại. Jacobi đòi hỏi rằng định luật năng lượng được dùng để loại thời gian khỏi tích phân [@jacobi1866, Lecture 6], và hệ quả sau làm điều này.

::: corollary cor:varp-maupertuis-jacobi (Tác dụng rút gọn là một độ dài) {lean="none: hệ quả này suy ra từ nguyên lý Maupertuis, mà nguyên lý đó chưa có trong Lean"}
Cho $\gamma$ là một đường cong trơn trong $Q_E$ có năng lượng $E$ trong một hệ tự nhiên. Khi đó $S_0(\gamma)$ là độ dài của $\gamma$ theo mêtric Jacobi $g_E$. Đường cong $\gamma$ là một chuyển động khi và chỉ khi $S_0(\gamma_s)$ có đạo hàm $0$ tại $s = 0$ với mọi họ của @thm:varp-maupertuis.
:::

::: proof
Năng lượng cho $\lvert\gamma'\rvert_g = \sqrt{2(E - U)}$. Vậy $S_0(\gamma) = \int \lvert\gamma'\rvert_g^2 \, dt = \int \sqrt{2(E - U)}\,\lvert\gamma'\rvert_g \, dt$, là độ dài theo $g_E$. Nếu $\gamma$ là một chuyển động, dùng định lý. Ngược lại, cho $S_0$ dừng tại $\gamma$, và cho $\sigma_s$ là một biến phân của $\gamma$ với hai đầu cố định. Với $\lvert s \rvert$ nhỏ, nó chính quy và ở lại trong $Q_E$. Cho $\sigma_s$ thời gian mới $\tau = \int_a^t \lvert\sigma_s'\rvert_g/\sqrt{2(E - U(\sigma_s))} \, dt$. Thời gian này trơn theo $(s, t)$ với đạo hàm dương theo $t$, và với nó $\sigma_s$ có năng lượng $E$. Vậy các đường cong mới là một họ của định lý, sai khác một phép dời thời gian. Tác dụng rút gọn của chúng là độ dài của $\sigma_s$ theo $g_E$. Do đó $\gamma$ là dừng đối với độ dài này, và @thm:varp-jacobi-metric cho khẳng định.
:::

## Nguyên lý Fermat

Nguyên lý Fermat nói rằng ánh sáng đi theo đường có thời gian nhỏ nhất. Nó cho định luật khúc xạ. Cho ánh sáng có tốc độ $v_1$ với $y > 0$ và $v_2$ với $y < 0$. Bên trong mỗi môi trường, đường đi nhanh nhất là một đoạn thẳng.

::: proposition prop:varp-snell (Định luật khúc xạ)
Cho $A = (0, a)$ và $B = (d, -b)$ với $a, b, d > 0$. Trong các đường đi gồm hai đoạn thẳng từ $A$ qua một điểm $(x, 0)$ đến $B$, đúng một đường có thời gian nhỏ nhất. Nó có $0 < x < d$, và các góc $\alpha_1$, $\alpha_2$ của nó với phương thẳng đứng thỏa mãn
$$ \frac{\sin\alpha_1}{v_1} = \frac{\sin\alpha_2}{v_2} . $$ {#eq:varp-snell}
:::

::: lean prop:varp-snell
:::

Chứng minh là @exr:varp-snell. Với $a = b = 1$, $d = 2$, $v_1 = 1$ và $v_2 = 0.75$ ánh sáng đi qua tại $x = 1.270505$ (@fig:varp-refraction). Các sin là $0.785794$ và $0.589345$, với thương $4/3$. Thời gian là $3.267251$, so với $3.299832$ trên đường thẳng.

::: figure fig:varp-refraction {fig=c8-varp-refraction width=0.65}
Đường đi nhanh nhất từ $A$ đến $B$ khi tốc độ là $1$ ở phía trên đường thẳng và $0.75$ ở phía dưới nó. Đường đi gãy về phía pháp tuyến trong môi trường chậm. Đoạn nét đứt ngắn hơn, nhưng nó mất nhiều thời gian hơn.
:::

Trong một môi trường có tốc độ $v(\mathbf{x})$, thời gian của ánh sáng dọc theo một đường cong là $\int \lvert d\mathbf{x}\rvert/v$. Với một khối lượng đơn vị trong mặt phẳng, tác dụng rút gọn là $\int \sqrt{2(E - U)}\,\lvert d\mathbf{x}\rvert$. Vậy các quỹ đạo có năng lượng $E$ là các tia sáng của một môi trường mà tốc độ ánh sáng tỉ lệ với $1/\sqrt{2(E - U)}$. Ở chỗ khối lượng đi nhanh, ánh sáng đi chậm. Maupertuis rút ra định luật khúc xạ từ tổng của $v\,\lvert d\mathbf{x}\rvert$, nên ông phải coi ánh sáng nhanh hơn trong môi trường đặc hơn [@maupertuis1744].

Johann Bernoulli dùng cùng sự tương tự ấy năm 1697 cho đường đoản thời [@bernoulli1697]. Hạt cườm tại độ sâu $y$ có tốc độ $\sqrt{2gy}$. Lấy một môi trường gồm các lớp mỏng trong đó ánh sáng có tốc độ này. Theo @eq:varp-snell thương $\sin\alpha/\sqrt y$ như nhau trong mọi lớp. Với $\sin\alpha = 1/\sqrt{1 + y'^2}$ đây là tích phân đầu $y(1 + y'^2) = \text{const}$. @exr:varp-bernoulli đi theo con đường của ông.

::: pitfall pit:varp-fixed (Cái gì được giữ cố định)
Các nguyên lý khác nhau ở những đường cong mà chúng so sánh. Một họ có thời gian cố định và năng lượng tự do kiểm tra tác dụng của Hamilton, chứ không phải tác dụng rút gọn.

| Nguyên lý | Cố định | Dừng |
| --- | --- | --- |
| Hamilton | hai đầu và các thời điểm | $\int L \, dt$ |
| Maupertuis | hai đầu và năng lượng | $\int \sum_i p_i \, dq^i$ |
| Fermat | hai đầu | $\int \lvert d\mathbf{x}\rvert/v$ |
:::

::: check chk:varp-maupertuis
1. Tìm $S_0$ và $S$ của một chất điểm tự do có khối lượng $m$ đi qua khoảng cách $d$ với tốc độ $v$. Biểu diễn cả hai theo $d$, $m$, năng lượng $E$ và thời gian $T$.
2. Một chất điểm tự do có năng lượng $E$ đi từ $A$ đến $B$. Trong @thm:varp-maupertuis, những đường cong biến đổi nào được phép, và thời gian của chúng là bao nhiêu?
3. Ánh sáng đi từ nước, với tốc độ $0.75$, sang không khí, với tốc độ $1$. Với những góc $\alpha_1$ nào trong nước thì @eq:varp-snell không có nghiệm $\alpha_2$?
:::
