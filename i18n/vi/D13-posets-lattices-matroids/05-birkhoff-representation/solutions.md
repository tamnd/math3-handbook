---
title: "Lời giải"
source: content/D13-posets-lattices-matroids/05-birkhoff-representation/solutions.md
source_hash: "ee2800ff"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:brk-opening

1. Vì $600 = 2^3 \cdot 3 \cdot 5^2$, nên các lũy thừa nguyên tố là $2$, $4$, $8$, $3$, $5$ và $25$. Một ước của $360$ chia hết cho $8$ và cho $9$ thì chia hết cho $72$. Vậy ước đó là $72$ hoặc $360$.
2. Ở đây $\gcd(60, 72) = 12 = 2^2 \cdot 3$, với các lũy thừa nguyên tố $\{2, 4, 3\}$. Giao của $\{2, 4, 3, 5\}$ và $\{2, 4, 8, 3, 9\}$ cũng là $\{2, 4, 3\}$.
3. Một tập con chứa $\hat{1}$ phải chứa $a$ và $b$. Vậy các tập con $\{\hat{1}\}$, $\{a, \hat{1}\}$ và $\{b, \hat{1}\}$ không đóng theo chiều đi xuống. Năm tập con còn lại là năm tập đã nêu trong bài.
:::

::: answer chk:brk-down-sets

1. Các tập dưới là $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$ và $\{a, b, c\}$. Theo @prop:brk-principal, các tập dưới bất khả quy đối với hội là các tập dưới chính $\{a\}$, $\{b\}$ và $\{a, b, c\}$.
2. Lấy $D = \{c\}$ và $E = \{a, c, d\}$. Khi đó $E \setminus D = \{a, d\}$, và với $x = a$, tập dưới $\{a, c\}$ nằm hẳn giữa $D$ và $E$. Phần tử $x = d$ cũng được, với $\{c, d\}$.
3. Ở đây $J(P) = B_3$. Theo @prop:brk-maximal-chains, số xích tối đại là số mở rộng tuyến tính của phản xích, tức là $3! = 6$.
:::

::: answer chk:brk-theorem

1. Các phần tử bất khả quy đối với hội của $D_{12}$ là $2$, $4$ và $3$, với $2 < 4$. Các tập dưới của tập sắp thứ tự này là $\varnothing$, $\{2\}$, $\{3\}$, $\{2, 4\}$, $\{2, 3\}$ và $\{2, 4, 3\}$. Theo thứ tự đó, chúng ứng với các ước $1$, $2$, $3$, $4$, $6$ và $12$.
2. Ở đây $\operatorname{Irr}(L) = \{a, b, \hat{1}\}$, với $a < \hat{1}$ và $b < \hat{1}$. Vậy $L$ có hạng $3$. Các mở rộng tuyến tính là $a \, b \, \hat{1}$ và $b \, a \, \hat{1}$, nên $L$ có $2$ xích tối đại: $\hat{0} < a < s < \hat{1}$ và $\hat{0} < b < s < \hat{1}$.
3. Các phần tử bất khả quy đối với hội là $a$, $b$ và $c$, vì $c$ chỉ phủ $a$, còn $\hat{1}$ phủ $b$ và $c$. Vậy $\operatorname{Irr}(N_5)$ là tập sắp thứ tự $2 + 1$ với $a < c$. Khi đó $\varphi(\hat{0}) = \varnothing$, $\varphi(a) = \{a\}$, $\varphi(b) = \{b\}$, $\varphi(c) = \{a, c\}$ và $\varphi(\hat{1}) = \{a, b, c\}$. Ánh xạ này là đơn ánh. Nó không phải là toàn ánh, vì tập dưới $\{a, b\}$ của $2 + 1$ bị bỏ sót.
:::

::: answer chk:brk-maps

1. Cho $P = \{p\}$. Khi đó $J(P)$ là xích $\varnothing \subset \{p\}$. Theo @thm:brk-maps, mỗi đồng cấu bảo toàn cận là $f^*$ với một ánh xạ $f : P \to Q$, tức là với một điểm $q = f(p)$ của $Q$. Khi đó $f^*(D) = \{p\}$ khi $q \in D$, và $f^*(D) = \varnothing$ khi $q \notin D$.
2. Các tập dưới của xích $1 < 2$ là $\varnothing$, $\{1\}$ và $\{1, 2\}$. Các nghịch ảnh của chúng là $f^*(\varnothing) = \varnothing$, $f^*(\{1\}) = \{1, 2\}$ và $f^*(\{1, 2\}) = \{1, 2, 3\}$.
3. Lấy xích $u < v$ và ánh xạ $f$ từ phản xích $\{1, 2, 3, 4\}$ với $f(1) = f(2) = u$ và $f(3) = f(4) = v$. Mọi ánh xạ từ một phản xích đều bảo toàn thứ tự. Các nghịch ảnh của $\varnothing$, $\{u\}$ và $\{u, v\}$ là ba tập đã cho.
:::

::: answer chk:brk-dimension

1. Ánh xạ $g(D) = (\lvert D \cap \{a, b\} \rvert, \lvert D \cap \{c\} \rvert)$ gửi $\varnothing$, $\{a\}$, $\{c\}$, $\{a, b\}$, $\{a, c\}$, $\{a, b, c\}$ lần lượt tới $(0, 0)$, $(1, 0)$, $(0, 1)$, $(2, 0)$, $(1, 1)$, $(2, 1)$. Đó là cả sáu điểm của tích của các xích $0 < 1 < 2$ và $0 < 1$, như ở @fig:brk-down-sets. Vì $w(2 + 1) = 2$, nên ta được $\dim J(2 + 1) = 2$.
2. Tập sắp thứ tự $\operatorname{Irr}(D_n)$ gồm bốn xích, mỗi xích ứng với một trong các số nguyên tố $2$, $3$, $5$, $7$, không có quan hệ nào giữa chúng. Độ rộng của nó là $4$, nên theo @eq:brk-dimension, $\dim D_n = 4$.
3. Với $w = 1$, tập $E_1$ là hợp của không tập nào, nên $E_1 = \varnothing \subseteq D_1$. Khi đó $D_1$ và $E_1$ so sánh được, và lập luận với bộ hiện thực không bắt đầu được. Chứng minh của $E_i \not\subseteq D_i$ cần một phần tử $a_k$ với $k \ne i$.
:::

::: answer chk:brk-zeta-polynomial

