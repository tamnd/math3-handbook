---
title: "Đa thức zeta"
source: content/D13-posets-lattices-matroids/05-birkhoff-representation/06-brk-zeta-polynomial.md
source_hash: "34382bac"
translator: agent
reviewed_by: ""
---

Đa thức thứ tự của Chương 2 đếm các ánh xạ bảo toàn thứ tự từ $P$ tới xích $[m]$. Mục này đếm một đối tượng thứ hai, các đa xích của một tập sắp thứ tự, và chỉ ra rằng hai số đếm bằng nhau khi tập sắp thứ tự là $J(P)$. Một *đa xích* có $k$ hạng tử trong một tập sắp thứ tự là một dãy $x_1 \le x_2 \le \dots \le x_k$, trong đó cho phép lặp lại, như ở Chương 9 của D2.

::: definition def:brk-zeta-polynomial (Đa thức zeta) {lean="none: Mathlib has no zeta polynomial; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn, và cho $m \ge 2$ là một số nguyên. Khi đó $Z(P, m)$ là số đa xích $x_1 \le x_2 \le \dots \le x_{m-1}$ trong $P$. @prop:brk-zeta-values chỉ ra rằng có đúng một đa thức nhận giá trị $Z(P, m)$ tại mỗi số nguyên $m \ge 2$. Đa thức này là **đa thức zeta** của $P$, và ta cũng viết $Z(P, m)$ cho giá trị của nó tại một số $m$ bất kỳ.
:::

Độ lệch một đơn vị ở số các hạng tử được chọn để các công thức dưới đây trông đơn giản. Với $m = 2$, một đa xích là một phần tử, nên $Z(P, 2) = \lvert P \rvert$. Với $m = 3$, nó là một cặp $x_1 \le x_2$, nên $Z(P, 3)$ là số cặp với $x_1 \le x_2$. Các giá trị tại $m = 1$, $0$ và $-1$ là giá trị của đa thức, và chúng không nhất thiết đếm một đối tượng nào.

## Đa thức và các giá trị của nó

Với một tập sắp thứ tự hữu hạn $P$, gọi $a_i$ là số xích $y_1 < y_2 < \dots < y_i$ có $i$ phần tử, với $i \ge 1$. Nếu $P$ có một phần tử nhỏ nhất $\hat{0}$ và một phần tử lớn nhất $\hat{1}$, gọi $b_i$ là số xích $\hat{0} = y_0 < y_1 < \dots < y_i = \hat{1}$ có độ dài $i$, với $i \ge 0$. Vậy $b_0 = 1$ khi $\hat{0} = \hat{1}$, và $b_0 = 0$ trong trường hợp còn lại. Ta dùng hệ số nhị thức như một đa thức theo $m$:
$$ \binom{m}{i} = \frac{m (m - 1) \cdots (m - i + 1)}{i!} , \qquad \binom{m}{0} = 1 . $$
Tại $m = -1$, công thức này cho $\binom{-1}{i} = (-1)^i$, vì tử số là $(-1)(-2) \cdots (-i) = (-1)^i \, i!$.

::: proposition prop:brk-zeta-values (Đa thức và các giá trị của nó) {lean="none: planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn.

1. Với mỗi số nguyên $m \ge 2$,
$$ Z(P, m) = \sum_{i \ge 1} a_i \binom{m - 2}{i - 1} . $$
Vậy đa thức zeta tồn tại và duy nhất. Nó bằng $0$ khi $P = \varnothing$. Khi $P \ne \varnothing$, bậc của nó là $h(P) - 1$, trong đó $h(P)$ là số lớn nhất các phần tử của một xích.
2. Cho $P$ có một phần tử nhỏ nhất $\hat{0}$ và một phần tử lớn nhất $\hat{1}$. Khi đó, với mỗi số nguyên $m \ge 2$,
$$ Z(P, m) = \zeta^m(\hat{0}, \hat{1}) = \sum_{i \ge 0} b_i \binom{m}{i} . $$
3. Trong trường hợp của Phần 2, $Z(P, 1) = 1$ và $Z(P, -1) = \mu(\hat{0}, \hat{1})$. Ngoài ra $Z(P, 0) = 0$ nếu $\hat{0} \ne \hat{1}$, và $Z(P, m) = 1$ với mọi $m$ nếu $P$ có một phần tử.
:::

::: proof
Phần 1. Cho $m \ge 2$, và cho $x_1 \le \dots \le x_{m-1}$ là một đa xích. Nó có $m - 1 \ge 1$ hạng tử. Các giá trị khác nhau của nó lập thành một xích $y_1 < \dots < y_i$ với $i \ge 1$, và đa xích lặp lại $y_1$ một số $n_1 \ge 1$ lần, rồi $y_2$ một số $n_2 \ge 1$ lần, và cứ thế. Ngược lại, một xích có $i$ phần tử cùng với các số $n_1, \dots, n_i \ge 1$ có tổng $m - 1$ cho đúng một đa xích. Số dãy $n_1, \dots, n_i$ như vậy là số cách chọn $i - 1$ vết cắt trong $m - 2$ khe giữa $m - 1$ điểm xếp thành hàng, tức là $\binom{m - 2}{i - 1}$. Điều này chứng minh công thức.

Mỗi $\binom{m - 2}{i - 1}$ là một đa thức theo $m$ có bậc $i - 1$. Vậy tổng là một đa thức. Bậc của nó là chỉ số $i$ lớn nhất có $a_i > 0$, trừ đi $1$, tức là $h(P) - 1$, và hệ số cao nhất của nó là $a_{h(P)} / (h(P) - 1)! > 0$. Hai đa thức bằng nhau tại vô hạn số nguyên $m \ge 2$ thì bằng nhau. Khi $P = \varnothing$, mọi $a_i$ đều bằng $0$.

Phần 2. Mỗi đa xích $x_1 \le \dots \le x_{m-1}$ của $P$ cho đa xích $\hat{0} = u_0 \le u_1 \le \dots \le u_m = \hat{1}$ với $u_j = x_j$ khi $1 \le j \le m - 1$, và ngược lại. Theo Phần 1 của @prop:mob-zeta-powers, số các đa xích đó là $\zeta^m(\hat{0}, \hat{1})$. Bây giờ ta đếm chúng theo cách thứ hai. Với $1 \le j \le m$, gọi bước $j$ là một bước đi lên khi $u_{j-1} < u_j$. Các giá trị khác nhau của $u_0, \dots, u_m$ lập thành một xích $\hat{0} = y_0 < \dots < y_i = \hat{1}$, và có đúng $i$ trong $m$ bước là bước đi lên. Đa xích được xác định bởi xích này và tập các bước đi lên. Mỗi xích có độ dài $i$ và mỗi tập gồm $i$ bước trong $m$ bước đều xuất hiện. Vậy số đa xích là $\sum_i b_i \binom{m}{i}$. Khi $\hat{0} = \hat{1}$, đa xích duy nhất là đa xích hằng, và tổng bằng $b_0 = 1$.

Phần 3. Theo Phần 2, đa thức zeta là $\sum_i b_i \binom{m}{i}$. Cho $\hat{0} \ne \hat{1}$. Khi đó $b_0 = 0$, và $b_1 = 1$, vì xích duy nhất có độ dài $1$ là $\hat{0} < \hat{1}$. Tại $m = 1$, chỉ có $\binom{1}{0}$ và $\binom{1}{1}$ khác $0$, nên $Z(P, 1) = b_0 + b_1 = 1$. Tại $m = 0$, chỉ có $\binom{0}{0} = 1$ khác $0$, nên $Z(P, 0) = b_0 = 0$. Tại $m = -1$,
$$ Z(P, -1) = \sum_{i \ge 1} (-1)^i b_i = \mu(\hat{0}, \hat{1}) $$
theo @thm:mob-hall. Nếu $P$ có một phần tử, thì mọi đa xích đều là đa xích hằng, $Z(P, m) = 1$ với mọi $m \ge 2$, và do đó đa thức là hằng số $1$. Khi đó $Z(P, -1) = 1 = \mu(\hat{0}, \hat{0})$.
:::

Đây là các giá trị trong [@stanley2012, Proposition 3.12.1]. Phần 2 còn cho bậc dưới một dạng khác: nếu $\hat{0} \ne \hat{1}$, thì bậc là độ dài của xích dài nhất từ $\hat{0}$ tới $\hat{1}$. Phần 3 cần $\hat{0}$ và $\hat{1}$. Với $P = 2 + 1$, trong đó $a < b$ và $c$ đứng riêng, ta có $a_1 = 3$ và $a_2 = 1$. Vậy $Z(2 + 1, m) = 3 + (m - 2) = m + 1$, và giá trị tại $m = 1$ là $2$, không phải $1$.

## Tập dưới và ánh xạ bảo toàn thứ tự

Với dàn $J(P)$, đa thức zeta là một đa thức mà ta đã biết.

::: proposition prop:brk-zeta-order (Đa thức zeta của $J(P)$) {lean="none: planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. Khi đó $Z(J(P), m) = \Omega(P, m)$ với mỗi số nguyên $m \ge 2$. Vậy đa thức zeta của $J(P)$ là đa thức thứ tự của $P$.
:::

::: proof
Cho $m \ge 2$. Một đa xích $D_1 \subseteq \dots \subseteq D_{m-1}$ trong $J(P)$ chính là một dãy các tập dưới $D_1 \subseteq \dots \subseteq D_{m-1} \subseteq D_m$ với $D_m = P$. Theo @sec:lnx-order-polynomial, các dãy này tương ứng một đối một với các ánh xạ bảo toàn thứ tự $f : P \to [m]$, qua $D_k = \{x : f(x) \le k\}$. Vậy hai số bằng nhau với mỗi $m \ge 2$. Theo @thm:lnx-order-polynomial, $\Omega(P, m)$ là một đa thức theo $m$ khi $P \ne \varnothing$. Khi $P = \varnothing$, cả hai vế đều bằng $1$ với mọi $m$. Hai đa thức bằng nhau tại mọi số nguyên $m \ge 2$ thì bằng nhau.
:::

[@stanley2012, Section 3.12] phát biểu kết quả này dưới dạng $\Omega_P(m) = Z(J(P), m)$. Cùng với @prop:brk-zeta-values, nó cho ngay một số tính chất của đa thức thứ tự. Cho $P$ có $n \ge 1$ phần tử. Dàn $J(P)$ có $\hat{0} = \varnothing \ne P = \hat{1}$, nên:

- $\Omega(P, 1) = 1$ và $\Omega(P, 0) = 0$;
- $\Omega(P, 2) = \lvert J(P) \rvert$, số tập dưới;
- $\Omega(P, -1) = \mu(\varnothing, P)$, hàm Möbius của dàn $J(P)$;
- bậc của $\Omega(P, m)$ là độ dài $n$ của $J(P)$, và hệ số cao nhất là $b_n / n!$, trong đó $b_n = e(P)$ là số xích tối đại của $J(P)$, theo @prop:brk-maximal-chains.

Tính chất thứ nhất và thứ hai dễ thấy trực tiếp. Tính chất cuối là một phần của @thm:lnx-order-polynomial. Tính chất thứ ba là mới: nó tính một hàm Möbius từ một số đếm các ánh xạ.

::: example ex:brk-zeta-two-one (Tập sắp thứ tự $2 + 1$)
Theo Chương 2, $\Omega(2 + 1, m) = m^2 (m + 1) / 2$. Ta tìm lại nó từ dàn $J(2 + 1)$ ở @fig:brk-down-sets. Các xích từ $\varnothing$ tới $\{a, b, c\}$ là: một xích có độ dài $1$; bốn xích có độ dài $2$, mỗi xích đi qua một trong bốn phần tử ở giữa; và ba xích tối đại có độ dài $3$. Vậy $b_1 = 1$, $b_2 = 4$, $b_3 = 3$, và
$$ Z(J(2 + 1), m) = m + 4 \binom{m}{2} + 3 \binom{m}{3} = \frac{m^2 (m + 1)}{2} . $$
Tại $m = 2$, giá trị là $6$, số tập dưới. Tại $m = 3$, giá trị là $18$, số ánh xạ $f : 2 + 1 \to [3]$ với $f(a) \le f(b)$, tức là $6 \cdot 3$. Tại $m = 1$ và $m = 0$, các giá trị là $1$ và $0$.
:::

Để xem giá trị tại $-1$, lấy một xích $P$ có hai phần tử $x < y$. Các tập dưới $\varnothing \subset \{x\} \subset \{x, y\}$ của nó lập thành một xích có ba phần tử, và theo Chương 2, $\Omega(P, m) = \binom{m + 1}{2}$. Tại $m = -1$, giá trị này là $\binom{0}{2} = 0$. Thật vậy, trong một xích $s < u < t$ có ba phần tử, theo @thm:mob-hall, $\mu(s, t) = -c_1 + c_2 = -1 + 1 = 0$.

Các phép thử của `examples/D13/downsets` đếm các đa xích của $J(P)$ cho mọi tập sắp thứ tự có nhiều nhất $5$ phần tử và $m \le 5$. Chúng so sánh số đếm với $\Omega(P, m)$, với một phép đếm trực tiếp các ánh xạ, và với đa thức của Phần 2. Chúng cũng kiểm tra các giá trị tại $1$, $0$ và $-1$ so với hàm Möbius, được tính bằng công thức truy hồi của nó.

::: check chk:brk-zeta-polynomial

1. Tính $Z(P, m)$ cho một xích $P$ có $3$ phần tử, trước hết từ định nghĩa, rồi từ Phần 1 của @prop:brk-zeta-values.
2. Cho $P$ là tập sắp thứ tự chỉ với các quan hệ $a < c$ và $b < c$. Dùng $J(P)$ và @prop:brk-zeta-order để tìm $\Omega(P, 2)$.
3. Vì sao Phần 3 của @prop:brk-zeta-values không đúng với $P = 2 + 1$, trong khi Phần 1 vẫn đúng?
:::
