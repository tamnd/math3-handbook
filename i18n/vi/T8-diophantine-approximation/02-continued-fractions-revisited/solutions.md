---
title: "Lời giải"
source: content/T8-diophantine-approximation/02-continued-fractions-revisited/solutions.md
source_hash: "3da1e223"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dcfr-opening
1. Thương đầy đủ $x_1 = [2; 2, 2, \dots] = 1 + \sqrt2$ của $\sqrt2$ chính là số $1 + \sqrt2$. Ma trận với các hàng $(1, 1)$ và $(0, 1)$ biến $\sqrt2$ thành số đó.
2. Các hàng $(1, 5)$ và $(0, 1)$ cho $\xi + 5$. Các hàng $(0, 1)$ và $(1, 0)$ cho $1/\xi$, với định thức $-1$.
3. Chứng minh cần một khai triển của $P/Q$ với $(-1)^{m-1} = PQ' - P'Q$. Độ dài của hai khai triển hơn kém nhau một, nên đúng một trong hai khai triển có dấu cần thiết.
:::

::: answer chk:dcfr-constant
1. Phần đuôi là phần đuôi của tỉ số vàng, nên $k(\xi) = 1/\sqrt5$.
2. Giới hạn trên không phụ thuộc vào hữu hạn thương riêng, nên ta lại có $k(\xi) = 1/\sqrt5$. Phần tử $100$ cho một phân số tốt và không cho gì thêm.
3. Các thương riêng $2, 4, 6, \dots$ không bị chặn. Theo @cor:dcfr-bounded, hằng số là $0$.
:::

::: answer chk:dcfr-spectrum
1. Số thứ nhất tương đương với $\varphi$, nên giá trị là $\sqrt5$. Số thứ hai là một nghiệm của $(2X - 1)^2 = 8$. Dạng tương ứng là $f(x, y) = 4x^2 - 4xy - 7y^2$ với $D = 128$. Nó nhận giá trị $1$ tại $(2, 1)$, nên $m(f) = 1$ và $1/k(\xi) = \sqrt{128} = 11.31\ldots$. Số $\sqrt2 + \frac12$ không tương đương với $\sqrt2$.
2. Nếu $a_{n+1} \geq 4$ với vô hạn $n$, thì $x_{n+1} > 4$ với các $n$ này, và $1/k(\xi) \geq 4$.
3. Cận $q_n/q_{n-1} < 3$ dùng $a_n \leq 2$, và điều này chỉ đúng từ một chỗ nào đó trở đi.
:::

::: answer chk:dcfr-markov
1. Chúng là $(1, 2, 5)$, vì $3\cdot2\cdot5 - 29 = 1$, rồi $(2, 29, 169)$, vì $3\cdot2\cdot29 - 5 = 169$, và $(5, 29, 433)$, vì $3\cdot5\cdot29 - 2 = 433$.
2. Đường đi là $(5, 29, 433)$, $(2, 5, 29)$, $(1, 2, 5)$, $(1, 1, 2)$, $(1, 1, 1)$.
3. Ta có $9 - \frac{4}{25} = \frac{221}{25}$, nên số đó là $\frac{\sqrt{221}}{5}$. Đây là giá trị của chu kỳ $2, 2, 1, 1$.
4. Chứng minh lấy chiều cao lớn nhất trên chu trình và nói rằng cả hai bộ ba kề đều thấp hơn. Nếu có các chiều cao bằng nhau, thì ta chỉ biết rằng chúng không cao hơn, và sẽ không có mâu thuẫn.
:::

::: answer chk:dcfr-e
1. Các thương riêng $2, 1, 2, 1, 1$ cho $2$, $3$, $\frac83$, $\frac{11}{4}$, $\frac{19}{7}$.
2. Với $g(x) = x(x-1)$, ta được $g(0) = g(1) = 0$, $g'(0) = -1$, $g'(1) = 1$ và $g'' = 2$. Vậy $Q = -z + 2$ và $P = z + 2$, và xấp xỉ là $\frac{2+z}{2-z}$. Tại $z = 1$, nó là $3$, phân số hội tụ ứng với $A_1$.
3. Chứng minh chỉ cho thấy rằng $q_je - p_j \to 0$. Giá trị của một liên phân số vô hạn là số vô tỉ, nên định lý chứng minh rằng $e$ vô tỉ.
:::

