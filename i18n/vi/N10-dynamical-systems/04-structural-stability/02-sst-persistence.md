---
title: Sự tồn tại tiếp của các điểm bất động hyperbolic
source: content/N10-dynamical-systems/04-structural-stability/02-sst-persistence.md
source_hash: "7a039f05"
translator: agent
reviewed_by: ""
---

Một điểm bất động của $f$ là một không điểm của $f(x) - x$. Nếu đạo hàm $Df(p) - I$ của hàm này khả nghịch tại không điểm $p$, thì một thay đổi nhỏ của hàm dịch chuyển không điểm một chút và không phá hủy nó. Đó là nội dung của định lý hàm ẩn, và tính khả nghịch của $Df(p) - I$ nghĩa là $1$ không phải là một trị riêng của $Df(p)$. Một điểm bất động hyperbolic thỏa điều này, và nó vẫn là hyperbolic. Mục này chứng minh cả hai sự kiện bằng một ánh xạ co, rồi chứng minh rằng một vi phôi của một khoảng có các điểm bất động hyperbolic là ổn định cấu trúc.

## Các điểm bất động dịch chuyển liên tục

Cho $A$ là một ma trận $n \times n$ không có trị riêng nào trên đường tròn đơn vị. Với $|z| = 1$, ma trận $A - zI$ khả nghịch, và $z \mapsto \lVert (A - zI)^{-1} \rVert$ liên tục trên đường tròn, nên
$$ m(A) = \min_{|z| = 1} \frac{1}{\lVert (A - zI)^{-1} \rVert} > 0 . $$ {#eq:sst-margin}
Nếu $\lVert B - A \rVert < m(A)$ và $|z| = 1$, thì $B - zI = (A - zI)\big( I + (A - zI)^{-1}(B - A) \big)$, và thừa số thứ hai khả nghịch theo chuỗi Neumann, vì $\lVert (A - zI)^{-1}(B - A) \rVert < 1$. Vậy $B$ cũng không có trị riêng nào trên đường tròn đơn vị. Trên đoạn $A + t(B - A)$, $0 \le t \le 1$, không trị riêng nào vượt qua đường tròn, và các trị riêng dịch chuyển liên tục theo $t$, nên $B$ có số trị riêng bên trong đường tròn bằng $A$.

::: theorem thm:sst-persistence (Sự tồn tại tiếp của một điểm bất động hyperbolic)
Cho $f$ là một ánh xạ $C^1$ từ một tập mở $U \subseteq \mathbb{R}^n$ vào $\mathbb{R}^n$ có một điểm bất động hyperbolic $p$, và cho $A = Df(p)$ và $L = (A - I)^{-1}$. Có $r > 0$ và $\varepsilon > 0$ với tính chất sau. Cho $B$ là hình cầu đóng bán kính $r$ tâm $p$. Mọi ánh xạ $C^1$ $g \colon U \to \mathbb{R}^n$ với $d_1(f, g) \le \varepsilon$ trên $B$ có đúng một điểm bất động $p_g$ trong $B$. Nó là hyperbolic, $Dg(p_g)$ có số trị riêng bên trong đường tròn đơn vị bằng $A$, và
$$ \lVert p_g - p \rVert \le 2 \lVert L \rVert \, d_1(f, g) . $$ {#eq:sst-move}
:::

::: proof
Ma trận $A - I$ khả nghịch, vì $1$ không phải là một trị riêng của $A$. Đặt $\eta = \min\big( 1/(4\lVert L \rVert), \, m(A)/3 \big)$. Chọn $r$ với $B \subseteq U$ và $\lVert Df(x) - A \rVert \le \eta$ với $x \in B$, điều này làm được vì $Df$ liên tục. Đặt $\varepsilon = \min\big( \eta, \, r/(2\lVert L \rVert) \big)$ và $\delta = d_1(f, g) \le \varepsilon$. Một điểm bất động của $g$ là một điểm bất động của
$$ \Phi(x) = x - L\big( g(x) - x \big) , $$
vì $L$ khả nghịch. Đạo hàm của nó là $D\Phi(x) = I - L(Dg(x) - I) = L\big( (A - I) - (Dg(x) - I) \big) = L(A - Dg(x))$. Với $x \in B$,
$$ \lVert A - Dg(x) \rVert \le \lVert A - Df(x) \rVert + \lVert Df(x) - Dg(x) \rVert \le \eta + \delta \le \frac{1}{2\lVert L \rVert} , $$
nên $\lVert D\Phi(x) \rVert \le \frac12$. Hình cầu là lồi, nên $\Phi$ có hằng số Lipschitz $\frac12$ trên $B$. Vì $f(p) = p$, ta có $\Phi(p) - p = -L(g(p) - f(p))$, với chuẩn không quá $\lVert L \rVert \delta$. Vậy với $x \in B$,
$$ \lVert \Phi(x) - p \rVert \le \lVert \Phi(x) - \Phi(p) \rVert + \lVert \Phi(p) - p \rVert \le \frac r2 + \lVert L \rVert \varepsilon \le r , $$
và $\Phi$ ánh xạ tập đầy đủ $B$ vào chính nó. Theo @thm:cmap-banach nó có đúng một điểm bất động $p_g$ trong $B$. Cùng ước lượng đó với $x = p_g$ cho $\lVert p_g - p \rVert \le \frac12 \lVert p_g - p \rVert + \lVert L \rVert \delta$, đó là @eq:sst-move. Cuối cùng $\lVert Dg(p_g) - A \rVert \le \eta + \delta \le 2m(A)/3 < m(A)$, nên theo nhận xét trước định lý, $Dg(p_g)$ là hyperbolic với số trị riêng bên trong đường tròn bằng $A$.
:::

Nói riêng, một điểm hút vẫn là một điểm hút và một điểm yên ngựa vẫn là một điểm yên ngựa với cùng các số chiều, và điểm bất động phụ thuộc liên tục vào $g$. Chứng minh cũng cho một thuật toán: lặp $\Phi$ bắt đầu từ $p$. Đây là phương pháp Newton với đạo hàm được giữ cố định tại $p$, và nó hội tụ với tốc độ $\frac12$ hoặc tốt hơn.

Với một họ ánh xạ, định lý hàm ẩn nói nhiều hơn. Cho $f_\mu(x)$ là $C^1$ theo $(\mu, x) \in \mathbb{R} \times U$, và cho $p_0$ là một điểm bất động của $f_{\mu_0}$ sao cho $1$ không phải là một trị riêng của $D_x f_{\mu_0}(p_0)$. Áp dụng @thm:bder-implicit-function cho $F(\mu, x) = f_\mu(x) - x$, có đạo hàm theo $x$ khả nghịch tại $(\mu_0, p_0)$. Gần $\mu_0$, các điểm bất động của $f_\mu$ gần $p_0$ tạo thành một đường cong $C^1$ $p(\mu)$, và lấy đạo hàm $f_\mu(p(\mu)) = p(\mu)$ cho
$$ p'(\mu) = -\big( D_x f_\mu(p(\mu)) - I \big)^{-1} \, \partial_\mu f_\mu(p(\mu)) . $$ {#eq:sst-branch}
Công thức không dùng được ở nơi $D_x f_\mu - I$ suy biến. Ở đó các điểm bất động có thể va nhau và biến mất, như trong ví dụ tiếp theo.

::: example ex:sst-fold-family (Một họ có hai nếp gấp)
Cho $f_\mu(x) = x + 0.2(\mu + x - x^3)$ trên $\mathbb{R}$. Các điểm bất động của nó là các nghiệm của $\mu = x^3 - x$, và $f_\mu'(x) = 1 + 0.2(1 - 3x^2)$. Một điểm bất động với $|x| < \sqrt{11/3}$, tức là với $|\mu| < 5.1$, là hyperbolic trừ khi $x = \pm 1/\sqrt3$, nơi $\mu = \mp 2/(3\sqrt3) = \mp 0.385$. Tại $x = \pm\sqrt{11/3}$ đạo hàm bằng $-1$. Với $|\mu| < 0.385$ có ba điểm bất động, hai điểm ngoài hút và điểm giữa đẩy. Với $|\mu| > 0.385$ có một điểm. Dọc mỗi nhánh, @eq:sst-branch cho $p'(\mu) = 1/(3p^2 - 1)$, và giá trị này tiến ra vô cùng tại các nếp gấp (@exr:sst-persistence-family).
:::

@fig:sst-persistence vẽ các điểm bất động trong mặt phẳng $(\mu, x)$. Xa hai nếp gấp, mỗi điểm bất động là hyperbolic và dịch chuyển trơn theo $\mu$, như @thm:sst-persistence nói. Tại một nếp gấp, một điểm bất động hút và một điểm bất động đẩy gặp nhau, và với $\mu$ vượt quá nếp gấp thì cả hai biến mất. Đây là các rẽ nhánh yên-nút của Chương 5.

::: figure fig:sst-persistence {fig=n10-sst-persistence width=0.65}
Các điểm bất động của $f_\mu(x) = x + 0.2(\mu + x - x^3)$ theo $\mu$, tức là đường bậc ba $\mu = x^3 - x$: hút (màu nhấn) và đẩy (nét đứt). Chương trình theo dõi các nhánh theo $\mu$ bằng ánh xạ co của @thm:sst-persistence và kiểm tra rằng chúng nằm trên đường bậc ba. Chúng dịch chuyển liên tục khi còn là hyperbolic, và va nhau tại hai nếp gấp $\mu = \pm 0.385$ (các chấm rỗng, với các đường thẳng đứng nét đứt), nơi $f_\mu'(x) = 1$.
:::

Định lý áp dụng được cho một điểm tuần hoàn hyperbolic $p$ có chu kỳ nguyên tố $k$, đó là một điểm bất động hyperbolic của $f^k$ (@def:hgr-hyperbolic-fixed-point). Nếu $g$ gần $f$ theo nghĩa $C^1$ trên một lân cận của quỹ đạo của $p$, thì $g^k$ gần $f^k$ theo nghĩa $C^1$ gần $p$ (@exr:sst-periodic-persistence). Vậy $g$ có một điểm tuần hoàn hyperbolic gần $p$ với chu kỳ chia hết $k$. Chu kỳ nguyên tố của nó là $k$ khi $g$ đủ gần, vì các điểm của quỹ đạo của nó nằm gần $k$ điểm phân biệt của quỹ đạo của $p$.

## Các vi phôi của một khoảng

Trên một khoảng, động lực của một ánh xạ tăng được quyết định bởi các điểm bất động của nó. Giữa hai điểm bất động kề nhau, mọi quỹ đạo dịch chuyển theo một hướng, về phía một trong hai điểm đó. Hai ánh xạ như vậy có cùng một mẫu điểm bất động thì liên hợp với nhau.

::: lemma lem:sst-fundamental-domain (Không có điểm bất động ở bên trong)
Cho $f$ là một phép đồng phôi tăng của $[a, b]$ và $g$ là một phép đồng phôi tăng của $[c, d]$, với $f(x) > x$ khi $a < x < b$ và $g(y) > y$ khi $c < y < d$. Khi đó có một phép đồng phôi tăng $h$ từ $[a, b]$ lên $[c, d]$ với $h \circ f = g \circ h$. Điều tương tự đúng nếu $f(x) < x$ và $g(y) < y$ bên trong các khoảng.
:::

::: proof
Cố định $x_0$ trong $(a, b)$ và đặt $x_k = f^k(x_0)$ với $k \in \mathbb{Z}$. Dãy này tăng. Giới hạn của nó khi $k \to \infty$ là một điểm bất động của $f$ trong $(x_0, b]$, nên nó là $b$, và tương tự $x_k \to a$ khi $k \to -\infty$. Vậy các khoảng $I_k = [x_k, x_{k+1})$ phủ $(a, b)$ mà không chồng lên nhau. Làm tương tự với $g$ với các điểm $y_k = g^k(y_0)$ cho một $y_0$ nào đó trong $(c, d)$; chúng dần tới $d$ và tới $c$. Cho $h_0$ là một phép đồng phôi tăng bất kỳ từ $[x_0, x_1]$ lên $[y_0, y_1]$, chẳng hạn phép đồng phôi tuyến tính. Định nghĩa
$$ h(x) = g^k\big( h_0( f^{-k}(x) ) \big) \quad \text{với } x \in I_k , \qquad h(a) = c , \quad h(b) = d . $$
Trên $I_k$, $h$ là một phép đồng phôi tăng lên $[y_k, y_{k+1})$, và các mảnh khớp với nhau: khi $x$ tăng tới $x_{k+1}$ trong $I_k$, $h(x) \to g^k(h_0(x_1)) = y_{k+1} = h(x_{k+1})$. Vậy $h$ là một song ánh tăng từ $[a, b]$ lên $[c, d]$, do đó là một phép đồng phôi. Với $x \in I_k$ ta có $f(x) \in I_{k+1}$, và
$$ h(f(x)) = g^{k+1}\big( h_0( f^{-k-1}(f(x)) ) \big) = g\big( g^k( h_0( f^{-k}(x) ) ) \big) = g(h(x)) . $$
Trường hợp thứ hai là trường hợp thứ nhất áp dụng cho $f^{-1}$ và $g^{-1}$.
:::

Chứng minh cho thấy một phép liên hợp có bao nhiêu tự do: $h_0$ trên miền cơ bản $[x_0, f(x_0)]$ là tùy ý. Nói riêng, phép liên hợp không nhất thiết trơn ngay cả khi $f$ và $g$ trơn, vì không có lý do gì để $h$ khả vi tại $a$ và $b$.

::: theorem thm:sst-interval (Các vi phôi ổn định của một khoảng)
Cho $f$ là một vi phôi $C^1$ tăng của $[0, 1]$ mà mọi điểm bất động đều hyperbolic, tức là $f'(p) \ne 1$ tại mọi điểm bất động $p$. Khi đó $f$ là ổn định cấu trúc.
:::

::: proof
Các đầu mút $0$ và $1$ là các điểm bất động. Một điểm bất động hyperbolic là cô lập, nên theo tính compact có hữu hạn điểm như vậy, $0 = p_0 < p_1 < \cdots < p_m = 1$. Trên mỗi $(p_{i-1}, p_i)$ hàm $f(x) - x$ không có không điểm, nên nó có một dấu không đổi $s_i$. Vì $f'(p_i) \ne 1$, hàm $f(x) - x$ đổi dấu tại mỗi $p_i$ ở bên trong, nên các dấu luân phiên nhau.

Chọn $r > 0$ nhỏ hơn một nửa các khoảng cách giữa các $p_i$, với $|f'(x) - 1| \ge c_1 > 0$ trên mỗi $J_i = [p_i - r, p_i + r] \cap [0, 1]$. Ngoài hợp của các $J_i$, $|f(x) - x| \ge c_2 > 0$ theo tính compact. Cho $g$ là một vi phôi tăng của $[0, 1]$ với $d_1(f, g) < \varepsilon = \min(c_1, c_2, c_1 r)$. Mọi ánh xạ $C^1$ $g$ với $d_1(f, g) < \min_{[0, 1]} f'$ đều có $g' > 0$, nên gần $f$ điều kiện $g$ tăng tự nó được thỏa. Khi đó $g(x) - x$ không có không điểm ngoài các $J_i$, với cùng dấu như $f(x) - x$. Trên $J_i$, đạo hàm $g' - 1$ của nó có dấu của $f' - 1$ và không có không điểm, nên $g(x) - x$ đơn điệu ngặt và có nhiều nhất một không điểm ở đó. Tại các đầu mút của $J_i$ nằm trong $(0, 1)$, $|f(x) - x| \ge c_1 r \ge \varepsilon > |g(x) - f(x)|$, nên $g(x) - x$ có dấu của $f(x) - x$ ở đó, và dấu này đổi qua $J_i$. Vậy $g$ có đúng một điểm bất động $q_i$ trong mỗi $J_i$, với $q_0 = 0$ và $q_m = 1$, và $g(x) - x$ có dấu $s_i$ trên $(q_{i-1}, q_i)$.

Theo @lem:sst-fundamental-domain, áp dụng cho $f$ trên $[p_{i-1}, p_i]$ và $g$ trên $[q_{i-1}, q_i]$, có một phép đồng phôi tăng $h_i$ từ $[p_{i-1}, p_i]$ lên $[q_{i-1}, q_i]$ với $h_i \circ f = g \circ h_i$. Các ánh xạ $h_i$ trùng nhau tại các đầu mút chung, vì mỗi ánh xạ gửi $p_i$ tới $q_i$. Gộp lại, chúng tạo thành một phép đồng phôi $h$ của $[0, 1]$ với $h \circ f = g \circ h$.
:::

Không thể bỏ điều kiện này. Gần một điểm bất động với $f'(p) = 1$, một thay đổi nhỏ của $f$ có thể tạo ra hoặc phá hủy các điểm bất động (@exr:sst-cubic, @exr:sst-linear-line). Đây là trường hợp một chiều của các hệ Morse-Smale ở @sec:sst-morse-smale.

::: check chk:sst-persistence
1. Với $f(x) = 2x$ và $g(x) = 2x + \delta \cos x$, ước lượng điểm bất động của $g$ gần $0$ bằng @eq:sst-move, và so sánh nó với một bước lặp của $\Phi$ bắt đầu từ $0$.
2. Trong @ex:sst-fold-family, $f_{0.2}$ có bao nhiêu điểm bất động, và những điểm nào trong số đó hút?
3. Vì sao chứng minh của @thm:sst-interval cần $\varepsilon \le c_1 r$ chứ không chỉ $\varepsilon \le c_1$?
:::
