---
title: "Tổng và công suất entropy"
source: content/P5-information-theory/10-gaussian-channel/08-gchn-epi.md
source_hash: "f2f2a690"
translator: agent
reviewed_by: ""
---

Cộng hai biến độc lập. Tổng phải có độ bất định ít nhất bằng độ bất định của mỗi biến, vì số hạng kia đóng vai trò như nhiễu. Với các phân phối chuẩn, ta có nhiều hơn thế: các phương sai cộng lại. Mục này chứng minh khẳng định thứ nhất và xét một khẳng định mạnh hơn, bao hàm cả khẳng định thứ hai.

## Tổng có entropy lớn hơn

::: proposition prop:gchn-sum (Entropy của một tổng) {lean="none: chưa có trong Mathlib"}
Cho $X$ và $Y$ độc lập và có mật độ thuần. Khi đó $X + Y$ có mật độ thuần, và
$$ h(X + Y) \ge \max \big( h(X), h(Y) \big) . $$ {#eq:gchn-sum}
:::

::: proof
*Mật độ.* Cho $f_X \le K$ và $f_Y \le K$, và đặt $S = X + Y$. Theo @thm:convolution-density, biến $S$ có mật độ $f_S(s) = \int f_X(s - y) f_Y(y) \, dy \le K$. Mật độ này liên tục, vì
$$ |f_S(s + d) - f_S(s)| \le K \int |f_X(u + d) - f_X(u)| \, du \to 0 \qquad \text{khi } d \to 0 . $$
Để thấy giới hạn này, ta lấy $L$ đủ lớn sao cho $|X| > L$ có xác suất nhỏ. Khi đó phần tích phân ở ngoài $[-L - 1, L + 1]$ nhỏ với mọi $|d| \le 1$. Ở bên trong, $f_X$ bị chặn và có hữu hạn bước nhảy, nên phần này dần tới 0. Ngoài ra $\mathbb{E} S^2 \le 2 \, \mathbb{E} X^2 + 2 \, \mathbb{E} Y^2$ hữu hạn.

*Một mật độ dương.* Mật độ $f_S$ có thể bằng 0 tại một số điểm. Vì vậy cho $0 < \varepsilon < 1$, gọi $\varphi$ là mật độ của $\mathcal{N}(0, 1)$, và đặt
$$ g = (1 - \varepsilon) f_S + \varepsilon \varphi . $$
Mật độ này dương, liên tục và bị chặn, và ít nhất bằng $\varepsilon \varphi$. Vậy $|\log g(s)| \le a + b s^2$ với các số $a$ và $b$ nào đó.

*Một giá trị của $Y$.* Cố định $y$. Biến $X + y$ có mật độ thuần $f_X(s - y)$ và có entropy $h(X)$, theo @prop:gchn-scaling. Theo @lem:gchn-tame và @lem:gchn-divergence, với $g$ là mật độ thứ hai,
$$ - \int f_X(s - y) \log g(s) \, ds \ge h(X) . $$ {#eq:gchn-one-value}

*Trung bình theo $Y$.* Ta nhân với $f_Y(y)$ rồi lấy tích phân. Cặp $(X, Y)$ có mật độ đồng thời $f_X(x) f_Y(y)$, và $\log g(X + Y)$ có trung bình hữu hạn. Vậy theo @thm:jd-lotus, vế trái trở thành $-\mathbb{E} \log g(S)$. Do đó
$$ h(X) \le - \int f_S(s) \log g(s) \, ds \le - \int f_S(s) \log \big( (1 - \varepsilon) f_S(s) \big) \, ds = h(S) - \log(1 - \varepsilon) . $$
Khi $\varepsilon \to 0$, ta được $h(X) \le h(S)$. Kết quả này cũng đúng khi đổi vai trò của $X$ và $Y$.
:::

Hiệu $h(X + Y) - h(X)$ là thông tin mà tổng cho về $Y$. Với nhiễu chuẩn, ta đã gặp hiệu này trong @eq:gchn-information.

## Công suất entropy

Một biến chuẩn có phương sai $\sigma^2$ thỏa mãn $2^{2h} = 2 \pi e \sigma^2$. Vậy $2^{2h(X)}$ đo một công suất, và người ta gọi $\frac1{2 \pi e} 2^{2h(X)}$ là *công suất entropy* của $X$. Đó là phương sai của phân phối chuẩn có cùng entropy với $X$. Theo @thm:gchn-gaussian-maximum, công suất entropy không vượt quá $\operatorname{Var} X$.

Với các biến độc lập, các phương sai cộng lại. Các công suất entropy ít nhất cũng làm được như thế. Với $X$ và $Y$ độc lập và có mật độ thuần, **bất đẳng thức công suất entropy** nói rằng
$$ 2^{2h(X + Y)} \ge 2^{2h(X)} + 2^{2h(Y)} , $$ {#eq:gchn-epi}
và dấu bằng xảy ra khi và chỉ khi cả hai phân phối là phân phối chuẩn. Shannon phát biểu bất đẳng thức này vào năm 1948. Ta không chứng minh bất đẳng thức này. Chứng minh đầy đủ đầu tiên là của Stam [@stam1959], và Rioul so sánh nhiều chứng minh [@rioul2011]. Vì cả hai số hạng ở vế phải đều dương nên @eq:gchn-epi mạnh hơn @prop:gchn-sum.

::: example ex:gchn-two-uniforms (Hai biến có phân phối đều)
Cho $X$ và $Y$ độc lập và có phân phối đều trên $[0, 1]$, nên $h(X) = h(Y) = 0$. Khi đó @prop:gchn-sum cho $h(X + Y) \ge 0$. Bất đẳng thức công suất entropy cho $2^{2h(X+Y)} \ge 2$, nên $h(X + Y) \ge 0.5$. Tổng có mật độ tam giác trên $[0, 2]$, và $h(X + Y) = \frac12 \log e = 0.721$ (@exr:gchn-triangle). Vậy $2^{2h(X + Y)} = e = 2.718$.
:::

::: example ex:gchn-uniform-input (Cái giá của một đầu vào đều)
Cho đầu vào $X$ của một kênh Gauss có phân phối đều trên một khoảng đối xứng qua 0, với $\mathbb{E} X^2 = P$. Khoảng này có độ dài $\sqrt{12P}$, nên $2^{2h(X)} = 12P$. Theo @eq:gchn-epi,
$$ I(X; Y) = h(X + Z) - h(Z) \ge \frac12 \log \frac{12 P + 2 \pi e N}{2 \pi e N} = \frac12 \log \Big( 1 + 0.703 \, \frac PN \Big) . $$
So sánh số này với $C$. Phần bị mất nhỏ hơn $\frac12 \log \frac{2 \pi e}{12} = 0.255$ bit cho mỗi lần dùng, với mọi tỉ số $\frac PN$. Khi lấy nhiều mức mịn, cách đều nhau, ta đến gần đầu vào này.
:::

Bất đẳng thức này có một bất đẳng thức họ hàng trong hình học. Với hai vật thể $A$ và $B$ trong $\mathbb{R}^n$, gọi $A + B$ là tập mọi tổng $a + b$. Bất đẳng thức Brunn-Minkowski nói rằng căn bậc $n$ của thể tích của $A + B$ ít nhất bằng tổng các căn bậc $n$ của thể tích của $A$ và của $B$. Hai hình cầu cho dấu bằng. Vậy trong các vật thể có thể tích cho trước, các hình cầu có tổng nhỏ nhất. Kết quả này là cơ sở của bất đẳng thức đẳng chu, trong đó hình cầu có diện tích mặt nhỏ nhất so với thể tích của nó. Tương tự, các phân phối chuẩn có $h(X + Y)$ nhỏ nhất trong mọi phân phối có các entropy cho trước. Phân phối chuẩn đóng vai trò của hình cầu. Bài báo của Rioul nêu các công trình chứng minh cả hai bất đẳng thức bằng cùng một phương pháp [@rioul2011].

::: check chk:gchn-epi
1. Cho $X$ và $Y$ độc lập và có phân phối $\mathcal{N}(0, 1)$. Tính cả hai vế của @eq:gchn-sum và cả hai vế của @eq:gchn-epi.
2. Cho $h(X) = 1$ và $h(Y) = 0$, với $X$ và $Y$ độc lập và có mật độ thuần. @prop:gchn-sum và @eq:gchn-epi cho những cận dưới nào của $h(X + Y)$?
3. Vì sao chứng minh của @prop:gchn-sum dùng $g$ mà không dùng chính $f_S$?
4. Cho $Y = -X$ với $X$ có phân phối đều trên $[0, 1]$. Điều gì xảy ra với $h(X + Y)$, và giả thiết nào không được thỏa mãn?
:::