::: answer chk:dcfr-exponent
1. Ta có $\log a_{n+1} = 2\log(n+1)$, và $\log q_n \geq cn$ với $n$ lớn và một $c > 0$ nào đó. Vậy $\mu(\xi) = 2$. Các thương riêng không bị chặn, nên $k(\xi) = 0$.
2. Nó là $-\log(2.668\cdot10^{-7})/\log113 = 15.137/4.727 = 3.202$.
3. Thương $\log a_{n+1}/\log q_n = q_n\log2/\log q_n$ tiến đến $\infty$, nên $\mu(\xi) = \infty$.
:::

::: answer chk:dcfr-three-distances
1. Các điểm là $0$, $0.6180$, $0.2361$, $0.8541$, $0.4721$ với $k = 0, 1, 2, 3, 4$. Vậy $r = 2$ và $s = 3$, với $\alpha = 0.2361$ và $\beta = 0.1459$. Có ba cung với độ dài $\alpha$ và hai cung với độ dài $\beta$. Ở đây $N = r + s$.
2. Ta có $r = 5$ và $s = 8$. Vì $5 \leq 6 < 8$, chỉ số đứng ngay sau là $6 + 5 - 8 = 3$.
3. Đó là $n = 2$ và $j = 1$, vì $\max(5,\ 2 + 5) < 10 \leq 2 + 2\cdot5$.
:::

::: answer chk:dcfr-small
1. Ta có $\frac38 = [0; 2, 1, 2]$, và luôn có $z(q) \geq 2$, vì $a_n \geq 2$. Vậy $z(8) = 2$. Với $q = 10$, các phân số là $\frac1{10} = [0; 10]$, $\frac3{10} = [0; 3, 3]$, $\frac7{10} = [0; 1, 2, 3]$ và $\frac9{10} = [0; 1, 9]$. Vậy $z(10) = 3$.
2. Với $n = 3$, ta có $\frac{F_2}{F_3} = \frac12 = [0; 2]$. Từ $\frac{F_n}{F_{n+1}} = \frac{1}{1 + F_{n-1}/F_n}$, ta được $\frac{F_{n-1}}{F_n} = [0; 1, \dots, 1, 2]$ với mọi $n \geq 3$.
3. Một liên phân số $[0; a_1, a_2, \dots]$ giảm khi $a_1$ tăng, và nó tăng theo $a_2$, rồi cứ luân phiên như vậy. Vậy phần tử nhỏ nhất là $x = [0; 4, 1, 4, 1, \dots]$ và phần tử lớn nhất là $y = [0; 1, 4, 1, 4, \dots]$. Từ $x = \frac{1+x}{5+4x}$, ta được $4x^2 + 4x - 1 = 0$ và $x = \frac{\sqrt2-1}{2}$. Khi đó $y = \frac{1}{1+x} = 2\sqrt2 - 2$.
:::

## Bài tập

::: solution exr:dcfr-matrix-product
$$ \begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 3 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 4 & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 7 & 2 \\ 3 & 1 \end{pmatrix}\begin{pmatrix} 4 & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 30 & 7 \\ 13 & 3 \end{pmatrix} . $$
Giá trị là $\frac{30}{13}$, và phân số hội tụ ngay trước nó là $\frac73$. Định thức là $90 - 91 = -1$, tích của ba định thức $-1$.
:::

::: solution exr:dcfr-root-three
Ta có $\sqrt3 = [1; 1, 2, 1, 2, \dots]$. Chu kỳ là $1, 2$, và theo @ex:dcfr-constants, $1/k(\sqrt3) = \sqrt{12}$. Vậy $k(\sqrt3) = \frac{1}{\sqrt{12}} = 0.2886\ldots$.
:::

::: solution exr:dcfr-neighbors
Các phần tử mới là $3\cdot1\cdot5 - 13 = 2$, $3\cdot1\cdot13 - 5 = 34$ và $3\cdot5\cdot13 - 1 = 194$. Vậy các bộ ba kề là $(1, 2, 5)$, $(1, 13, 34)$ và $(5, 13, 194)$.
:::

::: solution exr:dcfr-seven-points
Các số $\{k\xi\}$ với $k = 1, \dots, 6$ là $0.4142$, $0.8284$, $0.2426$, $0.6569$, $0.0711$, $0.4853$. Vậy $r = 5$ và $s = 2$, với $\alpha = 0.0711$ và $\beta = 0.1716$. Vì $r + s = N$, có hai độ dài: $7 - 5 = 2$ cung với độ dài $0.0711$, và $7 - 2 = 5$ cung với độ dài $0.1716$.
:::

