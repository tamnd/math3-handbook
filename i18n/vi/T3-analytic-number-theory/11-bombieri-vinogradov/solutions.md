---
title: "Lời giải"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/solutions.md
source_hash: "c2223fe3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:anbv-opening
1. Các lớp là 1 và 5, với 11 và 12 số nguyên tố. Số kỳ vọng là 14.54, và sai số lớn nhất là 3.54.
2. Các số đếm trên những lớp nguyên tố cùng nhau với $q$ có tổng bằng số các số nguyên tố $p \le x$ với $p \nmid q$. Có $\varphi(q)$ lớp, nên các số kỳ vọng có tổng bằng $\operatorname{li}(x)$.
:::

::: answer chk:anbv-reduction
1. Có bốn đặc trưng modulo 8. Đặc trưng chính có dẫn tử 1, và đặc trưng với $\chi(3) = \chi(7) = -1$ có dẫn tử 4. Hai đặc trưng còn lại là nguyên thủy.
2. Ở đây $\chi^* = 1$, nên mỗi lũy thừa của một số nguyên tố $p \mid q$ đóng góp $\log p$ vào hiệu, với cùng một dấu.
3. Vế trái là $\frac12 + \frac12 + \frac16 + \frac14 = 1.417$. Vế phải là $\frac12 (1 + 1 + \frac12 + \frac12) = 1.5$. Chúng khác nhau ở $q = 9$, vì $\varphi(9) = 6 > \varphi(3)^2$.
:::

::: answer chk:anbv-mean-value
1. Các số hạng là $10^{12}$, $10^{10} \cdot 10^3 = 10^{13}$ và $10^6 \cdot 10^6 = 10^{12}$. Số hạng thứ hai là lớn nhất.
2. Trong Bước 4 và Bước 5, chứng minh dùng bất đẳng thức Pólya-Vinogradov cho một đặc trưng khác đặc trưng chính. Trong mọi bước dùng sàng lớn, các đặc trưng phải là nguyên thủy.
3. Với $U = 1$, các số hạng lớn nhất là $xQ$ và $x^{1/2} Q^2$. Với $Q = x^\delta$ trong đó $0 < \delta \le \frac12$, cận này tốt hơn $x Q^2$ một thừa số $Q$. Nhưng trong mục sau ta chia cho $Q$, và $x$ cho một khối là không đủ.
:::

::: answer chk:anbv-theorem
1. Ta có $B = 8$. Với $x = e^{400}$, ta có $\sqrt x = e^{200}$ và $400^8 = e^{47.9}$, nên $Q \le e^{152}$.
2. Số hạng thứ nhất của @eq:anbv-large-conductors sẽ là $x L^5$, lớn hơn cận tầm thường. Sàng lớn không cho điều gì với một số lượng bị chặn các đặc trưng.
3. Theo định lý với $A = 1$, tổng là $O\big( \frac{x}{\log x} \big)$. Vậy có $O\big( \frac{Q}{\sqrt{\log x}} \big)$ môđun như vậy.
:::

::: answer chk:anbv-forms
1. Với $y = 2$, $q$ lẻ và $a = 2$, có một số nguyên tố, còn số kỳ vọng là 0. Vậy sai số lớn nhất với mỗi $q$ lẻ ít nhất là 1. Tổng cộng, điều này chỉ là $O(Q) = O(\sqrt x)$.
2. Ở đây $r = 1$, và $d$ chạy trên $1, 2, 3, 4, 6$. Tổng là $M(6) + M(3) + M(2) + M(1) + M(1) = -1 - 1 + 0 + 1 + 1 = 0$. Định nghĩa cho $\mu(1) + \mu(5) = 0$.
:::

::: answer chk:anbv-mean-square
1. Các sai số là $-2.27$, $-0.27$, $-0.27$ và $-2.27$. Tổng các bình phương là 10.45.
2. Chỉ có đặc trưng chính. Mọi $\psi(x, \chi)$ khác đều bằng 0, theo tính trực giao của các đặc trưng.
:::

