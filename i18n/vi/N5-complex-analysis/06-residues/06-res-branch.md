---
title: Vết cắt nhánh
source: content/N5-complex-analysis/06-residues/06-res-branch.md
source_hash: "42fd60bd"
translator: agent
reviewed_by: ""
---

Các tích phân như $\int_0^\infty \frac{x^{a-1}}{1 + x} \, dx$ với $a$ không nguyên dẫn tới lũy thừa $z^{a-1}$, chỉ chỉnh hình trên một mặt phẳng có vết cắt. Vết cắt chính là nơi tích phân nằm, và các giá trị của lũy thừa trên hai bờ của nó khác nhau một nhân tử hằng.

## Lũy thừa trên mặt phẳng có vết cắt

Cho $\log$ là nhánh của lôgarit trên $\mathbb{C} \setminus [0, \infty)$ với $0 < \arg z < 2\pi$ (@def:cps-branch-log), sao cho $\log z = \ln |z| + i \arg z$. Đặt $z^{a-1} = e^{(a-1) \log z}$ trên cùng tập đó (@def:cps-power). Với $x > 0$, các giới hạn từ hai phía của vết cắt là
$$ \lim_{y \to 0^+} (x + iy)^{a-1} = x^{a-1} , \qquad \lim_{y \to 0^-} (x + iy)^{a-1} = x^{a-1} e^{2\pi i (a - 1)} = x^{a-1} e^{2\pi i a} , $$ {#eq:res-two-edges}
vì $\arg z \to 0$ từ phía trên và $\arg z \to 2\pi$ từ phía dưới.

**Chu tuyến lỗ khóa** chạy dọc bờ trên của vết cắt từ $\varepsilon$ tới $R$, một lần ngược chiều kim đồng hồ quanh $C(0, R)$, quay lại dọc bờ dưới từ $R$ tới $\varepsilon$, và một lần theo chiều kim đồng hồ quanh $C(0, \varepsilon)$. @fig:res-keyhole cho thấy nó với một khe nhỏ rộng $2\delta$ giữa hai bờ. Với $\delta > 0$, nó là một đường cong đóng trong mặt phẳng có vết cắt. Lũy thừa liên tục tới tận mỗi bờ từ phía của bờ đó, nên khi $\delta \to 0$ các tích phân dọc hai bờ dần tới các tích phân trên $[\varepsilon, R]$ với hai giới hạn của @eq:res-two-edges. Đường cong có chỉ số $1$ quanh mỗi điểm với $\varepsilon < |z| < R$ nằm ngoài vết cắt.

::: figure fig:res-keyhole {fig=n5-res-keyhole width=0.5}
Chu tuyến lỗ khóa với $\varepsilon = 0.35$, $R = 2$ và một khe rộng $2\delta = 0.16$ quanh vết cắt $[0, \infty)$, và cực điểm $-1$ của $\frac{z^{a-1}}{1 + z}$. Trên bờ trên, $z^{a-1}$ gần với $x^{a-1}$, và trên bờ dưới nó gần với $x^{a-1} e^{2\pi i a}$.
:::

::: proposition prop:res-keyhole (Một tích phân beta) {lean="none: needs a change of variables in an improper integral from the beta function of Mathlib; the proof is long"}
Với $0 < a < 1$,
$$ \int_0^\infty \frac{x^{a-1}}{1 + x} \, dx = \frac{\pi}{\sin \pi a} . $$ {#eq:res-keyhole}
:::

::: proof
Tích phân hội tụ, vì hàm dưới dấu tích phân xử sự như $x^{a-1}$ tại $0$ và như $x^{a-2}$ tại $\infty$. Đặt $f(z) = \frac{z^{a-1}}{1 + z}$ và $0 < \varepsilon < 1 < R$. Cực điểm duy nhất là $-1 = e^{i\pi}$, với thặng dư $e^{i\pi(a-1)} = -e^{i\pi a}$ theo @prop:res-simple-pole. Định lý thặng dư và giới hạn $\delta \to 0$ cho
$$ \big( 1 - e^{2\pi i a} \big) \int_\varepsilon^R \frac{x^{a-1}}{1 + x} \, dx + \oint_{C(0, R)} f \, dz - \oint_{C(0, \varepsilon)} f \, dz = -2\pi i \, e^{i\pi a} . $$
Trên $C(0, R)$, $|f| \le \frac{R^{a-1}}{R - 1}$, nên tích phân không vượt quá $\frac{2\pi R^a}{R - 1} \to 0$, vì $a < 1$. Trên $C(0, \varepsilon)$, $|f| \le \frac{\varepsilon^{a-1}}{1 - \varepsilon}$, nên tích phân không vượt quá $\frac{2\pi \varepsilon^a}{1 - \varepsilon} \to 0$, vì $a > 0$. Do đó
$$ \int_0^\infty \frac{x^{a-1}}{1 + x} \, dx = \frac{-2\pi i \, e^{i\pi a}}{1 - e^{2\pi i a}} = \frac{-2\pi i}{e^{-i\pi a} - e^{i\pi a}} = \frac{-2\pi i}{-2i \sin \pi a} = \frac{\pi}{\sin \pi a} . $$
:::

Với $a = \frac12$ giá trị là $\pi$, điều mà phép thế $x = t^2$ xác nhận: $\int_0^\infty \frac{2 \, dt}{1 + t^2} = \pi$. Cùng tích phân đó bằng $\Gamma(a) \Gamma(1 - a)$ với [[gamma-function|hàm gamma]] của N1 (@def:gamma-function), điều này cho công thức phản xạ $\Gamma(a) \Gamma(1 - a) = \frac{\pi}{\sin \pi a}$ của Chương 12. @exr:res-gamma-reflection chứng minh điều này.

Cùng phương pháp đó dùng được cho $\int_0^\infty x^{a-1} R(x) \, dx$ với một hàm hữu tỉ $R$ không có cực điểm trên $[0, \infty)$, khi tích phân hội tụ. Đáp số là $\frac{2\pi i}{1 - e^{2\pi i a}}$ nhân với tổng các thặng dư của $z^{a-1} R(z)$ (@exr:res-prove-keyhole).

## Lôgarit

Một lôgarit trong hàm dưới dấu tích phân cho một bước nhảy khác, và thường có một tích phân chưa biết thứ hai xuất hiện cùng với nó. Khi đó một chu tuyến cho ra hai tích phân.

::: example ex:res-log-integral (Tích phân của $\ln x/(1 + x^2)$)
Ta tính $I = \int_0^\infty \frac{\ln x}{1 + x^2} \, dx$. Cho $\log$ là nhánh trên $\mathbb{C}$ bỏ đi trục ảo âm, với $-\frac{\pi}{2} < \arg z < \frac{3\pi}{2}$. Với $x > 0$ nó cho $\log x = \ln x$ và $\log(-x) = \ln x + i\pi$. Lấy tích phân $f(z) = \frac{\log z}{1 + z^2}$ dọc chu tuyến có vết lõm của @fig:res-indented. Cực điểm duy nhất bên trong là $i$, với thặng dư $\frac{\log i}{2i} = \frac{i\pi/2}{2i} = \frac{\pi}{4}$. Hai đoạn thẳng cộng lại cho
$$ \int_\varepsilon^R \frac{\ln x}{1 + x^2} \, dx + \int_\varepsilon^R \frac{\ln x + i\pi}{1 + x^2} \, dx = \int_\varepsilon^R \frac{2\ln x + i\pi}{1 + x^2} \, dx . $$
Trên $S_R$, $|f| \le \frac{\ln R + 3\pi/2}{R^2 - 1}$, và cung có độ dài $\pi R$ cho một số hạng dần tới $0$. Trên nửa đường tròn nhỏ, $|f| \le \frac{|\ln \varepsilon| + 3\pi/2}{1 - \varepsilon^2}$, và độ dài $\pi \varepsilon$ làm cho số hạng này cũng dần tới $0$. Vậy
$$ \int_0^\infty \frac{2 \ln x + i\pi}{1 + x^2} \, dx = 2\pi i \cdot \frac{\pi}{4} = \frac{i\pi^2}{2} . $$
Phần thực cho $2I = 0$. Phần ảo cho $\pi \int_0^\infty \frac{dx}{1 + x^2} = \frac{\pi^2}{2}$, giá trị đã biết $\frac{\pi}{2}$ của tích phân thứ hai.
:::

Giá trị $I = 0$ cũng suy ra từ phép thế $x \mapsto \frac1x$, phép thế này biến $I$ thành $-I$. Phương pháp chu tuyến mở rộng được cho những trường hợp không có đối xứng như vậy, chẳng hạn $\int_0^\infty \frac{\ln x}{(x + 1)(x + 2)} \, dx$ trong @exr:res-mitrinovic.

::: check chk:res-branch
1. Với nhánh của @eq:res-two-edges, tính $i^{1/2}$, và giới hạn của $z^{1/2}$ tại $4$ từ phía dưới vết cắt.
2. Tại sao @prop:res-keyhole cần $0 < a < 1$?
3. Cho biết giá trị của @eq:res-keyhole với $a = \frac13$.
:::
