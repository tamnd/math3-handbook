---
title: "Định lý số nguyên tố với một số hạng sai số"
source: content/T3-analytic-number-theory/07-explicit-formula/06-anxf-error.md
source_hash: "746b0b04"
translator: agent
reviewed_by: ""
---

Một sóng $\frac{x^\rho}{\rho}$ có độ lớn $\frac{x^{\beta_\rho}}{|\rho|}$. Vì thế sai số $\psi(x) - x$ nhỏ nếu mọi $\beta_\rho$ đều ở xa $1$. Trước khi phát biểu định lý, ta xem vài độ lớn.

| $x$ | $\lvert \psi(x) - x \rvert$ | $x e^{-\sqrt{\log x}}$ | $\sqrt x \log^2 x$ |
| --- | --- | --- | --- |
| $10^3$ | $3.3$ | $72.2$ | $1509$ |
| $10^4$ | $13.4$ | $480.8$ | $8483$ |
| $10^5$ | $51.6$ | $3360.5$ | $41915$ |
| $10^6$ | $413.4$ | $24308.7$ | $190868$ |

Hàm trong cột thứ ba nhỏ hơn $\frac{x}{\log^A x}$ với mỗi $A$ và $x$ lớn, nhưng lớn hơn $x^{0.99}$ với mọi $x$ kể từ một điểm nào đó. Ta sẽ chứng minh một sai số có dạng này. Cột cuối ứng với giả thuyết Riemann. Với $x \le 10^6$, nó là cột lớn nhất, và chỉ từ khoảng $2.3 \cdot 10^9$ trở đi nó mới nhỏ hơn cột thứ ba (@fig:anxf-error). Sai số thật nhỏ hơn cả hai rất nhiều.

::: figure fig:anxf-error {fig=t3-anxf-error width=0.85}
Giá trị lớn nhất của $|\psi(y) - y|$ với $10 \le y \le x$ (đường bậc thang), $x e^{-\sqrt{\log x}}$ (nét đứt) và $\sqrt x \log^2 x$ (chấm chấm) trên các trục lôgarit. Ở đây hai cận có hằng số $1$, và ta không chứng minh điều đó.
:::

## Từ một miền tới một sai số

Mệnh đề tiếp theo là một cỗ máy: ta đưa vào một miền không chứa không điểm, và nhận được một số hạng sai số.

