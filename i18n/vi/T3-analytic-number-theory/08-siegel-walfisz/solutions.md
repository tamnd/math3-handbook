---
title: "Lời giải"
source: content/T3-analytic-number-theory/08-siegel-walfisz/solutions.md
source_hash: "92b28068"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ansg-opening
1. Ta có $\log x = 230.26$, nên $\log^2 x = 53019$ và $e^{\sqrt{\log x}} = e^{15.17} \approx 3.9 \cdot 10^6$. Ở đây thứ tự của hai hàm là thứ tự ứng với $x$ lớn.
2. Với $q = x$, mỗi lớp chứa đúng một số $n \le x$. Vậy $\psi(x; q, a) = \Lambda(n)$ bằng $0$ với hầu hết các lớp và là một lôgarit với các lớp khác. Nó không thể gần cùng một phần chia với mọi lớp.
:::

::: answer chk:ansg-exceptional-term
1. Tổng của $\chi_1(a)$ theo các lớp là $0$, vì $\chi_1 \neq \chi_0$. Vậy các số hạng xấu triệt tiêu nhau, và tổng của các số hạng chính là $x$.
2. Chúng đến từ các thừa số $1 - \chi^*(p) p^{-s}$. Chứng minh không dùng chúng như các không điểm. Phần của chúng trong $\psi(x, \chi)$ nằm trong số hạng thêm vào $O(\log q \log x)$ của @eq:anxf-imprimitive.
3. Ta cần $(1 - \beta_1) \log x = \log 10$, nên $x = 10^{1/(1 - \beta_1)}$. Với $\beta_1 = 0.99$, số này là $10^{100}$.
:::

::: answer chk:ansg-siegel
1. Khi đó $\chi_1 \chi = \chi_1^2$ là đặc trưng chính, và $L(s, \chi_1^2)$ có một cực điểm tại $1$. Tích có một cực điểm kép tại đó, và @lem:ansg-disc không áp dụng được.
2. Không. Mọi lựa chọn cố định không phụ thuộc vào $\chi$ đều cho một hằng số. Môđun nhỏ nhất chỉ làm cho lựa chọn được xác định.
3. Hệ số $\chi_1(p) + \chi_2(p) + \chi_1 \chi_2(p)$ của tích có thể bằng $-1$, nên không phải mọi hệ số đều $\ge 0$. Hơn nữa, không có cực điểm nào tại $1$, nên $\lambda$ không xuất hiện.
:::

::: answer chk:ansg-ineffective
1. Chẳng hạn “$2^n > n^2$ với mọi $n \ge n_0$”. Ta tìm được $n_0 = 5$ bằng cách kiểm tra $n = 5$ rồi dùng quy nạp. Vậy chính chứng minh cho con số đó.
2. Với $\varepsilon \ge \frac14$. Khi đó $\delta \ge \frac{1}{96}$, không điểm này nằm trong $[1 - \delta, 1)$, và trường hợp 2 có các số $q_1$ và $\beta_1$ đã biết. Với $\varepsilon$ nhỏ hơn, không điểm này có thể nằm ngoài khoảng.
3. Không. Định lý cho phép một ngoại lệ, và nó không nói rằng $\chi_{-163}$ không phải là ngoại lệ đó. Nhưng ta biết trực tiếp giá trị $L(1, \chi_{-163}) = 0.2461$.
:::

::: answer chk:ansg-zero
1. Theo @eq:ansg-value-from-zero, $1 - \beta \ge \frac{1}{30 \log^3 q}$ nếu $1 - \beta \le \frac{1}{\log q}$. Với các không điểm khác, $1 - \beta$ còn lớn hơn nữa.
2. Bước này cần $L(1 - \eta, \chi) > 0$. Ta biết $L(1, \chi) > 0$, và dấu không đổi nếu không có không điểm nào ở giữa. Nếu có một không điểm ở giữa, $L(1 - \eta, \chi)$ có thể âm, và khi đó tích với $\zeta(1 - \eta)$ là dương.
:::

::: answer chk:ansg-siegel-walfisz
1. Đó là $\psi(x) = x + O(x e^{-\kappa \sqrt{\log x}})$, tức là định lý số nguyên tố với một số hạng sai số. Modulo $1$ không có không điểm ngoại lệ nào, nên với $q = 1$ ta tính được hằng số.
2. Với $q = (\log x)^3$, cận hữu hiệu chỉ cho $(1 - \beta_1) \log x \ge \frac{c_1 (\log x)^{-1/2}}{27 (\log \log x)^3}$. Vế phải tiến tới $0$, nên $x^{\beta_1 - 1}$ không nhất thiết nhỏ.
3. Thương của sai số và phần chia không vượt quá một hằng số nhân với $(\log x)^A e^{-\kappa \sqrt{\log x}}$, và số này tiến tới $0$.
:::

::: answer chk:ansg-class-number
1. Từ $a \le \sqrt 5$ ta được $a \le 2$, và $b$ là số lẻ. Vậy $b = \pm 1$ và $ac = 4$. Các dạng là $(1, 1, 4)$ và $(2, 1, 2)$. Bộ ba $(2, -1, 2)$ không rút gọn, vì $a = c$ và $b < 0$. Vậy $h(-15) = 2$.
2. Từ $1 \ge \frac{1}{10} |D|^{1/4}$ ta được $|D| \le 10^4$.
3. Ta có $\lfloor 2 \sqrt p \rfloor \le 2 \sqrt p < p + 1$, vì $(\sqrt p - 1)^2 > 0$. Vậy mỗi thừa số là dương.
:::

::: answer chk:ansg-applications
1. Các số nguyên tố nhỏ hơn $30$ cho $28$, $27$, $25$, $23$, $19$, $17$, $13$, $11$, $7$, $1$. Ba số đầu có ước chính phương. Vậy có $7$ cách: $30 = 7 + 23 = 11 + 19 = 13 + 17 = 17 + 13 = 19 + 11 = 23 + 7 = 29 + 1$. Số hạng chính là $0.944731 \cdot 11.98 = 11.3$. Với một $n$ nhỏ như vậy, hai số chưa gần nhau.
2. Định lý cần một môđun $d^2$ không vượt quá một lũy thừa cố định của $\log n$. Với $d$ gần $\sqrt n$, môđun gần bằng $n$.
3. Với $\varepsilon > \frac12$, số mũ $A = \frac1\varepsilon$ nhỏ hơn $2$. Mục 8.6 có một định lý hữu hiệu cho phạm vi này, với một sai số như $x \exp(-(\log x)^\delta)$. Với $x$ lớn, sai số này vẫn nhỏ hơn $\frac xq$.
:::

::: answer chk:ansg-computing
1. Với $a = 1$, các bộ ba là $(1, 0, 1)$, $(1, 0, 2)$, $(1, 1, 1)$ và $(1, 1, 2)$ với $n = 4, 8, 3, 7$. Với $a = 2$, ta có $n \ge 12$. Vậy $h(-3) = h(-4) = h(-7) = h(-8) = 1$.
2. Với $b \le a \le c$, ta có $n = 4ac - b^2 \ge 4a^2 - a^2 = 3a^2$.
3. Ta có $\frac{\sqrt{991027}}{\pi} = 316.9$, nên số lớp vào khoảng $317$.
:::

