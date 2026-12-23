---
title: "Từ cấp số cộng tới đặc trưng nguyên thủy"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/02-anbv-reduction.md
source_hash: "040b4686"
translator: agent
reviewed_by: ""
---

Lớp $a$ modulo $q$ là một trung bình theo các đặc trưng. Phần lớn các đặc trưng này thuộc về những môđun nhỏ hơn.

## Bốn đặc trưng modulo 12

Đặt $\psi(y, \chi) = \sum_{n \le y} \Lambda(n) \chi(n)$. Có bốn đặc trưng modulo 12, và chỉ một trong số đó là nguyên thủy (@ex:anch-conductors). Các đặc trưng còn lại đến từ các đặc trưng nguyên thủy modulo 1, 3 và 4, như @fig:anbv-reduction cho thấy. Tổng này thay đổi bao nhiêu nếu ta thay $\chi$ bằng đặc trưng nguyên thủy $\chi^*$ đứng sau nó?

::: figure fig:anbv-reduction {fig=t3-anbv-reduction width=0.9}
Bốn đặc trưng modulo 12, viết thành các hàng giá trị với $1 \le n \le 12$, và đặc trưng nguyên thủy cảm sinh mỗi đặc trưng đó, cùng với dẫn tử của nó. Chấm đặc là giá trị 1, chấm rỗng là giá trị $-1$, và dấu chéo nhỏ là giá trị 0. Các cột tô nền là những $n$ mà hai hàng có thể khác nhau.
:::

| Dẫn tử của $\chi$ | $\psi(10^6, \chi)$ | $\psi(10^6, \chi^*)$ | Độ lớn của hiệu |
| --- | --- | --- | --- |
| 1 | 999560.244 | 999586.597 | 26.353 |
| 3 | 715.697 | 715.004 | 0.693 |
| 4 | -835.822 | -835.822 | 0 |
| 12 | 386.774 | 386.774 | 0 |

Hai hàng của $\chi$ và $\chi^*$ chỉ khác nhau tại các $n$ có $\gcd(n, 12) > 1$. Trong các $n$ này, chỉ các lũy thừa của 2 và của 3 có $\Lambda(n) \ne 0$. Có 19 lũy thừa của 2 và 12 lũy thừa của 3 không vượt quá $10^6$, và $19 \log 2 + 12 \log 3 = 26.353$. Với dẫn tử 3, chỉ các lũy thừa của 2 có vai trò, với các dấu $-1, 1, -1, \dots$, và còn lại một số hạng $\log 2$.

::: lemma lem:anbv-reduction (Rút gọn về các đặc trưng nguyên thủy)
Cho $q \ge 1$ và $y \ge 1$.

