---
title: "Dàn nửa môđula"
source: content/D13-posets-lattices-matroids/04-distributive-modular-lattices/06-dml-semimodular.md
source_hash: "30803595"
translator: agent
reviewed_by: ""
---

Dàn phân hoạch $\Pi_4$ không phải là dàn môđula, như ta sẽ thấy ở cuối mục này. Nhưng nó giữ lại một hệ quả của luật môđula: điều kiện về quan hệ phủ ở cuối @sec:dml-modular. Mục này lấy điều kiện đó làm định nghĩa, và chỉ ra rằng nó tương đương với một bất đẳng thức về hạng.

## Điều kiện về quan hệ phủ

::: definition def:dml-semimodular (Dàn nửa môđula) {lean="none: Mathlib has the class `IsUpperModularLattice` with this condition; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Một dàn $L$ là một **dàn nửa môđula** nếu với mọi $x, y \in L$:

$$ x \wedge y \lessdot x \quad \text{kéo theo} \quad y \lessdot x \vee y . $$ {#eq:dml-cover-condition}
:::

Vậy khi $x$ nằm cao hơn $x \wedge y$ một bước, thì hội $x \vee y$ nằm cao hơn $y$ một bước. @fig:dml-covers vẽ điều kiện này. Theo @thm:dml-transposition, mỗi dàn môđula là dàn nửa môđula. Mathlib gọi các dàn này là dàn môđula trên (upper modular). Cùng điều kiện đó với thứ tự đảo ngược là điều kiện *dưới*: $x \lessdot x \vee y$ kéo theo $x \wedge y \lessdot y$. Một dàn là *nửa môđula dưới* nếu nó có điều kiện dưới, tức là nếu đối ngẫu của nó là dàn nửa môđula.

::: figure fig:dml-covers {fig=d13-dml-covers width=0.75}
Bên trái: điều kiện về quan hệ phủ. Nếu $x$ phủ $x \wedge y$ (một cạnh kép), thì $x \vee y$ phủ $y$. Bên phải: cái thang trong chứng minh của @prop:dml-weak-cover. Mỗi bậc thang $y_i \lessdot x_i$ cho bậc thang tiếp theo, từ bậc dưới cùng $x \wedge y \lessdot x$ đến bậc trên cùng $y \lessdot x \vee y$.
:::

Một số sách dùng một điều kiện yếu hơn: nếu hai phần tử $x \ne y$ cùng phủ một phần tử $z$, thì $x \vee y$ phủ cả $x$ lẫn $y$. Mathlib gọi điều kiện này là tính môđula trên yếu. Điều kiện @eq:dml-cover-condition kéo theo điều kiện này, vì khi đó $x \wedge y = z$. Với các dàn hữu hạn, hai điều kiện trùng nhau.

::: proposition prop:dml-weak-cover (Hai dạng của điều kiện) {lean="none: Mathlib has `IsWeakUpperModularLattice`; the equivalence for finite lattices is planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $L$ là một dàn hữu hạn có tính chất sau: nếu hai phần tử khác nhau $x$, $y$ cùng phủ một phần tử, thì $x \lessdot x \vee y$ và $y \lessdot x \vee y$. Khi đó $L$ là dàn nửa môđula.
:::

::: proof
Cho $x \wedge y \lessdot x$. Chọn một xích tối đại $x \wedge y = y_0 \lessdot y_1 \lessdot \dots \lessdot y_k = y$ của đoạn $[x \wedge y, y]$. Xích này tồn tại, vì $L$ hữu hạn. Đặt $x_i = x \vee y_i$. Ta chỉ ra rằng $y_i \lessdot x_i$ bằng quy nạp theo $i$. Với $i = 0$, đây là $x \wedge y \lessdot x$, vì $x_0 = x$.

Cho $y_i \lessdot x_i$ với một $i < k$ nào đó. Trước hết giả sử $y_{i+1} \le x_i$. Khi đó $y_i < y_{i+1} \le x_i$ và $x_i$ phủ $y_i$, nên $y_{i+1} = x_i$. Điều này cho $x \le x_i = y_{i+1} \le y$, nên $x \wedge y = x$, mà điều này sai. Vậy $y_{i+1} \not\le x_i$. Khi đó $x_i \wedge y_{i+1}$ nằm trong $[y_i, y_{i+1}]$ và khác $y_{i+1}$, nên nó là $y_i$. Vậy $x_i$ và $y_{i+1}$ là hai phần tử khác nhau cùng phủ $y_i$. Theo giả thiết, $x_i \vee y_{i+1}$ phủ $y_{i+1}$. Vì $y_i \le y_{i+1}$, hội này là $x \vee y_{i+1} = x_{i+1}$. Vậy $y_{i+1} \lessdot x_{i+1}$.

Với $i = k$, ta được $y \lessdot x \vee y$.
:::

## Hạng

Chương 9 của D2 gọi một tập sắp thứ tự hữu hạn có $\hat{0}$ là phân bậc khi mọi xích tối đại của nó có cùng độ dài. Khi đó hạng $\rho(x)$ là độ dài của mỗi xích tối đại của $[\hat{0}, x]$, và $x \lessdot y$ cho $\rho(y) = \rho(x) + 1$ (@def:mob-graded). Vậy $x < y$ cho $\rho(x) < \rho(y)$, và mỗi xích tối đại của $[x, y]$ có độ dài $\rho(y) - \rho(x)$.

::: theorem thm:dml-semimodular (Nửa môđula nghĩa là phân bậc với một bất đẳng thức về hạng) {lean="none: Mathlib has `IsUpperModularLattice` but not this theorem at commit fc4f59e577f; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Một dàn hữu hạn $L$ là dàn nửa môđula khi và chỉ khi nó phân bậc và hàm hạng của nó thỏa mãn, với mọi $x, y \in L$,

$$ \rho(x) + \rho(y) \ge \rho(x \vee y) + \rho(x \wedge y) . $$ {#eq:dml-rank-inequality}
:::

::: proof
Kế hoạch: thứ nhất, một dàn nửa môđula là phân bậc, bằng quy nạp theo kích thước của nó. Thứ hai, bất đẳng thức về hạng suy ra từ một xích đi từ $x \wedge y$ đến $x$, từng bước một. Thứ ba, bất đẳng thức cho lại điều kiện về quan hệ phủ.

Phần 1. Mỗi đoạn $[a, b]$ của một dàn nửa môđula là dàn nửa môđula, vì nó có cùng các hội, các giao và các quan hệ phủ. Ta chỉ ra bằng quy nạp theo $|L|$ rằng mọi xích tối đại của một dàn nửa môđula hữu hạn $L$ có cùng độ dài. Với $|L| \le 2$, chỉ có một xích tối đại. Cho $|L| > 2$, và lấy hai xích tối đại

$$ \hat{0} \lessdot x_1 \lessdot x_2 \lessdot \dots \lessdot x_m = \hat{1} , \qquad \hat{0} \lessdot y_1 \lessdot y_2 \lessdot \dots \lessdot y_n = \hat{1} . $$

Nếu $x_1 = y_1$, thì cả hai xích, khi bỏ $\hat{0}$, là các xích tối đại của $[x_1, \hat{1}]$. Đoạn này có ít phần tử hơn $L$, nên theo giả thiết quy nạp $m - 1 = n - 1$. Nếu $x_1 \ne y_1$, thì $x_1 \wedge y_1 = \hat{0}$, vì cả hai đều là *nguyên tử*, tức là các phần tử phủ $\hat{0}$. Đặt $z = x_1 \vee y_1$. Điều kiện về quan hệ phủ, dùng cho $x_1$ và cho $y_1$, cho $y_1 \lessdot z$ và $x_1 \lessdot z$. Lấy một xích tối đại của $[z, \hat{1}]$, có độ dài $e$. Khi đó $x_1 \lessdot z$ nối tiếp bởi xích này là một xích tối đại của $[x_1, \hat{1}]$ có độ dài $1 + e$. Theo giả thiết quy nạp cho $[x_1, \hat{1}]$, ta có $m - 1 = 1 + e$. Theo cùng cách, $n - 1 = 1 + e$ trong $[y_1, \hat{1}]$. Vậy $m = n$, và $L$ phân bậc.

Phần 2. Cho $x, y \in L$, và lấy một xích tối đại $x \wedge y = x_0 \lessdot x_1 \lessdot \dots \lessdot x_k = x$ của $[x \wedge y, x]$, sao cho $k = \rho(x) - \rho(x \wedge y)$. Đặt $w_i = y \vee x_i$. Khi đó $w_0 = y$ và $w_k = x \vee y$. Ta chỉ ra rằng mỗi bước từ $w_i$ đến $w_{i+1}$ hoặc là một đẳng thức, hoặc là một quan hệ phủ. Phần tử $x_{i+1} \wedge w_i$ nằm trên $x_i$ và nằm dưới $x_{i+1}$, nên nó là $x_i$ hoặc $x_{i+1}$.

- Nếu nó là $x_{i+1}$, thì $x_{i+1} \le w_i$, và $w_{i+1} = w_i \vee x_{i+1} = w_i$.
- Nếu nó là $x_i$, thì $x_{i+1} \wedge w_i \lessdot x_{i+1}$. Điều kiện về quan hệ phủ cho $w_i \lessdot x_{i+1} \vee w_i = w_{i+1}$.

Vậy hạng tăng nhiều nhất 1 ở mỗi bước trong $k$ bước, và $\rho(x \vee y) - \rho(y) \le k = \rho(x) - \rho(x \wedge y)$. Đây là @eq:dml-rank-inequality.

Phần 3. Cho $L$ phân bậc và thỏa mãn @eq:dml-rank-inequality, và cho $x \wedge y \lessdot x$. Khi đó $\rho(x) - \rho(x \wedge y) = 1$, nên $\rho(x \vee y) \le \rho(y) + 1$. Ngoài ra $y < x \vee y$, vì $y = x \vee y$ sẽ cho $x \le y$ và $x \wedge y = x$. Vậy $\rho(x \vee y) = \rho(y) + 1$. Một phần tử $w$ với $y < w < x \vee y$ sẽ có hạng nằm ngặt giữa $\rho(y)$ và $\rho(y) + 1$. Vậy $y \lessdot x \vee y$.
:::

Chỉ phép quy nạp theo $|L|$ trong Phần 1 cần dàn hữu hạn. Phần 2 và Phần 3 chỉ cần $L$ phân bậc và mọi xích của nó hữu hạn. @exr:dml-chains-length cho một chứng minh thứ hai của Phần 1, bằng quy nạp theo độ dài của một xích tối đại. Chứng minh đó cũng đúng với một dàn nửa môđula vô hạn có một xích tối đại hữu hạn: khi đó mọi xích tối đại của nó đều hữu hạn và có cùng độ dài.

Trong một dàn môđula, bất đẳng thức về hạng trở thành đẳng thức. Trong $L_n(p)$, hạng là số chiều, và đẳng thức này là quy tắc $\dim X + \dim Y = \dim (X + Y) + \dim (X \cap Y)$ của A1.

::: corollary cor:dml-both-sides (Môđula nghĩa là nửa môđula theo cả hai phía) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Với một dàn hữu hạn $L$, ba phát biểu sau là tương đương.

1. $L$ là dàn môđula.
2. $L$ và đối ngẫu của nó là các dàn nửa môđula.
3. $L$ phân bậc, và $\rho(x) + \rho(y) = \rho(x \vee y) + \rho(x \wedge y)$ với mọi $x, y \in L$.
:::

::: proof
Từ 1 đến 2. Một dàn môđula là dàn nửa môđula theo @thm:dml-transposition, như ta đã thấy ở cuối @sec:dml-modular. Đối ngẫu của một dàn môđula là dàn môđula, nên nó cũng là dàn nửa môđula.

Từ 2 đến 3. Theo @thm:dml-semimodular, $L$ phân bậc, giả sử có hạng $n$, và @eq:dml-rank-inequality đúng. Đối ngẫu $L^{\mathrm{d}}$ có cùng các xích tối đại, nên nó phân bậc với hạng $n$, và hàm hạng của nó là $\rho^{\mathrm{d}}(x) = n - \rho(x)$. Hội của $L^{\mathrm{d}}$ là giao của $L$. Vậy @eq:dml-rank-inequality trong $L^{\mathrm{d}}$ có dạng

$$ (n - \rho(x)) + (n - \rho(y)) \ge (n - \rho(x \wedge y)) + (n - \rho(x \vee y)) , $$

tức là $\rho(x) + \rho(y) \le \rho(x \vee y) + \rho(x \wedge y)$. Hai bất đẳng thức gộp lại cho đẳng thức.

Từ 3 đến 1. Cho $x \le z$ và $y \in L$. Đặt $a = x \vee (y \wedge z)$ và $c = (x \vee y) \wedge z$. Theo @eq:dml-modular-inequality, $a \le c$. Vì $x \le z$, ta có $x \wedge (y \wedge z) = x \wedge y$ và $(x \vee y) \vee z = y \vee z$. Đẳng thức về hạng, dùng bốn lần, cho

$$ \begin{aligned} \rho(a) &= \rho(x) + \rho(y \wedge z) - \rho(x \wedge y) , \\ \rho(c) &= \rho(x \vee y) + \rho(z) - \rho(y \vee z) \\ &= \bigl( \rho(x) + \rho(y) - \rho(x \wedge y) \bigr) + \bigl( \rho(y \wedge z) - \rho(y) \bigr) = \rho(a) . \end{aligned} $$

Hai phần tử $a \le c$ có cùng hạng thì bằng nhau. Vậy $a = c$, và $L$ là dàn môđula.
:::

## Dàn phân hoạch

Chương 9 của D2 sắp thứ tự các phân hoạch của $\{1, \dots, n\}$ theo quan hệ mịn hơn, với phân hoạch mịn nhất là $\hat{0}$. Các khối của giao là các giao khác rỗng của các khối, và một phân hoạch có $k$ khối thì có hạng $n - k$. Theo @prop:mob-partition-intervals, đoạn $[\sigma, \tau]$ là một tích của các dàn phân hoạch $\Pi_{c}$, mỗi khối của $\tau$ cho một nhân tử, trong đó $c$ là số khối của $\sigma$ nằm trong khối đó. Đoạn này có đúng hai phần tử khi một khối của $\tau$ chứa hai khối của $\sigma$, và mỗi khối khác của $\tau$ là một khối của $\sigma$. Vậy $\sigma \lessdot \tau$ khi và chỉ khi $\tau$ nhận được từ $\sigma$ bằng cách gộp hai khối.

::: proposition prop:dml-partitions (Dàn phân hoạch là dàn nửa môđula) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Với mỗi $n \ge 1$, dàn phân hoạch $\Pi_n$ là dàn nửa môđula. Với $n \ge 4$, nó không phải là dàn môđula.
:::

::: proof
Cho $x \wedge y \lessdot x$. Khi đó $x$ nhận được từ $x \wedge y$ bằng cách gộp hai khối $B$ và $B'$. Mỗi khối của $x \wedge y$ nằm trong một khối của $y$. Nếu $B$ và $B'$ nằm trong cùng một khối của $y$, thì mỗi khối của $x$ nằm trong một khối của $y$, nên $x \le y$ và $x \wedge y = x$, mà điều này sai. Vậy $B$ nằm trong một khối $Y$ của $y$ và $B'$ nằm trong một khối khác $Y'$. Gọi $y^{+}$ là phân hoạch nhận được từ $y$ bằng cách gộp $Y$ và $Y'$. Nó nằm trên $y$, và nằm trên $x$, vì $B \cup B' \subseteq Y \cup Y'$ và các khối khác của $x$ là các khối của $x \wedge y$. Mỗi phân hoạch nằm trên $x$ và $y$ có $B \cup B'$ trong một khối, nên nó có $Y$ và $Y'$ trong một khối, và nó nằm trên $y^{+}$. Vậy $x \vee y = y^{+}$, và $y \lessdot x \vee y$.

Với $n \ge 4$, cho $x$ có các khối $\{1, 2\}$, $\{3, 4\}$, và cho $y$ có các khối $\{1, 3\}$, $\{2, 4\}$, cả hai đều có các điểm còn lại làm khối một điểm. Khi đó $\rho(x) = \rho(y) = 2$. Giao của các khối của chúng có nhiều nhất một điểm, nên $x \wedge y = \hat{0}$, với hạng 0. Hội có khối $\{1, 2, 3, 4\}$, nên hạng của nó là 3. Do đó $\rho(x) + \rho(y) = 4 > 3 = \rho(x \vee y) + \rho(x \wedge y)$, và $\Pi_n$ không phải là dàn môđula theo @cor:dml-both-sides.
:::

::: example ex:dml-pi-four (Hai phân hoạch trong $\Pi_4$)
Dàn $\Pi_4$ có 15 phần tử, và 15 là [[bell-number|số Bell]] của 4. Nó có một phần tử hạng 0, sáu phần tử hạng 1 (một khối hai điểm), bảy phần tử hạng 2 và một phần tử hạng 3. Trong bảy phần tử đó, bốn phần tử có một khối ba điểm và ba phần tử có hai khối hai điểm. @fig:dml-partitions vẽ dàn này, và đánh dấu hai phần tử $12|34$ và $13|24$ của chứng minh. Giao của chúng là $\hat{0}$ và hội của chúng là $\hat{1}$. Bạn cũng có thể thấy một ngũ giác: các phần tử $\hat{0} < 12 < 12|34 < \hat{1}$ và $13|24$ lập thành một dàn con $N_5$, vì $12 \wedge (13|24) = \hat{0}$ và $12 \vee (13|24) = \hat{1}$. Ở đây $12$ là phân hoạch có khối $\{1, 2\}$ và hai khối một điểm.
:::

::: figure fig:dml-partitions {fig=d13-dml-partitions width=0.95}
Dàn phân hoạch $\Pi_4$, xếp theo hạng. Hai phân hoạch $12|34$ và $13|24$ có hạng 2. Giao $\hat{0}$ của chúng có hạng 0 và hội $\hat{1}$ của chúng có hạng 3, nên với chúng bất đẳng thức về hạng là ngặt.
:::

Dàn $\Pi_3$ có năm phần tử, và nó là hình thoi $M_3$, nên nó là dàn môđula. Các ví dụ khác về dàn nửa môđula không phải là dàn môđula đến từ các điểm và các đường thẳng trong mặt phẳng (@exr:dml-affine-plane). Chương 9 của cuốn sách này nghiên cứu các dàn nửa môđula hữu hạn trong đó mỗi phần tử là một hội của các nguyên tử. Chúng là các dàn các phẳng của các matroid ở Chương 8.

::: check chk:dml-semimodular

1. Chỉ ra rằng $N_5$ không phân bậc. Khi đó phần nào của @thm:dml-semimodular cho biết rằng nó không phải là dàn nửa môđula?
2. Trong $\Pi_4$, lấy $x = 12$ và $y = 34$. Tính $x \wedge y$ và $x \vee y$, và kiểm tra @eq:dml-rank-inequality.
3. Trong $B_n$, hạng là kích thước của một tập. Ở đó @eq:dml-rank-inequality có phải là một đẳng thức không?
:::