1. Cho $P$ là $x < y < z$. Một đa xích có $m - 1$ hạng tử được xác định bởi số hạng tử bằng $x$, bằng $y$ và bằng $z$. Đó là ba số $\ge 0$ có tổng $m - 1$, nên $Z(P, m) = \binom{m + 1}{2}$. Theo Phần 1, với $a_1 = 3$, $a_2 = 3$ và $a_3 = 1$, giá trị là $3 + 3 (m - 2) + \binom{m - 2}{2} = \frac{m (m + 1)}{2}$, cùng một đa thức.
2. Dàn $J(P)$ có năm phần tử $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$, $\{a, b, c\}$. Theo @prop:brk-zeta-order, $\Omega(P, 2) = Z(J(P), 2) = \lvert J(P) \rvert = 5$.
3. Phần 3 cần một phần tử nhỏ nhất và một phần tử lớn nhất. Trong $2 + 1$, các phần tử $a$ và $c$ đều tối tiểu, và $b$ và $c$ đều tối đại. Phần 1 đúng với mọi tập sắp thứ tự hữu hạn, và ở đây nó cho $Z(2 + 1, m) = m + 1$.
:::

::: answer chk:brk-three

1. Cặp $(C, 4)$ là cặp chặn. Người đề nghị $C$ có $3$ và thích $4$ hơn $3$. Người nhận $4$ có $D$ và thích $C$ hơn $D$.
2. Trong một xích có ba phần tử, các phản xích cực đại là ba tập có một phần tử. Thứ tự $\preceq$ so sánh chúng như so sánh các phần tử của xích, nên $\mathfrak{A}(P)$ là một xích có ba phần tử. Trong một phản xích có ba phần tử, phản xích cực đại duy nhất là chính $P$, nên $\mathfrak{A}(P)$ có một phần tử.
3. Một phân hoạch trong hộp $1 \times 3$ là một phần $\lambda_1 \in \{0, 1, 2, 3\}$. Vậy $L(1, 3)$ là một xích có bốn phần tử. Ở đây $Q = [1] \times [3]$ là một xích có ba phần tử, và bốn tập dưới của nó lập thành xích này.
:::

::: answer chk:brk-dedekind

1. Một xích có độ rộng $1$ và chiều cao $h$. Các cận là $2^1 = 2$ và $(h + 1)^1 = h + 1$. Xích có $h + 1$ tập dưới, nên cận trên là chính xác.
2. Các tập dưới là các cặp gồm một tập dưới của mỗi xích, nên $\lvert J(P) \rvert = 3 \cdot 3 = 9$. Độ rộng là $2$, và phân hoạch thành xích có hai xích, mỗi xích có $2$ phần tử. Các cận là $2^2 = 4$ và $3 \cdot 3 = 9$.
3. Hàm nhận giá trị $0$ trên $\varnothing$ và $\{1\}$, và giá trị $1$ trên $\{2\}$ và $\{1, 2\}$. Vậy $f(X) = 1$ khi và chỉ khi $2 \in X$.
:::

## Bài tập

::: solution exr:brk-chain-antichain
1. Cho $P$ là $x_1 < x_2 < \dots < x_n$. Nếu một tập dưới $D$ chứa $x_j$, thì nó chứa mọi $x_i$ với $i \le j$. Vậy $D = \{x_1, \dots, x_k\}$, trong đó $k$ là chỉ số lớn nhất trong $D$, hoặc $k = 0$ khi $D = \varnothing$. Ngược lại, mỗi tập trong $n + 1$ tập này là một tập dưới. Chúng lập thành một xích theo quan hệ bao hàm.
2. Một phản xích không có quan hệ $x < y$ nào. Vậy mọi tập con đều là tập dưới, và $J(P)$ là tập gồm mọi tập con, sắp theo quan hệ bao hàm. Đây là $B_n$.
3. Theo @thm:brk-birkhoff, $L \cong J(\operatorname{Irr}(L))$. Nếu $\operatorname{Irr}(L)$ là một xích, thì theo phần 1, $L$ là một xích. Ngược lại, nếu $L$ là một xích, thì tập con $\operatorname{Irr}(L)$ của nó là một xích. Nếu $\operatorname{Irr}(L)$ là một phản xích có $n$ phần tử, thì theo phần 2, $L \cong B_n$. Ngược lại, cho $L \cong B_n = J(A)$, trong đó $A$ là một phản xích có $n$ phần tử. Theo @prop:brk-principal, $\operatorname{Irr}(L)$ đẳng cấu với tập sắp thứ tự gồm các tập dưới chính của $A$. Đó là $n$ tập $\{x\}$, và chúng lập thành một phản xích.
:::

::: solution exr:brk-72
Ở đây $72 = 2^3 \cdot 3^2$. Các phần tử bất khả quy đối với hội là các lũy thừa nguyên tố $2$, $4$, $8$, $3$ và $9$ (@sec:dml-decompositions). Chúng lập thành hai xích $2 < 4 < 8$ và $3 < 9$, không có quan hệ nào giữa hai xích. Một tập dưới cắt mỗi xích theo một phần đầu, nên có $4 \cdot 3 = 12$ tập dưới. Số $72$ cũng có $(3 + 1)(2 + 1) = 12$ ước. Tập dưới $\varphi(12)$ là tập các lũy thừa nguyên tố chia hết $12 = 2^2 \cdot 3$, tức là $\{2, 4, 3\}$.
:::

::: solution exr:brk-dual
Một tập dưới $D$ của $P^*$ là một tập trên của $P$: nếu $y \in D$ và $y \le x$ trong $P$, thì $x \in D$. Khi đó phần bù $P \setminus D$ của nó là một tập dưới của $P$. Thật vậy, cho $y \in P \setminus D$ và $x \le y$ trong $P$. Nếu $x \in D$, thì $y \in D$, vô lý. Cùng lập luận đó chỉ ra rằng phần bù của một tập dưới của $P$ là một tập dưới của $P^*$. Vậy $D \mapsto P \setminus D$ là một song ánh từ $J(P^*)$ lên $J(P)$, và nó là ánh xạ ngược của chính nó. Nó đảo ngược quan hệ bao hàm: $D \subseteq E$ khi và chỉ khi $P \setminus E \subseteq P \setminus D$. Vậy nó là một phép đẳng cấu tập sắp thứ tự từ $J(P^*)$ lên $J(P)^*$. Một song ánh giữa hai dàn bảo toàn thứ tự theo cả hai chiều thì cũng biến hội thành hội và giao thành giao, nên nó là một phép đẳng cấu dàn.

