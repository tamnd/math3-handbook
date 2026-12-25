---
title: "Căn lũy linh và căn"
source: content/A7-commutative-algebra/01-prime-spectrum/02-prsp-radical.md
source_hash: "0653b151"
translator: agent
reviewed_by: ""
---

Lấy $A = \mathbb{Z}/12$. Theo định lý tương ứng (A4, @thm:rquo-correspondence), các iđêan nguyên tố của $A$ là ảnh của các iđêan nguyên tố của $\mathbb{Z}$ chứa $12$, cụ thể là $(2)$ và $(3)$. Vậy $\operatorname{Spec}\mathbb{Z}/12$ có hai điểm. Giá trị của $a \in A$ tại $(2)$ là $a \bmod 2$, và giá trị của nó tại $(3)$ là $a \bmod 3$. Các phần tử có cả hai giá trị bằng $0$ là các bội của $6$, tức là $0$ và $6$. Đây cũng là các phần tử lũy linh của $A$ (A4, @def:rng-nilpotent): $6^2 = 36 = 0$ trong $A$, và nếu $a^n = 0$ thì $12$ chia hết $a^n$, nên $2$ và $3$ chia hết $a$. @fig:prsp-z12 cho thấy mười hai phần tử theo hai giá trị của chúng.

::: figure fig:prsp-z12 {fig=a7-prsp-z12 width=0.85}
Mười hai phần tử của $\mathbb{Z}/12$, được đặt theo các giá trị của chúng tại hai điểm của $\operatorname{Spec}\mathbb{Z}/12$: giá trị $a \bmod 2$ theo chiều ngang và $a \bmod 3$ theo chiều dọc. Mỗi vị trí chứa hai phần tử, sai khác nhau $6$. Vị trí có giá trị $(0, 0)$ chứa $0$ và phần tử lũy linh $6$.
:::

Vậy các giá trị không xác định phần tử: $a$ và $a + 6$ có cùng giá trị tại cả hai điểm.

::: definition def:prsp-nilradical (Căn lũy linh)
Ta gọi **căn lũy linh** của một vành $A$ là tập $\operatorname{nil}(A)$ gồm các phần tử lũy linh của $A$.
:::

::: lean def:prsp-nilradical
:::

Căn lũy linh là một iđêan. Nếu $f^m = 0$ và $g^n = 0$, thì mỗi số hạng $\binom{m + n - 1}{i} f^i g^{m + n - 1 - i}$ của $(f + g)^{m + n - 1}$ có $i \ge m$ hoặc $m + n - 1 - i \ge n$, nên nó bằng $0$. Và $(af)^m = a^m f^m = 0$ với mọi $a \in A$. Vành thương $A/\operatorname{nil}(A)$ không có phần tử lũy linh khác không: nếu $f^n \in \operatorname{nil}(A)$, thì $f^{nm} = 0$ với một $m$ nào đó, nên $f \in \operatorname{nil}(A)$.

