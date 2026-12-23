---
title: Định lý Rouché
source: content/N5-complex-analysis/07-argument-principle/03-argp-rouche.md
source_hash: "1ca0fb97"
translator: agent
reviewed_by: ""
---

Để đếm các không điểm của $f$ bên trong một đường cong, ta có thể so sánh $f$ với một hàm đơn giản hơn $g$ mà ta biết các không điểm. Nếu hai hàm gần nhau trên đường cong, so với độ lớn của $f$, thì chúng có cùng số không điểm bên trong.

## Định lý

::: theorem thm:argp-rouche (Định lý Rouché) {lean="none: rests on thm:argp-argument-principle"}
Cho $U$ mở, và cho $f$ và $g$ chỉnh hình trên $U$. Cho $\Gamma$ là một chu trình trong $U$ với $n(\Gamma, w) = 0$ với mọi $w \notin U$. Nếu
$$ |f(z) - g(z)| < |f(z)| \qquad \text{với mọi } z \in \Gamma^* , $$ {#eq:argp-rouche}
thì $\sum_a n(\Gamma, a) \, m_a(f) = \sum_a n(\Gamma, a) \, m_a(g)$, trong đó $m_a(f)$ và $m_a(g)$ là cấp của các không điểm của $f$ và $g$ tại $a$. Đặc biệt, nếu $\gamma$ chạy một lần quanh một miền bị chặn $D$ với $\bar D \subseteq U$, thì $f$ và $g$ có cùng số không điểm trong $D$.
:::

::: proof
Theo @eq:argp-rouche, $f(z) \ne 0$ và $g(z) \ne 0$ trên $\Gamma^*$. Tập $V$ các điểm của $U$ nơi $f \ne 0$ và $g \ne 0$ chứa $\Gamma^*$, và trên $V$ thương $h = g/f$ chỉnh hình. Chia @eq:argp-rouche cho $|f(z)|$ ta được $|1 - h(z)| < 1$ trên $\Gamma^*$. Vậy mỗi đường cong đóng của $h \circ \Gamma$ nằm trong đĩa $D(1, 1)$. Tập $\mathbb{C} \setminus D(1, 1)$ liên thông, không bị chặn và chứa $0$, nên $0$ nằm trong thành phần không bị chặn của phần bù của ảnh, và $n(h \circ \Gamma, 0) = 0$ theo @thm:cint-index-integer. Theo @eq:argp-substitution và @eq:argp-log-rules,
$$ \frac{1}{2\pi i} \oint_\Gamma \frac{g'}{g} \, dz - \frac{1}{2\pi i} \oint_\Gamma \frac{f'}{f} \, dz = \frac{1}{2\pi i} \oint_\Gamma \frac{h'}{h} \, dz = n(h \circ \Gamma, 0) = 0 . $$
Cho $U_0$ là hợp của các thành phần của $U$ có giao với $\Gamma^*$. Nó là mở, và cả $f$ lẫn $g$ đều không đồng nhất bằng $0$ trên một thành phần nào của $U_0$. Nếu $W$ là một thành phần khác của $U$, bao đóng của nó liên thông và không giao $\Gamma^*$, và các điểm biên của nó nằm ngoài $U$. Vậy chỉ số không đổi trên $\bar W$ và bằng $0$ tại các điểm biên của nó, và $n(\Gamma, w) = 0$ với mọi $w \notin U_0$. Theo @thm:argp-argument-principle trên $U_0$, cả hai tích phân đều là các tổng trong phát biểu.
:::

Ta gọi @thm:argp-rouche là **định lý Rouché**. Nó thường được phát biểu với $g = f + h$: nếu $|h| < |f|$ trên đường cong, thì $f + h$ có số không điểm bên trong bằng số không điểm của $f$. Hàm $h$ là một nhiễu quá nhỏ để thay đổi kết quả đếm.

Hình ảnh là một cuộc dạo quanh một cái cột tại $0$. Một người đi dọc $f(\gamma)$, và con chó của anh ta đi dọc $g(\gamma)$ với sợi dây xích luôn ngắn hơn khoảng cách từ người đến cột. Khi đó con chó đi quanh cột số lần bằng số lần của người. @fig:argp-rouche cho thấy một cuộc dạo như vậy.

::: figure fig:argp-rouche {fig=n5-argp-rouche width=0.5}
Ảnh của đường tròn đơn vị qua $f(z) = z^3 - 3z/10$ (người) và $g(z) = f(z) + 7/20 + z/4$ (con chó), với sợi dây xích từ $f(z)$ đến $g(z)$ được vẽ tại $40$ điểm. Trên đường tròn $|f| \ge 7/10$ và sợi dây xích dài nhiều nhất $3/5$, nên nó không bao giờ đi qua $0$. Cả hai đường cong đều quấn ba lần quanh $0$.
:::

## Lại định lý cơ bản của đại số

Cho $p(z) = z^n + c_{n-1} z^{n-1} + \dots + c_0$ với $n \ge 1$. Lấy $f(z) = z^n$ và $R > \max(1, |c_0| + \dots + |c_{n-1}|)$. Trên $|z| = R$,
$$ |p(z) - z^n| \le \sum_{k < n} |c_k| R^k \le R^{n-1} \sum_{k < n} |c_k| < R^n = |z^n| . $$
Theo định lý Rouché, $p$ có $n$ không điểm trong $D(0, R)$, như $z^n$. Điều này chứng minh định lý cơ bản của đại số lần thứ hai (@thm:cif-fta), cùng với số lượng các không điểm và một cận cho độ lớn của chúng.

Cùng phép so sánh cho các không điểm của đa thức trong các đĩa và trong các hình vành khăn. Trên một đường tròn, chọn số hạng của đa thức lớn nhất ở đó, và so sánh đa thức với số hạng đó.

::: example ex:argp-quintic (Các không điểm trong một hình vành khăn)
Cho $p(z) = z^5 + 3z + 1$. Trên $|z| = 1$, so sánh $p$ với $f(z) = 3z$. Khi đó $|p - f| = |z^5 + 1| \le 2 < 3 = |f|$, nên $p$ có một không điểm trong đĩa đơn vị, như $3z$. Trên $|z| = 2$, so sánh với $z^5$: $|3z + 1| \le 7 < 32$, nên $p$ có năm không điểm trong $D(0, 2)$. Không có không điểm nào nằm trên đường tròn $|z| = 1$. Vậy bốn không điểm nằm trong hình vành khăn $1 < |z| < 2$. @fig:argp-annulus cho thấy chúng.
:::

::: figure fig:argp-annulus {fig=n5-argp-annulus width=0.45}
Các không điểm của $z^5 + 3z + 1$ và các đường tròn $|z| = 1$ và $|z| = 2$ của phép đếm Rouché. Một không điểm, gần $-0.33$, nằm trong đĩa đơn vị, và bốn không điểm nằm trong hình vành khăn được tô bóng, với môđun $1.26$ và $1.37$.
:::

## Các không điểm phụ thuộc liên tục vào các hệ số

::: corollary cor:argp-roots-continuous (Các nghiệm di chuyển liên tục) {lean="none: rests on thm:argp-rouche"}
Cho $p$ là một đa thức bậc $n$ có một không điểm cấp $m$ tại $a$, và cho $\varepsilon > 0$ nhỏ hơn khoảng cách từ $a$ đến các không điểm khác của $p$. Khi đó có $\eta > 0$ sao cho mọi đa thức $q$ bậc không quá $n$ có các hệ số sai khác các hệ số của $p$ ít hơn $\eta$ có đúng $m$ không điểm trong $D(a, \varepsilon)$.
:::

::: proof
Đường tròn $C(a, \varepsilon)$ không chứa không điểm nào của $p$, nên $\delta = \min_{|z - a| = \varepsilon} |p(z)| > 0$. Đặt $\rho = |a| + \varepsilon$. Nếu mỗi hệ số của $q - p$ có môđun nhỏ hơn $\eta$, thì trên đường tròn $|q(z) - p(z)| < \eta (1 + \rho + \dots + \rho^n)$. Chọn $\eta$ với $\eta (1 + \rho + \dots + \rho^n) \le \delta$. Khi đó $|q - p| < |p|$ trên đường tròn, và $q$ có $m$ không điểm trong $D(a, \varepsilon)$ theo @thm:argp-rouche.
:::

Một không điểm kép có thể tách thành hai không điểm đơn dưới một thay đổi nhỏ, như $z^2 - \eta$ cho thấy, nhưng hai không điểm này vẫn ở gần không điểm cũ. Chúng di chuyển liên tục, nhưng không trơn: $\pm \sqrt{\eta}$ di chuyển nhanh hơn $\eta$.

::: check chk:argp-rouche
1. Chứng tỏ rằng $z^4 + 6z + 3$ có một không điểm trong đĩa đơn vị và bốn không điểm trong $D(0, 2)$.
2. $z^6 - 5z^4 + z - 1$ có bao nhiêu không điểm trong đĩa đơn vị?
3. Trên đường tròn đơn vị, @eq:argp-rouche có đúng với $f(z) = z$ và $g(z) = 2z$ không? Nó có đúng khi đổi vai trò của $f$ và $g$ không?
:::
