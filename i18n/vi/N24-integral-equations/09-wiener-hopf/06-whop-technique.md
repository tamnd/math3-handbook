---
title: "Kỹ thuật của Wiener và Hopf"
source: content/N24-integral-equations/09-wiener-hopf/06-whop-technique.md
source_hash: "6c7b3111"
translator: agent
reviewed_by: ""
---

Phép tách thành hai nửa mặt phẳng không chỉ dùng được cho các phương trình tích phân. Nó giải các bài toán biên mà trong đó điều kiện đổi loại tại một điểm. Sau đây là một bài toán thuộc loại này (@fig:whop-mixed). Tìm $u(x, y)$ với $y > 0$ sao cho
$$ \Delta u = u , \qquad u(x, 0) = e^{-x} \ \text{ khi } x > 0 , \qquad \partial_y u(x, 0) = 0 \ \text{ khi } x < 0 . $$ {#eq:whop-mixed}
Chẳng hạn, $u$ có thể là nhiệt độ ở trạng thái dừng của một tấm mỏng mất nhiệt qua hai mặt của nó. Mép của tấm được giữ ở nhiệt độ $e^{-x}$ khi $x > 0$, và được cách nhiệt khi $x < 0$. Có bao nhiêu nhiệt đi qua mép ở gần điểm 0?

::: figure fig:whop-mixed {fig=n24-whop-mixed width=0.85}
Nửa mặt phẳng với hai điều kiện biên, và các đường mức của nghiệm $u$. Các đường này gặp phần cách nhiệt của mép theo góc vuông. Chúng kết thúc trên phần còn lại, nơi giá trị $u = e^{-x}$ được cho trước, và chúng dày đặc tại điểm 0.
:::

## Lớp hàm

Ta phải nói rõ ta cho phép những hàm nào và các điều kiện biên có nghĩa là gì. Cho $u$ là một hàm thuộc lớp $C^2$ khi $y > 0$ với
$$ \Delta u = u , \qquad \int_0^\infty \int_{-\infty}^\infty \big( |u|^2 + |\nabla u|^2 \big) \, dx \, dy < \infty . $$ {#eq:whop-energy-class}
Ta nói rằng $u$ có *năng lượng hữu hạn*. Đặt $m(\omega) = \sqrt{\omega^2 + 1}$.

::: lemma lem:whop-representation (Các nghiệm có năng lượng hữu hạn) {lean="none: Mathlib không có giá trị biên cho các hàm có tích phân Dirichlet hữu hạn"}
Nếu $u$ như trong @eq:whop-energy-class, thì có một hàm $A$ trên $\mathbb{R}$ với $\int m |A|^2 \, d\omega < \infty$ và
$$ u(x, y) = \frac{1}{2\pi} \int_{-\infty}^\infty A(\omega) \, e^{-m(\omega) y} \, e^{-i\omega x} \, d\omega \qquad (y > 0) . $$ {#eq:whop-representation}
Ngược lại, với mỗi $A$ như vậy, công thức này cho một hàm có các tính chất @eq:whop-energy-class. Trong cả hai trường hợp,
$$ \int_0^\infty \int_{-\infty}^\infty \big( |u|^2 + |\nabla u|^2 \big) \, dx \, dy = \frac{1}{2\pi} \int_{-\infty}^\infty m(\omega) \, |A(\omega)|^2 \, d\omega . $$ {#eq:whop-energy}
Khi $y \to 0$, các hàm $u(\cdot, y)$ hội tụ trong $L^2(\mathbb{R})$ tới hàm $f$ với $\hat f = A$.
:::

::: proof
Kế hoạch như sau: ta chỉ ra rằng $u$ tiến tới 0 tại $\infty$, và ta giải bài toán biên trong $y \ge \delta$ bằng một công thức. Theo nguyên lý cực đại, công thức này cho $u$. Sau đó $\delta \to 0$.

*Bước 1: $u$ nhỏ ở gần $\infty$.* Ta có thể giả sử $u$ là hàm thực. Ta có $\Delta(u^2) = 2|\nabla u|^2 + 2u^2 \ge 0$. Theo @prop:green-flux-form trong một hình tròn, đạo hàm theo $\varrho$ của trung bình của $u^2$ trên đường tròn bán kính $\varrho$ quanh một điểm bằng tích phân của $\Delta(u^2)$ trên hình tròn, chia cho $2\pi\varrho$. Vậy các trung bình này tăng theo $\varrho$, và $u(P)^2$ không vượt quá trung bình của $u^2$ trên mỗi hình tròn tâm $P$ trong nửa mặt phẳng. Lấy bán kính $\frac\delta2$ và $P = (x, y)$ với $y \ge \delta$. Vì $u^2$ khả tích, tích phân của nó trên các hình tròn này tiến tới 0 khi $|P| \to \infty$. Vậy $u(x, y) \to 0$ khi $|(x, y)| \to \infty$ trong $y \ge \delta$.

*Bước 2: một công thức.* Theo định lý Tonelli, $g(x) = u(x, \delta)$ và $g'(x) = \partial_x u(x, \delta)$ thuộc $L^2(\mathbb{R})$ với hầu khắp $\delta > 0$. Với $\delta$ như vậy, ta có $m \hat g \in L^2$ (@prop:tdis-sobolev-integer). Vì $\frac1m \in L^2$, bất đẳng thức Cauchy-Schwarz cho $\hat g \in L^1$. Đặt
$$ w(x, y) = \frac{1}{2\pi} \int_{-\infty}^\infty \hat g(\omega) \, e^{-m(y - \delta)} \, e^{-i\omega x} \, d\omega \qquad (y \ge \delta) . $$
Hàm này liên tục khi $y \ge \delta$, và $w(x, \delta) = g(x)$. Khi $y > \delta$, ta có thể lấy đạo hàm dưới dấu tích phân, và $\Delta w = (m^2 - \omega^2) w = w$ đúng dưới dấu tích phân.

Ngoài ra, $w \to 0$ tại $\infty$. Để thấy điều này, cho $\varepsilon > 0$ và lấy một hàm trơn $h$ có giá compact với $\lVert \hat g - h \rVert_1 < \varepsilon$. Việc thay thế này làm $w$ thay đổi không quá $\varepsilon$ ở mọi điểm. Với $h$, tích phân không vượt quá $\lVert h \rVert_1 e^{-(y - \delta)}$, và số này nhỏ khi $y$ lớn. Với $y$ trong một khoảng bị chặn, một phép tích phân từng phần theo $\omega$ cho thấy tích phân không vượt quá $\frac{C}{|x|}$.

*Bước 3: $u = w$.* Hiệu $D = u - w$ liên tục khi $y \ge \delta$, bằng 0 khi $y = \delta$, tiến tới 0 tại $\infty$, và thỏa mãn $\Delta D = D$. Nếu phần thực của $D$ dương ở một điểm nào đó, thì phần thực này có một cực đại dương tại một điểm với $y > \delta$. Ở đó $\Delta \operatorname{Re} D \le 0$, nhưng cũng có $\Delta \operatorname{Re} D = \operatorname{Re} D > 0$. Điều này không thể xảy ra. Ta lập luận tương tự cho $-\operatorname{Re} D$ và cho phần ảo, nên $D = 0$.

*Bước 4: $\delta \to 0$.* Viết $g_\delta$ thay cho $u(\cdot, \delta)$. Với hai giá trị $\delta < \delta'$ như trong Bước 2, công thức của $w$ tại $y = \delta'$ cho $\hat g_{\delta'} = \hat g_\delta e^{-m(\delta' - \delta)}$. Vậy $A = \hat g_\delta e^{m\delta}$ không phụ thuộc vào $\delta$, và @eq:whop-representation đúng khi $y \ge \delta$ với $\delta$ nhỏ tùy ý. Theo định lý Plancherel đối với $x$,
$$ \int_\delta^\infty \int_{-\infty}^\infty \big( |u|^2 + |\nabla u|^2 \big) \, dx \, dy = \frac{1}{2\pi} \int_{-\infty}^\infty (1 + \omega^2 + m^2) \, |A|^2 \, \frac{e^{-2m\delta}}{2m} \, d\omega = \frac{1}{2\pi} \int_{-\infty}^\infty m \, |A|^2 e^{-2m\delta} \, d\omega . $$
Khi $\delta \to 0$, định lý hội tụ đơn điệu cho @eq:whop-energy, và vế phải hữu hạn.

*Chiều ngược lại.* Nếu $\int m|A|^2 \, d\omega < \infty$, thì khi $y > 0$, thừa số $e^{-my}$ cho phép lấy mọi đạo hàm dưới dấu tích phân, và $\Delta u = u$. Phép tính vừa rồi cho @eq:whop-energy. Cuối cùng, $\widehat{u(\cdot, y)} - A = (e^{-my} - 1)A$ tiến tới 0 trong $L^2$ theo định lý hội tụ bị trội.
:::

Vậy $f(x) = u(x, 0)$ tồn tại theo nghĩa một giới hạn trong $L^2(\mathbb{R})$. Đạo hàm $\partial_y u(\cdot, y)$ có biến đổi là $-m A e^{-my}$, và hàm này không nhất thiết có giới hạn trong $L^2$. Nhưng với mỗi hàm trơn $\varphi$ có giá compact, các số $\int \partial_y u(x, y) \varphi(x) \, dx$ có giới hạn khi $y \to 0$. Giới hạn này là $-\frac{1}{2\pi} \int m(\omega) A(\omega) \hat\varphi(-\omega) \, d\omega$. Vậy ta có thể nói thế nào là một nghiệm.

::: definition def:whop-mixed (Nghiệm của bài toán hỗn hợp) {lean="none: dựa trên lem:whop-representation"}
Một hàm $u$ có các tính chất @eq:whop-energy-class *giải bài toán hỗn hợp* @eq:whop-mixed nếu

1. hàm biên $f$ của nó thỏa mãn $f(x) = e^{-x}$ với hầu khắp $x > 0$;
2. tích phân $\int \partial_y u(x, y) \, \varphi(x) \, dx \to 0$ khi $y \to 0$ với mỗi $\varphi \in C_c^\infty(-\infty, 0)$.
:::

## Kỹ thuật

Có hai hàm chưa biết trên biên: thông lượng $q(x) = -\partial_y u(x, 0)$ với $x > 0$, và giá trị biên $f(x)$ với $x < 0$. Để tìm chúng, ta tạm giả sử cả hai đều khả tích. Định lý bên dưới không cần giả thiết này. Đặt
$$ H(\omega) = \int_0^\infty q(x) \, e^{i\omega x} \, dx , \qquad F_-(\omega) = \int_{-\infty}^0 f(x) \, e^{i\omega x} \, dx . $$
Khi đó $H$ bị chặn và liên tục khi $\operatorname{Im} \omega \ge 0$ và chỉnh hình khi $\operatorname{Im} \omega > 0$, còn $F_-$ có các tính chất này trong nửa mặt phẳng dưới. Hàm $e^{-x}$ trên $(0, \infty)$ có biến đổi $\frac{i}{\omega + i}$. Theo @eq:whop-representation, biến đổi của thông lượng bằng $m$ nhân với biến đổi của hàm biên:
$$ H(\omega) = \sqrt{\omega^2 + 1} \, \Big( \frac{i}{\omega + i} + F_-(\omega) \Big) , \qquad \omega \in \mathbb{R} . $$ {#eq:whop-technique}
Đây là một phương trình với hai hàm ẩn, như trong @eq:whop-half-line-transform. **Kỹ thuật Wiener-Hopf** giải phương trình này bằng bốn thao tác.

*Phân tích thành nhân tử.* Ta lấy nhánh chính của mỗi căn bậc hai. Khi đó $\sqrt{\omega + i}$ chỉnh hình khi $\operatorname{Im} \omega > -1$, và $\sqrt{\omega - i}$ chỉnh hình khi $\operatorname{Im} \omega < 1$. Với $\omega$ thực, các số $\omega + i$ và $\omega - i$ có acgumen đối nhau, nên $\sqrt{\omega^2 + 1} = \sqrt{\omega + i} \sqrt{\omega - i}$. Ta chia cho nhân tử của nửa mặt phẳng trên:
$$ \frac{H(\omega)}{\sqrt{\omega + i}} = \sqrt{\omega - i} \, F_-(\omega) + \frac{i \sqrt{\omega - i}}{\omega + i} . $$

*Tách.* Số hạng cuối chỉnh hình trong nửa mặt phẳng dưới, trừ một cực điểm tại $-i$. Tại điểm này, $\sqrt{\omega - i} = \sqrt{-2i} = 1 - i$, và $i(1 - i) = 1 + i$. Vậy ta chuyển cực điểm sang vế trái:
$$ \frac{H(\omega)}{\sqrt{\omega + i}} - \frac{1 + i}{\omega + i} = \sqrt{\omega - i} \, F_-(\omega) + i \, \frac{\sqrt{\omega - i} - (1 - i)}{\omega + i} . $$ {#eq:whop-technique-split}

*Thác triển.* Vế trái chỉnh hình trong nửa mặt phẳng trên, và vế phải chỉnh hình trong nửa mặt phẳng dưới. Chúng bằng nhau trên đường thẳng thực. Vậy chúng cùng nhau tạo thành một hàm nguyên $E$, theo lập luận trong chứng minh của @prop:whop-unique-factors.

*Dùng độ tăng.* Vế trái bị chặn, và vế phải không vượt quá $C(1 + |\omega|)^{1/2}$. Vậy $E$ là một đa thức (@prop:cif-polynomial-growth), và $E$ tăng chậm hơn $\omega$. Do đó $E$ là hằng số. Vế trái tiến tới 0 khi $|\omega| \to \infty$ trong nửa mặt phẳng trên, nên $E = 0$.

Bây giờ vế trái của @eq:whop-technique-split bằng 0, và điều này cho thông lượng:
$$ H(\omega) = \frac{1 + i}{\sqrt{\omega + i}} . $$ {#eq:whop-flux-transform}
Với $x^{-1/2} e^{-x}$ trên $(0, \infty)$, biến đổi là $\Gamma(\frac12) (1 - i\omega)^{-1/2} = \sqrt\pi \, e^{i\pi/4} / \sqrt{\omega + i}$, vì $1 - i\omega = -i(\omega + i)$. Do $1 + i = \sqrt2 \, e^{i\pi/4}$, thông lượng là $q(x) = \sqrt{\frac2\pi} \, x^{-1/2} e^{-x}$.

Bản thân nghiệm có biến đổi $A = \frac Hm$ trên biên. Phép biến đổi ngược dẫn đến *hàm sai số bù* $\operatorname{erfc}(s) = \frac{2}{\sqrt\pi} \int_s^\infty e^{-t^2} \, dt$. Ta không tính phép biến đổi này, vì có thể kiểm tra kết quả một cách trực tiếp.

## Định lý

::: theorem thm:whop-mixed-problem (Bài toán hỗn hợp) {lean="none: dựa trên lem:whop-representation"}
Có đúng một hàm $u$ với năng lượng hữu hạn giải bài toán hỗn hợp @eq:whop-mixed. Với $r = \sqrt{x^2 + y^2}$, hàm này là
$$ u(x, y) = e^{-x} \operatorname{erfc} \sqrt{r - x} . $$ {#eq:whop-mixed-solution}
Khi $x < 0$, giá trị biên của nó là $e^{|x|} \operatorname{erfc} \sqrt{2|x|}$. Khi $x > 0$, đạo hàm $\partial_y u(x, 0)$ tồn tại, và
$$ -\partial_y u(x, 0) = \sqrt{\frac{2}{\pi x}} \, e^{-x} . $$ {#eq:whop-flux}
:::

::: proof
Kế hoạch như sau: để có tính duy nhất, ta thử điều kiện thứ hai với chính hiệu của hai nghiệm, và điều này cho năng lượng. Để có sự tồn tại, ta kiểm tra công thức.

*Bước 1: tính duy nhất.* Cho $u$ là hiệu của hai nghiệm, với hàm biên $f$ và $A = \hat f$. Khi đó $f = 0$ hầu khắp nơi trên $(0, \infty)$, và
$$ \int_{-\infty}^\infty m(\omega) \, A(\omega) \, \hat\varphi(-\omega) \, d\omega = 0 \qquad \text{với mọi } \varphi \in C_c^\infty(-\infty, 0) . $$ {#eq:whop-test}
Nếu $\varphi$ là liên hợp phức của $\psi$, thì $\hat\varphi(-\omega)$ là liên hợp phức của $\hat\psi(\omega)$. Ta khẳng định rằng có các hàm $\psi_j \in C_c^\infty(-\infty, 0)$ với $\int m |\hat\psi_j - A|^2 \, d\omega \to 0$. Theo @eq:whop-test và bất đẳng thức Cauchy-Schwarz, điều này cho $\int m |A|^2 \, d\omega = 0$, nên $u = 0$.

Ta xây dựng $\psi_j$ trong ba bước, và mỗi bước gây ra một sai số nhỏ theo chuẩn này. Thứ nhất, ta dời $f$ sang trái: hàm $f(x + \varepsilon)$ có biến đổi $e^{-i\omega\varepsilon} A$, và $\int m |e^{-i\omega\varepsilon} - 1|^2 |A|^2 \, d\omega \to 0$ theo định lý hội tụ bị trội. Hàm này bằng 0 khi $x > -\varepsilon$. Thứ hai, ta lấy tích chập với một hàm trơn $\varrho_\eta \ge 0$ có $\int \varrho_\eta = 1$ và bằng 0 ở ngoài $(-\eta, \eta)$, với $\eta < \varepsilon$. Biến đổi được nhân với $\hat\varrho_\eta$, là hàm bị chặn bởi 1 và tiến tới 1 khi $\eta \to 0$. Kết quả $\psi$ là hàm trơn, bằng 0 khi $x > -\varepsilon + \eta$, và $\psi$ và $\psi'$ thuộc $L^2$. Thứ ba, cho $\chi$ là một hàm trơn có giá compact với $\chi = 1$ ở gần 0. Khi đó $\chi(\frac xR) \psi$ hội tụ tới $\psi$ trong $L^2$ khi $R \to \infty$, và đạo hàm cũng vậy. Vì $m \le 1 + \omega^2$, tích phân với $m$ không vượt quá $2\pi$ lần tổng bình phương của hai chuẩn $L^2$ này.

*Bước 2: phương trình.* Đặt $s = \sqrt{r - x}$. Trong tọa độ cực, $r - x = 2r \sin^2 \frac\theta2$, nên $s = \sqrt{2r} \, \sin \frac\theta2$. Đây là $\sqrt2$ lần phần ảo của hàm chỉnh hình $\sqrt z$ với $z = x + iy$. Do đó $\Delta s = 0$. Đạo hàm của $\sqrt z$ là $\frac{1}{2\sqrt z}$, nên
$$ |\nabla s|^2 = \frac{2}{4|z|} = \frac{1}{2r} , \qquad \partial_x s = \sqrt2 \operatorname{Im} \frac{1}{2\sqrt z} = -\frac{\sin(\theta/2)}{\sqrt{2r}} = -\frac{s}{2r} . $$
Hàm $F(s) = \operatorname{erfc}(s)$ thỏa mãn $F'' = -2sF'$. Với $u = e^{-x} F(s)$, ta được
$$ \Delta u = e^{-x} \big( F - 2F' \, \partial_x s + F'' \, |\nabla s|^2 + F' \, \Delta s \big) = e^{-x} \Big( F + \frac{sF'}{r} - \frac{2sF'}{2r} \Big) = u . $$

*Bước 3: năng lượng hữu hạn.* Với $s \ge 0$, ta có $\operatorname{erfc}(s) \le e^{-s^2}$, vì $s^2 + t^2 \le (s + t)^2$ khi $t \ge 0$. Vậy $0 < u \le e^{-x - (r - x)} = e^{-r}$. Ngoài ra $|F'(s)| = \frac{2}{\sqrt\pi} e^{-s^2}$, và
$$ |\nabla u| \le u + e^{-x} |F'(s)| \, |\nabla s| \le e^{-r} \Big( 1 + \frac{2}{\sqrt\pi} \cdot \frac{1}{\sqrt{2r}} \Big) . $$
Bình phương của hàm này khả tích trên nửa mặt phẳng, vì $\frac1r$ khả tích ở gần 0 trong mặt phẳng.

*Bước 4: các điều kiện biên.* Cho $y \to 0$. Khi $x > 0$, ta có $s \to 0$ và $u \to e^{-x}$. Khi $x < 0$, ta có $s \to \sqrt{2|x|}$. Vì $u \le e^{-|x|}$, sự hội tụ cũng xảy ra trong $L^2(\mathbb{R})$, nên hàm biên là $f(x) = e^{-x}$ khi $x > 0$. Đây là điều kiện thứ nhất. Ở gần một điểm $(x, 0)$ với $x < 0$, công thức @eq:whop-mixed-solution xác định một hàm trơn và chẵn theo $y$. Vậy $\partial_y u(x, y) \to 0$ khi $y \to 0$, đều trên mỗi tập con compact của $(-\infty, 0)$. Đây là điều kiện thứ hai.

*Bước 5: thông lượng.* Với $x > 0$ và $y \to 0$, ta có $\theta \to 0$ và
$$ \partial_y s = \sqrt2 \operatorname{Im} \frac{i}{2\sqrt z} = \frac{\cos(\theta/2)}{\sqrt{2r}} \to \frac{1}{\sqrt{2x}} , \qquad \partial_y u = e^{-x} F'(s) \, \partial_y s \to -\frac{2}{\sqrt\pi} \cdot \frac{e^{-x}}{\sqrt{2x}} . $$
Đây là @eq:whop-flux.
:::

Trong @fig:whop-flux có hai hàm biên của nghiệm, là thông lượng và giá trị.

::: figure fig:whop-flux {fig=n24-whop-flux width=0.85}
Bên trái: thông lượng $\sqrt{2/(\pi x)} \, e^{-x}$ qua mép khi $x > 0$. Khi $x < 0$, thông lượng bằng 0. Bên phải: giá trị biên của $u$, bằng $e^{-x}$ khi $x > 0$ và bằng $e^{|x|} \operatorname{erfc} \sqrt{2|x|}$ khi $x < 0$. Giá trị này liên tục tại 0 với giá trị 1, nhưng hệ số góc ở bên trái là vô hạn.
:::

Tại điểm 0, thông lượng là vô hạn như $x^{-1/2}$, và $u \approx 1 - \frac{2}{\sqrt\pi} \sqrt{2r} \sin \frac\theta2$. Vết nứt trong @sec:siec-hypersingular có cùng căn bậc hai ấy ở đầu của nó. Trong cả hai bài toán, điều kiện trên biên đổi loại tại một điểm, và số mũ $\frac12$ đến từ sự thay đổi này.

::: pitfall pit:whop-energy (Không có năng lượng thì có nhiều nghiệm hơn)
Hàm $v = r^{-1/2} e^{-r} \sin \frac\theta2$ thỏa mãn $\Delta v = v$. Hàm này bằng 0 khi $x > 0$, $y = 0$, và $\partial_y v = 0$ khi $x < 0$, $y = 0$. Vậy $u + cv$ thỏa mãn cả ba điều kiện của @eq:whop-mixed tại mỗi điểm với $y > 0$ hoặc $x \ne 0$. Nhưng $|\nabla v|$ tăng như $r^{-3/2}$ tại 0, và bình phương của nó không khả tích ở đó. Trong kỹ thuật trên, $v$ ứng với một hằng số $E \ne 0$. Thông lượng của $v$ không khả tích tại 0, nên giả thiết của ta về $q$ đã loại hàm này. Trong những bài toán như vậy, điều kiện tại điểm mép là một phần của bài toán.
:::

::: example ex:whop-mixed-slow (Một giá trị biên giảm chậm hơn)
Cho $0 < c < 1$, và thay $e^{-x}$ bằng $e^{-cx}$ trong @eq:whop-mixed. Cực điểm chuyển từ $-i$ sang $-ic$. Số cần chuyển sang vế trái là $i \sqrt{-ic - i} = \sqrt{1 + c} \, e^{i\pi/4}$, nên
$$ H(\omega) = \sqrt{1 + c} \, e^{i\pi/4} \, \frac{\sqrt{\omega + i}}{\omega + ic} = \sqrt{1 + c} \, \frac{e^{i\pi/4}}{\sqrt{\omega + i}} \Big( 1 + \frac{i(1 - c)}{\omega + ic} \Big) . $$
Tích của các biến đổi là biến đổi của một tích chập. Vậy dưới các giả thiết của kỹ thuật, thông lượng là
$$ q(x) = \sqrt{1 + c} \left( \frac{e^{-x}}{\sqrt{\pi x}} + \sqrt{1 - c} \; e^{-cx} \operatorname{erf} \sqrt{(1 - c)x} \right) , \qquad \operatorname{erf} = 1 - \operatorname{erfc} . $$ {#eq:whop-flux-slow}
Khi $c \to 1$, đây là @eq:whop-flux. Khi $x$ lớn, thông lượng này gần với $\sqrt{1 - c^2} \, e^{-cx}$, là thông lượng của nghiệm $e^{-cx - \sqrt{1 - c^2} \, y}$ không biết đến phần cách nhiệt. Với $c = \frac12$, thương của hai thông lượng là 2.6482 tại $x = 0.1$, 1.1666 tại $x = 1$ và 1.0085 tại $x = 4$.
:::

## Nửa mặt phẳng của Sommerfeld

Bài toán nổi tiếng nhất thuộc loại này đến từ quang học. Một sóng phẳng gặp một màn chắn che một nửa đường thẳng của mặt phẳng. Ta tìm $u$ với $\Delta u + k^2 u = 0$ ở ngoài màn chắn và $u = 0$ trên màn chắn. Ở xa, $u$ phải là tổng của sóng tới, sóng phản xạ tại những nơi có sóng này, và một sóng giảm dần. Sommerfeld đã giải bài toán này năm 1896 [@sommerfeld1896]. Nghiệm của ông là một tích phân theo một đường, và ông tìm được nó nhờ các nghiệm của phương trình trên một mặt Riemann; công thức có trong [@merzon2021]. Các tài liệu về sau cũng giải bài toán này bằng kỹ thuật của mục này. Khi đó hàm cần phân tích thành nhân tử là $\sqrt{\omega^2 - k^2}$, với các không điểm trên đường thẳng thực. Người ta xem bài toán là giới hạn của các bài toán với $k$ phức. Ta không thực hiện điều này.

::: check chk:whop-technique
1. Giá trị biên khi $x > 0$ là $2e^{-x}$ thay cho $e^{-x}$, và $\partial_y u = 0$ khi $x < 0$. Tìm $u$. Thông lượng toàn phần $\int_0^\infty q(x) \, dx$ bằng bao nhiêu?
2. Trong bước “dùng độ tăng”, ta biết gì về $E$ nếu chỉ biết $|H(\omega)| \le C(1 + |\omega|)$?
3. Dùng @eq:whop-energy, chỉ ra rằng $\int \int (|u|^2 + |\nabla u|^2) \, dx \, dy = \int_0^\infty q(x) \, e^{-x} \, dx$ với nghiệm của @thm:whop-mixed-problem. Tính giá trị này.
:::
