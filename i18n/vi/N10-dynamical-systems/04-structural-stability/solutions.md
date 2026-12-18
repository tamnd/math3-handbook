---
title: Lời giải
source: content/N10-dynamical-systems/04-structural-stability/solutions.md
source_hash: "fd2f685d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sst-idea
1. $g(x) - f(x) = 0.1x$ có cận trên đúng $0.1$ trên $[0, 1]$, và đạo hàm của nó là $0.1$. Vậy $d_1(f, g) = 0.1 + 0.1 = 0.2$.
2. Có. Đặt $\alpha = \log 3 / \log 2$ và $h(x) = \operatorname{sign}(x) |x|^\alpha$, một phép đồng phôi của $\mathbb{R}$. Khi đó $h(2x) = 2^\alpha h(x) = 3h(x)$, nên $h \circ f = g \circ h$ với $f(x) = 2x$ và $g(x) = 3x$. Không có mâu thuẫn nào: $h'(0) = 0$, nên nghịch đảo của $h$ không khả vi tại điểm bất động $0$, và $h$ không phải là một phép liên hợp trơn.
3. Cho $\varepsilon > 0$. Nếu $\alpha$ hữu tỉ, chọn một số vô tỉ $\beta$ với $|\alpha - \beta| < \varepsilon$, còn nếu $\alpha$ vô tỉ, chọn một số hữu tỉ. Khi đó $d_1(R_\alpha, R_\beta) = |\alpha - \beta| < \varepsilon$. Một trong hai phép quay có điểm tuần hoàn còn phép quay kia không có, và một phép liên hợp biến điểm tuần hoàn thành điểm tuần hoàn, nên chúng không liên hợp với nhau.
:::

::: answer chk:sst-persistence
1. Ở đây $p = 0$, $A = 2$ và $L = (2 - 1)^{-1} = 1$. Trên một quả cầu bán kính $r$, $d_1(f, g) = \delta \sup |\cos x| + \delta \sup |\sin x| = \delta(1 + \sin r)$, nên @eq:sst-move cho $|p_g| \le 2\delta(1 + \sin r)$. Một bước của $\Phi$ từ $0$ cho $\Phi(0) = -L(g(0) - 0) = -\delta$. Điểm bất động là nghiệm của $x = -\delta \cos x$, nên nó bằng $-\delta + O(\delta^3)$; cận này vào khoảng gấp đôi khoảng cách thực.
2. Vì $0.2 < 0.385$, có ba điểm bất động, là các nghiệm của $x^3 - x - 0.2 = 0$: $-0.879$, $-0.209$ và $1.088$. Hai điểm ngoài có $3p^2 > 1$ và hút; điểm ở giữa đẩy.
3. Tại một đầu mút $p_i \pm r$ của $J_i$ nằm trong $(0, 1)$, định lý giá trị trung bình và $|f' - 1| \ge c_1$ trên $J_i$ cho $|f(x) - x| \ge c_1 r$. Với $\varepsilon \le c_1 r$, thay đổi $|g(x) - f(x)| < \varepsilon$ không thể đảo dấu này, nên $g(x) - x$ vẫn đổi dấu trên $J_i$ và có một không điểm ở đó. Riêng cận $\varepsilon \le c_1$ giữ $g' - 1$ xa $0$ trên $J_i$, điều này cho nhiều nhất một không điểm, nhưng không cho biết là có một không điểm.
:::

::: answer chk:sst-cat-map
1. $A(0.3, 0.9) = (1.5, 1.2)$, nên $f_A(0.3, 0.9) = (0.5, 0.2)$. $A^{-1}(0.3, 0.9) = (-0.6, 1.5)$, nên $f_A^{-1}(0.3, 0.9) = (0.4, 0.5)$.
2. $A^2 = \left(\begin{smallmatrix} 5 & 3 \\ 3 & 2 \end{smallmatrix}\right)$ và $A^3 = \left(\begin{smallmatrix} 13 & 8 \\ 8 & 5 \end{smallmatrix}\right)$, nên $\det(A^3 - I) = 12 \cdot 4 - 8 \cdot 8 = -16$. Vết của $A^3$ là $18 = \lambda^3 + \lambda^{-3}$, và $18 - 2 = 16$, đúng như @eq:sst-cat-count nói.
3. Không. Trị riêng duy nhất của nó là $1$, có môđun $1$. Ánh xạ là $(x, y) \mapsto (x + y, y)$, nên $f^k(x, y) = (x + ky, y)$. Một điểm là tuần hoàn đúng khi $ky \in \mathbb{Z}$ với một $k \ge 1$ nào đó, tức là khi $y$ hữu tỉ; $x$ tùy ý.
:::