::: answer chk:anbv-titchmarsh
1. Đó là $(1, 12), (2, 6), (3, 4), (4, 3), (6, 2), (12, 1)$. Công thức đếm các cặp với $d = 1, 2, 3$.
2. Tổng của $\frac xd$ trên khoảng trống vào khoảng $x \log \frac{\sqrt x}{D_0} = 6x \log L$. Số này lớn hơn số hạng chính. Tính nguyên tố cho thừa số $\frac 1L$ còn thiếu.
3. Cùng số hạng chính và cùng sai số. Bây giờ $d \mid p + 1$ là lớp $-1$ modulo $d$, và lớp này cũng nguyên tố cùng nhau với $d$.
:::

::: answer chk:anbv-level
1. Cho $\varepsilon > 0$ và đặt $\varepsilon_1 = \varepsilon + \theta - \theta'$. Khi đó $x^{\theta' - \varepsilon} = x^{\theta - \varepsilon_1}$, và khẳng định cho $\theta'$ và $\varepsilon$ là khẳng định cho $\theta$ và $\varepsilon_1$.
2. Nó chặn trung bình của các bình phương trên mọi lớp. Lớp xấu nhất của mỗi $q$ có thể có sai số lớn mà chỉ làm trung bình này thay đổi ít.
3. Với $x^{0.99}$, người ta phỏng đoán rằng tổng của các sai số lớn nhất là $O_A(x (\log x)^{-A})$ với mọi $A$. Với $x (\log x)^{-10}$, điều này sai.
:::

::: answer chk:anbv-computing
1. Đó là $78498 \cdot 1000$, khoảng 78 triệu.
2. Chương trình đếm chúng trong lớp $p \bmod q$, một lớp không nguyên tố cùng nhau với $q$. Bước 3 không nhìn tới bộ đếm này.
:::

## Bài tập

::: solution exr:anbv-trivial
1. Đây là cận tầm thường $E^*(x, q) \le C_1 \frac{x \log x}{q}$ trong chứng minh của @cor:anbv-weighted. Tổng của $\frac1q$ trên $q \le Q$ là $O(\log x)$.
2. Với $y \le x$, ta có $\pi(y; q, a) \le \pi(x; q, a) = O\big( \frac{x}{\varphi(q) \log x} \big)$, vì $\frac xq \ge \sqrt x$. Các lũy thừa nguyên tố $p^j$ với $j \ge 2$ thêm $O(\sqrt x)$ vào $\psi$. Vậy $\psi(y; q, a) = O\big( \frac{x}{\varphi(q)} + \sqrt x \big)$, và $E^*(x, q)$ có cùng cận đó. Ta lấy tổng trên $q \le Q \le \sqrt x$, dùng @lem:anbv-phi-sum và được $O(x \log x)$. Định lý phải tiết kiệm được lũy thừa $(\log x)^{A + 1}$ và một hằng số.
:::

::: solution exr:anbv-from-grh
Theo @eq:anbv-under-grh, tổng là $O(Q \sqrt x \log^2 x)$ với một hằng số tuyệt đối. Với $Q \le \sqrt x \, (\log x)^{-A - 2}$, số này là $O(x (\log x)^{-A})$.
:::

::: solution exr:anbv-totient-sum
Mỗi $q \le Q$ là một tích của các lũy thừa của những số nguyên tố $p \le Q$, và $\frac1\varphi$ là hàm nhân tính. Vậy
$$ \sum_{q \le Q} \frac{1}{\varphi(q)} \le \prod_{p \le Q} \Big( 1 + \sum_{j \ge 1} \frac{1}{p^{j - 1}(p - 1)} \Big) \le \exp\Big( \sum_{p \le Q} \frac{p}{(p - 1)^2} \Big) . $$
Vì $\frac{p}{(p - 1)^2} = \frac1p + O(p^{-2})$, số mũ là $\log\log Q + O(1)$ theo @thm:ands-mertens.
:::

