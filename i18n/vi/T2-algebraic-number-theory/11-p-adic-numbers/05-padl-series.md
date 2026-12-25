---
title: "Chuỗi lũy thừa và một phương trình"
source: content/T2-algebraic-number-theory/11-p-adic-numbers/05-padl-series.md
source_hash: "5b50f0f0"
translator: agent
reviewed_by: ""
---

## Sự hội tụ của chuỗi

::: lemma lem:padl-terms (Các số hạng tiến tới 0)
Một chuỗi $a_0 + a_1 + a_2 + \cdots$ trong $\mathbb{Q}_p$ hội tụ khi và chỉ khi $a_n \to 0$. Khi đó $\bigl\lvert \sum a_n \bigr\rvert_p \leq \max_n \lvert a_n \rvert_p$. Nếu các số $b_{kj}$ với $k, j \geq 0$ thỏa mãn $\lvert b_{kj} \rvert_p \leq \varepsilon_{\max(k, j)}$ với $\varepsilon_n \to 0$ thì $\sum_k\sum_j b_{kj} = \sum_j\sum_k b_{kj}$.
:::

::: proof
Nếu chuỗi hội tụ thì các hiệu $a_n$ của các tổng riêng tiến tới $0$. Ngược lại $\lvert a_m + \dots + a_n \rvert \leq \max(\lvert a_m \rvert, \dots, \lvert a_n \rvert)$, nên các tổng riêng là một dãy Cauchy. Cận cho tổng suy ra theo cùng cách. Với khẳng định cuối, cả hai tổng kép khác tổng hữu hạn trên $k, j < n$ nhiều nhất là $\max_{m \geq n}\varepsilon_m$, và số này tiến tới $0$.
:::

::: lean lem:padl-terms
:::

Trên các số thực, chuỗi điều hòa cho thấy điều này sai. Vậy một chuỗi lũy thừa $a_0 + a_1x + a_2x^2 + \cdots$ với $a_n \to 0$ hội tụ với mọi $x \in \mathbb{Z}_p$. Nó hội tụ đều, nên nó là một hàm liên tục trên $\mathbb{Z}_p$. Nó có thể có bao nhiêu không điểm? Một đa thức bậc $N$ có nhiều nhất $N$ không điểm. Với một chuỗi lũy thừa, các hệ số lớn nhất thay cho bậc.

::: theorem thm:padl-strassmann (Strassmann) {lean="none: Mathlib không có định lý Strassmann, mà chứng minh cần định lý chuẩn bị Weierstrass cho chuỗi lũy thừa"}
Cho $f(x) = a_0 + a_1x + a_2x^2 + \cdots$ với $a_n \in \mathbb{Q}_p$, $a_n \to 0$, và không phải mọi $a_n = 0$. Cho $N$ là chỉ số cuối cùng với $\lvert a_N \rvert_p = \max_n \lvert a_n \rvert_p$. Khi đó $f(x)$ có nhiều nhất $N$ không điểm trong $\mathbb{Z}_p$.
:::

Đây là **định lý Strassmann**. Giá trị lớn nhất tồn tại và $N$ hữu hạn, vì $a_n \to 0$. Chứng minh chia cho $x - c$ với mỗi không điểm $c$, như với các đa thức.

::: proof
Ta dùng quy nạp theo $N$. Nếu $N = 0$ thì $\lvert a_0 \rvert > \lvert a_nx^n \rvert$ với mọi $n \geq 1$ và $x \in \mathbb{Z}_p$. Theo @eq:padl-isosceles, $\lvert f(x) \rvert = \lvert a_0 \rvert \neq 0$, nên không có không điểm nào.