Cho $L$ là một dàn phân phối hữu hạn và $Q = \operatorname{Irr}(L)$. Theo @thm:brk-birkhoff, $L \cong J(Q)$, nên $L^* \cong J(Q)^* \cong J(Q^*)$.
:::

::: solution exr:brk-sum
Mỗi quan hệ $x < y$ của $P + Q$ nằm hẳn trong $P$ hoặc nằm hẳn trong $Q$. Vậy một tập con $D$ của $P + Q$ là một tập dưới khi và chỉ khi $D \cap P$ là một tập dưới của $P$ và $D \cap Q$ là một tập dưới của $Q$. Do đó ánh xạ $D \mapsto (D \cap P, D \cap Q)$ được định nghĩa đúng, và $(A, B) \mapsto A \cup B$ là ánh xạ ngược của nó. Ngoài ra $D \subseteq E$ khi và chỉ khi $D \cap P \subseteq E \cap P$ và $D \cap Q \subseteq E \cap Q$. Vậy ánh xạ là một phép đẳng cấu tập sắp thứ tự, và do đó là một phép đẳng cấu dàn, lên tích với thứ tự theo từng tọa độ.

Cho $n = p_1^{k_1} \cdots p_r^{k_r}$ với các số nguyên tố $p_i$ khác nhau và $k_i \ge 1$. Tập sắp thứ tự $\operatorname{Irr}(D_n)$ là hợp rời của các xích $p_i < p_i^2 < \dots < p_i^{k_i}$, vì một lũy thừa của $p_i$ không bao giờ chia hết một lũy thừa của $p_j$ khi $j \ne i$. Theo @thm:brk-birkhoff, phần 1 của @exr:brk-chain-antichain và kết quả ở trên, $D_n$ đẳng cấu với tích của các xích có $k_1 + 1$, ..., $k_r + 1$ phần tử.
:::

::: solution exr:brk-new-top
Viết tích dưới dạng các cặp $(i, j)$ với $i \in \{0, 1\}$ và $j \in \{0, 1, 2\}$, và gọi $t$ là phần tử mới ở trên cùng. Trong tích, một phần tử phủ đúng một phần tử khi và chỉ khi nó có đúng một tọa độ khác không. Vậy các phần tử bất khả quy đối với hội của tích là $c = (1, 0)$, $a = (0, 1)$ và $b = (0, 2)$. Phần tử mới $t$ chỉ phủ $(1, 2)$, nên nó cũng bất khả quy đối với hội. Các phần tử còn lại phủ hai phần tử. Do đó $\operatorname{Irr}(L) = \{a, b, c, t\}$, với $a < b$, và với $t$ nằm trên $a$, $b$ và $c$.

Vậy $P$ là tập sắp thứ tự $2 + 1$ có thêm một phần tử lớn nhất mới $t$. Một tập dưới của $P$ chứa $t$ thì là toàn bộ $P$. Các tập dưới còn lại là sáu tập dưới của $2 + 1$ ở @ex:brk-two-one. Vậy $J(P)$ có $7$ phần tử. Chính xác hơn, $J(P)$ là $J(2 + 1)$ có thêm một phần tử mới ở trên cùng. Theo @ex:brk-two-one, $J(2 + 1)$ là tích của các xích có ba và hai phần tử, nên $J(P) \cong L$. Vì mọi dàn $J(P)$ đều là dàn phân phối (@sec:brk-down-sets), nên $L$ cũng vậy.
:::

::: solution exr:brk-zeta-boolean
Cách thứ nhất. Cho $A$ là một phản xích có $n$ phần tử. Khi đó $B_n = J(A)$, và một ánh xạ bảo toàn thứ tự $A \to [m]$ là một ánh xạ bất kỳ. Vậy $\Omega(A, m) = m^n$ với $m \ge 2$, và @prop:brk-zeta-order cho $Z(B_n, m) = m^n$.

Cách thứ hai. Cho $m \ge 2$, và cho $X_1 \subseteq \dots \subseteq X_{m-1}$ là một đa xích gồm các tập con của $\{1, \dots, n\}$. Cho đa xích này tương ứng với ánh xạ $f$ gửi $i$ tới chỉ số $j$ nhỏ nhất sao cho $i \in X_j$, và gửi $i$ tới $m$ nếu $i$ không nằm trong $X_j$ nào. Ánh xạ ngược gửi $f$ tới các tập $X_j = \{i : f(i) \le j\}$ với $1 \le j \le m - 1$. Các tập này tăng theo $j$. Vậy các đa xích tương ứng với $m^n$ ánh xạ.

Hai đa thức bằng nhau tại mọi số nguyên $m \ge 2$ thì bằng nhau, nên $Z(B_n, m) = m^n$. Với $n \ge 1$, @prop:brk-zeta-values cho $\mu(\varnothing, \{1, \dots, n\}) = Z(B_n, -1) = (-1)^n$. Với $n = 0$, dàn có một phần tử, và $\mu(\varnothing, \varnothing) = 1 = (-1)^0$.
:::

::: solution exr:brk-count
1. Cho $P$ có $k$ phần tử. Tập rỗng và $k$ tập dưới chính ${\downarrow} x$ là $k + 1$ tập dưới khác nhau, vì ${\downarrow} x \ne \varnothing$ và theo @prop:brk-principal, ${\downarrow} x$ xác định $x$. Vậy $\lvert J(P) \rvert \ge k + 1$. Nếu $\lvert J(P) \rvert = n$, thì $k \le n - 1$.

2. Ta đếm các tập dưới còn lại. Gọi một tập dưới khác rỗng là *không chính* khi nó không phải là ${\downarrow} x$ với bất kỳ $x$ nào. Khi đó $\lvert J(P) \rvert = k + 1 + N$, trong đó $N$ là số tập dưới không chính. Mỗi tập dưới $D$ là ${\downarrow} \operatorname{Max}(D)$, và $D$ không chính khi và chỉ khi $\operatorname{Max}(D)$ có ít nhất hai phần tử.

Với mỗi cặp $\{x, y\}$ gồm hai phần tử không so sánh được, ${\downarrow} x \cup {\downarrow} y$ là một tập dưới có các phần tử tối đại $x$ và $y$. Các cặp khác nhau cho các tập dưới khác nhau, vì cặp đó là tập các phần tử tối đại. Vậy $N$ không nhỏ hơn số cặp không so sánh được. Nếu có đúng một cặp không so sánh được $\{x, y\}$, thì $N = 1$: một tập dưới không chính có hai phần tử tối đại không so sánh được, nên đó là $x$ và $y$, và tập dưới đó là ${\downarrow} x \cup {\downarrow} y$. Nếu không có cặp không so sánh được nào, thì $P$ là một xích, và $N = 0$.