## Bài tập

::: solution exr:ansg-range
Ta có $\log^2 x = 530.19$, nên môđun lớn nhất là $q = 530$. Môđun $1000$ cần $\log x \ge \sqrt{1000} = 31.62$, tức là $x \ge 5.42 \cdot 10^{13}$.
:::

::: solution exr:ansg-upper-l-one
Tổng của $q$ số hạng đầu không vượt quá $\sum_{n \le q} \frac1n \le \log q + 1$. Theo @eq:anch-l-tail với $s = 1$ và $x = q$, phần còn lại không vượt quá $q \cdot \frac1q = 1$.
:::

::: solution exr:ansg-small-class-numbers
Theo @eq:ansg-class-formula, $h(D) = \frac{\sqrt{|D|}}{\pi} L(1, \chi_D)$. Điều này cho $0.84217 \cdot 1.187410 = 1.0000$, $1.23281 \cdot 1.622311 = 2.0000$ và $1.52656 \cdot 1.965202 = 3.0000$. Vậy các số lớp là $1$, $2$ và $3$.
:::

::: solution exr:ansg-two-cases
*Trường hợp 1:* $a$ là hữu tỉ. Khi đó $u = v = \sqrt 2$ là một cặp như vậy. *Trường hợp 2:* $a$ là vô tỉ. Khi đó $u = a$ và $v = \sqrt 2$ là một cặp như vậy, vì $a^{\sqrt 2} = \sqrt 2^{\, 2} = 2$.

Chứng minh không nói trường hợp nào là đúng. Vậy nó cho hai ứng viên mà không cho một cặp nào. Đây cũng chính là tình huống trong định lý Siegel. (Ở đây, nhờ một định lý khó hơn nhiều, ngày nay người ta biết rằng $a$ là vô tỉ.)
:::

::: solution exr:ansg-local-factors
Đặt $u = p^{-s}$, $e_1 = \chi_1(p)$ và $e_2 = \chi_2(p)$. Thừa số của $p$ trong tích Euler của $F$ là
$$ \sum_{k \ge 0} b(p^k) u^k = \frac{1}{(1 - u)(1 - e_1 u)(1 - e_2 u)(1 - e_1 e_2 u)} . $$

- Với $e_1 = e_2 = 1$, thừa số là $(1 - u)^{-4}$, và $b(p^k) = \binom{k + 3}{3}$.
- Nếu $e_1, e_2 \in \{1, -1\}$ không cùng bằng $1$, thì trong bốn số $1, e_1, e_2, e_1 e_2$ có hai số bằng $1$ và hai số bằng $-1$. Thừa số là $(1 - u^2)^{-2}$. Vậy $b(p^k) = \frac k2 + 1$ với $k$ chẵn, và $b(p^k) = 0$ với $k$ lẻ.
- Nếu một trong hai số bằng $0$ và số kia bằng $1$, thì thừa số là $(1 - u)^{-2}$, và $b(p^k) = k + 1$.
- Nếu một trong hai số bằng $0$ và số kia bằng $-1$, thì thừa số là $(1 - u^2)^{-1}$. Khi đó $b(p^k)$ bằng $1$ với $k$ chẵn và bằng $0$ với $k$ lẻ.
- Với $e_1 = e_2 = 0$, thừa số là $(1 - u)^{-1}$, và $b(p^k) = 1$.

Mọi số này đều $\ge 0$. Tích của bốn tích Euler hội tụ tuyệt đối, nên $b$ là hàm nhân tính, và $b(n) \ge 0$ với mọi $n$, trong đó $b(1) = 1$. Với $D = -3$ và $D = -4$, số nguyên tố $5$ có $e_1 = -1$ và $e_2 = 1$, nên $b(5) = 0$ và $b(25) = 2$.
:::

::: solution exr:ansg-way-back
Đặt $\eta = \min\big( \frac C2 q^{-\varepsilon}, \frac18 \big)$. Mỗi không điểm thực thỏa mãn $\beta \le 1 - C q^{-\varepsilon} < 1 - \eta$. Vậy $L(s, \chi)$ không có không điểm nào với $1 - \eta \le s \le 1$, và nó dương tại $1$, nên $L(1 - \eta, \chi) > 0$. Vì $\zeta(1 - \eta) < 0$, vế trái của @eq:ansg-two-below là âm tại $s = 1 - \eta$. Do đó
$$ L(1, \chi) \ge \frac \eta2 \, (256 \, q)^{-6 \eta} . $$
Ta có $256^{-6\eta} \ge 256^{-3/4} = \frac{1}{64}$. Hàm $q^{-\varepsilon} \log q$ không vượt quá $\frac{1}{e \varepsilon}$, nên $6 \eta \log q \le \frac{3C}{e\varepsilon} \le \frac{3}{e \varepsilon}$. Ngoài ra, $\eta \ge \frac C8 q^{-\varepsilon}$. Kết hợp lại,
$$ L(1, \chi) \ge \frac{C}{1024} \, e^{-3/(e\varepsilon)} \, q^{-\varepsilon} . $$
Nếu ta tính được $C$, thì ta cũng tính được hằng số này.
:::

::: solution exr:ansg-pi-form
Đặt $L = \log x$. Với $L < 2^{A + 1} + 2$, cả hai vế bị chặn bởi một hằng số phụ thuộc vào $A$. Vậy cho $L \ge 2^{A + 1} + 2$ và $q \le L^A$. Phép lấy tổng từng phần cho
$$ \pi(x; q, a) = \frac{\theta(x; q, a)}{\log x} + \int_2^x \frac{\theta(t; q, a)}{t \log^2 t} \, dt . $$

*Phạm vi của $t$.* Với $\sqrt x \le t \le x$, ta có $\log t \ge \frac L2 \ge 2^A$. Vậy $q \le L^A \le 2^A (\log t)^A \le (\log t)^{A + 1}$. Theo công thức của $\theta$ với $A + 1$ thay cho $A$, ta có $\theta(t; q, a) = \frac{t}{\varphi(q)} + O_A\big( t e^{-\kappa \sqrt{\log t}} \big)$. Hằng số $\kappa$ là như nhau với $A$ và $A + 1$.

*Khi $t$ nhỏ.* Với $2 \le t \le \sqrt x$, cả $\theta(t; q, a)$ và $\frac{t}{\varphi(q)}$ đều là $O(t)$. Vậy phần này của tích phân, với hàm nào trong hai hàm đó cũng vậy, là $O\big( \int_2^{\sqrt x} \frac{dt}{\log^2 t} \big) = O(\sqrt x)$.

*Sai số khi $t$ lớn.* Nó không vượt quá một hằng số nhân với $\int_{\sqrt x}^x e^{-\kappa \sqrt{\log t}} \, dt$. Hàm $\sqrt t \, e^{-\kappa \sqrt{\log t}}$ tăng ở đó: lôgarit của nó là $\frac v2 - \kappa \sqrt v$ với $v = \log t \ge 1$, và đạo hàm $\frac12 - \frac{\kappa}{2 \sqrt v}$ là dương. Vậy
$$ \int_{\sqrt x}^x e^{-\kappa \sqrt{\log t}} \, dt \le \sqrt x \, e^{-\kappa \sqrt L} \int_0^x \frac{dt}{\sqrt t} = 2 x e^{-\kappa \sqrt L} . $$

