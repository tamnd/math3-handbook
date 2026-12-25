---
title: "Chuỗi Dirichlet"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/02-dzet-series.md
source_hash: "01718854"
translator: agent
reviewed_by: ""
---

Hàm zeta $\zeta(s) = \sum m^{-s}$ của N5 có một cực điểm tại $s = 1$ với thặng dư $1$. Tổng của $m$ hệ số đầu tiên của nó là $m$. Ta chứng tỏ rằng đây không phải là ngẫu nhiên: khi các hệ số cộng lại thành khoảng $cm$ thì chuỗi có một cực điểm tại $1$ với thặng dư $c$.

## Các nửa mặt phẳng

::: definition def:dzet-dirichlet-series (Chuỗi Dirichlet)
Một **chuỗi Dirichlet** là một chuỗi có dạng
$$ f(s) = \sum_{m=1}^{\infty} \frac{a_m}{m^s}, \qquad m^s = e^{s\log m} , $$
với các hệ số phức $a_m$ và một biến phức $s$.
:::

::: lean def:dzet-dirichlet-series
:::

Ta viết $\operatorname{Re} s$ cho phần thực của $s$. Giá trị tuyệt đối của $m^{-s}$ là $m^{-\operatorname{Re} s}$. Một chuỗi lũy thừa hội tụ trong một đĩa. Với một chuỗi Dirichlet, đĩa trở thành một nửa mặt phẳng, và sự hội tụ tại một điểm cho sự hội tụ trong cả nửa mặt phẳng ở bên phải điểm đó.

::: proposition prop:dzet-half-plane (Sự hội tụ trong một nửa mặt phẳng) {lean="none: sự hội tụ từ cận của các tổng riêng có dấu không có trong Mathlib, vì phép thử của Mathlib cho chuỗi L dùng cận của các tổng giá trị tuyệt đối"}
Cho $A(m) = a_1 + \dots + a_m$.

1. Giả sử có các số thực $C$ và $b \geq 0$ với $\lvert A(m) \rvert \leq Cm^b$ với mọi $m \geq 1$. Khi đó chuỗi $\sum a_mm^{-s}$ hội tụ với mọi $s$ có $\operatorname{Re} s > b$. Sự hội tụ là đều trên các tập con compact của nửa mặt phẳng này, và tổng chỉnh hình ở đó.
2. Giả sử chuỗi hội tụ tại một điểm $s_0$. Khi đó nó hội tụ với mọi $s$ có $\operatorname{Re} s > \operatorname{Re} s_0$, đều trên các tập con compact của nửa mặt phẳng này.
:::

@exr:dzet-half-plane yêu cầu chứng minh. Nó dùng phép lấy tổng từng phần và định lý Weierstrass (N5, @thm:cif-weierstrass).

Nửa mặt phẳng có thể rỗng, như với $\sum m!\,m^{-s}$, và nó có thể là cả mặt phẳng, như với $\sum m^{-s}/m!$. Sự hội tụ không nhất thiết là tuyệt đối. Với $a_m = (-1)^{m-1}$, các tổng $A(m)$ là $1$ và $0$, nên $\sum (-1)^{m-1}m^{-s}$ hội tụ với $\operatorname{Re} s > 0$. Nó chỉ hội tụ tuyệt đối với $\operatorname{Re} s > 1$. Nếu mọi $a_m$ là thực và $a_m \geq 0$ thì sự hội tụ tại một điểm thực $s_0$ cho sự hội tụ tuyệt đối với $\operatorname{Re} s \geq s_0$.