::: answer chk:sst-expanding
1. Có. Phép nâng $F(x) = 3x + 0.1 \sin 2\pi x$ có $F'(x) = 3 + 0.2\pi \cos 2\pi x \ge 3 - 0.2\pi = 2.37 > 1$, và $F(x + 1) - F(x) = 3$, nên bậc là $3$.
2. Ở đây $c = \frac12$. Quỹ đạo là $x_0 = 0.3$, $x_1 = 0.6 + 0.12 \sin 0.6\pi = 0.7141$, và $F(x_1) = 1.3113$, nên $x_2 = 0.3113$. Vậy $b_0 = 0$, $b_1 = 1$ và $b_2 = 0$, và $h(0.3)$ nằm trong $[\frac14, \frac38)$. Giá trị đầy đủ là $h(0.3) = 0.3353$.
3. Thay $x = 0$ vào @eq:sst-expanding-equation cho $H(0) = H(F(0)) = 2H(0)$, nên $H(0) = 0$. Tổng quát hơn, nếu $f(p) = p$, thì $h(p) = h(f(p)) = E_2(h(p))$, nên $h(p)$ là một điểm bất động của $E_2$, và điểm bất động duy nhất là $0$.
:::

::: answer chk:sst-peixoto
1. $\gamma(0) = 2\arctan 1 = \frac{\pi}{2}$. Đường thẳng $x = 0$ ứng với $t = 0$, tại đó $\cosh t = 1$. Vậy nhánh không ổn định cắt nó tại $y = 0.15 \cdot \frac{\pi}{2} = 0.236$ và nhánh ổn định tại $y = -0.15(\pi - \frac{\pi}{2}) = -0.236$.
2. Mọi quỹ đạo khác $0$ là một đường tròn trong cả hai hệ, được chạy theo cùng một chiều, với chu kỳ $2\pi$ ở hệ thứ nhất và $\pi$ ở hệ thứ hai. Một phép liên hợp giữ nguyên chu kỳ, nên chúng không liên hợp. Ánh xạ đồng nhất biến mỗi quỹ đạo của hệ thứ nhất lên một quỹ đạo của hệ thứ hai với cùng chiều, nên chúng tương đương tô pô.
3. Các điểm cân bằng là $(0, 0)$ và $(\pm 1, 0)$, với các tuyến tính hóa $\operatorname{diag}(1, -1)$ và $\operatorname{diag}(-2, -1)$. Vậy $(0, 0)$ là một điểm yên ngựa hyperbolic và $(\pm 1, 0)$ là các điểm hút hyperbolic. Vì $y = y_0 e^{-t}$, một quỹ đạo với $y_0 \ne 0$ không đóng, và trên $y = 0$ không có quỹ đạo đóng nào ngoài các điểm cân bằng. Điểm yên ngựa duy nhất là $(0, 0)$. Các quỹ đạo rời khỏi nó là các đoạn $0 < x < 1$ và $-1 < x < 0$ của trục $x$, chúng dần tới các điểm hút. Vậy không có đường nối yên ngựa nào, và các điều kiện 1 và 2 được thỏa mãn. Trên biên của hình vuông, trường hướng vào trong, vì $x' = \mp 6$ tại $x = \pm 2$ và $y' = \mp 2$ tại $y = \pm 2$.
:::

::: answer chk:sst-morse-smale
1. $\partial_x V = -2\pi \sin 2\pi x$ và $\partial_y V = 0$, nên các điểm tới hạn tạo thành hai đường tròn $x = 0$ và $x = \frac12$. Ma trận Hesse là $\operatorname{diag}(-4\pi^2 \cos 2\pi x, 0)$, suy biến, nên chúng là suy biến. Chúng cũng không cô lập.
2. Các quỹ đạo là các đường cong $\tan \pi y = k \tan \pi x$, và $(\frac14, \frac14)$ cho $k = 1$, đường chéo $y = x$. Trên $0 < x < \frac12$, $x' = 2\pi \sin 2\pi x > 0$, nên quỹ đạo bắt đầu tại điểm cực đại $(0, 0)$ khi $t \to -\infty$ và kết thúc tại điểm cực tiểu $(\frac12, \frac12)$.
3. Theo @def:sst-saddle-connection, một đường nối yên ngựa có một điểm yên ngựa ở mỗi đầu. Một quỹ đạo từ một điểm đẩy tới một điểm hút nằm trong tập không ổn định mở của điểm đẩy và trong lưu vực mở của điểm hút. Giao của chúng là mở, nên các hệ lân cận vẫn có những quỹ đạo như vậy, và không có gì để phá vỡ.
:::

