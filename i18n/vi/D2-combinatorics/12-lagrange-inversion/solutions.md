---
title: Lời giải
source: content/D2-combinatorics/12-lagrange-inversion/solutions.md
source_hash: "0ff87e66"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lgi-equations
1. $t_1 = 1$, $t_2 = 2$, $t_3 = 5$ và $t_4 = 14$, các số Catalan $C_1, \dots, C_4$.
2. $G(x) = x/(1 - x)$. Khi đó $G(F(x)) = \frac{x/(1 + x)}{1 - x/(1 + x)} = \frac{x/(1 + x)}{1/(1 + x)} = x$.
3. Các chuỗi $w + w^2$ và $e^w - 1$ có hệ số tự do 0 và một số hạng khác không theo $w$, nên chúng có nghịch đảo. Chuỗi $w^2 + w^3$ không có số hạng theo $w$, nên nó không có nghịch đảo.
:::

::: answer chk:lgi-formula
1. $[x^n] \, T = \frac{1}{n} [w^{n-1}] \, (1 + w)^{2n} = \frac{1}{n} \binom{2n}{n - 1} = C_n$. Điều này cho $1, 2, 5, 14$, như trong @chk:lgi-equations.
2. $\frac{2}{5} \binom{7}{4} = 14$. Trong bình phương, các số hạng của $x^5$ đến từ các cặp bậc $(1, 4), (2, 3), (3, 2), (4, 1)$, và $5 + 2 + 2 + 5 = 14$.
3. Giá trị thứ nhất là $[w^2] \, (1 + w)^5 = 10$. Giá trị thứ hai bằng 0 theo @prop:lgi-residue, vì một đạo hàm không có số hạng $w^{-1}$.
:::

::: answer chk:lgi-plane-trees
1. $2\,0\,3\,0\,0\,0$.
2. $3\,0\,1\,0\,0$. Các tổng riêng của các chữ trừ 1 là $2, 1, 1, 0, -1$.
3. Có 4 lá, và @eq:lgi-degrees cho $\frac{1}{7} \cdot \frac{7!}{1! \, 1! \, 1! \, 4!} = 30$.
:::

::: answer chk:lgi-cayley
1. $5^4 = 625$ cây có gốc được gán nhãn và $5^3 = 125$ cây.
2. $2 \cdot 5^2 = 50$ rừng có các gốc 1 và 2, và $\binom{5}{2} \cdot 50 = 500$ rừng có hai cây.
3. $\frac{4!}{2! \, 2!} = 6$.
:::

::: answer chk:lgi-burmann
1. Theo @cor:lgi-mappings với $b = 2$, $[x^3] \, e^{2T} = 2 \cdot 5^2/3! = 25/3$. Từ chuỗi, $e^{2T} = 1 + 2T + 2T^2 + \frac43 T^3 + \dots$, và các số hạng của $x^3$ là $2 \cdot \frac32 + 2 \cdot 2 + \frac43 = \frac{25}{3}$.
2. Số hạng $k = 0$ là $b + 1$ và số hạng $k = 1$ là $a$, với tổng $a + b + 1$.
3. Nghịch đảo $T$ thỏa mãn $T = x \, e^{-2T}$, nên $[x^n] \, T = \frac{1}{n} \cdot \frac{(-2n)^{n-1}}{(n - 1)!}$. Các số hạng đầu là $x - 2x^2 + 6x^3$.
:::

::: answer chk:lgi-random-trees-link
1. $S_n$ bằng hai lần một biến nhị thức với các tham số $n$ và $\frac12$, nên $S_n = n - 1$ đòi hỏi $n = 2m + 1$ lẻ, và khi đó $\mathbb{P}(N = 2m + 1) = \frac{1}{2m + 1} \binom{2m + 1}{m} 2^{-2m-1} = C_m \, 2^{-2m-1}$. Mỗi nút có 0 hoặc 2 con, nên số cạnh là chẵn và số nút là lẻ.
2. $\mathbb{P}(N = 3) = 3^2 e^{-3}/3! = 1.5 \, e^{-3} \approx 0.0747$, và $3^{-3/2}/\sqrt{2\pi} \approx 0.0768$.
3. $\mathbb{E}[N] = \sum_n \mathbb{E}[Z_n] = \sum_n \mu^n = 1/(1 - \mu)$, vì $\mathbb{E}[Z_n] = \mu^n$ theo P1. Một cách tương đương, lấy đạo hàm $T = x \, \phi(T)$ tại $x = 1$, nơi $T(1) = 1$: $T'(1) = 1/(1 - \phi'(1))$.
:::

