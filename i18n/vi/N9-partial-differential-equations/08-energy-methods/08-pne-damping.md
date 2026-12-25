---
title: "Sự tắt dần và hai nửa của năng lượng"
source: content/N9-partial-differential-equations/08-energy-methods/08-pne-damping.md
source_hash: "f58ee5ff"
translator: agent
reviewed_by: ""
---

## Sóng tắt dần

Dây thật thì dừng lại. Mô hình đơn giản nhất thêm vào một lực ma sát tỉ lệ với vận tốc,
$$ u_{tt} + a \, u_t = \Delta u \ \text{ trong } U \times [0, \infty) , \qquad u = 0 \ \text{ trên } \partial U \times [0, \infty) , $$ {#eq:pne-damped}
với một hằng số $a > 0$. Như trong @eq:pne-wave-energy, ta được $E' = -a \int_U u_t^2 \, dx \le 0$. Nhưng $E$ giảm nhanh đến mức nào? Tại một thời điểm mà $u_t = 0$, nó hoàn toàn không giảm. Cách khắc phục là thay đổi năng lượng một chút.

::: proposition prop:pne-damped (Suy giảm theo hàm mũ) {lean="none: needs the energy identity for the damped wave equation on a bounded domain, which Mathlib does not have"}
Cho $U$ bị chặn với biên trơn, cho $\lambda_1$ là trị riêng Dirichlet thứ nhất của nó, và cho $u$ là một nghiệm của @eq:pne-damped thuộc lớp $C^2$ trên $\bar U \times [0, \infty)$. Cho $0 < \beta \le \frac a2$ và $\gamma = \beta (a - \beta) < \lambda_1$. Khi đó
$$ E(t) \le \frac{6 \lambda_1}{\lambda_1 - \gamma} \, e^{-2\beta t} \, E(0) \qquad (t \ge 0) . $$ {#eq:pne-damped-decay}
:::

@exr:pne-damped yêu cầu chứng minh. Năng lượng đã thay đổi là $F = \frac12 \int_U \big( (u_t + \beta u)^2 + |\nabla u|^2 - \gamma u^2 \big) \, dx$. Nó thỏa mãn $F' \le -2\beta F$, và theo bất đẳng thức Poincaré, nó so sánh được với $E$.

Điều này cho những tốc độ nào? Nếu $a < 2\sqrt{\lambda_1}$ thì được phép lấy $\beta = \frac a2$, vì $\gamma = \frac{a^2}{4}$. Tốc độ là $a$. Nếu $a \ge 2\sqrt{\lambda_1}$ thì mọi $\beta$ nhỏ hơn
$$ \beta^* = \frac{a - \sqrt{a^2 - 4\lambda_1}}{2} $$ {#eq:pne-best-rate}
đều được phép, vì $\beta^* (a - \beta^*) = \lambda_1$. Vậy mọi tốc độ nhỏ hơn $2\beta^*$ đều đạt được. Dạng dao động thứ nhất cho thấy các tốc độ này là tốt nhất. Cho $\varphi_1$ là hàm riêng thứ nhất, và giả sử nó thuộc lớp $C^2$ trên $\bar U$, như trên một khoảng. Khi đó $e^{-\beta t} \varphi_1$ là nghiệm của @eq:pne-damped nếu $\beta^2 - a\beta + \lambda_1 = 0$. Khi $a < 2\sqrt{\lambda_1}$, các nghiệm của phương trình này có phần thực $\frac a2$, và năng lượng giảm như $e^{-at}$, sai khác một thừa số bị chặn. Khi $a > 2\sqrt{\lambda_1}$, nghiệm nhỏ hơn là $\beta^*$. Khi $a = 2\sqrt{\lambda_1}$, nghiệm là nghiệm kép, và $(1 + \frac a2 t) \, e^{-at/2} \varphi_1$ cũng là một nghiệm. Năng lượng của nó có cỡ $t^2 e^{-at}$. Vậy ở đây chính tốc độ $a$ là sai, còn mọi tốc độ nhỏ hơn đều đúng.

Vậy $a = 2\sqrt{\lambda_1}$ là tốt nhất. Với ma sát lớn hơn, dây trườn chậm về trạng thái nghỉ.

::: example ex:pne-damped-string (Sự tắt dần tốt nhất của một dây)
Cho $U = (0, 1)$, nên $\lambda_1 = \pi^2$. Sự tắt dần tốt nhất là $a = 2\pi$, tức là *tắt dần tới hạn* của dạng dao động thứ nhất. Khi đó với $t$ lớn, sau mỗi đơn vị thời gian năng lượng giảm theo một thừa số gần với $e^{-2\pi} = 0.0019$. Khi dạng dao động thứ nhất bắt đầu từ trạng thái nghỉ, đơn vị thời gian đầu tiên chỉ cho thừa số $0.050$, do số hạng $\frac a2 t$. Với $a = 1$, tốc độ là $1$. Với $a = 20$, tốc độ là $20 - \sqrt{400 - 4\pi^2} = 1.013$, hầu như không lớn hơn. @fig:pne-damped cho thấy tốc độ với mọi $a$.
:::

::: figure fig:pne-damped {fig=n9-pne-damped width=0.75}
Tốc độ suy giảm của năng lượng của một dây tắt dần có chiều dài $1$, theo hệ số tắt dần $a$: tốc độ là $a$ khi $a \le 2\pi$ và là $a - \sqrt{a^2 - 4\pi^2}$ khi $a \ge 2\pi$. Giá trị lớn nhất là $2\pi$, đạt tại $a = 2\pi$. Đường cong mảnh là tốc độ của dạng dao động thứ hai, với $4\pi^2$ thay cho $\pi^2$. Nó không bao giờ nằm dưới đường của dạng dao động thứ nhất.
:::

## Động năng và thế năng

Bây giờ cho $a = 0$. Mỗi nửa của năng lượng diễn biến thế nào?

::: example ex:pne-plucked (Dây được gảy)
Trong @ex:pwv-plucked, dây có chiều dài $1$ được kéo lên độ cao $1$ tại $x = \frac14$, và $c = 1$. Các hệ số sin của nó là $b_k = \frac{32 \sin(k\pi/4)}{3 k^2 \pi^2}$. Thay chuỗi của $g$ vào công thức của ví dụ đó. Khi đó $u = \sum_k b_k \cos k\pi t \, \sin k\pi x$, như trong @prop:psv-string, dù ở đây $g$ có một điểm gãy. Dạng dao động $k$ có năng lượng $\frac14 k^2 \pi^2 b_k^2$ tại mọi thời điểm, với phần động năng $\frac14 k^2 \pi^2 b_k^2 \sin^2 k\pi t$. Tổng là
$$ E = \sum_{k=1}^\infty \frac{k^2 \pi^2 b_k^2}{4} = \frac{256}{9\pi^2} \sum_{k=1}^\infty \frac{\sin^2 (k\pi/4)}{k^2} = \frac{256}{9\pi^2} \cdot \frac{3\pi^2}{32} = \frac83 . $$
Đây là $\frac12 \int_0^1 g'^2 \, dx = \frac12 \big( 16 \cdot \frac14 + \frac{16}{9} \cdot \frac34 \big)$. Lúc đầu toàn bộ năng lượng là thế năng. Khi $0 < t < \frac14$, chỉ đoạn nằm giữa hai điểm gãy chuyển động. Đoạn này có chiều dài $2t$ và vận tốc $\frac83$ hướng xuống, nên động năng là $\frac{64}{9} t$. Động năng tăng tới $\frac{16}{9}$ tại $t = \frac14$, giữ mức đó cho đến $t = \frac34$, rồi giảm về $0$ tại $t = 1$. Sau đó mọi thứ lặp lại. @fig:pne-string cho thấy điều này. Hai nửa chỉ bằng nhau tại những thời điểm riêng lẻ, nhưng trung bình của chúng trên $0 \le t \le 1$ đều bằng $\frac43$.
:::

::: figure fig:pne-string {fig=n9-pne-string width=0.8}
Động năng và thế năng của dây được gảy trong @ex:pne-plucked, tính bằng $4000$ số hạng của chuỗi, cùng với tổng $\frac83$ của chúng.
:::

Trên cả đường thẳng, sóng chạy ra xa, và khi đó sự cân bằng là chính xác.

::: proposition prop:pne-equipartition (Hai nửa bằng nhau) {lean="none: needs the Fourier transform solution of the wave equation in R^n with the Riemann-Lebesgue lemma for the energies, a long computation not done here"}
Cho $g \in C^2(\mathbb{R})$ và $h \in C^1(\mathbb{R})$ bằng $0$ khi $|x| \ge R$, và cho $u$ là nghiệm của $u_{tt} = u_{xx}$ với các dữ kiện này. Khi đó với mọi $t \ge R$
$$ \frac12 \int_{\mathbb{R}} u_t^2 \, dx = \frac12 \int_{\mathbb{R}} u_x^2 \, dx = \frac E2 . $$ {#eq:pne-equipartition}
:::

Đây là **sự chia đều năng lượng**: mỗi nửa nhận phần bằng nhau. Lý do nằm ở công thức d'Alembert: $u$ là một sóng chạy sang trái cộng với một sóng chạy sang phải. Với mỗi sóng đó, $u_t = \pm u_x$, nên hai nửa của nó bằng nhau. Đến thời điểm $R$, hai sóng đã tách rời nhau (@exr:pne-equipartition).

::: check chk:pne-damping
1. Với $a$ nào thì sự tắt dần của một màng hình vuông cạnh $1$ là tốt nhất, và tốc độ tốt nhất là bao nhiêu?
2. Cho $U = (0, 1)$ và $a = 3$. Hãy tìm $\beta$ và $\omega > 0$ sao cho $e^{-\beta t} \cos(\omega t) \sin \pi x$ là nghiệm của @eq:pne-damped. @prop:pne-damped cho tốc độ nào?
3. Cho $g = 0$ và cho $h \ne 0$ thỏa mãn $h = 0$ khi $|x| \ge R$. Hai nửa bằng bao nhiêu tại $t = 0$ và tại $t = R$?
:::
