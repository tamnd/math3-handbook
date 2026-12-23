---
title: "Các dạng khác"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/05-anbv-forms.md
source_hash: "b88a2838"
translator: agent
reviewed_by: ""
---

Các ứng dụng cần $\pi$ thay cho $\psi$, cần các trọng số, và cần các hàm khác $\Lambda$. Hai dạng đầu suy ra từ định lý. Dạng thứ ba cần một chứng minh mới.

## Các dạng cho số nguyên tố

::: corollary cor:anbv-pi-form (Các dạng cho $\theta$ và $\pi$)
Cho $A > 0$ và $B = A + 5$. Với $x \ge 3$ và $Q \le \sqrt x \, (\log x)^{-B}$
$$ \sum_{q \le Q} \ \max_{2 \le y \le x} \ \max_{\gcd(a, q) = 1} \Big| \pi(y; q, a) - \frac{\operatorname{li}(y)}{\varphi(q)} \Big| = O_A\Big( \frac{x}{(\log x)^A} \Big) . $$ {#eq:anbv-pi-form}
Điều này cũng đúng với $\theta(y; q, a)$ và $\frac{y}{\varphi(q)}$.
:::

::: proof
*Dạng cho $\theta$.* Với $y \le x$, hiệu $\psi(y; q, a) - \theta(y; q, a)$ ít nhất là 0. Nó không vượt quá tổng của $\log p$ theo mọi lũy thừa $p^j \le x$ có $j \ge 2$. Một số nguyên tố $p \le \sqrt x$ cho nhiều nhất $\log x$, nên theo @thm:cheb-bounds, tổng này không vượt quá $\pi(\sqrt x) \log x = O(\sqrt x)$. Với mọi $q \le Q$ cộng lại, ta có $O(Q \sqrt x) = O(x (\log x)^{-B})$.

*Dạng cho $\pi$.* Cố định $q$ và $a$, và đặt $\Delta(t) = \theta(t; q, a) - \frac{t}{\varphi(q)}$. Gọi $\Delta^*$ là giá trị lớn nhất của $|\Delta(t)|$ trên $2 \le t \le x$ và trên mọi $a$. Phép lấy tổng từng phần (@thm:ands-partial-summation) và tích phân từng phần cho
$$ \pi(y; q, a) = \frac{\theta(y; q, a)}{\log y} + \int_2^y \frac{\theta(t; q, a)}{t \log^2 t} \, dt , \qquad \operatorname{li}(y) = \frac{y}{\log y} - \frac{2}{\log 2} + \int_2^y \frac{dt}{\log^2 t} . $$
Ta chia công thức thứ hai cho $\varphi(q)$ rồi trừ:
$$ \pi(y; q, a) - \frac{\operatorname{li}(y)}{\varphi(q)} = \frac{\Delta(y)}{\log y} + \int_2^y \frac{\Delta(t)}{t \log^2 t} \, dt + \frac{2}{\varphi(q) \log 2} . $$ {#eq:anbv-pi-from-theta}
Vì $\frac{1}{\log y} + \int_2^y \frac{dt}{t \log^2 t} = \frac{1}{\log 2}$, vế phải có giá trị tuyệt đối không vượt quá $\frac{\Delta^*}{\log 2} + \frac{2}{\varphi(q) \log 2}$, với mọi $y$ và $a$. Bây giờ ta cộng theo $q$. Các số hạng thứ nhất cho dạng của $\theta$, và các số hạng thứ hai cho $O(\log x)$ theo @lem:anbv-phi-sum.
:::

Tích phân trong @eq:anbv-pi-from-theta cần $\Delta(t)$ với mọi $t \le y$. Vậy ngay cả với $y = x$, chứng minh vẫn dùng giá trị lớn nhất theo $y$ trong định lý.

## Một trọng số ở phía trước

Trong một cái sàng, nhiều cặp $(d, d')$ dẫn tới cùng một môđun $q$, và khi đó sai số ứng với $q$ được tính $\tau(q)$ lần hoặc nhiều hơn.

::: corollary cor:anbv-weighted (Dạng có trọng số)
Cho $A > 0$, cho $k \ge 1$ là một số nguyên, và đặt $B = 2A + 4^k + 6$. Với $x \ge 3$ và $Q \le \sqrt x \, (\log x)^{-B}$
$$ \sum_{q \le Q} \tau(q)^k E^*(x, q) = O_{A, k}\Big( \frac{x}{(\log x)^A} \Big) . $$ {#eq:anbv-weighted}
:::

::: proof
Đặt $L = \log x$ và cho $Q \ge 2$. Với $Q < 2$, chỉ có $q = 1$ xuất hiện, và trọng số của nó là 1.

*Một cận tầm thường.* Một lớp modulo $q \le x$ có nhiều nhất $\frac xq + 1 \le \frac{2x}{q}$ phần tử không vượt quá $x$, nên $\psi(y; q, a) \le \frac{2xL}{q}$. Theo chứng minh của @lem:anbv-phi-sum, $\frac{q}{\varphi(q)} = \sum_{d \mid q} \frac{\mu(d)^2}{\varphi(d)} \le \sum_{d \le q} \frac{1}{\varphi(d)} \le C(1 + L)$. Vậy $\frac{y}{\varphi(q)} \le C(1 + L) \frac xq$, và $E^*(x, q) \le C_1 \frac{xL}{q}$ với một $C_1$ tuyệt đối.

*Bất đẳng thức Cauchy.* Ta viết $\tau(q)^k E^* = \tau(q)^k \sqrt{E^*} \cdot \sqrt{E^*}$ và dùng @thm:cauchy-schwarz:
$$ \sum_{q \le Q} \tau(q)^k E^*(x, q) \le \Big( C_1 x L \sum_{q \le Q} \frac{\tau(q)^{2k}}{q} \Big)^{1/2} \Big( \sum_{q \le Q} E^*(x, q) \Big)^{1/2} . $$ {#eq:anbv-cauchy}

*Tổng có $\tau$.* Hàm $\tau(q)^{2k}$ là nhân tính, và $\tau(p) = 2$. Vậy
$$ \sum_{q \le Q} \frac{\tau(q)^{2k}}{q} \le \prod_{p \le Q} \Big( 1 + \frac{4^k}{p} + \sum_{j \ge 2} \frac{(j + 1)^{2k}}{p^j} \Big) \le \exp\Big( \sum_{p \le Q} \frac{4^k}{p} + O_k(1) \Big) = O_k\big( L^{4^k} \big) . $$
Ở đây ta đã dùng $1 + u \le e^u$ và công thức Mertens @eq:ands-mertens-second. Các số hạng có $j \ge 2$ là $O_k(p^{-2})$.

*Kết thúc.* Theo @thm:anbv-bombieri-vinogradov với $A_1 = 2A + 4^k + 1$ thay cho $A$, tổng cuối trong @eq:anbv-cauchy là $O(x L^{-A_1})$ với $Q \le \sqrt x \, L^{-A_1 - 5}$, và $A_1 + 5 = B$. Vậy tích của hai căn là $O_{A,k}\big( x L^{(1 + 4^k - A_1)/2} \big) = O_{A,k}(x L^{-A})$.
:::

Với $k = 1$ và $A = 1$ ta được $B = 12$. Với các ứng dụng, một $B$ cố định bất kỳ là đủ.

## Hàm Möbius

Các tổng của $\mu(n)$ trong các lớp không có số hạng chính, và một định lý có cùng dạng là đúng. Vì sao nó không phải là một hệ quả? Với $\Lambda$, việc đổi từ $\chi$ sang $\chi^*$ gần như không tốn gì, vì trong các số $n$ có ước chung lớn hơn 1 với $q$, chỉ có ít lũy thừa nguyên tố. Nhưng $\mu(n) \ne 0$ với nhiều số $n$ như vậy. Chi phí sẽ có độ lớn cỡ $y$. Vậy ta cần một công thức chính xác cho việc đổi này.

::: lemma lem:anbv-mobius-change (Trở về đặc trưng nguyên thủy)
Đặt $M(y, \chi) = \sum_{n \le y} \mu(n) \chi(n)$. Cho $\chi$ là một đặc trưng modulo $q$, được cảm sinh bởi đặc trưng nguyên thủy $\chi^*$ modulo $r$. Khi đó
$$ M(y, \chi) = \sum_{d} \chi^*(d) \, M\Big( \frac yd, \chi^* \Big) , $$ {#eq:anbv-mobius-change}
trong đó $d$ chạy trên các số nguyên $1 \le d \le y$ mà mọi ước nguyên tố đều là ước của $q$ và không là ước của $r$.
:::

::: proof
Đặt $h(d) = \chi^*(d)$ nếu mọi ước nguyên tố của $d$ là ước của $q$, và $h(d) = 0$ trong trường hợp còn lại. Nếu một ước nguyên tố của $d$ là ước của $r$, thì $\chi^*(d) = 0$. Khẳng định nói rằng $\mu\chi = (\mu\chi^*) * h$. Hai vế đều nhân tính, nên ta xét một lũy thừa nguyên tố $p^j$ với $j \ge 1$. Nếu $p \nmid q$, thì $h(p^i) = 0$ với $i \ge 1$ và hai vế đều là $\mu(p^j) \chi^*(p^j)$. Nếu $p \mid q$, vế trái bằng 0. Vế phải là $h(p^j) - \chi^*(p) h(p^{j - 1}) = \chi^*(p^j) - \chi^*(p) \chi^*(p^{j - 1}) = 0$.
:::

::: example ex:anbv-mobius-change
Cho $q = 2$, nên $\chi^* = 1$ và $d = 1, 2, 4, \dots$ Với $M(y) = \sum_{n \le y} \mu(n)$ ta có $M(10) = -1$, $M(5) = -2$, $M(2) = 0$ và $M(1) = 1$. Tổng của bốn số này là $-2$. Tổng theo các $n \le 10$ lẻ là $\mu(1) + \mu(3) + \mu(5) + \mu(7) + \mu(9) = 1 - 3 = -2$.
:::

::: theorem thm:anbv-mobius (Định lý cho hàm Möbius)
Cho $A > 0$ và $B = A + 5$. Với $x \ge 3$ và $Q \le \sqrt x \, (\log x)^{-B}$
$$ \sum_{q \le Q} \ \max_{y \le x} \ \max_{\gcd(a, q) = 1} \Big| \sum_{\substack{n \le y \\ n \equiv a \, (q)}} \mu(n) \Big| = O_A\Big( \frac{x}{(\log x)^A} \Big) . $$ {#eq:anbv-mobius}
Chứng minh này không cho cách nào để tính hằng số.
:::

::: proof
Đặt $L = \log x$ và $R_1 = L^{A + 5}$.

*Bước 1: giá trị trung bình.* Với mọi số thực $z \ge 1$ và mọi số nguyên $R \ge 1$
$$ \sum_{r \le R} \frac{r}{\varphi(r)} {\sum_{\chi \bmod r}}^{\!\!*} \, \max_{y \le z} |M(y, \chi)| = O\big( (z + z^{5/6} R + z^{1/2} R^2) \log^4 2z \big) . $$ {#eq:anbv-mobius-mean}
Với $z < 2$, vế trái không vượt quá $R^2$, nên cho $z \ge 2$. Ta theo chứng minh của @thm:anbv-vaughan-mean, với @lem:anex-vaughan-mobius và $V = U$.

- Với $R > \sqrt z$, lấy $b_n = \mu(n)$ trong Bước 1 ở đó. Với $r = 1$, dùng $|M(y)| \le z$.
- Các số hạng $\mu_{\le U}$ và $\mu_{\le V}$ cho nhiều nhất $2U$ với mỗi $\chi$, thay cho $T_1$.
- Không có tổng nào chứa lôgarit, nên $T_2$ không xuất hiện.
- Thay cho $c_k$ là $c_k' = \sum \mu(m) \mu(d)$ theo $md = k$ với $m, d \le U$, và $|c_k'| \le \tau(k)$. Với $k \le U$ ta có $\sum \tau(k) \le U(1 + \log U)$, nên cận $O(U R^{5/2} \log^2 2z)$ của Bước 5 vẫn đúng. Trong các khối, $A^2 = O(K \log^3 2z)$, nên ở đó $\log^2 2z$ trở thành $\log^{5/2} 2z$.
- Trong $T_4$, hệ số $\Lambda(m)$ trở thành $\mu(m)$, và $A^2 \le 2M$. Cận này nhỏ hơn trước.

Với $O(\log 2z)$ khối, không có lũy thừa nào của lôgarit lớn hơn lũy thừa bậc bốn. Bước 7 không cần thay đổi gì.

*Bước 2: mọi môđun.* Theo @eq:anch-class-sum, tổng trên một lớp không vượt quá $\frac{1}{\varphi(q)} \sum_\chi |M(y, \chi)|$, lấy theo mọi đặc trưng modulo $q$, kể cả đặc trưng chính. Ta thay @eq:anbv-mobius-change vào. Một cặp $r$ và $d$ xuất hiện với $q$ nếu $r \mid q$, $\gcd(d, r) = 1$ và mọi ước nguyên tố của $d$ là ước của $q$. Gọi $\operatorname{rad}(d)$ là tích của các ước nguyên tố của $d$. Khi đó điều kiện là $r \operatorname{rad}(d) \mid q$. Theo @lem:anbv-phi-sum, tổng của $\frac{1}{\varphi(q)}$ theo các $q \le Q$ này không vượt quá $\frac{C(1 + L)}{\varphi(r) \, \varphi(\operatorname{rad}(d))}$. Vậy vế trái của @eq:anbv-mobius không vượt quá
$$ C(1 + L) \sum_{d \le x} \frac{1}{\varphi(\operatorname{rad}(d))} \sum_{r \le Q} \frac{1}{\varphi(r)} {\sum_{\chi \bmod r}}^{\!\!*} \, \max_{y \le x/d} |M(y, \chi)| . $$ {#eq:anbv-mobius-collected}
Với tổng theo $d$, ta dùng việc số
$$ K_0 = \sum_{d = 1}^\infty \frac{1}{\sqrt d \, \varphi(\operatorname{rad}(d))} = \prod_p \Big( 1 + \frac{1}{p - 1} \sum_{j \ge 1} p^{-j/2} \Big) = \prod_p \Big( 1 + \frac{1}{(p - 1)(\sqrt p - 1)} \Big) $$ {#eq:anbv-rad-sum}
là hữu hạn, vì $\sum_p p^{-3/2}$ hội tụ.

*Bước 3: các dẫn tử lớn.* Với $R_1 < r \le Q$, ta lấy các khối như trong Bước 3 của chứng minh của @thm:anbv-bombieri-vinogradov, bây giờ với $z = \frac xd$ và @eq:anbv-mobius-mean. Với một $d$, các khối cho $O\big( (\frac{z}{R_1} + z^{5/6} L + z^{1/2} Q) L^4 \big)$. Các lũy thừa $d^{-1}$, $d^{-5/6}$ và $d^{-1/2}$ đều không vượt quá $d^{-1/2}$. Vậy theo @eq:anbv-rad-sum, tổng theo $d$ tốn thừa số $K_0$. Với $C(1 + L)$ ở phía trước, ta có $O\big( (\frac{x}{R_1} + x^{5/6} L + x^{1/2} Q) L^5 \big) = O_A(x L^{-A})$.

*Bước 4: dẫn tử nhỏ và $d$ nhỏ.* Cho $r \le R_1$ và $d \le \sqrt x$, nên $z = \frac xd \ge \sqrt x$. Ta khẳng định rằng $|M(y, \chi)| = O_A\big( z \, e^{-\frac\kappa2 \sqrt L} \big)$ với mọi $y \le z$. Với $y < x^{1/4}$ điều này là tầm thường, vì $|M(y, \chi)| \le x^{1/4} \le z x^{-1/4}$. Với $x^{1/4} \le y \le z$ ta có $\log y \ge \frac L4$. Khi đó, với $x$ lớn, $r \le L^{A + 5} \le (4 \log y)^{A + 5} \le (\log y)^{A + 6}$, và @cor:ansg-mobius cho $O_A(y e^{-\kappa \sqrt{\log y}})$ với $\sqrt{\log y} \ge \frac12 \sqrt L$. Với $x$ bị chặn, mọi điều là tầm thường. Có nhiều nhất $\varphi(r)$ đặc trưng với mỗi $r$, nên trong @eq:anbv-mobius-collected các số hạng này cho nhiều nhất
$$ C(1 + L) \, R_1 \sum_{d} \frac{1}{\varphi(\operatorname{rad}(d))} \cdot O_A\Big( \frac xd \, e^{-\frac\kappa2 \sqrt L} \Big) = O_A(x L^{-A}) . $$

*Bước 5: dẫn tử nhỏ và $d$ lớn.* Với $d > \sqrt x$ ta dùng $|M(y, \chi)| \le \frac xd \le x^{3/4} d^{-1/2}$. Các số hạng này cho nhiều nhất $C(1 + L) R_1 K_0 x^{3/4} = O_A(x L^{-A})$.
:::

::: check chk:anbv-forms
1. Vì sao $\pi(y; q, a) - \frac{\operatorname{li}(y)}{\varphi(q)}$ có thể có sai số cỡ 1 với $y$ nhỏ, và vì sao điều này không gây hại trong tổng theo $q \le Q$?
2. Tính $M(6, \chi_0)$ cho đặc trưng chính modulo 6 từ @eq:anbv-mobius-change. Kiểm tra lại bằng định nghĩa.
:::