::: solution exr:sst-c1-distance
1. $g - f = 0.01 \sin 10x$ có cận trên đúng $0.01$ trên $[0, 1]$, và đạo hàm $0.1 \cos 10x$ của nó có cận trên đúng $0.1$ tại $x = 0$. Vậy $d_1(f, g) = 0.11$.
2. $g - f = \delta x^2 (1 - x)$ có giá trị lớn nhất $\frac{4}{27}\delta$ tại $x = \frac23$. Đạo hàm $\delta(2x - 3x^2)$ của nó nằm giữa $-\delta$, tại $x = 1$, và $\frac13 \delta$, tại $x = \frac13$. Vậy $d_1(f, g) = \frac{4}{27}\delta + \delta = \frac{31}{27}\delta$.
3. Các phép nâng có hiệu tuần hoàn là $F$ và $G - k$ với $k$ nguyên, và $G - 1 - F = 0.05 \sin 2\pi x$ cho giá trị nhỏ nhất. Cận trên đúng của nó là $0.05$ và của đạo hàm $0.1\pi \cos 2\pi x$ là $0.1\pi$. Vậy $d_1(f, g) = 0.05 + 0.1\pi = 0.364$.
:::

::: solution exr:sst-cat-fixed
$A - I = \left(\begin{smallmatrix} 1 & 1 \\ 1 & 0 \end{smallmatrix}\right)$, nên $(A - I)(x, y) = (x + y, x)$. Nếu cả hai tọa độ đều nguyên, thì $x \in \mathbb{Z}$, nên $x = 0$ trong $[0, 1)$, và khi đó $y \in \mathbb{Z}$, nên $y = 0$. Điểm bất động duy nhất là $0$, và $|\det(A - I)| = |0 - 1| = 1$, đúng như @lem:sst-lattice-count nói.
:::

::: solution exr:sst-cat-fifth
Trong các tọa độ $(5x, 5y)$, ánh xạ là $(i, j) \mapsto (2i + j, i + j) \bmod 5$. Từ $(1, 0)$, quỹ đạo là
$$ (1, 0), (2, 1), (0, 3), (3, 3), (4, 1), (4, 0), (3, 4), (0, 2), (2, 2), (1, 4) , $$
rồi lại $(1, 0)$. Vậy chu kỳ nguyên tố là $10$, và $10$ trong $25$ điểm của $G_5$ nằm trên quỹ đạo này. Sau năm bước, quỹ đạo ở tại $(\frac45, 0) = -(\frac15, 0)$. Thật vậy, $A^5 = M^{10} \equiv F_4^2 I = 9I \equiv -I$ modulo $5$, nên $f_A^5(x) = -x$ trên toàn bộ $G_5$.
:::

::: solution exr:sst-linear-line
1. $f'(x) = 1 + a(1 - 2x)$ nằm giữa $1 - |a|$ và $1 + |a|$, nên $f' > 0$. Với $f(0) = 0$ và $f(1) = 1$, $f$ là một vi phôi tăng của $[0, 1]$. Các điểm bất động của nó là nghiệm của $a x(1 - x) = 0$, nên chúng là $0$ và $1$, với các nhân tử $f'(0) = 1 + a$ và $f'(1) = 1 - a$.
2. Cả hai nhân tử đều khác $1$, nên cả hai điểm bất động đều hyperbolic, và @thm:sst-interval áp dụng được. Với $a > 0$, $f(x) > x$ trên $(0, 1)$, nên mọi quỹ đạo bên trong tăng tới điểm bất động hút $1$, với $f'(1) = 1 - a < 1$.
3. Với $a = 0$, $f$ là ánh xạ đồng nhất. Mọi điểm đều bất động với nhân tử $1$, nên định lý không áp dụng được, và ánh xạ đồng nhất không ổn định cấu trúc: các ánh xạ của phần 1 gần nó tùy ý và chỉ có hai điểm bất động.
:::

::: solution exr:sst-cat-period-two
1. $A^2 - I = \left(\begin{smallmatrix} 4 & 3 \\ 3 & 1 \end{smallmatrix}\right)$, với định thức $4 - 9 = -5$.
2. Ta cần $4x + 3y \in \mathbb{Z}$ và $3x + y \in \mathbb{Z}$. Trừ ba lần điều kiện thứ hai khỏi điều kiện thứ nhất cho $-5x \in \mathbb{Z}$, nên $x = i/5$, và khi đó $y \equiv -3x$. Năm nghiệm là $0$, $(\frac15, \frac25)$, $(\frac25, \frac45)$, $(\frac35, \frac15)$ và $(\frac45, \frac35)$.
3. $f_A(\frac15, \frac25) = (\frac45, \frac35)$ và $f_A(\frac45, \frac35) = (\frac{11}{5}, \frac75) \equiv (\frac15, \frac25)$. Ngoài ra $f_A(\frac25, \frac45) = (\frac85, \frac65) \equiv (\frac35, \frac15)$ và $f_A(\frac35, \frac15) = (\frac75, \frac45) \equiv (\frac25, \frac45)$. Không điểm nào trong bốn điểm này là bất động, vì $0$ là điểm bất động duy nhất (@exr:sst-cat-fixed), nên chúng tạo thành hai quỹ đạo có chu kỳ nguyên tố $2$.
:::