Cho $P$ có đúng một cặp không so sánh được $\{x, y\}$. Mỗi phần tử $z$ còn lại đều so sánh được với $x$ và với $y$. Nếu $z > x$, thì $z > y$, vì $z < y$ sẽ cho $x < y$. Tương tự, từ $z < x$ suy ra $z < y$. Vậy $P$ gồm một xích $C$ nằm dưới cả $x$ lẫn $y$, rồi $x$ và $y$, rồi một xích $C'$ nằm trên cả hai. Viết $C_{i,j}$ cho tập sắp thứ tự này khi $C$ có $i$ phần tử và $C'$ có $j$ phần tử. Nó có $i + j + 2$ phần tử và $i + j + 4$ tập dưới.

Bây giờ cho $\lvert J(P) \rvert = n \le 6$. Xích có $n - 1$ phần tử là một nghiệm. Các tập sắp thứ tự có đúng một cặp không so sánh được cho các $C_{i,j}$ với $i + j = n - 4$, tức là $n - 3$ tập sắp thứ tự khi $n \ge 4$. Một tập sắp thứ tự có ít nhất hai cặp không so sánh được thỏa mãn $\lvert J(P) \rvert \ge k + 3$, nên $k \le 3$. Một tập sắp thứ tự có nhiều nhất $3$ phần tử và có hai cặp không so sánh được là $2 + 1$, với $6$ tập dưới. Phản xích có $3$ phần tử có $8$ tập dưới. Danh sách là:

- $n = 1$: tập sắp thứ tự rỗng;
- $n = 2$: một điểm;
- $n = 3$: xích có $2$ phần tử;
- $n = 4$: xích có $3$ phần tử và phản xích có $2$ phần tử, tức là $C_{0,0}$;
- $n = 5$: xích có $4$ phần tử, $C_{1,0}$ và $C_{0,1}$;
- $n = 6$: xích có $5$ phần tử, $C_{2,0}$, $C_{1,1}$, $C_{0,2}$ và $2 + 1$.

Các số đếm là $1, 1, 1, 2, 3, 5$. Các phép thử của `examples/D13/downsets` còn tìm được $8$ với $n = 7$.

3. Dàn của xích có $5$ phần tử là một xích có $6$ phần tử. Dàn $J(2 + 1)$ là tích của các xích có ba và hai phần tử. Dàn $J(C_{i,j})$ bắt đầu bằng một xích có $i + 1$ phần tử. Phần tử trên cùng của xích này là phần tử nhỏ nhất của một hình vuông, và một xích gồm thêm $j$ phần tử nằm trên hình vuông. Với $(i, j) = (2, 0)$, $(1, 1)$ và $(0, 2)$, ta được ba dàn còn lại.
:::

::: solution exr:brk-meet-irreducible
1. Trước hết ta tìm các quan hệ phủ trong $J(P)$. Cho $D$ là một tập dưới và $x \notin D$. Tập $D \cup \{x\}$ là một tập dưới khi và chỉ khi mỗi $y < x$ đều thuộc $D$, tức là khi $x$ là một phần tử tối tiểu của $P \setminus D$. Theo @eq:brk-cover, mỗi tập dưới phủ $D$ có dạng $D \cup \{x\}$. Vậy các phần tử phủ $D$ tương ứng với các phần tử tối tiểu của $P \setminus D$.

Vậy $D$ bất khả quy đối với giao khi và chỉ khi $P \setminus D$ có đúng một phần tử tối tiểu $x$. Khi đó $P \setminus D = {\uparrow} x$. Thật vậy, $P \setminus D$ là một tập trên chứa $x$, nên ${\uparrow} x \subseteq P \setminus D$. Mỗi phần tử của tập hữu hạn $P \setminus D$ nằm trên một phần tử tối tiểu của $P \setminus D$, mà phần tử đó là $x$, nên $P \setminus D \subseteq {\uparrow} x$. Ngược lại, với mỗi $x$, tập ${\uparrow} x$ là một tập trên, nên $D = P \setminus {\uparrow} x$ là một tập dưới, và $P \setminus D = {\uparrow} x$ có duy nhất một phần tử tối tiểu là $x$.

2. Phần tử $x$ là phần tử nhỏ nhất của $P \setminus D$, nên ánh xạ là đơn ánh, và phần 1 chỉ ra rằng nó là toàn ánh. Ngoài ra $x \le y$ khi và chỉ khi ${\uparrow} y \subseteq {\uparrow} x$, tức là khi và chỉ khi $P \setminus {\uparrow} x \subseteq P \setminus {\uparrow} y$.
3. Cho $L$ là một dàn phân phối hữu hạn và $P = \operatorname{Irr}(L)$. Theo @thm:brk-birkhoff, $L \cong J(P)$. Theo @prop:brk-principal, các phần tử bất khả quy đối với hội của $J(P)$ lập thành một tập sắp thứ tự đẳng cấu với $P$. Theo phần 2, các phần tử bất khả quy đối với giao cũng vậy. Cả hai tập sắp thứ tự đều có $\lvert P \rvert$ phần tử.
:::

::: solution exr:brk-zeta-chains
1. Theo phần (a) của @exr:lnx-strict-chains, các ánh xạ từ $P$ lên $[k]$ tương ứng một đối một với các xích $\varnothing = D_0 \subsetneq D_1 \subsetneq \dots \subsetneq D_k = P$ gồm các tập dưới. Đây là các xích có độ dài $k$ từ $\hat{0}$ tới $\hat{1}$ trong $J(P)$. Vậy $b_k = c_k$.
2. Theo @prop:brk-zeta-order và Phần 2 của @prop:brk-zeta-values, với mỗi số nguyên $m \ge 2$,
$$ \Omega(P, m) = Z(J(P), m) = \sum_{k \ge 0} b_k \binom{m}{k} = \sum_{k = 1}^{n} c_k \binom{m}{k} , $$
vì $b_0 = 0$ khi $P \ne \varnothing$, và không có xích nào của $J(P)$ dài hơn $n$. Với $m = 0$, cả hai vế đều bằng $0$, vì $P \ne \varnothing$. Với $m = 1$, cả hai vế đều bằng $1$, vì $c_1 = 1$. Ngoài ra $c_n = b_n = e(P)$ theo @prop:brk-maximal-chains. Ta được @thm:lnx-order-polynomial.

