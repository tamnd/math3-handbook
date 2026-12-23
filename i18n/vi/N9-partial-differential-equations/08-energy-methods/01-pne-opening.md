---
title: "Một đồng nhất thức"
source: content/N9-partial-differential-equations/08-energy-methods/01-pne-opening.md
source_hash: "f51aac6c"
translator: agent
reviewed_by: ""
---

## Nhân rồi lấy tích phân từng phần

Cho $w$ thuộc lớp $C^2$ trên $\bar U \times [0, T]$. Quy tắc tích cho $\operatorname{div}(w \nabla w) = w \, \Delta w + |\nabla w|^2$ và $\operatorname{div}(w_t \nabla w) = w_t \, \Delta w + \partial_t \, \tfrac12 |\nabla w|^2$. Ta lấy tích phân trên $U$. Đạo hàm theo $t$ được đưa ra trước dấu tích phân, vì hàm dưới dấu tích phân và đạo hàm của nó liên tục trên một tập compact (@thm:mct-parameter-derivative). Định lý divergence cho
$$ \int_U |\nabla w|^2 \, dx = -\int_U w \, \Delta w \, dx + \int_{\partial U} w \, \partial_\nu w \, dS , $$ {#eq:pne-by-u}
$$ \frac{d}{dt} \, \frac12 \int_U |\nabla w|^2 \, dx = -\int_U w_t \, \Delta w \, dx + \int_{\partial U} w_t \, \partial_\nu w \, dS . $$ {#eq:pne-by-ut}
Dòng thứ nhất là một đồng nhất thức tại mỗi thời điểm, và nó cũng đúng cho một hàm chỉ phụ thuộc vào $x$. Bây giờ ta đưa các phương trình vào. Với một nghiệm của phương trình Laplace, của phương trình truyền nhiệt $w_t = \Delta w$ và của phương trình sóng $w_{tt} = \Delta w$, ta lần lượt được
$$ \int_U |\nabla w|^2 \, dx = \int_{\partial U} w \, \partial_\nu w \, dS , $$ {#eq:pne-laplace-energy}
$$ \frac{d}{dt} \, \frac12 \int_U w^2 \, dx = -\int_U |\nabla w|^2 \, dx + \int_{\partial U} w \, \partial_\nu w \, dS , $$ {#eq:pne-heat-energy}
$$ \frac{d}{dt} \, \frac12 \int_U \big( w_t^2 + |\nabla w|^2 \big) \, dx = \int_{\partial U} w_t \, \partial_\nu w \, dS . $$ {#eq:pne-wave-energy}
Với phương trình truyền nhiệt, vế trái bằng $\int_U w \, w_t \, dx = \int_U w \, \Delta w \, dx$. Với phương trình sóng, vế trái bằng $\int_U w_t w_{tt} \, dx$ cộng với vế trái của @eq:pne-by-ut, và các tích phân của $w_t \, \Delta w$ triệt tiêu nhau.

Các tích phân trên $\partial U$ bằng $0$ nếu $w = 0$ trên $\partial U$ với mọi $t$, và cũng triệt tiêu nếu $\partial_\nu w = 0$ ở đó. Phần còn lại có dấu xác định.

::: definition def:pne-energy-method (Phương pháp năng lượng) {lean="none: an informal description of a method, not a definition to state"}
Trong **phương pháp năng lượng**, ta nhân một phương trình vi phân với hàm chưa biết, với đạo hàm của nó theo $t$, hoặc với một biểu thức khác của hàm đó. Sau đó ta lấy tích phân từng phần và rút ra kết luận từ dấu của các tích phân còn lại.
:::

Để chứng minh tính duy nhất, ta lấy hiệu $w$ của hai nghiệm có cùng dữ kiện. Các phương trình là tuyến tính, nên $w$ giải phương trình với dữ kiện $0$. Nếu $w = 0$ trên $\partial U$ thì với phương trình Laplace, $\int |\nabla w|^2$ bằng $0$. Với nhiệt, $\frac12 \int w^2$ không tăng, còn với sóng, $\frac12 \int (w_t^2 + |\nabla w|^2)$ là hằng số. Trong cả ba trường hợp đều suy ra $w = 0$.

Năng lượng thấy ít hơn nguyên lý cực đại: nó chặn một tích phân của $w$, chứ không chặn các giá trị. Nhưng nó không cần hàm so sánh nào, nó xử lý đạo hàm theo pháp tuyến dễ dàng như các giá trị, và nó dùng được cho sóng, vốn không có nguyên lý cực đại.

::: example ex:pne-first (Một hình dạng, hai năng lượng)
Cho $U = (0, 1)$. Hàm $e^{-\pi^2 t} \sin \pi x$ giải phương trình truyền nhiệt, và $\frac12 \int_0^1 u^2 \, dx = \frac14 e^{-2\pi^2 t}$. Đạo hàm của số này là $-\frac{\pi^2}{2} e^{-2\pi^2 t}$, và đây chính là $-\int_0^1 u_x^2 \, dx$, đúng như @eq:pne-heat-energy nói. Hàm $\cos \pi t \, \sin \pi x$ giải phương trình sóng. Năng lượng của nó bằng $\frac{\pi^2}{4} ( \sin^2 \pi t + \cos^2 \pi t ) = \frac{\pi^2}{4}$ tại mọi thời điểm.
:::

::: pitfall pit:pne-boundary (Biên có thể cấp thêm năng lượng)
Hàm $u = x^2 + 2t$ giải phương trình truyền nhiệt trên $(0, 1)$, và $\int_0^1 u^2 \, dx$ tăng. Tích phân biên tại $x = 1$ bằng $u \, u_x = 2(1 + 2t)$, và lượng nhiệt này đi vào qua đầu mút đó. Trước khi nói rằng một năng lượng giảm, hãy nhìn các số hạng biên.
:::

::: check chk:pne-opening
1. Ngoài $w = 0$ và $\partial_\nu w = 0$, những điều kiện biên nào làm cho tích phân biên trong @eq:pne-heat-energy không lớn hơn $0$?
2. Cho $w_t = \Delta w - w$ trên $U$ với $w = 0$ trên $\partial U$. Đạo hàm của $\frac12 \int_U w^2 \, dx$ bằng bao nhiêu?
3. Hãy tính cả hai vế của @eq:pne-laplace-energy với $w = xy$ trên đĩa đơn vị.
:::