::: solution exr:sst-cubic
1. $g_\varepsilon - f = -\varepsilon x$ có cận trên đúng $|\varepsilon|$ trên $[-1, 1]$, và đạo hàm của nó là $-\varepsilon$. Vậy $d_1(f, g_\varepsilon) = 2|\varepsilon|$.
2. Các điểm bất động là nghiệm của $x^3 = \varepsilon x$, nên chúng là $0$ và $\pm\sqrt\varepsilon$. Vì $g_\varepsilon'(x) = 1 + 3x^2 - \varepsilon$, các nhân tử là $g_\varepsilon'(0) = 1 - \varepsilon \in (0, 1)$ và $g_\varepsilon'(\pm\sqrt\varepsilon) = 1 + 2\varepsilon > 1$. Cả ba đều hyperbolic; $0$ hút còn $\pm\sqrt\varepsilon$ đẩy.
3. Với $\varepsilon < 0$, phương trình $x(x^2 - \varepsilon) = 0$ chỉ có nghiệm $0$, vì $x^2 - \varepsilon > 0$. Vậy các ánh xạ $g_\varepsilon$ gần $f$ tùy ý, với một điểm bất động gần $0$ khi $\varepsilon < 0$ và ba điểm bất động trong mọi quả cầu tâm $0$ bán kính lớn hơn $\sqrt\varepsilon$ khi $\varepsilon > 0$. Không có lựa chọn nào của $r$ và $\varepsilon$ trong @thm:sst-persistence có thể cho đúng một điểm bất động trong quả cầu với tất cả các ánh xạ này. Số điểm bất động gần một điểm bất động không hyperbolic là không ổn định.
:::

::: solution exr:sst-pendulum-connection
1. Dọc theo một nghiệm, $\frac{d}{dt} E = y y' + \sin x \cdot x' = y(-\sin x) + y \sin x = 0$ khi $\varepsilon = 0$. Các điểm yên ngựa $(\pm\pi, 0)$ có $E = 1$, và $E = 1$ nghĩa là $y^2 = 2(1 + \cos x) = 4\cos^2(x/2)$. Trên $-\pi < x < \pi$, tập mức gồm hai đường cong $y = \pm 2\cos(x/2)$, không chứa điểm cân bằng nào, nên mỗi đường là một quỹ đạo. Trên đường cong trên, $x' = y > 0$, nên $x$ tăng từ $-\pi$ tới $\pi$: quỹ đạo chạy từ $(-\pi, 0)$ tới $(\pi, 0)$. Trên đường cong dưới, nó chạy theo chiều ngược lại. Cả hai đều là đường nối yên ngựa.
2. $\frac{d}{dt} E = y(-\sin x - \varepsilon y) + y \sin x = -\varepsilon y^2$. Dọc theo một quỹ đạo không phải là điểm cân bằng, $y$ chỉ triệt tiêu tại các thời điểm cô lập, vì $y \equiv 0$ trên một khoảng buộc $\sin x = 0$. Vậy $E$ giảm thực sự. Một quỹ đạo từ $(-\pi, 0)$ tới $(\pi, 0)$ sẽ có $E \to 1$ ở cả hai đầu, điều này không thể xảy ra, và điều tương tự đúng với quỹ đạo theo chiều ngược lại.
3. Không. Các trường tắt dần cách trường không tắt dần một khoảng $d_1 \le 3\varepsilon$ trên miền $[-\pi, \pi] \times [-2, 2]$, chúng không có đường nối yên ngựa nào, và một phép tương đương biến đường nối yên ngựa thành đường nối yên ngựa. Tâm tại $0$ cũng bị phá vỡ, như trong @prop:sst-center.
:::

::: solution exr:sst-doubling-first-order
1. Phương trình liên hợp là $F_\varepsilon(x) + u_\varepsilon(F_\varepsilon(x)) = 2x + 2u_\varepsilon(x)$. Thay $u_\varepsilon = \varepsilon u_1 + O(\varepsilon^2)$ và $F_\varepsilon(x) = 2x + O(\varepsilon)$ rồi so sánh các số hạng bậc $\varepsilon$ cho $\sin 2\pi x + u_1(2x) = 2u_1(x)$. Đây là một phép tính hình thức: nó giả thiết $u_1(F_\varepsilon(x)) = u_1(2x) + o(1)$, điều này đúng vì $u_1$ liên tục.
2. Các số hạng có các cận $2^{-k-1}$, nên chuỗi hội tụ đều theo tiêu chuẩn Weierstrass, và $u_1$ liên tục và tuần hoàn. Khi đó
$$ 2u_1(x) - u_1(2x) = \sum_{k \ge 0} 2^{-k} \sin(2^{k+1}\pi x) - \sum_{k \ge 0} 2^{-k-1} \sin(2^{k+2}\pi x) = \sin 2\pi x , $$
vì tổng thứ hai là tổng thứ nhất bỏ đi số hạng $k = 0$. Nghiệm trong $P$ là duy nhất, vì phương trình là phương trình điểm bất động của ánh xạ co $u \mapsto \frac12(\sin 2\pi x + u(2x))$.
3. $0.12 \cdot 0.665 = 0.080$, so với giá trị thực $0.0635$. Giá trị $\varepsilon = 0.12$ không nhỏ, và các số hạng bậc cao hơn làm giảm giá trị bậc nhất khoảng $20$ phần trăm. Đạo hàm của số hạng thứ $k$ của $u_1$ có độ lớn $\pi$ với mọi $k$, nên chuỗi các đạo hàm phân kỳ. Đây là độ gồ ghề của $h - x$ trong @fig:sst-expanding.
:::

