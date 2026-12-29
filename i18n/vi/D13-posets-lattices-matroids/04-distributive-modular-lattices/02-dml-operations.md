---
title: "Thứ tự và phép toán"
source: content/D13-posets-lattices-matroids/04-distributive-modular-lattices/02-dml-operations.md
source_hash: "b7dbb14a"
translator: agent
reviewed_by: ""
---

Chương 9 của D2 định nghĩa một dàn là một tập sắp thứ tự trong đó hai phần tử bất kỳ $x$ và $y$ có một hội $x \vee y$ và một giao $x \wedge y$ (@def:mob-lattice). Vậy $\vee$ và $\wedge$ là hai phép toán trên tập $L$. Trong chương này, một dàn có ít nhất một phần tử. Mục này liệt kê các luật của hai phép toán đó và chỉ ra rằng các luật cho lại thứ tự. Sau đó mục này dựng các dàn mới từ các dàn cũ.

## Các luật của hội và giao

::: proposition prop:dml-laws (Các luật của một dàn) {lean="none: Mathlib has the class `Lattice`; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $L$ là một dàn. Với mọi $x, y, z \in L$:

1. $x \vee x = x$ và $x \wedge x = x$;
2. $x \vee y = y \vee x$ và $x \wedge y = y \wedge x$;
3. $(x \vee y) \vee z = x \vee (y \vee z)$ và $(x \wedge y) \wedge z = x \wedge (y \wedge z)$;
4. $x \vee (x \wedge y) = x$ và $x \wedge (x \vee y) = x$.

Hơn nữa, $x \le y$ khi và chỉ khi $x \vee y = y$, và khi và chỉ khi $x \wedge y = x$.

Ngược lại, cho $L$ là một tập với hai phép toán $\vee$ và $\wedge$ tuân theo các luật 1 đến 4. Định nghĩa $x \le y$ khi $x \vee y = y$. Khi đó $\le$ là một thứ tự bộ phận, $L$ là một dàn đối với thứ tự này, và hội và giao của thứ tự này chính là các phép toán đã cho.
:::

::: proof
Trước hết cho $L$ là một dàn. Cận trên nhỏ nhất của $x$ và $x$ là $x$, và định nghĩa của $x \vee y$ không phụ thuộc vào thứ tự của $x$ và $y$. Điều này cho các luật 1 và 2. Với luật 3, một phần tử $u$ nằm trên $(x \vee y) \vee z$ khi và chỉ khi $u \ge x \vee y$ và $u \ge z$, tức là khi và chỉ khi $u$ nằm trên $x$, $y$ và $z$. Điều tương tự đúng với $x \vee (y \vee z)$. Vậy cả hai đều là cận trên nhỏ nhất của $\{x, y, z\}$. Luật 4 đúng vì $x \wedge y \le x$, nên cận trên nhỏ nhất của $x$ và $x \wedge y$ là $x$. Các luật cho $\wedge$ được suy ra theo cùng cách. Cuối cùng, $x \le y$ có nghĩa là $y$ là cận trên nhỏ nhất của $x$ và $y$, tức là $x \vee y = y$. Theo cùng cách, $x \le y$ có nghĩa là $x \wedge y = x$.

Bây giờ cho $L$ là một tập với hai phép toán tuân theo các luật. Trước hết, $x \vee y = y$ khi và chỉ khi $x \wedge y = x$. Nếu $x \vee y = y$, thì $x \wedge y = x \wedge (x \vee y) = x$ theo luật 4. Nếu $x \wedge y = x$, thì $x \vee y = (x \wedge y) \vee y = y \vee (y \wedge x) = y$ theo các luật 2 và 4.

Quan hệ $\le$ có tính phản xạ theo luật 1. Nó có tính phản đối xứng: $x \vee y = y$ và $y \vee x = x$ cho $x = y$ theo luật 2. Nó có tính bắc cầu: nếu $x \vee y = y$ và $y \vee z = z$, thì $x \vee z = x \vee (y \vee z) = (x \vee y) \vee z = y \vee z = z$ theo luật 3.

Phần tử $x \vee y$ là một cận trên của $x$, vì $x \vee (x \vee y) = (x \vee x) \vee y = x \vee y$. Theo luật 2, nó cũng là một cận trên của $y$. Cho $u$ là một cận trên bất kỳ của $x$ và $y$. Khi đó $(x \vee y) \vee u = x \vee (y \vee u) = x \vee u = u$, nên $x \vee y \le u$. Vậy $x \vee y$ là cận trên nhỏ nhất. Với giao, ta dùng dạng thứ hai của thứ tự: $x \le y$ khi và chỉ khi $x \wedge y = x$. Khi đó cùng các bước ấy, với $\wedge$ thay cho $\vee$, chỉ ra rằng $x \wedge y$ là cận dưới lớn nhất.
:::

Hai cách dựng này ngược nhau. Từ một dàn ta được các phép toán có các luật trên, và theo phần “hơn nữa”, thứ tự của các phép toán này là thứ tự cũ. Từ các phép toán có các luật trên ta được một thứ tự, và hội và giao của thứ tự đó là các phép toán cũ. Vậy bạn có thể xem một dàn như một thứ tự hoặc như một đại số, và dùng cách nào dễ hơn.

Các luật đi theo từng cặp: mỗi luật cho $\vee$ có một luật song sinh cho $\wedge$. Điều này cho *nguyên lý đối ngẫu*. *Đối ngẫu* $L^*$ của một dàn $L$ là cùng tập đó với thứ tự đảo ngược: $x \le y$ trong $L^*$ khi $y \le x$ trong $L$. Nó lại là một dàn, với hội của $L$ là giao của nó và giao của $L$ là hội của nó. Vậy khi một phát biểu đúng trong mọi dàn, thì phát biểu nhận được bằng cách đổi chỗ $\le$ với $\ge$ và đổi chỗ $\vee$ với $\wedge$ cũng đúng trong mọi dàn.

## Một nửa số phép toán là đủ

Để chứng minh rằng một tập sắp thứ tự hữu hạn là một dàn, bạn chỉ cần kiểm tra một trong hai phép toán.

::: proposition prop:dml-half (Giao cho hội) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn có một phần tử lớn nhất $\hat{1}$, trong đó hai phần tử bất kỳ có một giao. Khi đó $P$ là một dàn. Đối ngẫu lại, một tập sắp thứ tự hữu hạn có một phần tử nhỏ nhất $\hat{0}$, trong đó hai phần tử bất kỳ có một hội, là một dàn.
:::

::: proof
Cho $x, y \in P$, và gọi $U$ là tập các cận trên của $x$ và $y$. Tập $U$ chứa $\hat{1}$, nên nó khác rỗng. Nó hữu hạn, vì $P$ hữu hạn. Viết $U = \{u_1, \dots, u_k\}$ và đặt $m = u_1 \wedge u_2 \wedge \dots \wedge u_k$, tính bằng các phép giao của hai phần tử. Bằng quy nạp theo $k$, phần tử $m$ là cận dưới lớn nhất của $U$: nó nằm dưới mỗi $u_i$, và mỗi cận dưới chung của các $u_i$ nằm dưới $m$. Bây giờ $x$ là một cận dưới của $U$, nên $x \le m$, và theo cùng cách $y \le m$. Vậy $m \in U$. Vì $m \le u$ với mỗi $u \in U$, phần tử $m$ là cận trên nhỏ nhất của $x$ và $y$. Phát biểu thứ hai là đối ngẫu của phát biểu thứ nhất.
:::

Tính hữu hạn được dùng ở một chỗ: giao của toàn bộ $U$ được dựng từ hữu hạn phép giao của hai phần tử. Không có tính hữu hạn, phát biểu sai. Lấy các phần tử $\hat{0}$, $a$, $b$, $\hat{1}$ và $c_1, c_2, c_3, \dots$, với $\hat{0}$ nằm dưới mọi phần tử, $\hat{1}$ nằm trên mọi phần tử, $a < c_n$ và $b < c_n$ với mọi $n$, và $c_1 > c_2 > c_3 > \dots$. Hai phần tử bất kỳ có một giao, chẳng hạn $c_n \wedge c_m = c_{\max(n, m)}$ và $a \wedge b = \hat{0}$. Nhưng các cận trên của $a$ và $b$ là các $c_n$ và $\hat{1}$, và không phần tử nào trong số đó là nhỏ nhất. Vậy $a \vee b$ không tồn tại.

## Dàn con, đồng cấu, tích

::: definition def:dml-sublattice (Dàn con) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $L$ là một dàn. Một **dàn con** của $L$ là một tập con khác rỗng $S \subseteq L$ sao cho $x \vee y \in S$ và $x \wedge y \in S$ với mọi $x, y \in S$.
:::

Một dàn con là một dàn với các phép toán của $L$. Mỗi đoạn $[a, b]$ của một dàn là một dàn con (Chương 9 của D2), và mỗi xích cũng vậy. Dàn con *sinh bởi* một tập con khác rỗng $X$ là dàn con nhỏ nhất chứa $X$. Nó là giao của mọi dàn con chứa $X$, và các phần tử của nó là giá trị của các biểu thức dựng từ các phần tử của $X$ bằng $\vee$ và $\wedge$.

::: pitfall pit:dml-subset-lattice (Một dàn nằm trong một dàn không nhất thiết là dàn con)
Một tập con có thể là một dàn theo thứ tự của $L$ mà vẫn không phải là một dàn con. Trong dàn Boole $B_3$, lấy $S = \{\emptyset, \{1\}, \{2\}, \{3\}, \{1, 2, 3\}\}$. Theo thứ tự bao hàm, $S$ là hình thoi $M_3$, một dàn trong đó hội của $\{1\}$ và $\{2\}$ là $\{1, 2, 3\}$. Nhưng hội của chúng trong $B_3$ là $\{1, 2\} \notin S$. Vậy $S$ không phải là một dàn con của $B_3$. Các phép toán của một dàn con phải là các phép toán của $L$.
:::

::: definition def:dml-homomorphism (Đồng cấu dàn) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $L$ và $K$ là các dàn. Một **đồng cấu dàn** là một ánh xạ $f \colon L \to K$ với $f(x \vee y) = f(x) \vee f(y)$ và $f(x \wedge y) = f(x) \wedge f(y)$ với mọi $x, y \in L$. Một đồng cấu dàn là song ánh được gọi là một đẳng cấu, và khi đó ta viết $L \cong K$.
:::

Một đồng cấu dàn bảo toàn thứ tự: nếu $x \le y$, thì $x \vee y = y$, nên $f(x) \vee f(y) = f(y)$, và $f(x) \le f(y)$. Điều ngược lại không đúng. Ánh xạ từ $B_2$ vào xích $C_2 = \{0, 1, 2\}$ cho mỗi tập tương ứng với kích thước của nó thì bảo toàn thứ tự. Nhưng nó cho $\{1\} \vee \{2\} = \{1, 2\}$ tương ứng với $2$, còn $1 \vee 1 = 1$ trong $C_2$. Vậy nó không phải là một đồng cấu. Ảnh $f(L)$ của một đồng cấu là một dàn con của $K$. Mặt khác, một song ánh $f$ sao cho cả $f$ lẫn ánh xạ ngược của nó đều bảo toàn thứ tự là một đẳng cấu, vì thứ tự xác định hội và giao.

*Tích* $L \times K$ của hai dàn là tập các cặp $(x, x')$, sắp thứ tự như trong Chương 9 của D2: $(x, x') \le (y, y')$ khi $x \le y$ và $x' \le y'$. Nó là một dàn, và cả hai phép toán tác động theo từng tọa độ:

$$ \begin{aligned} (x, x') \vee (y, y') &= (x \vee y, \, x' \vee y') , \\ (x, x') \wedge (y, y') &= (x \wedge y, \, x' \wedge y') . \end{aligned} $$

Thật vậy, $(u, u')$ nằm trên cả hai cặp khi và chỉ khi $u \ge x, y$ và $u' \ge x', y'$, và cặp nhỏ nhất như vậy là $(x \vee y, x' \vee y')$.

::: example ex:dml-divisors-twelve (Các ước của 12)
Dàn ước $D_{12}$ có sáu phần tử $1, 2, 3, 4, 6, 12$. Ở đây $4 \vee 6 = \operatorname{lcm}(4, 6) = 12$ và $4 \wedge 6 = \gcd(4, 6) = 2$, còn $4 \vee 3 = 12$ và $4 \wedge 3 = 1$. Ánh xạ $2^i 3^j \mapsto (i, j)$ là một song ánh lên $C_2 \times C_1$, và nó bảo toàn thứ tự theo cả hai chiều, như trong Chương 9 của D2. Vậy nó là một đẳng cấu $D_{12} \cong C_2 \times C_1$. Đoạn $[2, 12]$ là dàn con $\{2, 4, 6, 12\}$, một hình vuông. Tập con $\{1, 4, 6, 12\}$ không phải là một dàn con, vì nó thiếu $4 \wedge 6 = 2$.
:::

::: example ex:dml-five-lattices (Các dàn có năm phần tử)
Cho $L$ là một dàn có năm phần tử. Nó có $\hat{0}$ và $\hat{1}$, và ba phần tử còn lại lập thành một tập sắp thứ tự $Q$ có ba phần tử. Sai khác một phép đẳng cấu, $Q$ là một trong năm tập sắp thứ tự. Đó là một xích, hoặc ba phần tử đôi một không so sánh được, hoặc một phần tử nằm dưới hai phần tử không so sánh được, hoặc hai phần tử không so sánh được nằm dưới một phần tử. Nếu không, $Q$ là một cặp $a < c$ cùng với một phần tử $b$ không so sánh được với phần tử nào trong hai phần tử đó. Đặt $\hat{0}$ ở dưới và $\hat{1}$ ở trên $Q$. Trong mỗi trường hợp, hai phần tử bất kỳ có một hội và một giao. Chẳng hạn, trong trường hợp thứ ba, hai phần tử trên của $Q$ có giao là phần tử dưới của $Q$ và có hội là $\hat{1}$. Vậy ta được đúng năm dàn của @fig:dml-five. Xích $Q$ cho xích có năm phần tử, và ba phần tử không so sánh được cho $M_3$. Trường hợp thứ ba cho một hình vuông có thêm một phần tử mới ở dưới cùng, trường hợp thứ tư cho một hình vuông có thêm một phần tử mới ở trên cùng, và trường hợp cuối cho $N_5$. Vậy trong $N_5$ ta có $\hat{0} < a < c < \hat{1}$ và $b$, với $a \vee b = c \vee b = \hat{1}$ và $a \wedge b = c \wedge b = \hat{0}$.
:::

Cùng phương pháp này đếm mọi dàn có $n$ phần tử, sai khác một phép đẳng cấu. Với $n = 1, 2, \dots, 7$, các số đếm là $1, 1, 1, 2, 5, 15, 53$. @exr:dml-count tính các số này.

::: check chk:dml-operations

1. Trong $D_{12}$, tính $(4 \vee 3) \wedge 6$ và $4 \vee (3 \wedge 6)$.
2. Chỉ ra rằng các luật dàn 1 đến 4 đúng trong $\mathbb{R}$ với $x \vee y = \max(x, y)$ và $x \wedge y = \min(x, y)$. Chúng cho thứ tự nào?
3. Tập $\{1, 2, 3, 12\}$ có phải là một dàn con của $D_{12}$ không? Nó có phải là một dàn theo thứ tự chia hết không?
:::