3. Dàn $J(Z)$ được liệt kê ở @ex:brk-zigzag. Có một xích có độ dài $1$. Một xích có độ dài $2$ đi qua một trong sáu phần tử khác $\varnothing$ và $Z$, nên $b_2 = 6$. Một xích có độ dài $4$ là một xích tối đại, nên $b_4 = e(Z) = 5$. Để tính $b_3$, ta đếm các cặp $D \subsetneq E$ gồm hai trong sáu tập dưới này. Tập $\{c\}$ nằm trong bốn tập lớn hơn, $\{a\}$ nằm trong ba tập, $\{a, c\}$ nằm trong hai tập và $\{c, d\}$ nằm trong một tập. Vậy $b_3 = 10$. Để kiểm tra, phần 2 cho $\Omega(Z, 3) = 3 + 18 + 10 = 31$. Khi đó
$$ \Omega(Z, m) = m + 6 \binom{m}{2} + 10 \binom{m}{3} + 5 \binom{m}{4} . $$
Các giá trị với $m = 0, \dots, 6$ là $0, 1, 8, 31, 85, 190, 371$. Giá trị $\Omega(Z, 2) = 8$ là số tập dưới, và đếm trực tiếp các ánh xạ $Z \to [3]$ cũng cho $31$. Tại $m = -1$, ta có $\binom{-1}{k} = (-1)^k$, nên $\Omega(Z, -1) = -1 + 6 - 10 + 5 = 0$. Theo Phần 3 của @prop:brk-zeta-values, đây là $\mu(\varnothing, Z)$. Tại $m = -2$, ta có $\binom{-2}{k} = (-1)^k (k + 1)$, nên $\Omega(Z, -2) = -2 + 18 - 40 + 25 = 1$. Một ánh xạ $f \colon Z \to [2]$ với $f(a) < f(b)$, $f(c) < f(b)$ và $f(c) < f(d)$ phải có $f(a) = f(c) = 1$ và $f(b) = f(d) = 2$, nên có đúng một ánh xạ như vậy. Chương 6 giải thích sự trùng khớp này.
:::

::: solution exr:brk-dedekind-compute
1. Chương trình cho $2, 3, 6, 20, 168, 7581$ với $n = 0, \dots, 5$.
2. Một phản xích có một phần tử của $B_3$ là một tập bất kỳ trong $8$ tập con. Tập $\varnothing$ và tập $\{1, 2, 3\}$ so sánh được với mọi tập khác, nên một phản xích lớn hơn chỉ dùng sáu tập có một hoặc hai phần tử. Phản xích có hai phần tử: hai tập có một phần tử ($3$ cách), hai tập có hai phần tử ($3$ cách), hoặc $\{i\}$ cùng với tập có hai phần tử không chứa $i$ ($3$ cách). Phản xích có ba phần tử: ba tập có một phần tử, hoặc ba tập có hai phần tử. Không có phản xích hỗn hợp nào có ba phần tử, vì $\{i\}$ chỉ không so sánh được với một tập có hai phần tử, và $\{i, j\}$ chỉ không so sánh được với một tập có một phần tử. Theo @cor:dlw-sperner, không có phản xích nào có bốn phần tử. Tính cả phản xích rỗng, số đếm là $1 + 8 + 9 + 2 = 20$.
3. Hàm duyệt qua các phần tử theo thứ tự của một mở rộng tuyến tính. Với mỗi phần tử, nó quyết định phần tử đó có vào tập dưới hay không, và nó chỉ thêm một phần tử khi mọi phần tử nhỏ hơn đã có trong tập. Mỗi lá của phép duyệt là một tập dưới, và mỗi bước duyệt là một phần của một đường đi có độ dài $2^n$ tới một lá. Vậy thời gian nhiều nhất là cỡ $2^n \, D(n)$. Với $n = 5$, con số này khoảng $2.4 \cdot 10^5$ bước, và cả phép thử chạy chưa tới $0.01$ giây trên máy thử của chúng tôi. Với $n = 9$, phép duyệt phải thăm ít nhất $D(9) \approx 2.9 \cdot 10^{41}$ lá. Với $10^9$ lá mỗi giây, việc này mất khoảng $10^{25}$ năm. Chương trình cũng lưu một tập dưới trong $64$ bit, nên nó chỉ xử lý được $n \le 6$.
:::

::: solution exr:brk-plane
1. Trong một xích, luật phân phối đúng: hãy xét các trường hợp của thứ tự giữa $x$, $y$ và $z$. Trong $\mathbb{Z}^2$, hội và giao tác động theo từng tọa độ, nên $\mathbb{Z}^2$ là dàn phân phối, và mỗi dàn con của nó cũng vậy. Thứ tự của $L$ là thứ tự của $\mathbb{Z}^2$, vì $x \le y$ khi và chỉ khi $x \vee y = y$. Vậy $L$ là một tập sắp thứ tự con của tích hai xích hữu hạn, đó là tập các tọa độ thứ nhất và tập các tọa độ thứ hai của các điểm thuộc $L$. Theo @prop:odm-embedding, $\dim L \le 2$. Nếu $\lvert L \rvert \ge 2$, thì @eq:brk-dimension cho $w(\operatorname{Irr}(L)) = \dim L \le 2$. Nếu $\lvert L \rvert = 1$, thì $\operatorname{Irr}(L) = \varnothing$ và độ rộng của nó là $0$.
2. Tập sắp thứ tự $\operatorname{Irr}(B_3)$ là một phản xích có $3$ phần tử, nên độ rộng của nó là $3$. Theo phần 1, $B_3$ không đẳng cấu với một dàn con nào của $\mathbb{Z}^2$. Ngoài ra $\dim B_3 = 3$ theo @cor:odm-cube.
3. Cho $P = \operatorname{Irr}(L)$. Nếu $P = \varnothing$, thì $L$ có một phần tử và đẳng cấu với $\{(0, 0)\}$. Trong trường hợp còn lại, theo @thm:dlw-dilworth, $P$ là hợp của hai xích rời nhau $C_1$ và $C_2$, trong đó $C_2$ có thể rỗng. Đặt $g(D) = (\lvert D \cap C_1 \rvert, \lvert D \cap C_2 \rvert)$, như trong chứng minh của @thm:brk-dimension. Chứng minh đó chỉ ra rằng $g$ là một phép nhúng thứ tự từ $J(P)$ vào $\mathbb{Z}^2$. Ánh xạ $g$ cũng bảo toàn hội và giao. Tập $D \cap C_i$ là tập gồm $\lvert D \cap C_i \rvert$ phần tử nhỏ nhất của $C_i$. Vậy $(D \cup E) \cap C_i$ là tập lớn hơn và $(D \cap E) \cap C_i$ là tập nhỏ hơn trong hai tập $D \cap C_i$ và $E \cap C_i$. Do đó ảnh của $g$ là một dàn con của $\mathbb{Z}^2$, và $L \cong J(P)$ đẳng cấu với dàn con đó.
:::

