---
title: "Hai tâm cố định"
source: content/C8-classical-mechanics/09-hamilton-jacobi/06-hjac-two-centers.md
source_hash: "4a4a9c6d"
translator: agent
reviewed_by: ""
---

Một điểm trong một mặt phẳng bị hai tâm cố định hút. Mômen động lượng của nó thay đổi, nhưng bài toán vẫn giải được bằng các tích phân. Các tọa độ phù hợp là các elip và các hypebol có các tâm này làm tiêu điểm [@arnold1989, §47], [@jacobi1866, Lecture 29].

## Tọa độ eliptic

::: definition def:hjac-elliptic-coordinates (Tọa độ eliptic)
Cho $c > 0$. Với một điểm trong mặt phẳng, các **tọa độ eliptic** $(\xi, \eta)$, trong đó $\xi > 0$ và $\eta$ lấy theo môđun $2\pi$, được cho bởi
$$ x = c\cosh\xi\cos\eta , \qquad y = c\sinh\xi\sin\eta . $$ {#eq:hjac-elliptic}
:::

::: lean def:hjac-elliptic-coordinates
:::

Các đường cong $\xi = \text{const}$ là các elip có các tiêu điểm $(\pm c, 0)$, và các đường cong $\eta = \text{const}$ là các cung hypebol có cùng các tiêu điểm đó. Cho $r_1$ và $r_2$ là các khoảng cách từ $(-c, 0)$ và từ $(c, 0)$. Khi đó
$$ r_1 = c(\cosh\xi + \cos\eta) , \qquad r_2 = c(\cosh\xi - \cos\eta) , $$ {#eq:hjac-elliptic-distances}
như có thể kiểm tra bằng cách bình phương. Các công thức @eq:hjac-elliptic ánh xạ $\xi > 0$ một đối một lên mặt phẳng bỏ đi đoạn thẳng giữa hai tâm. Tại $\xi = 0$ chúng không còn đúng như vậy: $\eta$ và $-\eta$ cho cùng một điểm của đoạn thẳng này.

## Phép tách biến

Cho khối lượng là $1$, và cho $k_1, k_2 > 0$ là cường độ của các tâm $(-c, 0)$ và $(c, 0)$.

::: proposition prop:hjac-two-centers (Hai tâm cố định)
Cho $H = \frac12(p_x^2 + p_y^2) - k_1/r_1 - k_2/r_2$.

1. Trong tọa độ eliptic, ngoài đoạn thẳng giữa hai tâm,
$$ H = \frac{p_\xi^2 + p_\eta^2 - 2c(k_1 + k_2)\cosh\xi + 2c(k_1 - k_2)\cos\eta}{2c^2(\cosh^2\xi - \cos^2\eta)} . $$ {#eq:hjac-two-centers-h}
2. Phương trình Hamilton-Jacobi tách biến được. Với các tham số $E$ và $F$ các động lượng là
$$ \tfrac12p_\xi^2 = Ec^2\cosh^2\xi + c(k_1 + k_2)\cosh\xi - F , \qquad \tfrac12p_\eta^2 = F - c(k_1 - k_2)\cos\eta - Ec^2\cos^2\eta . $$ {#eq:hjac-two-centers-momenta}
3. Tham số $F$ là giá trị của hàm
$$ F = \tfrac12\bigl( (xp_y - yp_x)^2 + c^2p_x^2 \bigr) + cx\Bigl( \frac{k_1}{r_1} - \frac{k_2}{r_2} \Bigr) , $$ {#eq:hjac-two-centers-f}
và hàm này không đổi dọc theo mọi chuyển động không va vào một tâm.
:::

::: lean prop:hjac-two-centers
:::

Bạn chứng minh điều này trong @exr:hjac-two-centers bằng trường hợp 2 của @prop:hjac-separation. Công thức @eq:hjac-two-centers-f cũng trơn trên đoạn thẳng, trừ hai đầu của nó. Vậy $F$ vẫn không đổi khi điểm đi qua đoạn thẳng.

## Các miền của chuyển động

Cả hai vế phải trong @eq:hjac-two-centers-momenta phải lớn hơn hoặc bằng $0$. Vậy các elip và các hypebol cùng tiêu điểm giới hạn miền của chuyển động. Cho $E < 0$. Vế phải thứ nhất là một đa thức bậc hai theo $\cosh\xi$ với hệ số bậc cao nhất $Ec^2 < 0$. Vậy $\cosh\xi$ bị chặn, và không chuyển động nào đi ra vô cực.

::: example ex:hjac-two-centers (Hai quỹ đạo)
Cho $c = 1$, $k_1 = 0.2$ và $k_2 = 1$. @fig:hjac-two-centers cho thấy hai chuyển động.

(a) Xuất phát tại $(2, 0)$ với vận tốc $(0.4, 0.8)$. Khi đó $E = -2/3$ và $F = -0.506667$. Theo @eq:hjac-two-centers-momenta, $\cosh\xi \le 2.152996$ và $\cos\eta \ge 0.458301$. Vậy vật ở lại bên trong một elip và ở một phía của một nhánh hypebol.

(b) Xuất phát tại $(2.2, 0)$ với vận tốc $(0, 1.1)$. Khi đó $E = -0.290833$ và $F = 1.232367$. Vế phải cho $\eta$ luôn dương, và $1.926074 \le \cosh\xi \le 2.2$. Vật đi vòng quanh cả hai tâm giữa hai elip cùng tiêu điểm.

Dọc theo các nghiệm Runge-Kutta, cho đến $t = 20$ và $t = 40$, các giá trị tính được của $E$ và $F$ giữ không đổi với sai khác đến $10^{-8}$.
:::

::: figure fig:hjac-two-centers {fig=c8-hjac-two-centers width=1.0}
Hai chuyển động quanh các tâm $(\pm1, 0)$ có cường độ $0.2$ và $1$. (a) Chuyển động ở lại bên trong elip và bên phải hypebol (đều là nét đứt). (b) Chuyển động ở lại giữa hai elip cùng tiêu điểm (nét đứt).
:::

## Tọa độ parabolic

Nếu một tiêu điểm đi ra vô cực, các elip và các hypebol trở thành các parabol. Các tọa độ là
$$ x = \tfrac12(\sigma^2 - \tau^2) , \qquad y = \sigma\tau , \qquad r = \tfrac12(\sigma^2 + \tau^2) . $$ {#eq:hjac-parabolic}
Trong chúng bài toán Kepler trong một trường đều, $U = -k/r + bx$, tách biến được (@exr:hjac-parabolic). @fig:hjac-parabolic cho thấy một quỹ đạo. Trường này làm elip thay đổi từ vòng này sang vòng khác, nhưng vật ở lại bên trong hai parabol có tiêu điểm $0$.

::: figure fig:hjac-parabolic {fig=c8-hjac-parabolic width=0.6}
Một khối lượng đơn vị với $k = 1$ và $b = 0.03$, từ $(1, 0)$ với vận tốc $(0.2, 1.05)$, cho đến $t = 25$. Các đường cong mảnh là các parabol $\sigma = \text{const}$ và $\tau = \text{const}$. Các đường nét đứt, $\sigma = 1.444627$ và $\tau = 1.770447$, giới hạn miền của chuyển động.
:::

::: check chk:hjac-two-centers
1. Tìm $F$ cho một điểm đứng yên tại $(0, y)$ với $k_1 = k_2$, và cho một điểm chuyển động dọc theo trục $x$ với $x > c$.
2. @eq:hjac-two-centers-h và @eq:hjac-two-centers-f là gì khi $k_1 = k_2 = 0$?
3. Trong @ex:hjac-two-centers (b), tại sao vật không thể đi qua đoạn thẳng giữa hai tâm?
:::