::: solution exr:anbv-zeta-product
Ta có $p^2 - p + 1 = \frac{p^3 + 1}{p + 1} = \frac{p^6 - 1}{(p^3 - 1)(p + 1)}$. Vậy
$$ 1 + \frac{1}{p(p - 1)} = \frac{p^6 - 1}{p (p^3 - 1)(p^2 - 1)} = \frac{1 - p^{-6}}{(1 - p^{-2})(1 - p^{-3})} . $$
Các tích trên mọi $p$ của ba thừa số hội tụ tuyệt đối, và chúng bằng $\frac{1}{\zeta(6)}$, $\zeta(2)$ và $\zeta(3)$. Tích trên $p \le 7$ là $\frac32 \cdot \frac76 \cdot \frac{21}{20} \cdot \frac{43}{42} = 1.88125$.
:::

::: solution exr:anbv-theta-cost
1. Hiệu là tổng của $\log p$ trên các $p^j \le y$ với $j \ge 2$ trong lớp đó. Có nhiều nhất $\sqrt x$ số nguyên tố $p \le \sqrt x$, và mỗi số cho nhiều nhất $\log x$. Cận $\pi(\sqrt x) = O\big( \frac{\sqrt x}{\log x} \big)$ của Chebyshev tiết kiệm được lôgarit.
2. Mọi bình phương lẻ là 1 modulo 8, và các bình phương cho phần chính. Với $x = 10^6$, hiệu là 1102.4 khi $q = 1$, và là 1010.3 khi $q = 8$ và $a = 1$. Trong lớp 3 chỉ có các lũy thừa lẻ với $j \ge 3$. Chúng cho khoảng $\frac14 x^{1/3} = 25$. Giá trị thật là 29.7.
:::

::: solution exr:anbv-abel
Đặt $c_q = \frac{q}{\varphi(q)} f(q)$ và dùng phép lấy tổng từng phần với thừa số $\frac1t$:
$$ \sum_{R < q \le Q} \frac{f(q)}{\varphi(q)} = \sum_{R < q \le Q} \frac{c_q}{q} = \frac{F(Q)}{Q} - \frac{F(R)}{R} + \int_R^Q \frac{F(t)}{t^2} \, dt . $$
Với $f(q) = \sum^*_{\chi} \max_y |\psi(y, \chi)|$, định lý cho $F(t) \le C_2 (x + x^{5/6} t + x^{1/2} t^2) L^4$ với $L = \log x$. Ta bỏ số hạng âm. Các số hạng chứa $x$ cho $\frac xQ + x \big( \frac1R - \frac1Q \big) = \frac xR$. Các số hạng tiếp theo cho $x^{5/6} \big( 1 + \log \frac QR \big)$, và các số hạng cuối cho nhiều nhất $2 x^{1/2} Q$. Với $R = R_1$ và thừa số $C(1 + L)$, đây là @eq:anbv-large-conductors.
:::

::: solution exr:anbv-sieve-weight
1. Mỗi số nguyên tố $p \mid q$ chỉ là ước của $d$, chỉ là ước của $d'$, hoặc là ước của cả hai. Vậy có $3^{\omega(q)}$ cặp.
2. Ta đi theo chứng minh của @cor:anbv-weighted với $L = \log x$. Tổng với bình phương của trọng số là $\sum \frac{\mu(q)^2 9^{\omega(q)}}{q} \le \prod_{p \le Q} \big( 1 + \frac9p \big) = O(L^9)$. Theo bất đẳng thức Cauchy, tổng cần tìm là $O_A\big( (x L^{10})^{1/2} (x L^{-A_1})^{1/2} \big)$ nếu $Q \le \sqrt x \, L^{-A_1 - 5}$. Ta cần $A_1 = 2A + 10$, và khi đó $A_1 + 5 = 2A + 15$.
:::