::: solution exr:sst-gradient-torus
1. $\nabla V = (-2\pi \sin 2\pi x, \, -4\pi \sin 4\pi y)$ triệt tiêu khi $x \in \{0, \frac12\}$ và $y \in \{0, \frac14, \frac12, \frac34\}$. Ma trận Hesse là $\operatorname{diag}(-4\pi^2 \cos 2\pi x, \, -16\pi^2 \cos 4\pi y)$. Các điểm cực đại là $(0, 0)$ và $(0, \frac12)$, với $V = 2$; các điểm cực tiểu là $(\frac12, \frac14)$ và $(\frac12, \frac34)$, với $V = -2$; các điểm yên ngựa là $(\frac12, 0)$, $(\frac12, \frac12)$, $(0, \frac14)$ và $(0, \frac34)$, với $V = 0$. Cả tám điểm đều không suy biến.
2. Dòng là $x' = 2\pi \sin 2\pi x$, $y' = 4\pi \sin 4\pi y$, và các đường tròn $x = \text{const}$ và $y = \text{const}$ đi qua các điểm tới hạn là bất biến. Tại $(\frac12, 0)$ và $(\frac12, \frac12)$, hướng $x$ co lại và hướng $y$ giãn ra. Các đa tạp không ổn định của chúng là các đoạn của $x = \frac12$ kết thúc tại các điểm cực tiểu ở hai bên, và các đa tạp ổn định của chúng là các đường tròn $y = 0$ và $y = \frac12$ bỏ đi các điểm cực đại. Tại $(0, \frac14)$ và $(0, \frac34)$, vai trò được hoán đổi: các đa tạp không ổn định là các đường tròn $y = \frac14$ và $y = \frac34$ bỏ đi các điểm cực tiểu, và các đa tạp ổn định là các đoạn của $x = 0$ nằm giữa các điểm cực đại.
3. Các điểm tới hạn không suy biến và không có quỹ đạo tuần hoàn nào, nên điều kiện 1 được thỏa mãn. Đa tạp không ổn định của một điểm yên ngựa nằm trên $x = \frac12$ hoặc trên $y = \frac14, \frac34$, còn các đa tạp ổn định của các điểm yên ngựa nằm trên $y = 0, \frac12$ hoặc trên $x = 0$. Các đường này chỉ gặp nhau tại các điểm yên ngựa, nên đa tạp không ổn định của một điểm yên ngựa không gặp đa tạp ổn định của một điểm yên ngựa khác ở đâu cả. Mọi giao khác đều là với lưu vực mở của một điểm cực tiểu hoặc tập không ổn định mở của một điểm cực đại, và là hoành. Vậy dòng là Morse-Smale.
:::

::: solution exr:sst-persistence-family
1. $D_x f_\mu(p) - 1 = 0.2(1 - 3p^2)$ và $\partial_\mu f_\mu = 0.2$, nên @eq:sst-branch cho $p'(\mu) = -0.2/(0.2(1 - 3p^2)) = 1/(3p^2 - 1)$. Lấy đạo hàm $\mu = p^3 - p$ cho $1 = (3p^2 - 1)p'$, cùng kết quả.
2. $f_0'(1) = 0.6$, nên $L = -2.5$. Thay đổi từ $f_0$ sang $f_{0.01}$ là hằng số $0.002$, nên $d_1 = 0.002$, và @eq:sst-move cho $|p_g - 1| \le 2 \cdot 2.5 \cdot 0.002 = 0.01$. Các hằng số của chứng minh là $\eta = 0.1$, $r = 0.08$ và $\varepsilon = 0.016$, nên định lý áp dụng được. Ước lượng tuyến tính là $p'(0) \cdot 0.01 = 0.005$, và điểm bất động thực là $1.00496$.
3. $f_\mu'(p) = 1.2 - 0.6p^2$. Nó nhỏ hơn $1$ đúng khi $p^2 > \frac13$, và lớn hơn $-1$ đúng khi $p^2 < \frac{11}{3}$.
:::

