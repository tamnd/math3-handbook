---
title: "Phương trình kỳ dị chính"
source: content/N24-integral-equations/08-riemann-hilbert/05-rhpr-dominant.md
source_hash: "abe05f6d"
translator: agent
reviewed_by: ""
---

Chương 7 xét phương trình $a\varphi + bS\varphi + K\varphi = f$ trên $\Gamma$ (@eq:siec-equation), trong đó $S$ là toán tử Cauchy kỳ dị và $K$ có tính kỳ dị yếu hơn. Phần không có $K$ là *phương trình kỳ dị chính* (dominant equation)
$$ a(t) \, \varphi(t) + b(t) \, (S\varphi)(t) = f(t) \qquad (t \in \Gamma) . $$ {#eq:rhpr-dominant}
Nếu $a$ và $b$ là hằng số, thì đẳng thức $S^2 = I$ cho ta nghiệm. Với các hệ số biến thiên, $S$ không giao hoán với chúng. Nhưng phương trình này là một bài toán Riemann-Hilbert, và từ đó ta được mọi nghiệm.

## Từ phương trình đến bài toán bước nhảy

Cho $0 < \alpha < 1$, và cho $a, b, f \in C^\alpha(\Gamma)$ với
$$ a(t)^2 \ne b(t)^2 \quad \text{với mọi } t \in \Gamma . $$ {#eq:rhpr-elliptic}
Ta tìm $\varphi \in C^\alpha(\Gamma)$. Tích phân Cauchy $\Phi = C\varphi$ của hàm này thỏa mãn $\varphi = \Phi^+ - \Phi^-$ và $S\varphi = \Phi^+ + \Phi^-$. Vậy @eq:rhpr-dominant nói rằng $(a + b) \, \Phi^+ - (a - b) \, \Phi^- = f$, tức là
$$ \Phi^+ = G \, \Phi^- + \frac{f}{a + b} , \qquad G = \frac{a - b}{a + b} , \qquad \Phi(\infty) = 0 . $$ {#eq:rhpr-from-equation}
Theo @eq:rhpr-elliptic, hàm $G$ xác định và không có không điểm, và $G \in C^\alpha(\Gamma)$.

Ngược lại, cho $\Phi$ là một nghiệm của @eq:rhpr-from-equation với $\Phi(\infty) = 0$. Theo phần 1 của @thm:rhpr-nonhomogeneous, $\Phi^+$ và $\Phi^-$ thuộc $C^\alpha(\Gamma)$, và $\varphi = \Phi^+ - \Phi^-$ cũng vậy. Các hàm $\Phi$ và $C\varphi$ có cùng bước nhảy $\varphi$ và có giới hạn 0 tại $\infty$. Theo tính duy nhất trong phần 4 của @thm:plem-boundary-values, $\Phi = C\varphi$. Do đó $\Phi^+ + \Phi^- = S\varphi$, và $\varphi$ là một nghiệm của @eq:rhpr-dominant. Vậy $\varphi \mapsto C\varphi$ là một song ánh từ tập các nghiệm $\varphi \in C^\alpha(\Gamma)$ của phương trình lên tập các nghiệm $\Phi$ của bài toán bước nhảy có $\Phi(\infty) = 0$ (@fig:rhpr-dominant).

::: figure fig:rhpr-dominant {fig=n24-rhpr-dominant width=0.95}
Con đường từ phương trình kỳ dị đến bài toán bước nhảy và trở lại. Tích phân Cauchy dẫn từ $\varphi$ đến $\Phi$. Nghiệm chính tắc $X$ giải bài toán bước nhảy. Hiệu của hai giới hạn dẫn trở lại $\varphi$.
:::

## Nghiệm ở dạng đóng

Đặt $\kappa = \operatorname{wind} \frac{a - b}{a + b}$, và gọi $X$ là nghiệm chính tắc với $G = \frac{a - b}{a + b}$, trong đó $0 \in D$. Ta định nghĩa một hàm trên $\Gamma$ bằng
$$ Z(t) = \big( a(t) + b(t) \big) X^+(t) = \big( a(t) - b(t) \big) X^-(t) . $$ {#eq:rhpr-z}
Hai công thức này trùng nhau vì $X^+ = GX^-$. Hàm $Z$ thuộc $C^\alpha(\Gamma)$ và không có không điểm.

::: theorem thm:rhpr-dominant (Phương trình kỳ dị chính) {lean="none: dựa trên toán tử S, mà thư viện không có"}
Cho $0 < \alpha < 1$, cho $a, b \in C^\alpha(\Gamma)$ thỏa mãn @eq:rhpr-elliptic, và đặt $\kappa = \operatorname{wind} \frac{a - b}{a + b}$. Xét $A = aI + bS$ như một toán tử trên không gian Banach $C^\alpha(\Gamma)$.

1. Nếu $\kappa \ge 0$, thì $A\varphi = f$ có nghiệm với mỗi $f \in C^\alpha(\Gamma)$, và $\dim \ker A = \kappa$.
2. Nếu $\kappa < 0$, thì $\ker A = \{0\}$, và $A\varphi = f$ có nghiệm khi và chỉ khi
$$ \int_\Gamma \frac{f(\tau)}{Z(\tau)} \, \tau^m \, d\tau = 0 \qquad (m = 0, 1, \ldots, -\kappa - 1) . $$ {#eq:rhpr-dominant-conditions}
Đây là $-\kappa$ điều kiện độc lập.
3. Toán tử $A$ là một toán tử Fredholm trên $C^\alpha(\Gamma)$ có chỉ số $\operatorname{ind} A = \kappa$.
4. Nếu phương trình có nghiệm, thì các nghiệm là các hàm
$$ \varphi = \frac{1}{a^2 - b^2} \left( a f - b Z \, S \Big( \frac fZ \Big) + b Z Q \right) , $$ {#eq:rhpr-closed}
trong đó $Q$ là một đa thức có $\deg Q \le \kappa - 1$ nếu $\kappa \ge 1$, và $Q = 0$ nếu $\kappa \le 0$.
:::

::: proof
Các nghiệm $\varphi$ tương ứng với các nghiệm $\Phi$ của @eq:rhpr-from-equation có $\Phi(\infty) = 0$. Vế phải ở đó là $g = \frac{f}{a + b}$, nên $\frac{g}{X^+} = \frac fZ$. Bây giờ phần 4 của @thm:rhpr-nonhomogeneous cho số hằng số và số điều kiện trong các phần 1 và 2. Theo phần 5 của định lý đó, các điều kiện này độc lập, vì $f = (a + b)g$ với $g \in C^\alpha(\Gamma)$ tùy ý.

*Phần 3.* Theo @thm:plem-privalov, $S$ bị chặn trên $C^\alpha(\Gamma)$, và các phép nhân với $a$ và $b$ cũng bị chặn. Hạt nhân của $A$ có số chiều $\max(\kappa, 0)$. Với $\kappa \ge 0$, ảnh của $A$ là cả không gian. Với $\kappa < 0$, ảnh của $A$ là giao các hạt nhân của $-\kappa$ phiếm hàm tuyến tính độc lập, nên có đối chiều $-\kappa$. Trong cả hai trường hợp, $\dim \ker A - \dim \operatorname{coker} A = \kappa$.

*Phần 4.* Theo @thm:rhpr-nonhomogeneous, $\Phi = X(\Psi + P)$ với $\Psi = C \big( \frac fZ \big)$ và $\deg P \le \kappa - 1$, và với $\kappa \le 0$ thì điều này có nghĩa là $P = 0$. Ở đây $\Psi^\pm = \pm \frac{f}{2Z} + \frac12 S \big( \frac fZ \big)$. Vậy
$$ \varphi = X^+(\Psi^+ + P) - X^-(\Psi^- + P) = \frac{X^+ + X^-}{2} \cdot \frac fZ + (X^+ - X^-) \left( \frac12 S \Big( \frac fZ \Big) + P \right) . $$
Theo @eq:rhpr-z, $X^+ = \frac{Z}{a + b}$ và $X^- = \frac{Z}{a - b}$. Do đó $X^+ + X^- = \frac{2aZ}{a^2 - b^2}$ và $X^+ - X^- = -\frac{2bZ}{a^2 - b^2}$. Với $Q = -2P$, đây là @eq:rhpr-closed.
:::

Với $a$ và $b$ là hằng số, ta có $\kappa = 0$, và $Z$ là hằng số. Vậy $\varphi = \frac{af - bSf}{a^2 - b^2}$, đúng như $S^2 = I$ cho một cách trực tiếp.

::: example ex:rhpr-dominant (Một phương trình có chỉ số 1)
Cho $\Gamma$ là đường tròn đơn vị và
$$ (1 + t) \, \varphi(t) + (1 - t) \, (S\varphi)(t) = f(t) . $$ {#eq:rhpr-example-equation}
Ở đây $a + b = 2$ và $a - b = 2t$, nên $G(t) = t$ và $\kappa = 1$. Nghiệm chính tắc là $X = 1$ ở phía trong và $X = \frac1z$ ở phía ngoài, và $Z = 2$. Vậy $\Phi = X \, \big( \frac12 Cf + c \big)$ với một hằng số $c$. Viết $f = P_+f + P_-f$, trong đó $P_+ f$ có các lũy thừa $t^n$ với $n \ge 0$ và $P_- f$ có các lũy thừa còn lại, ta được
$$ \Phi^+ = \tfrac12 P_+ f + c , \qquad \Phi^- = \tfrac1t \big( {-\tfrac12} P_- f + c \big) , \qquad \varphi = \tfrac12 \Big( P_+ f + \frac{P_- f}{t} \Big) + c \Big( 1 - \frac1t \Big) . $$ {#eq:rhpr-example-solution}
Có nghiệm với mỗi $f$, với một hằng số tự do. Hàm $1 - \frac1t$ là một nghiệm của phương trình thuần nhất: $S \big( 1 - \frac1t \big) = 1 + \frac1t$, và $(1 + t)(1 - \frac1t) + (1 - t)(1 + \frac1t) = 0$.

Với $f(t) = t + \frac1t$, các nghiệm là $\varphi(t) = \frac12 \big( t + \frac{1}{t^2} \big) + c \big( 1 - \frac1t \big)$. @ex:siec-solvability tìm được cùng các nghiệm ấy từ các hệ số Fourier.
:::

Dạng đóng @eq:rhpr-closed cũng là một phương pháp số. Trên đường tròn, $S$ tác dụng lên $\frac fZ$ qua các hệ số Fourier của $\frac fZ$, vì $S$ giữ nguyên các hệ số có $n \ge 0$ và đổi dấu các hệ số còn lại.

::: algorithm alg:rhpr-dominant (Phương trình kỳ dị chính trên đường tròn)
Đầu vào: các hàm `a`, `b`, `f`, các hệ số `p` của đa thức $Q$, và số điểm $n$, là một lũy thừa của 2. Đầu ra: các giá trị của $\varphi$ tại $n$ điểm, và chỉ số. Đây là hàm `Dominant` của gói `examples/N24/rhp`.

```go file=examples/N24/rhp/rhp.go region=dominant
G := func(t complex128) complex128 { return (a(t) - b(t)) / (a(t) + b(t)) }
x := NewCanonical(G, n)
z := func(t complex128) complex128 { return (a(t) + b(t)) * x.Inside(t) }
c := Fourier(Sample(func(t complex128) complex128 { return f(t) / z(t) }, n))
phi := Sample(func(t complex128) complex128 {
    var q complex128
    for k := len(p) - 1; k >= 0; k-- {
        q = q*t + p[k]
    }
    s := Plus(c, t) + Minus(c, t) // S(f/Z)
    return (a(t)*f(t) - b(t)*z(t)*s + b(t)*z(t)*q) / (a(t)*a(t) - b(t)*b(t))
}, n)
return phi, x.Kappa
```
:::

Ta thử thuật toán với $a(t) = e^t + t^2$, $b(t) = e^t - t^2$ và $f(t) = \frac{1}{3/2 + \operatorname{Re} t}$. Ở đây $G(t) = t^2 e^{-t}$, nên $\kappa = 2$, và có hai hằng số tự do. Với $Q = 0$ và với $Q(t) = 1 - 2t$, ta thay các giá trị của $\varphi$ ứng với $n = 128$ vào phương trình. Công thức cầu phương của @alg:plem-singular tính $S\varphi$ từ các giá trị này, không dùng các hệ số Fourier. Trong cả hai trường hợp, sai số lớn nhất của phương trình nhỏ hơn $10^{-13}$.

## Ba số cùng mang tên chỉ số

Trong cuốn sách này, có ba số nguyên mang tên chỉ số, và chúng gặp nhau ở đây.

- *Chỉ số của một đường cong* đối với một điểm là $n(\Gamma, z)$ của N5 (@def:cint-index). Với một đường cong có chu kỳ $2\pi$ và với điểm 0, đó là số vòng quấn.
- *Chỉ số của hệ số* là $\kappa = \operatorname{wind} G$ của @def:rhpr-index. Với $G$ trơn, đó là chỉ số của đường cong kín $G \circ \gamma$ đối với 0.
- [[fredholm-index|Chỉ số của một toán tử Fredholm]] là $\operatorname{ind} A = \dim \ker A - \dim \operatorname{coker} A$ (@def:fred-index).

@thm:rhpr-dominant nói rằng số thứ hai và số thứ ba bằng nhau với $A = aI + bS$. Hai số đầu được định nghĩa bằng một đường cong, còn số thứ ba đếm các nghiệm. Vậy ta có thể đếm các nghiệm của một phương trình bằng cách nhìn vào hình vẽ của $G(\Gamma)$.

Dấu phụ thuộc vào vị trí của $G$. Toán tử ở vế trái là $aI + bS = (a + b)P_+ + (a - b)P_-$, và với $G = \frac{a - b}{a + b}$
$$ aI + bS = (a + b) \, (P_+ + G P_-) . $$ {#eq:rhpr-factor-operator}
Vậy $G$ đi với $P_-$, và chỉ số là $+\operatorname{wind} G$. Nếu hệ số đứng ở $P_+$, như trong $cP_+ + P_- = c \, (P_+ + \frac1c P_-)$, thì chỉ số là $-\operatorname{wind} c$. Trong Chương 11, hệ số $c$ đứng ở vị trí này, và chỉ số ở đó có dấu trừ.

Định lý đếm các nghiệm liên tục Hölder. @thm:siec-solvability tìm các nghiệm trong $L^2(\Gamma)$ và thêm toán tử $K$. Với $K = 0$ và dữ kiện liên tục Hölder, cả hai không gian cho cùng các nghiệm, vì khi đó mỗi nghiệm trong $L^2(\Gamma)$ đều liên tục Hölder (@prop:siec-regularity). Toán tử $K$ có thể làm thay đổi số chiều của hạt nhân và số điều kiện, nhưng không làm thay đổi hiệu của hai số này (@thm:siec-fredholm).

::: check chk:rhpr-dominant
1. Tìm $\kappa$ với $a(t) = t^2 + 1$ và $b(t) = t^2 - 1$ trên đường tròn đơn vị. Hàm $f$ phải thỏa mãn bao nhiêu điều kiện?
2. Xét $t\varphi + S\varphi = f$ trên đường tròn tâm 0 bán kính $\frac12$. Có nghiệm với mỗi $f$ không, và nghiệm có duy nhất không?
3. Vì sao không được phép có $a = b$ tại một điểm của $\Gamma$?
:::
