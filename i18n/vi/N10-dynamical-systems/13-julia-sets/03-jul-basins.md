---
title: Chu trình và miền hút
source: content/N10-dynamical-systems/13-julia-sets/03-jul-basins.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một điểm tuần hoàn của $f$ (@def:orb-periodic-point) là một $z_0$ với $f^n(z_0) = z_0$ với một $n \ge 1$ nào đó, và chu kỳ của nó là $n$ nhỏ nhất như vậy. Quỹ đạo $z_0, z_1, \ldots, z_{n-1}$ của nó, với $z_j = f^j(z_0)$, là một chu trình chu kỳ $n$. Quy tắc dây chuyền cho dạng phức của @prop:orb-cycle-derivative,
$$ \lambda = (f^n)'(z_0) = \prod_{j=0}^{n-1} f'(z_j) = 2^n z_0 z_1 \cdots z_{n-1} , $$ {#eq:jul-multiplier}
và tích này như nhau với mọi điểm của chu trình. Số $\lambda$ là nhân tử của chu trình. Chu trình là hút nếu $|\lambda| < 1$, siêu hút nếu $\lambda = 0$, đẩy nếu $|\lambda| > 1$ và trung hòa nếu $|\lambda| = 1$. Theo @eq:jul-multiplier, một chu trình là siêu hút khi và chỉ khi điểm tới hạn $0$ nằm trên nó.

## Bức tranh địa phương

Các ước lượng giống như trên đường thẳng (@thm:orb-attracting, @prop:orb-repelling) vẫn đúng trong $\mathbb{C}$, với một đa thức thay cho một khai triển Taylor. Đặt $g = f^n$ và $g(z_0) = z_0$. Vì $g(z) - z_0$ là một đa thức triệt tiêu tại $z_0$ với đạo hàm $\lambda$ ở đó,
$$ g(z) - z_0 = \lambda (z - z_0) + (z - z_0)^2 q(z) $$ {#eq:jul-local}
với một đa thức $q$. Gọi $Q$ là một cận của $|q|$ trên đĩa $|z - z_0| \le 1$, và lấy $0 < r \le 1$.

- Nếu $|\lambda| < 1$, chọn $k$ với $|\lambda| < k < 1$ và $r$ với $|\lambda| + rQ \le k$. Với $|z - z_0| \le r$, @eq:jul-local cho $|g(z) - z_0| \le k|z - z_0|$, nên đĩa được ánh xạ vào chính nó và $g^m(z) \to z_0$ với tốc độ $k^m$.
- Nếu $|\lambda| > 1$, chọn $k$ với $1 < k < |\lambda|$ và $r$ với $|\lambda| - rQ \ge k$. Khi đó $|g(z) - z_0| \ge k|z - z_0|$ với $|z - z_0| \le r$. Mọi $z \ne z_0$ trong đĩa đều rời khỏi đĩa khi lặp $g$, vì khoảng cách tới $z_0$ tăng theo hệ số $k$ ở mỗi bước chừng nào điểm còn ở trong đĩa.

Nếu $|\lambda| = 1$ thì @eq:jul-local không quyết định được gì, và dáng điệu phụ thuộc vào $q$. Trường hợp đơn giản nhất là $c = 1/4$, với điểm bất động $\frac12$ có nhân tử $1$. Trên đường thẳng thực, $y = \frac12 - x$ thỏa mãn $y \mapsto y - y^2$. Vậy quỹ đạo của $0$ tăng lên tới $\frac12$, nhưng chậm. Gói Go cho $n(\frac12 - f^n(0)) = 0.6945$, $0.9396$, $0.9914$ và $0.9989$ với $n = 10, 100, 10^3, 10^4$, nên khoảng cách giảm như $1/n$, chứ không như $k^n$. Với $c = -3/4$, điểm bất động $-\frac12$ có nhân tử $-1$. Với $z = -\frac12 + y$, ánh xạ là $y \mapsto -y + y^2$, và hai bước cho $y \mapsto y - 2y^3 + y^4$. Vậy quỹ đạo của $0$ lật từ bên này sang bên kia và tiến lại gần còn chậm hơn nữa. Gói Go cho $\sqrt{2n}\,|f^n(0) + \frac12| = 1.0052$, $1.0028$ và $1.0010$ với $n = 10^3, 10^4, 10^5$. Cả hai cách tiến chậm này trở lại trong @pit:jul-slow.

Miền hút của một chu trình hút là tập các $z$ có quỹ đạo dần tới chu trình, tức là $\min_j |f^m(z) - z_j| \to 0$ khi $m \to \infty$.

Miền hút của một chu trình là mở. Nếu $f^m(z)$ nằm trong đĩa mở bán kính $r$ tâm $z_j$ mà trên đó $f^n$ co, thì $f^m(w)$ cũng vậy với mọi $w$ gần $z$, vì $f^m$ liên tục. Các quỹ đạo trong miền hút bị chặn, nên một miền hút mở nằm trong $K_c$ và do đó nằm trong $\operatorname{int} K_c$. Đặc biệt, một chu trình hút không bao giờ gặp $J_c$.

Điểm $\infty$ cũng hút. Theo @thm:jul-escape, mọi quỹ đạo bên ngoài $K_c$ dần tới $\infty$, nên miền hút của vô cực là
$$ A(\infty) = \{ z : f^n(z) \to \infty \} = \mathbb{C} \setminus K_c . $$
Nó là mở, và nó chứa mọi thứ bên ngoài $D_R$. Một tập và phần bù của nó có cùng biên, nên
$$ J_c = \partial K_c = \partial A(\infty) . $$ {#eq:jul-boundary}
Với $c = 0$, miền hút của điểm bất động siêu hút $0$ là đĩa đơn vị mở, $A(\infty)$ là tập $|z| > 1$, và biên chung của chúng là đường tròn $J_0$. Tổng quát, $J_c$ ngăn cách các quỹ đạo thoát với các quỹ đạo bị chặn. Mọi điểm của $J_c$ là giới hạn của những điểm thoát, và của những điểm có quỹ đạo bị chặn mãi mãi.

## Basilica và con thỏ

Với $c = -1$, quỹ đạo tới hạn là $0, -1, 0, -1, \ldots$, một chu trình chu kỳ $2$ với $\lambda = 4 \cdot 0 \cdot (-1) = 0$. Nó siêu hút. Các điểm bất động là nghiệm của $z^2 - z - 1 = 0$. Chúng là $(1 \mp \sqrt5)/2$, với các nhân tử $1 \mp \sqrt5$, có môđun $1.2361$ và $3.2361$, nên cả hai đều đẩy. @fig:jul-basilica cho thấy tập Julia đặc, được gọi là basilica. Phần trong của nó là một chuỗi các miền mở, và các quỹ đạo trong mỗi miền dần tới chu trình.

::: figure fig:jul-basilica {fig=n10-jul-basilica panels=1 width=0.9}
Basilica $K_{-1}$, phần bên trong của đường cong $|f^{40}(z)| = 2$. Chấm đặc: chu trình siêu hút $0 \to -1 \to 0$. Chấm rỗng: các điểm bất động đẩy $(1 \mp \sqrt5)/2$, nằm trong $J_{-1}$.
:::

Với chu kỳ $3$, ta đòi hỏi $f^3(0) = 0$. Quỹ đạo của $0$ là $c$, $c^2 + c$, $(c^2 + c)^2 + c$, và
$$ (c^2 + c)^2 + c = c\,(c^3 + 2c^2 + c + 1) . $$
Nghiệm $c = 0$ cho một điểm bất động. Đa thức bậc ba có một nghiệm thực và hai nghiệm phức liên hợp. Gói Go tìm chúng bằng phương pháp Newton là $c = -0.1226 \pm 0.7449 i$ và $c = -1.7549$. Hai nghiệm đầu là các con thỏ, và nghiệm thứ ba là chiếc máy bay, mà @sec:jul-mandelbrot gặp trên đường thẳng thực.

@fig:jul-rabbit cho thấy con thỏ với $\operatorname{Im} c > 0$. Chu trình $0 \to c \to c^2 + c \to 0$ là siêu hút, và ba miền mở, cái đầu và hai tai, gặp nhau tại điểm bất động
$$ \alpha = \tfrac12 - \sqrt{\tfrac14 - c} = -0.276338 + 0.479728 i . $$
Nhân tử $2\alpha$ của nó có môđun $1.107251$, nên $\alpha$ đẩy, và argument của nó là $0.333176$ vòng. Gần $\alpha$, ánh xạ quay khoảng một phần ba vòng trong khi giãn ra một chút, và nó mang mỗi miền trong ba miền tới miền tiếp theo. Điểm bất động kia, $\beta = \frac12 + \sqrt{\frac14 - c}$, có nhân tử với môđun $2.727033$.

::: figure fig:jul-rabbit {fig=n10-jul-rabbit panels=1 width=0.9}
Con thỏ Douady, $K_c$ với $c = -0.1226 + 0.7449 i$, ở đó $f^3(0) = 0$. Chấm đặc: chu trình siêu hút. Chấm rỗng: các điểm bất động đẩy $\alpha$, nơi ba phần gặp nhau, và $\beta$, ở mũi bên phải. Quỹ đạo của $0.2 - 0.1 i$ đi vòng quanh chu trình và tiến sát vào nó.
:::

Trong cả hai hình, điểm tới hạn nằm trên chu trình hút. Nếu $c$ dịch chuyển một chút, chu trình vẫn còn nhưng không còn siêu hút. Với $c = -11/10$, các điểm chu kỳ $2$ là nghiệm của $z^2 + z + c + 1 = z^2 + z - \frac1{10}$, như @sec:jul-mandelbrot cho thấy. Tích của chúng là $-\frac1{10}$, nên nhân tử là $4 \cdot (-\frac1{10}) = -\frac25$. Chu trình hút, và $0$ không còn nằm trên nó, nhưng quỹ đạo của $0$ vẫn dần tới nó. Đây không phải là ngẫu nhiên.

::: remark rem:jul-one-cycle (Fatou)
Nếu $f_c$ có một chu trình hút thì quỹ đạo của $0$ dần tới chu trình đó. Do đó $f_c$ có nhiều nhất một chu trình hút, vì quỹ đạo của $0$ không thể dần tới hai chu trình. Fatou đã chứng minh điều này, và mục cuối của chương đưa ra chứng minh của ông [@fatou1919]. Đây là dạng phức của @cor:logi-one-cycle, nhưng chứng minh của nó dùng giải tích phức thay cho đạo hàm Schwarz.
:::

Quỹ đạo của một điểm quyết định số phận của tất cả. Nếu $f^n(0) \to \infty$ thì $f_c$ không có chu trình hút nào. Nếu quỹ đạo của $0$ dần tới một chu trình thì chu trình đó là chu trình hút duy nhất. Với $c = -1$, ta có thể thấy điều này trực tiếp: quỹ đạo của $0.3 + 0.3i$ trong basilica tiến sát vào chu trình $0, -1$, và chương trình của @fig:jul-basilica kiểm tra điều này.

::: check chk:jul-basins
1. Hãy tìm nhân tử của điểm bất động $0$ của $z \mapsto z^2$ và của chu trình $0, -1$ với $c = -1$.
2. Chứng minh rằng các điểm bất động của $f_c$ có các nhân tử $\lambda_1, \lambda_2$ với $\lambda_1 + \lambda_2 = 2$.
3. Vì sao một điểm bất động đẩy không bao giờ nằm trong miền hút của một chu trình hút?
:::