1. Cho $\chi$ là một đặc trưng modulo $q$, và $\chi^*$ là đặc trưng nguyên thủy cảm sinh nó. Khi đó
$$ |\psi(y, \chi) - \psi(y, \chi^*)| \le \sum_{p \mid q} \Big\lfloor \frac{\log y}{\log p} \Big\rfloor \log p \le \omega(q) \log y = O(\log^2 qy) . $$ {#eq:anbv-change}
2. Cho $\gcd(a, q) = 1$. Khi đó
$$ |E(y; q, a)| \le \frac{1}{\varphi(q)} \Big( |\psi(y) - y| + \sum_{\chi \ne \chi_0} |\psi(y, \chi^*)| \Big) + \omega(q) \log y . $$ {#eq:anbv-class-bound}
Tổng chạy trên các đặc trưng modulo $q$ không phải là đặc trưng chính.
:::

::: proof
1. Gọi $r$ là dẫn tử của $\chi$. Với $\gcd(n, q) = 1$ ta có $\chi(n) = \chi^*(n)$. Với $\gcd(n, q) > 1$ ta có $\chi(n) = 0$ và $|\chi^*(n)| \le 1$. Nếu thêm $\Lambda(n) \ne 0$, thì $n$ là một lũy thừa của một số nguyên tố $p \mid q$. Có $\lfloor \frac{\log y}{\log p} \rfloor$ lũy thừa như vậy không vượt quá $y$, và mỗi lũy thừa có $\Lambda(n) = \log p$. Điều này cho hai cận đầu. Vì $2^{\omega(q)} \le q$, cận cuối không vượt quá $\frac{\log q \, \log y}{\log 2}$.

2. Theo @eq:anch-class-sum với $c_n = \Lambda(n)$ khi $n \le y$ và $c_n = 0$ khi $n > y$,
$$ E(y; q, a) = \frac{1}{\varphi(q)} \Big( \psi(y, \chi_0) - y + \sum_{\chi \ne \chi_0} \overline{\chi(a)} \, \psi(y, \chi) \Big) . $$ {#eq:anbv-class-formula}
Số hạng chính $y$ thuộc về đặc trưng chính. Đặc trưng nguyên thủy đứng sau $\chi_0$ là đặc trưng 1 modulo 1, và $\psi(y, 1) = \psi(y)$. Ta thay mỗi tổng trong $\varphi(q)$ tổng bằng tổng cho đặc trưng nguyên thủy. Theo phần thứ nhất, mỗi bước tốn không quá $\omega(q) \log y$, và thừa số $\frac{1}{\varphi(q)}$ biến tổng chi phí thành một số hạng như vậy. Cuối cùng, $|\overline{\chi(a)}| = 1$.
:::

Vế phải của @eq:anbv-class-bound không còn chứa $a$. Vậy từ đây trở đi, việc lấy giá trị lớn nhất theo $a$ không tốn gì.

## Gom theo dẫn tử

Bây giờ ta cộng theo $q \le Q$. Một đặc trưng nguyên thủy $\chi$ modulo $r$ cảm sinh đúng một đặc trưng modulo mỗi bội $q$ của $r$, và mỗi đặc trưng modulo $q$ đến từ đúng một đặc trưng nguyên thủy (@thm:anch-primitive). Vậy $\chi$ xuất hiện một lần với mỗi $q \le Q$ có $r \mid q$, và ở đó nó có thừa số $\frac{1}{\varphi(q)}$. Với $1 \le Q \le x$ và $x \ge 2$ ta có $\omega(q) \log y \le \frac{\log^2 x}{\log 2} \le 2 \log^2 x$, và ta được
$$ \sum_{q \le Q} E^*(x, q) \le \max_{y \le x} |\psi(y) - y| \sum_{q \le Q} \frac{1}{\varphi(q)} + \sum_{1 < r \le Q} \Big( \sum_{\substack{q \le Q \\ r \mid q}} \frac{1}{\varphi(q)} \Big) {\sum_{\chi \bmod r}}^{\!\!*} \, \max_{y \le x} |\psi(y, \chi)| + 2 Q \log^2 x . $$ {#eq:anbv-collected}
Số hạng đầu là phần chính, ứng với $r = 1$.

Tổng theo các bội của $r$ lớn đến mức nào? Với $r = 1$ và $Q = 10, 100, 1000$, tổng này là 4.583, 8.908 và 13.367. Nó tăng 4.3 rồi 4.5, mỗi lần $Q$ tăng gấp 10, nên nó có vẻ giống $c \log Q$ với $c$ vào khoảng 1.94.

::: lemma lem:anbv-phi-sum (Các tổng với hàm Euler)
Đặt
$$ C = \sum_{d = 1}^\infty \frac{\mu(d)^2}{d \, \varphi(d)} = \prod_p \Big( 1 + \frac{1}{p(p - 1)} \Big) = \frac{\zeta(2) \zeta(3)}{\zeta(6)} = 1.9436\ldots $$ {#eq:anbv-constant}
Với mọi số thực $K \ge 1$ và $Q \ge 1$ và mọi số nguyên $r \ge 1$, ta có các khẳng định sau.

1. $\displaystyle \sum_{k \le K} \frac{k}{\varphi(k)} \le CK$;
2. $\displaystyle \sum_{k \le K} \frac{1}{\varphi(k)} = C \log K + O(1)$, và tổng này không vượt quá $C(1 + \log K)$;
3. $\displaystyle \sum_{q \le Q, \, r \mid q} \frac{1}{\varphi(q)} \le \frac{C}{\varphi(r)} \Big( 1 + \log \frac Qr \Big)$ nếu $r \le Q$, và tổng này là tổng rỗng nếu $r > Q$.
:::

::: proof
*Hằng số.* Ta có $\varphi(d)^2 \ge \frac d2$. Hai vế đều nhân tính, không kể thừa số $\frac12$, và $\frac{\varphi(p^j)^2}{p^j} = p^{j - 2}(p - 1)^2$. Số này ít nhất là 1, trừ khi $p^j = 2$, khi đó nó là $\frac12$. Vậy $\frac{1}{d \, \varphi(d)} \le \sqrt2 \, d^{-3/2}$, và chuỗi hội tụ. Tích là tích Euler của nó (@thm:ands-euler-product), và giá trị tính theo hàm $\zeta$ là @exr:anbv-zeta-product.

*Phần 1 và phần 2.* Từ $\frac{k}{\varphi(k)} = \prod_{p \mid k} \big( 1 + \frac{1}{p - 1} \big)$ ta được $\frac{k}{\varphi(k)} = \sum_{d \mid k} \frac{\mu(d)^2}{\varphi(d)}$. Có nhiều nhất $\frac Kd$ bội của $d$ không vượt quá $K$, nên tổng thứ nhất không vượt quá $\sum_d \frac{\mu(d)^2}{\varphi(d)} \cdot \frac Kd = CK$. Với tổng thứ hai, viết $k = dm$:
$$ \sum_{k \le K} \frac{1}{\varphi(k)} = \sum_{k \le K} \frac1k \sum_{d \mid k} \frac{\mu(d)^2}{\varphi(d)} = \sum_{d \le K} \frac{\mu(d)^2}{d \, \varphi(d)} \sum_{m \le K/d} \frac1m . $$
Tổng bên trong không vượt quá $1 + \log K$, và điều này chứng minh cận. Tổng đó cũng là $\log K - \log d + O(1)$ theo @prop:ands-basic-sums. Các số hạng có $\log d$ và có $O(1)$ cộng lại là $O(1)$, vì $\sum d^{-3/2} \log d$ hội tụ. Thừa số của $\log K$ là $C$ trừ đi một phần đuôi cỡ $O(K^{-1/2})$, và $K^{-1/2} \log K$ bị chặn.

*Phần 3.* Viết $q = rk$ với $k \le \frac Qr$. Trong $\varphi(rk) = rk \prod_{p \mid rk} (1 - \frac1p)$, mỗi ước nguyên tố của $rk$ là ước của $r$ hoặc của $k$, nên $\varphi(rk) \ge \varphi(r) \varphi(k)$. Phần còn lại là cận của phần 2 với $K = \frac Qr$.
:::

Vậy một đặc trưng nguyên thủy modulo $r$ được tính với trọng số $\frac{1}{\varphi(r)}$, sai khác một lôgarit, và có nhiều nhất $\varphi(r)$ đặc trưng như vậy.

## Các dẫn tử nhỏ

Với $r \le (\log x)^D$ ta dùng định lý Siegel-Walfisz, và ta cần nó cho mọi $y \le x$. Với $y$ nhỏ, điều kiện $r \le (\log y)^D$ có thể sai, nhưng khi đó cận tầm thường là đủ.

::: lemma lem:anbv-small-conductors (Các dẫn tử nhỏ)
Cho $D > 0$, và cho $\kappa$ là hằng số của @eq:ansg-kappa. Với $x \ge 3$, $1 < r \le (\log x)^D$ và mọi đặc trưng nguyên thủy $\chi$ modulo $r$
$$ \max_{1 \le y \le x} |\psi(y, \chi)| = O_D\big( x \, e^{-\frac\kappa2 \sqrt{\log x}} \big) , \qquad \max_{1 \le y \le x} |\psi(y) - y| = O_D\big( x \, e^{-\frac\kappa2 \sqrt{\log x}} \big) . $$ {#eq:anbv-small-conductors}
Với $D$ lớn, chứng minh này không cho cách nào để tính hằng số.
:::

::: proof
Đặt $L = \log x$. Với $L < 2^{D + 1} + 3$, các số $x$ bị chặn bởi một hằng số phụ thuộc vào $D$, và khẳng định là tầm thường. Vậy cho $L \ge 2^{D + 1} + 3$.

*Khi $y$ nhỏ.* Với $y < \sqrt x$ ta dùng $\sum_{n \le y} \Lambda(n) \le 4y$ (@thm:cheb-bounds). Hai vế trái không vượt quá $5 \sqrt x$. Vì $\kappa \le \frac12$ và $L > 1$, ta có $\frac\kappa2 \sqrt L \le \frac L2$, và $\sqrt x \le x e^{-\frac\kappa2 \sqrt L}$.

*Khi $y$ lớn.* Với $\sqrt x \le y \le x$ ta có $\log y \ge \frac L2 \ge 2^D$. Vậy $r \le L^D \le 2^D (\log y)^D \le (\log y)^{D + 1}$, và @thm:ansg-siegel-walfisz với $A = D + 1$ cho $\psi(y; r, a) = \frac{y}{\varphi(r)} + O_D(y e^{-\kappa \sqrt{\log y}})$. Với $r = 1$, đây là khẳng định thứ hai. Với $r > 1$, các giá trị $\chi(a)$ có tổng bằng 0 trên các lớp modulo $r$, nên
$$ \psi(y, \chi) = \sum_{\substack{a \bmod r \\ \gcd(a, r) = 1}} \chi(a) \Big( \psi(y; r, a) - \frac{y}{\varphi(r)} \Big) = O_D\big( \varphi(r) \, y \, e^{-\kappa \sqrt{\log y}} \big) . $$
Ở đây $y \le x$, và $\sqrt{\log y} \ge \sqrt{L/2} \ge 0.7 \sqrt L$. Thừa số $\varphi(r) \le L^D$ là $O_D(e^{0.2 \kappa \sqrt L})$. Gộp lại, ta có số mũ $-0.5 \kappa \sqrt L$.
:::

Còn lại các dẫn tử lớn hơn một lũy thừa của $\log x$.

::: check chk:anbv-reduction
1. Những đặc trưng modulo 8 nào không nguyên thủy, và dẫn tử của chúng là gì?
2. Vì sao @eq:anbv-change là một đẳng thức với đặc trưng chính?
3. Tính $\sum_{q \le 12, \, 3 \mid q} \frac{1}{\varphi(q)}$, và so sánh nó với $\frac{1}{\varphi(3)} \sum_{k \le 4} \frac{1}{\varphi(k)}$.
:::