::: solution exr:sst-periodic-persistence
1. Theo quy tắc dây chuyền, $D(g^k)(x) = Dg(g^{k-1}(x)) \cdots Dg(x)$, và tương tự với $f$. Đặt $K_j = f^j(K)$ và cho $W$ là một lân cận compact của $K_0 \cup \cdots \cup K_{k-1}$ trong $U$. Bằng quy nạp theo $j$, $g^j \to f^j$ đều trên $K$ khi $d_1(f, g) \to 0$ trên $W$: nếu $g^j(x)$ gần $f^j(x)$, thì $g^{j+1}(x) - f^{j+1}(x) = (g - f)(g^j(x)) + f(g^j(x)) - f(f^j(x))$, và cả hai số hạng đều nhỏ nhờ tính liên tục đều của $f$ trên $W$. Cùng lập luận đó với tính liên tục đều của $Df$ trên $W$ cho thấy mỗi thừa số $Dg(g^j(x))$ gần $Df(f^j(x))$, và một tích của $k$ thừa số bị chặn phụ thuộc liên tục vào các thừa số đó.
2. Áp dụng @thm:sst-persistence cho $f^k$ và điểm bất động hyperbolic $p$ của nó. Với $g$ đủ gần $f$ gần quỹ đạo, phần 1 làm cho $d_1(f^k, g^k)$ nhỏ trên một quả cầu tâm $p$, nên $g^k$ có một điểm bất động duy nhất $q$ trong quả cầu này, và nó hyperbolic. Các điểm $g^j(q)$ nằm gần các điểm phân biệt $f^j(p)$ với $j < k$, nên chúng phân biệt, và chu kỳ nguyên tố của $q$ là $k$.
:::

::: solution exr:sst-homoclinic-dense
1. $a(m) e_u = m - b(m) e_s$, mà modulo $\mathbb{Z}^2$ là điểm $-b(m) e_s$ của đường ổn định. Một điểm nằm trên cả hai đường có quỹ đạo thuận và quỹ đạo nghịch đều dần tới $0$, nên nó là điểm đồng luân trừ khi nó là $0$. Đường không ổn định chỉ gặp $\mathbb{Z}^2$ tại $0$, vì hệ số góc của nó vô tỉ, nên $a(m) e_u \ne 0$ trong $T^2$ với $m \ne 0$.
2. Từ $m_1 = a + b$ và $m_2 = as - b/s$ ta được $a(m) = (m_1 + s m_2)/(1 + s^2)$, nên $\alpha = 1/(1 + s^2)$ và $\beta = s/(1 + s^2)$, với $\alpha/\beta = 1/s$ vô tỉ. Các số $m_1 + s m_2$ trù mật trong $\mathbb{R}$: với mọi $t$, chọn $m_2$ sao cho $s m_2 \bmod 1$ cách $t \bmod 1$ không quá $\varepsilon$ theo @thm:orb-irrational-rotation, rồi chọn $m_1$ để điều chỉnh phần nguyên. Vậy các $a(m)$ trù mật.
3. Ánh xạ $t \mapsto t e_u$ từ $\mathbb{R}$ vào $T^2$ liên tục, nên nó biến tập trù mật $\{a(m)\}$ thành một tập con trù mật của ảnh của đường thẳng. Ảnh đó trù mật trong $T^2$ theo @prop:sst-cat-dense-lines. Vậy các điểm đồng luân trù mật trong $T^2$.
:::

::: solution exr:sst-expanding-reversing
1. Bây giờ $F(x + 1) = F(x) + d$ với $d \le -2$, và $S(u)(x) = (F(x) - dx + u(F(x)))/d$ biến $P$ vào $P$ như trước. Vì $\lVert S(u) - S(v) \rVert_\infty \le \lVert u - v \rVert_\infty / |d|$, nó là một ánh xạ co.
2. $F^n$ tăng khi $n$ chẵn và giảm khi $n$ lẻ, và $d^n$ cũng vậy. Vậy $H_n = F^n/d^n$ tăng với mọi $n$, và $H_n(x + 1) = (F^n(x) + d^n)/d^n = H_n(x) + 1$. Phần còn lại của chứng minh @thm:sst-expanding không đổi. $H$ không giảm. Nếu nó là hằng trên $[x, y]$, thì nó sẽ là hằng trên khoảng ảnh của $F^n$, có độ dài ít nhất $\mu^n(y - x)$. Vậy $H$ là một phép đồng phôi với $H \circ F = d H$.
3. Vì $F$ giảm từ $F(0) = 0$, có đúng một $c \in (0, 1)$ với $F(c) = -1$. Khi đó $H(c) = H(-1)/(-2) = (H(0) - 1)/(-2) = \frac12$. Vậy các cung là $[0, c)$ và $[c, 1)$, được $h$ biến lên $[0, \frac12)$ và $[\frac12, 1)$, hai cung mà $E_{-2}$ biến lên đường tròn.
:::

