---
title: Phản hồi
source: content/C24-control-theory/01-feedback/05-fbck-feedback.md
source_hash: "858fa356"
translator: agent
reviewed_by: ""
---

Một bể chứa nước ở một mực mà ta muốn giữ tại một giá trị đặt. Gọi $x$ là mực nước trừ đi giá trị đặt. Ta chọn lưu lượng vào $u$, và một chỗ rò lấy đi $r$ mỗi giây, nên $x' = u - r$. Nếu ta biết $r$, thì kế hoạch vòng hở $u = r$ sẽ giữ $x = 0$. Ta không biết $r$, và $r$ thay đổi từ ngày này sang ngày khác. Một quy tắc nhìn vào $x$ thì không cần giá trị nào của $r$. Ở đây ta gặp hai quy tắc như vậy, và chỉ quy tắc thứ hai đưa $x$ trở về $0$.

## Vòng hở và vòng kín

::: definition def:fbck-feedback (Vòng hở và vòng kín) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $x' = f(x, u)$ là một hệ điều khiển. Một **điều khiển vòng hở** là một điều khiển chấp nhận được $u(t)$ được cố định từ trước như một hàm của thời gian. Một **phản hồi trạng thái** là một ánh xạ liên tục $k : X \to U$ sao cho $F(x) = f(x, k(x))$ thuộc lớp $C^1$ trên $X$. **Hệ vòng kín** của $k$ là $x' = F(x)$.
:::

Hệ vòng kín là một hệ điều khiển có một giá trị điều khiển duy nhất, nên @thm:fbck-caratheodory cho đúng một nghiệm cực đại từ mỗi điểm xuất phát. Dọc theo nghiệm đó, điều khiển là $u(t) = k(x(t))$. Các chương sau cũng dùng các luật điều khiển kém trơn hơn, chỉ liên tục hoặc Lipschitz địa phương, và các chương đó nói rõ nghiệm của vòng kín khi ấy là gì. Một bộ điều khiển cũng có thể mang một trạng thái $z$ của riêng nó, với $z' = g(x, z)$ và $u = k(x, z)$. Khi đó vòng kín là một hệ cho cặp $(x, z)$. @fig:fbck-loop vẽ vòng này: bộ điều khiển đọc trạng thái và đặt điều khiển, còn đối tượng điều khiển chịu tác động của điều khiển và của nhiễu tác động.

## Luật điều khiển tỉ lệ và luật điều khiển tích phân

::: proposition prop:fbck-integral (Điều khiển tỉ lệ và điều khiển tích phân) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $x' = a x + b u + d$ với các số thực $a$, $b \ne 0$, $\kappa$ và $\kappa_I$, và một hằng số $d$ chưa biết.

1. Dưới luật điều khiển $u = -\kappa x$, nghiệm hội tụ với mọi điểm xuất phát $x^0$ và mọi $d$ khi và chỉ khi $b \kappa > a$. Khi đó giới hạn của nó là $d / (b \kappa - a)$.
2. Dưới luật điều khiển $u(t) = -\kappa x(t) - \kappa_I \int_0^t x(s) \, ds$, ta có $x(t) \to 0$ với mọi $x^0$ và mọi $d$ khi và chỉ khi $b \kappa > a$ và $b \kappa_I > 0$. Khi đó $u(t) \to -d / b$.
:::

::: proof
*Phần 1.* Đặt $p = b \kappa - a$. Vòng kín là $x' = -p x + d$. Với $p \ne 0$, nghiệm của nó là $x(t) = e^{-p t} x^0 + (1 - e^{-p t}) d / p$, và với $p = 0$ nghiệm là $x^0 + d t$. Nếu $p > 0$, thì $x(t) \to d / p$. Nếu $p < 0$, điểm xuất phát $x^0 = 1$ với $d = 0$ cho $e^{|p| t} \to \infty$, và nếu $p = 0$, cặp $x^0 = 0$, $d = 1$ cho $t \to \infty$.

