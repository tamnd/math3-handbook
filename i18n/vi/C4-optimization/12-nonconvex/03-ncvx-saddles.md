---
title: "Điều kiện bậc hai và điểm yên ngựa"
source: content/C4-optimization/12-nonconvex/03-ncvx-saddles.md
source_hash: "912a0238"
translator: agent
reviewed_by: ""
---

Một điểm ε-dừng có thể là một điểm yên ngựa. Mục này biến các điều kiện bậc hai của Chương 3 thành một mục tiêu cho các phương pháp, và theo dõi phương pháp hạ gradient gần một điểm yên ngựa.

## Điểm dừng bậc hai

Cho $f$ thuộc lớp $C^2$. Theo @prop:kkt-second-order-unconstrained, một điểm cực tiểu địa phương $x^*$ có $\nabla f(x^*) = 0$ và ma trận Hesse $\nabla^2 f(x^*)$ nửa xác định dương, và một điểm tới hạn có ma trận Hesse xác định dương là một điểm cực tiểu địa phương ngặt. Khi có ràng buộc, @thm:kkt-second-order kiểm tra ma trận Hesse của hàm Lagrange trên nón tới hạn. Ta dùng điều kiện thứ nhất làm mục tiêu. Ta viết $\lambda_{\min}(H)$ cho trị riêng nhỏ nhất của một ma trận đối xứng $H$, khi đó $H$ nửa xác định dương khi và chỉ khi $\lambda_{\min}(H) \ge 0$.