*Số hạng chính.* Ta còn lại $\frac{1}{\varphi(q)} \big( \frac{x}{\log x} + \int_2^x \frac{dt}{\log^2 t} \big)$. Tích phân từng phần cho thấy dấu ngoặc là $\operatorname{li}(x) + \frac{2}{\log 2}$. Sai số $O(\sqrt x)$ không vượt quá một hằng số nhân với $x e^{-\kappa \sqrt L}$. Điều này chứng minh công thức.
:::

::: solution exr:ansg-mobius
Đặt $L = \log x$, $T = e^{\sqrt L}$ và cho $q \le L^A$. Ta có thể giả sử $x$ lớn, trong đó “lớn” phụ thuộc vào $A$. Với các $x$ khác, tổng này bị chặn. Khi đó $\log(q(T + 2)) \le A \log L + \sqrt L + \log 2 \le 2 \sqrt L$.

*Tích phân khi $\chi \neq \chi_0$.* Chuỗi $\frac{1}{L(s, \chi)} = \sum \mu(n) \chi(n) n^{-s}$ hội tụ tuyệt đối với $\sigma > 1$. Đặt $b = 1 + \frac1L$. Các hệ số có giá trị tuyệt đối không vượt quá $1$. Vậy sai số của @exr:anxf-perron-mobius ở đây cũng như vậy, với một hằng số tuyệt đối:
$$ \sum_{n \le x} \mu(n) \chi(n) = \frac{1}{2\pi i} \int_{b - iT}^{b + iT} \frac{x^s}{s \, L(s, \chi)} \, ds + O\Big( \frac{x L}{T} + 1 \Big) . $$

*Đường thẳng mới.* Đặt $\sigma_1 = 1 - \frac{c}{2 \log(q (T + 2))}$. Với $|t| \le T$ và $\sigma \ge \sigma_1$, số $s$ nằm trong miền của @prop:anzr-bounds-l. Trong miền này, $L(s, \chi)$ có nhiều nhất một không điểm, đó là một không điểm ngoại lệ $\beta_1$. Nếu có không điểm này, @cor:ansg-zero với $\varepsilon = \frac{1}{4A}$ cho $1 - \beta_1 \ge C L^{-1/4}$. Mặt khác, $\log(q(T + 2)) \ge \sqrt L$, nên $1 - \sigma_1 \le \frac{c}{2 \sqrt L}$. Với $x$ lớn, ta được
$$ \sigma_1 - \beta_1 \ge C L^{-1/4} - \frac{c}{2 \sqrt L} \ge \frac{c}{2 \sqrt L} . $$
Vậy $\frac{x^s}{s \, L(s, \chi)}$ chỉnh hình với $\sigma_1 \le \sigma \le b$, $|t| \le T$. Trong cả hai phần của mệnh đề,
$$ \frac{1}{L(s, \chi)} = O\Big( \log(q (T + 2)) + \frac{1}{\sigma_1 - \beta_1} \Big) = O(\sqrt L) , $$
trong đó phân số thứ hai chỉ có mặt nếu $\beta_1$ tồn tại.

*Ba cạnh.* Các cạnh nằm ngang cho $O\big( \frac{x \sqrt L}{T} \big)$. Trên cạnh trái, $\int_{-T}^T \frac{dt}{|\sigma_1 + it|} = O(\sqrt L)$, nên cạnh này cho $O(x^{\sigma_1} L)$. Ở đây
$$ x^{\sigma_1} = x \exp\Big( - \frac{c L}{2 \log(q (T + 2))} \Big) \le x e^{-\frac c4 \sqrt L} . $$
Vì $\kappa \le \frac c8$ và $\kappa \le \frac14$, mọi thừa số $L$ được hấp thụ vào hàm mũ, và tổng là $O_A(x e^{-\kappa \sqrt L})$.

*Đặc trưng chính.* Với $\sigma > 1$
$$ \frac{1}{L(s, \chi_0)} = \frac{1}{\zeta(s)} \prod_{p \mid q} \frac{1}{1 - p^{-s}} = \sum_{m = 1}^\infty \frac{\mu(m)}{m^s} \cdot \sum_{d \in \mathcal{D}} \frac{1}{d^s} , $$
trong đó $\mathcal{D}$ là tập các số $d \ge 1$ mà mọi ước nguyên tố đều chia hết $q$. Vậy
$$ \sum_{n \le x} \mu(n) \chi_0(n) = \sum_{d \in \mathcal{D}, \, d \le x} M\Big( \frac xd \Big) . $$
Cho $d \le e^{\sqrt L}$. Khi đó $\log \frac xd \ge L - \sqrt L \ge (\sqrt L - 1)^2$, và theo @thm:anxf-prime-number-error, $M(\frac xd) = O\big( \frac xd e^{-\kappa_0 (\sqrt L - 1)} \big)$. Tổng của $\frac1d$ trên $\mathcal{D}$ là $\prod_{p \mid q} \frac{p}{p - 1}$. Ước nguyên tố thứ $i$ ít nhất là $i + 1$, nên tích này không vượt quá $1 + \omega$, trong đó $\omega$ là số ước nguyên tố của $q$, và $\omega = O(\log 2q)$. Các $d$ này cho $O\big( x \log(2q) e^{-\kappa_0 \sqrt L} \big)$.

Với $d > e^{\sqrt L}$, ta dùng $|M(\frac xd)| \le \frac xd$ và $\frac1d \le e^{-\frac12 \sqrt L} d^{-1/2}$. Tổng của $d^{-1/2}$ trên $\mathcal{D}$ là $\prod_{p \mid q} (1 - p^{-1/2})^{-1} \le 4^\omega \le q^2$. Vậy các $d$ này cho không quá $x q^2 e^{-\frac12 \sqrt L}$. Vì $q \le L^A$, $\kappa \le \frac{\kappa_0}{2}$ và $\kappa \le \frac14$, cả hai phần đều là $O_A(x e^{-\kappa \sqrt L})$. Với $q = 1$, chỉ có $d = 1$ xuất hiện, và tổng là $M(x)$.

*Các lớp.* Theo @eq:anch-orthogonality-chi, tổng của $\mu(n)$ trên lớp $a$ là $\frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \sum_{n \le x} \mu(n) \chi(n)$. Đây là một trung bình của $\varphi(q)$ tổng có cùng một cận.
:::