::: solution exr:sst-upright-torus
1. $\partial_\theta V = (R + r\cos\varphi)\cos\theta$ và $\partial_\varphi V = -r \sin\varphi \sin\theta$. Vì $R + r\cos\varphi > 0$, một điểm tới hạn có $\theta = \pm\frac\pi2$, và khi đó $\sin\varphi = 0$. Bốn điểm tới hạn là $(\frac\pi2, 0)$, điểm cực đại với $V = R + r$; $(\frac\pi2, \pi)$, một điểm yên ngựa với $V = R - r$; $(-\frac\pi2, \pi)$, một điểm yên ngựa với $V = -(R - r)$; và $(-\frac\pi2, 0)$, điểm cực tiểu với $V = -(R + r)$. Tại mỗi điểm, đạo hàm hỗn hợp triệt tiêu, và ma trận Hesse là $\operatorname{diag}(-(R + r\cos\varphi)\sin\theta, \, -r\cos\varphi\sin\theta)$, có các dấu $(-, -)$, $(-, +)$, $(+, -)$ và $(+, +)$.
2. $\varphi' = r\sin\varphi\sin\theta$ triệt tiêu trên $\varphi = \pi$, nên đường tròn này là bất biến, và trên nó $\theta' = -(R - r)\cos\theta$. Trên $-\frac\pi2 < \theta < \frac\pi2$, $\theta$ giảm từ $\frac\pi2$ tới $-\frac\pi2$; trên $\frac\pi2 < \theta < \frac{3\pi}2$, nó tăng từ $\frac\pi2$ tới $\frac{3\pi}2$, tức là $-\frac\pi2$. Vậy đường tròn gồm hai điểm yên ngựa và hai quỹ đạo từ điểm yên ngựa trên tới điểm yên ngựa dưới, cả hai đều là đường nối yên ngựa.
3. $\partial_\theta V_\delta = \partial_\theta V$, nên lại có $\theta = \pm\frac\pi2$, và khi đó $\partial_\varphi V_\delta = \mp r\sin\varphi + \delta\cos\varphi = 0$, nên $\tan\varphi = \pm\delta/r$. Phương trình này có hai nghiệm $\varphi$ với mỗi dấu: bốn điểm tới hạn gần các điểm cũ, không suy biến khi $\delta$ nhỏ vì ma trận Hesse chỉ thay đổi một lượng $O(\delta)$. Nhưng $\varphi' = -\partial_\varphi V_\delta = \delta$ tại $\varphi = \pi$, nên đường tròn không còn bất biến. Các điểm yên ngựa dịch tới $\varphi = \pi + \arctan(\delta/r)$ ở phía trên và $\varphi = \pi - \arctan(\delta/r)$ ở phía dưới. Tính số với $R = 2$, $r = 1$ và $\delta = 0.1$, cả hai nhánh của đa tạp không ổn định của điểm yên ngựa trên đều đi tới điểm cực tiểu, và không bao giờ đến gần điểm yên ngựa dưới hơn $0.78$.
:::

::: solution exr:sst-anosov
1. Một vi phôi $f$ của một đa tạp đóng là một hệ U nếu không gian tiếp xúc tại mọi điểm tách liên tục thành $E^s_x \oplus E^u_x$, bất biến dưới $Df$, với $\lVert Df^n v \rVert \le C\lambda^n \lVert v \rVert$ trên $E^s$ và $\lVert Df^{-n} v \rVert \le C\lambda^n \lVert v \rVert$ trên $E^u$ với một $\lambda < 1$ nào đó. Với một dòng, phép tách có thêm một hạng tử thứ ba, là hướng của trường. Với ánh xạ con mèo, $E^s_x$ và $E^u_x$ là các đường thẳng qua $e_s$ và $e_u$ tại mọi điểm, với $C = 1$ và $\lambda = (3 - \sqrt5)/2$.
2. Ông chứng minh rằng dòng trắc địa của một đa tạp Riemann đóng có độ cong thiết diện âm là một hệ U. Độ cong âm làm cho các trường Jacobi trực giao với một đường trắc địa tăng hoặc giảm theo cấp mũ, và chúng cho các hướng ổn định và không ổn định.
3. Trong chứng minh của @thm:sst-cat-map, các nhiễu là các ánh xạ $\mathbb{Z}^2$-tuần hoàn của mặt phẳng, và tính tuần hoàn làm cho chúng bị chặn và đặt chúng vào một không gian Banach với chuẩn sup. Trên một đa tạp đóng tổng quát, không có phép phủ bằng một không gian tuyến tính. Anosov làm việc với các lát cắt liên tục dọc theo các quỹ đạo, được viết trong các bản đồ địa phương qua ánh xạ mũ, và tính compact của đa tạp cho các cận đều mà tính tuần hoàn đã cho. Tính liên tục của phép tách và các hằng số đều $C$ và $\lambda$ thay thế cho các đường riêng cố định của $A$. Ông cũng chứng minh rằng các dòng trắc địa này là ergodic, mở rộng công trình của Hopf về các mặt. Bạn nên đối chiếu các phát biểu chính xác với chuyên khảo.
:::