::: solution exr:dcfr-hurwitz
Đặt $u_n = q_{n-1}/q_n$ với $n \geq 0$, nên $u_0 = 0$. Với $n \geq 1$, hệ thức truy hồi cho $1/u_n = a_n + u_{n-1}$. Với $x_n = a_n + 1/x_{n+1}$, ta được
$$ S_{n-1} = x_n + u_{n-1} = \frac{1}{u_n} + \frac{1}{x_{n+1}}, \qquad S_n = x_{n+1} + u_n . $$
Giả sử $S_{n-1}, S_n, S_{n+1}$ đều không quá $\sqrt5$. Khi đó $0 < \frac{1}{x_{n+1}} \leq \sqrt5 - \frac{1}{u_n}$ và $0 < x_{n+1} \leq \sqrt5 - u_n$. Tích của hai bất đẳng thức này là
$$ 1 \leq \Bigl(\sqrt5 - \frac{1}{u_n}\Bigr)(\sqrt5 - u_n) = 6 - \sqrt5\Bigl(u_n + \frac{1}{u_n}\Bigr) . $$
Vậy $u_n + 1/u_n \leq \sqrt5$, nghĩa là $u_n^2 - \sqrt5u_n + 1 \leq 0$. Các nghiệm của đa thức này là $\frac{\sqrt5 \pm 1}{2}$, và $u_n$ hữu tỉ, nên $u_n > \frac{\sqrt5-1}{2}$. Cùng lập luận đó cho $S_n$ và $S_{n+1}$ cho $u_{n+1} > \frac{\sqrt5-1}{2}$, nên $1/u_{n+1} < \frac{\sqrt5+1}{2}$. Khi đó $a_{n+1} = 1/u_{n+1} - u_n < \frac{\sqrt5+1}{2} - \frac{\sqrt5-1}{2} = 1$, một mâu thuẫn.

Vậy $S_n > \sqrt5$ với vô hạn $n$, và $1/k(\xi) = \limsup S_n \geq \sqrt5$.
:::

::: solution exr:dcfr-negative
Ma trận với các hàng $(-1, 0)$ và $(0, 1)$ có định thức $-1$ và biến $\xi$ thành $-\xi$. Đặt $x_1 = [a_1; a_2, \dots]$ và $x_2 = [a_2; a_3, \dots]$. Khi đó
$$ -\xi = -a_0 - \frac{1}{x_1} = (-a_0 - 1) + \frac{x_1 - 1}{x_1} = (-a_0 - 1) + \cfrac{1}{1 + \cfrac{1}{x_1 - 1}} . $$
Nếu $a_1 \geq 2$, thì $x_1 - 1 = [a_1 - 1; a_2, \dots]$ và $-\xi = [-a_0 - 1; 1, a_1 - 1, a_2, a_3, \dots]$. Nếu $a_1 = 1$, thì $x_1 - 1 = 1/x_2$ và $-\xi = [-a_0 - 1; 1 + a_2, a_3, \dots]$. Trong cả hai trường hợp, phần đuôi là phần đuôi của $\xi$, đúng như định lý Serret nói.
:::

::: solution exr:dcfr-root-thirteen
Lấy $\xi = [3; 3, 3, \dots] = \frac{3+\sqrt{13}}{2}$. Chu kỳ là $3$, và ma trận có các hàng $(3, 1)$ và $(1, 0)$. Vậy $t = 3$, $s = 1$ và $D = 9 + 4 = 13$. Theo @prop:dcfr-period, $1/k(\xi) = \sqrt{13}$.
:::

::: solution exr:dcfr-coprime
Giả sử một số nguyên tố $p$ là ước của hai phần tử của một bộ ba. Theo phương trình, $p$ là ước của bình phương của phần tử thứ ba, nên $p$ là ước của cả ba. Khi đó $p$ là ước của mọi phần tử của mỗi bộ ba kề, vì phần tử mới có dạng $3xy - z$. Theo @thm:dcfr-markov-tree, có một đường đi qua các bộ ba kề nhau dẫn đến $(1, 1, 1)$. Vậy $p$ là ước của $1$, một mâu thuẫn.
:::