::: solution exr:ansg-cubefree
Nếu $m$ không có ước lập phương thì $\sum_{d^3 \mid m} \mu(d) = 1$, và nếu có thì tổng này là $0$. Cho $R_3(n)$ là số cách viết. Chứng minh của @thm:ansg-prime-squarefree vẫn dùng được với $d^3$ thay cho $d^2$. Đặt $y = (\log n)^A$. Với $d > y$, có nhiều nhất $\frac{n}{d^3}$ số $m < n$ với $d^3 \mid m$, tổng cộng là $O\big( \frac{n}{y^2} \big)$. Với $d \le y$, môđun $d^3$ không vượt quá $(\log n)^{3A}$. Vì $\varphi(d^3) = d^2 \varphi(d)$, phần đuôi của tổng các $\frac{\mu(d)}{\varphi(d^3)}$ là $O(\frac1y)$. Vậy với mỗi $A \ge 1$
$$ R_3(n) = \operatorname{li}(n) \prod_{p \nmid n} \Big( 1 - \frac{1}{p^2 (p - 1)} \Big) + O_A\Big( \frac{n}{(\log n)^A} \Big) . $$
Với $n = 10^6$, tích chạy trên $p \neq 2, 5$ và bằng $0.939396$. Số hạng chính là $73861.4$, và số đếm được $73735$ nhỏ hơn nó $0.17$ phần trăm. Tích theo mọi số nguyên tố là $0.697501$, nên mọi $n$ lớn đều có một cách biểu diễn như vậy.
:::

::: solution exr:ansg-totient-mean
Từ $\varphi(m) = m \prod_{p \mid m} (1 - \frac1p)$ ta được $\frac{\varphi(m)}{m} = \sum_{d \mid m} \frac{\mu(d)}{d}$. Vậy
$$ \sum_{p \le x} \frac{\varphi(p - 1)}{p - 1} = \sum_{d < x} \frac{\mu(d)}{d} \, \pi(x; d, 1) . $$
Đặt $L = \log x$ và $y = L^2$. Với $d > y$, ta dùng $\pi(x; d, 1) \le \frac xd$. Các $d$ này đóng góp không quá $x \sum_{d > y} d^{-2} = O\big( \frac{x}{L^2} \big)$. Với $d \le y$, @thm:ansg-siegel-walfisz với $A = 2$ cho $\pi(x; d, 1) = \frac{\operatorname{li}(x)}{\varphi(d)} + O(x e^{-\kappa \sqrt L})$. Tổng của các sai số là $O(x \log(2L) e^{-\kappa \sqrt L})$. Các số hạng chính là $\operatorname{li}(x)$ nhân với tổng của $\frac{\mu(d)}{d \varphi(d)}$ theo $d \le y$. Tổng đầy đủ là $\prod_p \big( 1 - \frac{1}{p(p - 1)} \big)$, và phần đuôi của nó sau $y$ tiến tới $0$. Ta chia cho $\pi(x) \sim \operatorname{li}(x) \sim \frac xL$ và được khẳng định.

Với $x = 10^3, 10^4, 10^5, 10^6$, các giá trị trung bình là $0.38249$, $0.37498$, $0.37436$ và $0.37403$. Giới hạn là $0.373956$.
:::

::: solution exr:ansg-shifted-squarefree
Số đếm được là $\sum_{d \le \sqrt{x + 2}} \mu(d) \, \# \{ p \le x : p \equiv -2 \; (\operatorname{mod} d^2) \}$. Với $d$ chẵn, chỉ có thể có $p = 2$, và $p + 2 = 4$ là một số hạng. Với $d$ lẻ, lớp $-2$ modulo $d^2$ nguyên tố cùng nhau với $d^2$. Như trong @thm:ansg-prime-squarefree với $y = (\log x)^{2A}$, ta dùng @thm:ansg-siegel-walfisz cho $d \le y$, và với $d > y$ thì cận $\frac{x + 2}{d^2}$ là đủ. Vậy với mọi $A \ge 1$ và $x \ge 3$, số đếm được là
$$ \operatorname{li}(x) \prod_{p > 2} \Big( 1 - \frac{1}{p(p - 1)} \Big) + O_A\Big( \frac{x}{(\log x)^A} \Big) . $$
Tích này là $2 \cdot 0.373956 = 0.747912$. Với $x = 10^6$, số hạng chính là $58805.7$, và số đếm được là $58692$.
:::

::: solution exr:ansg-tatuzawa
Đặt $C_0 = \frac{\varepsilon^3}{7776}$ và $\delta = \frac{\varepsilon}{48} \le \frac18$. Giả sử $\chi$ modulo $q$ *vi phạm* cận: $L(1, \chi) < C_0 q^{-\varepsilon}$. Với $q < 8$, các đặc trưng nguyên thủy thực là $\chi_D$ với $D = -3, -4, 5, -7$. Các giá trị của chúng tại $1$ là $0.6046$, $0.7854$, $0.4304$ và $1.1874$, đều lớn hơn $C_0$. Vậy $q \ge 8$.

*Một đặc trưng vi phạm có một không điểm gần 1.* Giả sử $L(s, \chi)$ không có không điểm nào trong $[1 - \delta, 1)$. Khi đó @eq:ansg-two-below tại $s = 1 - \delta$, như trong trường hợp 1 của chứng minh của Siegel, cho
$$ L(1, \chi) \ge \frac \delta2 \, (256 \, q)^{-6\delta} = \frac{\varepsilon}{96} \cdot 256^{-\varepsilon/8} q^{-\varepsilon/8} \ge \frac{\varepsilon}{192} \, q^{-\varepsilon} \ge C_0 q^{-\varepsilon} . $$
Ở đây $256^{\varepsilon/8} \le 256^{1/8} = 2$. Đây là một mâu thuẫn. Vậy hàm L của một đặc trưng vi phạm có một không điểm $\beta$ với $1 - \delta \le \beta < 1$.

*Hai đặc trưng vi phạm.* Giả sử $\chi_1 \neq \chi_2$ với các môđun $q_1 \le q_2$ cùng vi phạm cận. Cho $\beta_1 \in [1 - \delta, 1)$ là một không điểm của $L(s, \chi_1)$. Theo @eq:ansg-four-below tại $s = \beta_1$
$$ \lambda = L(1, \chi_1) L(1, \chi_2) L(1, \chi_1 \chi_2) \ge \frac{1 - \beta_1}{2} \big( 256 \, (q_1 q_2)^2 \big)^{-\varepsilon/8} \ge \frac{1 - \beta_1}{4} \, q_2^{-\varepsilon/2} . $$
Từ phía trên, ta có hai cận.

- Cận thứ nhất là $L(1, \chi_1) \le 3 (1 - \beta_1) \log^2 q_1$. Với $1 - \beta_1 \le \frac{1}{\log q_1}$, đây là @eq:ansg-value-from-zero. Nếu không, vế phải lớn hơn $3 \log q_1$, và số này ít nhất là $\log q_1 + 2$. Khi đó @exr:ansg-upper-l-one cho khẳng định.
- Cận thứ hai là $|L(1, \chi_1 \chi_2)| \le \log(q_1 q_2) + 2 \le 2 \log q_2 + 2 \le 3 \log q_2$, vì $\log q_2 \ge \log 8 > 2$.

Ta chia. Thừa số chưa biết $1 - \beta_1$ bị triệt tiêu, và với $q_1 \le q_2$
$$ L(1, \chi_2) \ge \frac{q_2^{-\varepsilon/2}}{36 \log^3 q_2} . $$
Từ $\log y \le y$ với $y = q_2^{\varepsilon/6}$, ta được $\log^3 q_2 \le \frac{216}{\varepsilon^3} \, q_2^{\varepsilon/2}$. Vậy $L(1, \chi_2) \ge \frac{\varepsilon^3}{36 \cdot 216} q_2^{-\varepsilon} = C_0 q_2^{-\varepsilon}$. Điều này mâu thuẫn với cách chọn $\chi_2$. Vậy có nhiều nhất một đặc trưng vi phạm.
:::