## Bài tập

::: solution exr:lgi-motzkin-iteration
1. Phép lặp cho $T_1 = x$, $T_2 = x + x^3$, $T_3 = x + x^3 + 2x^5 + x^7$ và $T_4 = x + x^3 + 2x^5 + 5x^7 + \dots$. Các bước tiếp theo chỉ thay đổi các số hạng sau $x^7$, nên $T = x + x^3 + 2x^5 + 5x^7 + \dots$.
2. $[x^n] \, T = \frac{1}{n} [w^{n-1}] \, (1 + w^2)^n$. Giá trị này bằng 0 với $n$ chẵn, và với $n = 2m + 1$ nó bằng $\frac{1}{2m + 1} \binom{2m + 1}{m} = C_m$.
3. Các cây phẳng trong đó mỗi nút có 0 hoặc 2 con, đếm theo tổng số nút. Một cây như vậy có $2m + 1$ nút thì có $m$ nút trong.
:::

::: solution exr:lgi-fuss-small
1. $C^{(3)}_n = 1, 1, 3, 12, 55, 273$ với $n = 0, \dots, 5$, và $C^{(4)}_n = 1, 1, 4, 22, 140$ với $n = 0, \dots, 4$.
2. Trong cả hai trường hợp, gốc có $m$ con, và đúng một con trong số đó là nút trong. Điều này cho $m$ cây.
3. $C^{(2)}_n = \frac{1}{n + 1} \binom{2n}{n} = C_n$, và $C^{(1)}_n = \binom{n}{n} = 1$. Với $m = 1$, mỗi nút trong có một con, nên cây là một đường đi có $n + 1$ nút.
:::

::: solution exr:lgi-rooted-small
1. 3 cây trên $\{1, 2, 3\}$ đều là đường đi, mỗi cây có 3 cách chọn gốc.
2. Một hoán vị của các nhãn biến các cây có gốc 1 thành các cây có gốc $i$, nên có $64/4 = 16$ cây có gốc 1. Một gốc có ba con là tâm của một hình sao, nên có 4 cây như vậy.
3. $T = x + x^2 + \frac32 x^3 + \frac83 x^4 + \dots$, và $n^{n-1}/n!$ bằng $1, 1, \frac32, \frac83$ với $n = 1, 2, 3, 4$.
:::

::: solution exr:lgi-inverses
1. Nghịch đảo là $\arcsin x = x + \frac16 x^3 + \frac{3}{40} x^5 + \frac{5}{112} x^7 + \dots$. Chẳng hạn $\phi(w) = w/\sin w = 1 + \frac16 w^2 + \dots$ và $[x^3] \, T = \frac13 [w^2] \, \phi^3 = \frac16$.
2. $\phi(w) = w/\log(1 + w)$, và nghịch đảo là $x + \frac12 x^2 + \frac16 x^3 + \frac{1}{24} x^4 + \dots = e^x - 1$.
3. $\phi(w) = e^{w^2}$, nên $[x^{2m+1}] \, T = \frac{1}{2m + 1} \cdot \frac{(2m + 1)^m}{m!}$. Nghịch đảo là $x + x^3 + \frac52 x^5 + \frac{49}{6} x^7 + \dots$.
:::

::: solution exr:lgi-powers
1. $[x^n] \, P^k = \frac{k}{n} \binom{2n - k - 1}{n - 1}$. Với $k = 2$ và $n = 2, \dots, 5$, giá trị này là $1, 2, 5, 14$, và $P^2 = x^2 + 2x^3 + 5x^4 + 14x^5 + \dots$.
2. $P(1 - P) = x$ là phương trình nhân với $1 - P$. Nghiệm với $P(0) = 0$ là $(1 - \sqrt{1 - 4x})/2$. Vậy $[x^n] \, P^2 = [x^n] \, P = C_{n-1}$ với $n \ge 2$, và quả thật $\frac{2}{n}\binom{2n - 3}{n - 1} = C_{n-1}$.
3. Một đường đi có $k$ lần trở về là một dãy gồm $k$ đường Dyck nguyên tố, mỗi đường có dạng $U p D$ với một đường Dyck $p$. Một đường nguyên tố độ dài $2m$ là đường viền của một cây phẳng có $m$ nút, như trong Chương 1. Vậy số đường là $[x^n] \, P^k = \frac{k}{n} \binom{2n - k - 1}{n - 1} = \frac{k}{2n - k} \binom{2n - k}{n}$.
:::

