---
title: "Đặc trưng modulo q"
source: content/T3-analytic-number-theory/04-characters-l-functions/02-anch-characters.md
source_hash: "e4f31b72"
translator: agent
reviewed_by: ""
---

::: definition def:anch-character (Đặc trưng modulo q)
Cho $q \ge 1$. Một đặc trưng Dirichlet modulo $q$, hay đặc trưng modulo $q$, là một hàm $\chi \colon \mathbb{Z} \to \mathbb{C}$ sao cho

1. $\chi(mn) = \chi(m) \chi(n)$ với mọi $m$ và $n$;
2. $\chi(n + q) = \chi(n)$ với mọi $n$;
3. $\chi(n) \neq 0$ khi và chỉ khi $\gcd(n, q) = 1$.
:::

**Đặc trưng chính** $\chi_0$ modulo $q$ bằng $1$ tại mỗi $n$ với $\gcd(n, q) = 1$, và bằng $0$ tại các $n$ khác. Với $q = 1$, đây là đặc trưng duy nhất, và nó bằng $1$ tại mọi số nguyên.

::: remark rem:anch-names (Các cuốn khác)
N8 cũng xét các đặc trưng Dirichlet, và A5 có đặc trưng của các nhóm nói chung. Cuốn sách này tự chứng minh những gì cần dùng, bắt đầu từ các căn nguyên thủy.
:::

Từ $\chi(1) = \chi(1)^2 \neq 0$ ta được $\chi(1) = 1$. Nếu $\gcd(n, q) = 1$, thì $n^{\varphi(q)} \equiv 1$ modulo $q$, nên $\chi(n)^{\varphi(q)} = 1$ và $|\chi(n)| = 1$. Liên hợp $\bar\chi$ là một đặc trưng, với $\bar\chi(n) = \chi(n)^{-1}$ tại các $n$ này. Tích của hai đặc trưng modulo $q$ là một đặc trưng modulo $q$. Cuối cùng, $\chi(-1)^2 = 1$. Đặc trưng là *chẵn* nếu $\chi(-1) = 1$, và *lẻ* nếu $\chi(-1) = -1$.

## Có bao nhiêu đặc trưng

::: theorem thm:anch-count (Số các đặc trưng)
Cho $q \ge 1$.

1. Có đúng $\varphi(q)$ đặc trưng modulo $q$.
2. Nếu $\gcd(a, q) = 1$ và $a \not\equiv 1 \pmod q$, thì có một đặc trưng $\chi$ modulo $q$ với $\chi(a) \neq 1$.
3. Giả sử $q = q_1 q_2$ với $\gcd(q_1, q_2) = 1$. Các đặc trưng modulo $q$ là các tích $\chi_1 \chi_2$ của một đặc trưng $\chi_1$ modulo $q_1$ và một đặc trưng $\chi_2$ modulo $q_2$, và $\chi$ xác định $\chi_1$ và $\chi_2$.
:::

::: proof
*Bước 1: lũy thừa nguyên tố có căn nguyên thủy.* Với $q = 1$ định lý là hiển nhiên. Giả sử $q$ là $2$, $4$ hoặc một lũy thừa của một số nguyên tố lẻ. Khi đó $q$ có một căn nguyên thủy $g$ (@prop:ord-lift-prime-power). Số $\omega = \chi(g)$ xác định $\chi$, và $\omega^{\varphi(q)} = 1$. Bây giờ lấy $\omega$ là một số bất kỳ trong $\varphi(q)$ số phức với $\omega^{\varphi(q)} = 1$. Đặt $\chi(n) = \omega^{\operatorname{ind}_g(n)}$ nếu $\gcd(n, q) = 1$, và $\chi(n) = 0$ trong các trường hợp khác. Theo @prop:ord-index-rules, đây là một đặc trưng. Vậy phần 1 đúng. Nếu $a \equiv g^j$ với $0 < j < \varphi(q)$, thì khi chọn $\omega = e(\frac{1}{\varphi(q)})$ ta được $\chi(a) = e(\frac{j}{\varphi(q)}) \neq 1$.