::: solution exr:brk-interval
1. Cho $F \in [D, E]$. Khi đó $F \setminus D$ là một tập con của $E \setminus D$. Nó là một tập dưới trong $E \setminus D$: nếu $y \in F \setminus D$ và $x \in E \setminus D$ với $x < y$, thì $x \in F$, nên $x \in F \setminus D$. Ngược lại, cho $G$ là một tập dưới của $E \setminus D$, và cho $y \in D \cup G$ và $x < y$. Nếu $y \in D$, thì $x \in D$. Nếu $y \in G \subseteq E$, thì $x \in E$, và hoặc $x \in D$, hoặc $x \in E \setminus D$ và khi đó $x \in G$. Vậy $D \cup G$ là một tập dưới thuộc $[D, E]$. Hai ánh xạ là ngược của nhau, và cả hai đều bảo toàn bao hàm. Vậy ánh xạ thứ nhất là một phép đẳng cấu.
2. Cho $x \le y$ trong $L$, và dùng phép đẳng cấu $\varphi$ của @thm:brk-birkhoff. Nó biến $[x, y]$ thành $[\varphi(x), \varphi(y)]$, và theo phần 1, đoạn này đẳng cấu với $J(Q)$ với $Q = \varphi(y) \setminus \varphi(x)$. Vậy $[x, y]$ là một dàn phân phối. Theo @eq:brk-cover, một xích tối đại của $J(Q)$ thêm một phần tử ở mỗi bước, nên độ dài của nó là $\lvert Q \rvert$. Đây là số phần tử bất khả quy đối với hội mà $\le y$ và không $\le x$.
3. Theo phần 1, $[D, E] \cong J(E \setminus D)$. Theo phần 3 của @exr:brk-chain-antichain và @prop:brk-principal, $J(Q)$ đẳng cấu với một dàn Boole khi và chỉ khi $Q$ là một phản xích.
4. Một cạnh của biểu đồ Hasse là một cặp $D \lessdot E$. Theo lời giải phần 1 của @exr:brk-meet-irreducible, các phần tử phủ $D$ là các tập $D \cup \{x\}$ với $x \in \operatorname{Min}(P \setminus D)$. Vậy $D$ là đầu dưới của $\lvert \operatorname{Min}(P \setminus D) \rvert$ cạnh. Với $P = 2 + 1$, sáu tập dưới $\varnothing$, $\{a\}$, $\{c\}$, $\{a, b\}$, $\{a, c\}$, $\{a, b, c\}$ cho $2 + 2 + 1 + 1 + 1 + 0 = 7$ cạnh. Tích của một xích có ba phần tử và một xích có hai phần tử ở @fig:brk-down-sets có $2 \cdot 2 + 3 \cdot 1 = 7$ cạnh.
:::

::: solution exr:brk-lean
Các tập dưới của $0 < 1$ là $\varnothing$, $\{0\}$ và $\{0, 1\}$. Tập $\{1\}$ không phải là tập dưới, vì nó chứa $1$ mà không chứa $0$. Kiểu `Finset (Fin 2)` có $4$ phần tử, và điều kiện là quyết định được, nên `decide` kiểm tra lần lượt từng tập trong bốn tập.

```lean
import Mathlib

example : (Finset.univ.filter (fun s : Finset (Fin 2) =>
    ∀ x y : Fin 2, x ≤ y → y ∈ s → x ∈ s)).card = 3 := by
  decide
```
:::

::: solution exr:brk-preorders
1. Mỗi tập chứa $i$ thì chứa $i$, nên $i \preccurlyeq i$. Cho $i \preccurlyeq j$ và $j \preccurlyeq k$. Một tập chứa $k$ thì chứa $j$, nên nó chứa $i$. Vậy $i \preccurlyeq k$.
2. Cho $S \in \mathcal{F}$, $j \in S$ và $i \preccurlyeq j$. Khi đó $i \in S$ theo định nghĩa của $\preccurlyeq$. Ngược lại, cho $S$ có tính chất này. Với mỗi $j$, gọi $F_j$ là giao của các tập thuộc $\mathcal{F}$ chứa $j$. Có ít nhất một tập như vậy, đó là $\{1, \dots, n\}$, và $\mathcal{F}$ đóng với phép giao, nên $F_j \in \mathcal{F}$. Theo định nghĩa, $F_j = \{i : i \preccurlyeq j\}$. Khi đó
$$ S = \bigcup_{j \in S} F_j . $$
Theo tính chất của $S$, mỗi $F_j$ với $j \in S$ nằm trong $S$, và $j \in F_j$. Vậy $S$ là một hợp của các tập thuộc $\mathcal{F}$, và $S \in \mathcal{F}$. Với $S = \varnothing$, hợp là rỗng, và $\varnothing \in \mathcal{F}$.

3. Với một tiền thứ tự $\preccurlyeq$, gọi $\mathcal{F}(\preccurlyeq)$ là họ các tập có tính chất của phần 2. Họ này chứa $\varnothing$ và $\{1, \dots, n\}$, và đóng với phép hợp và phép giao. Phần 2 nói rằng họ của tiền thứ tự của $\mathcal{F}$ lại là $\mathcal{F}$. Ngược lại, bắt đầu với một tiền thứ tự $\preccurlyeq$ và gọi $\preccurlyeq'$ là tiền thứ tự của $\mathcal{F}(\preccurlyeq)$. Nếu $i \preccurlyeq j$, thì mỗi tập của $\mathcal{F}(\preccurlyeq)$ chứa $j$ đều chứa $i$, nên $i \preccurlyeq' j$. Nếu $i \preccurlyeq' j$, hãy xét tập $\{k : k \preccurlyeq j\}$. Theo tính bắc cầu, tập này có tính chất của phần 2, và nó chứa $j$. Vậy nó chứa $i$, và $i \preccurlyeq j$. Hai ánh xạ là ngược của nhau.

