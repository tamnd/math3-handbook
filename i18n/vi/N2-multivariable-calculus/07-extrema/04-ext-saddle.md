---
title: Điểm yên ngựa và các trường hợp suy biến
source: content/N2-multivariable-calculus/07-extrema/04-ext-saddle.md
source_hash: "6ef0ef53"
translator: agent
reviewed_by: ""
---

Một điểm tới hạn không phải là cực trị có tên riêng. Tên gọi đến từ hình dạng của chiếc yên ngựa: nó cao lên ở phía trước và phía sau, và thấp xuống ở hai bên.

::: definition def:saddle-point (Điểm yên ngựa)
Cho $U \subseteq \mathbb{R}^n$ là tập mở, và cho $\mathbf{a}$ là một điểm tới hạn của $f \colon U \to \mathbb{R}$. Điểm $\mathbf{a}$ là một **điểm yên ngựa** của $f$ khi $f$ không có cực trị địa phương tại $\mathbf{a}$. Như vậy mỗi quả cầu quanh $\mathbf{a}$ chứa các điểm $\mathbf{x}$ và $\mathbf{y}$ sao cho $f(\mathbf{x}) < f(\mathbf{a}) < f(\mathbf{y})$.
:::

::: lean def:saddle-point
:::

::: example ex:ext-saddle (Yên ngựa chuẩn)
Cho $f(x, y) = x^2 - y^2$. Gradient $(2x, -2y)$ của nó chỉ bằng không tại gốc tọa độ. Dọc theo trục $x$, $f(x, 0) = x^2$ có cực tiểu tại 0, và dọc theo trục $y$, $f(0, y) = -y^2$ có cực đại tại 0. Vậy gốc tọa độ là một điểm yên ngựa, như @fig:ext-saddle cho thấy. Ma trận Hesse $\operatorname{diag}(2, -2)$ không xác định dấu, và phần 3 của @thm:second-derivative-test-rn cũng nói như vậy. Tập mức $f = 0$ là cặp đường thẳng $y = \pm x$. Chúng chia mặt phẳng thành bốn hình quạt, trên đó $f$ lần lượt dương và âm.
:::

::: figure fig:ext-saddle {fig=n2-saddle width=0.6}
Yên ngựa $z = x^2 - y^2$. Dọc theo trục $x$, đồ thị đi theo parabol $z = x^2$, mở lên trên. Dọc theo trục $y$, đồ thị đi theo $z = -y^2$, mở xuống dưới.
:::

Theo @thm:second-derivative-test-rn, một điểm tới hạn có ma trận Hesse không xác định dấu là một điểm yên ngựa. Chiều ngược lại không đúng. Một điểm yên ngựa có thể có ma trận Hesse nửa xác định, và khi đó tiêu chuẩn của @sec:ext-second-test không cho kết luận. Một điểm tới hạn như vậy, tại đó $\det H_f(\mathbf{a}) = 0$, được gọi là suy biến.

## Các điểm tới hạn suy biến

Tại một điểm tới hạn suy biến, các số hạng cấp ba hay cấp bốn quyết định. Các ví dụ dưới đây đều xét tại gốc tọa độ, nơi mỗi hàm có gradient $\mathbf{0}$.

::: example ex:ext-same-hessian (Ba hàm có cùng ma trận Hesse)
Các hàm
$$ x^2 + y^4, \qquad x^2 - y^4, \qquad x^2 + y^3 $$
đều có ma trận Hesse $\operatorname{diag}(2, 0)$ tại gốc tọa độ. Hàm thứ nhất dương trừ tại gốc tọa độ, nên nó có cực tiểu ngặt tại đó. Hàm thứ hai bằng $-y^4 < 0$ trên trục $y$ và bằng $x^2 > 0$ trên trục $x$, nên gốc tọa độ là một điểm yên ngựa. Hàm thứ ba bằng $y^3$ trên trục $y$, nhận cả hai dấu, nên gốc tọa độ lại là một điểm yên ngựa. Các đạo hàm cấp hai không thể phân biệt ba trường hợp này.
:::

Ma trận Hesse thậm chí có thể bằng không. Khi đó tại gốc tọa độ, $x^4 + y^4$ có cực tiểu ngặt, $-x^4 - y^4$ có cực đại ngặt, và $x^4 - y^4$ có một điểm yên ngựa.

