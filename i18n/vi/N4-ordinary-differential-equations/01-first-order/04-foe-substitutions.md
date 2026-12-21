---
title: Phép đổi biến
source: content/N4-ordinary-differential-equations/01-first-order/04-foe-substitutions.md
source_hash: "7688c12f"
translator: agent
reviewed_by: ""
---

Một phép đổi ẩn hàm có thể biến một phương trình thành một phương trình mà ta giải được. Chẳng hạn với $y' = (t + y)^2$, ẩn hàm mới $v = t + y$ thỏa mãn $v' = 1 + v^2$, một phương trình tách biến, nên $v = \tan(t + C)$ và $y = \tan(t + C) - t$. Mục này đưa ra ba lớp phương trình, mỗi lớp có phép đổi biến chuẩn của nó.

## Phương trình đẳng cấp

::: definition def:foe-homogeneous (Phương trình đẳng cấp)
Một phương trình có dạng
$$ y' = F\Big( \frac{y}{t} \Big) , $$ {#eq:foe-homogeneous}
với $F$ liên tục trên một khoảng, là một **phương trình đẳng cấp** cấp một. Nó được xét trên một tập mà ở đó $t \ne 0$.
:::

::: lean def:foe-homogeneous
:::

Vế phải không đổi khi cả $t$ và $y$ đều được nhân với cùng một số $\lambda \ne 0$. Vậy trường các hệ số góc như nhau dọc theo mỗi tia từ gốc tọa độ, và một phép co giãn $(t, y) \mapsto (\lambda t, \lambda y)$ biến nghiệm thành nghiệm. Một phương trình $M + N y' = 0$ trong đó $M$ và $N$ là các đa thức thuần nhất cùng bậc $d$ thuộc loại này. Chia cho $t^d$ để thấy điều đó.

::: proposition prop:foe-homogeneous (Phép đổi biến v = y/t)
Một hàm khả vi $y$ trên một khoảng mà ở đó $t \ne 0$ là nghiệm của @eq:foe-homogeneous khi và chỉ khi $v = y/t$ là nghiệm của phương trình tách biến
$$ t \, v' = F(v) - v . $$ {#eq:foe-homogeneous-v}
:::

::: proof
Từ $y = tv$ ta được $y' = v + t v'$. Vậy $y' = F(y/t)$ đúng khi và chỉ khi $v + t v' = F(v)$.
:::

::: lean prop:foe-homogeneous
:::

::: example ex:foe-homogeneous (Một phương trình đẳng cấp)
Xét $y' = (t^2 + y^2)/(ty)$ với $t > 0$ và $y > 0$. Vế phải là $F(v) = (1 + v^2)/v = 1/v + v$, nên @eq:foe-homogeneous-v là $t v' = 1/v$. Tách biến cho $v \, dv = dt/t$, nên $\tfrac12 v^2 = \ln t + C$, và
$$ y = t \sqrt{2 \ln t + 2C} . $$
Nghiệm tồn tại với $t > e^{-C}$. Khi $t$ giảm về $e^{-C}$, nghiệm dần tới $0$ và hệ số góc của nó dần tới vô cực.
:::

Các nghiệm của $F(v) = v$ cho các nghiệm hằng $v = c$ của @eq:foe-homogeneous-v, tức là các nghiệm $y = ct$ của @eq:foe-homogeneous. Đó là các tia mà dọc theo chúng trường hướng theo chính tia đó.

## Phương trình Bernoulli

::: definition def:foe-bernoulli (Phương trình Bernoulli)
Cho $n$ là một số thực với $n \ne 0$ và $n \ne 1$, và cho $p$ và $q$ liên tục trên một khoảng. Phương trình
$$ y' + p(t) \, y = q(t) \, y^n $$ {#eq:foe-bernoulli}
là một **phương trình Bernoulli**.
:::

::: lean def:foe-bernoulli
:::

Với $n = 0$ hoặc $n = 1$, phương trình là tuyến tính. Với các $n$ khác thì không, nhưng lũy thừa $y^{1 - n}$ thỏa mãn một phương trình tuyến tính.

::: proposition prop:foe-bernoulli (Phép đổi biến w = y^{1-n})
Cho $y$ là một hàm khả vi dương trên một khoảng $J$, và cho $w = y^{1 - n}$. Khi đó $y$ là nghiệm của @eq:foe-bernoulli trên $J$ khi và chỉ khi $w$ là nghiệm của phương trình tuyến tính
$$ w' + (1 - n) \, p(t) \, w = (1 - n) \, q(t) . $$ {#eq:foe-bernoulli-linear}
:::

