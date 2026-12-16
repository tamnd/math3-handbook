---
title: Các bài toán phi tuyến
source: content/N4-ordinary-differential-equations/07-boundary-value/06-bvp-nonlinear.md
source_hash: "38f13336"
translator: agent
reviewed_by: ""
---

Với một phương trình phi tuyến, định lý luân phiên không có bản tương tự, và @fig:bvp-opening đã cho thấy một bài toán có hai nghiệm. Hàm Green vẫn biến bài toán thành một phương trình điểm bất động. Trên một khoảng ngắn, ánh xạ điểm bất động là một ánh xạ co, và nghiệm là duy nhất.

## Phương trình tích phân

Xét
$$ y'' = f(t, y) , \qquad y(a) = \alpha , \qquad y(b) = \beta , $$ {#eq:bvp-nonlinear}
với $f$ liên tục trên $[a, b] \times \mathbb{R}$. Cho $\ell(t) = \alpha + \frac{t - a}{b - a} (\beta - \alpha)$ là đường thẳng qua hai điểm đầu mút, và cho $G_0$ là hàm Green của $-y''$ trên $[a, b]$ từ @ex:bvp-green-tent. Với một hàm liên tục $y$, định nghĩa
$$ (T y)(t) = \ell(t) - \int_a^b G_0(t, s) \, f\big( s, y(s) \big) \, ds . $$ {#eq:bvp-fixed-point}

Bài toán @eq:bvp-nonlinear tương đương với $T y = y$ với $y \in C[a, b]$. Nếu $y$ là một nghiệm, thì $y - \ell$ là nghiệm của $-(y - \ell)'' = -f(t, y)$ với các giá trị đầu mút bằng không, và @thm:bvp-green với vế phải liên tục $-f(t, y(t))$ cho $y - \ell = -\int G_0 f(s, y(s)) \, ds$. Ngược lại, nếu $y = T y$ với $y$ liên tục, thì $g(s) = f(s, y(s))$ liên tục, và @thm:bvp-green chỉ ra rằng $T y$ thuộc lớp $C^2$ với $(T y)'' = f(t, y)$ và các giá trị đầu mút $\alpha$ và $\beta$. Đây là một phương trình tích phân loại Hammerstein, phi tuyến theo $y$, với nhân $G_0$.

::: theorem thm:bvp-nonlinear (Nghiệm duy nhất trên các khoảng ngắn)
Cho $f$ liên tục trên $[a, b] \times \mathbb{R}$ và Lipschitz theo $y$ với hằng số $L$:
$$ |f(t, y) - f(t, z)| \le L |y - z| \qquad \text{với mọi } t, y, z . $$
Nếu
$$ \kappa = \frac{L (b - a)^2}{8} < 1 , $$ {#eq:bvp-contraction-condition}
thì với mọi $\alpha$, $\beta$, bài toán @eq:bvp-nonlinear có đúng một nghiệm $y$. Với mỗi $y_0 \in C[a, b]$, các phép lặp $y_{k+1} = T y_k$ hội tụ đều tới $y$, với
$$ \lVert y_k - y \rVert_\infty \le \frac{\kappa^k}{1 - \kappa} \lVert y_1 - y_0 \rVert_\infty . $$
:::

::: proof
Không gian $C[a, b]$ với chuẩn $\lVert y \rVert_\infty = \max |y|$ là đầy đủ, và $T$ ánh xạ nó vào chính nó. Với $y, z \in C[a, b]$ và mỗi $t$, vì $G_0 \ge 0$,
$$ |T y(t) - T z(t)| \le \int_a^b G_0(t, s) \, L \, |y(s) - z(s)| \, ds \le L \lVert y - z \rVert_\infty \int_a^b G_0(t, s) \, ds . $$
Theo @ex:bvp-green-tent, tích phân cuối bằng $\frac12 (t - a)(b - t)$, có giá trị lớn nhất $\frac18 (b - a)^2$ tại điểm giữa. Vậy $\lVert T y - T z \rVert_\infty \le \kappa \lVert y - z \rVert_\infty$, và $T$ là một [[metric-contraction|ánh xạ co]] với hằng số $\kappa < 1$. Theo @thm:cmap-banach, định lý điểm bất động Banach, $T$ có đúng một điểm bất động, các phép lặp hội tụ tới nó, và cận sai số đúng. Theo sự tương đương ở trên, các điểm bất động của $T$ là các nghiệm của @eq:bvp-nonlinear.
:::

Định lý có cùng cấu trúc với định lý Picard và Lindelöf, @thm:exu-picard-lindelof: một điều kiện Lipschitz, một toán tử tích phân và một ánh xạ co. Ở đó toán tử tích phân là một toán tử Volterra, và một khoảng ngắn hoặc một chuẩn có trọng làm cho nó thành ánh xạ co với mọi $L$. Ở đây toán tử có nhân $G_0$ trên toàn bộ khoảng, và không thể bỏ điều kiện trên $L (b - a)^2$.

## Con lắc với hai đầu cố định

Một con lắc có góc $\theta(t)$ tính từ vị trí thấp nhất, và trong các đơn vị thích hợp $\theta'' = -\sin \theta$. Thay vì góc và vận tốc ban đầu, ta cố định góc tại hai thời điểm: $\theta(0) = 0$ và $\theta(b) = 1$. Hàm $f = -\sin\theta$ có hằng số Lipschitz $L = 1$.

::: example ex:bvp-pendulum (Một nghiệm và ba nghiệm)
Với $b = 2$, hằng số trong @eq:bvp-contraction-condition là $\kappa = \frac{4}{8} = \frac12$, và @thm:bvp-nonlinear cho đúng một nghiệm. Phương pháp bắn, như trong @sec:bvp-numerics, tìm được vận tốc ban đầu của nó $\theta'(0) = 0.996148$. Với $b = 6$, hằng số là $\kappa = 4.5$, và định lý không nói gì. Quét qua các vận tốc ban đầu tìm được ba nghiệm, với $\theta'(0) = 1.975844$, $-1.188247$ và $-1.925728$. Nghiệm thứ nhất đung đưa ra tới $\theta = 2.830$ rồi quay về $1$. Nghiệm thứ hai đung đưa tới $-1.272$, rồi tới $1.272$, và kết thúc tại $1$. Nghiệm thứ ba đung đưa tới $-2.595$ rồi quay lại. @fig:bvp-pendulum cho thấy các nghiệm với cả hai giá trị của $b$.
:::

::: figure fig:bvp-pendulum {fig=n4-bvp-pendulum width=1.0}
Con lắc $\theta'' = -\sin\theta$ với $\theta(0) = 0$ và $\theta(b) = 1$. (a) Với $b = 2$ có đúng một nghiệm, như @thm:bvp-nonlinear dự đoán. (b) Với $b = 6$ có ba nghiệm, với các vận tốc ban đầu $\theta'(0) = 1.976$ (nét liền), $-1.188$ (nét đứt) và $-1.926$ (nét chấm).
:::

Điều kiện $b < \sqrt{8} \approx 2.83$ là đủ, không cần. Với các giá trị đầu mút bằng không, $\theta(0) = \theta(b) = 0$, con lắc có nghiệm $\theta = 0$, và một nghiệm thứ hai tồn tại khi nửa chu kỳ của một dao động vừa trong $[0, b]$. Chu kỳ của một dao động nhỏ là $2\pi$, và nó tăng theo biên độ của dao động, nên các nghiệm khác không với giá trị đầu mút bằng không tồn tại khi và chỉ khi $b > \pi$. Với $\sqrt 8 \le b \le \pi$, định lý không quyết định được.

## Vế phải đơn điệu và bài toán Bratu

Một con đường thứ hai tới tính duy nhất dùng dấu của $\partial f / \partial y$ thay cho độ lớn của nó. Nếu $f(t, y)$ không giảm theo $y$, thì hai nghiệm $y$, $z$ của @eq:bvp-nonlinear có hiệu $e = y - z$ với $e(a) = e(b) = 0$ và $e'' = f(t, y) - f(t, z)$, đại lượng này cùng dấu với $e$. Nơi $e > 0$ hàm $e$ lồi, nên nó không thể có một cực đại dương, và tương tự nó không thể có một cực tiểu âm. Vậy $e = 0$, trên mọi khoảng và với mọi hằng số Lipschitz (@exr:bvp-monotone). Phương trình $y'' = \frac32 y^2$ của @fig:bvp-opening có $\partial f / \partial y = 3y$, đại lượng này âm nơi $y < 0$. Nghiệm thứ hai ở đó đi qua miền này, còn nghiệm thứ nhất thì không.

Năm 1914 Bratu đã nghiên cứu bài toán
$$ u'' + \lambda e^u = 0 , \qquad u(0) = u(1) = 0 , $$ {#eq:bvp-bratu}
với một tham số $\lambda > 0$ [@bratu1914]. Ở đây $f = -\lambda e^u$ giảm theo $u$, và nó không có hằng số Lipschitz toàn cục, nên không lập luận nào trong hai lập luận trên áp dụng được. Bài toán có các nghiệm tường minh
$$ u(t) = -2 \ln \frac{\cosh\big( (t - \frac12) \frac{\theta}{2} \big)}{\cosh \frac{\theta}{4}} , \qquad \theta = \sqrt{2\lambda} \, \cosh \frac{\theta}{4} , $$ {#eq:bvp-bratu-solution}
một nghiệm với mỗi nghiệm $\theta > 0$ của phương trình thứ hai. Đường thẳng $\theta / \sqrt{2\lambda}$ và đường cong $\cosh(\theta / 4)$ cắt nhau hai lần với $\lambda$ nhỏ, tiếp xúc nhau tại một giá trị tới hạn $\lambda_c$, và không gặp nhau với $\lambda > \lambda_c$. Vậy có hai nghiệm với $\lambda < \lambda_c$, một nghiệm với $\lambda = \lambda_c$ và không có nghiệm nào với $\lambda > \lambda_c$.

| $\lambda$ | $\theta$ | $u(\frac12)$ | $\theta$ thứ hai | $u(\frac12)$ thứ hai |
| --- | --- | --- | --- | --- |
| $1$ | $1.51716$ | $0.14054$ | $10.93870$ | $4.09147$ |
| $2$ | $2.35755$ | $0.32895$ | $8.50720$ | $2.89553$ |
| $3$ | $3.37351$ | $0.64015$ | $6.57657$ | $1.97527$ |

Giá trị tới hạn là $\lambda_c = 3.513831$, với $\theta_c = 4.798715$. Bratu viết nó là $\lambda_c = 1.8745^2$ với khoảng $[0, 1]$ (@exr:bvp-bratu-paper). Các nghiệm phía trên lớn và không ổn định như những trạng thái của hệ vật lý, một mô hình cháy trong đó $u$ là nhiệt độ và $e^u$ là tốc độ của một phản ứng.

::: check chk:bvp-nonlinear
1. Chứng minh rằng $y'' = \frac12 \sin y + t$ trên $[0, 1]$ có đúng một nghiệm với mọi giá trị đầu mút, và tìm $\kappa$.
2. Với những $b$ nào thì @thm:bvp-nonlinear áp dụng được cho $y'' = 2 \arctan y$ trên $[0, b]$? Lập luận đơn điệu có cho nhiều hơn không?
3. Với $y'' = y^2$ trên $[0, 1]$ với $y(0) = y(1) = 0$, tính $T y_0$ với $y_0 = 1$.
:::