Với $n = 0$, có một tiền thứ tự và một họ, đó là $\{\varnothing\}$. Với $n = 1$, mỗi loại có một đối tượng, với họ $\{\varnothing, \{1\}\}$. Với $n = 2$, bốn tiền thứ tự là: không có quan hệ nào ngoài $i \preccurlyeq i$; thêm $1 \preccurlyeq 2$; thêm $2 \preccurlyeq 1$; thêm cả hai. Các họ của chúng là $B_2$, $\{\varnothing, \{1\}, \{1, 2\}\}$, $\{\varnothing, \{2\}, \{1, 2\}\}$ và $\{\varnothing, \{1, 2\}\}$.

4. Cho $\mathcal{F}$ là một dàn tập hợp như trong bài tập. Gọi $i$ và $j$ là tương đương khi $i \preccurlyeq j$ và $j \preccurlyeq i$, tức là khi mỗi tập của họ chứa cả hai phần tử hoặc không chứa phần tử nào trong hai phần tử đó. Vậy một lớp là một tập các phần tử mà không tập nào của $\mathcal{F}$ tách chúng ra. Các lớp, với thứ tự cảm sinh bởi $\preccurlyeq$, lập thành một tập sắp thứ tự $P$. Theo phần 2, mỗi tập của $\mathcal{F}$ là một hợp của các lớp, và các lớp nằm trong nó lập thành một tập dưới của $P$. Vậy $\mathcal{F} \cong J(P)$. Khi $\mathcal{F}$ tách được hai điểm bất kỳ, các lớp chỉ có một phần tử, và $\mathcal{F}$ đúng là họ các tập dưới của một thứ tự bộ phận trên $\{1, \dots, n\}$. Theo Phần 1 của @cor:brk-length, mỗi dàn phân phối hữu hạn đẳng cấu với một họ như vậy. Chứng minh của hệ quả đó dùng @thm:brk-birkhoff. Vậy phần 2 là một cách nhìn thứ hai về định lý, không phải là một chứng minh thứ hai. Các tập $F_j$ là các tập bất khả quy đối với hội của $\mathcal{F}$, như trong @prop:brk-principal.
:::

::: solution exr:brk-box
Nhắc lại rằng $\lambda \mapsto \{(i, j) : 1 \le j \le \lambda_i\}$ là một phép đẳng cấu từ $L(a, b)$ lên $J([a] \times [b])$.

1. Đặt $\lambda^c = (b - \lambda_a, \dots, b - \lambda_1)$. Các phần của nó giảm dần và nằm giữa $0$ và $b$, nên $\lambda^c \in L(a, b)$. Ngoài ra $(\lambda^c)^c = \lambda$, và $\lambda \le \mu$ khi và chỉ khi $\mu^c \le \lambda^c$. Vậy $\lambda \mapsto \lambda^c$ là một song ánh đảo ngược thứ tự, tức là một phép đẳng cấu lên đối ngẫu. Trên các biểu đồ, biểu đồ của $\lambda^c$ là phần bù của biểu đồ của $\lambda$ trong hộp, sau khi quay nửa vòng: ô $(i, j)$ đi tới $(a + 1 - i, b + 1 - j)$.
2. Ánh xạ $(i, j) \mapsto (j, i)$ là một phép đẳng cấu từ $[a] \times [b]$ lên $[b] \times [a]$. Nó biến tập dưới thành tập dưới và bảo toàn bao hàm. Vậy $J([a] \times [b]) \cong J([b] \times [a])$, và $L(a, b) \cong L(b, a)$. Ánh xạ này biến biểu đồ của $\lambda$ thành biểu đồ của phân hoạch liên hợp của nó.
3. Theo @exr:brk-meet-irreducible, các phần tử bất khả quy đối với giao là các tập $Q \setminus {\uparrow} (i, j)$ với $(i, j) \in Q = [a] \times [b]$. Ở đây ${\uparrow} (i, j)$ là tập các ô $(i', j')$ với $i' \ge i$ và $j' \ge j$. Phần bù gồm các hàng đầy $1, \dots, i - 1$ và các hàng $i, \dots, a$ có độ dài $j - 1$. Vậy các phần tử bất khả quy đối với giao là $ab$ phân hoạch $(b, \dots, b, j - 1, \dots, j - 1)$ có $i - 1$ phần bằng $b$. Với $L(2, 3)$, đó là $(0, 0)$, $(1, 1)$, $(2, 2)$, $(3, 0)$, $(3, 1)$ và $(3, 2)$. Chúng là ảnh của sáu hình chữ nhật qua ánh xạ của phần 1.
4. Theo @prop:brk-maximal-chains, $L(2, b)$ có $e([2] \times [b])$ xích tối đại. Viết $a_i = (1, i)$ và $b_j = (2, j)$. Khi đó $a_1 < \dots < a_b$, $b_1 < \dots < b_b$, và $a_i < b_j$ khi và chỉ khi $i \le j$. Đây là tập sắp thứ tự $P_b$ của @prop:lnx-catalan, nên $e([2] \times [b]) = C_b$. Với $b = 3$, ta được $5$ xích tối đại của @ex:brk-box.
:::

