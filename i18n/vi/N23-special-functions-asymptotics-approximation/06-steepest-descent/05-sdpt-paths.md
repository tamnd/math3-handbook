---
title: "Đường dốc nhất"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/05-sdpt-paths.md
source_hash: "0477d85f"
translator: agent
reviewed_by: ""
---

## Điểm yên ngựa

Cho $f$ và $g$ là các hàm chỉnh hình, và cho $x > 0$ lớn. Tích phân $\int_\Gamma g \, e^{xf} \, dz$ trên một đường $\Gamma$ trong mặt phẳng lớn đến mức nào? Môđun của $e^{xf}$ là $e^{x \operatorname{Re} f}$, nên ta cần điểm cao nhất của $\operatorname{Re} f$ trên đường. Theo định lý Cauchy, ta có thể dời đường, và ta muốn điểm cao nhất này thấp đến mức có thể. Nếu đường phải vượt qua một dãy núi thì nó đi qua một đèo.

::: definition def:sdpt-saddle (Điểm yên ngựa của hàm chỉnh hình) {lean="none: Mathlib không có tên gọi cho một không điểm của đạo hàm của một hàm chỉnh hình"}
Cho $f$ là một hàm chỉnh hình, không là hằng, trên một miền $D$. Một **điểm yên ngựa của hàm chỉnh hình** $f$ là một điểm $z_0 \in D$ có $f'(z_0) = 0$. Điểm yên ngựa này là đơn nếu $f''(z_0) \ne 0$.
:::

Theo nguyên lý cực đại, $\operatorname{Re} f$ không có cực đại địa phương và không có cực tiểu địa phương trong $D$. Vậy mặt của $\operatorname{Re} f$ trên mặt phẳng không có đỉnh và không có hố, và các điểm nằm ngang của mặt này là các đèo. Theo ngôn ngữ thực, một điểm yên ngựa đơn của $f$ là một [[saddle-point|điểm yên ngựa]] của hàm $\operatorname{Re} f$ của hai biến thực.

::: proposition prop:sdpt-saddle-shape (Hình dạng của một yên ngựa) {lean="none: Mathlib không có dạng địa phương của một hàm chỉnh hình tại một không điểm của đạo hàm"}
Cho $z_0$ là một điểm yên ngựa đơn của $f$. Khi đó có một lân cận $V$ của $z_0$ và một ánh xạ bảo giác $w$ từ $V$ lên một đĩa $|w| < \rho$ với $w(z_0) = 0$ và
$$ f(z) = f(z_0) - w(z)^2 \quad (z \in V) , \qquad w'(z_0)^2 = -\tfrac12 f''(z_0) . $$ {#eq:sdpt-square}
Vậy bên trong $V$ có các tính chất sau.

1. Tập $\operatorname{Re} f = \operatorname{Re} f(z_0)$ là một cặp đường cong trơn cắt nhau vuông góc tại $z_0$.
2. Tập $\operatorname{Im} f = \operatorname{Im} f(z_0)$ là một cặp thứ hai như vậy. Các đường cong của cặp này chia đôi các góc giữa các đường cong của cặp thứ nhất.
3. Trên một đường cong của cặp thứ hai, $\operatorname{Re} f$ giảm ngặt về cả hai phía của $z_0$. Các hướng $\omega$ của đường cong này tại $z_0$ thỏa mãn $f''(z_0) \, \omega^2 < 0$. Trên đường cong còn lại, $\operatorname{Re} f$ tăng ngặt, và $f''(z_0) \, \omega^2 > 0$.
:::

::: proof
Hàm $f(z_0) - f$ có không điểm cấp 2 tại $z_0$. Theo @thm:argp-local-form, hàm này bằng $w^2$ ở gần $z_0$, với một hàm chỉnh hình $w$ có $w(z_0) = 0$ và $w'(z_0) \ne 0$. Theo @thm:argp-local-form với $m = 1$, hàm $w$ là đơn ánh ở gần $z_0$. Vậy theo @thm:argp-inverse, hàm $w$ ánh xạ bảo giác một lân cận $V$ của $z_0$ lên một đĩa $|w| < \rho$. Nếu lấy đạo hàm @eq:sdpt-square hai lần tại $z_0$, ta được $f''(z_0) = -2w'(z_0)^2$.