::: solution exr:sst-peixoto-paper
1. Một trường vectơ $C^1$ trên một mặt compact định hướng được là ổn định cấu trúc khi và chỉ khi ba điều kiện được thỏa mãn. Nó có hữu hạn điểm kỳ dị và hữu hạn quỹ đạo đóng, tất cả đều điển hình (hyperbolic). Không có quỹ đạo nào nối hai điểm yên ngựa, và các tập giới hạn $\alpha$ và $\omega$ của mọi quỹ đạo là các điểm kỳ dị hoặc các quỹ đạo đóng. Đây là @thm:sst-peixoto với điều kiện 3 được viết qua các tập giới hạn.
2. Ông dùng tô pô $C^1$ trên không gian các trường vectơ: hai trường là gần nhau khi các trường và các đạo hàm cấp một của chúng gần nhau đều. Đây là tô pô của khoảng cách $C^1$ trong @def:sst-c1-distance, được đọc trong các bản đồ.
3. Một đường nối yên ngựa được loại bỏ bằng một phép quay nhỏ của trường trong một hộp nhỏ quanh một điểm của đường nối. Phép quay đẩy đường phân lưu không ổn định sang một phía của đường phân lưu ổn định, như $\varepsilon$ làm trong @prop:sst-saddle-connection, mà không tạo ra đường nối mới. Bạn nên kiểm tra các chi tiết trong bài báo.
:::

::: solution exr:sst-compute-periods
1. Các hàm `GridPeriod`, `Order` và `Pisano` của gói cho cùng kết quả, và chu kỳ bằng $\pi(N)/2$ với $3 \le N \le 200$ ($\pi(N)$ chẵn với $N \ge 3$). Chu kỳ lớn nhất là $300$, tại $N = 150$, và chu kỳ bằng $3N$ chỉ tại $N = 10$ và $N = 50$.
2. Vì $F_{m+1} = F_m + F_{m-1} \equiv F_{m-1}$, đẳng thức Cassini cho $F_{m-1}^2 \equiv (-1)^m$ modulo $F_m$. Khi đó $M^m = \left(\begin{smallmatrix} F_{m+1} & F_m \\ F_m & F_{m-1} \end{smallmatrix}\right) \equiv F_{m-1} I$, và $A^m = M^{2m} \equiv F_{m-1}^2 I \equiv (-1)^m I$. Với $m$ chẵn, điều này là $I$, nên chu kỳ chia hết $m$; với $m$ lẻ, $A^{2m} \equiv I$, nên chu kỳ chia hết $2m$.
3. $F_{10} = 55$ cho $10$, $F_{11} = 89$ cho $22$, $F_{12} = 144$ cho $12$, $F_{13} = 233$ cho $26$, và $F_{14} = 377$ cho $14$. Trong mỗi trường hợp, chu kỳ chính là $m$ hoặc $2m$.
:::

::: solution exr:sst-lean
Với một ma trận được viết dưới dạng `!![a, b; c, d]`, bổ đề `Matrix.det_fin_two_of` tính định thức. Bổ đề `Matrix.mul_fin_two` nhân hai ma trận như vậy, và `Matrix.one_fin_two` viết ma trận đơn vị dưới cùng dạng đó. `norm_num` hoàn tất phần số học, và hiệu của hai ma trận tường minh được tính theo từng phần tử. Tệp dưới đây biên dịch được với Mathlib cùng các lệnh nhập hẹp được nêu.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

/-- The matrix of the cat map. -/
def catA : Matrix (Fin 2) (Fin 2) ℤ := !![2, 1; 1, 1]

/-- The cat map preserves area: det A = 1. -/
theorem catA_det : catA.det = 1 := by
  rw [catA, Matrix.det_fin_two_of]
  norm_num

/-- A² = [[5, 3], [3, 2]]. -/
theorem catA_sq : catA * catA = !![5, 3; 3, 2] := by
  rw [catA, Matrix.mul_fin_two]
  norm_num

/-- det(A² - I) = -5, so f_A has five points of period dividing 2. -/
theorem catA_sq_sub_one_det : (catA * catA - 1).det = -5 := by
  rw [catA_sq, Matrix.one_fin_two]
  have : (!![5, 3; 3, 2] - !![1, 0; 0, 1] : Matrix (Fin 2) (Fin 2) ℤ) = !![4, 3; 3, 1] := by
    ext i j
    fin_cases i <;> fin_cases j <;> rfl
  rw [this, Matrix.det_fin_two_of]
  norm_num
```
:::