::: solution exr:anbv-squarefree-shift
Từ $\mu(m)^2 = \sum_{d^2 \mid m} \mu(d)$, số cần tìm là $\sum_{d < \sqrt x} \mu(d) \, \pi(x; d^2, 1)$. Các môđun là những số chính phương. Đặt $L = \log x$, $B = A + 5$ và $D = x^{1/4} L^{-B/2}$. Với $d \le D$, các môđun $d^2 \le \sqrt x \, L^{-B}$ là những số khác nhau, nên @cor:anbv-pi-form chặn tổng các sai số của chúng bởi $O_A(x L^{-A})$. Với $d > D$, ta dùng $\pi(x; d^2, 1) \le \frac{x}{d^2}$, và các $d$ này cho $O\big( \frac xD \big) = O(x^{3/4} L^{B/2})$. Các số hạng chính là $\operatorname{li}(x) \sum_{d \le D} \frac{\mu(d)}{\varphi(d^2)}$ với $\varphi(d^2) = d \, \varphi(d)$. Phần đuôi của chuỗi này là $O(D^{-1/2})$, và tổng đầy đủ là $\prod_p \big( 1 - \frac{1}{p(p - 1)} \big) = 0.373956$.

Với $x = 10^6$, số cần tìm là 29397, và số hạng chính là 29402.8.
:::

::: solution exr:anbv-omega-shift
Đặt $L = \log x$. Số $p - 1 < x$ có nhiều nhất hai thừa số nguyên tố lớn hơn $x^{1/3}$. Vậy tổng là $\sum_{\ell \le x^{1/3}} \pi(x; \ell, 1) + O(\pi(x))$, trong đó $\ell$ là số nguyên tố. Với $x$ lớn, ta có $x^{1/3} \le \sqrt x \, L^{-6}$, và @cor:anbv-pi-form với $A = 1$ cho $\operatorname{li}(x) \sum_{\ell \le x^{1/3}} \frac{1}{\ell - 1} + O\big( \frac xL \big)$. Theo Mertens, tổng cuối là $\log\log x + O(1)$. Cuối cùng $\operatorname{li}(x) = \pi(x) + O(x L^{-2})$. Với $x = 10^6$, trung bình của $\omega(p - 1)$ là 3.518, và $\log\log x = 2.626$.
:::

::: solution exr:anbv-phi-shift
Như trong @exr:ansg-totient-mean, tổng là $\sum_{d < x} \frac{\mu(d)}{d} \pi(x; d, 1)$. Đặt $L = \log x$ và $D = \sqrt x \, L^{-A - 5}$. Với $d \le D$, các sai số có tổng là $O_A(x L^{-A})$ theo @cor:anbv-pi-form. Với $d > D$, các số hạng không vượt quá $\frac{x}{d^2}$, và tổng của chúng là $O\big( \frac xD \big) = O(\sqrt x \, L^{A + 5})$. Các số hạng chính là $\operatorname{li}(x) \sum_{d \le D} \frac{\mu(d)}{d \, \varphi(d)}$, và phần đuôi của chuỗi là $O(D^{-1/2})$. Với $x = 10^6$, tổng là 29360.9 và số hạng chính là 29402.8.
:::

::: solution exr:anbv-almost-all
Đặt $L = \log x$. Ta dùng @thm:anbv-bombieri-vinogradov với $2A$ thay cho $A$, nên $B = 2A + 5$. Cho $Q_1 < q \le 2Q_1$ với $Q_1 = 2^{-j} Q$ và $j \ge 1$. Một ngoại lệ $q$ có $E^*(x, q) > \frac{x}{\varphi(q) L^A} \ge \frac{x}{2 Q_1 L^A}$. Tổng của mọi $E^*(x, q)$ là $O_A(x L^{-2A})$. Vậy khối này có $O_A(Q_1 L^{-A})$ ngoại lệ, và tổng trên các khối là $O_A(Q L^{-A})$.
:::

::: solution exr:anbv-fixed-class
Không bước nào trở nên dễ hơn. Lớp chỉ có mặt trong @eq:anbv-class-formula, qua các thừa số $\overline{\chi(a)}$. Dòng tiếp theo thay chúng bằng giá trị tuyệt đối 1, và từ đó trở đi cận là như nhau với mọi $a$. Với một lớp riêng lẻ, ta sẽ phải dùng sự triệt tiêu giữa các số $\psi(y, \chi)$. Chứng minh này vứt bỏ sự triệt tiêu đó.
:::

