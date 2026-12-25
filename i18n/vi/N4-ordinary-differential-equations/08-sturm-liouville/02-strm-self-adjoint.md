---
title: "Dạng tự liên hợp"
source: content/N4-ordinary-differential-equations/08-sturm-liouville/02-strm-self-adjoint.md
source_hash: "d3e84ce0"
translator: agent
reviewed_by: ""
---

Một ma trận đối xứng thực có các trị riêng thực và các vectơ riêng trực giao, theo @thm:spectral-real. Toán tử $L y = -(p y')' + q y$ với các điều kiện @eq:strm-conditions đối xứng theo cùng nghĩa đó, với một tích trong chứa trọng $w$. Mục này chứng minh rằng các trị riêng của nó là số thực, các hàm riêng ứng với các trị riêng khác nhau thì trực giao, và mỗi trị riêng chỉ có một hàm riêng, sai khác một thừa số.

## Tích trong có trọng

::: definition def:strm-weighted (Tích trong có trọng)
Cho $w$ liên tục với $w > 0$ trên $[a, b]$. **Tích trong có trọng** của hai hàm liên tục $f$ và $g$ trên $[a, b]$ là
$$ \langle f, g \rangle_w = \int_a^b f(t) \, \overline{g(t)} \, w(t) \, dt , $$ {#eq:strm-weighted}
với chuẩn $\| f \|_w = \langle f, f \rangle_w^{1/2}$.
:::

::: lean def:strm-weighted
:::

Đây là một [[inner-product|tích trong]] theo nghĩa của A2: nó tuyến tính theo $f$, nó thỏa $\langle g, f \rangle_w = \overline{\langle f, g \rangle_w}$, và $\langle f, f \rangle_w = \int |f|^2 w \, dt > 0$ với một hàm liên tục $f \ne 0$, vì hàm dưới dấu tích phân liên tục, không âm và dương tại một điểm nào đó. Vì $w$ nằm giữa hai hằng số dương $m_w$ và $M_w$,
$$ m_w \int_a^b |f|^2 \, dt \le \| f \|_w^2 \le M_w \int_a^b |f|^2 \, dt , $$
nên chuẩn có trọng và chuẩn tích phân thông thường so sánh được với nhau. Với một sợi dây, $\| y \|_w^2 = \int y^2 \rho / T \, dt$ đo động năng của một mode. Ở đây ta cho phép các giá trị phức vì chứng minh đầu tiên cần đến chúng. Mọi hệ số đều thực, nên phần thực và phần ảo của một nghiệm cũng là nghiệm, và từ mục sau trở đi ta chỉ làm việc với các hàm thực.

## Đồng nhất thức Lagrange

::: proposition prop:strm-lagrange (Đồng nhất thức Lagrange)
Cho $y$ và $z$ thuộc lớp $C^2$ trên $[a, b]$ và cho $L y = -(p y')' + q y$ với $p$ và $q$ thực. Khi đó
$$ z \, L y - y \, L z = -\big( p \, (y' z - y z') \big)' , $$ {#eq:strm-lagrange}
$$ \int_a^b \big( z \, L y - y \, L z \big) \, dt = \Big[ p \, (y z' - y' z) \Big]_a^b . $$ {#eq:strm-green}
Nếu $y$ và $z$ đều thỏa các điều kiện @eq:strm-conditions thì vế phải của @eq:strm-green bằng $0$.
:::

::: proof
Quy tắc đạo hàm của tích cho $\big( p (y' z - y z') \big)' = (p y')' z + p y' z' - p y' z' - y (p z')' = (p y')' z - y (p z')'$. Các số hạng chứa $q$ triệt tiêu nhau trong $z L y - y L z$, nên $z L y - y L z = -(p y')' z + y (p z')'$, đó là @eq:strm-lagrange. Lấy tích phân trên $[a, b]$ ta được @eq:strm-green.

Tại đầu $a$, các vectơ $\big( y(a), p(a) y'(a) \big)$ và $\big( z(a), p(a) z'(a) \big)$ đều trực giao với vectơ khác không $(\cos\alpha, -\sin\alpha)$. Vậy chúng nằm trên cùng một đường thẳng qua $0$ trong mặt phẳng, và định thức $y(a) \, p(a) z'(a) - p(a) y'(a) \, z(a)$ bằng $0$. Điều tương tự đúng tại $b$.
:::

::: lean prop:strm-lagrange
:::

