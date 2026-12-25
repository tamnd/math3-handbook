---
title: "Hai ứng dụng"
source: content/T3-analytic-number-theory/08-siegel-walfisz/08-ansg-applications.md
source_hash: "fc44bf5b"
translator: agent
reviewed_by: ""
---

## Một số nguyên tố cộng một số không có ước chính phương

Có phải mọi số đều là tổng của một số nguyên tố và một số không chia hết cho bình phương $d^2 > 1$ nào? Ta lấy $n = 20$ và trừ đi các số nguyên tố. Kết quả là $18, 17, 15, 13, 9, 7, 3, 1$, và chỉ $18$ và $9$ chia hết cho một bình phương như vậy. Vậy có $6$ cách. Với một $n$ lớn, ta nên trông đợi bao nhiêu cách?

Cho $\ell$ là một số nguyên tố. Số $n - p$ chia hết cho $\ell^2$ nếu $p \equiv n \pmod{\ell^2}$. Nếu $\ell$ không chia hết $n$, đây là một trong $\ell(\ell - 1)$ lớp chứa vô hạn số nguyên tố. Vậy một phần $\frac{1}{\ell(\ell - 1)}$ của các số nguyên tố bị mất. Nếu $\ell$ chia hết $n$, thì $\ell^2 \mid n - p$ chỉ có thể xảy ra với $p = \ell$, và ta không mất gì.