::: solution exr:anbv-least-prime
Cho $Q_1$ lớn, và đặt $x = Q_1^2 (\log Q_1)^{19}$ và $L = \log x$. Khi đó $L \le 3 \log Q_1$, và $\frac{x}{L^{18}} \ge 3^{-18} Q_1^2 \log Q_1 \ge 4 Q_1^2$. Vậy $2Q_1 \le \sqrt x \, L^{-9}$, và ta áp dụng được @exr:anbv-almost-all với $A = 2$ cho các $q \le 2Q_1$. Trừ nhiều nhất $O(Q_1 L^{-2})$ ngoại lệ, ta có $\theta(x; q, a) \ge \frac{x}{\varphi(q)} \big( 1 - \frac{1}{L^2} \big) - O(\sqrt x)$ với mọi $a$ nguyên tố cùng nhau với $q$. Số hạng cuối nhỏ hơn một nửa số hạng đầu, vì $\frac{x}{\varphi(q)} \ge \sqrt x \, L^9$. Vậy lớp $a$ chứa một số nguyên tố $p \le x$. Với $q > Q_1$, số này không vượt quá $q^2 (\log q)^{19}$.

Bây giờ lấy $Q_1 = 2^{-j} Q$ với $j \ge 1$ và $Q_1 > \sqrt Q$. Ở đó $L \ge \log Q$, và số các ngoại lệ cộng lại là $O\big( \frac{Q}{\log^2 Q} \big)$. Các $q \le 2 \sqrt Q$ có thể đều là ngoại lệ.
:::

::: solution exr:anbv-prime-plus-product
Ta có $R(n) = \sum_{p < n} \tau(n - p)$. Đặt $L = \log n$ và $D_0 = \sqrt n \, L^{-6}$. Hằng số $c_1$ dưới đây là tuyệt đối.

*Các số nguyên tố là ước của $n$.* Có $O(L)$ số như vậy, và $\tau(m) = O(m^{1/4})$. Chúng cho $O(\sqrt n)$. Với $p \nmid n$, mỗi ước $d$ của $n - p$ nguyên tố cùng nhau với $n$, vì một ước nguyên tố chung sẽ là ước của $p$.

*Tính đối xứng.* Như trong @eq:anbv-symmetry, ta đếm hai lần các $d$ với $d^2 < n - p$:
$$ R(n) = 2 \sum_{\substack{d < \sqrt n \\ \gcd(d, n) = 1}} \pi(n - d^2; d, n) + O(\sqrt n) . $$
Ở đây độ dài $n - d^2$ phụ thuộc vào $d$. Vậy với $d \le D_0$, ta cần @cor:anbv-pi-form với giá trị lớn nhất theo $y$. Các sai số có tổng là $O\big( \frac nL \big)$. Ta thay $\operatorname{li}(n - d^2)$ bằng $\operatorname{li}(n)$. Việc này tốn $O\big( \sum_{d \le D_0} \frac{d^2}{\varphi(d)} \big) = O(D_0^2)$. Khoảng trống $D_0 < d < \sqrt n$ cho $O\big( \frac{n \log L}{L} \big)$, như trong @eq:anbv-gap.

