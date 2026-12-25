---
title: "Toán tử nhân"
source: content/N12-spectral-theory/01-unbounded-operators/06-ubd-multiplication.md
source_hash: "963d9b4a"
translator: agent
reviewed_by: ""
---

Với $g$ liên tục trên $[0, 1]$, N7 đã tìm ra rằng phổ của toán tử nhân $M_g$ trên $L^2[0, 1]$ (@def:bop-multiplication) là miền giá trị của $g$ (@cor:gelf-multiplication). Với $g$ đo được, tập thích hợp bỏ qua các tập có độ đo 0, vì chúng không làm thay đổi $M_g$. Trong mục này $(X, \mu)$ là một không gian độ đo $\sigma$-hữu hạn và $g \colon X \to \mathbb{C}$ đo được.

## Miền giá trị cốt yếu

::: definition def:ubd-essential-range (Miền giá trị cốt yếu)
**Miền giá trị cốt yếu** của $g$ là tập các $z \in \mathbb{C}$ sao cho
$$ \mu \{ x \in X : |g(x) - z| < \varepsilon \} > 0 \qquad \text{với mọi } \varepsilon > 0 . $$ {#eq:ubd-essential-range}
Ta viết nó là $\operatorname{ess\,ran} g$.
:::

Nếu $g = h$ hầu khắp nơi, thì hai hàm có cùng miền giá trị cốt yếu (@fig:ubd-essential-range). Khi $\mu$ là độ đo Lebesgue và $g$ liên tục trên một khoảng, nó là bao đóng của miền giá trị. Nói chung nó là một tập đóng: nếu $z$ không nằm trong nó, thì một đĩa $|w - z| < \varepsilon$ nào đó có nghịch ảnh có độ đo $0$. Khi đó cũng không có $w$ nào trong đĩa tâm $z$ bán kính $\varepsilon / 2$ nằm trong nó. Với $g$ thực, nó nằm trong $\mathbb{R}$, và khi $|g| \le C$ hầu khắp nơi với một $C$ nào đó, cận trên cốt yếu của $|g|$ là $|z|$ lớn nhất với $z$ trong nó.

::: figure fig:ubd-essential-range {fig=n12-ubd-essential-range width=0.8}
Hàm $g(x) = x^2$ trên $[0, 1]$, được đổi thành $\frac32$ tại các điểm $x = \frac1k$ của một tập có độ đo 0 (các chấm rỗng). Miền giá trị là $[0, 1]$ bỏ đi các điểm $\frac{1}{k^2}$, cùng với $\frac32$. Miền giá trị cốt yếu, trên trục đứng, là $[0, 1]$, và nó chứa các điểm nằm ngoài miền giá trị.
:::

Các giá trị của $g$ nằm trong miền giá trị cốt yếu của nó hầu khắp nơi, vì phần bù của $\operatorname{ess\,ran} g$ là hợp của một số đếm được các đĩa có tâm và bán kính hữu tỉ mà nghịch ảnh có độ đo $0$. Nói riêng, miền giá trị cốt yếu không rỗng khi $\mu(X) > 0$.

## Phổ của một toán tử nhân

::: theorem thm:ubd-multiplication-spectrum (Phổ của một toán tử nhân)
Cho $(X, \mu)$ là $\sigma$-hữu hạn và $g$ đo được. Khi đó
$$ \sigma(M_g) = \operatorname{ess\,ran} g , $$ {#eq:ubd-multiplication-spectrum}
và $z$ là một trị riêng của $M_g$ khi và chỉ khi $\mu \{ g = z \} > 0$. Khi đó không gian riêng là $L^2$ của tập $\{ g = z \}$.
:::

::: proof
Cho $z \notin \operatorname{ess\,ran} g$. Có một $\varepsilon > 0$ với $|g - z| \ge \varepsilon$ hầu khắp nơi, nên $h = 1/(z - g)$ có $|h| \le 1/\varepsilon$ hầu khắp nơi. Với $f \in L^2$, đặt $u = h f$. Khi đó $u \in L^2$ và $g u = z u - f \in L^2$, nên $u \in D(M_g)$ và $(z - M_g) u = f$. Nếu $(z - M_g) u = 0$, thì $(z - g) u = 0$ hầu khắp nơi và $u = 0$, vì $|z - g| \ge \varepsilon$. Vậy $z - M_g$ là một song ánh từ $D(M_g)$ lên $L^2$, với nghịch đảo $M_h$ có chuẩn không quá $1/\varepsilon$, và $z \in \rho(M_g)$.

Cho $z \in \operatorname{ess\,ran} g$. Với mỗi $n$, tập $E_n = \{ |g - z| < \frac1n \}$ có độ đo dương, và vì $\mu$ là $\sigma$-hữu hạn nên nó chứa một tập $F_n$ với $0 < \mu(F_n) < \infty$. Đặt $f_n = \mu(F_n)^{-1/2} \mathbf{1}_{F_n}$. Khi đó $\lVert f_n \rVert = 1$, $|g f_n| \le (|z| + 1) f_n$, nên $f_n \in D(M_g)$, và $\lVert (z - M_g) f_n \rVert \le \frac1n$. Nếu $z$ nằm trong $\rho(M_g)$, thì
$$ 1 = \lVert R(z) (z - M_g) f_n \rVert \le \frac{\lVert R(z) \rVert}{n} $$
với mọi $n$, điều này sai. Vậy $z \in \sigma(M_g)$.

Với các trị riêng, $(z - M_g) f = 0$ có nghĩa là $f = 0$ hầu khắp nơi bên ngoài $\{ g = z \}$. Nếu tập này có độ đo $0$, thì $f = 0$. Nếu nó có độ đo dương, thì mọi $f \in L^2$ triệt tiêu bên ngoài nó là một vectơ riêng hoặc là $0$, và một trong số đó là hàm chỉ thị của một tập con có độ đo dương hữu hạn.
:::

Nửa sau của chứng minh cho thấy mỗi điểm của phổ là một trị riêng xấp xỉ, như trong @def:sptr-approximate. Khác với phổ của $A_0$, phổ của $M_g$ không bao giờ rỗng khi $L^2(X, \mu) \ne 0$, và với $g$ thực nó là thực. Chương 4 chỉ ra rằng mọi toán tử tự liên hợp tương đương unita với một phép nhân với một hàm thực, nên định lý này mô tả phổ của mọi toán tử tự liên hợp.

::: example ex:ubd-position-spectrum
Toán tử vị trí $M_x$ trên $L^2(\mathbb{R})$ có $\sigma(M_x) = \mathbb{R}$, vì mỗi khoảng có độ dài dương. Mỗi tập $\{ x = z \}$ là một điểm, có độ đo $0$, nên $M_x$ không có trị riêng nào.
:::

::: example ex:ubd-step-multiplication
Cho $g(x) = x$ trên $[0, 1]$ và $g(x) = 2$ trên $(1, 2]$, và cho $M_g$ tác động trên $L^2(0, 2)$. Phổ của nó là $\operatorname{ess\,ran} g = [0, 1] \cup \{ 2 \}$ (@fig:ubd-multiplication). Giá trị $2$ được nhận trên $(1, 2]$, có độ dài $1$, nên nó là một trị riêng, và không gian riêng $L^2(1, 2)$ của nó có số chiều vô hạn. Vậy $2$ là một trị riêng cô lập khác $0$ có bội vô hạn, điều mà không toán tử compact nào có thể có.
:::

::: figure fig:ubd-multiplication {fig=n12-ubd-multiplication width=0.8}
Hàm $g$ bằng $x$ trên $[0, 1]$ và bằng $2$ trên $(1, 2]$. Trên trục đứng là $\sigma(M_g)$: khoảng $[0, 1]$ gồm các trị riêng xấp xỉ và trị riêng cô lập $2$.
:::

::: pitfall
Phổ của $M_g$ không phải là miền giá trị của $g$, ngay cả với $g$ bị chặn. Đổi $g$ trên một tập có độ đo 0 làm thay đổi miền giá trị nhưng không làm thay đổi $M_g$, và với $g(x) = x$ trên $(0, 1)$, miền giá trị thiếu các điểm $0$ và $1$ của phổ.
:::

::: check chk:ubd-multiplication
1. Tìm phổ và các trị riêng của $M_g$ trên $L^2(0, 3)$ với $g(x) = \lfloor x \rfloor$.
2. $0$ có nằm trong phổ của $M_x$ trên $L^2(0, 1)$ không? Nó có là một trị riêng không?
3. Cho $g$ đo được với các giá trị trong $\{ z : \operatorname{Re} z > 0 \}$. Có nhất thiết $0 \notin \sigma(M_g)$ không?
:::
