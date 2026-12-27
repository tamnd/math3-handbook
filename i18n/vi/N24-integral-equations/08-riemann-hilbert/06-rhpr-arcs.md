---
title: "Cung và bước nhảy của hệ số"
source: content/N24-integral-equations/08-riemann-hilbert/06-rhpr-arcs.md
source_hash: "ee408790"
translator: agent
reviewed_by: ""
---

Cánh máy bay, vết nứt trong một tấm phẳng và ăng ten phẳng dẫn đến các phương trình trên một cung, không phải trên một đường cong kín. Phương pháp của các mục trước cũng dùng được cho một cung. Các đầu mút mang đến một điều mới: ta phải nói rõ $\Phi$ được phép có dáng điệu nào ở đó. Mỗi lựa chọn cho một lớp nghiệm, và mỗi lớp có chỉ số riêng của nó.

Trong mục này, $\Gamma$ là một cung thuộc lớp $C^2$ từ $a$ đến $b$ như trong @sec:plem-arcs. Phía trái vẫn là phía $+$. Phần bù của $\Gamma$ là liên thông, nên $\Phi$ là một hàm chỉnh hình duy nhất, có giới hạn $\Phi^+$ từ bên trái và giới hạn $\Phi^-$ từ bên phải tại mỗi điểm của $\Gamma$ khác $a$ và $b$.

## Các lớp nghiệm

::: definition def:rhpr-class (Các lớp tại đầu mút) {lean="none: thư viện không có giá trị biên trên một cung"}
Cho $B$ là một tập con của $\{a, b\}$. Hàm $\Phi$ thuộc *lớp $B$* nếu nó có các tính chất sau.

1. $\Phi$ chỉnh hình trên $\mathbb{C} \setminus \Gamma$ và có bậc hữu hạn ở vô cực. Tại các điểm của $\Gamma \setminus \{a, b\}$, hàm này có các giới hạn liên tục $\Phi^+$ và $\Phi^-$ từ hai phía.
2. Nếu $c$ là một đầu mút thuộc $B$, thì $\Phi$ *gần như bị chặn* tại $c$: $|z - c|^\varepsilon \, \Phi(z) \to 0$ khi $z \to c$ với mỗi $\varepsilon > 0$.
3. Nếu $c$ là một đầu mút không thuộc $B$, thì có các số $M$ và $\delta < 1$ sao cho $|\Phi(z)| \le M |z - c|^{-\delta}$ gần $c$.
:::

Hàm lôgarit gần như bị chặn, và @prop:plem-ends cho thấy rằng một tích phân Cauchy có thể có một lôgarit tại đầu mút. Cận với $\delta < 1$ làm cho $\Phi$ khả tích trên $\Gamma$. Nếu ta cho phép $\delta = 1$, thì $\frac{1}{z - c}$ sẽ là một nghiệm với $G = 1$ và $g = 0$. Tập $B = \varnothing$ cho lớp lớn nhất.