::: solution exr:lgi-leaves
1. Gốc không có con, với trọng số $u$, hoặc có $c \ge 1$ con. Vậy chuỗi $T(x, u)$ thỏa mãn $T = x \, \phi(T)$ với $\phi$ này, và $[x^n u^j] \, T = \frac{1}{n} [u^j w^{n-1}] \, \bigl(u + w/(1 - w)\bigr)^n$.
2. Chọn $j$ thừa số $u$, nên hệ số là $\frac{1}{n} \binom{n}{j} [w^{n-1}] \, w^{n-j}(1 - w)^{-(n-j)} = \frac{1}{n} \binom{n}{j} \binom{n - 2}{j - 1}$. Viết cả hai vế bằng giai thừa cho thấy nó bằng $\frac{1}{n - 1} \binom{n - 1}{j} \binom{n - 1}{j - 1} = N(n - 1, j)$.
3. Với $n = 5$, các số đếm là $1, 6, 6, 1$ với $j = 1, 2, 3, 4$. Chẳng hạn với $j = 2$, các dãy bậc có $n_0 = 2$ và là $(n_1, n_2) = (2, 1)$ với $\frac15 \cdot \frac{5!}{2! \, 2! \, 1!} = 6$ cây, lựa chọn duy nhất.
:::

::: solution exr:lgi-forests-count
1. Đỉnh 3 là con của 1 hoặc của 2, nên có $2 = 2 \cdot 3^0$ rừng.
2. Nối một đỉnh mới $0$ với các gốc. Điều này cho một song ánh với các cây trên $\{0, 1, \dots, n\}$, và có $(n + 1)^{n-1}$ cây như vậy.
3. Một rừng có gốc là một tập các cây có gốc, nên chuỗi là $e^T$. Theo @eq:lgi-burmann với $H = \phi = e^w$, $[x^n] \, e^T = \frac{1}{n} [w^{n-1}] \, e^{(n + 1) w} = \frac{(n + 1)^{n-1}}{n!}$.
:::

::: solution exr:lgi-abel-small
1. Với $n = 1$, xem @chk:lgi-burmann. Với $n = 2$, vế trái là $(b + 2)^2 + 2a(b + 1) + a(a + 2) = a^2 + 2ab + b^2 + 4a + 4b + 4$.
2. Với $n = 3$, vế trái là $27 + 3 \cdot 4 + 3 \cdot 3 + 16 = 64 = 4^3$. Số hạng $k$ đếm các ánh xạ từ $[3]$ vào $[4]$ trong đó có đúng $k$ điểm đến được 4.
3. $e^{aT}$ và $e^{bT}$ có các hệ số $a(a + k)^{k-1}$ và $b(b + m)^{m-1}$, còn $e^{(a+b)T}$ có $(a + b)(a + b + n)^{n-1}$. Tích chập nhị thức cho đẳng thức sau khi chia cho $ab$.
:::

::: solution exr:lgi-degree-counts
1. $\frac{1}{10} \cdot \frac{10!}{4! \, 3! \, 3!} = 420$.
2. $\frac{6!}{2! \, 2! \, 1! \, 1!} = 180$.
3. Một đường đi có hai đầu mút bậc 1, và các đỉnh còn lại có bậc 2. Với mỗi cặp đầu mút, @eq:lgi-labelled-degrees cho $(n - 2)!$, nên có $\binom{n}{2}(n - 2)! = n!/2$ đường đi với $n \ge 2$.
:::

::: solution exr:lgi-schroeder
1. Các từ Łukasiewicz có $j$ chữ 0 và $i$ chữ $c \ge 2$ với tổng $i + j - 1$. Chọn vị trí của $i$ chữ đó theo $\binom{i + j}{i}$ cách. Các số $c - 2$ có tổng $j - 1 - i$, điều này cho $\binom{j - 2}{i - 1}$ lựa chọn. Các phép quay của một từ là các từ cùng loại, và theo @prop:lgi-lukasiewicz, cứ $i + j$ từ thì có một từ là từ của cây, như trong chứng minh của @thm:lgi-plane-trees-degrees.
2. Với $j = 5$, các số hạng ứng với $i = 1, 2, 3, 4$ là $1, 9, 21, 14$, với tổng 45. Với $j = 6$, chúng là $1, 14, 56, 84, 42$, với tổng 197.
:::

