---
title: "Dàn phân phối"
source: content/D13-posets-lattices-matroids/04-distributive-modular-lattices/05-dml-distributive.md
source_hash: "957dcf30"
translator: agent
reviewed_by: ""
---

Luật phân phối @eq:dml-distributive đúng với các tập hợp và với các ước, và nó không đúng với ba đường thẳng. Mục này chỉ ra rằng luật đó và luật đối ngẫu của nó nói cùng một điều, và rằng ngũ giác và hình thoi là hai dàn duy nhất cản trở luật đó.

## Luật và luật đối ngẫu

::: definition def:dml-distributive (Dàn phân phối) {lean="none: Mathlib has the class `DistribLattice`; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Một dàn $L$ là một **dàn phân phối** nếu với mọi $x, y, z \in L$,

$$ x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z) . $$
:::

Cũng như với luật môđula, một nửa của luật đúng trong mọi dàn. Cả $x \wedge y$ lẫn $x \wedge z$ đều nằm dưới $x$ và nằm dưới $y \vee z$. Vậy

$$ (x \wedge y) \vee (x \wedge z) \le x \wedge (y \vee z) $$ {#eq:dml-distributive-inequality}

trong mọi dàn, và trong định nghĩa chỉ bất đẳng thức $\le$ từ trái sang phải là cần chứng minh.

Dàn Boole $B_n$ là dàn phân phối, vì $X \cap (Y \cup Z) = (X \cap Y) \cup (X \cap Z)$ với các tập hợp. Một xích là dàn phân phối (@exr:dml-chain), và dàn ước $D_n$ cũng vậy (@exr:dml-divisors). Mỗi dàn con của một dàn phân phối là dàn phân phối, vì luật nói về các phép toán, và dàn con có cùng các phép toán (@exr:dml-sublattice). Tích của hai dàn phân phối là dàn phân phối, vì các phép toán tác động theo từng tọa độ.

::: proposition prop:dml-two-laws (Hai luật phân phối) {lean="none: Mathlib has `DistribLattice` with the law for joins over meets; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Trong một dàn $L$, luật $x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z)$ với mọi $x, y, z$ đúng khi và chỉ khi luật đối ngẫu

$$ x \vee (y \wedge z) = (x \vee y) \wedge (x \vee z) \quad \text{với mọi } x, y, z $$

đúng. Một dàn phân phối là một dàn môđula.
:::

::: proof
Giả sử luật thứ nhất đúng. Áp dụng nó với $x \vee y$ thay cho $x$, rồi áp dụng nó một lần nữa cho $z \wedge (x \vee y)$:

$$ \begin{aligned} (x \vee y) \wedge (x \vee z) &= \bigl( (x \vee y) \wedge x \bigr) \vee \bigl( (x \vee y) \wedge z \bigr) \\ &= x \vee (x \wedge z) \vee (y \wedge z) \\ &= x \vee (y \wedge z) . \end{aligned} $$

Dòng thứ hai cũng dùng luật hấp thụ $(x \vee y) \wedge x = x$, và dòng thứ ba dùng $x \vee (x \wedge z) = x$. Vậy luật đối ngẫu đúng. Chiều ngược lại là cùng lập luận đó trong dàn đối ngẫu, theo nguyên lý đối ngẫu của @sec:dml-operations.

Cho $L$ là dàn phân phối và $x \le z$. Khi đó $x \vee z = z$, và luật đối ngẫu cho $x \vee (y \wedge z) = (x \vee y) \wedge (x \vee z) = (x \vee y) \wedge z$. Vậy $L$ là dàn môđula.
:::

Điều ngược lại của phát biểu cuối không đúng. Hình thoi $M_3$ là dàn môđula theo @ex:dml-f2-squared, và nó không phải là dàn phân phối theo @sec:dml-opening. Vậy các dàn phân phối lập thành một lớp nhỏ hơn.

## Hình thoi

::: theorem thm:dml-diamond (Tiêu chuẩn Birkhoff) {lean="none: Mathlib has no criterion with N_5 and M_3 at commit fc4f59e577f; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Một dàn là dàn phân phối khi và chỉ khi nó không có dàn con nào đẳng cấu với $N_5$ hoặc với $M_3$.
:::

::: proof
Kế hoạch: $N_5$ và $M_3$ không phải là dàn phân phối, và các dàn con giữ nguyên luật. Với chiều ngược lại, một dàn không chứa $N_5$ là dàn môđula theo @thm:dml-pentagon. Trong một dàn môđula không phải là dàn phân phối, ta dựng năm phần tử lập thành $M_3$.

Bước 1. Ngũ giác không phải là dàn môđula theo @thm:dml-pentagon, nên nó không phải là dàn phân phối theo @prop:dml-two-laws. Trong $M_3$ với ba phần tử ở giữa $p$, $q$, $r$, ta có $p \wedge (q \vee r) = p \wedge \hat{1} = p$, và $(p \wedge q) \vee (p \wedge r) = \hat{0}$. Một dàn con dùng các phép toán của $L$. Vậy nếu $L$ có một dàn con $N_5$ hoặc $M_3$, thì luật không đúng trong $L$.

Bước 2. Cho $L$ không có dàn con $N_5$ hay $M_3$ nào. Theo @thm:dml-pentagon, $L$ là dàn môđula. Giả sử $L$ không phải là dàn phân phối, tức là có $x$, $y$, $z$ với $x \wedge (y \vee z) \ne (x \wedge y) \vee (x \wedge z)$. Đặt

$$ d = (x \wedge y) \vee (y \wedge z) \vee (z \wedge x) , \qquad u = (x \vee y) \wedge (y \vee z) \wedge (z \vee x) . $$

Mỗi phần tử trong $x \wedge y$, $y \wedge z$, $z \wedge x$ nằm dưới mỗi phần tử trong $x \vee y$, $y \vee z$, $z \vee x$. Vậy $d \le u$. Cả hai biểu thức đều đối xứng theo $x$, $y$, $z$. Hai đẳng thức sau suy ra từ các luật hấp thụ:

$$ x \wedge u = x \wedge (y \vee z) , \qquad x \vee d = x \vee (y \wedge z) , $$ {#eq:dml-diamond-identities}

vì $x \le x \vee y$ và $x \le z \vee x$ trong đẳng thức thứ nhất, và $x \wedge y \le x$ và $z \wedge x \le x$ trong đẳng thức thứ hai. Cùng các đẳng thức đó đúng khi $y$ hoặc $z$ đóng vai trò của $x$.

Bước 3. Ta chỉ ra rằng $d < u$. Đặt $s = (x \wedge y) \vee (x \wedge z)$. Khi đó $s \le x$ và $d = s \vee (y \wedge z)$, nên luật môđula cho

$$ x \wedge d = x \wedge \bigl( s \vee (y \wedge z) \bigr) = s \vee (x \wedge y \wedge z) = s . $$

Nếu $d = u$, thì $x \wedge (y \vee z) = x \wedge u = x \wedge d = s$ theo @eq:dml-diamond-identities. Đây là luật phân phối cho $x$, $y$, $z$, mà luật này không đúng. Vậy $d \ne u$, và $d < u$.

Bước 4. Đặt

$$ x' = (x \wedge u) \vee d , \qquad y' = (y \wedge u) \vee d , \qquad z' = (z \wedge u) \vee d . $$

Cả ba phần tử này đều nằm trong $[d, u]$. Vì $d \le u$, luật môđula cho dạng thứ hai $x' = (x \vee d) \wedge u$, và tương tự cho $y'$ và $z'$. Ta chỉ ra rằng $x' \wedge y' = d$. Vì $x' \le u$,

$$ x' \wedge y' = x' \wedge (y \vee d) \wedge u = \bigl( (x \wedge u) \vee d \bigr) \wedge (y \vee d) . $$

Vì $d \le y \vee d$, luật môđula đưa $d$ ra ngoài:

$$ x' \wedge y' = d \vee \bigl( (x \wedge u) \wedge (y \vee d) \bigr) . $$

Theo @eq:dml-diamond-identities cho $x$ và cho $y$, và vì $y \vee (z \wedge x) \le y \vee z$,

$$ \begin{aligned} (x \wedge u) \wedge (y \vee d) &= x \wedge (y \vee z) \wedge \bigl( y \vee (z \wedge x) \bigr) \\ &= x \wedge \bigl( y \vee (x \wedge z) \bigr) . \end{aligned} $$

Vì $x \wedge z \le x$, luật môđula cho $x \wedge (y \vee (x \wedge z)) = (x \wedge z) \vee (x \wedge y)$. Phần tử này nằm dưới $d$. Vậy $x' \wedge y' = d$. Theo tính đối xứng, giao của hai phần tử bất kỳ trong $x'$, $y'$, $z'$ là $d$.

Đối ngẫu của một dàn môđula là một dàn môđula. Qua phép đối ngẫu, các định nghĩa của $d$, $u$ và $x'$ chuyển thành nhau: $d$ và $u$ đổi chỗ cho nhau, và $x' = (x \wedge u) \vee d$ trở thành $(x \vee d) \wedge u$, tức là dạng thứ hai của $x'$. Vậy lập luận đối ngẫu cho thấy hội của hai phần tử bất kỳ trong $x'$, $y'$, $z'$ là $u$.

Bước 5. Năm phần tử $d$, $x'$, $y'$, $z'$, $u$ đôi một khác nhau. Nếu $x' = y'$, thì $x' = x' \wedge y' = d$ và $x' = x' \vee y' = u$, trái với Bước 3. Nếu $x' = d$, thì $y' = x' \vee y' = u$, và theo cùng cách $z' = u$. Khi đó $y' \wedge z' = u$, mà phần tử này là $d$, trái với Bước 3. Theo cùng cách, không phần tử nào trong $x'$, $y'$, $z'$ bằng $d$ hoặc $u$. Giao của hai trong ba phần tử ở giữa là $d$ và hội của chúng là $u$, còn các cặp khác thì so sánh được. Vậy năm phần tử này lập thành một dàn con đẳng cấu với $M_3$. Điều này mâu thuẫn với giả thiết về $L$, nên $L$ là dàn phân phối.
:::

Gói `examples/D13/lattice` thử cả hai tiêu chuẩn trên cả 78 dàn có nhiều nhất 7 phần tử. Trong 53 dàn có 7 phần tử, có 8 dàn là dàn phân phối.

::: example ex:dml-diamond-in-subspaces (Hình thoi bên trong các không gian con)
Với $n \ge 2$, dàn $L_n(p)$ các không gian con của $\mathbb{F}_p^n$ không phải là dàn phân phối. Lấy hai vectơ $\mathbf{e}_1$ và $\mathbf{e}_2$ của một cơ sở, và ba đường thẳng sinh bởi $\mathbf{e}_1$, $\mathbf{e}_2$ và $\mathbf{e}_1 + \mathbf{e}_2$. Hai đường thẳng bất kỳ trong ba đường thẳng này cắt nhau tại $\{\mathbf{0}\}$ và sinh ra cùng một mặt phẳng. Cùng với $\{\mathbf{0}\}$ và mặt phẳng này, chúng lập thành một dàn con $M_3$. Các bước 2 đến 5 của chứng minh dựng một hình thoi như vậy từ ba phần tử bất kỳ vi phạm luật.
:::

## Luật giản ước

Trong một dàn phân phối, một phần tử được xác định bởi giao và hội của nó với một phần tử khác.

::: corollary cor:dml-cancellation (Luật giản ước) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Một dàn $L$ là dàn phân phối khi và chỉ khi, với mọi $a, x, y \in L$, hai đẳng thức $x \wedge a = y \wedge a$ và $x \vee a = y \vee a$ kéo theo $x = y$.
:::

::: proof
Cho $L$ là dàn phân phối, với $x \wedge a = y \wedge a$ và $x \vee a = y \vee a$. Khi đó

$$ \begin{aligned} x &= x \wedge (x \vee a) = x \wedge (y \vee a) = (x \wedge y) \vee (x \wedge a) \\ &= (x \wedge y) \vee (y \wedge a) = y \wedge (x \vee a) = y \wedge (y \vee a) = y . \end{aligned} $$

Ngược lại, cho $L$ không phải là dàn phân phối. Theo @thm:dml-diamond, nó có một dàn con $N_5$ hoặc $M_3$. Trong $N_5$ với các tên của @ex:dml-five-lattices, $a \wedge b = c \wedge b$ và $a \vee b = c \vee b$, nhưng $a \ne c$. Trong $M_3$ với các phần tử ở giữa $p$, $q$, $r$, hai phần tử $p$ và $q$ có cùng giao $\hat{0}$ và cùng hội $\hat{1}$ với $r$. Các đẳng thức này cũng đúng trong $L$, nên luật giản ước không đúng trong $L$.
:::

::: check chk:dml-distributive

1. Trong $M_3$ với các phần tử ở giữa $p$, $q$, $r$, tính cả hai vế của luật đối ngẫu $p \vee (q \wedge r) = (p \vee q) \wedge (p \vee r)$.
2. Trong $D_{12}$, tìm một phần tử $a$ với $4 \wedge a = 2 \wedge a$ và $4 \vee a = 2 \vee a$, hoặc chỉ ra rằng không có phần tử nào như vậy.
3. Trong năm dàn có năm phần tử, dàn nào có một dàn con $M_3$ hoặc $N_5$?
:::
