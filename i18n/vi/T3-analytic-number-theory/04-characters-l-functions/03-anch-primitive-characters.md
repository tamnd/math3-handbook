---
title: "Đặc trưng nguyên thủy"
source: content/T3-analytic-number-theory/04-characters-l-functions/03-anch-primitive-characters.md
source_hash: "b517b895"
translator: agent
reviewed_by: ""
---

Đặc trưng modulo $12$ có các giá trị $1, -1, 1, -1$ tại $1, 5, 7, 11$ chính là đặc trưng modulo $3$ với $\chi(2) = -1$, và môđun $12$ chỉ thêm các số $0$ tại các số chẵn. Các công thức cho tổng Gauss và cho $L(s, \chi)$ chỉ gọn gàng khi không có những phần thêm như vậy.

## Đặc trưng cảm sinh

Giả sử $d$ là một ước của $q$, và $\psi$ là một đặc trưng modulo $d$. Hàm
$$ \chi(n) = \begin{cases} \psi(n) & \text{nếu } \gcd(n, q) = 1 , \\ 0 & \text{trong các trường hợp khác} \end{cases} $$
là một đặc trưng modulo $q$. Nó là **đặc trưng cảm sinh modulo q** của $\psi$, và ta nói rằng $\psi$ *cảm sinh* $\chi$.

