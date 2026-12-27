---
title: Sự tồn tại và tính duy nhất
source: content/N1-calculus/17-differential-equations/06-ode-picard.md
source_hash: "96ffaf16"
translator: agent
reviewed_by: ""
---

Các công thức của những mục trước giải các phương trình đặc biệt. Phần lớn các phương trình, chẳng hạn $y' = x^2 + y^2$, không có nghiệm biểu diễn được qua các hàm sơ cấp. Khi đó có hai câu hỏi cần đặt ra trước tiên. Bài toán giá trị ban đầu có nghiệm không? Nó có chỉ một nghiệm không? Câu trả lời cho câu hỏi thứ hai không phải lúc nào cũng là có.

::: example ex:ode-non-unique (Nhiều nghiệm từ một điểm)
Xét $y' = 3y^{2/3}$, $y(0) = 0$, trong đó $y^{2/3} = (y^2)^{1/3} \ge 0$. Hàm $y = 0$ là một nghiệm, và $y = x^3$ cũng vậy, vì $(x^3)' = 3x^2 = 3(x^3)^{2/3}$. Với mỗi $c \ge 0$ hàm
$$ y_c(x) = \begin{cases} 0, & x \le c , \\ (x - c)^3, & x > c \end{cases} $$
cũng là một nghiệm: cả hai mảnh đều là nghiệm của phương trình, và tại $x = c$ cả hai có giá trị 0 và đạo hàm 0. Vậy bài toán có vô số nghiệm (@fig:ode-non-uniqueness). Một quả bóng nằm yên trên đỉnh của đường cong này có thể bắt đầu lăn vào bất kỳ thời điểm nào.
:::

::: figure fig:ode-non-uniqueness {fig=n1-non-uniqueness width=0.8}
Các nghiệm của $y' = 3y^{2/3}$ với $y(0) = 0$: hàm không và các hàm $y_c$ với $c = 0, \tfrac12, 1, \tfrac32$, nằm ở 0 cho tới $c$ rồi đi theo $(x - c)^3$. Với $x < 0$ đường cong $x^3$ cũng được vẽ. Qua mỗi điểm $(p, 0)$ với $p > 0$ có vô hạn nghiệm đi qua: hàm không, nằm lại trên trục, và mỗi hàm $y_c$ với $c \ge p$, rời khỏi trục tại $c$.
:::

Vế phải $3y^{2/3}$ liên tục, nhưng gần $y = 0$ nó tăng quá nhanh khi xem như một hàm của $y$: $3y^{2/3}/y = 3y^{-1/3} \to \infty$ khi $y \to 0^+$. Điều kiện sau loại trừ điều này.

::: definition def:lipschitz (Điều kiện Lipschitz)
Cho $D \subseteq \mathbb{R}^2$. Một hàm $f : D \to \mathbb{R}$ thỏa mãn một **điều kiện Lipschitz** theo $y$ trên $D$ với hằng số $L \ge 0$ nếu
$$ |f(x, y) - f(x, z)| \le L\, |y - z| \quad\text{với mọi } (x, y), (x, z) \in D . $$
:::

::: lean def:lipschitz
:::

Nếu với mỗi $x$ cố định, hàm $y \mapsto f(x, y)$ khả vi với đạo hàm có độ lớn không quá $L$ thì điều kiện này đúng theo @prop:mvt-lipschitz. Vậy $f(x, y) = y - x$ thỏa mãn nó với $L = 1$ trên $\mathbb{R}^2$, và $f(x, y) = y^2$ thỏa mãn nó với $L = 2b$ trên dải $|y| \le b$, vì $|y^2 - z^2| = |y + z|\,|y - z|$. Hàm $3y^{2/3}$ không thỏa mãn nó trên bất kỳ hình chữ nhật nào chứa một điểm với $y = 0$.

Ta gọi $f : D \to \mathbb{R}$ là liên tục nếu $f(x_n, y_n) \to f(x, y)$ mỗi khi $(x, y) \in D$, mọi $(x_n, y_n) \in D$, $x_n \to x$ và $y_n \to y$. Khi đó với một hàm liên tục $y$ trên một khoảng, có đồ thị nằm trong $D$, hàm $t \mapsto f(t, y(t))$ liên tục, theo @thm:sequential-criterion.

## Phương trình tích phân

Bước đầu tiên của chứng minh biến phương trình vi phân thành một phương trình có tích phân, dễ xử lý hơn khi qua giới hạn.