::: solution exr:dcfr-edges
Với $n = 1$, các bộ ba là $(1, 1, 2)$ và $(2, 1, 5)$. Giả sử $(1, F_{2n-1}, F_{2n+1})$ là một bộ ba Markov. Bộ ba kề của nó với một phần tử giữa mới là $(1, F_{2n+1}, 3F_{2n+1} - F_{2n-1})$. Vì $F_{2n} = F_{2n+1} - F_{2n-1}$,
$$ F_{2n+3} = F_{2n+2} + F_{2n+1} = 2F_{2n+1} + F_{2n} = 3F_{2n+1} - F_{2n-1} . $$
Với các số Pell, thay $P_{2n-1}$ bằng $3\cdot2\cdot P_{2n+1} - P_{2n-1}$. Vì $2P_{2n} = P_{2n+1} - P_{2n-1}$,
$$ P_{2n+3} = 2P_{2n+2} + P_{2n+1} = 5P_{2n+1} + 2P_{2n} = 6P_{2n+1} - P_{2n-1} . $$
Vậy cả hai khẳng định suy ra bằng quy nạp.
:::

::: solution exr:dcfr-first-integral
Đặt $J_k = \int_0^1x^ke^x\,dx$. Khi đó $J_0 = e - 1$, và $J_k = e - kJ_{k-1}$ nhờ tích phân từng phần. Vậy $J_1 = 1$, $J_2 = e - 2$, $J_3 = 6 - 2e$ và $J_4 = 9e - 24$. Do đó $A_1 = J_2 - J_1 = e - 3$ và
$$ A_2 = \tfrac12(J_4 - 2J_3 + J_2) = \tfrac12(14e - 38) = 7e - 19 . $$
Hàm dưới dấu tích phân của $A_2$ dương trong $(0, 1)$ và không quá $\frac12\cdot\frac{1}{16}e$. Vậy $0 < 7e - 19 \leq \frac{e}{32}$. Vế trái cho $e > \frac{19}{7}$. Vế phải cho $\frac{223}{32}e \leq 19$, nên $e \leq \frac{608}{223} = 2.72645\ldots$.
:::

::: solution exr:dcfr-square
Số $\xi$ cũng vô tỉ. Cho $0 < \nu < \mu(\xi)$. Có vô hạn $p/q$ tối giản với $0 < \lvert\xi - p/q\rvert < q^{-\nu} \leq 1$. Với mỗi $q$ chỉ có hữu hạn $p$, nên $q$ không bị chặn. Khi đó
$$ 0 < \Bigl\lvert\xi^2 - \frac{p^2}{q^2}\Bigr\rvert = \Bigl\lvert\xi - \frac pq\Bigr\rvert\,\Bigl\lvert\xi + \frac pq\Bigr\rvert < (2\lvert\xi\rvert + 1)\,(q^2)^{-\nu/2} . $$
Vế trái khác $0$, vì $\xi^2$ vô tỉ. Phân số $p^2/q^2$ là tối giản. Với mỗi $\nu' < \frac\nu2$, vế phải nhỏ hơn $(q^2)^{-\nu'}$ với $q$ lớn. Vậy $\mu(\xi^2) \geq \frac\nu2$ với mọi $\nu < \mu(\xi)$, và đây là khẳng định cần chứng minh.
:::

::: solution exr:dcfr-moebius
Đặt $\Delta = ad - bc$ và $\eta = \frac{a\xi+b}{c\xi+d}$. Số $\eta$ vô tỉ, và $\xi = \frac{d\eta-b}{-c\eta+a}$ với định thức $\Delta$. Vậy chỉ cần chứng minh $\mu(\eta) \geq \mu(\xi)$, vì ta có thể đổi chỗ hai số này.