::: example ex:ext-monkey-saddle (Yên ngựa con khỉ)
Cho $f(x, y) = x^3 - 3xy^2$. Gradient của nó là $(3x^2 - 3y^2, \ -6xy)$, chỉ bằng không tại gốc tọa độ, và mọi đạo hàm riêng cấp hai của nó đều bằng không tại đó. Trong tọa độ cực $x = r\cos\theta$ và $y = r\sin\theta$,
$$ f = r^3 (\cos^3\theta - 3\cos\theta\sin^2\theta) = r^3 \cos 3\theta . $$
Dấu của $\cos 3\theta$ đổi sáu lần quanh đường tròn, tại $\theta = 30°, 90°, 150°, 210°, 270°$ và $330°$. Vậy đồ thị có ba ngọn đồi và ba thung lũng quanh gốc tọa độ, và gốc tọa độ là một điểm yên ngựa. Người cưỡi ngựa cần hai thung lũng cho hai chân, còn một con khỉ cần thêm thung lũng thứ ba cho cái đuôi: tên gọi đến từ đó. @fig:ext-monkey-saddle cho thấy đồ thị và các hình quạt.
:::

::: figure fig:ext-monkey-saddle {fig=n2-monkey-saddle width=0.9}
Yên ngựa con khỉ $x^3 - 3xy^2 = r^3 \cos 3\theta$. (a) Đồ thị trên hình tròn đơn vị, với ba sống núi và ba thung lũng. (b) Dấu của $f$: các đường thẳng qua gốc tọa độ ở góc $30°$, $90°$ và $150°$ chia mặt phẳng thành sáu hình quạt, và $f$ dương trên các hình quạt được tô.
:::

## Các đường thẳng là chưa đủ

Để chứng tỏ một điểm tới hạn là cực tiểu địa phương ngặt, ta dễ muốn kiểm tra mỗi đường thẳng đi qua nó. Nếu $f$ có cực tiểu ngặt tại $\mathbf{a}$ dọc theo mỗi đường thẳng qua $\mathbf{a}$, thì $f$ có nhất thiết có cực tiểu địa phương ngặt tại $\mathbf{a}$ không? Một ví dụ của Peano cho thấy câu trả lời là không.

::: example ex:ext-peano (Cực tiểu trên mỗi đường thẳng, nhưng không có cực tiểu)
Cho
$$ f(x, y) = (y - x^2)(y - 2x^2) = y^2 - 3x^2 y + 2x^4 . $$
Gradient $(-6xy + 8x^3, \ 2y - 3x^2)$ bằng không tại gốc tọa độ, và $H_f(\mathbf{0}) = \operatorname{diag}(0, 2)$, nên gốc tọa độ là một điểm tới hạn suy biến. Trên đường thẳng $y = mx$ với $m \ne 0$,
$$ f(t, mt) = t^2 (m - t)(m - 2t) , $$
và biểu thức này dương khi $0 < |t| < |m|/2$. Trên trục $x$ ta có $f = 2x^4$, và trên trục $y$ ta có $f = y^2$. Vậy trên mỗi đường thẳng qua gốc tọa độ, $f$ có cực tiểu địa phương ngặt tại gốc tọa độ. Nhưng trên parabol $y = \tfrac32 x^2$, nằm giữa hai parabol $y = x^2$ và $y = 2x^2$,
$$ f\big(x, \tfrac32 x^2\big) = \tfrac12 x^2 \cdot \big(-\tfrac12 x^2\big) = -\tfrac14 x^4 < 0 . $$
Vậy mỗi quả cầu quanh gốc tọa độ chứa những điểm có $f < 0 = f(\mathbf{0})$, và gốc tọa độ là một điểm yên ngựa.
:::

::: pitfall pit:ext-lines-not-enough
Cực tiểu ngặt trên mỗi đường thẳng qua $\mathbf{a}$ không cho một cực tiểu địa phương tại $\mathbf{a}$. Trong @ex:ext-peano, khoảng trên đường thẳng $y = mx$ nơi $f > 0$ có độ dài $|m|$, và độ dài này co về không khi đường thẳng quay về phía trục $x$. Không có một quả cầu nào dùng được cho mọi đường thẳng. Khi ma trận Hesse xác định dương, @lem:ext-definite-bound cho một chặn đều theo hướng, và đó là lý do @thm:second-derivative-test-rn đúng.
:::

Một cực tiểu địa phương vẫn buộc ma trận Hesse phải nửa xác định dương (@exr:ext-hessian-necessary). Nếu ma trận Hesse không xác định dấu, điểm đó là một điểm yên ngựa theo phần 3 của @thm:second-derivative-test-rn, kể cả khi nó suy biến. Vậy trường hợp khó là khi ma trận Hesse nửa xác định nhưng không xác định dương hay âm.

::: check chk:ext-saddle
1. Chứng tỏ rằng gốc tọa độ là một điểm yên ngựa của $x^4 - y^4$.
2. Chứng tỏ rằng gốc tọa độ là một điểm yên ngựa của $x^3 + y^2$. Ma trận Hesse của hàm tại đó là gì?
:::