::: solution exr:brk-antichains
1. Quan hệ này không có xích $u < v < w$ nào, vì các phần tử $v^+$ không nằm dưới phần tử nào và các phần tử $u^-$ không nằm trên phần tử nào. Vậy nó có tính bắc cầu. Nó cũng không phản xạ, tức là không phần tử nào nhỏ hơn chính nó, nên $Q$ là một tập sắp thứ tự. Tập gồm $n$ phần tử $x^-$ là một phản xích, nên $w(Q) \ge n$. Hợp của $n$ xích $\{x^-, x^+\}$ là $Q$, và một phản xích có nhiều nhất một phần tử chung với mỗi xích, nên $w(Q) \le n$.
2. Một phản xích có $n$ phần tử có nhiều nhất một phần tử chung với mỗi xích trong $n$ xích rời nhau $\{x^-, x^+\}$, nên có đúng một phần tử chung với mỗi xích. Hai phần tử $u^-$, $v^-$ luôn không so sánh được, và hai phần tử $u^+$, $v^+$ cũng vậy. Vậy $A_S$ không phải là phản xích khi và chỉ khi $u^- < v^+$ với $u \notin S$ và $v \in S$ nào đó, tức là khi có $u < v$ với $v \in S$ và $u \notin S$. Vậy $A_S$ là một phản xích khi và chỉ khi $S$ là một tập dưới.
3. Cho $S \subseteq T$. Với $x \in S$, ta có $x^+ \in A_T$. Với $x \notin S$, hoặc $x \notin T$ và $x^- \in A_T$, hoặc $x \in T$ và $x^- < x^+ \in A_T$. Vậy $A_S \preceq A_T$. Ngược lại, cho $A_S \preceq A_T$ và $x \in S$. Có một phần tử của $A_T$ lớn hơn hoặc bằng $x^+$. Vì $x^+$ là tối đại trong $Q$, phần tử đó là $x^+$, nên $x \in T$. Cùng với phần 2, $S \mapsto A_S$ là một song ánh từ $J(P)$ lên $\mathfrak{A}(Q)$ bảo toàn và phản ánh thứ tự. Vậy $\mathfrak{A}(Q) \cong J(P)$.
4. Cho $L$ là một dàn phân phối hữu hạn. Theo @thm:brk-birkhoff, $L \cong J(\operatorname{Irr}(L))$, và phần 3 với $P = \operatorname{Irr}(L)$ cho $L \cong \mathfrak{A}(Q)$. Nếu $L$ có một phần tử, thì $P = \varnothing$ và $Q = \varnothing$. Phản xích duy nhất của nó là $\varnothing$, nên $\mathfrak{A}(\varnothing)$ có một phần tử.
:::

::: solution exr:brk-blair
1. Trong $M_P$, mỗi người đề nghị được ghép với người nhận đứng đầu danh sách của mình. Một cặp chặn cần một người đề nghị thích một người nhận khác hơn bạn ghép của mình, nên $M_P$ là ổn định. Trong $M_R$, mỗi người nhận được ghép với người đề nghị đứng đầu danh sách của mình, nên $M_R$ là ổn định theo cùng cách đó. Mỗi người đề nghị thích $M_P(p)$ ít nhất bằng bất kỳ người nhận nào, nên $M \le M_P$ với mỗi cặp ghép $M$. Theo nhận xét sau @prop:brk-stable, thứ tự của những người nhận là ngược của thứ tự của những người đề nghị. Mỗi người nhận thích $M_R(r)$ ít nhất bằng $M(r)$, nên $M_R \le M$ với mỗi cặp ghép ổn định $M$.
2. Theo phần 1, $M_R \le M \le M_P$. Vậy $b_x$ thích $M(b_x)$ ít nhất bằng $M_R(b_x) = c_x$, và $M(b_x) \in \{d_x, c_x\}$. Người nhận $d_x$ thích $M(d_x)$ ít nhất bằng $M_P(d_x) = b_x$, nên $M(d_x) \in \{a_x, b_x\}$. Người đề nghị $a_x$ thích $M(a_x)$ ít nhất bằng $M_R(a_x) = d_x$. Vậy $M(a_x)$ là $c_x$, một $c_y$ nào đó với $y < x$, hoặc $d_x$.
3. Giả sử $M(a_x) = c_y$ với $y < x$. Người nhận $c_y$ đã được ghép với $a_x$, nên theo phần 2, $b_y$ được ghép với $d_y$. Khi đó $a_y$ không được ghép với $c_y$ và cũng không được ghép với $d_y$, nên theo phần 2, $M(a_y) = c_{y'}$ với một $y' < y$ nào đó. Lặp lại lập luận này, ta được một dãy giảm vô hạn $x > y > y' > \dots$ trong tập sắp thứ tự hữu hạn $P$, điều này không thể xảy ra. Vậy $M(a_x) \in \{c_x, d_x\}$ với mỗi $x$. Theo phần 2, nếu $M(a_x) = c_x$ thì $M(b_x) = d_x$, và nếu $M(a_x) = d_x$ thì $M(b_x) = c_x$.
4. Cho $M$ có dạng như ở phần 3, với tập $S$ gồm các phần tử ở trạng thái $1$. Một người đề nghị ở trạng thái $0$ được ghép với người nhận đứng đầu danh sách của mình, nên không thuộc cặp chặn nào. Với $x \in S$, $d_x$ là người nhận duy nhất mà $b_x$ thích hơn $c_x$, nhưng $d_x$ đã có $a_x$, lựa chọn đầu tiên của $d_x$. Ngoài ra $a_x$ thích $c_x$ và các $c_y$ với $y < x$ hơn $d_x$. Người nhận $c_x$ đã có $b_x$, lựa chọn đầu tiên của $c_x$. Người nhận $c_y$ với $y < x$ có $b_y$, lựa chọn đầu tiên của $c_y$, nếu $y \in S$. Nếu $y \notin S$, thì $c_y$ có $a_y$, và $c_y$ thích $a_x$ hơn $a_y$, vì $x > y$. Vậy các cặp chặn đúng là các cặp $(a_x, c_y)$ với $y < x$, $x \in S$ và $y \notin S$. Do đó $M$ ổn định khi và chỉ khi từ $x \in S$ và $y < x$ suy ra $y \in S$, tức là khi $S$ là một tập dưới.
5. Với mỗi $x$, cả $a_x$ lẫn $b_x$ đều thích bạn ghép của mình ở trạng thái $0$ hơn bạn ghép ở trạng thái $1$. Vậy $M \le M'$ khi và chỉ khi mỗi $x$ ở trạng thái $0$ trong $M$ cũng ở trạng thái $0$ trong $M'$, tức là khi $S' \subseteq S$. Theo phần 3 và phần 4, ánh xạ $M \mapsto S$ là một song ánh từ tập các cặp ghép ổn định lên $J(P)$. Nó đảo ngược thứ tự, nên các cặp ghép ổn định lập thành một dàn đẳng cấu với $J(P)^*$.
6. Cho $\lvert L \rvert \ge 2$, để $\operatorname{Irr}(L)$ khác rỗng. Lấy $P = \operatorname{Irr}(L)^*$. Theo phần 5 và @exr:brk-dual, các cặp ghép ổn định lập thành một dàn đẳng cấu với $J(P)^* \cong J(P^*) = J(\operatorname{Irr}(L))$, và theo @thm:brk-birkhoff, dàn này đẳng cấu với $L$. Bài toán có $2 \lvert \operatorname{Irr}(L) \rvert$ người đề nghị. Với $\lvert L \rvert = 1$, lấy một người đề nghị và một người nhận: cặp ghép duy nhất là ổn định.
:::