*Tổng theo $d$.* Còn phải tìm $G = \sum \frac{1}{\varphi(d)}$ trên $d \le D_0$ với $\gcd(d, n) = 1$. Xét hàm $f(d) = \frac{d}{\varphi(d)}$ với $\gcd(d, n) = 1$ và $f(d) = 0$ trong trường hợp còn lại. Hàm này nhân tính, với $f(p^j) = f(p)$. Vậy $f = \mathbf 1 * g$, trong đó $g$ bằng 0 tại các số có ước chính phương lớn hơn 1, $g(p) = \frac{1}{p - 1}$ với $p \nmid n$ và $g(p) = -1$ với $p \mid n$. Khi đó
$$ G = \sum_{d \le D_0} \frac{f(d)}{d} = \sum_{e \le D_0} \frac{g(e)}{e} \Big( \log \frac{D_0}{e} + O(1) \Big) = C(n) \log D_0 + O\Big( \sum_{e = 1}^\infty \frac{|g(e)|}{e} (1 + \log e) \Big) . $$
Ở đây $\sum \frac{g(e)}{e} = C(n)$ là tích Euler, và phần đuôi của nó sau $D_0$ nhân với $\log D_0$ là một phần của số hạng sai số.

*Sai số.* Đặt $W = \sum \frac{|g(e)|}{e} \le C \prod_{p \mid n} \big( 1 + \frac1p \big) \le C \frac{n}{\varphi(n)} = O(\log\log n)$, theo cận dưới của $\varphi(n)$ trong Mục 1.8. Với $e$ không có ước chính phương, ta viết $\log e = \sum_{p \mid e} \log p$. Vậy
$$ \sum_e \frac{|g(e)|}{e} \log e \le W \sum_p \frac{|g(p)| \log p}{p} \le W \Big( c_1 + \sum_{p \mid n} \frac{\log p}{p} \Big) . $$
Trong tổng cuối, các số nguyên tố $p \le L$ cho nhiều nhất $\log L + O(1)$. Có nhiều nhất $\frac{L}{\log L}$ số nguyên tố $p > L$ là ước của $n$, và mỗi số cho nhiều nhất $\frac{\log L}{L}$. Vậy sai số là $O((\log\log n)^2)$.

*Gộp lại.* Ta có $R(n) = 2 \big( \frac nL + O\big( \frac{n}{L^2} \big) \big) \big( C(n) (\frac L2 - 6 \log L) + O(\log^2 L) \big) + O\big( \frac{n \log L}{L} \big)$. Vì $C(n) \le C$, đây chính là khẳng định cần chứng minh. Sự hội tụ rất chậm: với số nguyên tố $n = 999983$, thương $\frac{R(n)}{n}$ là 1.958 và $C(n) = 1.944$, nhưng với $n = 10^6$ thì chúng là 0.604 và 0.494.
:::

::: solution exr:anbv-bdh-asymptotic
Đặt $L = \log x$.

1. Bình phương là $\psi(x; q, a)^2 - \frac{2x}{\varphi(q)} \psi(x; q, a) + \frac{x^2}{\varphi(q)^2}$. Theo @lem:anbv-small-conductors, $\psi(x) = x + O\big( \frac xL \big)$. Tổng của $\psi(x; q, a)$ trên các lớp là $\psi(x) + O(L^2)$. Vậy hai số hạng cuối cho $-\frac{x^2}{\varphi(q)} \big( 1 + O\big( \frac1L \big) \big)$. Theo @lem:anbv-phi-sum, tổng của chúng trên $q \le x$ là $-Cx^2 L + O(x^2)$. Số hạng thứ nhất là tổng trên các cặp với $m \equiv n$.

2. Với $m = n = p^j$, có $x - \frac xp + O(1)$ số $q \le x$ không chia hết cho $p$. Từ $\psi(x) = x + O\big( \frac xL \big)$ và phép lấy tổng từng phần, ta được $\sum_{n \le x} \Lambda(n)^2 = xL + O(x)$. Theo @thm:ands-mertens, phần với $\frac xp$ không vượt quá $x \sum_{p^j \le x} \frac{\log^2 p}{p} = O(xL^2)$.

3. Với $m < n$, các $q$ là các ước của $n - m$, và $q \le x$ đúng với mọi ước này. Nếu $\gcd(q, mn) > 1$, thì một số nguyên tố là ước của $q$, $m$ và $n$, nên $m$ và $n$ là các lũy thừa của cùng một số nguyên tố $p \le \sqrt x$. Có $O(\sqrt x \, L^2)$ cặp như vậy, và mỗi cặp có trọng số $O(L^2 x^{1/8})$. Khi không có chúng, ta có $\tau(n - m)$, và khi có chúng, thay đổi là $O(x)$.