::: proposition prop:anxf-region-to-error (Từ một miền không chứa không điểm tới một số hạng sai số)
1. Cho $x \ge 2$, $2 \le T \le x$ và $\eta \ge 0$. Nếu mọi không điểm không tầm thường với $|\gamma_\rho| \le T$ đều có $\beta_\rho \le 1 - \eta$, thì với một hằng số tuyệt đối,
$$ \psi(x) = x + O\Big( \Big( x^{1 - \eta} + \frac xT \Big) \log^2 x \Big) . $$ {#eq:anxf-region-to-error}
2. Cho $c > 0$ và $\alpha > 0$ sao cho mọi không điểm không tầm thường thỏa mãn $\beta_\rho \le 1 - \frac{c}{(\log |\gamma_\rho|)^\alpha}$. Khi đó với mỗi số dương $c' < c^{1/(1 + \alpha)}$ và mọi $x \ge 2$,
$$ \psi(x) = x + O\big( x \exp( - c' (\log x)^{1/(1 + \alpha)} ) \big) , $$ {#eq:anxf-region-power}
với một hằng số chỉ phụ thuộc vào $c$, $c'$ và $\alpha$.
:::

::: proof
*Phần 1.* Ta ước lượng tổng trong @eq:anxf-short. Mỗi số hạng không vượt quá $\frac{x^{1 - \eta}}{|\gamma_\rho|}$. Theo @lem:anxf-unit-interval, có $O(\log n)$ không điểm với $n \le |\gamma_\rho| < n + 1$, và theo @prop:anzf-no-low-zero, không có không điểm nào với $|\gamma_\rho| \le 14$. Vậy
$$ \sum_{|\gamma_\rho| \le T} \frac{1}{|\gamma_\rho|} = O\Big( \sum_{2 \le n \le T} \frac{\log n}{n} \Big) = O(\log^2 T) . $$ {#eq:anxf-inverse-heights}

*Phần 2.* Với một cận $T$ cho các độ cao, phần 1 đúng với $\eta = \frac{c}{(\log T)^\alpha}$. Khi $T$ lớn hơn, $\frac xT$ nhỏ hơn, nhưng $x^{-\eta}$ lại lớn hơn. Lựa chọn tốt nhất làm cho hai đại lượng này cân bằng: $\log T = \eta \log x = \frac{c \log x}{(\log T)^\alpha}$, tức là $\log T = (c \log x)^{1/(1 + \alpha)}$. Với $x \ge x_0$, trong đó $x_0$ phụ thuộc vào $c$ và $\alpha$, lựa chọn này cho $2 \le T \le x$ và
$$ \psi(x) = x + O\big( x \log^2 x \, \exp( - (c \log x)^{1/(1 + \alpha)} ) \big) . $$
Vì $c' < c^{1/(1 + \alpha)}$, thừa số $\log^2 x$ được hấp thụ vào hàm mũ. Với $2 \le x \le x_0$, cả hai vế đều bị chặn, và chỉ cần một hằng số lớn hơn.
:::

::: theorem thm:anxf-prime-number-error (Định lý số nguyên tố với một số hạng sai số)
Có một hằng số $c > 0$ sao cho với $x \ge 2$,
$$ \psi(x) = x + O\big( x e^{-c \sqrt{\log x}} \big) , \qquad \pi(x) = \operatorname{li}(x) + O\big( x e^{-c \sqrt{\log x}} \big) , \qquad M(x) = O\big( x e^{-c \sqrt{\log x}} \big) , $$ {#eq:anxf-prime-number-error}
trong đó $M(x) = \sum_{n \le x} \mu(n)$. Ta có thể tính được hằng số $c$ và các hằng số trong các số hạng sai số.
:::

::: proof
*Hàm $\psi$.* Theo @thm:anzr-zeta, có một số $c_0 > 0$ tính được với $\beta_\rho \le 1 - \frac{c_0}{\log(|\gamma_\rho| + 2)}$. Mọi không điểm đều có $|\gamma_\rho| > 14$, nên $\log(|\gamma_\rho| + 2) \le 2 \log|\gamma_\rho|$. Phần 2 của @prop:anxf-region-to-error với $\alpha = 1$ và $\frac{c_0}{2}$ cho khẳng định với mỗi $c < \sqrt{c_0/2}$. Ta chọn một $c$ như vậy với $c \le \frac12$.

*Hàm $\pi$.* Ta áp dụng @prop:anpt-transfer với $E(x) = x e^{-c \sqrt{\log x}}$. Hàm $\sqrt t \, e^{-c \sqrt{\log t}}$ tăng khi $\log t \ge c^2$, nên nó tăng với mọi $t \ge 2$. Do đó $\frac{E(t)}{t} \le \sqrt{\frac xt} \, e^{-c \sqrt{\log x}}$ với $2 \le t \le x$, và
$$ \int_2^x \frac{E(t)}{t \log^2 t} \, dt \le \frac{\sqrt x \, e^{-c \sqrt{\log x}}}{\log^2 2} \int_2^x \frac{dt}{\sqrt t} = O\big( x e^{-c \sqrt{\log x}} \big) . $$
Số hạng $\frac{E(x) + \sqrt x}{\log x}$ cũng là $O(E(x))$.

*Hàm $M$.* Chuỗi Dirichlet của $\mu(n)$ là $\frac{1}{\zeta(s)}$. Các cực điểm của nó là các không điểm của $\zeta(s)$, nhưng ta không biết các thặng dư, vì $\zeta'(\rho)$ có thể nhỏ. Vì thế ta không dịch tích phân qua các không điểm. Ta dùng công thức Perron và chỉ dịch tích phân tới mép trái của miền không chứa không điểm, nơi @prop:anzr-bounds chặn $\frac{1}{\zeta(s)}$. Không có cực điểm tại $s = 1$, nên không có số hạng chính. Các chi tiết ở trong @exr:anxf-mobius-error.
:::

Với $c_0 = \frac{1}{4100}$ từ Chương 6, hằng số $c$ khoảng $0.011$. Khi đó với $x = 10^6$, thừa số $e^{-c \sqrt{\log x}}$ là $0.96$, và nó không cho thông tin gì. Định lý nói về dạng của sai số khi $x \to \infty$. Khi $x$ đủ lớn, sai số nhỏ hơn $\frac{x}{\log^A x}$ với mọi $A$. Chứng minh trong Chương 3 không cho số hạng sai số nào cả.

Miền lớn hơn của Vinogradov và Korobov, mà Chương 6 phát biểu nhưng không chứng minh, có độ rộng $\frac{c}{(\log t)^{2/3} (\log\log t)^{1/3}}$. Vì thế ta có thể áp dụng phần 2 của mệnh đề với mỗi $\alpha > \frac23$, và nó cho số mũ $\frac{1}{1 + \alpha}$. Số mũ này có thể là mọi số dương nhỏ hơn $\frac35$. Kết quả đã biết là $x \exp\big( -c (\log x)^{3/5} (\log\log x)^{-1/5} \big)$.

::: check chk:anxf-error
1. Phần 2 của @prop:anxf-region-to-error cho số hạng sai số nào khi $\alpha = \frac12$?
2. Giả sử mọi không điểm đều có $\beta_\rho \le 0.9$. Bạn chọn $T$ nào trong phần 1, và bạn được sai số nào?
3. Vì sao $T = x$ là một lựa chọn tồi nếu ta chỉ biết miền cổ điển không chứa không điểm?
:::