Cho $0 < \alpha < 1$ và cho $G \in C^\alpha(\Gamma)$ không có không điểm. Trên một cung không có đường nào chạy hết một vòng kín, nên @lem:rhpr-logarithm cho một lôgarit $h$ của $G$ trên toàn bộ $\Gamma$, và $h \in C^\alpha(\Gamma)$. Ta đặt
$$ \gamma_a = n_a - \frac{h(a)}{2\pi i} , \qquad \gamma_b = n_b + \frac{h(b)}{2\pi i} , $$ {#eq:rhpr-exponents}
trong đó các số nguyên $n_a$ và $n_b$ được chọn cho lớp $B$ như sau:

- Nếu $c \in B$, thì $0 \le \operatorname{Re} \gamma_c < 1$.
- Nếu $c \notin B$, thì $-1 < \operatorname{Re} \gamma_c \le 0$.

Cách chọn này xác định cả hai số nguyên. *Chỉ số của lớp* và nghiệm chính tắc của lớp là
$$ \kappa = -(n_a + n_b) , \qquad X(z) = (z - a)^{n_a} (z - b)^{n_b} \, e^{(Ch)(z)} . $$ {#eq:rhpr-arc-canonical}
Trong hai số mũ, dấu đứng trước $h$ khác nhau, vì $\Gamma$ bắt đầu ở $a$ và kết thúc ở $b$. Nếu ta lấy $h + 2\pi i k$ thay cho $h$, thì $n_a$ trở thành $n_a + k$ và $n_b$ trở thành $n_b - k$. Chỉ số và $X$ không đổi, vì tích phân Cauchy của hằng số $2\pi i k$ là $k \log \frac{z - b}{z - a}$.

Nếu ta bỏ một đầu mút $c$ ra khỏi $B$, thì $n_c$ giảm đi 1 và $\kappa$ tăng thêm 1. Chỉ khi $\operatorname{Re} \gamma_c = 0$ thì không có gì thay đổi.

## Định lý

Ta cần tính trơn của tích phân Cauchy cho đến tận một đầu mút mà ở đó mật độ bằng 0.

::: lemma lem:rhpr-ends (Tính trơn đến tận đầu mút) {lean="none: dựa trên thm:plem-privalov, mà thư viện không có"}
Cho $0 < \alpha < 1$ và $\varphi \in C^\alpha(\Gamma)$. Mỗi điểm của $\Gamma \setminus \{a, b\}$ có một lân cận trong $\Gamma$ mà trên đó $(C\varphi)^+$ và $(C\varphi)^-$ liên tục Hölder với số mũ $\alpha$. Nếu $c$ là một đầu mút và $\varphi(c) = 0$, thì điều này cũng đúng gần $c$, và khi đó cả hai giới hạn tại $c$ đều là giới hạn của $(C\varphi)(z)$ khi $z \to c$.
:::

::: proof
Trước hết, cho $c$ là một điểm trong. Sau một phép tịnh tiến và một phép quay, ta có $c = 0$, và gần 0 thì $\Gamma$ là đồ thị của một hàm $y = f(x)$ thuộc lớp $C^2$ với $f(0) = f'(0) = 0$. Ta giữ đồ thị này khi $|x| \le r$, và nhân $f$ với một hàm trơn bằng 1 khi $|x| \le r$ và bằng 0 khi $|x| \ge 2r$. Với $r$ nhỏ, đồ thị mới nằm gần trục $x$, và trùng với trục này khi $|x| \ge 2r$. Ta nối các điểm $-3r$ và $3r$ của đồ thị bằng một đường cong lớn ở phía trái. Như vậy ta được một đường cong kín $\Gamma_1$ thuộc lớp $C^2$, chứa phần $|x| \le r$ của $\Gamma$ và có cùng phía trái ở đó.

Cho $\eta$ là một hàm trơn bằng 1 gần 0 và bằng 0 ở ngoài phần $|x| < r$. Khi đó $\varphi = \eta\varphi + (1 - \eta)\varphi$. Tích phân Cauchy của số hạng thứ hai chỉnh hình gần 0, vì mật độ của nó bằng 0 ở đó. Số hạng thứ nhất là một mật độ thuộc $C^\alpha(\Gamma_1)$. Theo @thm:plem-privalov, tích phân Cauchy của số hạng này có các giới hạn thuộc $C^\alpha(\Gamma_1)$.

Bây giờ cho $c$ là một đầu mút với $\varphi(c) = 0$. Ta kéo dài cung ra ngoài $c$ và đặt $\varphi = 0$ trên phần mới, như trong chứng minh của @prop:plem-ends. Việc này không làm thay đổi giá trị nào của $C\varphi$, mật độ mới liên tục Hölder với cùng số mũ, và $c$ là một điểm trong. Bước nhảy $\varphi(c)$ bằng 0, nên hai giới hạn tại $c$ trùng nhau.
:::

::: theorem thm:rhpr-arcs (Bài toán Riemann-Hilbert trên một cung) {lean="none: dựa trên thm:plem-privalov và prop:plem-ends, mà thư viện không có"}
Cho $0 < \alpha < 1$, cho $G \in C^\alpha(\Gamma)$ không có không điểm, cho $B \subseteq \{a, b\}$, và cho $\kappa$ và $X$ như trong @eq:rhpr-arc-canonical.

1. Hàm $X$ thuộc lớp $B$, không có không điểm ở ngoài $\Gamma$, $X^+ = GX^-$ trên $\Gamma \setminus \{a, b\}$, và $z^\kappa X(z) \to 1$ khi $z \to \infty$. Gần một đầu mút $c$, thương $\frac{|X(z)|}{|z - c|^{\operatorname{Re} \gamma_c}}$ nằm giữa hai số dương.
2. Các nghiệm của $\Phi^+ = G\Phi^-$ trong lớp $B$ là các hàm $XP$, trong đó $P$ là một đa thức.
3. Cho $g \in C^\alpha(\Gamma)$. Các nghiệm của $\Phi^+ = G\Phi^- + g$ trong lớp $B$ là các hàm $\Phi = X(\Psi + P)$, trong đó $\Psi = C \big( \frac{g}{X^+} \big)$ và $P$ là một đa thức.
4. Mọi số đếm của @thm:rhpr-homogeneous và @thm:rhpr-nonhomogeneous đối với các nghiệm bị chặn ở vô cực và đối với các nghiệm có $\Phi(\infty) = 0$ đều đúng trong lớp $B$, với $\kappa$ này và với các mômen $\mu_m = \int_\Gamma \frac{g(\tau) \tau^m}{X^+(\tau)} \, d\tau$. Các điều kiện là độc lập.
:::

Kế hoạch chứng minh gồm bốn bước:

1. Dáng điệu của $Ch$ tại các đầu mút cho phần 1.
2. Với một nghiệm $\Phi$ khi $g = 0$, thương $\frac{\Phi}{X}$ có các điểm kỳ dị bỏ được tại các đầu mút. Từ đó suy ra phần 2.
3. Ta viết $\frac{g}{X^+}$ gần một đầu mút dưới dạng một lũy thừa nhân với một hàm liên tục Hölder. Khi đó @prop:plem-ends nói rằng $X\Psi$ thuộc lớp $B$.
4. Các số đếm chỉ dùng dáng điệu ở vô cực, và dáng điệu này giống như đối với một đường cong kín.

::: proof
*Bước 1.* Theo @prop:plem-ends, hàm $e^{Ch}$ có bước nhảy $e^h = G$ tại các điểm trong, và hai nhân tử còn lại không có bước nhảy. Vậy $X^+ = GX^-$. Ở vô cực, $e^{Ch} \to 1$, nên $X$ có dáng điệu như $z^{n_a + n_b} = z^{-\kappa}$. Không nhân tử nào có không điểm. Gần $a$, phần 2 của @prop:plem-ends nói rằng $Ch + \frac{h(a)}{2\pi i} \log(z - a)$ có giới hạn. Vậy
$$ X(z) = (z - a)^{\gamma_a} E(z) , \qquad (z - a)^{\gamma_a} = e^{\gamma_a \log(z - a)} , $$ {#eq:rhpr-end-factor}
trong đó $E$ có một giới hạn khác 0 khi $z \to a$. Môđun của lũy thừa là $|z - a|^{\operatorname{Re} \gamma_a} e^{-\operatorname{Im} \gamma_a \arg(z - a)}$. Acgumen bị chặn gần $a$ ở ngoài $\Gamma$, vì $\Gamma$ có tiếp tuyến tại $a$. Từ đó ta được các cận của phần 1 tại $a$. Tại $b$, dấu đứng trước $\frac{h(b)}{2\pi i}$ là dấu ngược lại, và lập luận trên vẫn đúng. Khi đó cách chọn $n_a$ và $n_b$ nói rằng $X$ thuộc lớp $B$: với $c \in B$, hàm này bị chặn tại $c$, và với $c \notin B$, ta lấy $\delta = -\operatorname{Re} \gamma_c < 1$.

*Bước 2.* Cho $\Phi$ là một nghiệm trong lớp $B$ với $g = 0$, và $q = \frac{\Phi}{X}$. Như đối với một đường cong kín, $q^+ = q^-$ tại các điểm trong, và theo @lem:plem-glue, $q$ chỉnh hình trên $\mathbb{C} \setminus \{a, b\}$. Cho $c$ là một đầu mút và $\sigma = \operatorname{Re} \gamma_c$.

- Nếu $c \in B$, thì $0 \le \sigma < 1$. Vậy $|z - c| \, |q(z)| \le M |z - c|^{1 - \sigma} \, |\Phi(z)| \to 0$, vì $\Phi$ gần như bị chặn.
- Nếu $c \notin B$, thì $\sigma \le 0$. Vậy $|z - c| \, |q(z)| \le M |z - c|^{1 - \sigma - \delta} \to 0$, vì $\delta < 1$.

Trong cả hai trường hợp, $c$ là một điểm kỳ dị bỏ được (@thm:laur-riemann-removable). Vậy $q$ là hàm nguyên, và như trong chứng minh của @thm:rhpr-homogeneous, $q$ là một đa thức. Ngược lại, $XP$ thuộc lớp $B$ cùng với $X$. Đây là phần 2.

*Bước 3.* Đặt $\rho = \frac{g}{X^+}$. Gần một điểm trong, theo @lem:rhpr-ends, $X^+$ liên tục Hölder, và hàm này không có không điểm, nên $\rho$ liên tục Hölder ở đó. Cho $c$ là một đầu mút, $\sigma = \operatorname{Re} \gamma_c$, và chọn $s \in (0, 1)$ với $s > \sigma$. Ta khẳng định rằng gần $c$
$$ \rho(t) = \psi(t) \, (t - c)^{-s} , \qquad \psi(t) = \frac{g(t) \, (t - c)^{s - \gamma_c}}{E^+(t)} , $$ {#eq:rhpr-end-density}
trong đó hàm $\psi$ liên tục Hölder với một số mũ $\beta < s$ nào đó. Với $c = a$, đặt $h_0 = h - h(a)$. Tích phân Cauchy của hằng số $h(a)$ là $\frac{h(a)}{2\pi i} \log \frac{z - b}{z - a}$. Vậy $E = (z - b)^{n_b} \exp \big( \frac{h(a)}{2\pi i} \log(z - b) + Ch_0 \big)$. Theo @lem:rhpr-ends, $E^+$ liên tục Hölder gần $a$, và hàm này không có không điểm. Lũy thừa $(t - c)^{s - \gamma_c}$ có số mũ $\zeta$ với $\operatorname{Re} \zeta = s - \sigma > 0$. Hàm này liên tục Hölder với mỗi số mũ $\beta \le 1$ nhỏ hơn $s - \sigma$. Để thấy điều đó, cho $|t - c| \ge |t' - c|$. Nếu $|t - t'| \ge \frac12 |t - c|$, thì cả hai giá trị có môđun không quá $M|t - c|^{s - \sigma} \le M'|t - t'|^{s - \sigma}$. Nếu không, thì đạo hàm trên $\Gamma$ giữa $t'$ và $t$ có môđun không quá $M |t - c|^{s - \sigma - 1}$, và hiệu có môđun không quá $M|t - c|^{s - \sigma - 1} |t - t'| \le M'' |t - t'|^\beta$. Vậy $\psi$ là một tích của các hàm liên tục Hölder. Ta giảm $\beta$ để nó nhỏ hơn $s$. Đầu mút $b$ được xét như vậy.

Bây giờ ta lấy một hàm trơn $\eta$ bằng 1 gần $c$ và bằng 0 gần đầu mút kia. Mật độ $(1 - \eta)\rho$ bằng 0 gần $c$, và tích phân Cauchy của nó chỉnh hình tại $c$. Với $\eta\rho = \eta\psi \, (t - c)^{-s}$, ta dùng phần 3 của @prop:plem-ends, và đối với $b$ thì ta đi trên cung theo hướng ngược lại. Vậy
$$ |\Psi(z)| \le M |z - c|^{-s} \qquad \text{gần } c , $$ {#eq:rhpr-end-growth}
với mỗi $s \in (0, 1)$ mà $s > \sigma$. Theo phần 1, $|X\Psi| \le M |z - c|^{\sigma - s}$. Nếu $c \in B$, thì $\sigma \ge 0$ và $s$ có thể gần $\sigma$ tùy ý, nên $X\Psi$ gần như bị chặn. Nếu $c \notin B$, thì $\sigma > -1$ và $s$ có thể gần 0 tùy ý, nên ta có thể lấy $\delta = s - \sigma < 1$. Tại các điểm trong, $\Psi^+ - \Psi^- = \rho$ theo phần 1 của @prop:plem-ends, áp dụng cho $\rho$ nhân với một hàm bằng 0 gần các đầu mút. Vậy $(X\Psi)^+ = G(X\Psi)^- + g$, và $X\Psi$ là một nghiệm trong lớp $B$. Hiệu của hai nghiệm được mô tả bởi phần 2. Đây là phần 3.

*Bước 4.* Hàm $\rho$ khả tích, vì $s < 1$. Vậy @eq:rhpr-moment-series đúng đối với $\Psi$. Phần còn lại của các số đếm suy ra từ $z^\kappa X(z) \to 1$, đúng từng chữ như trong chứng minh của @thm:rhpr-nonhomogeneous. Để chứng minh tính độc lập, cho $\sum_m c_m \mu_m = 0$ với mọi $g \in C^\alpha(\Gamma)$. Điều này nói rằng $\int_\Gamma g \, \frac{p}{X^+} \, d\tau = 0$ với $p(\tau) = \sum_m c_m \tau^m$. Lấy các hàm $g$ bằng 0 ở ngoài một phần ngắn của $\Gamma$, ta suy ra $p = 0$ trên $\Gamma$. Vậy mọi $c_m$ đều bằng 0.
:::

Chứng minh này cho nhiều hơn nếu $c \in B$ và $\gamma_c$ là một số thực thuộc $(0, 1)$. Khi đó có thể lấy $s = \gamma_c$ trong @eq:rhpr-end-density, vì $\frac{g}{E^+}$ liên tục Hölder. Vậy $|\Psi(z)| \le M|z - c|^{-\gamma_c}$, và mỗi nghiệm đều bị chặn tại $c$.

## Hệ số hằng

Cho $\Gamma = [-1, 1]$, $a = -1$, $b = 1$, và $G = e^{2\pi i\gamma}$ với $0 < \gamma < 1$. Với $h = 2\pi i\gamma$, ta được $\gamma_a = n_a - \gamma$ và $\gamma_b = n_b + \gamma$, và
$$ e^{Ch} = \Big( \frac{z - 1}{z + 1} \Big)^\gamma , $$ {#eq:rhpr-constant}
là nhánh ở ngoài $[-1, 1]$ tiến tới 1 ở vô cực. Ở phía trên đoạn thẳng, acgumen của $\frac{z - 1}{z + 1}$ là $\pi$, và ở phía dưới là $-\pi$. Vậy thương của hai giới hạn là $e^{2\pi i\gamma}$, đúng như phải có. Hàm này bằng 0 tại 1 và không bị chặn tại $-1$. Đây là nghiệm chính tắc với $B = \{1\}$ (@fig:rhpr-arc). Bảng sau liệt kê cả bốn lớp. Các tích của lũy thừa trong bảng có nghĩa là @eq:rhpr-constant nhân với các lũy thừa nguyên của $z + 1$ và $z - 1$.

| $B$ | $n_a$, $n_b$ | $X$ | $\kappa$ |
| --- | --- | --- | --- |
| $\varnothing$ | $0$, $-1$ | $(z + 1)^{-\gamma} (z - 1)^{\gamma - 1}$ | 1 |
| $\{-1\}$ | $1$, $-1$ | $(z + 1)^{1 - \gamma} (z - 1)^{\gamma - 1}$ | 0 |
| $\{1\}$ | $0$, $0$ | $(z + 1)^{-\gamma} (z - 1)^\gamma$ | 0 |
| $\{-1, 1\}$ | $1$, $0$ | $(z + 1)^{1 - \gamma} (z - 1)^\gamma$ | $-1$ |

::: figure fig:rhpr-arc {fig=n24-rhpr-arc width=0.72}
Môđun của $\big( \frac{z - 1}{z + 1} \big)^\gamma$ trên đường thẳng thực với $\gamma = \frac14$, $\frac12$ và $-\frac12$. Trên đoạn $[-1, 1]$, hai giới hạn có cùng môđun. Khi $\gamma$ dương, hàm có giá trị 0 tại 1 và không bị chặn tại $-1$. Đổi dấu của $\gamma$ thì hai đầu mút đổi vai trò cho nhau.
:::

::: example ex:rhpr-root (Hệ số -1 và căn bậc hai)
Với $G = -1$, ta có $\gamma = \frac12$, và bốn nghiệm chính tắc là
$$ \frac{1}{\sqrt{z^2 - 1}} , \qquad \sqrt{\frac{z + 1}{z - 1}} , \qquad \sqrt{\frac{z - 1}{z + 1}} , \qquad \sqrt{z^2 - 1} , $$ {#eq:rhpr-roots}
với các nhánh ở ngoài $[-1, 1]$ có dáng điệu ở vô cực lần lượt như $\frac1z$, 1, 1 và $z$. Mỗi hàm đổi dấu khi ta đi từ phía này sang phía kia của đoạn thẳng. Các nghiệm của $\Phi^+ = -\Phi^-$ tiến tới 0 ở vô cực là $\frac{c}{\sqrt{z^2 - 1}}$ trong lớp $\varnothing$, và chỉ có 0 trong ba lớp còn lại.
:::

## Trở lại phương trình cánh máy bay

@thm:siec-finite-hilbert dùng các đa thức Chebyshev để giải phương trình của một cánh mỏng,
$$ \frac1\pi \operatorname{PV} \int_{-1}^1 \frac{\varphi(t)}{t - x} \, dt = f(x) \qquad (-1 < x < 1) . $$ {#eq:rhpr-airfoil}
Cho $f \in C^\alpha([-1, 1])$ với $0 < \alpha < 1$. Vế trái là $iS\varphi$, nên $S\varphi = -if$. Ta tìm $\varphi$ trong số các hàm $\Phi^+ - \Phi^-$, trong đó $\Phi$ thuộc một lớp $B$ và $\Phi(\infty) = 0$. Với một hàm như vậy,
$$ \Phi = C\varphi , \qquad S\varphi = \Phi^+ + \Phi^- . $$ {#eq:rhpr-arc-density}
Để chứng minh công thức thứ nhất, cho $z$ ở ngoài $\Gamma$, và lấy tích phân của $\frac{\Phi(\tau)}{\tau - z}$ trên một đường cong kín bao quanh $\Gamma$ nhưng không bao quanh $z$. Đường cong gồm hai đoạn thẳng song song với đoạn $[-1, 1]$ và hai cung tròn nhỏ bán kính $r$ quanh các đầu mút. Theo công thức Cauchy cho phía ngoài và $\Phi(\infty) = 0$, tích phân này là $-2\pi i \, \Phi(z)$. Khi hai đoạn thẳng tiến sát đến đoạn $[-1, 1]$, ta được $\int (\Phi^- - \Phi^+) \frac{d\tau}{\tau - z}$ trên $[-1 + r, 1 - r]$, cộng với phần của hai cung tròn. Hai cung này có độ dài $O(r)$, và $|\Phi| = O(r^{-\delta})$ trên đó với $\delta < 1$. Vậy phần của chúng tiến tới 0 khi $r \to 0$. Công thức thứ hai suy ra từ công thức thứ nhất và phần 1 của @prop:plem-ends, vì $\varphi$ liên tục Hölder trên mỗi đoạn đóng nằm trong $(-1, 1)$.

Vậy @eq:rhpr-airfoil là bài toán $\Phi^+ = -\Phi^- - if$ với $\Phi(\infty) = 0$. Theo @thm:rhpr-arcs, $\Phi = X(\Psi + P)$. Vì $X^- = -X^+$,
$$ \varphi = \Phi^+ - \Phi^- = X^+ \Big( S \Big( \frac{-if}{X^+} \Big) + 2P \Big) . $$
Cho $q$ là một hàm dương bằng $X^+$ nhân với một hằng số. Hằng số này triệt tiêu trong số hạng thứ nhất, và
$$ \varphi(x) = -\frac{q(x)}{\pi} \operatorname{PV} \int_{-1}^1 \frac{f(t)}{q(t) \, (t - x)} \, dt + c \, q(x) . $$ {#eq:rhpr-airfoil-solution}
Số $\kappa$ của lớp cho biết điều gì xảy ra với $c$:

| $\varphi$ gần như bị chặn tại | $q(x)$ | $\kappa$ | nghiệm |
| --- | --- | --- | --- |
| không đầu mút nào | $\frac{1}{\sqrt{1 - x^2}}$ | 1 | một hằng số tự do $c$ |
| $-1$ | $\sqrt{\frac{1 + x}{1 - x}}$ | 0 | đúng một nghiệm, $c = 0$ |
| $1$ | $\sqrt{\frac{1 - x}{1 + x}}$ | 0 | đúng một nghiệm, $c = 0$ |
| $-1$ và $1$ | $\sqrt{1 - x^2}$ | $-1$ | $c = 0$, chỉ khi $\int_{-1}^1 \frac{f(t)}{\sqrt{1 - t^2}} \, dt = 0$ |

Đối với một cánh máy bay, $\varphi$ là mật độ của lưu số. Đầu mút nơi không khí rời khỏi cánh là đầu nhọn, và vận tốc phải bị chặn ở đó. Điều kiện này chọn ra một trong hai hàng có $\kappa = 0$. Bốn hàng này khớp với các phần 2 đến 4 của @thm:siec-finite-hilbert. Ở đó, các nghiệm được tìm trong một không gian $L^2$ có trọng, còn ở đây, lớp của nghiệm chính tắc nói rõ điều gì được phép xảy ra tại các đầu mút.

::: algorithm alg:rhpr-airfoil (Phương trình cánh máy bay trong bốn lớp)
Đầu vào: hàm `f`, lớp nghiệm được cho bằng hai giá trị chân lý `left` (bị chặn tại $-1$) và `right` (bị chặn tại 1), điểm `x`, và số nút `n`. Đầu ra: $\varphi(x)$ với $c = 0$. Chương trình viết $f(t) = f(x) + (f(t) - f(x))$. Tích phân ứng với hằng số $f(x)$ được biết ở dạng đóng. Phần còn lại có một hàm trơn nhân với $\frac{1}{\sqrt{1 - t^2}}$, và quy tắc Gauss với các nút $\cos \frac{\pi (j + 1/2)}{n}$ tính phần này. Điểm $x$ không được là một nút, vì khi đó thương $\frac{f(t) - f(x)}{t - x}$ không có giá trị. Với $x = 0$, điều này xảy ra khi $n$ lẻ.

```go file=examples/N24/rhp/rhp.go region=airfoil
q := math.Sqrt(1 - x*x)
weight := func(t float64) float64 { return 1 } // r(t) sqrt(1 - t^2), r = 1/q
own := 0.0                                     // PV int r(t)/(t - x) dt
switch {
case left && !right:
    q = math.Sqrt((1 + x) / (1 - x))
    weight, own = func(t float64) float64 { return 1 - t }, -math.Pi
case right && !left:
    q = math.Sqrt((1 - x) / (1 + x))
    weight, own = func(t float64) float64 { return 1 + t }, math.Pi
case !left && !right:
    q = 1 / math.Sqrt(1-x*x)
    weight, own = func(t float64) float64 { return 1 - t*t }, -math.Pi*x
}
sum := f(x) * own
for j := 0; j < n; j++ {
    t := math.Cos(math.Pi * (float64(j) + 0.5) / float64(n))
    sum += math.Pi / float64(n) * weight(t) * (f(t) - f(x)) / (t - x)
}
return -q * sum / math.Pi
```
:::

Với $f(x) = e^x$ và $n = 64$, chương trình cho các giá trị sau.

| $x$ | $-0.9$ | $-0.5$ | $0.1$ | $0.5$ | $0.9$ |
| --- | --- | --- | --- | --- | --- |
| bị chặn tại $-1$ | $-0.02759$ | $-0.01707$ | $0.26500$ | $0.98409$ | $4.76389$ |
| bị chặn tại $1$ | $-5.83670$ | $-2.94093$ | $-2.27989$ | $-1.93976$ | $-1.04522$ |
| không đầu mút nào, $c = 0$ | $-1.63558$ | $-0.82641$ | $-0.43944$ | $0.17475$ | $3.15590$ |

Hiệu của hai hàng bất kỳ là một bội của $\frac{1}{\sqrt{1 - x^2}}$. Khi thay vào vế trái của @eq:rhpr-airfoil tại $x = 0.31$, cả ba hàng đều cho $e^{0.31} = 1.36343$ với sai số dưới $10^{-10}$. Lớp thứ tư không có nghiệm, vì $\int_{-1}^1 \frac{e^t}{\sqrt{1 - t^2}} \, dt > 0$. Công thức vẫn cho ra các số, nhưng khi đó vế trái của phương trình là 0.09736 thay vì 1.36343. Một chương trình phải kiểm tra điều kiện trước khi dùng công thức.

## Bước nhảy trên đường cong kín

Hệ số trên một đường cong kín $\Gamma$ mà liên tục Hölder trừ một bước nhảy tại một điểm $c$ cũng thuộc loại này. Ta cắt $\Gamma$ tại $c$. Khi đó đường cong là một cung có hai đầu mút là cùng một điểm, và $h = \log G$ có hai giới hạn $h(c+)$ và $h(c-)$ ở đó. Ở đây $h(c+)$ là giới hạn từ các điểm nằm sau $c$ theo hướng của $\Gamma$, và $h(c-)$ là giới hạn từ các điểm nằm trước $c$. Đầu mút đầu của cung cho số hạng $-\frac{h(c+)}{2\pi i} \log(z - c)$ của $Ch$, và đầu mút cuối cho $\frac{h(c-)}{2\pi i} \log(z - c)$. Ta phát biểu kết quả mà không chứng minh: gần $c$, $X$ có dáng điệu như lũy thừa
$$ (z - c)^{\gamma_c} , \qquad \gamma_c = n + \frac{h(c-) - h(c+)}{2\pi i} , \qquad n \in \mathbb{Z} , $$ {#eq:rhpr-jump-exponent}
nhân với một hàm bị chặn và có môđun lớn hơn một số dương. Số nguyên $n$ cũng ứng với lớp nghiệm. Với $X = (z - c)^n e^{Ch}$, chỉ số của lớp là $-n$. @exr:rhpr-jump xét một ví dụ với đầy đủ các công thức. Nếu có nhiều bước nhảy, thì mỗi bước nhảy cho một nhân tử. Cung $\Gamma_0$ là trường hợp đặc biệt trong đó $\Gamma_0$ là một phần của $\Gamma$ và $G = 1$ trên phần còn lại. Khi đó hệ số có hai bước nhảy, và @eq:rhpr-jump-exponent cho @eq:rhpr-exponents.

::: check chk:rhpr-arcs
1. Cho $\Gamma = [-1, 1]$ và $G = i$. Tìm $\gamma$ và dáng điệu của nghiệm chính tắc tại hai đầu mút trong lớp $\{-1, 1\}$.
2. Cho $G$ nhận giá trị thực và dương trên một cung. Các số mũ có phần thực bằng bao nhiêu? Có bao nhiêu nghiệm gần như bị chặn của $\Phi^+ = G\Phi^-$ bị chặn ở vô cực?
3. Phương trình @eq:rhpr-airfoil với $f(x) = x$ có nghiệm nào bị chặn tại cả hai đầu mút không?
:::