Hai chuỗi hội tụ tuyệt đối thì có thể nhân với nhau. Vì $m^{-s}m'^{-s} = (mm')^{-s}$ nên ta được
$$ \sum_{m=1}^{\infty}\frac{a_m}{m^s} \cdot \sum_{m=1}^{\infty}\frac{b_m}{m^s} = \sum_{m=1}^{\infty}\frac{c_m}{m^s}, \qquad c_m = \sum_{d \mid m} a_db_{m/d} . $$ {#eq:dzet-product}
Vậy @eq:dzet-gauss-coefficients nói rằng $\sum a_mm^{-s}$ là tích của $\zeta(s)$ và $\sum \chi_{-4}(m)m^{-s}$ với $\operatorname{Re} s > 1$.

## Từ một phép đếm tới một cực điểm

::: theorem thm:dzet-tauberian-easy (Trung bình của các hệ số là thặng dư) {lean="none: Mathlib chỉ có giới hạn dọc theo trục thực, nhưng không có thác triển chỉnh hình"}
Cho $\sum a_mm^{-s}$ là một chuỗi Dirichlet và $A(m) = a_1 + \dots + a_m$. Giả sử có một số phức $c$ và các số thực $C$ và $b$ với $0 \leq b < 1$ và
$$ \lvert A(m) - cm \rvert \leq Cm^b \qquad \text{với mọi } m \geq 1 . $$
Khi đó chuỗi hội tụ với $\operatorname{Re} s > 1$ tới một hàm chỉnh hình $f$, và
$$ f(s) - \frac{c}{s - 1} $$
thác triển thành một hàm chỉnh hình trên nửa mặt phẳng $\operatorname{Re} s > b$. Vậy với $c \neq 0$, hàm $f$ có một cực điểm đơn tại $s = 1$ với thặng dư $c$, và với $c = 0$ nó chỉnh hình tại $s = 1$.
:::

::: proof
Ta có $\lvert A(m) \rvert \leq (\lvert c \rvert + C)m$ với $m \geq 1$, vì $m^b \leq m$. Vậy chuỗi hội tụ với $\operatorname{Re} s > 1$ theo phần 1 của @prop:dzet-half-plane. Trong nửa mặt phẳng này, chuỗi của $\zeta(s)$ cũng hội tụ, và
$$ f(s) = c\,\zeta(s) + \sum_{m=1}^{\infty}\frac{a_m - c}{m^s} . $$ {#eq:dzet-split}
Tổng của $m$ hệ số đầu tiên của chuỗi cuối là $A(m) - cm$. Theo phần 1 của @prop:dzet-half-plane, chuỗi này hội tụ với $\operatorname{Re} s > b$, và tổng của nó chỉnh hình ở đó. Hàm $\zeta(s) - \frac{1}{s-1}$ thác triển thành một hàm chỉnh hình trên $\operatorname{Re} s > 0$ (N5, @thm:gz-zeta-continuation). Vì $b \geq 0$ nên nó chỉnh hình trên $\operatorname{Re} s > b$. Theo @eq:dzet-split, hàm $f(s) - \frac{c}{s-1}$ là $c$ nhân thác triển này cộng với chuỗi cuối.
:::

Cận phải đúng với một số mũ $b$ nhỏ hơn $1$. Từ $A(m)/m \to c$, ta không được nửa mặt phẳng nào lớn hơn $\operatorname{Re} s > 1$. Con đường ngược lại, từ một cực điểm tới các tổng $A(m)$, khó hơn. Các định lý loại đó được gọi là các định lý *Tauber*.

::: example ex:dzet-three-series (Ba thặng dư)
1. Với $a_m = 1$ ta có $c = 1$ và $b = 0$. Đây là hàm zeta.
2. Cho $a_m = 1$ khi $m$ là một bình phương và $0$ nếu không. Khi đó $A(m) = \lfloor\sqrt m\rfloor$, nên $c = 0$ và $b = \frac12$. Chuỗi là $\zeta(2s)$, và nó có một cực điểm tại $s = \frac12$. Vậy nửa mặt phẳng $\operatorname{Re} s > b$ của định lý có thể là tốt nhất có thể.
3. Cho $a_m$ là số các iđêan có chuẩn $m$ trong $\mathbb{Z}[i]$. Theo @sec:dzet-opening, định lý đúng với $c = \pi/4$ và $b = \frac12$. Hàm $f(s) = \zeta(s)\sum\chi_{-4}(m)m^{-s}$ có thặng dư $\pi/4$ tại $s = 1$. Thặng dư của $\zeta(s)$ là $1$. Vậy giá trị của nhân tử thứ hai tại $s = 1$ là $\pi/4$, và đây lại là chuỗi của Leibniz.
:::

Ví dụ thứ ba là khuôn mẫu của cả chương. Hình học đếm các iđêan và cho một thặng dư. Các số nguyên tố phân tích cùng hàm đó thành nhân tử và cho một biểu thức khác của cùng thặng dư.

::: check chk:dzet-series
1. Với những số thực $s$ nào thì $\sum \chi_{-4}(m)m^{-s}$ hội tụ, và với những số nào thì nó hội tụ tuyệt đối?
2. Cho $a_m = 2$ với $m$ chẵn và $a_m = 0$ với $m$ lẻ. Tìm $c$ và $b$ trong @thm:dzet-tauberian-easy, và viết $f(s)$ theo $\zeta(s)$.
3. Cho $b_m = 1$ với mọi $m$. Tích của $\sum b_mm^{-s}$ với chính nó có các hệ số nào?
:::
