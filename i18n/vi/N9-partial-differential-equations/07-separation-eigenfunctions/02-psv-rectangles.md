---
title: "Hình chữ nhật"
source: content/N9-partial-differential-equations/07-separation-eigenfunctions/02-psv-rectangles.md
source_hash: "5b360aa2"
translator: agent
reviewed_by: ""
---

## Các tích của hàm sin

Cho $Q = (0, a_1) \times \dots \times (0, a_n)$ là một hộp trong $\mathbb{R}^n$. Một tích $X_1(x_1) \cdots X_n(x_n)$ giải $-\Delta u = \lambda u$ nếu $-X_i'' = \lambda_i X_i$ và $\lambda = \lambda_1 + \dots + \lambda_n$. Với giá trị $0$ trên các mặt bên, điều này cho, với $m = (m_1, \dots, m_n)$ gồm các số nguyên $m_i \ge 1$,
$$ s_m(x) = \prod_{i=1}^n \sin \frac{m_i \pi x_i}{a_i} , \qquad \lambda_m = \pi^2 \sum_{i=1}^n \frac{m_i^2}{a_i^2} . $$ {#eq:psv-box}
Chúng có đủ nhiều không? @sec:psv-weyl cũng cần các hàm côsin, nên ta chứng minh nhiều hơn một chút. Với mỗi biến, ta chọn một trong hai danh sách: tất cả các $\sin \frac{m_i \pi x_i}{a_i}$ với $m_i \ge 1$, hoặc tất cả các $\cos \frac{m_i \pi x_i}{a_i}$ với $m_i \ge 0$.

::: proposition prop:psv-rectangle (Các tích trên một hộp) {lean="none: Mathlib has no completeness of products of sine functions in L2 of a box"}
Chọn một trong hai danh sách cho mỗi biến $x_i$. Các tích gồm một hàm từ mỗi danh sách trực giao với nhau trong $L^2(Q)$, và không tích nào bằng $0$. Nếu $f \in L^2(Q)$ trực giao với tất cả các tích đó thì $f = 0$ hầu khắp nơi. Vậy sau khi chia cho chuẩn của chúng, các tích này lập thành một hệ trực chuẩn đầy đủ của $L^2(Q)$. Mỗi tích thỏa mãn $-\Delta u = \lambda_m u$ với $\lambda_m$ của @eq:psv-box.
:::

::: proof
Tích phân của tích hai hàm trong số này là tích của $n$ tích phân trên các khoảng $(0, a_i)$. Trên đó, các hàm sin khác nhau trực giao với nhau, và các hàm côsin khác nhau cũng vậy.

*Một biến.* Cho $f \in L^2(0, a)$ trực giao với mọi hàm sin. Thác triển lẻ của nó lên $(-a, a)$ trực giao với mọi hàm côsin vì nó lẻ, và trực giao với mọi hàm sin theo giả thiết. Vậy mọi hệ số Fourier của nó bằng $0$, và $f = 0$ hầu khắp nơi theo @thm:hilb-trig-complete, sau khi đổi thang từ $[-\pi, \pi]$ sang $[-a, a]$. Với các hàm côsin, ta dùng thác triển chẵn.

*Từ $n - 1$ sang $n$ biến.* Viết $x = (x', x_n)$. Cho $f$ trực giao với mọi tích $p(x') q(x_n)$. Với mỗi $p$, đặt $F_p(x_n) = \int f(x', x_n) p(x') \, dx'$. Theo định lý Fubini và bất đẳng thức Cauchy-Schwarz, $F_p$ xác định với hầu hết $x_n$ và nằm trong $L^2(0, a_n)$. Hàm này trực giao với mọi $q$, nên $F_p = 0$ hầu khắp nơi theo trường hợp một biến. Chỉ có đếm được các $p$. Vậy với hầu hết $x_n$, mọi số $F_p(x_n)$ đều bằng $0$ và $f(\cdot, x_n)$ bình phương khả tích. Theo trường hợp $n - 1$ biến, $f(\cdot, x_n) = 0$ hầu khắp nơi. Do đó $f = 0$ hầu khắp nơi trên $Q$.
:::

Khi dùng hàm sin cho mọi biến, mỗi tích triệt tiêu trên $\partial Q$. Khi dùng hàm côsin cho mọi biến, đạo hàm theo hướng pháp tuyến bằng $0$ trên mỗi mặt bên.

::: example ex:psv-square (Màng hình vuông)
Cho $Q = (0, \pi)^2$. Các trị riêng là $m^2 + k^2$, theo thứ tự $2, 5, 5, 8, 10, 10, 13, 13, \dots$. Giá trị $5$ là kép: $\sin x \sin 2y$ và $\sin 2x \sin y$ là nghiệm, và mọi tổ hợp của chúng cũng vậy. Vì $\sin 2x = 2 \sin x \cos x$ nên
$$ \cos\alpha \, \sin x \sin 2y + \sin\alpha \, \sin 2x \sin y = 2 \sin x \sin y \, ( \cos\alpha \cos y + \sin\alpha \cos x ) . $$ {#eq:psv-five}
Hai thừa số đầu dương ở bên trong. Vậy màng đứng yên tại nơi $\cos\alpha \cos y = -\sin\alpha \cos x$. Đây là đường thẳng $y = \frac\pi2$ khi $\alpha = 0$, đường chéo $x + y = \pi$ khi $\alpha = \frac\pi4$, đường chéo $y = x$ khi $\alpha = \frac{3\pi}{4}$, và một đường cong với các góc khác.
:::

::: definition def:psv-nodal (Tập nút)
**Tập nút** của một hàm liên tục $u$ trên một tập mở $U$ là tập các điểm $x \in U$ có $u(x) = 0$.
:::

::: lean def:psv-nodal
:::

@fig:psv-square-modes cho thấy bốn thành viên của họ này. Tất cả chúng phát ra cùng một âm, nên âm không xác định tập nút. Cát trên một tấm đang rung tụ lại trên những đường như vậy.

::: figure fig:psv-square-modes {fig=n9-psv-square-modes width=0.95}
Các tập nút trên hình vuông $(0, \pi)^2$ ứng với trị riêng $5$: hàm @eq:psv-five với $\alpha = 0$, $\frac\pi8$, $\frac\pi4$ và $\frac{3\pi}{4}$. Hàm dương trên phần sẫm màu và âm trên phần sáng màu.
:::

## Một tấm có một cạnh ấm

Cho $Q = (0, a) \times (0, b)$. Ta tìm $u$ với $\Delta u = 0$ trên $Q$, với các giá trị cho trước $g(x)$ trên cạnh $y = b$ và bằng $0$ trên ba cạnh còn lại. Cho $g$ thuộc lớp $C^1$ trên $[0, a]$ với $g(0) = g(a) = 0$, và cho $b_k$ là các hệ số sin của nó. Các tích của @sec:psv-rod triệt tiêu khi $x = 0$, $x = a$ và $y = 0$ cho
$$ u(x, y) = \sum_{k=1}^\infty b_k \, \frac{\sinh(k\pi y/a)}{\sinh(k\pi b/a)} \, \sin \frac{k\pi x}{a} . $$ {#eq:psv-plate}
Thương nằm giữa $0$ và $1$ khi $0 \le y \le b$. Đạo hàm $g'$ có các hệ số côsin $\frac{k\pi}{a} b_k$, và tổng bình phương của chúng hữu hạn. Theo bất đẳng thức Cauchy-Schwarz với $\sum k^{-2}$, tổng $\sum |b_k|$ hữu hạn. Vậy chuỗi hội tụ đều trên $\overline Q$, tổng liên tục ở đó, và có đúng các giá trị trên cả bốn cạnh. Khi $y \le b - \delta$, thương không vượt quá $2 e^{-k\pi\delta/a}$ với mọi $k$ lớn. Vậy có thể lấy đạo hàm từng số hạng, và $u$ điều hòa. Với dữ kiện trên cả bốn cạnh triệt tiêu tại các góc, ta cộng bốn nghiệm như vậy.

Hằng số $g = 1$ không triệt tiêu tại các góc. Các hệ số của nó là $\frac{4}{k\pi}$ với $k$ lẻ, và chuỗi vẫn hội tụ khi $y < b$. Tại tâm của một hình vuông, nó cho
$$ \sum_{k \ \text{lẻ}} \frac{4}{k\pi} \, (-1)^{(k-1)/2} \, \frac{1}{2 \cosh(k\pi/2)} = 0.253716 - 0.003812 + 0.000099 - \cdots = 0.2500 . $$
Chương 3 đã tìm ra giá trị đúng $\frac14$ bằng cách xoay hình vuông (@ex:plp-hot-side).

::: check chk:psv-rectangles
1. Trị riêng nhỏ nhất của hình vuông $(0, \pi)^2$ có ba hàm riêng độc lập là trị riêng nào?
2. Tìm $\lambda_1$, $\lambda_2$ và $\lambda_3$ của hình chữ nhật $(0, 2) \times (0, 1)$ với giá trị $0$ trên các cạnh.
3. Chứng minh của @prop:psv-rectangle dùng việc các tích $p$ lập thành một tập đếm được ở đâu?
:::