::: proof
Quy tắc dây chuyền cho $w' = (1 - n) y^{-n} y'$. Nếu $y$ là nghiệm của @eq:foe-bernoulli thì
$$ w' = (1 - n) y^{-n} \big( q y^n - p y \big) = (1 - n) \big( q - p \, y^{1 - n} \big) = (1 - n) (q - p w) , $$
đó chính là @eq:foe-bernoulli-linear. Ngược lại, nếu $w$ là nghiệm của @eq:foe-bernoulli-linear thì $y = w^{1/(1 - n)}$, và cùng phép tính đọc theo chiều ngược lại cho @eq:foe-bernoulli, vì $y^{-n} \ne 0$.
:::

::: lean prop:foe-bernoulli
:::

Với $n$ nguyên, cùng chứng minh đó đúng cho các nghiệm âm, và cho mỗi nghiệm trên một khoảng mà ở đó $y \ne 0$. Nếu $n > 0$ thì hàm $y = 0$ cũng là một nghiệm, và phép đổi biến không thấy nó.

::: example ex:foe-logistic-bernoulli (Lại là phương trình logistic)
Phương trình logistic @eq:foe-logistic là $y' - r y = -(r/K) y^2$, một phương trình Bernoulli với $n = 2$. Với $w = 1/y$, @eq:foe-bernoulli-linear là $w' + r w = r/K$, có các nghiệm $w = 1/K + C e^{-rt}$. Vậy
$$ y(t) = \frac{1}{1/K + C e^{-rt}} = \frac{K}{1 + KC e^{-rt}} , $$
và $y(0) = y_0$ cho $KC = K/y_0 - 1$. Đây là công thức của N1, giờ tìm được mà không cần phân tích thành phân thức đơn giản.
:::

::: example ex:foe-bernoulli-linear (Một phương trình Bernoulli có bùng nổ)
Xét $y' = y - t y^2$. Ở đây $p = -1$, $q = -t$ và $n = 2$, nên $w = 1/y$ là nghiệm của $w' + w = t$. Theo @eq:foe-linear-solution, $w = t - 1 + C e^{-t}$, và $y(0) = y_0$ cho $C = 1 + 1/y_0$. @fig:foe-bernoulli cho thấy cả hai họ. Với $y_0 > 0$ ta có $C > 1$, và $w$ luôn dương: giá trị nhỏ nhất của nó, tại $t = \ln C$, là $\ln C > 0$. Vậy $y = 1/w$ tồn tại với mọi $t \ge 0$ và giảm như $1/t$. Với $y_0 = -1$ ta có $C = 0$ và $y = 1/(t - 1)$, dần tới $-\infty$ khi $t \to 1$. Không điểm của nghiệm tuyến tính $w$ là điểm bùng nổ của nghiệm Bernoulli.
:::

::: figure fig:foe-bernoulli {fig=n4-foe-bernoulli width=1.0}
(a) Các nghiệm $w = t - 1 + Ce^{-t}$ của $w' + w = t$, với $C = \tfrac32, 2, 3$ (màu mực) và $C = 0, \tfrac12$ (màu nhấn), đều tiến tới đường thẳng $w = t - 1$. (b) Các nghiệm $y = 1/w$ của $y' = y - ty^2$ với $y(0) = 2, 1, \tfrac12, -1, -2$. Tại nơi $w$ cắt $0$, tại $t = 0.768$ và $t = 1$ (nét đứt), nghiệm $y$ dần tới $-\infty$.
:::

## Phương trình Riccati

::: definition def:foe-riccati (Phương trình Riccati)
Cho $q_0$, $q_1$ và $q_2$ liên tục trên một khoảng $J$. Phương trình
$$ y' = q_0(t) + q_1(t) \, y + q_2(t) \, y^2 $$ {#eq:foe-riccati}
là một **phương trình Riccati**.
:::

::: lean def:foe-riccati
:::

Với $q_2 = 0$, phương trình là tuyến tính, và với $q_0 = 0$, nó là một phương trình Bernoulli với $n = 2$. Nói chung không có công thức cho các nghiệm, và phương trình $y' = y^2 - t$ của @fig:foe-opening là một ví dụ. Nhưng hai phép đổi biến làm cho phương trình trở thành tuyến tính.

::: theorem thm:foe-riccati-linear (Phương trình Riccati trở thành tuyến tính)
Xét @eq:foe-riccati trên một khoảng $J$.