Cho $1 < \nu < \mu(\xi)$. Có vô hạn $p/q$ tối giản với $0 < \lvert\xi - p/q\rvert < q^{-\nu}$, và với chúng $q \to \infty$. Đặt $P = ap + bq$ và $Q = cp + dq$. Khi đó $Q = q(c\xi + d) + c(p - q\xi)$, và $p - q\xi \to 0$ vì $\nu > 1$. Vậy $\lvert Q\rvert \leq C_1q$ với $q$ lớn, và $\lvert Q\rvert \geq C_2q$ với $C_2 > 0$. Các hằng số này phụ thuộc vào $\xi$ và vào $a, b, c, d$. Một phép tính cho
$$ \eta - \frac PQ = \frac{(a\xi+b)Q - (c\xi+d)P}{(c\xi+d)Q} = \frac{\Delta(q\xi - p)}{(c\xi+d)Q} . $$
Vậy $0 < \lvert\eta - P/Q\rvert \leq C_3q^{-\nu} \leq C_4\lvert Q\rvert^{-\nu}$. Gọi $Q'$ là mẫu số của $P/Q$ ở dạng tối giản. Khi đó $Q' \leq \lvert Q\rvert$, nên sai số không quá $C_4(Q')^{-\nu}$. Các sai số khác $0$ và tiến đến $0$, nên có vô hạn phân số khác nhau xuất hiện, và $Q' \to \infty$ vì $\eta$ vô tỉ. Với $\nu' < \nu$, ta có $C_4(Q')^{-\nu} < (Q')^{-\nu'}$ với $Q'$ lớn. Vậy $\mu(\eta) \geq \nu'$, và do đó $\mu(\eta) \geq \mu(\xi)$.
:::

::: solution exr:dcfr-e-quotient
Phương trình $C_n = B_n - A_n$ đúng với mọi $n \geq 0$. Với $n \geq 1$, cộng $C_{n-1} = -A_n - B_{n-1}$ với $C_{n-1} = B_{n-1} - A_{n-1}$. Điều này cho $2C_{n-1} = -A_n - A_{n-1}$. Bây giờ
$$ A_{n+1} = -B_n - C_n = A_n - 2B_n = A_n + 4nA_n - 2C_{n-1} = (4n+2)A_n + A_{n-1} . $$
Hàm dưới dấu tích phân của $A_n$ có dấu $(-1)^n$ trong $(0, 1)$. Vậy $y_n = -A_n/A_{n-1}$ dương với $n \geq 1$. Chia hệ thức truy hồi cho $A_n$, ta được $\frac{1}{y_n} = 4n + 2 + y_{n+1}$. Vậy $0 < y_n < 1$ với mọi $n \geq 1$, và phần nguyên của $1/y_n$ là $4n + 2$. Do đó $y_1 = [0; 6, 10, 14, \dots]$. Cuối cùng, $A_0 = e - 1$ và $A_1 = e - 3$, nên
$$ 2 + y_1 = 2 + \frac{3 - e}{e - 1} = \frac{e+1}{e-1} . $$
:::

::: solution exr:dcfr-third
Cho $\xi$ không tương đương với $\varphi$ và cũng không tương đương với $\sqrt2$. Nếu $a_n \geq 3$ vô hạn lần, thì $1/k(\xi) \geq 3$. Nếu không, thì từ một chỗ nào đó trở đi danh sách chỉ gồm $1$ và $2$, và như trong chứng minh của @thm:dcfr-first-two, cả hai xuất hiện vô hạn lần. Vậy danh sách gồm các dãy số $1$ và các dãy số $2$ xen kẽ nhau. Tại chỗ của một số $2$, tổng $S_n$ là $2$ cộng với hai số $[0; \dots]$, mỗi phía một số. Mọi ước lượng đều với $n$ lớn, để danh sách theo chiều ngược đủ dài.

*Một dãy số $2$ có độ dài một, xuất hiện vô hạn lần.* Tại chỗ này, cả hai phía đều là $[0; 1, \dots] > \frac12$. Vậy $S_n > 3$.

*Một dãy số $1$ có độ dài một, xuất hiện vô hạn lần.* Lấy số $2$ bên cạnh nó. Một phía là $[0; 1, 2, \dots] > [0; 1, 2] = \frac23$. Phía kia ít nhất là $[0; 2, \dots] > \frac13$. Vậy $S_n > 3$.

Trong cả hai trường hợp, $1/k(\xi) \geq 3$. Trong các trường hợp còn lại, mọi dãy từ một chỗ nào đó trở đi có độ dài ít nhất là hai.

