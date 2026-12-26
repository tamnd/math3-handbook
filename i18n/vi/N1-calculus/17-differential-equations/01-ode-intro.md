---
title: Phương trình vi phân và trường hướng
source: content/N1-calculus/17-differential-equations/01-ode-intro.md
source_hash: "5cf6b95c"
translator: agent
reviewed_by: ""
---

Phương trình đơn giản nhất cho một hàm chưa biết $y$ cùng với đạo hàm của nó là $y' = g(x)$ với một hàm $g$ cho trước. Các nghiệm của nó là các nguyên hàm của $g$. Các phương trình khác chứa chính $y$ ở vế phải: $y' = y$, $y' = y - x$ hoặc $y' = y^2$. Phương trình $y'' = -y$ chứa đạo hàm cấp hai. Chương này nghiên cứu các phương trình loại thứ nhất, trong đó đạo hàm là một hàm cho trước của $x$ và $y$.

::: definition def:ode-first-order (Phương trình vi phân cấp một)
Cho $D \subseteq \mathbb{R}^2$ và cho $f : D \to \mathbb{R}$. Phương trình $y' = f(x, y)$ là một **phương trình vi phân** cấp một. Một nghiệm của nó trên một khoảng $I$ có nhiều hơn một điểm là một hàm khả vi $y : I \to \mathbb{R}$ với $(x, y(x)) \in D$ và $y'(x) = f(x, y(x))$ với mọi $x \in I$.
:::

::: lean def:ode-first-order
:::

Cấp của một phương trình là cấp của đạo hàm cao nhất có trong nó, nên $y'' = -y$ có cấp 2. Trong $y' = f(x, y)$ chữ $y$ có hai vai trò: ở vế trái nó là hàm chưa biết, và ở vế phải nó là biến thứ hai của $f$. Một nghiệm $y$ biến phương trình thành một đồng nhất thức theo $x$.

Một phương trình có nhiều nghiệm, như một tích phân có nhiều nguyên hàm. Một giá trị của nghiệm chọn ra một trong số chúng.

::: definition def:solution-ivp (Bài toán giá trị ban đầu)
Cho $f : D \to \mathbb{R}$ và $(x_0, y_0) \in D$. **Bài toán giá trị ban đầu**
$$ y' = f(x, y), \qquad y(x_0) = y_0 $$ {#eq:ode-ivp}
tìm một nghiệm $y$ của $y' = f(x, y)$ trên một khoảng $I$ chứa $x_0$, với $y(x_0) = y_0$. Điều kiện $y(x_0) = y_0$ là điều kiện ban đầu.
:::

::: lean def:solution-ivp
:::

::: example ex:ode-antiderivative (Một phương trình không có y ở vế phải)
Cho $g$ liên tục trên một khoảng $I$ và $x_0 \in I$. Bài toán $y' = g(x)$, $y(x_0) = y_0$ có nghiệm $y(x) = y_0 + \int_{x_0}^x g(t)\,dt$ trên $I$, theo @thm:ftc-first. Nó không có nghiệm nào khác trên $I$: nếu $z$ là một nghiệm thứ hai thì $(y - z)' = 0$, nên $y - z$ là hằng số theo @prop:zero-derivative-constant, và hằng số đó là $y(x_0) - z(x_0) = 0$. Vậy phương trình vi phân là một dạng rộng hơn của tích phân, và lý thuyết của nó phải chứa lý thuyết tích phân.
:::

## Trường hướng

Phương trình $y' = f(x, y)$ cho, tại mỗi điểm $(x, y)$ của $D$, hệ số góc $f(x, y)$ mà một nghiệm đi qua điểm này phải có. Tại nhiều điểm, vẽ một đoạn ngắn có hệ số góc này. Hình vẽ thu được là **trường hướng** của phương trình. Một nghiệm là một đường cong tiếp xúc, tại mỗi điểm của nó, với đoạn của trường tại đó. Trong @fig:ode-direction-field phương trình là $y' = y - x$. Trên đường thẳng $y = x + c$ hệ số góc bằng $c$ ở mọi nơi, nên các đoạn dọc theo mỗi đường thẳng như vậy song song với nhau. Những đường có cùng hệ số góc như thế được gọi là đường đẳng tà, và chúng giúp vẽ nhanh một trường bằng tay.

Trường của @fig:ode-direction-field cho thấy nhiều hơn các nghiệm $x + 1 + Ce^x$ mà ta sẽ tìm ra trong @sec:ode-linear. Trên đường thẳng $y = x + 1$ hệ số góc bằng 1, chính là hệ số góc của đường thẳng, nên đường thẳng này là một nghiệm. Phía trên nó các hệ số góc dốc hơn 1, nên một nghiệm xuất phát phía trên đường thẳng sẽ rời xa nó theo hướng đi lên, và một nghiệm xuất phát phía dưới sẽ rời xa theo hướng đi xuống. Một thay đổi nhỏ của giá trị ban đầu lớn dần lên: tại $x = 3$ các nghiệm với $C = \pm 0.1$ cách đường thẳng $0.1 e^3 = 2.0$.

::: example ex:ode-tan (Một nghiệm trên một khoảng bị chặn)
Cho $y = \tan x$ trên $(-\pi/2, \pi/2)$. Theo @eq:elem-tan-derivative, $y' = 1 + \tan^2 x = 1 + y^2$, và $y(0) = 0$. Vậy $\tan$ là nghiệm của bài toán $y' = 1 + y^2$, $y(0) = 0$. Vế phải $1 + y^2$ xác định và trơn trên toàn bộ $\mathbb{R}^2$, thế nhưng nghiệm này chỉ tồn tại trên một khoảng có độ dài $\pi$: nó dần tới $\pm \infty$ tại hai đầu mút. Hệ số góc $1 + y^2$ tăng nhanh theo $y$ đến mức nghiệm đạt tới vô cùng trong thời gian hữu hạn. Do đó một định lý tồn tại chỉ có thể cho một nghiệm trên một khoảng phụ thuộc vào phương trình.
:::

::: check chk:ode-intro
1. Chứng minh rằng $y = Ce^{x^2}$ là nghiệm của $y' = 2xy$ với mọi số thực $C$, và tìm nghiệm với $y(0) = 3$.
2. Trường hướng của $y' = x^2 + y^2$ có hệ số góc bao nhiêu tại $(1, 2)$? Tại những điểm nào hệ số góc bằng 0?
3. Giải $y' = \cos x$, $y(0) = 2$.
:::