::: solution exr:ansg-grh-class-number
Cho $\chi = \chi_D$ và $q = |D| \ge 3$. Đặt $\eta = \frac{1}{6 \log(256 q)}$, khi đó $\eta < \frac18$. Theo giả thiết, $L(s, \chi)$ không có không điểm nào với $1 - \eta \le s \le 1$, nên $L(1 - \eta, \chi) > 0$. Vì $\zeta(1 - \eta) < 0$, @eq:ansg-two-below cho
$$ L(1, \chi) \ge \frac \eta2 \, (256 \, q)^{-6\eta} = \frac{1}{12 e \log(256 q)} . $$
Theo @eq:ansg-class-formula, $h(D) \ge \frac{\sqrt{|D|}}{\pi} L(1, \chi_D)$ với mọi $D < 0$. Vậy
$$ h(D) \ge \frac{\sqrt{|D|}}{12 \pi e \, \log(256 |D|)} . $$
Với $|D| \ge 3$, ta có $\log(256 |D|) \le \big( 1 + \frac{\log 256}{\log 3} \big) \log |D| \le 6.05 \log |D|$, và $12 \pi e < 102.5$. Vậy ta có thể lấy $c = \frac{1}{621}$.

Chứng minh chỉ dùng việc không có không điểm thực nào trong $[\frac78, 1)$. Dưới giả thiết này, $h(D) = 1$ cho $\sqrt{|D|} \le 102.5 \log(256 |D|)$, và điều này sai với $|D| \ge 5 \cdot 10^6$. Vậy một phép tìm kiếm hữu hạn sẽ tìm được mọi $D$ với số lớp $1$.
:::

::: solution exr:ansg-heilbronn
Một không điểm có phần thực dương của $L(s, \chi_1)$ cũng là một không điểm của hàm L của đặc trưng nguyên thủy cảm sinh ra $\chi_1$. Vậy cho $\chi_1$ là nguyên thủy modulo $k$. Với $k = 1$, hàm này là $\zeta(s)$. Theo các miền không chứa không điểm, $\sigma_0 = \operatorname{Re} \rho$ thỏa mãn $\frac12 < \sigma_0 < 1$. Giả sử $h(D) \le H$ với một $H$ cố định và vô hạn $D$. Ta chỉ xét các $D$ này, cho $|D| \to \infty$, và tìm một mâu thuẫn. Các hằng số có thể phụ thuộc vào $\chi_1$, $\rho$ và $H$. Đặt $\chi = \chi_D$, $x = |D|$ và
$$ T = \sum_{n = 1}^\infty \chi_1(n) \, r(n) \, n^{-\rho} e^{-n/x} . $$

*Cách thứ nhất: $T \to 0$.* Ta có $\sum \chi_1(n) r(n) n^{-s} = L(s, \chi_1) L(s, \chi_1 \chi)$ với $\sigma > 1$. Với $u > 0$, hàm $e^{-u}$ bằng $\frac{1}{2\pi i} \int \Gamma(w) u^{-w} \, dw$ trên đường thẳng $\operatorname{Re} w = 2$: khi dời đường thẳng sang trái, ta được các thặng dư $\frac{(-u)^m}{m!}$. Vậy
$$ T = \frac{1}{2\pi i} \int_{2 - i\infty}^{2 + i\infty} L(\rho + w, \chi_1) \, L(\rho + w, \chi_1 \chi) \, \Gamma(w) \, x^w \, dw . $$
Theo @cor:anzf-gamma-size, hàm $\Gamma(w)$ giảm theo hàm mũ trong các dải thẳng đứng, và các hàm L tăng không nhanh hơn một lũy thừa. Vậy ta có thể dời đường thẳng tới $\operatorname{Re} w = -\sigma_0 > -1$. Với $|D| > k$, các đặc trưng $\chi$ và $\overline{\chi_1}$ khác nhau và nguyên thủy, nên $\chi_1 \chi$ không phải là đặc trưng chính. Các cực điểm ở giữa là những điểm sau.

- Tại $w = 0$, hàm $\Gamma(w)$ có một cực điểm đơn, nhưng $L(\rho, \chi_1) = 0$. Vậy không có thặng dư nào. Đây là chỗ giả thiết được dùng.
- Nếu $k = 1$, thì $L(s, \chi_1) = \zeta(s)$ có một cực điểm tại $w = 1 - \rho$. Thặng dư là $L(1, \chi) \Gamma(1 - \rho) x^{1 - \rho}$. Vì $L(1, \chi) = \frac{\pi h(D)}{\sqrt{|D|}}$, nó là $O(|D|^{\frac12 - \sigma_0})$ và tiến tới $0$.

Trên đường thẳng mới, biến là $s = \rho + w = i\tau$. Đặt $\eta = \frac{\sigma_0 - 1/2}{4}$. Theo @prop:anch-convexity và @thm:anzf-convexity, $L(i\tau, \chi_1)$ không vượt quá một hằng số nhân với một lũy thừa của $|\tau| + 2$. Đặc trưng nguyên thủy cảm sinh ra $\chi_1 \chi$ có môđun không vượt quá $k|D|$. Với mỗi số nguyên tố $p \mid kD$, có thể có thêm một thừa số $1 - \psi(p) p^{-i\tau}$, với giá trị tuyệt đối không vượt quá $2$. Tích của các thừa số này không vượt quá số các ước của $kD$, và số này là $O_\eta(|D|^\eta)$. Vậy $L(i\tau, \chi_1 \chi)$ là $O\big( |D|^{\frac12 + 2\eta} \big)$ nhân với một lũy thừa của $|\tau| + 2$. Do đó tích phân trên đường thẳng mới là $O\big( |D|^{\frac12 + 2\eta - \sigma_0} \big)$, và nó tiến tới $0$.

*Cách thứ hai: các dạng.* Theo điều đã nêu trong bài tập, $T$ bằng một nửa tổng của $\chi_1(m) m^{-\rho} e^{-m/x}$ với $m = f(u, v)$ theo mọi dạng rút gọn $f = (a, b, c)$ và mọi $(u, v) \neq (0, 0)$. Có nhiều nhất $H$ dạng, và $a \le \sqrt{|D|/3}$.

*Các số hạng với $v \neq 0$.* Ta có $f(u, v) = a \big( u + \frac{bv}{2a} \big)^2 + Q$ với $Q = \frac{|D| v^2}{4a}$. Với $v$ cố định, các số $u + \frac{bv}{2a}$ cách nhau $1$. Vậy tổng theo $u$ không vượt quá
$$ e^{-Q/x} \Big( 2 Q^{-\sigma_0} + \int_{-\infty}^\infty (a y^2 + Q)^{-\sigma_0} \, dy \Big) = e^{-v^2/(4a)} \, O\big( Q^{-\sigma_0} + a^{-\frac12} Q^{\frac12 - \sigma_0} \big) , $$
và tích phân hội tụ vì $2\sigma_0 > 1$. Bây giờ ta lấy tổng theo $v \ge 1$. Phần thứ nhất cho $O\big( (a/|D|)^{\sigma_0} \big) = O(|D|^{-\sigma_0/2})$. Với phần thứ hai,
$$ \sum_{v \ge 1} v^{1 - 2\sigma_0} e^{-v^2/(4a)} \le \int_0^\infty v^{1 - 2\sigma_0} e^{-v^2/(4a)} \, dv = O(a^{1 - \sigma_0}) . $$
Khi nhân với $a^{-\frac12} (|D|/a)^{\frac12 - \sigma_0}$, mọi lũy thừa của $a$ triệt tiêu, và ta được $O(|D|^{\frac12 - \sigma_0})$. Vậy các số hạng với $v \neq 0$ tiến tới $0$.