::: definition def:ncvx-second-order-stationary (Điểm dừng bậc hai)
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^2$. Một điểm $x$ là một **điểm dừng bậc hai** của $f$ nếu $\nabla f(x) = 0$ và $\lambda_{\min}(\nabla^2 f(x)) \ge 0$. Cho ma trận Hesse Lipschitz với hằng số $\rho$, và cho $\varepsilon > 0$. Một điểm $x$ là một điểm ε-dừng bậc hai nếu
$$ \lVert \nabla f(x) \rVert \le \varepsilon \qquad \text{and} \qquad \lambda_{\min} \big( \nabla^2 f(x) \big) \ge -\sqrt{\rho \varepsilon} . $$ {#eq:ncvx-eps-second-order}
:::

::: lean def:ncvx-second-order-stationary
:::

Hai dung sai co giãn như nhau: $\sqrt{\rho \varepsilon}$ có đơn vị của ma trận Hesse. Cách co giãn này đến từ phương pháp Newton với chính quy hóa bậc ba của Y. Nesterov và B. Polyak, phương pháp tìm ra những điểm như vậy [@nesterov2018, Section 4.1].

::: definition def:ncvx-strict-saddle (Điểm yên ngựa ngặt)
Cho $f$ thuộc lớp $C^2$. Một điểm tới hạn $x$ của $f$ là một **điểm yên ngựa ngặt** nếu $\lambda_{\min}(\nabla^2 f(x)) < 0$.
:::

::: lean def:ncvx-strict-saddle
:::

Tại một điểm yên ngựa ngặt có một hướng $d$ với $d^{\mathsf T} \nabla^2 f(x) d < 0$, một hướng có độ cong âm, và $f$ giảm dọc theo hướng đó ở bậc hai. Vậy một điểm yên ngựa ngặt không phải là điểm cực tiểu địa phương. Mỗi điểm tới hạn của một hàm $C^2$ hoặc là một điểm dừng bậc hai, hoặc là một điểm yên ngựa ngặt. Vấn đề là một điểm dừng bậc hai không nhất thiết là điểm cực tiểu địa phương. Hàm $f(x, y) = x^2 + y^3$ có một điểm tới hạn duy nhất $0$, với ma trận Hesse $\operatorname{diag}(2, 0)$, là ma trận nửa xác định dương. Thế nhưng $f(0, y) = y^3 < 0$ với $y < 0$. @sec:ncvx-hard chỉ ra rằng nói chung không có phép kiểm tra hiệu quả nào quyết định được những trường hợp như vậy. Tính dừng bậc hai là mục tiêu mà các phương pháp có thể đạt tới.

## Một hàm có một điểm yên ngựa

Hàm
$$ f(x, y) = \frac12 x^2 - \frac12 y^2 + \frac14 y^4 $$ {#eq:ncvx-saddle}
là mô hình của chương này (@fig:ncvx-opening), với ma trận Hesse $\operatorname{diag}(1, 3y^2 - 1)$.

::: proposition prop:ncvx-saddle-example (Phương pháp hạ gradient trên một hàm có điểm yên ngựa) {lean="none: các khẳng định về điểm tới hạn và các lần chạy của hạ gradient cần một phân tích dài về hàm này"}
Với hàm @eq:ncvx-saddle:

1. Các điểm tới hạn là $(0, 0)$, một điểm yên ngựa ngặt, và $(0, \pm 1)$, hai điểm cực tiểu toàn cục, với $f = -\frac14$.
2. Trên dải $S = \{ (x, y) : \lvert y \rvert \le \sqrt3 \}$, gradient Lipschitz với $L = 8$, và phương pháp hạ gradient với bước $t = \frac18$ ánh xạ $S$ vào chính nó.
3. Từ một điểm xuất phát trong $S$, phương pháp hạ gradient với bước $\frac18$ hội tụ tới $(0, 1)$ nếu $y_0 > 0$, tới $(0, -1)$ nếu $y_0 < 0$, và tới điểm yên ngựa $(0, 0)$ nếu $y_0 = 0$.
:::

::: proof
1. Gradient bằng không khi $x = 0$ và $y(y^2 - 1) = 0$. Tại $0$ ma trận Hesse là $\operatorname{diag}(1, -1)$, nên $0$ là một điểm yên ngựa ngặt. Tại $(0, \pm 1)$ nó là $\operatorname{diag}(1, 2)$. Vì $-\frac12 y^2 + \frac14 y^4 = \frac14 (y^2 - 1)^2 - \frac14$, ta có $f \ge -\frac14$, với dấu bằng xảy ra đúng tại $(0, \pm 1)$.
2. Trên $S$ các trị riêng của ma trận Hesse là $1$ và $3y^2 - 1 \in [-1, 8]$, nên gradient Lipschitz với $L = 8$ trên tập lồi $S$. Một bước với $t = \frac18$ ánh xạ $(x, y)$ thành $(\frac78 x, \varphi(y))$ với
$$ \varphi(y) = y - \frac{y^3 - y}{8} = \frac{y (9 - y^2)}{8} . $$
Hàm $\varphi$ là hàm lẻ, và $\varphi'(y) = (9 - 3y^2)/8 \ge 0$ trên $[-\sqrt3, \sqrt3]$. Vậy $\varphi$ tăng trên đoạn đó, và $\lvert \varphi(y) \rvert \le \varphi(\sqrt3) = 3\sqrt3/4 < \sqrt3$.
3. Tọa độ thứ nhất là $(\frac78)^k x_0 \to 0$. Các điểm bất động của $\varphi$ là các nghiệm của $y(1 - y^2) = 0$, tức là $0$ và $\pm 1$. Cho $0 < y < 1$. Khi đó $\varphi(y) - y = y(1 - y^2)/8 > 0$ và $\varphi(y) < \varphi(1) = 1$, nên dãy $y_k$ tăng và luôn nhỏ hơn $1$. Giới hạn của nó là một điểm bất động trong $(0, 1]$, nên nó bằng $1$. Với $1 < y_0 \le \sqrt3$, cùng lập luận đó chỉ ra rằng $y_k$ giảm về $1$. Trường hợp $y_0$ âm suy ra nhờ tính đối xứng, và $y_0 = 0$ cho $y_k = 0$ với mọi $k$.
:::

Dải này là quan trọng. Từ $y_0 = 3$, bước quá dài so với độ cong địa phương: $\varphi(3) = 0$, và từ đó các điểm lặp hội tụ tới điểm yên ngựa.

## Đa tạp ổn định

Tập các điểm xuất phát mà từ đó các điểm lặp hội tụ tới điểm yên ngựa là đường thẳng $y = 0$. Đó là đa tạp ổn định của điểm bất động $0$ của ánh xạ $g(x, y) = (\frac78 x, \varphi(y))$. Đạo hàm $Dg(0) = \operatorname{diag}(\frac78, \frac98)$ có một trị riêng nhỏ hơn $1$ và một trị riêng lớn hơn, nên $0$ là một điểm bất động hyperbolic của $g$. Với các dòng, một tập như vậy là một đa tạp tiếp xúc với các hướng ổn định (@thm:lzn-stable-manifold). N4 phát biểu định lý này và chứng minh trường hợp điểm yên ngựa trong mặt phẳng, còn N10 chứng minh nó trong trường hợp tổng quát (@thm:stm-stable-manifold-flows). @fig:ncvx-stable-manifold cho thấy các đường đi gần điểm yên ngựa.

::: figure fig:ncvx-stable-manifold {fig=c4-ncvx-stable-manifold width=0.8}
Phương pháp hạ gradient với bước $\frac18$ gần điểm yên ngựa của $f(x, y) = \frac12 x^2 - \frac12 y^2 + \frac14 y^4$, từ $x_0 = \pm 1.2$ với $y_0 \in \{0, \pm 0.002, \pm 0.02, \pm 0.1, \pm 0.35\}$. Mỗi bước nhân $x$ với $\frac78$ và, gần điểm yên ngựa, nhân $y$ với khoảng $\frac98$. Các đường đi với $y_0 = 0$ nằm trên đường thẳng $y = 0$, đa tạp ổn định, và hội tụ tới điểm yên ngựa. Các đường đi khác đến gần điểm yên ngựa rồi rời khỏi nó dọc theo trục $y$ về phía $(0, \pm 1)$, $\lvert y_0 \rvert$ càng nhỏ thì rời càng muộn.
:::

Đường thẳng $y = 0$ có diện tích bằng không, nên một điểm xuất phát được chọn ngẫu nhiên tránh được nó với xác suất $1$. Phép kiểm thử `TestRandomStarts` lấy $1000$ điểm xuất phát phân bố đều trên $[-1, 1]^2$, với hạt giống $12$, và hàm `Run` chạy phương pháp hạ gradient với bước $\frac18$ từ mỗi điểm cho đến khi $\lVert \nabla f \rVert \le 10^{-10}$. Tất cả đều kết thúc tại điểm cực tiểu nằm cùng phía với $y_0$ của chúng: $504$ tại $(0, 1)$ và $496$ tại $(0, -1)$. Trung bình các điểm lặp dành $3.60$ bước trong khoảng cách $\frac12$ quanh điểm yên ngựa, và nhiều nhất là $56$. Lần chạy dài nhất mất $173$ bước.

## Thoát chậm

Một điểm xuất phát gần đa tạp ổn định vẫn thoát ra, nhưng muộn. Gần điểm yên ngựa, $y$ tăng khoảng $\frac98$ lần mỗi bước, nên từ $y_0 = \delta$ các điểm lặp cần khoảng $\log(1/(2\delta))/\log(9/8)$ bước để đạt $\lvert y \rvert = \frac12$. Từ $(1, \delta)$, số điểm lặp nằm trong khoảng cách $\frac12$ quanh điểm yên ngựa là $9, 29, 48, \dots, 224$ với $\delta = 10^{-1}, 10^{-2}, \dots, 10^{-12}$ (`TestSlowEscape`). Mỗi lần $\delta$ nhỏ đi $10$ lần tốn thêm khoảng $19.5$ bước, như @fig:ncvx-slow-escape cho thấy.

::: figure fig:ncvx-slow-escape {fig=c4-ncvx-slow-escape width=0.8}
Số điểm lặp của phương pháp hạ gradient với bước $\frac18$ nằm trong khoảng cách $\frac12$ quanh điểm yên ngựa của @eq:ncvx-saddle, từ $(1, \delta)$, theo $\delta = 10^{-1}, \dots, 10^{-12}$ trên trục lôgarit. Các chấm là các số đếm $9, 29, 48, \dots, 224$. Đường thẳng là $\log(1/(2\delta))/\log(\frac98)$, với hệ số góc $19.55$ cho mỗi lần $\delta$ thay đổi $10$ lần. Thời gian ở gần một điểm yên ngựa tăng như $\log(1/\delta)$.
:::

Hằng số là $1/\log(1 + t \lvert \lambda_{\min} \rvert)$, lớn khi độ cong âm yếu, và một đường đi có thể đi qua nhiều điểm yên ngựa liên tiếp.

::: check chk:ncvx-saddles
Cho $f(x, y) = x^2 + y^3$ trên dải $\lvert y \rvert \le \frac16$. Chứng minh rằng $0$ là một điểm dừng bậc hai nhưng không phải điểm cực tiểu địa phương. Chạy phương pháp hạ gradient với bước $t = \frac14$ từ $(1, y_0)$ với $0 < y_0 \le \frac16$. Các điểm lặp đi về đâu? Tập các điểm xuất phát hội tụ tới $0$ có diện tích bằng không hay không? Giả thiết nào của @def:ncvx-strict-saddle không thỏa mãn?
:::