1. Cho $y_1$ là một nghiệm trên $J$. Một hàm $y = y_1 + 1/v$, với $v \ne 0$ khả vi, là một nghiệm khi và chỉ khi $v$ là nghiệm của phương trình tuyến tính
$$ v' = -\big( q_1 + 2 q_2 y_1 \big) v - q_2 . $$ {#eq:foe-riccati-known}
2. Cho $q_2$ thuộc lớp $C^1$ và không có không điểm trên $J$. Một hàm $y = -u'/(q_2 u)$, với $u$ khả vi hai lần và không có không điểm, là một nghiệm khi và chỉ khi $u$ là nghiệm của phương trình tuyến tính cấp hai
$$ u'' - \Big( q_1 + \frac{q_2'}{q_2} \Big) u' + q_0 q_2 \, u = 0 . $$ {#eq:foe-riccati-second}
:::

::: proof
1. Ta có $y' = y_1' - v'/v^2$, và, với $y_1' = q_0 + q_1 y_1 + q_2 y_1^2$,
$$ q_0 + q_1 y + q_2 y^2 = y_1' + \frac{q_1}{v} + \frac{2 q_2 y_1}{v} + \frac{q_2}{v^2} . $$
Vậy $y$ là một nghiệm khi và chỉ khi $-v'/v^2 = (q_1 + 2 q_2 y_1)/v + q_2/v^2$. Nhân với $-v^2$ để được @eq:foe-riccati-known.

2. Đặt $z = q_2 y = -u'/u$. Khi đó $z' = -u''/u + (u'/u)^2 = -u''/u + z^2$. Mặt khác, $y$ là một nghiệm khi và chỉ khi
$$ z' = q_2' y + q_2 y' = \frac{q_2'}{q_2} z + q_0 q_2 + q_1 z + z^2 . $$
So sánh hai biểu thức của $z'$. Hàm $y$ là một nghiệm khi và chỉ khi $-u''/u = (q_1 + q_2'/q_2) z + q_0 q_2$, và với $z = -u'/u$, đây là @eq:foe-riccati-second chia cho $-u$.
:::

::: lean thm:foe-riccati-linear
:::

Phần thứ nhất nói rằng một nghiệm cho mọi nghiệm khác qua hai phép lấy tích phân, vì @eq:foe-riccati-known là một phương trình tuyến tính cấp một. Phần thứ hai nối các phương trình Riccati với các phương trình tuyến tính cấp hai, chủ đề của Chương 5 và Chương 6. Các không điểm của $u$ là các điểm mà tại đó $y$ dần tới vô cực.

::: example ex:foe-riccati-known (Một nghiệm đã biết)
Với $y' = (y - t)^2 + 1$, hàm $y_1 = t$ là một nghiệm: cả hai vế bằng $1$. Ở đây $q_2 = 1$ và $q_1 = -2t$, nên $q_1 + 2 q_2 y_1 = 0$, và @eq:foe-riccati-known là $v' = -1$. Vậy $v = C - t$, và các nghiệm khác là
$$ y = t + \frac{1}{C - t} , $$
mỗi nghiệm trên một khoảng kết thúc hoặc bắt đầu tại $t = C$.
:::

::: example ex:foe-airy (Ví dụ xuyên suốt và hàm Airy)
Với $y' = y^2 - t$ ta có $q_0 = -t$, $q_1 = 0$ và $q_2 = 1$. Phép đổi biến $y = -u'/u$ cho [phương trình Airy]{.idx}
$$ u'' = t \, u . $$
Các nghiệm của nó lập thành một mặt phẳng các hàm, sinh bởi các hàm Airy $\mathrm{Ai}$ và $\mathrm{Bi}$, mà Chương 6 xây dựng bằng chuỗi lũy thừa. Khi $t \to \infty$, $\mathrm{Ai}(t)$ giảm và $\mathrm{Bi}(t)$ tăng, cả hai như $e^{\pm \frac23 t^{3/2}}$ nhân với một lũy thừa của $t$. Một nghiệm $u$ tăng có $u'/u \approx \sqrt{t}$, và cho $y \approx -\sqrt{t}$, một nghiệm trong phễu của @ex:foe-funnel. Nghiệm giảm $u = \mathrm{Ai}$ có $u'/u \approx -\sqrt{t}$, và cho nghiệm duy nhất $y = -\mathrm{Ai}'/\mathrm{Ai}$ trong phản phễu của @ex:foe-antifunnel. Với $\mathrm{Ai}(0) = 3^{-2/3}/\Gamma(\tfrac23)$ và $\mathrm{Ai}'(0) = -3^{-1/3}/\Gamma(\tfrac13)$, giá trị ban đầu của nó là
$$ y(0) = -\frac{\mathrm{Ai}'(0)}{\mathrm{Ai}(0)} = \frac{3^{1/3} \, \Gamma(\tfrac23)}{\Gamma(\tfrac13)} = 0.72901 \ldots , $$
con số mà phương pháp chia đôi đã tìm ra. Ở đây $\Gamma$ là [[gamma-function|hàm gamma]].
:::

::: check chk:foe-substitutions
1. Giải $y' = y/t + 1$ như một phương trình đẳng cấp, và kiểm tra đáp số như một phương trình tuyến tính.
2. Phép đổi biến nào biến $y' + y = t y^3$ thành một phương trình tuyến tính, và phương trình đó là gì?
3. Chứng tỏ rằng $y = 1$ là nghiệm của $y' = y^2 - 2y + 1$, và tìm các nghiệm khác bằng @thm:foe-riccati-linear.
:::
