---
title: "Nhát cắt ngang"
source: content/D13-posets-lattices-matroids/06-mobius-functions-of-lattices/05-mfl-crosscuts.md
source_hash: "868f3cd9"
translator: agent
reviewed_by: ""
---

Định lý Weisner dùng một nguyên tử. Mục này dùng mọi nguyên tử cùng một lúc. Giá trị $\mu(\hat{0}, \hat{1})$ hóa ra là một phép đếm có dấu các tập gồm các nguyên tử với hội bằng $\hat{1}$. Ở đây hội của tập rỗng là $\hat{0}$, và hội của một tập $S$ được viết là $\bigvee S$.

## Các tập gồm các nguyên tử

::: theorem thm:mfl-crosscut (Định lý nhát cắt ngang cho các nguyên tử) {lean="none: Mathlib has `IncidenceAlgebra.mu`, but not this theorem; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $L$ là một dàn hữu hạn, và gọi $A$ là tập các nguyên tử của nó. Với $k \ge 0$, gọi $N_k$ là số các tập $S \subseteq A$ có $\lvert S \rvert = k$ và $\bigvee S = \hat{1}$. Khi đó

$$ \mu(\hat{0}, \hat{1}) = \sum_{k \ge 0} (-1)^k N_k . $$ {#eq:mfl-crosscut}
:::

Hạng tử $k = 0$ đếm tập rỗng, và hội của tập rỗng là $\hat{0}$. Vậy $N_0 = 1$ khi $L$ có một phần tử, và $N_0 = 0$ trong các trường hợp còn lại. Khi $L$ có một phần tử, $A = \varnothing$ và định lý nói rằng $\mu(\hat{0}, \hat{0}) = 1$. Khi $L$ có hai phần tử, $A = \{\hat{1}\}$, $N_1 = 1$, và định lý nói rằng $\mu(\hat{0}, \hat{1}) = -1$.

::: proof
Với $y \in L$, gọi $g(y)$ là tổng của $(-1)^{\lvert S \rvert}$ trên các tập $S \subseteq A$ có $\bigvee S = y$. Ta chỉ ra rằng $g(y) = \mu(\hat{0}, y)$ với mọi $y$. Trường hợp $y = \hat{1}$ chính là định lý.

Cố định $z \in L$, và gọi $A_z$ là tập các nguyên tử nằm dưới $z$. Một tập $S$ gồm các nguyên tử có $\bigvee S \le z$ khi và chỉ khi $S \subseteq A_z$. Vậy

$$ \sum_{y \le z} g(y) = \sum_{S \subseteq A_z} (-1)^{\lvert S \rvert} . $$

Vế phải bằng $1$ nếu $A_z = \varnothing$, và bằng $0$ trong trường hợp còn lại, vì số tập con kích thước chẵn của một tập hữu hạn khác rỗng bằng số tập con kích thước lẻ của nó. Trong một dàn hữu hạn, mỗi $z \ne \hat{0}$ nằm trên một nguyên tử nào đó, nên $A_z = \varnothing$ khi và chỉ khi $z = \hat{0}$. Do đó $\sum_{y \le z} g(y) = \delta(\hat{0}, z)$ với mỗi $z$. Hàm $y \mapsto \mu(\hat{0}, y)$ thỏa mãn cùng các phương trình đó, vì $\mu \zeta = \delta$. Các phương trình này xác định từng giá trị một theo một mở rộng tuyến tính, như trong @eq:mob-recursion. Vậy $g(y) = \mu(\hat{0}, y)$ với mọi $y$.
:::

Chứng minh cho nhiều hơn thế: với mỗi $y$, $\mu(\hat{0}, y)$ là phép đếm có dấu các tập gồm các nguyên tử mà hội bằng $y$. Hàm `MuAtoms` của `examples/D13/mobiuslat` tính $\mu$ theo cách này, với một lượt duyệt qua các tập con của $A$. Chứng minh cũng đúng khi thay $A$ bằng một tập $X \subseteq L \setminus \{\hat{0}\}$, miễn là $X$ chứa mọi nguyên tử. Chứng minh chỉ cần điều đó: khi đó mỗi $z \ne \hat{0}$ nằm trên một phần tử nào đó của $X$. Cuốn sách [@stanley2012, Corollary 3.9.4] gọi dạng này, với thứ tự đảo ngược, là định lý nhát cắt ngang (crosscut theorem).

::: corollary cor:mfl-atoms (Các phần tử không phải là hội của các nguyên tử) {lean="none: planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $L$ là một dàn hữu hạn, và cho $x \in L$ là một phần tử không phải là hội của các nguyên tử. Khi đó $\mu(\hat{0}, x) = 0$.
:::

::: proof
Không tập nào gồm các nguyên tử có hội bằng $x$. Vậy $g(x) = 0$ trong chứng minh của @thm:mfl-crosscut, và $g(x) = \mu(\hat{0}, x)$.
:::

Đặc biệt, $\mu(\hat{0}, \hat{1}) = 0$ khi $\hat{1}$ không phải là một hội của các nguyên tử.

::: example ex:mfl-divisor-crosscut (Các ước của 12 và của 30)
Trong $D_{12}$ các nguyên tử là $2$ và $3$. Bốn tập gồm các nguyên tử có các hội $1$, $2$, $3$ và $6$, và không tập nào trong số đó có hội bằng $12$. Vậy mọi $N_k$ đều bằng $0$, và $\mu(1, 12) = 0$. Trong $D_{30}$ các nguyên tử là $2$, $3$ và $5$. Một tập gồm các nguyên tử có hội bằng $30$ chỉ khi nó chứa cả ba nguyên tử. Vậy $N_3 = 1$, các $N_k$ khác bằng $0$, và $\mu(1, 30) = -1$.
:::

@fig:mfl-crosscut cho thấy một dàn trong đó có nhiều tập được đếm. Lấy bốn điểm $1, 2, 3, 4$ trong mặt phẳng, với $1, 2, 3$ nằm trên một đường thẳng và $4$ nằm ngoài đường thẳng đó. Các tập đóng là $\varnothing$, bốn điểm, các đường thẳng $123$, $14$, $24$, $34$, và toàn bộ tập. Chúng lập thành một hệ tập đóng (@def:dml-closure-system), nên chúng lập thành một dàn. Hai nguyên tử có hội là một đường thẳng, nên $N_2 = 0$. Ba nguyên tử có hội bằng $\hat{1}$, trừ khi chúng là $1, 2, 3$. Vậy $N_3 = 3$, $N_4 = 1$, và $\mu(\hat{0}, \hat{1}) = -3 + 1 = -2$. Hệ thức truy hồi cho cùng giá trị đó: $-(1 - 4 + 2 + 3 \cdot 1) = -2$.

::: figure fig:mfl-crosscut {fig=d13-mfl-crosscut width=0.85}
Bên trái: dàn các tập đóng của bốn điểm, trong đó $1, 2, 3$ nằm trên một đường thẳng còn $4$ thì không. Bên phải: bốn tập gồm các nguyên tử có hội bằng $\hat{1}$, với các dấu $(-1)^k$ của chúng. Tổng bằng $-3 + 1 = -2$.
:::

## Nhát cắt ngang tổng quát

Các nguyên tử cắt mỗi xích tối đại của $L$ ngay trên $\hat{0}$. Những tập khác cũng có thể làm cùng việc đó.

::: definition def:mfl-crosscut (Nhát cắt ngang) {lean="none: planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $L$ là một dàn hữu hạn. Một **nhát cắt ngang** của $L$ là một tập $C \subseteq L$ có ba tính chất:

1. $\hat{0} \notin C$ và $\hat{1} \notin C$;
2. $C$ là một phản xích;
3. mỗi xích tối đại của $L$ chứa một phần tử của $C$.
:::

Ta thử định nghĩa trên các nguyên tử. Tính chất 2 đúng, vì hai nguyên tử khác nhau không so sánh được. Tính chất 3 đúng khi $\lvert L \rvert \ge 2$, vì một xích tối đại bắt đầu bằng $\hat{0} \lessdot c_1$, và $c_1$ là một nguyên tử. Tính chất 1 chỉ sai khi $\hat{1}$ là một nguyên tử, tức là khi $\lvert L \rvert = 2$. Vậy các nguyên tử lập thành một nhát cắt ngang khi và chỉ khi $\lvert L \rvert \ge 3$. Bằng cùng lập luận với thứ tự đảo ngược, điều tương tự đúng cho các *đối nguyên tử*, tức là các phần tử mà $\hat{1}$ phủ. Một dàn với một hoặc hai phần tử không có nhát cắt ngang nào, vì xích tối đại duy nhất của nó không chứa phần tử nào ngoài $\hat{0}$ và $\hat{1}$.

Với một tập $S \subseteq L$, ta viết $\bigwedge S$ cho giao của nó, với $\bigwedge \varnothing = \hat{1}$.

::: theorem thm:mfl-crosscut-general (Định lý nhát cắt ngang) {lean="none: Mathlib has `IncidenceAlgebra.mu`, but not this theorem; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $C$ là một nhát cắt ngang của một dàn hữu hạn $L$. Khi đó

$$ \mu(\hat{0}, \hat{1}) = \sum_{S} (-1)^{\lvert S \rvert} , $$ {#eq:mfl-crosscut-general}

trong đó $S$ chạy qua các tập con của $C$ có $\bigvee S = \hat{1}$ và $\bigwedge S = \hat{0}$.
:::

Đây là **định lý nhát cắt ngang**. Với nhát cắt ngang gồm các nguyên tử, một tập $S$ với $\bigvee S = \hat{1}$ có ít nhất hai phần tử, vì $\lvert L \rvert \ge 3$. Khi đó $\bigwedge S = \hat{0}$, và @eq:mfl-crosscut-general chính là @eq:mfl-crosscut. Với nhát cắt ngang gồm các đối nguyên tử, một tập $S$ với $\bigwedge S = \hat{0}$ có ít nhất hai phần tử, vì $\lvert L \rvert \ge 3$, và khi đó $\bigvee S = \hat{1}$. Vậy chỉ điều kiện $\bigwedge S = \hat{0}$ mới có tác dụng.

::: proof
Kế hoạch: viết $\delta(\hat{0}, \bigwedge S) \, \delta(\bigvee S, \hat{1})$ thành tích của hai tổng các giá trị của $\mu$, đổi thứ tự lấy tổng, và chỉ ra rằng chỉ còn lại các cặp nằm trong một tập dưới $Q$.

Gọi $U$ là tập các phần tử nằm trên một phần tử nào đó của $C$, và $D$ là tập các phần tử nằm dưới một phần tử nào đó của $C$. Mỗi $y \in L$ thuộc một xích tối đại nào đó, và xích này gặp $C$ tại một phần tử so sánh được với $y$, nên $L = D \cup U$. Nếu $c \le y \le c'$ với $c, c' \in C$, thì $c = c'$, vì $C$ là một phản xích, nên $y \in C$. Vậy $D \cap U = C$. Đặt $Q = L \setminus U$. Đó là một tập dưới, vì $U$ là một tập trên, và $Q = D \setminus C$. Vì $C$ khác rỗng và $\hat{0} \notin C$, ta có $\hat{0} \in Q$ và $\hat{1} \in U$.

Bước 1. Cho $w \in Q$, và gọi $C_w$ là tập các phần tử của $C$ nằm trên $w$. Ta chỉ ra rằng: với $y \ge w$, có một phần tử của $C_w$ nằm dưới $y$ khi và chỉ khi $y \notin Q$. Nếu $c \le y$ với $c \in C_w$, thì $y \in U$. Ngược lại, cho $y \ge w$ với $y \in U$. Một xích tối đại đi qua $w$ và $y$ gặp $C$ tại một phần tử $c$ nào đó. Nếu $c \le w$, thì $w \in U$, điều này sai. Vậy $c > w$. Nếu $c \le y$, ta đã xong. Nếu $c > y$, thì $y \in D \cap U = C$, và $y \in C_w$ nằm dưới $y$.

Bước 2. Với $T \subseteq C$, ta có $\delta(\hat{0}, \bigwedge T) = \sum_{w \le \bigwedge T} \mu(\hat{0}, w)$ và $\delta(\bigvee T, \hat{1}) = \sum_{y \ge \bigvee T} \mu(y, \hat{1})$. Gọi $h$ là vế phải của @eq:mfl-crosscut-general. Khi đó

$$ h = \sum_{T \subseteq C} (-1)^{\lvert T \rvert} \delta \Bigl( \hat{0}, \bigwedge T \Bigr) \, \delta \Bigl( \bigvee T, \hat{1} \Bigr) = \sum_{w, y \in L} \mu(\hat{0}, w) \, \mu(y, \hat{1}) \, s(w, y) , $$

trong đó $s(w, y)$ là tổng của $(-1)^{\lvert T \rvert}$ trên các tập $T \subseteq C$ có $w \le \bigwedge T$ và $\bigvee T \le y$. Tập rỗng thỏa mãn cả hai điều kiện. Một tập $T$ khác rỗng thỏa mãn chúng khi và chỉ khi $w \le c \le y$ với mỗi $c \in T$. Vậy $s(w, y) = 1$ nếu không có $c \in C$ nào thỏa mãn $w \le c \le y$, và $s(w, y) = 0$ trong trường hợp còn lại. Các cặp $w$, $y$ chạy qua toàn bộ $L \times L$, kể cả khi $w \not\le y$.

Bước 3. Cố định $w$, và đặt $\sigma(w) = \sum_y \mu(y, \hat{1}) \, s(w, y)$. Ta dùng $\sum_{y \in L} \mu(y, \hat{1}) = \delta(\hat{0}, \hat{1}) = 0$, vì $\lvert L \rvert \ge 3$, và $\sum_{y \ge v} \mu(y, \hat{1}) = \delta(v, \hat{1})$ với mỗi $v$.

- Nếu $w \in U \setminus C$, thì không có $c \in C$ nào nằm trên $w$: một phần tử $c$ như vậy sẽ nằm trên một phần tử của $C$ nằm dưới $w$, nên bằng phần tử đó, và khi đó $w \in C$. Vậy $s(w, y) = 1$ với mọi $y$, và $\sigma(w) = 0$.
- Nếu $w \in C$, thì $w$ là phần tử duy nhất của $C$ nằm trên $w$. Vậy $s(w, y) = 1$ khi và chỉ khi $y \not\ge w$, và $\sigma(w) = 0 - \delta(w, \hat{1}) = 0$.
- Nếu $w \in Q$, thì $s(w, y) = 1$ khi $y \not\ge w$. Với $y \ge w$, Bước 1 cho $s(w, y) = 1$ khi và chỉ khi $y \in Q$. Vậy $\sigma(w) = -\delta(w, \hat{1}) + \sum_{y \in Q, \, y \ge w} \mu(y, \hat{1})$, và $\delta(w, \hat{1}) = 0$ vì $\hat{1} \notin Q$.

Bước 4. Vậy chỉ còn lại các $w \in Q$ và $y \in Q$ với $w \le y$. Vì $Q$ là một tập dưới, mỗi $w \le y$ với $y \in Q$ đều thuộc $Q$. Do đó

$$ h = \sum_{y \in Q} \mu(y, \hat{1}) \sum_{w \le y} \mu(\hat{0}, w) = \sum_{y \in Q} \mu(y, \hat{1}) \, \delta(\hat{0}, y) = \mu(\hat{0}, \hat{1}) , $$

vì $\hat{0} \in Q$.
:::

Các phép thử của `examples/D13/mobiuslat` liệt kê mọi nhát cắt ngang của mọi dàn có nhiều nhất 7 phần tử và kiểm tra @eq:mfl-crosscut-general cho từng nhát cắt ngang đó.

::: check chk:mfl-crosscuts

1. Trong $\Pi_4$, một tập gồm các nguyên tử là một tập các cặp, tức là tập cạnh của một đồ thị trên các điểm $1, 2, 3, 4$. Hội của nó bằng $\hat{1}$ khi và chỉ khi đồ thị liên thông. Số đồ thị liên thông với ba, bốn, năm và sáu cạnh lần lượt là 16, 15, 6 và 1. Tìm $\mu(\hat{0}, \hat{1})$.
2. Trong $N_5$, với các tên của @ex:mfl-pentagon-algebra, những tập nào trong các tập $\{a, b\}$, $\{b, c\}$, $\{a, c\}$ là nhát cắt ngang? Kiểm tra @eq:mfl-crosscut-general cho mỗi nhát cắt ngang trong số đó.
3. Vì sao chứng minh của @thm:mfl-crosscut cần mỗi $z \ne \hat{0}$ nằm trên một nguyên tử?
:::