4. Như trong @eq:anbv-symmetry, $\tau(n - m)$ bằng hai lần số các $q \mid n - m$ với $q^2 < n - m$, cộng 1 nếu đó là số chính phương. Các số chính phương cho nhiều nhất $\sum_m \Lambda(m) \sqrt x \, L = O(x^{3/2} L)$. Vậy tổng của bước 3 là
$$ 4 \sum_{m \le x} \Lambda(m) \sum_{q^2 < x - m} \big( \psi(x; q, m) - \psi(m + q^2; q, m) \big) + O(x^2) . $$
Theo bước 3, ta có thể đòi hỏi $\gcd(q, m) = 1$. Đặt $Q_0 = \sqrt x \, L^{-6}$.

 *Các môđun $q \le Q_0$.* Biểu thức trong ngoặc là $\frac{x - m - q^2}{\varphi(q)}$ với sai số không quá $2E^*(x, q)$. Theo @thm:anbv-bombieri-vinogradov với $A = 1$, các sai số này có tổng là $O\big( \frac xL \big)$, với cùng một hằng số cho mọi $m$. Tổng theo $m$ cho $O\big( \frac{x^2}{L} \big)$.

 *Các môđun $Q_0 < q < \sqrt x$.* Theo @thm:anls-brun-titchmarsh, biểu thức trong ngoặc là $O\big( \frac{x}{\varphi(q)} + \sqrt x \big)$. Theo @eq:anbv-gap, các $q$ này cho $O(x \log L)$ với mỗi $m$, và tổng cộng $O(x^2 \log L)$.

 *Số hạng chính.* Nó là $4 \sum_m \Lambda(m) \sum_q \frac{x - m - q^2}{\varphi(q)}$ trên $q \le Q_0$ với $q^2 < x - m$ và $\gcd(q, m) = 1$. Ta bỏ đi ba thứ. Các số hạng với $q^2$ là $O(Q_0^2)$ với mỗi $m$. Với $m = p^j$, các $q$ có $p \mid q$ cho nhiều nhất $4x \sum_{p^j \le x} \log p \cdot \frac{C(1 + L)}{p - 1} = O(xL^3)$. Điều kiện $q^2 < x - m$ chỉ có tác dụng với $x - m \le Q_0^2 = x L^{-12}$, và ở đó tổng bên trong là $O(x L^{-11})$. Phần còn lại là
$$ 4 \Big( \frac{CL}{2} + O(\log L) \Big) \sum_{m \le x} \Lambda(m) (x - m) = 4 \Big( \frac{CL}{2} + O(\log L) \Big) \Big( \frac{x^2}{2} + O\Big( \frac{x^2}{L} \Big) \Big) = Cx^2 L + O(x^2 \log L) . $$
Tổng theo $m$ là tích phân $\int_0^x \psi(u) \, du$.

Các số hạng $Cx^2 L$ của bước 1 và bước 4 triệt tiêu nhau, và còn lại $x^2 L$ của bước 2.
:::