Cho $N \geq 1$, và cho $c \in \mathbb{Z}_p$ là một không điểm. Khi đó
$$ f(x) = f(x) - f(c) = \sum_{n \geq 1} a_n(x^n - c^n) = (x - c)\sum_{n \geq 1}\sum_{j = 0}^{n - 1} a_nc^{n - 1 - j}x^j . $$
Theo @lem:padl-terms, ta có thể lấy tổng theo $n$ trước. Vậy $f(x) = (x - c)g(x)$ với $g(x) = b_0 + b_1x + \cdots$ và
$$ b_j = a_{j + 1} + a_{j + 2}c + a_{j + 3}c^2 + \cdots . $$ {#eq:padl-quotient}
Vậy $\lvert b_j \rvert \leq \max_{n > j}\lvert a_n \rvert$, và $b_j \to 0$. Với $j = N - 1$, số hạng đầu của @eq:padl-quotient lớn hơn mọi số hạng khác, nên $\lvert b_{N - 1} \rvert = \lvert a_N \rvert$. Với $j \geq N$, ta có $\lvert b_j \rvert < \lvert a_N \rvert$, và với $j < N$, ta có $\lvert b_j \rvert \leq \lvert a_N \rvert$. Vậy $N - 1$ là chỉ số cuối cùng với hệ số lớn nhất của $g(x)$. Theo quy nạp, $g(x)$ có nhiều nhất $N - 1$ không điểm, và mỗi không điểm của $f(x)$ là $c$ hoặc một không điểm của $g(x)$.
:::

Vậy một chuỗi lũy thừa có vô hạn không điểm trong $\mathbb{Z}_p$ là $0$.

::: pitfall pit:padl-last-index
Từ “cuối cùng” là cần thiết. Với $x - x^2$, các hệ số của $x$ và $x^2$ có cùng giá trị tuyệt đối $1$. Vậy $N = 2$, và các không điểm là $0$ và $1$.
:::

## Phương trình $x^2 + 7 = 2^n$

Các số $1, 9, 25, 121$ và $32761 = 181^2$ là các bình phương, và thêm $7$ vào mỗi số thì được một lũy thừa của $2$. Còn số nào nữa không?

::: theorem thm:padl-nagell (Ramanujan và Nagell) {lean="none: chứng minh dùng định lý Strassmann, mà Mathlib không có"}
Phương trình $x^2 + 7 = 2^n$ có nghiệm trong các số nguyên $x$ và $n$ đúng với $n = 3, 4, 5, 7, 15$. Các nghiệm có $\lvert x \rvert = 1, 3, 5, 11, 181$.
:::

Số học trong $\mathbb{Q}(\sqrt{-7})$ biến phương trình thành một câu hỏi về một dãy. Sau đó một chuỗi lũy thừa trên $\mathbb{Q}_{11}$ đếm các nghiệm.

::: proof
*Phần 1: một dãy.* Ta cần $2^n \geq 7$, nên $n \geq 3$, và $x$ lẻ. Cho $m = n - 2 \geq 1$ và
$$ \alpha = \frac{1 + \sqrt{-7}}{2} , \quad \beta = \frac{1 - \sqrt{-7}}{2} , \quad \alpha + \beta = 1 , \quad \alpha\beta = 2 , \quad \alpha - \beta = \sqrt{-7} . $$ {#eq:padl-alpha}
Cho $z = (x + \sqrt{-7})/2$, với liên hợp $z'$. Đây là các số nguyên của $\mathbb{Q}(\sqrt{-7})$ với $zz' = 2^m = \alpha^m\beta^m$ và $z - z' = \alpha - \beta$. Một iđêan nguyên tố chia hết $z$ và $z'$ thì chứa $\sqrt{-7}$ và $2^m$, có các chuẩn $7$ và $2^{2m}$ nguyên tố cùng nhau. Vậy $z$ và $z'$ nguyên tố cùng nhau. Các số $\alpha$ và $\beta$ có chuẩn $2$, và chúng nguyên tố cùng nhau vì $\alpha + \beta = 1$. Vậy iđêan $(z)$ là $(\alpha)^m$ hoặc $(\beta)^m$. Các phần tử khả nghịch là $\pm1$ (@sec:qfld-norm-euclidean), và $z = \pm\alpha^m$ hoặc $z = \pm\beta^m$. Khi đó $z' = \pm\beta^m$ hoặc $\pm\alpha^m$. Trong mọi trường hợp $\alpha^m - \beta^m = \pm(\alpha - \beta)$. Vậy
$$ u_m = \pm1 , \qquad \text{trong đó } u_m = \frac{\alpha^m - \beta^m}{\alpha - \beta} . $$ {#eq:padl-um}
Các số $u_m$ thỏa mãn $u_0 = 0$, $u_1 = 1$ và $u_{m + 2} = u_{m + 1} - 2u_m$, vì $\alpha$ và $\beta$ là các nghiệm của $x^2 - x + 2$. Dãy bắt đầu bằng
$$ 0, 1, 1, -1, -3, -1, 5, 7, -3, -17, -11, 23, 45, -1, -91, \dots . $$ {#eq:padl-u-list}
Ta thấy $\pm1$ với $m = 1, 2, 3, 5, 13$, tức là $n = 3, 4, 5, 7, 15$. Ta chứng tỏ rằng không còn trường hợp nào khác.

*Phần 2: các thặng dư modulo $11$.* Đa thức $x^2 - x + 2$ có các nghiệm $7$ và $5$ modulo $11$, và chúng khác nhau. Theo @thm:padl-hensel, nó có hai nghiệm trong $\mathbb{Z}_{11}$. Ta lại gọi chúng là $\alpha$ và $\beta$, với $\alpha \equiv 7$ và $\beta \equiv 5 \pmod{11}$. Công thức cho $u_m$ cũng đúng với chúng. Theo định lý nhỏ Fermat, $\alpha^{10} = 1 + A$ và $\beta^{10} = 1 + B$ với $A$ và $B$ chia hết cho $11$. Vậy $u_m$ modulo $11$ chỉ phụ thuộc vào $m$ modulo $10$. Với $m = 0, \dots, 9$, nó là $0, 1, 1, -1, -3, -1, 5, 7, -3, 5$. Do đó $u_m = 1$ cần $m \equiv 1, 2 \pmod{10}$, và $u_m = -1$ cần $m \equiv 3, 5 \pmod{10}$.

*Phần 3: một chuỗi lũy thừa.* Cho $r \in \{1, 2, 3, 5\}$, nên $u_r = \pm1$. Với $m = r + 10s$, phương trình $u_m = u_r$ là $f(s) = 0$ với
$$ f(s) = \alpha^r(1 + A)^s - \beta^r(1 + B)^s - (\alpha^r - \beta^r) = \sum_{k \geq 1} \binom sk\bigl(\alpha^rA^k - \beta^rB^k\bigr) . $$ {#eq:padl-fs}
Ở đây $\binom sk = s(s - 1)\cdots(s - k + 1)/k!$ là một đa thức theo $s$. Theo @thm:cheb-legendre-formula của T1, $v_{11}(k!) \leq (k - 1)/10$ với $k \geq 1$. Vậy mọi hệ số của số hạng thứ $k$ trong @eq:padl-fs chia hết cho $11^{k - \lfloor (k - 1)/10 \rfloor}$. Theo @lem:padl-terms, ta có thể sắp xếp tổng theo các lũy thừa của $s$. Vậy $f(s) = c_1s + c_2s^2 + \cdots$ là một chuỗi lũy thừa với $c_n \to 0$. Các số hạng với $k \geq 2$ chia hết cho $11^2$ và các số hạng với $k \geq 3$ chia hết cho $11^3$. Ta viết $A = 11a$ và $B = 11b$ và được
$$ c_1 \equiv 11(\alpha^ra - \beta^rb) \pmod{11^2} , \qquad c_2 \equiv \tfrac{11^2}{2}(\alpha^ra^2 - \beta^rb^2) \pmod{11^3} . $$ {#eq:padl-c}

*Phần 4: các con số.* Modulo $121$, các nghiệm là $\alpha \equiv 106$ và $\beta \equiv 16$. Điều này cho $\alpha^{10} \equiv 78$ và $\beta^{10} \equiv 100$, nên $a \equiv 7$ và $b \equiv 9 \pmod{11}$. Với $r = 1, 2, 3, 5$, số $\alpha^ra - \beta^rb \equiv 7 \cdot 7^r - 9 \cdot 5^r$ là $4, 8, 0, 6$ modulo $11$.

Với $r = 1, 2, 5$, hệ số $c_1$ không chia hết cho $11^2$, và mọi hệ số sau nó thì chia hết. Vậy $N = 1$ trong @thm:padl-strassmann, và $s = 0$ là không điểm duy nhất. Với $r = 3$, ta có $c_1 \equiv 0 \pmod{11^2}$, và $\alpha^3a^2 - \beta^3b^2 \equiv 2 \cdot 5 - 4 \cdot 4 \equiv 5 \not\equiv 0 \pmod{11}$. Vậy $c_2$ không chia hết cho $11^3$, và mọi hệ số sau nó thì chia hết. Do đó $N = 2$, và $f(s)$ có nhiều nhất hai không điểm. Chúng là $s = 0$ và $s = 1$, ứng với $m = 3$ và $m = 13$.
:::

Một dãy như $u_m$ là một chuỗi lũy thừa trên một $\mathbb{Q}_p$ nào đó trên mỗi lớp thặng dư, và định lý Strassmann chặn số không điểm của nó. @exr:padl-skolem đưa điều này tới mọi hệ thức truy hồi tuyến tính.

::: check chk:padl-series
1. Chuỗi $\sum n!$ có hội tụ trong $\mathbb{Q}_p$ không? Nó có hội tụ trong $\mathbb{R}$ không?
2. Có thể có bao nhiêu không điểm trong $\mathbb{Z}_3$, theo @thm:padl-strassmann, với $f(x) = 3 + x + 3x^2 + 9x^3 + 27x^4 + \cdots$? Có không điểm nào không?
3. Dùng @eq:padl-u-list để tìm $x$ với $n = 15$ từ $z = \pm\alpha^{13}$ hoặc $\pm\beta^{13}$. Gợi ý: $z + z' = x$.
:::