::: lemma lem:ode-integral-equation (Dạng tích phân)
Cho $f : D \to \mathbb{R}$ liên tục, cho $I$ là một khoảng với $x_0 \in I$, và cho $y : I \to \mathbb{R}$ liên tục với $(x, y(x)) \in D$ với $x \in I$. Khi đó $y$ là nghiệm của bài toán giá trị ban đầu @eq:ode-ivp trên $I$ khi và chỉ khi
$$ y(x) = y_0 + \int_{x_0}^x f(t, y(t))\,dt \quad\text{với mọi } x \in I . $$ {#eq:ode-integral-equation}
:::

::: proof
Hàm dưới dấu tích phân $t \mapsto f(t, y(t))$ liên tục. Nếu $y$ là một nghiệm thì $y'$ là hàm liên tục này, và @thm:ftc-second cho $y(x) - y(x_0) = \int_{x_0}^x y'$, chính là @eq:ode-integral-equation. Nếu @eq:ode-integral-equation đúng thì $y(x_0) = y_0$, và theo @thm:ftc-first $y$ khả vi với $y'(x) = f(x, y(x))$.
:::

::: lean lem:ode-integral-equation
:::

## Phép lặp Picard

Phương trình @eq:ode-integral-equation nói rằng $y$ là một điểm bất động của ánh xạ biến một hàm $u$ thành $y_0 + \int_{x_0}^x f(t, u(t))\,dt$. Chương 6 đã tìm điểm bất động của một ánh xạ liên tục từ một khoảng vào chính nó (@prop:fixed-point-interval). Ở đây ta tìm một điểm bất động trong số các hàm, và ta thử phương pháp đơn giản nhất: áp dụng ánh xạ hết lần này đến lần khác. Bắt đầu với hàm hằng $y_0$ và đặt
$$ \varphi_0(x) = y_0, \qquad \varphi_{n+1}(x) = y_0 + \int_{x_0}^x f\big(t, \varphi_n(t)\big)\,dt . $$ {#eq:ode-picard}
Đây là **phép lặp Picard**, và các hàm $\varphi_n$ là các xấp xỉ Picard.

::: example ex:ode-picard-exp (Phép lặp Picard cho y' = y)
Với $y' = y$, $y(0) = 1$, ta được $\varphi_0 = 1$, $\varphi_1(x) = 1 + \int_0^x 1\,dt = 1 + x$, $\varphi_2(x) = 1 + \int_0^x (1 + t)\,dt = 1 + x + x^2/2$, và theo quy nạp
$$ \varphi_n(x) = 1 + x + \frac{x^2}{2!} + \cdots + \frac{x^n}{n!} . $$
Các xấp xỉ là các tổng riêng của chuỗi của $\exp$, và chúng hội tụ về $e^x$, đều trên mỗi khoảng bị chặn (@fig:ode-picard-iterates).
:::

::: figure fig:ode-picard-iterates {fig=n1-picard-iterates width=0.8}
Các xấp xỉ Picard $\varphi_0, \dots, \varphi_4$ cho $y' = y$, $y(0) = 1$ trên $[-2, 2]$, và nghiệm $e^x$ (vẽ bằng màu). Mỗi xấp xỉ thêm một số hạng của chuỗi. Trên $[-1, 1]$ sai số của $\varphi_4$ không quá $e/5! = 0.023$.
:::

::: theorem thm:picard-lindelof (Picard và Lindelöf)
Cho $a, b > 0$ và $R = [x_0 - a, x_0 + a] \times [y_0 - b, y_0 + b]$. Cho $f : R \to \mathbb{R}$ liên tục, với $|f| \le M$ trên $R$ với một số $M > 0$, và cho $f$ thỏa mãn một điều kiện Lipschitz theo $y$ trên $R$ với hằng số $L$. Đặt $h = \min(a, b/M)$ và $J = [x_0 - h, x_0 + h]$. Khi đó bài toán $y' = f(x, y)$, $y(x_0) = y_0$ có đúng một nghiệm trên $J$, và các xấp xỉ Picard hội tụ đều về nó trên $J$.
:::

::: proof
*Bước 1: các xấp xỉ nằm trong $R$.* Ta chứng minh bằng quy nạp rằng mỗi $\varphi_n$ liên tục trên $J$ với $|\varphi_n(x) - y_0| \le b$. Với $\varphi_0$ điều này hiển nhiên. Nếu nó đúng với $\varphi_n$ thì $t \mapsto f(t, \varphi_n(t))$ liên tục trên $J$ với độ lớn không quá $M$. Vậy $\varphi_{n+1}$ xác định và liên tục theo @thm:ftc-first, và $|\varphi_{n+1}(x) - y_0| \le M|x - x_0| \le Mh \le b$.

*Bước 2: các hiệu co lại nhanh.* Ta chứng minh bằng quy nạp rằng với $x \in J$,
$$ |\varphi_{n+1}(x) - \varphi_n(x)| \le \frac{M L^n |x - x_0|^{n+1}}{(n + 1)!} . $$ {#eq:ode-picard-step}
Với $n = 0$ đây là cận của Bước 1. Giả sử nó đúng với $n$, và cho $x \ge x_0$; trường hợp $x < x_0$ tương tự. Theo điều kiện Lipschitz,
$$ |\varphi_{n+2}(x) - \varphi_{n+1}(x)| \le \int_{x_0}^x \big| f(t, \varphi_{n+1}(t)) - f(t, \varphi_n(t)) \big|\,dt \le L \int_{x_0}^x \frac{M L^n (t - x_0)^{n+1}}{(n + 1)!}\,dt , $$
và tích phân cuối bằng $M L^{n+1} (x - x_0)^{n+2}/(n + 2)!$.

*Bước 3: các xấp xỉ hội tụ.* Viết $\varphi_n = y_0 + \sum_{k=0}^{n-1} (\varphi_{k+1} - \varphi_k)$. Theo @eq:ode-picard-step số hạng thứ $k$ có độ lớn không quá $M_k = M L^k h^{k+1}/(k + 1)!$ trên $J$, và $\sum M_k$ hội tụ, khi so sánh với chuỗi của $\exp(Lh)$. Theo @thm:weierstrass-m-test, $\varphi_n$ hội tụ đều trên $J$ về một hàm $y$, hàm này liên tục theo @thm:uniform-limit-continuous và thỏa mãn $|y - y_0| \le b$.

*Bước 4: giới hạn là nghiệm của phương trình.* Với $t \in J$, $|f(t, \varphi_n(t)) - f(t, y(t))| \le L |\varphi_n(t) - y(t)|$, nên $f(t, \varphi_n(t)) \to f(t, y(t))$ đều trên $J$. Theo @thm:uniform-limit-integral các tích phân trong @eq:ode-picard hội tụ, và khi qua giới hạn $n \to \infty$ ta được @eq:ode-integral-equation. Theo @lem:ode-integral-equation, $y$ là một nghiệm trên $J$.

*Bước 5: không có nghiệm nào khác.* Cho $z$ là một nghiệm trên $J$; theo @def:ode-first-order đồ thị của nó nằm trong $R$. Đặt $u = |y - z|$. Theo @eq:ode-integral-equation cho $y$ và $z$ và điều kiện Lipschitz, $u(x) \le L \int_{x_0}^x u(t)\,dt$ với $x \ge x_0$ trong $J$. Bất đẳng thức Grönwall dưới đây, với $C = 0$, cho $u = 0$ ở đó. Trường hợp $x < x_0$ suy ra theo cùng cách sau phép đổi biến $x \mapsto 2x_0 - x$.
:::

::: lean thm:picard-lindelof
:::

::: theorem thm:gronwall (Bất đẳng thức Grönwall)
Cho $u$ liên tục và $u \ge 0$ trên $[x_0, x_1]$, và cho $C, L \ge 0$ với
$$ u(x) \le C + L \int_{x_0}^x u(t)\,dt \quad\text{với mọi } x \in [x_0, x_1] . $$
Khi đó $u(x) \le Ce^{L(x - x_0)}$ với mọi $x \in [x_0, x_1]$.
:::

::: proof
Đặt $U(x) = C + L \int_{x_0}^x u(t)\,dt$. Theo @thm:ftc-first, $U' = Lu \le LU$. Vậy
$$ \big( e^{-L(x - x_0)} U(x) \big)' = e^{-L(x - x_0)} \big( U'(x) - L U(x) \big) \le 0 , $$
và hàm $e^{-L(x - x_0)} U(x)$ giảm theo @prop:derivative-sign-monotone. Tại $x_0$ giá trị của nó là $C$. Vậy $u(x) \le U(x) \le Ce^{L(x - x_0)}$.
:::

::: lean thm:gronwall
:::

Với $C > 0$, cùng lập luận đó cho thấy nghiệm phụ thuộc liên tục vào giá trị ban đầu: hai nghiệm với $y(x_0) = y_0$ và $z(x_0) = z_0$ thỏa mãn $|y(x) - z(x)| \le |y_0 - z_0|\, e^{L|x - x_0|}$ (@exr:ode-continuous-dependence). Thừa số $e^{L|x - x_0|}$ là sự lớn dần mà @fig:ode-direction-field đã cho thấy.

Khoảng $J$ của định lý có thể ngắn hơn nhiều so với khoảng trên đó nghiệm tồn tại. Với $y' = y^2$, $y(0) = 1$, hình chữ nhật với $a = b = 1$ cho $M = 4$, $L = 4$ và $h = \tfrac14$, trong khi nghiệm $1/(1 - x)$ của @ex:ode-separable-blowup tồn tại trên $(-\infty, 1)$. Có thể áp dụng định lý lần nữa tại các đầu mút của $J$ để kéo dài nghiệm từng bước một; một tập sách sau về phương trình vi phân sẽ làm điều này. Với các phương trình tuyến tính, @thm:linear-first-order đã cho nghiệm trên toàn bộ khoảng. Không có điều kiện Lipschitz, một vế phải liên tục vẫn cho ít nhất một nghiệm gần $x_0$. Đây là định lý Peano (@exr:ode-peano), và @ex:ode-non-unique cho thấy khi đó tính duy nhất có thể không còn đúng.

::: check chk:ode-picard
1. Tính các xấp xỉ Picard $\varphi_1, \varphi_2, \varphi_3$ cho $y' = 2xy$, $y(0) = 1$. Chúng tiến gần tới hàm nào?
2. Hàm $f(x, y) = |y|$ có thỏa mãn một điều kiện Lipschitz theo $y$ trên $\mathbb{R}^2$ không? Còn $\sqrt{|y|}$ thì sao?
3. Với $y' = 1 + y^2$, $y(0) = 0$ và $a = b = 1$, tìm $M$, $L$ và $h$. So sánh $h$ với @ex:ode-tan.
:::