::: theorem thm:prsp-nilradical (Căn lũy linh là giao của các iđêan nguyên tố)
Với mọi vành $A$,
$$ \operatorname{nil}(A) = \bigcap_{\mathfrak{p} \in \operatorname{Spec} A} \mathfrak{p} . $$ {#eq:prsp-nilradical}
Vậy $f \in A$ triệt tiêu tại mọi điểm của $\operatorname{Spec} A$ đúng khi $f$ lũy linh.
:::

::: proof
Cho $f$ lũy linh, với $f^n = 0$, và cho $\mathfrak{p}$ là một iđêan nguyên tố. Khi đó $f^n \in \mathfrak{p}$, và vì $\mathfrak{p}$ nguyên tố, quy nạp theo $n$ cho $f \in \mathfrak{p}$.

Bây giờ cho $f$ là một phần tử không lũy linh. Ta tìm một iđêan nguyên tố không chứa $f$. Đặt $S = \{1, f, f^2, \dots\}$, tập này không chứa $0$. Gọi $\Sigma$ là tập các iđêan $I$ của $A$ với $I \cap S = \emptyset$, sắp thứ tự theo bao hàm. Nó chứa $(0)$. Hợp của một xích khác rỗng trong $\Sigma$ là một iđêan, và nó không giao $S$, nên nó là một cận trên trong $\Sigma$. Theo bổ đề Zorn (A2, @thm:fld-zorn), $\Sigma$ có một phần tử tối đại $\mathfrak{p}$.

Ta chứng minh $\mathfrak{p}$ là nguyên tố. Nó khác $A$, vì $1 \in S$. Cho $a, b \notin \mathfrak{p}$. Các iđêan $\mathfrak{p} + (a)$ và $\mathfrak{p} + (b)$ lớn hơn $\mathfrak{p}$, nên chúng không thuộc $\Sigma$, và chúng giao $S$. Vậy $f^m = x + ra$ và $f^n = y + sb$ với các $x, y \in \mathfrak{p}$ và $r, s \in A$ nào đó. Khi đó
$$ f^{m + n} = xy + xsb + ray + rs\,ab \in \mathfrak{p} + (ab) . $$
Nếu $ab \in \mathfrak{p}$, điều này đặt $f^{m + n}$ vào $\mathfrak{p}$, trái với $\mathfrak{p} \cap S = \emptyset$. Vậy $ab \notin \mathfrak{p}$, và $\mathfrak{p}$ là nguyên tố. Nó không chứa $f$.
:::

::: lean thm:prsp-nilradical
:::

Với vành không, cả hai vế của @eq:prsp-nilradical đều là toàn bộ vành, vì một giao rỗng các iđêan của $A$ là $A$. Chứng minh này đi theo chứng minh sự tồn tại của iđêan tối đại (A4, @prop:rquo-maximal-exists), với tập $S$ thay cho phần tử $1$.

::: definition def:prsp-radical (Căn của một iđêan)
Cho $I$ là một iđêan của $A$. Ta gọi **căn của iđêan** $I$ là
$$ \operatorname{rad}(I) = \{ f \in A : f^n \in I \text{ với một } n \ge 1 \} . $$
:::

::: lean def:prsp-radical
:::

Vậy $\operatorname{nil}(A) = \operatorname{rad}(0)$. Cho $\pi : A \to A/I$ là ánh xạ thương. Khi đó $f \in \operatorname{rad}(I)$ đúng khi $\pi(f)$ lũy linh, nên $\operatorname{rad}(I) = \pi^{-1}(\operatorname{nil}(A/I))$. Điều này cho thấy $\operatorname{rad}(I)$ là một iđêan chứa $I$. A4 viết $\sqrt{I}$ cho cùng iđêan này.

::: corollary cor:prsp-radical-primes (Căn là giao của các iđêan nguyên tố phía trên)
Cho $I$ là một iđêan của $A$. Khi đó $\operatorname{rad}(I)$ là giao của các iđêan nguyên tố của $A$ chứa $I$.
:::

::: proof
Theo định lý tương ứng, $\mathfrak{p} \mapsto \pi(\mathfrak{p})$ là một song ánh từ các iđêan chứa $I$ đến các iđêan của $A/I$. Vì $(A/I)/\pi(\mathfrak{p}) \cong A/\mathfrak{p}$, nó cho tương ứng các iđêan nguyên tố chứa $I$ với các iđêan nguyên tố của $A/I$ (A4, @thm:rquo-prime-maximal). Bây giờ $f \in \operatorname{rad}(I)$ đúng khi $\pi(f)$ lũy linh. Theo @thm:prsp-nilradical, điều này xảy ra đúng khi $\pi(f) \in \pi(\mathfrak{p})$ với mọi iđêan nguyên tố $\mathfrak{p} \supseteq I$. Vì $\mathfrak{p} \supseteq I = \ker\pi$, điều đó nói rằng $f \in \mathfrak{p}$.
:::

::: lean cor:prsp-radical-primes
:::

::: definition def:prsp-reduced (Vành rút gọn và iđêan căn)
Vành $A$ được gọi là một **vành rút gọn** nếu $\operatorname{nil}(A) = 0$. Một iđêan $I$ của $A$ được gọi là một **iđêan căn** nếu $\operatorname{rad}(I) = I$.
:::

::: lean def:prsp-reduced
:::

Một iđêan $I$ là iđêan căn đúng khi $A/I$ rút gọn. Mọi iđêan nguyên tố đều là iđêan căn, và mọi giao của các iđêan căn cũng vậy, vì $f^n \in \bigcap I_j$ cho $f \in I_j$ với mỗi $j$. Theo @cor:prsp-radical-primes, các iđêan căn chính là các giao của các iđêan nguyên tố. Một miền nguyên là rút gọn, và một tích của các miền nguyên cũng vậy. Với mọi vành $A$, vành thương $A/\operatorname{nil}(A)$ là rút gọn.

::: example ex:prsp-radical-zn (Căn trong $\mathbb{Z}$ và $k[x]$)
Cho $n = p_1^{e_1} \cdots p_r^{e_r}$ với các số nguyên tố phân biệt $p_i$ và mọi $e_i \ge 1$. Các iđêan nguyên tố của $\mathbb{Z}$ chứa $(n)$ là $(p_1), \dots, (p_r)$, nên $\operatorname{rad}(n) = (p_1) \cap \dots \cap (p_r) = (p_1 \cdots p_r)$. Vậy căn lũy linh của $\mathbb{Z}/n$ là iđêan sinh bởi $p_1 \cdots p_r$, và $\mathbb{Z}/n$ rút gọn đúng khi $n$ không có ước chính phương. Với $n = 12$ điều này cho $(6)$, và với $n = 72 = 2^3 \cdot 3^2$ nó lại cho $(6)$. Trong $k[x]$, căn của $(f)$ được sinh bởi tích các nhân tử bất khả quy monic phân biệt của $f$. Vậy $\operatorname{rad}(x^3 - x^2) = (x^2 - x)$.
:::

::: example ex:prsp-embedded (Một đường thẳng với một điểm nhúng)
Cho $I = (x^2, xy)$ trong $k[x, y]$, một trong các vành của @sec:a7-rings. Một iđêan nguyên tố chứa $x^2$ thì chứa $x$. Vậy các iđêan nguyên tố chứa $I$ là các iđêan nguyên tố chứa $x$, và $\operatorname{rad}(I) = (x)$, vì $(x)$ là nguyên tố. Trong $A = k[x, y]/I$, căn lũy linh là iđêan của lớp $\bar{x}$. Nó khác $0$, vì $x \notin I$, nhưng $\bar{x}^2 = 0$. Chương 4 giải thích $I$ giữ lại gì tại gốc tọa độ ngoài đường thẳng $(x)$: một iđêan nguyên tố nhúng.
:::

## Tính phổ của $\mathbb{Z}/n$

@ex:prsp-radical-zn chuyển thành một chương trình. Phân tích thừa số của $n$ cho ta mọi thứ.

::: algorithm alg:prsp-primes-zn (Các iđêan nguyên tố và căn lũy linh của $\mathbb{Z}/n$)
Đầu vào: một số nguyên $n \ge 2$. Đầu ra: các iđêan nguyên tố của $\mathbb{Z}/n$, một phần tử sinh của $\operatorname{nil}(\mathbb{Z}/n)$, và $\mathbb{Z}/n$ có rút gọn hay không.

1. Tìm các ước nguyên tố phân biệt $p_1, \dots, p_r$ của $n$ bằng phép chia thử đến $\sqrt{n}$.
2. Trả về các iđêan $(p_1), \dots, (p_r)$ của $\mathbb{Z}/n$.
3. Trả về $p_1 \cdots p_r \bmod n$ làm phần tử sinh của căn lũy linh.
4. Trả về rằng $\mathbb{Z}/n$ rút gọn đúng khi $p_1 \cdots p_r = n$.
:::

Với $n = 360 = 2^3 \cdot 3^2 \cdot 5$, chương trình trả về các iđêan nguyên tố $(2), (3), (5)$ và phần tử sinh $30$. Với $n = 30$ nó trả về $0$, vì $30$ không có ước chính phương. Phép chia thử cần khoảng $\sqrt{n}$ bước.

```go file=examples/A7/spec/spec.go region=primes-zn
ps := rings.PrimeFactors(n) // the primes (p) of Z that contain n
r := 1
for _, p := range ps {
    r *= p // r is the product of the distinct primes, so (r) is the intersection of the (p)
}
return ZnSpectrum{Primes: ps, Nil: r % n, Reduced: r == n}
```


::: pitfall
Tổng của hai iđêan căn không nhất thiết là iđêan căn. Trong $k[x, y]$ các iđêan $(y)$ và $(y - x^2)$ là nguyên tố, chúng là đường thẳng và parabol. Tổng của chúng là $(y, x^2)$, và nó chứa $x^2$ nhưng không chứa $x$, như việc đặt $y = 0$ cho thấy. Tổng này nhớ rằng parabol tiếp xúc với đường thẳng tại gốc tọa độ. Căn của nó là $(x, y)$.
:::

::: check chk:prsp-radical
1. Tìm căn lũy linh của $\mathbb{Z}/100$, và một phần tử lũy linh khác không trong đó.
2. $(x^2 + 1)$ có phải là một iđêan căn của $\mathbb{R}[x]$ không? Còn $(x^2 - 2x + 1)$ thì sao?
3. Vì sao một phần tử lũy linh triệt tiêu tại mọi điểm của $\operatorname{Spec} A$, trong một dòng?
:::