::: lemma lem:anch-induced (Khi nào một đặc trưng là cảm sinh)
Giả sử $d \mid q$, và $\chi$ là một đặc trưng modulo $q$. Có một đặc trưng modulo $d$ cảm sinh $\chi$ khi và chỉ khi
$$ \chi(n) = 1 \quad \text{với mọi } n \text{ mà } \gcd(n, q) = 1 \text{ và } n \equiv 1 \pmod d . $$ {#eq:anch-induced-test}
Đặc trưng modulo $d$ này là duy nhất.
:::

::: proof
Nếu $\psi$ cảm sinh $\chi$, thì $\chi(n) = \psi(n) = \psi(1) = 1$ với những $n$ như vậy.

Bây giờ giả sử @eq:anch-induced-test đúng. Mỗi lớp $n$ modulo $d$ với $\gcd(n, d) = 1$ chứa một số nguyên tố cùng nhau với $q$. Để thấy điều này, gọi $r$ là tích của các số nguyên tố là ước của $q$ nhưng không là ước của $d$ và cũng không là ước của $n$, rồi đặt $m = n + dr$. Một ước nguyên tố $p$ của $q$ là ước của đúng một trong hai số $n$ và $dr$. Vậy $p \nmid m$, và $\gcd(m, q) = 1$.

Đặt $\psi(n) = \chi(m)$. Giá trị này không phụ thuộc vào cách chọn $m$. Thật vậy, nếu $m'$ là một cách chọn khác, gọi $u$ là một nghiệm của $m' \equiv mu$ modulo $q$. Khi đó $u$ nguyên tố cùng nhau với $q$ và $u \equiv 1$ modulo $d$, nên $\chi(u) = 1$ và $\chi(m') = \chi(m)$. Đặt $\psi(n) = 0$ khi $\gcd(n, d) > 1$, ta được một đặc trưng modulo $d$, vì tích của hai số được chọn cho hai lớp là một số chọn được cho lớp tích. Đặc trưng này cảm sinh $\chi$. Mọi đặc trưng khác cảm sinh $\chi$ đều có cùng giá trị tại $m$.
:::

::: example ex:anch-induced-twelve (Hai phép thử)
Đặc trưng $1, -1, 1, -1$ modulo $12$ bằng $1$ tại cả hai lớp $1$ và $7$ có $n \equiv 1$ modulo $3$, nên nó được cảm sinh từ môđun $3$. Đặc trưng $1, -1, -1, 1$ bằng $-1$ tại $7 \equiv 1 \pmod 6$ và tại $5 \equiv 1 \pmod 4$. Vậy nó không được cảm sinh từ $6$ hoặc $4$, và cũng không từ các ước của hai số này.
:::

## Dẫn tử

::: theorem thm:anch-primitive (Đặc trưng nguyên thủy cảm sinh ra một đặc trưng)
Cho $\chi$ là một đặc trưng modulo $q \ge 1$.

1. Nếu $\chi$ được cảm sinh từ các môđun $d$ và $d'$, thì nó được cảm sinh từ môđun $\gcd(d, d')$.
2. Trong các môđun mà $\chi$ được cảm sinh từ đó, có một môđun nhỏ nhất $f$. Nó là ước của mọi môđun còn lại.
3. Đặc trưng $\chi^*$ modulo $f$ cảm sinh $\chi$ là duy nhất, và nó không được cảm sinh từ một ước thực sự nào của $f$.
:::

::: proof
Với phần 1, đặt $e = \gcd(d, d')$, và cho $n$ nguyên tố cùng nhau với $q$ sao cho $n \equiv 1$ modulo $e$. Theo @lem:anch-induced, ta phải chứng tỏ rằng $\chi(n) = 1$. Vì $e$ là ước của $n - 1$, có một số nguyên $x$ với $dx \equiv n - 1 \pmod{d'}$. Đặt $m = 1 + dx$. Khi đó $m \equiv 1 \pmod d$ và $m \equiv n \pmod{d'}$. Vậy $m$ nguyên tố cùng nhau với $d$ và với $d'$, do đó cũng nguyên tố cùng nhau với bội chung nhỏ nhất $l$ của chúng, và $l$ là một ước của $q$. Theo bước đầu trong chứng minh của @lem:anch-induced, lớp của $m$ modulo $l$ chứa một số nguyên tố cùng nhau với $q$, và ta lấy số này làm $m$. Hai đồng dư thức vẫn đúng. Từ đồng dư thức thứ nhất ta được $\chi(m) = 1$. Gọi $u$ là một nghiệm của $n \equiv mu$ modulo $q$. Từ đồng dư thức thứ hai ta được $u \equiv 1$ modulo $d'$, nên $\chi(u) = 1$. Do đó $\chi(n) = \chi(m) \chi(u) = 1$.

Với phần 2, gọi $f$ là ước chung lớn nhất của mọi môđun mà $\chi$ được cảm sinh từ đó, và dùng phần 1. Trong phần 3, tính duy nhất có trong @lem:anch-induced. Một đặc trưng cảm sinh $\chi^*$ cũng cảm sinh $\chi$, nên môđun của nó không nhỏ hơn $f$.
:::

Số $f$ là **dẫn tử của đặc trưng** $\chi$. Một đặc trưng là **đặc trưng nguyên thủy** nếu dẫn tử của nó bằng môđun của nó. Đặc trưng chính modulo $q$ có dẫn tử $1$, nên nó chỉ nguyên thủy khi $q = 1$. Ta luôn có $\chi^*(-1) = \chi(-1)$.

::: example ex:anch-conductors (Các dẫn tử)
Theo thứ tự của @ex:anch-five-eight-twelve, các dẫn tử là $1, 5, 5, 5$ modulo $5$, rồi $1, 4, 8, 8$ modulo $8$ và $1, 3, 4, 12$ modulo $12$.
:::

::: pitfall pit:anch-period (Dẫn tử và chu kỳ nhỏ nhất)
Đặc trưng chính modulo $6$ là $1, 0, 0, 0, 1, 0$. Chu kỳ nhỏ nhất của nó là $6$, nhưng dẫn tử của nó là $1$.
:::

## Tích và phép đếm

::: lemma lem:anch-conductor-product (Dẫn tử của một tích)
Giả sử $\gcd(q_1, q_2) = 1$, và $\chi_1$, $\chi_2$ là các đặc trưng modulo $q_1$ và $q_2$ với các dẫn tử $f_1$ và $f_2$. Khi đó $\chi_1\chi_2$ có dẫn tử $f_1 f_2$. Vậy nó nguyên thủy khi và chỉ khi cả hai thừa số đều nguyên thủy.
:::

::: proof
Đặc trưng $\chi_1^* \chi_2^*$ modulo $f_1 f_2$ cảm sinh $\chi_1 \chi_2$. Vậy dẫn tử $f$ là ước của $f_1 f_2$, và $f = d_1 d_2$ với $d_1 \mid f_1$ và $d_2 \mid f_2$. Lấy $n$ nguyên tố cùng nhau với $q_1$ và $n \equiv 1$ modulo $d_1$, rồi lấy $n' \equiv n \pmod{q_1}$ và $n' \equiv 1 \pmod{q_2}$. Khi đó $n' \equiv 1$ modulo $d_1 d_2$, nên $\chi_1(n) = (\chi_1\chi_2)(n') = 1$. Theo @lem:anch-induced, $\chi_1$ được cảm sinh từ $d_1$, và $f_1 \mid d_1$. Tương tự, $f_2 \mid d_2$.
:::

::: proposition prop:anch-primitive-count (Số các đặc trưng nguyên thủy)
Gọi $\varphi^*(q)$ là số các đặc trưng nguyên thủy modulo $q$. Khi đó $\sum_{d \mid q} \varphi^*(d) = \varphi(q)$ với mỗi $q \ge 1$, và
$$ \varphi^*(q) = q \prod_{p \mid q, \, p^2 \nmid q} \Big( 1 - \frac2p \Big) \prod_{p^2 \mid q} \Big( 1 - \frac1p \Big)^2 . $$ {#eq:anch-primitive-count}
Vậy $\varphi^*(p) = p - 2$ với $p$ nguyên tố, và $\varphi^*(q) = 0$ khi và chỉ khi $q \equiv 2 \pmod 4$.
:::

::: proof
Các đặc trưng modulo $q$ tương ứng với các đặc trưng nguyên thủy có môđun là ước của $q$. Đây là công thức thứ nhất. Công thức thứ hai suy ra từ phép nghịch đảo Möbius (@exr:anch-primitive-count). Một thừa số $1 - \frac2p$ chỉ bằng $0$ khi $p = 2$.
:::

@fig:anch-conductor cho thấy trường hợp $q = 24$. Có $3044$ đặc trưng với môđun $q \le 100$, và $1816$ đặc trưng trong số đó là nguyên thủy.

::: figure fig:anch-conductor {fig=t3-anch-conductor width=0.75}
Các ước của $24$, với một đoạn nối giữa $d$ và $d'$ nếu $\frac{d'}{d}$ là số nguyên tố. Số ở dưới mỗi ước $d$ là số các đặc trưng nguyên thủy modulo $d$. Tổng của tất cả các số này là $\varphi(24) = 8$.
:::

::: check chk:anch-primitive-characters
1. Một đặc trưng modulo $15$ có $\chi(11) = 1$ và $\chi(7) = -1$. Dẫn tử của nó có thể là $3$ không? Có thể là $5$ không?
2. Giả sử $\chi$ modulo $35$ là nguyên thủy. Có phải $\chi^2$ và $\bar\chi$ luôn nguyên thủy modulo $35$ không?
:::