Đồng nhất thức @eq:strm-lagrange là **đồng nhất thức Lagrange** cho toán tử $L$. Hàm $p (y' z - y z')$ là $p$ nhân với định thức Wronski của $z$ và $y$. Chương 7 đã gặp cùng đồng nhất thức này ở @eq:bvp-lagrange, cho toán tử $(P y')' + Q y$ ở đó. Khẳng định cuối của mệnh đề nói rằng $L$ đối xứng với tích trong tích phân thông thường:
$$ \int_a^b (L y) \, z \, dt = \int_a^b y \, (L z) \, dt $$
với mọi $y$ và $z$ thuộc lớp $C^2$ thỏa các điều kiện. Với $z$ phức, ta áp dụng điều này cho $\bar z$, hàm này cũng thỏa các điều kiện vì các góc là thực.

## Trị riêng thực và hàm riêng trực giao

::: theorem thm:strm-real-orthogonal (Các trị riêng là thực, các hàm riêng trực giao) {lean="none: thư viện này có tính trực giao của các hàm riêng, nhưng chưa có việc mọi giá trị riêng là số thực"}
Với một bài toán Sturm-Liouville chính quy, mọi trị riêng đều là số thực. Nếu $y$ và $z$ là các hàm riêng ứng với các trị riêng $\lambda \ne \mu$ thì $\langle y, z \rangle_w = 0$.
:::

::: proof
Cho $L y = \lambda w y$ với $y \ne 0$. Hàm $\bar y$ thỏa các điều kiện và là nghiệm của $L \bar y = \bar\lambda w \bar y$, vì $p$, $q$ và $w$ là thực. Theo @prop:strm-lagrange với $z = \bar y$,
$$ 0 = \int_a^b \big( \bar y \, L y - y \, L \bar y \big) \, dt = (\lambda - \bar\lambda) \int_a^b |y|^2 w \, dt . $$
Tích phân dương, nên $\lambda = \bar\lambda$.

Bây giờ cho $L y = \lambda w y$ và $L z = \mu w z$ với $\lambda \ne \mu$ thực. Ta có thể lấy $y$ và $z$ thực, vì phần thực hoặc phần ảo của một hàm riêng là một hàm riêng thực. Khi đó @eq:strm-green cho $0 = \int (z L y - y L z) \, dt = (\lambda - \mu) \int y z w \, dt$, nên $\langle y, z \rangle_w = 0$.
:::

Trọng tham gia vào tính trực giao. Với @ex:strm-euler, định lý nói rằng
$$ \int_0^1 \sin\Big( \frac{k\pi \ln(1 + t)}{\ln 2} \Big) \sin\Big( \frac{j\pi \ln(1 + t)}{\ln 2} \Big) \frac{dt}{1 + t} = 0 \qquad (j \ne k) , $$
vì $y_j y_k w = \sin(\cdot) \sin(\cdot) / (1 + t)$. Phép đổi biến $s = \ln(1 + t) / \ln 2$ biến tích phân này thành $\ln 2 \int_0^1 \sin k\pi s \, \sin j\pi s \, ds = 0$, đó là @eq:bvp-sine-orthogonal. Không có trọng thì tích phân không bằng $0$: với $j = 1$ và $k = 2$, tích phân thông thường $\int_0^1 y_1 y_2 \, dt$ xấp xỉ $-0.18$.

## Trị riêng đơn

::: proposition prop:strm-simple (Các trị riêng là đơn)
Với một bài toán Sturm-Liouville chính quy, các hàm riêng của một trị riêng $\lambda$ là các bội $c \, y$, $c \ne 0$, của một hàm riêng thực $y$. Một hàm riêng không triệt tiêu cùng lúc với đạo hàm của nó tại bất kỳ điểm nào.
:::

::: proof
Cho $y$ và $z$ là các hàm riêng ứng với $\lambda$. Cả hai là nghiệm của cùng một phương trình tuyến tính cấp hai, và cả hai thỏa điều kiện tại $a$. Như trong chứng minh của @prop:strm-lagrange, định thức Wronski của chúng triệt tiêu tại $a$, nên theo @prop:lvar-wronskian-zero chúng phụ thuộc tuyến tính. Phần thực hoặc phần ảo của một hàm riêng khác $0$, và nó là một hàm riêng thực $y$, nên mọi hàm riêng đều là $c y$. Nếu $y(t_0) = y'(t_0) = 0$ tại một điểm nào đó thì $y = 0$ theo tính duy nhất của bài toán giá trị ban đầu, điều này sai với một hàm riêng.
:::

Chứng minh chỉ dùng một đầu. Nó không đúng với các điều kiện tuần hoàn $y(a) = y(b)$, $p(a) y'(a) = p(b) y'(b)$, các điều kiện này buộc hai đầu với nhau. Các điều kiện đó cũng làm cho $L$ đối xứng, vì khi đó số hạng biên của @eq:strm-green là $p(b) W(b) - p(a) W(a) = 0$ khi $p(a) = p(b)$. Vậy @thm:strm-real-orthogonal đúng với chúng, nhưng các trị riêng không nhất thiết đơn: theo @prop:bvp-dirichlet-eigen, bài toán tuần hoàn cho $-y'' = \lambda y$ trên $[0, 2\pi]$ có hai hàm riêng $\cos nt$ và $\sin nt$ ứng với $\lambda = n^2$. @exr:strm-periodic yêu cầu các chi tiết.

Các hàm riêng chuẩn hóa là $\varphi_k = y_k / \| y_k \|_w$. Chúng tạo thành một tập trực chuẩn đối với $\langle \cdot , \cdot \rangle_w$, là thực và được xác định sai khác một dấu. Còn lại hai câu hỏi. Trị riêng có tồn tại không, và có bao nhiêu? Và mọi hàm có khai triển được theo các $\varphi_k$ không, như một vectơ trong một không gian hữu hạn chiều được khai triển theo một cơ sở trực chuẩn gồm các vectơ riêng? @sec:strm-pruefer và @sec:strm-oscillation trả lời câu hỏi thứ nhất bằng góc Prüfer, và @sec:strm-expansion trả lời câu hỏi thứ hai bằng hàm Green.

::: check chk:strm-self-adjoint
1. Chứng minh rằng $\langle 1, t \rangle_w = 0$ trên $[-1, 1]$ với $w = 1 + t^2$.
2. Tính $L y = -(t^2 y')'$ với $y = t$ và kiểm tra @eq:strm-lagrange với $y = t$ và $z = 1$.
3. Một bài toán chính quy có thể có các hàm riêng $\sin t$ và $\cos t$ ứng với cùng một trị riêng không?
:::