::: theorem thm:ansg-prime-squarefree (Một số nguyên tố cộng một số không có ước chính phương)
Cho $R(n)$ là số các số nguyên tố $p < n$ sao cho $n - p$ không có ước chính phương. Với mỗi $A > 0$ và mọi $n \ge 3$
$$ R(n) = S(n) \operatorname{li}(n) + O_A\Big( \frac{n}{(\log n)^A} \Big) , \qquad S(n) = \prod_{p \nmid n} \Big( 1 - \frac{1}{p(p - 1)} \Big) \ge 0.3739 . $$ {#eq:ansg-prime-squarefree}
Vậy mọi $n$ đủ lớn là tổng của một số nguyên tố và một số không có ước chính phương.
:::

::: proof
Ta có thể giả sử $A \ge 1$ và $n$ lớn. Như trong chứng minh của @cor:ands-squarefree, số $\mu(m)^2$ là tổng của $\mu(d)$ theo mọi $d$ với $d^2 \mid m$. Vậy
$$ R(n) = \sum_{p < n} \mu(n - p)^2 = \sum_{d < \sqrt n} \mu(d) \; \# \{ p < n : p \equiv n \; (\operatorname{mod} d^2) \} . $$

*Các số nguyên tố chia hết $n$.* Có nhiều nhất $\frac{\log n}{\log 2}$ số như vậy. Ta bỏ chúng ở vế trái, với sai số $O(\log n)$. Với các $p$ khác, một ước nguyên tố chung của $d$ và $n$ sẽ chia hết $p$, và điều này không thể xảy ra. Vậy chỉ còn lại các $d$ với $\gcd(d, n) = 1$. Cho $N(d)$ là số các $p < n$ với $p \nmid n$ và $p \equiv n \pmod{d^2}$.

*Khi $d$ lớn.* Đặt $y = (\log n)^{2A}$. Có nhiều nhất $\frac{n}{d^2}$ số $m < n$ với $d^2 \mid m$, nên $N(d) \le \frac{n}{d^2}$. Các $d$ này đóng góp không quá $n \sum_{d > y} d^{-2} \le \frac{2n}{y}$.

*Khi $d$ nhỏ.* Với $d \le y$, môđun $d^2$ không vượt quá $(\log n)^{4A}$. Vậy ta áp dụng được @thm:ansg-siegel-walfisz với số mũ $4A$, và $N(d) = \frac{\operatorname{li}(n)}{\varphi(d^2)} + O_A\big( n e^{-\kappa \sqrt{\log n}} + \log n \big)$. Tổng của $y$ sai số này là $O_A\big( \frac{n}{(\log n)^A} \big)$. Các số hạng chính cho $\operatorname{li}(n)$ nhân với tổng của $\frac{\mu(d)}{\varphi(d^2)}$ theo các $d \le y$ với $\gcd(d, n) = 1$.

*Tổng đầy đủ.* Ta có $\varphi(d^2) = d \varphi(d)$. Hơn nữa, với $d$ không có ước chính phương, $\varphi(d) \ge \sqrt{d/2}$, vì $p - 1 \ge \sqrt p$ với $p \ge 3$. Vậy các số hạng với $d > y$ đóng góp không quá $\sqrt 2 \sum_{d > y} d^{-3/2} = O(y^{-1/2}) = O\big( (\log n)^{-A} \big)$. Theo @thm:ands-euler-product, tổng đầy đủ là tích $S(n)$. Điều này chứng minh công thức.

*Thừa số.* Tích $S(n)$ không nhỏ hơn tích theo mọi số nguyên tố, tức là $0.373956\dots$ Vì $\operatorname{li}(n) \sim \frac{n}{\log n}$, với $A = 2$ số hạng chính thắng khi $n$ lớn.
:::

Thừa số của $p = 2$ là $\frac12$. Vậy một số chẵn có số cách gấp khoảng hai lần một số lẻ, khi chưa tính đến các số nguyên tố khác. Mọi lũy thừa của $10$ có thừa số $S(10) = 0.787275$. Số $10^6 + 3$ là số nguyên tố, và thừa số của nó là $0.373956$. @fig:ansg-prime-squarefree cho thấy mọi $n \le 1200$.

| $n$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ | $10^6 + 3$ |
|---|---|---|---|---|---|
| số cách $R(n)$ | $138$ | $973$ | $7580$ | $61842$ | $29304$ |
| $S(n) \operatorname{li}(n)$ | $139.0$ | $980.2$ | $7580.5$ | $61900.7$ | $29402.9$ |

::: figure fig:ansg-prime-squarefree {fig=t3-ansg-prime-squarefree width=0.95}
Số cách viết $n \le 1200$ thành tổng của một số nguyên tố và một số không có ước chính phương (các chấm). Các dấu chéo là số hạng chính $S(n) \operatorname{li}(n)$, cứ mười bảy số $n$ thì vẽ một. Hai dải lớn là các số chẵn và các số lẻ. Các thừa số của $3$ và $5$ tách chúng ra thêm nữa.
:::

Chứng minh không cho một $n_0$ mà từ đó trở đi $R(n) > 0$, vì nó dùng @thm:ansg-siegel-walfisz với số mũ $4A$. Máy tính thấy rằng $R(n) > 0$ với mọi $n$ từ $3$ đến $2000$.

Chứng minh chỉ cần các lớp modulo $d^2$ với $d$ tới một lũy thừa của $\log n$. Với $d$ lớn hơn, một cận không dùng đến số nguyên tố là đủ. Nhiều ứng dụng của định lý có dạng này (@exr:ansg-totient-mean, @exr:ansg-shifted-squarefree).

## Số nguyên tố nhỏ nhất trong một lớp

Theo định lý Dirichlet, mỗi lớp $a$ với $\gcd(a, q) = 1$ chứa một số nguyên tố. Ta phải đợi bao lâu mới gặp số đầu tiên?

::: corollary cor:ansg-least-prime (Số nguyên tố nhỏ nhất trong một lớp)
Với mỗi $\varepsilon > 0$, có một số $K(\varepsilon)$ với tính chất sau. Với mọi $q \ge 1$ và $\gcd(a, q) = 1$, số nguyên tố nhỏ nhất $p \equiv a \pmod q$ thỏa mãn
$$ p \le K(\varepsilon) \, \exp(q^\varepsilon) . $$ {#eq:ansg-least-prime}
Với $\varepsilon \le \frac12$, chứng minh này không cho cách nào để tính $K(\varepsilon)$.
:::

::: proof
Đặt $A = \frac1\varepsilon$ và $x = \exp(q^\varepsilon)$, để có $q = (\log x)^A$. Nếu $q$ đủ lớn để $x \ge 3$, thì @thm:ansg-siegel-walfisz cho một hằng số $K_1$ chỉ phụ thuộc vào $\varepsilon$, với
$$ \theta(x; q, a) \ge \frac{x}{\varphi(q)} - K_1 x e^{-\kappa \sqrt{\log x}} \ge \frac xq \Big( 1 - K_1 q \, e^{-\kappa q^{\varepsilon/2}} \Big) . $$
Dấu ngoặc cuối cùng tiến tới $1$ khi $q \to \infty$. Vậy có một $q_0(\varepsilon)$ sao cho $\theta(x; q, a) > 0$ với mọi $q \ge q_0(\varepsilon)$, và lớp này chứa một số nguyên tố $p \le x$. Với hữu hạn lớp có $q < q_0(\varepsilon)$, ta dùng @thm:anpr-dirichlet và lấy $K(\varepsilon)$ đủ lớn.
:::

Kết quả này còn rất xa sự thật. Với $q = 100$, có $40$ lớp, và số lớn nhất trong các số nguyên tố nhỏ nhất của các lớp này là $487$. Với $q = 163$, số đó là $4451$, lớn hơn $q \log^2 q = 4229.2$ một chút. @fig:ansg-least-prime cho thấy điều này với mọi $q \le 300$.

::: figure fig:ansg-least-prime {fig=t3-ansg-least-prime width=0.95}
Với mỗi $q$ từ $3$ đến $300$: số lớn nhất trong các số nguyên tố nhỏ nhất của các lớp nguyên tố cùng nhau với $q$ (các chấm), và hàm $q \log^2 q$ (nét đứt). Có $18$ trong $298$ chấm nằm phía trên đường cong.
:::

Với $q \ge 2$, giả thuyết Riemann tổng quát cho cận $O(q^2 \log^4 q)$ với một hằng số tính được (@cor:anxf-grh-progressions). Không cần giả thuyết nào, Yu. V. Linnik chứng minh rằng số nguyên tố nhỏ nhất không vượt quá một hằng số nhân với một lũy thừa cố định của $q$ [@linnik1944].

::: check chk:ansg-applications
1. Viết $n = 30$ theo mọi cách thành tổng của một số nguyên tố và một số không có ước chính phương. So sánh với $S(30) \operatorname{li}(30)$, trong đó $S(30) = 0.944731$ và $\operatorname{li}(30) = 11.98$.
2. Trong chứng minh thứ nhất, vì sao ta không dùng được @thm:ansg-siegel-walfisz cho mọi $d < \sqrt n$?
3. Vì sao ta tính được một hằng số $K(\varepsilon)$ cho @cor:ansg-least-prime nếu $\varepsilon > \frac12$? Hãy dùng một nhận xét của Mục 8.6.
:::