*Phần 2.* Đặt $z(t) = \int_0^t x$ và $q = b \kappa_I$. Vòng kín là hệ tuyến tính $x' = -p x - q z + d$, $z' = x$, với $z(0) = 0$. Theo @prop:fbck-linear, hệ này có một nghiệm trên $[0, \infty)$, và nghiệm đó thuộc lớp $C^1$. Khi đó $x' = -p x - q z + d$ cũng thuộc lớp $C^1$, và
$$ x'' + p x' + q x = 0 , \qquad x(0) = x^0 , \quad x'(0) = -p x^0 + d . $$ {#eq:fbck-second-order}
Ngược lại, cho $y$ là nghiệm của $y'' + p y' + q y = 0$. Lấy $x^0 = y(0)$ và $d = y'(0) + p y(0)$. Khi đó $x$ và $y$ là nghiệm của cùng một bài toán, và tính duy nhất trong @prop:fbck-linear, cho hệ của cặp $(y, y')$, cho $x = y$. Vậy mỗi điểm xuất phát của cặp $(y, y')$ đến từ một cặp $(x^0, d)$, và khẳng định trở thành: mọi nghiệm của $y'' + p y' + q y = 0$ dần tới $0$ khi và chỉ khi $p > 0$ và $q > 0$.

Cho $\lambda_1$ và $\lambda_2$ là các nghiệm của $s^2 + p s + q$. Theo @thm:lsys-order-n-basis, mỗi nghiệm của phương trình là một tổng các số hạng $c \, t^k e^{\lambda_j t}$. Nếu $\operatorname{Re} \lambda_1 < 0$ và $\operatorname{Re} \lambda_2 < 0$, thì mỗi số hạng dần tới $0$, và mỗi nghiệm cũng vậy. Nếu một nghiệm của đa thức có phần thực $\alpha \ge 0$, thì ta có thể viết nó là $\lambda = \alpha + i \beta$ với $\beta \ge 0$, vì các nghiệm của một đa thức thực đi thành từng cặp liên hợp. Nghiệm thực $e^{\alpha t} \cos \beta t$ của phương trình không nhỏ hơn $1$ tại các thời điểm $2 \pi k / \beta$, hoặc tại mọi thời điểm khi $\beta = 0$. Vậy nó không dần tới $0$.

Còn phải chỉ ra rằng cả hai nghiệm của đa thức nằm trong $\operatorname{Re} s < 0$ khi và chỉ khi $p > 0$ và $q > 0$. Ta có $\lambda_1 + \lambda_2 = -p$ và $\lambda_1 \lambda_2 = q$. Nếu hai nghiệm của đa thức là thực, thì $q > 0$ nói rằng chúng cùng dấu, và $p > 0$ nói rằng dấu đó là âm. Nếu chúng là $\alpha \pm i \beta$ với $\beta \ne 0$, thì luôn có $q = \alpha^2 + \beta^2 > 0$, và $-p = 2 \alpha$.

Cuối cùng, cho $x \to 0$. Hàm $x'$ cũng là một tổng các số hạng $c \, t^k e^{\lambda_j t}$, nên $x' \to 0$. Khi đó $q z = d - p x - x' \to d$, và $u = -\kappa x - \kappa_I z \to -\kappa_I d / (b \kappa_I) = -d / b$.
:::

Luật điều khiển của phần 2 là **điều khiển tích phân**. Nó tìm ra nhiễu tác động mà không cần đo nhiễu: tích phân $z$ của sai số tăng lên cho tới khi điều khiển triệt tiêu $d$. Luật điều khiển của phần 1 là điều khiển tỉ lệ. Nó để lại sai số $d / (b \kappa - a)$. Một độ lợi (gain) lớn làm sai số này nhỏ đi, nhưng không bao giờ làm nó bằng $0$ khi $d \ne 0$.

## Ví dụ

Trong bể nước, $a = 0$, $b = 1$ và $d = -r$. Cho chỗ rò là $r = 1$ và điểm xuất phát là $x^0 = 0$. Luật điều khiển $u = -2 x$ cho $x(t) = -(1 - e^{-2 t}) / 2$, và mực nước ở lại thấp hơn giá trị đặt một lượng $0.5$. Luật điều khiển với $\kappa = \kappa_I = 2$ cho $x'' + 2 x' + 2 x = 0$ với $x(0) = 0$ và $x'(0) = d = -1$. Các nghiệm của đa thức đặc trưng là $-1 \pm i$, nên $x(t) = -e^{-t} \sin t$. Điều khiển dần tới $-d / b = 1$, tức là lượng rò. @fig:fbck-integral vẽ hai sai số.

::: figure fig:fbck-integral {fig=c24-fbck-integral width=0.8}
Sai số của bể nước $x' = u - 1$ từ $x(0) = 0$. Luật điều khiển tỉ lệ $u = -2 x$ để lại sai số $-0.5$. Luật điều khiển tích phân với $\kappa = \kappa_I = 2$ cho $-e^{-t} \sin t$, dần tới $0$.
:::

Giả thiết $d$ là hằng là cần thiết. Cho $d(t) = d_0 + c t$, một nhiễu tác động trôi dần. Cùng chứng minh đó cho $x'' + p x' + q x = c$, và hằng số $c / q$ là một nghiệm của phương trình này. Với $p > 0$ và $q > 0$, mỗi nghiệm bằng $c / q$ cộng một nghiệm của $y'' + p y' + q y = 0$, nên $x(t) \to c / q$, khác $0$ khi $c \ne 0$. Với bể nước có chỗ rò $r(t) = 1 + 0.1 t$ và $\kappa_I = 2$, sai số dần tới $-0.05$.

::: check chk:fbck-feedback
1. Với $x' = x + u + d$ dưới $u = -3 x$, tìm giới hạn của $x$.
2. Với $\kappa_I$ nào thì $x' = -x + u + d$ dưới $u = -\kappa_I \int_0^t x$ cho $x \to 0$?
3. Vì sao phần 2 cần $b \kappa_I > 0$ ngay cả khi $b \kappa > a$?
:::