*Các số hạng với $v = 0$.* Ở đây $f(u, 0) = a u^2$, và $u$ và $-u$ cho cùng một giá trị. Vậy các số hạng này là tổng theo các dạng của $\chi_1(a) a^{-\rho} \sum_{u \ge 1} \chi_1(u)^2 u^{-2\rho} e^{-a u^2/x}$. Vì $\frac ax \le \frac{1}{\sqrt{3|D|}}$ tiến tới $0$ và $\sum u^{-2\sigma_0}$ hội tụ, tổng bên trong tiến tới $L(2\rho, \chi_1^2)$, đều theo các dạng. Số này khác $0$, vì $\operatorname{Re} 2\rho > 1$. Vì $T \to 0$, ta đã chứng minh
$$ P(D) = \sum_{(a, b, c)} \chi_1(a) \, a^{-\rho} \to 0 , $$
với một số hạng cho mỗi dạng rút gọn. Bây giờ ta chứng minh rằng $P(D)$ không thể tiến tới $0$.

*Các số nguyên tố không chia hết $D$.* Cho $p \mid a$ và $p \nmid D$. Từ $D = b^2 - 4ac$ ta được $\chi_D(p) = 1$. Với một số nguyên tố như vậy và mọi $j \ge 1$, đồng dư thức $b^2 \equiv D \pmod{4 p^j}$ có nghiệm. Với $p$ lẻ, điều này là do bổ đề Hensel, và với $p = 2$, là do $D \equiv 1 \pmod 8$. Nếu $b$ là một nghiệm thì $b + 2p^j$ cũng là một nghiệm, nên ta có thể lấy $-p^j < b \le p^j$. Nếu $p^j < \frac12 \sqrt{|D|}$, thì $c = \frac{b^2 + |D|}{4p^j} > p^j$, và $(p^j, b, c)$ là rút gọn. Các $j$ khác nhau cho các dạng khác nhau, nên có ít hơn $H$ giá trị của $j$. Do đó mỗi $p$ như vậy ít nhất là $\big( \frac12 \sqrt{|D|} \big)^{1/H}$, và số này tiến ra vô cùng. Các dạng mà $a$ có một ước nguyên tố như vậy đóng góp $o(1)$ vào $P(D)$.

*Các số nguyên tố chia hết $D$.* Trong các dạng khác, mọi ước nguyên tố của $a$ đều chia hết $D$. Khi đó $a$ không có ước chính phương. Thật vậy, nếu $p$ lẻ và $p^2 \mid a$, thì $p \mid b$ và $p^2 \mid D$, điều không thể xảy ra với một $D$ cơ bản. Nếu $4 \mid a$ và $D = 4g$, thì $b$ chẵn và $g \equiv (\frac b2)^2 \pmod 4$, nhưng $g \equiv 2$ hoặc $3$. Ngược lại, cho $a$ là tích của các số nguyên tố khác nhau chia hết $D$. Khi đó $b^2 \equiv D \pmod{4a}$ có đúng một nghiệm modulo $2a$. Thật vậy, với $p \mid a$ lẻ, nó nói rằng $p \mid b$, và điều kiện cho số nguyên tố $2$ xác định $b$ modulo $2$, hoặc modulo $4$ nếu $a$ chẵn. Lấy $b$ với $-a < b \le a$. Vì $-b$ cũng là một nghiệm, ta có $b = 0$ hoặc $b = a$. Vậy với mỗi $a$ như vậy có một ứng viên $(a, b, c)$, và nó rút gọn khi và chỉ khi $c \ge a$. Điều này đúng với $a < \frac12 \sqrt{|D|}$, vì $c \ge \frac{|D|}{4a}$.

*Số các số nguyên tố.* Cho $\omega$ là số các số nguyên tố chia hết $D$, và cho $D_0$ là tích của chúng. Với $|D| > 24$, số lớn nhất trong chúng là $p \ge 5$. Số $D_0/p$ có $2^{\omega - 1}$ ước, và chúng tạo thành các cặp có tích $D_0/p$. Số nhỏ hơn trong một cặp không vượt quá $\sqrt{|D|/5} < \frac12 \sqrt{|D|}$, nên nó cho một dạng rút gọn. Do đó $2^{\omega - 2} \le H$.

*Kết thúc.* Các ứng viên không rút gọn có $a \ge \frac12 \sqrt{|D|}$. Có nhiều nhất $2^\omega \le 4H$ ứng viên như vậy. Vậy ta có thể cộng thêm các số hạng của chúng, với sai số $O(|D|^{-\sigma_0/2})$, và
$$ P(D) = \prod_{p \mid D} \big( 1 + \chi_1(p) \, p^{-\rho} \big) + o(1) . $$
Mỗi thừa số có giá trị tuyệt đối ít nhất là $1 - 2^{-1/2}$. Vậy giá trị tuyệt đối của tích ít nhất là $(1 - 2^{-1/2})^{\omega}$, và $\omega$ bị chặn. Điều này mâu thuẫn với $P(D) \to 0$. Vậy $h(D) \to \infty$.

Cùng với @exr:ansg-grh-class-number, ta có một chứng minh của $h(D) \to \infty$ trong hai trường hợp: giả thuyết Riemann tổng quát đúng hoặc sai. Ta không cần biết trường hợp nào xảy ra. Đây là chứng minh đầu tiên, và nó có trước định lý Siegel.
:::

