---
title: "Định lý của Liouville và Arnold"
source: content/C8-classical-mechanics/10-liouville-arnold/05-larn-theorem.md
source_hash: "93a3e903"
translator: agent
reviewed_by: ""
---

Bây giờ ta ghép các phần lại với nhau. Kết quả là **định lý Liouville-Arnold** [@arnold1989, §49].

## Định lý

::: theorem thm:larn-liouville-arnold (Định lý Liouville-Arnold) {lean="none: math3-lean chứng minh điều này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Cho $(N, \omega)$ là một đa tạp symplectic có số chiều $2n$, cho $F_1, \dots, F_n$ là các tích phân đầu giao hoán Poisson của $H$, và cho $\mathcal{T}$ là một thành phần chính quy compact của một tập mức $M_f$.

1. $\mathcal{T}$ là một đa tạp con nhúng, nó bất biến dưới dòng của $H$, và nó vi phôi với xuyến $T^n$.
2. Có các góc $\varphi = (\varphi_1, \dots, \varphi_n)$ modulo $2\pi$ trên $\mathcal{T}$ và một vectơ $\nu \in \mathbb{R}^n$ sao cho mọi chuyển động trên $\mathcal{T}$ là
$$ \varphi(t) = \varphi(0) + t\nu . $$ {#eq:larn-linear-motion}
3. Các góc có được từ một cơ sở của dàn $\Gamma$ trong @eq:larn-stabilizer và một điểm $x_0$. Một cơ sở khác và một điểm khác cho các góc $\varphi' = A\varphi + c$ với $A \in \mathrm{GL}_n(\mathbb{Z})$ và một hằng số $c$, và vectơ $\nu' = A\nu$.
:::

::: proof
Theo @lem:larn-regular-component và @prop:larn-commuting, $\mathcal{T}$ là một đa tạp con nhúng với $n$ trường đầy đủ, giao hoán và độc lập tại mỗi điểm. Nó liên thông và compact, nên @thm:larn-tori với $Y = \mathcal{T}$ cho $d = n$ và vi phôi $\Psi \colon T^n \to \mathcal{T}$. Một chuyển động xuất phát trong $\mathcal{T}$ là một đường cong liên thông trong $M_f$, nên nó ở lại trong thành phần $\mathcal{T}$.

Trên $\mathcal{T}$ ta có $X_H = \sum_ia_iX_{F_i}$ với các hằng số $a_i$. Theo @prop:larn-action chuyển động qua $x$ là $g^{ta}(x)$ với $a = (a_1, \dots, a_n)$. Viết $a = \sum_j\frac{\nu_j}{2\pi}v_j$ theo cơ sở của $\Gamma$. Khi đó $g^{ta}$ cộng $t\nu_j$ vào $\varphi_j$, theo @eq:larn-psi.

Nếu $v_j = \sum_iA_{ij}v'_i$, thì $\sum_j\varphi_jv_j = \sum_i(\sum_jA_{ij}\varphi_j)v'_i$. Vậy $\varphi' = A\varphi$ với cùng điểm $x_0$, và một điểm khác cộng thêm một hằng số. Đạo hàm theo $t$ cho $\nu' = A\nu$.
:::

Một xuyến như trong định lý được gọi là một **xuyến bất biến** của $H$. Mọi giả thiết đều cần. Không có tính compact, ta được $T^d \times \mathbb{R}^{n - d}$ nếu các trường đầy đủ, và không có kết luận nào nếu chúng không đầy đủ. Không có tính chính quy, thành phần có thể là một điểm, như tại một cực tiểu của $H$, hoặc một đường phân lưu.

Các số $\nu_j$ là các tần số của xuyến. Chúng phụ thuộc vào cách chọn các góc. Với $\nu = (1, 0)$ và $\varphi' = (\varphi_1 + \varphi_2, \varphi_2)$ chúng không thay đổi, nhưng với $\varphi' = (\varphi_1, \varphi_1 + \varphi_2)$ chúng trở thành $(1, 1)$. Cái không phụ thuộc vào cách chọn là tập mọi số $\langle z, \nu\rangle = \sum_jz_j\nu_j$ với $z \in \mathbb{Z}^n$.

## Chuyển động tựa tuần hoàn

::: definition def:larn-quasi-periodic (Chuyển động tựa tuần hoàn)
Một chuyển động $x(t)$ là một **chuyển động tựa tuần hoàn** với các tần số $\nu_1, \dots, \nu_m$ nếu
$$ x(t) = u(\nu_1t, \dots, \nu_mt) , \qquad t \in \mathbb{R} , $$ {#eq:larn-quasi-periodic}
với một ánh xạ liên tục $u$ trên xuyến $T^m$. Một vectơ $\nu \in \mathbb{R}^n$ là không cộng hưởng nếu $\langle z, \nu\rangle \ne 0$ với mọi $z \in \mathbb{Z}^n$ có $z \ne 0$. Trong trường hợp ngược lại nó là cộng hưởng.
:::

::: lean def:larn-quasi-periodic
:::

Vậy mọi chuyển động trên một xuyến bất biến đều là tựa tuần hoàn. Trong sách này các chuyển động tuần hoàn là một trường hợp riêng, với $m = 1$.

::: example ex:larn-two-oscillators (Hai dao động tử với hai tỉ số)
Cho $n = 2$ trong @ex:larn-oscillators, với $f_1, f_2 > 0$. Theo @ex:larn-action-oscillators, $\Gamma$ có cơ sở $v_1 = (2\pi/\nu_1, 0)$, $v_2 = (0, 2\pi/\nu_2)$. Vì $H = F_1 + F_2$, $a = (1, 1)$, và các tần số là $\nu_1$ và $\nu_2$. Với $q^i$ có biên độ $r_i$,
$$ q^1 = r_1\sin(\nu_1t + c_1) , \qquad q^2 = r_2\sin(\nu_2t + c_2) . $$
Với $\nu = (1, 2)$ mọi chuyển động có chu kỳ $2\pi$, và $\langle(2, -1), \nu\rangle = 0$. Với $\nu = (1, \sqrt2)$ vectơ này là không cộng hưởng, vì $\sqrt2$ là số vô tỉ. Chuyển động không bao giờ lặp lại. Quỹ đạo của nó trù mật trong xuyến theo @prop:vff-kronecker, nên đường cong trong mặt phẳng của $q^1$ và $q^2$ trù mật trong hình chữ nhật $\lvert q^i\rvert \le r_i$. Đây là @fig:larn-opening.
:::

Với $n = 2$ và $\nu_1 \ne 0$ các quỹ đạo là các quỹ đạo của $\partial_1 + \alpha\,\partial_2$ với $\alpha = \nu_2/\nu_1$. Theo @prop:vff-kronecker chúng khép kín với $\alpha$ hữu tỉ và trù mật với $\alpha$ vô tỉ (@fig:larn-kronecker).

::: figure fig:larn-kronecker {fig=c8-larn-kronecker width=0.95}
Một quỹ đạo trên xuyến $T^2$, vẽ trong hình vuông $[0, 2\pi]^2$ của các góc. (a) $\nu = (3, 2)$: quỹ đạo khép lại sau ba vòng theo $\varphi_1$ và hai vòng theo $\varphi_2$. (b) $\nu = (1, \sqrt2)$: $18$ vòng đầu tiên theo $\varphi_1$. Quỹ đạo không bao giờ khép lại, và các điểm của nó đến gần mọi điểm.
:::

## Trung bình theo thời gian

Một chuyển động ở trong một phần của xuyến bao nhiêu thời gian? Với một $\nu$ không cộng hưởng, câu trả lời là: đúng theo tỉ lệ thể tích của phần này.

::: proposition prop:larn-weyl (Trung bình theo thời gian và trung bình theo không gian)
Cho $\nu \in \mathbb{R}^n$ không cộng hưởng và cho $u \colon T^n \to \mathbb{C}$ liên tục. Khi đó
$$ \lim_{T \to \infty}\frac1T\int_0^Tu(\varphi + t\nu)\,dt = \frac1{(2\pi)^n}\int_{[0, 2\pi]^n}u\,d\varphi_1 \cdots d\varphi_n , $$ {#eq:larn-weyl}
đều theo $\varphi \in T^n$. Nói riêng, mọi quỹ đạo $\{\varphi + t\nu \mid t \ge 0\}$ đều trù mật trong $T^n$.
:::

::: proof
Viết $A_T(u)$ cho trung bình theo thời gian ở vế trái và $\bar u$ cho vế phải. Trước hết cho $u = e^{i\langle z, \varphi\rangle}$ với $z \in \mathbb{Z}^n$. Với $z = 0$ cả hai đều là $1$. Với $z \ne 0$ ta có $\bar u = 0$, và với $\langle z, \nu\rangle \ne 0$
$$ \lvert A_T(u)\rvert = \left\lvert\frac{e^{iT\langle z, \nu\rangle} - 1}{iT\langle z, \nu\rangle}\right\rvert \le \frac2{T\lvert\langle z, \nu\rangle\rvert} \to 0 . $$ {#eq:larn-weyl-rate}
Cả hai vế đều tuyến tính theo $u$, nên khẳng định đúng cho mọi tổng hữu hạn của các hàm như vậy. Các tổng này tạo thành một đại số phức các hàm liên tục trên xuyến compact. Đại số này chứa $1$, tách các điểm và đóng đối với phép lấy liên hợp. Theo @thm:sw-complex nó trù mật trong $C(T^n, \mathbb{C})$. Cho trước $u$ và $\varepsilon > 0$, chọn một tổng $w$ với $\lvert u - w\rvert \le \varepsilon$ ở mọi nơi. Khi đó $\lvert A_T(u) - A_T(w)\rvert \le \varepsilon$ và $\lvert\bar u - \bar w\rvert \le \varepsilon$. Vậy $\lvert A_T(u) - \bar u\rvert \le 3\varepsilon$ với mọi $T$ đủ lớn, và mọi $\varphi$.

Nếu một quỹ đạo không gặp một tập mở $V \ne \varnothing$, lấy một hàm liên tục $u \ge 0$ bằng $0$ ngoài $V$ và dương ở một nơi nào đó trong tập này. Trung bình theo thời gian của nó là $0$ với mọi $T$, nhưng $\bar u > 0$. Đây là một mâu thuẫn.
:::

::: lean prop:larn-weyl
:::

Với các dãy thay cho các dòng, những trung bình như vậy là chủ đề của định lý Weyl về sự phân bố đều [@weyl1916]. Nếu $\langle z, \nu\rangle = 0$ với $z \ne 0$, thì hàm $\langle z, \varphi\rangle$ modulo $2\pi$ không đổi trên mỗi quỹ đạo. Vậy không quỹ đạo nào trù mật, và phát biểu không đúng với $u = e^{i\langle z, \varphi\rangle}$. Chứng minh không cho tốc độ nào chung cho mọi $u$. Cận @eq:larn-weyl-rate rất kém khi một $\lvert\langle z, \nu\rangle\rvert$ nào đó nhỏ. Các mẫu số nhỏ này trở lại trong @sec:kam-small-divisors, ở đó @def:kam-diophantine chặn dưới chúng.

::: check chk:larn-theorem
1. Một xuyến có số chiều 3 có $\nu = (1, \sqrt2, 1 + \sqrt2)$. $\nu$ có cộng hưởng không? Một quỹ đạo là khép kín hay trù mật?
2. Tìm $A \in \mathrm{GL}_2(\mathbb{Z})$ đưa $\nu = (2, 3)$ thành $(1, 0)$.
3. Với $\nu = (1, \sqrt2)$, tìm trung bình theo thời gian của $\cos^2\varphi_1 \sin^2\varphi_2$ dọc theo một quỹ đạo bất kỳ.
:::