::: solution exr:anbv-gallagher
1. Hãy nhân ra: $\frac{L'}{L}(1 - 2LG + L^2G^2) = \frac{L'}{L} - 2L'G + L'LG^2$.
2. Đặt $\sigma = 1 + \frac{1}{\log x}$. Với $\operatorname{Re} s = \sigma$, ta có $L(s, \chi) G(s, \chi) = \sum_n c(n) \chi(n) n^{-s}$ với $c(n) = \sum_{d \mid n, \, d \le z} \mu(d)$. Vậy $c(1) = 1$, $c(n) = 0$ với $1 < n \le z$, và $|c(n)| \le \tau(n)$. Ta cắt $n > z$ thành các khối $N < n \le 2N$ với $N = 2^i z$. Theo @thm:anls-multiplicative và @eq:anbv-three-bounds, trung bình bình phương của một khối không vượt quá
$$ (N + R^2) \sum_{N < n \le 2N} \frac{\tau(n)^2}{n^{2\sigma}} = O\Big( \Big( 1 + \frac{R^2}{N} \Big) (1 + \log N)^3 N^{-2/\log x} \Big) . $$
Áp dụng bất đẳng thức tam giác cho các căn bậc hai, ta được $\big( 1 + \frac{R}{\sqrt z} \big) \sum_i (1 + \log N)^{3/2} N^{-1/\log x}$. Với $N = 2^i z$, tổng cuối là $O(\log^{5/2} x)$. Ta bình phương nó.
3. Đây là một bài đọc. Theo phần 2, phần thứ nhất là nhỏ ở bên phải của 1. Hai phần kia không có $L$ ở mẫu số, nên đường lấy tích phân có thể dời vào dải tới hạn, và các không điểm không có vai trò gì. Ở đó ta cần các giá trị trung bình của $L$, $L'$ và $G$.
:::

::: solution exr:anbv-compute
Có $664579$ số nguyên tố không vượt quá $10^7$.

| $Q$ | Tổng của các sai số lớn nhất với $q \le Q$ | Tỉ lệ so với $\pi(10^7)$ | Tỉ lệ khi $x = 10^6$ |
| --- | --- | --- | --- |
| 10 | 2441 | 0.4 phần trăm | 1.1 phần trăm |
| 100 | 12217 | 1.8 phần trăm | 5.9 phần trăm |
| 1000 | 73059 | 11.0 phần trăm | 35.0 phần trăm |
| 3162 | 172293 | 25.9 phần trăm | |

Với cùng $Q$, tỉ lệ giảm khoảng $\sqrt{10} = 3.16\dots$ lần khi đi từ $10^6$ tới $10^7$. Tại $Q = \sqrt x$, tỉ lệ là 35.0 phần trăm với $10^6$ và 25.9 phần trăm với $10^7$. Lệnh `go test -v ./T3/average -run TestLevel -args -level 10000000` trong thư mục `examples` in ra bảng này.
:::

::: solution exr:anbv-lean
Hiệu của hai tổng là một tổng, và ta so sánh nó theo từng số hạng với tổng ở vế phải. Với $\gcd(n, q) = 1$, bước `h1` là $\chi^*(n) = \chi(n)$. Trong trường hợp còn lại, `h0` nói rằng $\chi(n) = 0$, và $|\chi^*(n)| \le 1$ là đủ.

```lean
import Mathlib
open Finset ArithmeticFunction

theorem change {q : ℕ} [NeZero q] (χ : DirichletCharacter ℂ q) (N : ℕ) :
    ‖∑ n ∈ Icc 1 N, (vonMangoldt n : ℂ) * χ n -
        ∑ n ∈ Icc 1 N, (vonMangoldt n : ℂ) * χ.primitiveCharacter n‖ ≤
      ∑ n ∈ Icc 1 N with ¬ n.Coprime q, vonMangoldt n := by
  rw [← sum_sub_distrib, sum_filter]
  refine (norm_sum_le _ _).trans (sum_le_sum fun n _ => ?_)
  by_cases h : n.Coprime q
  · have h1 : χ.primitiveCharacter n = χ n := by
      simpa using χ.primitiveCharacter_apply_of_isCoprime
        (Nat.isCoprime_iff_coprime.2 h)
    rw [ite_eq_right (not_not.2 h)]
    exact le_of_eq (by rw [h1, sub_self, norm_zero])
  · have h0 : χ n = 0 := χ.map_nonunit fun u => h ((ZMod.isUnit_iff_coprime n q).1 u)
    rw [ite_eq_left h, h0, mul_zero, zero_sub, norm_neg, norm_mul, Complex.norm_real,
      Real.norm_of_nonneg vonMangoldt_nonneg]
    exact mul_le_of_le_one_right vonMangoldt_nonneg (DirichletCharacter.norm_le_one _ _)
```
:::