::: solution exr:ansg-class-number-sum
Đặt $K = \frac{c'}{2}$. Ta chứng minh khẳng định với sai số $O(X^{5/4} \log X)$. Mọi tổng theo $D$ đều lấy theo các biệt thức cơ bản.

*Các tổng ngắn.* Theo @eq:ansg-class-formula, tổng của $h(D)$ là $\frac1\pi \sum \sqrt{|D|} \, L(1, \chi_D) + O(1)$. Sai số đến từ $D = -3$ và $D = -4$. Theo @thm:anch-polya-vinogradov và phép lấy tổng từng phần, các số hạng của $L(1, \chi_D)$ với $n > X$ đóng góp $O\big( \frac{\sqrt X \log X}{X} \big)$. Với tất cả các $D$, tổng cộng ta mất $O(X \cdot \sqrt X \cdot X^{-1/2} \log X) = O(X \log X)$. Vậy với $1 \le Y \le X$, ta cần các tổng
$$ S(Y) = \sum_{n \le X} \frac{1}{n} \, M(Y; n) , \qquad M(Y; n) = \sum_{-Y < D < 0} \chi_D(n) . $$

*Các biệt thức.* Các biệt thức cơ bản $D < 0$ gồm ba loại: $-k$ với $k \equiv 3 \pmod 4$, $-4k$ với $k \equiv 1 \pmod 4$, và $-8k$ với $k$ lẻ. Ở đây $k \ge 1$ luôn là số lẻ và không có ước chính phương.

*Các số $n$ không phải là số chính phương.* Cho $n = 2^j m$ với $m$ lẻ. Với $D = -4k$ và $D = -8k$, ta có $\chi_D(n) = 0$ nếu $j \ge 1$. Nếu $j = 0$, thì $n = m$ không phải là số chính phương, và $\chi_D(n)$ là $\pm \big( \frac km \big)$, với một dấu không phụ thuộc vào $k$. Với $D = -k$, ta có $\chi_D(n) = \chi_{-k}(2)^j \big( \frac{-1}{m} \big) \big( \frac km \big)$, và $\chi_{-k}(2)$ phụ thuộc vào $k$ modulo $8$. Các điều kiện cho $k$ modulo $4$ và thừa số $\chi_{-k}(2)^j$ là các tổ hợp của bốn đặc trưng modulo $8$ với các hệ số có giá trị tuyệt đối không vượt quá $1$. Vậy $M(Y; n)$ là tổng của nhiều nhất $12$ tổng
$$ \sum_{k < Z} \mu(k)^2 \psi(k) \, \Big( \frac km \Big) , \qquad Z \le Y , $$
với các đặc trưng $\psi$ modulo $8$. Nếu $m$ không phải là số chính phương, thì tích $\psi \cdot \big( \frac \cdot m \big)$ không phải là đặc trưng chính, theo @lem:anch-conductor-product. Nếu $m$ là số chính phương, thì $j$ lẻ, vì $n$ không phải là số chính phương. Trong trường hợp này chỉ có $D = -k$ xuất hiện. Hàm $\chi_{-k}(2)$ bằng $1$ với $k \equiv 7$ và bằng $-1$ với $k \equiv 3 \pmod 8$. Tổng của nó theo các lớp là $0$, nên $\psi$ không bao giờ là đặc trưng chính. Trong mọi trường hợp, ta có một đặc trưng modulo $8m$ khác đặc trưng chính. Ta viết $\mu(k)^2 = \sum_{e^2 \mid k} \mu(e)$. Theo @thm:anch-polya-vinogradov, mỗi tổng là
$$ O\Big( \sum_{e \ge 1} \min\Big( \frac{Z}{e^2} , W \Big) \Big) = O\big( \sqrt{Z W} \big) , \qquad W = \sqrt n \, \log 2n . $$
Vậy $M(Y; n) = O\big( \sqrt Y \, n^{1/4} \log 2n \big)$, và tất cả các $n \le X$ này cùng nhau đóng góp $O\big( \sqrt Y \, X^{1/4} \log X \big)$ vào $S(Y)$.

*Các số chính phương.* Cho $n = m^2$. Khi đó $M(Y; n)$ là số các $D$ với $-Y < D < 0$ và $\gcd(D, m) = 1$. Trước hết cho $m$ lẻ. Một lớp lẻ cố định modulo $4$ chứa
$$ \frac Z4 \prod_{p > 2} \Big( 1 - \frac{1}{p^2} \Big) \prod_{p \mid m} \frac{1 - 1/p}{1 - 1/p^2} + O\big( 2^{\omega(m)} \sqrt Z \big) = \frac{2}{\pi^2} \, g(m) \, Z + O\big( 2^{\omega(m)} \sqrt Z \big) $$
số $k < Z$ không có ước chính phương và nguyên tố cùng nhau với $m$. Ở đây $g(m) = \prod_{p \mid m} \frac{p}{p + 1}$ và $\omega(m)$ là số ước nguyên tố. Ba loại có $Z = Y$, $Z = \frac Y4$ và hai lần $Z = \frac Y8$, nên thừa số của $\frac{2}{\pi^2} g(m) Y$ là $1 + \frac14 + \frac14 = \frac32$. Với $m$ chẵn, chỉ còn lại loại thứ nhất, và $1 = \frac32 \cdot \frac23$ lại đúng với thừa số $\frac23$ của $p = 2$ trong $g(m)$. Vậy
$$ M(Y; m^2) = \frac{3}{\pi^2} \, g(m) \, Y + O\big( 2^{\omega(m)} \sqrt Y \big) . $$

*Tổng.* Ta chia cho $m^2$ và cộng theo $m \le \sqrt X$. Tổng đầy đủ có tích Euler
$$ \sum_{m = 1}^\infty \frac{g(m)}{m^2} = \prod_p \Big( 1 + \frac{p}{p + 1} \cdot \frac{1}{p^2 - 1} \Big) . $$
Ta có $\frac{3}{\pi^2} = \frac12 \prod_p (1 - p^{-2})$ và $\big( 1 - \frac{1}{p^2} \big) \big( 1 + \frac{p}{(p + 1)(p^2 - 1)} \big) = 1 - \frac{1}{p^2} + \frac{1}{p(p + 1)} = 1 - \frac{1}{p^2(p + 1)}$. Vậy số hạng chính là $K Y$. Phần đuôi cho sai số $O(Y X^{-1/2})$. Vậy $S(Y) = K Y + O\big( \sqrt Y \, X^{1/4} \log X \big)$ với $1 \le Y \le X$. Phép lấy tổng từng phần với $\sqrt{|D|}$ cho
$$ \sum_{-X < D < 0} \sqrt{|D|} \sum_{n \le X} \frac{\chi_D(n)}{n} = K X^{3/2} - \int_0^X \frac{K y}{2 \sqrt y} \, dy + O\big( X^{5/4} \log X \big) = \frac{2K}{3} X^{3/2} + O\big( X^{5/4} \log X \big) . $$
Ta chia cho $\pi$, và $\frac{2K}{3\pi} = \frac{c'}{3\pi}$.

*Các con số.* Ở đây $c' = 0.881514$ và $\frac{c'}{3\pi} = 0.0935315$. Với $X = 10^6$, công thức cho $93531500$, và tổng của các số lớp là $93532818$.
:::

::: solution exr:ansg-goldfeld
Đây là một dạng với một tích phân chu tuyến. Bài báo ngắn của Goldfeld [@goldfeld1974] có nhan đề “A simple proof of Siegel's theorem”.

*Nhân của tích phân.* Với $y > 0$, đặt $k(y) = \frac{1}{2\pi i} \int \frac{y^s}{s(s + 1) \cdots (s + 4)} \, ds$ trên đường thẳng $\sigma = 2$. Với $y < 1$, ta dời đường thẳng sang phải, và $k(y) = 0$. Với $y \ge 1$, ta dời nó sang trái và gom các thặng dư tại $0, -1, \dots, -4$:
$$ k(y) = \sum_{j = 0}^4 \frac{(-1)^j y^{-j}}{j! \, (4 - j)!} = \frac{1}{24} \Big( 1 - \frac1y \Big)^4 . $$

*Các giả thiết.* Đặt $\delta = \min(\frac\varepsilon4, \frac18)$, và cho $f(s) = \sum b_n n^{-s}$ có các hệ số $b_n \ge 0$ với $b_1 = 1$. Cho $\beta \in [1 - \delta, 1)$, và
$$ I = \frac{1}{2\pi i} \int_{2 - i\infty}^{2 + i\infty} f(s + \beta) \, \frac{x^s}{s(s + 1) \cdots (s + 4)} \, ds = \sum_{n \le x} \frac{b_n}{24 \, n^\beta} \Big( 1 - \frac nx \Big)^4 \ge \frac{1}{384} \qquad (x \ge 2) . $$
Bước cuối chỉ giữ lại $n = 1$. Bây giờ cho $f$ chỉnh hình với $\sigma \ge 0$, trừ một cực điểm đơn tại $1$ với thặng dư $\lambda$. Ta dời đường thẳng tới $\sigma = -\beta$, và ở đó $s + \beta = i\tau$. Cực điểm tại $s = 1 - \beta$ cho không quá $\frac{\lambda x^{1 - \beta}}{1 - \beta}$, vì các thừa số khác của mẫu số lớn hơn $1$. Cực điểm tại $s = 0$ cho $\frac{f(\beta)}{24}$. Điểm $-1$ nằm bên trái của đường thẳng mới.

*Trường hợp 1.* Giả sử không $L(s, \chi)$ nào với $\chi$ nguyên thủy thực có một không điểm trong $[1 - \delta, 1)$. Lấy $f = \zeta(s) L(s, \chi)$ và $\beta = 1 - \delta$. Khi đó $f(\beta) < 0$. Theo @prop:anch-convexity và @thm:anzf-convexity, $f(i\tau) = O\big( q^{3/4} (|\tau| + 2)^{3/2} \big)$. Mẫu số ít nhất là $c_\delta (|\tau| + 1)^5$ trên đường thẳng mới. Vậy tích phân mới là $O_\delta(q^{3/4} x^{-7/8})$. Với $x = Bq$ và một $B$ lớn phụ thuộc vào $\delta$, nó nhỏ hơn $\frac{1}{768}$. Vậy ta còn lại $\frac{\lambda x^\delta}{\delta} \ge \frac{1}{768}$. Do đó $L(1, \chi) \ge c(\varepsilon) q^{-\delta}$, với một hằng số mà ta tính được.

*Trường hợp 2.* Giả sử $L(\beta, \chi_1) = 0$ với một đặc trưng nguyên thủy thực $\chi_1$ modulo $q_1$ và một $\beta \in [1 - \delta, 1)$. Ta cố định $\chi_1$ và $\beta$. Với một đặc trưng nguyên thủy thực $\chi \neq \chi_1$ modulo $q$, cho $f = F$ là tích của bốn hàm. Theo @lem:ansg-four-factors, nó có các tính chất mà ta cần, và $F(\beta) = 0$. Đặc trưng $\chi_1 \chi$ được cảm sinh từ một đặc trưng nguyên thủy với môđun không vượt quá $q_1 q$. Trên đường thẳng $\sigma = 0$, mỗi thừa số thêm vào tại một số nguyên tố $p \mid q_1 q$ không vượt quá $2$, và tích của chúng là $O\big( (q_1 q)^{1/12} \big)$. Vậy các cận theo tính lồi với $\frac{1}{12}$ thay cho $\varepsilon$ cho $F(i\tau) = O_{q_1}\big( q^{5/4} (|\tau| + 2)^{7/3} \big)$. Tích phân mới là $O_{q_1, \beta}(q^{5/4} x^{-7/8})$. Với $x = Bq^2$ và một $B$ lớn phụ thuộc vào $q_1$ và $\beta$, nó nhỏ hơn $\frac{1}{768}$. Do đó
$$ L(1, \chi_1) \, L(1, \chi) \, L(1, \chi_1 \chi) = \lambda \ge \frac{1 - \beta}{768} \, (B q^2)^{-\delta} . $$
Ta chia cho $L(1, \chi_1) L(1, \chi_1 \chi) = O_{q_1}(\log 2q)$, và $q^{-2\delta} \ge q^{-\varepsilon/2}$. Vậy $L(1, \chi) \ge C q^{-\varepsilon}$. Đặc trưng $\chi_1$ chỉ cần một hằng số nhỏ hơn.
:::

::: solution exr:ansg-compute
Lệnh `go test -v ./T3/siegel -args -long` trong `examples` tính mọi số lớp và kiểm tra danh sách này.

| $D$ | $h(D)$ | $L(1, \chi_D)$ | $L(1, \chi_D) \log \log \lvert D \rvert$ |
|---|---|---|---|
| $-163$ | $1$ | $0.24607$ | $0.4006$ |
| $-991027$ | $63$ | $0.19881$ | $0.5219$ |
| $-462883$ | $46$ | $0.21241$ | $0.5456$ |
| $-427$ | $2$ | $0.30406$ | $0.5477$ |
| $-67$ | $1$ | $0.38381$ | $0.5512$ |
| $-222643$ | $33$ | $0.21971$ | $0.5516$ |
| $-111763$ | $24$ | $0.22553$ | $0.5533$ |
| $-958483$ | $66$ | $0.21179$ | $0.5555$ |
| $-166147$ | $29$ | $0.22351$ | $0.5558$ |
| $-546067$ | $51$ | $0.21682$ | $0.5596$ |

Giá trị tại $-163$ thấp hơn mọi giá trị khác rất nhiều. Các giá trị tiếp theo rải khắp phạm vi tìm kiếm, nằm giữa $0.52$ và $0.56$, và chúng không giảm khi $|D|$ tăng. Điều này phù hợp với một cận dưới có độ lớn $\frac{1}{\log \log |D|}$. Một bảng tới $10^6$ không chứng minh được một cận như vậy, và $\log \log 10^6$ chỉ là $2.63$.
:::

::: solution exr:ansg-lean
Trong trường hợp thứ hai, số nhỏ hơn trong hai số $C$ và $f(i_0)$ là một hằng số dùng được cho mọi $i$.

```lean
import Mathlib

theorem constant_of_two_cases {ι : Type*} (f : ι → ℝ) (hf : ∀ i, 0 < f i) (A : Prop)
    (h₁ : A → ∃ C > 0, ∀ i, C ≤ f i)
    (h₂ : ¬A → ∃ i₀, ∃ C > 0, ∀ i, i ≠ i₀ → C ≤ f i) :
    ∃ C > 0, ∀ i, C ≤ f i := by
  by_cases hA : A
  · exact h₁ hA
  · obtain ⟨i₀, C, hC, h⟩ := h₂ hA
    refine ⟨min C (f i₀), lt_min hC (hf i₀), fun i => ?_⟩
    by_cases hi : i = i₀
    · subst hi
      exact min_le_right _ _
    · exact (min_le_left _ _).trans (h i hi)
```

Dòng `by_cases hA : A` dùng việc $A$ hoặc đúng hoặc sai, với một mệnh đề $A$ bất kỳ. Trong Lean, đây là tiên đề chọn đứng sau `Classical.em`. Một chương trình không thể làm theo dòng này, vì nó sẽ phải quyết định $A$ đúng hay sai. Vì vậy chứng minh không cho con số nào.
:::