::: hint exr:lgi-cycle-lemma-proof
Trọng số của một từ là tích các $\phi_{c_i}$, và các phép quay có cùng trọng số. Mỗi lớp phép quay của một từ có tổng $n - k$ chứa $k$ từ của rừng ứng với mỗi $n$ phép quay, đếm với bội của lớp. Tổng trọng số của các từ là $[w^{n-k}] \, \phi(w)^n$.
:::

::: hint exr:lgi-residue-powers
1. Lấy thặng dư của $H'(w) \, \psi(w)^{-n}$, và viết $H'(T(\psi(w)))$ thành một chuỗi theo $\psi$.
2. Đây là chứng minh trong @sec:lgi-burmann; hãy kiểm tra từng bước.
3. Với $\phi = (1 + w)^2$ và $H = 1$, vế trái là $1/(1 - 2x(1 + T))$, và $1 + T = (1 - \sqrt{1 - 4x})/(2x)$.
:::

::: hint exr:lgi-labelled-proof
Nếu đỉnh $n$ là một lá với đỉnh kề $j$, cây bỏ đi $n$ có các bậc $d_i$, trừ $j$ có bậc $d_j - 1$. Theo quy nạp, số cây là hệ số đa thức với $d_j - 2$ thay cho $d_j - 1$. Lấy tổng theo $j$, và dùng $\binom{m}{a_1, \dots, a_r} = \sum_j \binom{m - 1}{a_1, \dots, a_j - 1, \dots, a_r}$.
:::

::: hint exr:lgi-dwass-proof
1. Cây phả hệ có $n$ nút được xác định bởi từ gồm các số con của nó. Xác suất của nó là tích các $p_{c_i}$, và các phép quay có cùng xác suất.
2. $\mathbb{P}(N = 2m + 1) = C_m \, p^m (1 - p)^{m+1}$. Lấy tổng bằng chuỗi Catalan và $\sqrt{1 - 4p(1 - p)} = \lvert 1 - 2p \rvert$.
3. Dùng công thức Stirling cho $e^{-n\lambda}(n\lambda)^{n-1}/n!$.
:::

::: hint exr:lgi-lagrange-paper
Chuỗi của ông là $\psi(x) = \psi(\alpha) + \varphi(\alpha)\psi'(\alpha) + \frac{1}{2} \frac{d}{d\alpha}\bigl(\varphi(\alpha)^2 \psi'(\alpha)\bigr) + \dots$. Đặt $x = \alpha + T$, và so sánh với @eq:lgi-burmann. Với phương trình Kepler, $u = M + e \sin M + \frac{e^2}{2} \sin 2M + \dots$.
:::

::: hint exr:lgi-raney
Hệ số của $x^n$ trong $B_m^r$ đếm các dãy gồm $r$ cây. Dùng @eq:lgi-burmann với $H(w) = (1 + w)^r$, như trong @ex:lgi-raney-numbers.
:::

::: hint exr:lgi-gessel
Cho $R$ và $B$ là chuỗi của các cây có gốc màu đỏ và gốc màu xanh. Khi đó $R = x_r/(1 - B)$ và $B = x_b/(1 - R - B)$. Áp dụng công thức hai biến cho hệ này.
:::

::: hint exr:lgi-lambert-branches
Các số hạng của chuỗi là $(-n)^{n-1} x^n/n!$, và công thức Stirling cho bán kính hội tụ. Gần điểm rẽ nhánh, đặt $w = -1 + v$ trong $w e^w = x$, khai triển thành $-1/e + \frac{1}{2e}v^2 + \dots$, rồi lấy nghịch đảo. Kết quả là $W = -1 + p - \frac13 p^2 + \frac{11}{72} p^3 + \dots$.
:::

::: hint exr:lgi-progeny
Với phần thứ hai, viết $\phi(qw)/q$ và kiểm tra rằng nó là một hàm sinh xác suất với kỳ vọng $\phi'(q) < 1$. Xác suất của một cây hữu hạn $t$ trong quá trình có điều kiện là $\prod_v p_{c(v)} / q$, và $q^{\lvert t \rvert - 1} = \prod_v q^{c(v)}$.
:::