*Bước 2: lũy thừa của 2.* Lấy $q = 2^k$ với $k \ge 3$. Theo @prop:ord-two-power, mỗi số lẻ $n$ đồng dư với đúng một số $(-1)^i 5^j$, trong đó $0 \le i < 2$ và $0 \le j < 2^{k - 2}$. Khi nhân hai số, các số mũ $i$ được cộng modulo $2$, và các số mũ $j$ được cộng modulo $2^{k - 2}$. Như trong Bước 1, các đặc trưng là các hàm
$$ \chi\big( (-1)^i 5^j \big) = \varepsilon^i \omega^j , \qquad \varepsilon = \pm 1 , \quad \omega^{2^{k - 2}} = 1 . $$ {#eq:anch-two-power}
Số các hàm này là $2 \cdot 2^{k - 2} = \varphi(2^k)$. Nếu $a \not\equiv 1$ có $i = 1$, lấy $\varepsilon = -1$ và $\omega = 1$. Nếu nó có $i = 0$ và $j > 0$, lấy $\omega = e(2^{2 - k})$.

*Bước 3: tích.* Lấy $q = q_1 q_2$ như trong phần 3. Khi đó $\gcd(n, q) = 1$ khi và chỉ khi $n$ nguyên tố cùng nhau với cả $q_1$ và $q_2$, nên $\chi_1 \chi_2$ là một đặc trưng modulo $q$. Bây giờ cho $\chi$ là một đặc trưng modulo $q$. Với $n$ nguyên tố cùng nhau với $q_1$, gọi $n'$ là một nghiệm của $n' \equiv n \pmod{q_1}$ và $n' \equiv 1 \pmod{q_2}$. Theo @thm:zn-crt-map, nghiệm này tồn tại và duy nhất modulo $q$. Nếu $\chi = \chi_1 \chi_2$, thì $\chi_1(n) = \chi_1(n') \chi_2(n') = \chi(n')$. Vậy $\chi_1$ là duy nhất, và $\chi_2$ cũng vậy. Để chứng minh sự tồn tại, đặt $\chi_1(n) = \chi(n')$ và $\chi_2(n) = \chi(n'')$, trong đó $n'' \equiv 1 \pmod{q_1}$ và $n'' \equiv n \pmod{q_2}$. Cả hai đều là đặc trưng. Vì $n'n'' \equiv n$ modulo $q$, ta được $\chi = \chi_1 \chi_2$.

*Bước 4: mọi môđun.* Theo phần 3, số các đặc trưng có tính nhân, và $\varphi$ cũng vậy. Từ đó ta được phần 1. Nếu $a \not\equiv 1$ modulo $q$, thì $a \not\equiv 1$ modulo một trong các lũy thừa nguyên tố của $q$. Với lũy thừa nguyên tố này, lấy một đặc trưng có $\chi_1(a) \neq 1$, và với phần còn lại, lấy đặc trưng chính.
:::

Chứng minh này cho một công thức. Gọi $m_1, \dots, m_r$ là các số $\varphi(p^k)$ ứng với các lũy thừa nguyên tố của $q$, trong đó $2^k$ với $k \ge 3$ cho hai số $2$ và $2^{k - 2}$. Mỗi $n$ nguyên tố cùng nhau với $q$ có một chỉ số $\operatorname{ind}_i(n)$ modulo mỗi $m_i$. Các đặc trưng là
$$ \chi(n) = e\Big( \frac{j_1 \operatorname{ind}_1(n)}{m_1} + \cdots + \frac{j_r \operatorname{ind}_r(n)}{m_r} \Big) , \qquad 0 \le j_i < m_i . $$ {#eq:anch-index-form}

::: example ex:anch-five-eight-twelve (Bốn đặc trưng modulo 5, 8 và 12)
Bảng của Mục 4.1 có bốn đặc trưng modulo $5$. Modulo $8$, các phần tử khả nghịch là $1$, $3 \equiv -5$, $5$ và $7 \equiv -1$, và @eq:anch-two-power cho:

| $n$ modulo $8$ | $1$ | $3$ | $5$ | $7$ |
|---|---|---|---|---|
| $\varepsilon = 1$, $\omega = 1$ | $1$ | $1$ | $1$ | $1$ |
| $\varepsilon = -1$, $\omega = 1$ | $1$ | $-1$ | $1$ | $-1$ |
| $\varepsilon = 1$, $\omega = -1$ | $1$ | $-1$ | $-1$ | $1$ |
| $\varepsilon = -1$, $\omega = -1$ | $1$ | $1$ | $-1$ | $-1$ |

Modulo $12 = 3 \cdot 4$, các đặc trưng là những tích. Giá trị của chúng tại $5, 7, 11$ là $1, 1, 1$ và $-1, 1, -1$ (từ $3$), $1, -1, -1$ (từ $4$) và $-1, -1, 1$ (tích). Modulo $8$ và $12$, mọi giá trị đều thực, vì $n^2 \equiv 1$ với mỗi phần tử khả nghịch $n$ (@fig:anch-table).
:::

::: figure fig:anch-table {fig=t3-anch-table width=0.95}
Các đặc trưng modulo $5$ (bên trái) và modulo $8$ (bên phải). Mỗi mũi tên là giá trị $\chi(n)$ trên đường tròn đơn vị, và mỗi chấm là giá trị $0$. Các hàng là các đặc trưng theo thứ tự của hai bảng.
:::

## Tính trực giao

::: theorem thm:anch-orthogonality (Tính trực giao của các đặc trưng)
Cho $q \ge 1$, cho $\chi$ và $\psi$ là các đặc trưng modulo $q$, và cho $a$ và $n$ là các số nguyên với $\gcd(a, q) = 1$. Khi đó
$$ \sum_{n \bmod q} \chi(n) \overline{\psi(n)} = \begin{cases} \varphi(q) & \text{nếu } \chi = \psi , \\ 0 & \text{nếu } \chi \neq \psi , \end{cases} $$ {#eq:anch-orthogonality-n}
$$ \sum_{\chi} \overline{\chi(a)} \, \chi(n) = \begin{cases} \varphi(q) & \text{nếu } n \equiv a \pmod q , \\ 0 & \text{trong các trường hợp khác.} \end{cases} $$ {#eq:anch-orthogonality-chi}
:::

::: proof
Với @eq:anch-orthogonality-n, đặc trưng $\chi\bar\psi$ là đặc trưng chính khi và chỉ khi $\chi = \psi$. Vậy ta có thể giả sử $\psi = \chi_0$. Đặt $S = \sum_n \chi(n)$. Nếu $\chi = \chi_0$, thì $S = \varphi(q)$. Nếu $\chi \neq \chi_0$, thì có một số $b$ nguyên tố cùng nhau với $q$ mà $\chi(b) \neq 1$. Khi $n$ chạy qua mọi lớp, $bn$ cũng vậy. Do đó $\chi(b) S = \sum_n \chi(bn) = S$, và $S = 0$.

Với @eq:anch-orthogonality-chi, chọn $a'$ sao cho $aa' \equiv 1$ modulo $q$. Khi đó $\overline{\chi(a)} \chi(n) = \chi(a'n)$, và $a'n \equiv 1$ khi và chỉ khi $n \equiv a$. Vậy ta có thể giả sử $a = 1$. Đặt $S = \sum_\chi \chi(n)$. Nếu $n \equiv 1$, thì cả $\varphi(q)$ số hạng đều bằng $1$. Nếu $\gcd(n, q) > 1$, mọi số hạng đều bằng $0$. Trong các trường hợp còn lại, @thm:anch-count cho một đặc trưng $\psi$ với $\psi(n) \neq 1$. Khi $\chi$ chạy qua mọi đặc trưng, $\psi\chi$ cũng vậy. Do đó $\psi(n) S = S$, và $S = 0$.
:::

Để minh họa @eq:anch-orthogonality-n, ta nhân hai hàng của một bảng (@fig:anch-orthogonality).

::: figure fig:anch-orthogonality {fig=t3-anch-orthogonality width=0.9}
Bên trái: bảng của sáu đặc trưng modulo $7$ với $\chi_j(3^k) = e(\frac{jk}{6})$. Các cột là các lũy thừa của $3$, và mỗi ô cho thấy hướng của giá trị. Bên phải: các hàng của $\chi_1$ và $\bar\chi_3$, và tích của chúng ở dưới đường kẻ. Sáu hướng có tổng bằng $0$.
:::

Hệ thức thứ hai là công cụ của Chương 5. Với mỗi dãy $c_n$ mà các tổng hội tụ tuyệt đối, và với $\gcd(a, q) = 1$,
$$ \sum_{n \equiv a \, (q)} c_n = \frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \sum_n c_n \chi(n) . $$ {#eq:anch-class-sum}

Với $\chi \neq \chi_0$, tổng trên một chu kỳ trọn vẹn bằng $0$, nên chỉ còn chu kỳ cuối chưa trọn vẹn:
$$ \Big| \sum_{M < n \le M + N} \chi(n) \Big| \le \varphi(q) < q \qquad (\chi \neq \chi_0, \text{ mọi số nguyên } M \text{ và } N \ge 0). $$ {#eq:anch-trivial-sum}

::: check chk:anch-characters
1. Có bao nhiêu đặc trưng modulo $24$, và chúng có thể nhận những giá trị nào?
2. Tính $\sum_\chi \chi(n)^2$ trên các đặc trưng modulo $5$ với $n = 2$ và $n = 4$.
:::
