---
title: "Định lý Siegel và Walfisz"
source: content/T3-analytic-number-theory/08-siegel-walfisz/06-ansg-siegel-walfisz.md
source_hash: "9dec7674"
translator: agent
reviewed_by: ""
---

## Cận tốt hơn cho ta điều gì

Cho $\log x = 10^4$ và $q = \log^4 x = 10^{16}$, và giả sử có một không điểm $\beta_1$ modulo $q$. Số hạng của nó bằng $e^{-(1 - \beta_1) \log x}$ nhân với phần chia. Ta bỏ qua mọi hằng số và mọi lôgarit của $q$. Với $1 - \beta_1 = q^{-1/2}$, số mũ này là $-0.0001$, và số hạng xấu lớn bằng phần chia. Với $1 - \beta_1 = q^{-1/16}$, số mũ là $-1000$.

Với định lý Siegel, ta có thể chọn số mũ $\varepsilon$ sau $A$. Với $q = (\log x)^A$ và $\varepsilon = \frac{1}{4A}$, số hạng xấu vào khoảng $e^{-(\log x)^{3/4}}$, nhỏ hơn số hạng sai số mà ta đã có.

## Định lý

::: theorem thm:ansg-siegel-walfisz (Siegel và Walfisz)
Cho $\kappa$ là hằng số của @eq:ansg-kappa, và cho $A > 0$. Với mọi $x \ge 3$, $1 \le q \le (\log x)^A$ và $\gcd(a, q) = 1$
$$ \psi(x; q, a) = \frac{x}{\varphi(q)} + O_A\big( x e^{-\kappa \sqrt{\log x}} \big) . $$ {#eq:ansg-siegel-walfisz}
Điều này cũng đúng cho $\theta(x; q, a)$, và
$$ \pi(x; q, a) = \frac{\operatorname{li}(x)}{\varphi(q)} + O_A\big( x e^{-\kappa \sqrt{\log x}} \big) . $$ {#eq:ansg-siegel-walfisz-pi}
Các hằng số trong các số hạng sai số chỉ phụ thuộc vào $A$. Với $A \ge 1$, chứng minh này không cho cách nào để tính chúng.
:::

::: proof
*Chỉ cần xét $x$ lớn.* Có một $x_0(A)$ sao cho $(\log x)^A \le e^{\sqrt{\log x}}$ với mọi $x \ge x_0(A)$. Với $3 \le x < x_0(A)$, cả hai vế của @eq:ansg-siegel-walfisz đều bị chặn, và một hằng số lớn là đủ. Cho $x \ge x_0(A)$. Khi đó ta có thể dùng @thm:ansg-exceptional.

*Khi không có không điểm ngoại lệ*, khẳng định là @eq:ansg-no-exception, và hằng số thậm chí không phụ thuộc vào $A$.

*Khi có một không điểm ngoại lệ $\beta_1$*, ta phải chặn số hạng thứ hai của @eq:ansg-exceptional. Vì $\beta_1 > \frac12$, số hạng này không vượt quá $2 x^{\beta_1}$. Theo @cor:ansg-zero với $\varepsilon = \frac{1}{4A}$, có một $C = C(\varepsilon) > 0$ với
$$ (1 - \beta_1) \log x \ge C q^{-\varepsilon} \log x \ge C (\log x)^{3/4} . $$
Đặt $u = (\log x)^{1/4}$. Hàm $\kappa u^2 - C u^3$ của $u > 0$ lớn nhất tại $u = \frac{2\kappa}{3C}$, và giá trị của nó tại đó là $\frac{4 \kappa^3}{27 C^2}$. Vậy
$$ 2 x^{\beta_1} \le 2 x e^{-C (\log x)^{3/4}} \le 2 \exp\Big( \frac{4 \kappa^3}{27 C^2} \Big) \, x e^{-\kappa \sqrt{\log x}} . $$ {#eq:ansg-bad-term-small}

*Các hàm $\theta$ và $\pi$.* Hiệu $\psi(x; q, a) - \theta(x; q, a)$ không vượt quá tổng của $\log p$ theo các lũy thừa $p^k \le x$ với $k \ge 2$. Tổng này là $O(\sqrt x \log x)$. Với $\pi$, ta dùng phép lấy tổng từng phần, và có một khó khăn: với $t$ nhỏ, môđun $q$ có thể lớn hơn $(\log t)^A$, nên không áp dụng được phần thứ nhất. Với $t \ge \sqrt x$, ta áp dụng được nó với $A + 1$ thay cho $A$, còn các $t$ nhỏ hơn chỉ thêm $O(\sqrt x)$. @exr:ansg-pi-form hỏi các chi tiết.
:::

Đây là **định lý Siegel-Walfisz**. Trước hết $A$ được cố định, rồi $x$ mới tăng: định lý không nói gì về $q = e^{\sqrt{\log x}}$. Hằng số $\kappa$ là như nhau với mọi $A$, và ta có thể tính được nó. Mọi điều chưa biết đều nằm trong hằng số của $O_A$, vì chứng minh không nói $C$ nhỏ đến mức nào trong @eq:ansg-bad-term-small.

*Phần hữu hiệu.* Với $A < 1$, ta có thể dùng @prop:anzr-effective thay cho @cor:ansg-zero. Khi đó $(1 - \beta_1) \log x$ ít nhất là một hằng số nhân với $\frac{(\log x)^{1 - A/2}}{(\log \log x)^3}$, và số này lớn hơn $\kappa \sqrt{\log x}$ với mọi $x$ đủ lớn. Vậy với $A < 1$, ta có thể tính được mọi hằng số. Với $1 \le A < 2$, cùng lập luận đó cho một định lý hữu hiệu với một sai số lớn hơn, chẳng hạn $x \exp( -(\log x)^\delta )$ với một $\delta < 1 - \frac A2$ cố định.

## Hàm Möbius trong cấp số cộng

::: corollary cor:ansg-mobius (Hàm Möbius với một đặc trưng)
Cho $A > 0$. Với mọi $x \ge 3$, mọi $q \le (\log x)^A$ và mọi đặc trưng $\chi$ modulo $q$, kể cả đặc trưng chính,
$$ \sum_{n \le x} \mu(n) \chi(n) = O_A\big( x e^{-\kappa \sqrt{\log x}} \big) . $$ {#eq:ansg-mobius}
Với $\gcd(a, q) = 1$, tổng của $\mu(n)$ theo các $n \le x$ với $n \equiv a \pmod q$ có cùng cận đó. Với $A \ge 1$, chứng minh này không cho cách nào để tính các hằng số.
:::

*Kế hoạch.* Khẳng định thứ hai suy ra từ khẳng định thứ nhất nhờ tính trực giao. Cho $\chi \neq \chi_0$, $L = \log x$ và $T = e^{\sqrt L}$. Công thức Perron cho một tích phân của $\frac{x^s}{s \, L(s, \chi)}$, và ta dời nó tới $\sigma_1 = 1 - \frac{c}{2 \log(q(T + 2))}$. Trên các cạnh mới, @prop:anzr-bounds-l chặn $\frac{1}{L(s, \chi)}$ bởi $O(\sqrt L)$, miễn là $s$ không gần một không điểm ngoại lệ $\beta_1$. Ở đây định lý Siegel lại tham gia. Với $x$ lớn, nó cho $1 - \beta_1 \ge C L^{-1/4}$, trong khi $1 - \sigma_1$ chỉ có độ lớn $L^{-1/2}$. Vậy $\beta_1$ nằm xa về bên trái của đường thẳng mới, và ta không phải đi qua cực điểm nào. Với $\chi_0$ và với $q = 1$, ta dùng cận của $M(x)$ từ Chương 7. Các chi tiết có trong @exr:ansg-mobius.

::: check chk:ansg-siegel-walfisz
1. @thm:ansg-siegel-walfisz nói gì với $q = 1$? Khi đó hằng số của nó có hữu hiệu không?
2. Chứng minh hỏng ở đâu nếu ta dùng @prop:anzr-effective với $A = 3$?
3. Cho $q \le (\log x)^A$. Vì sao khi $x$ lớn, sai số trong @eq:ansg-siegel-walfisz nhỏ hơn mọi phần cố định của phần chia $\frac{x}{\varphi(q)}$?
:::
