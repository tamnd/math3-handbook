---
title: "Độ nhớt"
source: content/N9-partial-differential-equations/10-conservation-laws/08-pcs-burgers.md
source_hash: "3bfbfbbc"
translator: agent
reviewed_by: ""
---

Trong @sec:pcs-entropy, ta đã giả thiết rằng các nghiệm với một độ nhớt nhỏ hội tụ. Với phương trình Burgers, ta có thể chứng minh điều đó, vì
$$ u_t + uu_x = \varepsilon u_{xx} \quad (t > 0) , \qquad u(x, 0) = g(x) $$ {#eq:pcs-viscous-burgers}
có một nghiệm tường minh với mỗi $\varepsilon > 0$.

## Một sóng xung kích có bề rộng

Trước hết, ta tìm một sóng có hình dạng cố định và tốc độ $s$, đi từ $1$ ở bên trái tới $0$ ở bên phải: $u(x, t) = w(x - st)$. Phương trình là $-sw' + ww' = \varepsilon w''$. Ta lấy tích phân nó một lần: $\varepsilon w' = \frac12 w^2 - sw$, trong đó hằng số bằng $0$ vì $w$ và $w'$ dần tới $0$ ở bên phải. Ở bên trái, $w \to 1$ và $w' \to 0$, nên $s = \frac12$, chính là tốc độ của sóng xung kích. Phương trình $w' = -\frac{1}{2\varepsilon} w(1 - w)$ có nghiệm $w(\xi) = \frac{1}{1 + e^{\xi/(2\varepsilon)}}$, sai khác một phép tịnh tiến của $\xi$. Vậy
$$ u(x, t) = \tfrac12 \Big( 1 - \tanh \frac{x - t/2}{4\varepsilon} \Big) . $$ {#eq:pcs-traveling}
Vùng chuyển tiếp có bề rộng tỉ lệ với $\varepsilon$ (@fig:pcs-viscous). Khi $\varepsilon \to 0$, sóng dần tới sóng xung kích tại mỗi điểm $x \ne \frac t2$. Không tồn tại một sóng đi lên từ $0$ tới $1$: cùng phép tính đó với $w(-\infty) = 0$ và $w(\infty) = 1$ cho $\varepsilon w' = -\frac12 w(1 - w) < 0$, một mâu thuẫn. Độ nhớt biết điều kiện entropy.

::: figure fig:pcs-viscous {fig=n9-pcs-viscous width=0.8}
Sóng chạy @eq:pcs-traveling tại thời điểm $t = 0$ với $\varepsilon = 0.2$, $0.1$ và $0.03$, cùng với sóng xung kích (nét mảnh). Từ giá trị $0.9$ tới giá trị $0.1$, sóng cần độ dài $4\varepsilon \log 9 = 8.8\varepsilon$.
:::

## Phép biến đổi Cole-Hopf

Ta lấy tích phân phương trình như trong các mục trước. Nếu $U_x = u$ và $U_t + \frac12 (U_x)^2 = \varepsilon U_{xx}$ thì $u$ là nghiệm của @eq:pcs-viscous-burgers. Bây giờ đặt $\phi = e^{-U/(2\varepsilon)}$. Khi đó $\phi_t = -\frac{\phi}{2\varepsilon} U_t$ và $\varepsilon\phi_{xx} = -\frac{\phi}{2\varepsilon} (\varepsilon U_{xx} - \frac12 (U_x)^2)$, nên phương trình cho $U$ trở thành $\phi_t = \varepsilon\phi_{xx}$, một phương trình nhiệt. Theo $u$, phép thế là
$$ u = -2\varepsilon \frac{\phi_x}{\phi} . $$ {#eq:pcs-cole-hopf}
Đây là **phép biến đổi Cole-Hopf**, được Hopf [@hopf1950] và Cole [@cole1951] tìm ra.

::: proposition prop:pcs-cole-hopf (Phương trình Burgers có độ nhớt) {lean="none: Mathlib has no Cole-Hopf transform and no differentiation under the integral for this heat convolution"}
Cho $\varepsilon > 0$, cho $g$ đo được với $|g| \le B$, và đặt $G(x) = \int_0^x g(y) \, dy$. Đặt $A(y; x, t) = \frac{(x - y)^2}{2t} + G(y)$ và
$$ u^\varepsilon(x, t) = \frac{\int_{-\infty}^\infty \frac{x - y}{t} \, e^{-A(y; x, t)/(2\varepsilon)} \, dy}{\int_{-\infty}^\infty e^{-A(y; x, t)/(2\varepsilon)} \, dy} \qquad (t > 0) . $$ {#eq:pcs-cole-hopf-solution}
Khi đó $u^\varepsilon$ có đạo hàm liên tục mọi cấp khi $t > 0$, là nghiệm của @eq:pcs-viscous-burgers ở đó, và thỏa mãn $|u^\varepsilon| \le B$. Nếu $g$ liên tục tại $x_0$ thì $u^\varepsilon(x, t) \to g(x_0)$ khi $(x, t) \to (x_0, 0)$.
:::

Để chứng minh, ta lấy nghiệm $\phi$ của phương trình nhiệt với dữ kiện $e^{-G/(2\varepsilon)}$. Dữ kiện này không vượt quá $e^{B|x|/(2\varepsilon)}$, nên @thm:pht-cauchy áp dụng được với mọi thời điểm, sau khi đổi đơn vị thời gian. @exr:pcs-cole-hopf-proof chứa các bước.

## Giới hạn

Hàm $A$ trong số mũ chính là hàm @eq:pcs-action của công thức Lax-Oleinik, vì $L(q) = \frac12 q^2$. Đây là lý do cho định lý tiếp theo. Số $u^\varepsilon(x, t)$ là trung bình của $\frac{x - y}{t}$ với một trọng số lớn nhất tại nơi $A$ nhỏ nhất. Với $\varepsilon$ nhỏ, toàn bộ trọng số nằm gần điểm cực tiểu.

::: theorem thm:pcs-vanishing (Độ nhớt nhỏ) {lean="none: needs the Laplace method for the integrals of the Cole-Hopf formula and the Lax-Oleinik formula, which Mathlib does not have"}
Cho $g$ bị chặn và đo được, cho $u^\varepsilon$ là hàm @eq:pcs-cole-hopf-solution, và cho $u$ là nghiệm entropy của phương trình Burgers @eq:pcs-burgers với dữ kiện $g$, cho bởi @eq:pcs-lax-oleinik. Khi đó
$$ u^\varepsilon(x, t) \to u(x, t) \qquad \text{khi } \varepsilon \to 0 $$ {#eq:pcs-vanishing}
tại mỗi điểm $(x, t)$ với $t > 0$ và $x \notin N_t$, tức là tại những nơi $A(\cdot; x, t)$ có đúng một điểm cực tiểu. Với mỗi $t$, đó là mọi $x$ trừ một tập đếm được, nên chúng là hầu hết mọi điểm. Ngoài ra $\int_{-R}^R |u^\varepsilon(x, t) - u(x, t)| \, dx \to 0$ với mọi $t > 0$ và $R > 0$.
:::

::: proof
Cố định $t > 0$ và $x \notin N_t$. Cho $y_0 = y(x, t)$ là điểm cực tiểu và $A_0 = A(y_0; x, t)$. Cho $r > 0$. Ta chứng minh rằng trọng số với $|y - y_0| \ge r$ trở nên không đáng kể.

Thương $\frac{A(y; x, t) - A_0}{(y - y_0)^2}$ liên tục và dương khi $|y - y_0| \ge r$. Nó dần tới $\frac{1}{2t}$ khi $|y| \to \infty$, vì $|G(y)| \le B|y|$. Vậy nó có một cận dưới $\kappa > 0$, và
$$ A(y; x, t) - A_0 \ge \kappa(y - y_0)^2 \qquad \text{khi } |y - y_0| \ge r . $$ {#eq:pcs-laplace-lower}
Vì $A$ liên tục nên có một số $r' > 0$ với $A(y; x, t) - A_0 \le \frac12 \kappa r^2$ khi $|y - y_0| \le r'$.

Ta chia tử số và mẫu số của @eq:pcs-cole-hopf-solution cho $e^{-A_0/(2\varepsilon)}$. Khi đó trọng số là $\rho(y) = e^{-(A(y; x, t) - A_0)/(2\varepsilon)}$, và theo @eq:pcs-lax-oleinik, $u(x, t) = \frac{x - y_0}{t}$. Vậy
$$ |u^\varepsilon(x, t) - u(x, t)| \le \frac1t \cdot \frac{\int |y - y_0| \, \rho(y) \, dy}{\int \rho(y) \, dy} \le \frac1t \Big( r + \frac{\int_{|y - y_0| \ge r} |y - y_0| \, \rho(y) \, dy}{\int \rho(y) \, dy} \Big) . $$
Theo @eq:pcs-laplace-lower, tử số cuối cùng không vượt quá $2\int_r^\infty ze^{-\kappa z^2/(2\varepsilon)} \, dz = \frac{2\varepsilon}{\kappa} e^{-\kappa r^2/(2\varepsilon)}$. Theo cách chọn $r'$, mẫu số ít nhất bằng $2r'e^{-\kappa r^2/(4\varepsilon)}$. Vậy thương không vượt quá $\frac{\varepsilon}{\kappa r'} e^{-\kappa r^2/(4\varepsilon)}$, và đại lượng này dần tới $0$ khi $\varepsilon \to 0$. Do đó giới hạn trên của $|u^\varepsilon - u|$ không vượt quá $\frac rt$. Điều này đúng với mỗi $r > 0$, nên giới hạn trên bằng $0$.

Tập $N_t$ đếm được theo @thm:pcs-lax-oleinik. Vì $|u^\varepsilon - u| \le 2B$ nên khẳng định cuối cùng suy ra từ định lý hội tụ bị trội.
:::

Vậy các bất đẳng thức của Kruzkov, bài toán cực tiểu của Lax và Oleinik, và giới hạn độ nhớt nhỏ cho cùng một hàm. Tại một điểm của sóng xung kích có ít nhất hai điểm cực tiểu, và định lý không nói gì. Với dữ kiện $1$ và $0$ của @ex:pcs-speeds, do tính đối xứng, ta có $u^\varepsilon = \frac12$ trên sóng xung kích với mọi $\varepsilon$.

::: check chk:pcs-burgers
1. Tìm sóng chạy từ $u_- = 2$ tới $u_+ = -2$. Tốc độ của nó là bao nhiêu?
2. Tính $u^\varepsilon$ từ @eq:pcs-cole-hopf cho nghiệm $\phi = 1 + e^{(t/4 - x/2)/\varepsilon}$ của $\phi_t = \varepsilon\phi_{xx}$.
3. Cho $x_0$ là một điểm tại đó $A(\cdot; x_0, t)$ có hai điểm cực tiểu. Vì sao chứng minh thất bại ở đó?
:::