Trong mặt phẳng của $w$, ta có $\operatorname{Re} f - \operatorname{Re} f(z_0) = -\operatorname{Re} w^2$ và $\operatorname{Im} f - \operatorname{Im} f(z_0) = -\operatorname{Im} w^2$. Với $w = u + iv$, hàm thứ nhất bằng 0 trên các đường thẳng $v = \pm u$. Hàm thứ hai bằng 0 trên hai trục. Hàm ngược của $w$ biến các đường thẳng này thành các đường cong trơn, và bảo toàn góc (@thm:conf-holomorphic-conformal). Trên trục thực, $-\operatorname{Re} w^2 = -u^2$ giảm về cả hai phía của 0, và trên trục ảo, hàm này bằng $v^2$. Một hướng $\omega$ tại $z_0$ ứng với trục thực nếu $w'(z_0) \, \omega$ là số thực, và khi đó $f''(z_0) \, \omega^2 = -2 (w'(z_0) \omega)^2 < 0$. Với trục ảo, $w'(z_0) \, \omega$ là số thuần ảo, và dấu đổi lại.
:::

Các đường cong của phần 1 chia $V$ thành bốn hình quạt. Trong hai hình quạt, gọi là các thung lũng, ta có $\operatorname{Re} f < \operatorname{Re} f(z_0)$. Trong hai hình quạt còn lại, gọi là các đồi, $\operatorname{Re} f$ lớn hơn $\operatorname{Re} f(z_0)$. @fig:sdpt-landscape cho thấy một ví dụ. Một **đường dốc nhất** từ $z_0$ là một đường cong bắt đầu tại $z_0$, mà trên đó $\operatorname{Im} f$ là hằng số và $\operatorname{Re} f$ giảm ngặt. Tên gọi này có lý do. Ở những chỗ $f' \ne 0$, đường cong $\operatorname{Im} f = \text{hằng số}$ trực giao với đường mức của $\operatorname{Re} f$ (@cor:hol-orthogonal-levels), nên nó có hướng của gradient của $\operatorname{Re} f$. Trên một đường như vậy, $e^{xf} = e^{x f(z_0)} e^{-xu^2}$ có acgumen không đổi. Vậy không có gì triệt tiêu, và tích phân thuộc loại Laplace. @exr:sdpt-constant-phase đi theo chiều ngược lại, bắt đầu từ hướng giảm nhanh nhất.

::: figure fig:sdpt-landscape {fig=n23-sdpt-landscape width=0.72}
Các đường mức của $\operatorname{Re}(e^z - z)$ ở gần điểm yên ngựa 0. Hai đường đậm đi qua 0 có mức 1. Các thung lũng được tô màu, và nằm phía trên và phía dưới điểm yên ngựa. Đường dốc nhất (có mũi tên) rời 0 theo các hướng $i$ và $-i$.
:::