*Một dãy số $1$ có độ dài ít nhất là ba, xuất hiện vô hạn lần.* Lấy số $2$ bên cạnh nó. Một phía là $[0; 1, 1, w]$ với $1 < w < 2$. Số này là $\frac{w+1}{2w+1} > \frac35$. Phía kia là $[0; 2, v]$, trong đó $v = [2; \dots] > 2$ hoặc $v = [1; 1, w'] > \frac32$. Vậy nó lớn hơn $\frac{1}{2 + 2/3} = \frac38$, và $S_n > 2 + \frac35 + \frac38 = 2.975$.

*Một dãy số $2$ có độ dài ít nhất là ba, xuất hiện vô hạn lần.* Lấy số $2$ của dãy này nằm cạnh một dãy số $1$. Ở phía của số $1$, ta có $[0; 1, 1, w]$, trong đó $w = [1; \dots] < 2$ hoặc $w = [2; 2, \dots] < \frac52$. Vậy phía này lớn hơn $\frac{5/2 + 1}{5 + 1} = \frac{7}{12}$. Phía kia là $[0; 2, 2, \dots] > [0; 2, 2] = \frac25$. Vậy $S_n > 2 + \frac{7}{12} + \frac25 = 2.983\ldots$.

Trong trường hợp cuối cùng, mọi dãy từ một chỗ nào đó trở đi có độ dài hai. Khi đó $\xi$ tương đương với $[\overline{2; 2, 1, 1}]$, và $1/k(\xi) = \sqrt{221}/5 = 2.9732\ldots$ theo @ex:dcfr-constants. Mọi giá trị khác ít nhất là $2.975$, trừ $\sqrt5$ và $\sqrt8$.
:::

::: solution exr:dcfr-uncountable
Cho $r_1 < r_2 < \dots$ là các số nguyên dương. Cho $\xi$ có $a_0 = 0$ rồi đến các khối $2, 2$, ngăn cách nhau bởi $r_1$, rồi $r_2$, rồi $r_3$ phần tử $1$, và cứ thế tiếp tục. Các dãy khác nhau cho các số khác nhau, và có không đếm được dãy số nguyên dương tăng ngặt.

Tại chỗ của một số $1$, ta có $S_n < 1 + 1 + 1 = 3$. Tại chỗ của một số $2$, một phía là một số $2$ rồi đến một dãy số $1$ dài, và phía kia là một dãy số $1$ dài. Độ dài của các dãy này tiến đến $\infty$, nên hai phía tiến đến
$$ [0; 2, 1, 1, 1, \dots] = \frac{1}{2 + 1/\varphi} = \frac{1}{1 + \varphi} = \frac{1}{\varphi^2} \qquad\text{và}\qquad [0; 1, 1, 1, \dots] = \frac1\varphi . $$
Tổng của chúng là $1$, vì $\varphi + 1 = \varphi^2$. Vậy $S_n \to 3$ dọc theo các chỗ của các phần tử $2$. Do đó $\limsup S_n = 3$ và $k(\xi) = \frac13$.
:::

::: solution exr:dcfr-prime-power
Số $m$ xuất hiện trong một bộ ba. Nếu nó không là phần tử lớn nhất, ta đi xuống trong cây. Bộ ba kề thấp hơn thay phần tử lớn nhất, nên nó vẫn chứa $m$, và sau hữu hạn bước $m$ là phần tử lớn nhất. Vậy có ít nhất một bộ ba.

Theo @exr:dcfr-coprime, các phần tử của một bộ ba đôi một nguyên tố cùng nhau. Cho $p = 2$ và cho $(a, b, m)$ là một bộ ba với phần tử lớn nhất $m$. Khi đó $a$ và $b$ lẻ, nên $a^2 + b^2 \equiv 2 \pmod 4$. Nhưng $m$ là ước của $a^2 + b^2 = m(3ab - m)$. Vậy $m = 2$ và $a = b = 1$.

Bây giờ cho $p$ lẻ, và cho $(a, b, m)$ và $(a', b', m)$ là hai bộ ba với phần tử lớn nhất $m$. Không phần tử nào trong $a, b, a', b'$ chia hết cho $p$. Thay $a^2 = 3abm - m^2 - b^2$ và $a'^2 = 3a'b'm - m^2 - b'^2$ vào $a^2b'^2 - a'^2b^2$. Điều này cho
$$ (ab' - a'b)(ab' + a'b - 3mbb') = m^2(b^2 - b'^2) . $$
Nếu đổi chỗ $a'$ và $b'$, ta được
$$ (aa' - bb')(aa' + bb' - 3mba') = m^2(b^2 - a'^2) . $$
Giả sử $p$ không là ước của $ab' - a'b$ và cũng không là ước của $aa' - bb'$. Vì $p$ là ước của cả hai vế phải và của $m$, nó là ước của $ab' + a'b$ và $aa' + bb'$. Khi đó $b(a'^2 - b'^2) = a'(ab' + a'b) - b'(aa' + bb')$ chia hết cho $p$, nên $p$ là ước của $a'^2 - b'^2$. Nó cũng là ước của $a'^2 + b'^2 = m(3a'b' - m)$. Vậy $p$ là ước của $2a'^2$, một mâu thuẫn.

Vậy $p$ là ước của một trong hai hiệu. Giả sử nó là ước của $ab' - a'b$. Khi đó nó không là ước của $ab' + a'b$, vì nếu không thì nó là ước của $2ab'$. Do đó $m^2 = p^{2n}$ là ước của $ab' - a'b$. Cả hai tích nằm giữa $1$ và $m^2$, nên hiệu có giá trị tuyệt đối nhỏ hơn $m^2$. Vậy hiệu bằng $0$, và $ab' = a'b$. Vì $a, b$ nguyên tố cùng nhau và $a', b'$ cũng vậy, $a = a'$ và $b = b'$. Nếu $p$ là ước của $aa' - bb'$, cùng lập luận đó cho $a = b'$ và $b = a'$. Trong cả hai trường hợp, hai bộ ba bằng nhau, không kể thứ tự. Zhang đưa ra một chứng minh sơ cấp trong [@zhang2007].
:::

::: solution exr:dcfr-table
Các dòng đầu tiên của bảng như sau.

| $d$ | Chu kỳ của $\sqrt d$ | $D$ | $\min s_i$ | $1/k(\sqrt d)$ |
| --- | --- | --- | --- | --- |
| $2$ | $2$ | $8$ | $1$ | $2.8284$ |
| $3$ | $1, 2$ | $12$ | $1$ | $3.4641$ |
| $5$ | $4$ | $20$ | $1$ | $4.4721$ |
| $6$ | $2, 4$ | $96$ | $2$ | $4.8990$ |
| $7$ | $1, 1, 1, 4$ | $252$ | $3$ | $5.2915$ |
| $8$ | $1, 4$ | $32$ | $1$ | $5.6569$ |

Tất cả $43$ giá trị với $d \leq 50$ đều khớp với $1/k(\sqrt d) = 2\sqrt d$, và gói `examples/T8/spectrum` kiểm tra chúng. Để chứng minh, lấy dạng $f(x, y) = x^2 - dy^2$ với nghiệm $\sqrt d$ và biệt thức $4d$, một số không chính phương. Dạng này có hệ số nguyên, và nó khác $0$ tại các điểm nguyên khác $(0, 0)$. Vì $f(1, 0) = 1$, ta có $m(f) = 1$. Theo @prop:dcfr-form, $k(\sqrt d) = \frac{1}{\sqrt{4d}}$.
:::

::: solution exr:dcfr-lean
Phương trình cho $z(3xy - z) = x^2 + y^2$, nên phần tử mới dương. Nếu nó ít nhất là $y$, thì $(z - y)(3xy - z - y) \geq 0$. Điều này có nghĩa là $x^2 + 2y^2 \geq 3xy^2 \geq 3y^2$, mâu thuẫn với $x < y$.

```lean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

example (x y z : ℤ) (hx : 0 < x) (hxy : x < y) (hyz : y < z)
    (h : x ^ 2 + y ^ 2 + z ^ 2 = 3 * x * y * z) :
    x ^ 2 + y ^ 2 + (3 * x * y - z) ^ 2 = 3 * x * y * (3 * x * y - z) ∧
      0 < 3 * x * y - z ∧ 3 * x * y - z < y := by
  have hy : 0 < y := hx.trans hxy
  have hz : 0 < z := hy.trans hyz
  have hprod : z * (3 * x * y - z) = x ^ 2 + y ^ 2 := by linarith [h]
  refine ⟨by linarith [h], ?_, ?_⟩
  · have hpos : 0 < z * (3 * x * y - z) := by
      rw [hprod]
      positivity
    exact (mul_pos_iff_of_pos_left hz).1 hpos
  · by_contra hle
    have h1 : 0 ≤ (z - y) * (3 * x * y - z - y) :=
      mul_nonneg (by linarith) (by linarith)
    have h2 : x ^ 2 < y ^ 2 := by nlinarith
    have h3 : 0 ≤ (x - 1) * y ^ 2 := mul_nonneg (by linarith) (sq_nonneg y)
    nlinarith
```
:::