::: example ex:sdpt-exp-paths (Các đường đối với $e^z - z$)
Cho $f(z) = e^z - z$. Khi đó $f'(z) = e^z - 1$ bằng 0 tại 0, và $f(0) = 1$, $f''(0) = 1$. Vậy $f''(0) \, \omega^2 < 0$ với $\omega = \pm i$. Với $z = a + ib$, ta có $\operatorname{Im} f = e^a \sin b - b$. Tập $\operatorname{Im} f = 0$ trong dải $|b| < \pi$ gồm trục thực và đường cong
$$ a = \ln \frac{b}{\sin b} \qquad (|b| < \pi) , $$ {#eq:sdpt-exp-curve}
với $a = 0$ tại $b = 0$. Trên đường cong này, $\operatorname{Re} f = e^a \cos b - a = b \cot b - \ln \frac{b}{\sin b}$. Với $0 < b < \pi$, hàm $b \cot b$ giảm, vì đạo hàm của nó là $\frac{\sin b \cos b - b}{\sin^2 b} < 0$, còn hàm $\frac{b}{\sin b}$ tăng. Vậy $\operatorname{Re} f$ giảm từ 1 xuống $-\infty$ khi $b \to \pm\pi$. Đường cong này là đường dốc nhất ở cả hai phía. Đường này đến từ $\infty - i\pi$, cắt trục thực tại 0 và đi ra $\infty + i\pi$. Trên trục thực, $\operatorname{Re} f$ tăng về cả hai phía của 0.
:::

## Phương pháp

Đường lấy tích phân không nhất thiết phải là một đường dốc nhất. Chỉ cần đường này đi qua điểm yên ngựa từ thung lũng này sang thung lũng kia, và nằm thấp hơn ở mọi chỗ khác.

::: theorem thm:sdpt-saddle (Phương pháp đường dốc nhất) {lean="none: dựa trên cor:sdpt-interior và prop:sdpt-saddle-shape"}
Cho $f$ và $g$ là các hàm chỉnh hình trong một tập mở chứa đường $\Gamma$. Cho $\Gamma$ trơn từng khúc, có thể có một hoặc cả hai đầu ở vô cùng. Cho $z_0$ là một điểm trong của $\Gamma$ với $f'(z_0) = 0$ và $f''(z_0) \ne 0$. Giả sử có các điều kiện sau.

1. Ở gần $z_0$, đường $\Gamma$ trơn, có hướng đơn vị $\omega$ tại $z_0$, và $\operatorname{Re} (f''(z_0) \, \omega^2) < 0$.
2. Ta có $\int_\Gamma |g \, e^{x_0 f}| \, |dz| < \infty$ với một $x_0 \ge 0$ nào đó.
3. Với mỗi cung của $\Gamma$ chứa $z_0$ làm điểm trong, cận trên đúng của $\operatorname{Re} f$ trên phần còn lại của $\Gamma$ nhỏ hơn $\operatorname{Re} f(z_0)$. Ở đây một cung được cho bởi một khoảng của tham số, nên một đường đi qua $z_0$ hai lần bị loại trừ.

Khi đó, khi $x \to \infty$,
$$ \int_\Gamma g \, e^{xf} \, dz = e^{x f(z_0)} \sqrt{\frac{2\pi}{-x f''(z_0)}} \; \Big( g(z_0) + O \Big( \frac1x \Big) \Big) . $$ {#eq:sdpt-saddle}
Ở đây căn là giá trị có acgumen chênh lệch với $\arg \omega$ một lượng nhỏ hơn $\frac\pi4$. Biểu thức trong ngoặc có một khai triển đầy đủ theo các lũy thừa của $\frac1x$.
:::

Đây là **phương pháp đường dốc nhất cho tích phân**. Trong chứng minh, phần của đường ở gần $z_0$ được thay bằng một đoạn của đường dốc nhất và hai đoạn nối ngắn.

::: proof
*Dấu của $w$.* Lấy $V$ và $w$ như trong @prop:sdpt-saddle-shape. Vì $\operatorname{Re} (f''(z_0) \omega^2) < 0$, số $(w'(z_0) \omega)^2 = -\frac12 f''(z_0) \omega^2$ có phần thực dương. Ta có thể thay $w$ bằng $-w$. Vậy ta có thể giả sử rằng
$$ | \arg (w'(z_0) \, \omega) | < \tfrac\pi4 . $$ {#eq:sdpt-sign}

*Một cung ngắn.* Ảnh của $\Gamma$ qua $w$ đi qua 0 theo hướng $w'(z_0) \, \omega$. Vậy có một cung $\Gamma_0$ của $\Gamma$ nằm bên trong $V$, chứa $z_0$ làm điểm trong, với ảnh đi từ một điểm $w_1$ đến một điểm $w_2$ sao cho
$$ \operatorname{Re} w_1 < 0 < \operatorname{Re} w_2 , \qquad |\operatorname{Im} w_j| < |\operatorname{Re} w_j| \quad (j = 1, 2) . $$
Gọi $m > 0$ là hiệu của $\operatorname{Re} f(z_0)$ và cận trên đúng của $\operatorname{Re} f$ trên $\Gamma \setminus \Gamma_0$. Trên phần này, $|g \, e^{xf}| \le e^{(x - x_0)(\operatorname{Re} f(z_0) - m)} |g \, e^{x_0 f}|$ với $x \ge x_0$. Vậy phần này đóng góp $O(e^{x \operatorname{Re} f(z_0)} e^{-xm})$.

*Cung này.* Đặt $G(w) = g(z) \, \frac{dz}{dw}$, một hàm chỉnh hình trên đĩa $|w| < \rho$. Khi đó
$$ \int_{\Gamma_0} g \, e^{xf} \, dz = e^{x f(z_0)} \int_{w(\Gamma_0)} G(w) \, e^{-xw^2} \, dw . $$
Đặt $r_j = \operatorname{Re} w_j$. Theo định lý Cauchy trong đĩa, ta có thể đi thẳng từ $w_1$ đến $r_1$, dọc theo trục thực đến $r_2$, rồi đi thẳng đến $w_2$. Trên đoạn đầu và đoạn cuối, $\operatorname{Re} w^2 \ge \operatorname{Re} w_j^2 > 0$, nên hai đoạn này đóng góp $O(e^{-x\varepsilon})$ với một $\varepsilon > 0$ nào đó. Trên đoạn thực, áp dụng @cor:sdpt-interior cho hàm $u^2$, có đạo hàm cấp hai bằng 2, ta được
$$ \int_{r_1}^{r_2} G(u) \, e^{-xu^2} \, du = \sqrt{\frac{\pi}{x}} \; \Big( G(0) + O \Big( \frac1x \Big) \Big) , \qquad G(0) = \frac{g(z_0)}{w'(z_0)} , $$
với một khai triển đầy đủ trong ngoặc.

*Căn.* Số $\sqrt{\frac\pi x} \, \frac{1}{w'(z_0)}$ có bình phương bằng $\frac{2\pi}{-xf''(z_0)}$. Acgumen của số này là $\arg \omega - \arg (w'(z_0) \, \omega)$, và theo @eq:sdpt-sign, acgumen này chênh lệch với $\arg \omega$ một lượng nhỏ hơn $\frac\pi4$.
:::

Nếu $\Gamma$ đi theo chiều ngược lại thì $\omega$ trở thành $-\omega$, và căn đổi dấu, đúng như phải thế. Số hạng hiệu chỉnh đầu tiên là $\frac Ax$ với số $A$ của @eq:sdpt-correction ứng với $\varphi = -f$ tại $c = z_0$. Thật vậy, với $\varphi$ thực, công thức này là một đồng nhất thức giữa các hệ số Taylor tại $c$: $A = \frac12 \sqrt{\varphi_2} \, h''(0)$ với hàm $h$ của @eq:sdpt-h. Sai khác một lũy thừa của $\sqrt{\varphi_2}$, cả hai vế là các đa thức của các hệ số, nên đồng nhất thức cũng đúng với các hệ số phức.

Để dùng định lý, ta cần bốn bước.

1. Giải phương trình $f'(z) = 0$.
2. Nghiên cứu các mức $\operatorname{Re} f$ của các điểm yên ngựa, và tìm các thung lũng mà đường kết thúc trong đó.
3. Dời đường sao cho nó đi từ thung lũng này sang thung lũng khác qua một hoặc nhiều điểm yên ngựa. Dùng định lý Cauchy để chỉ ra rằng điều này được phép.
4. Chứng minh rằng $\operatorname{Re} f$ nhỏ hơn trên phần còn lại của đường mới.

Bước 4 thường tốn nhiều công sức nhất. Cận cho $\operatorname{Re} f$ thường dễ tìm hơn trên một đường thẳng đứng, một đường tròn hoặc một đường gấp khúc.

::: remark rem:sdpt-double (Cấp cao hơn)
Nếu $f'$ có không điểm cấp $m - 1 \ge 2$ tại $z_0$ thì $f = f(z_0) - w^m$ ở gần $z_0$ với một ánh xạ bảo giác $w$. Khi đó có $m$ thung lũng. Một đường đi từ thung lũng này sang thung lũng khác gồm hai tia trong mặt phẳng của $w$, và @thm:sdpt-laplace với $\mu = m$ áp dụng được cho mỗi tia. Nếu $g(z_0) \ne 0$ thì hai số hạng chính không triệt tiêu nhau, vì hướng của chúng khác nhau. @prop:sdpt-cauchy-bessel là một trường hợp với $m = 3$.
:::

::: check chk:sdpt-paths
1. Tìm các điểm yên ngựa của $f(z) = z^2 - 2z$ và của $f(z) = \cos z$. Tại đó $\operatorname{Re} f$ giảm nhanh nhất theo những hướng nào?
2. Tại điểm yên ngựa $2\pi i$, thung lũng nào của $e^z - z$ chứa các điểm $2\pi i + is$ với $s > 0$ nhỏ?
3. Vì sao điều kiện $\operatorname{Re} (f''(z_0) \omega^2) < 0$ yếu hơn “$\Gamma$ là một đường dốc nhất”?
:::
