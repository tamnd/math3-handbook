---
title: Tập bắc cầu và các số tự nhiên von Neumann
source: content/F3-set-theory/02-relations-naturals/04-zrel-von-neumann.md
source_hash: "4841cd5d"
translator: agent
reviewed_by: ""
---

F1, Chương 11, đã chỉ ra rằng toàn bộ số học suy ra từ một hệ Peano, tức là một tập có một điểm xuất phát và một hàm kế tiếp tuân theo ba tiên đề (@def:peano-system). F1 cũng nói rằng lý thuyết tập hợp dựng được một hệ như vậy từ tiên đề vô hạn. Mục này dựng hệ đó. Điểm xuất phát là $\emptyset$, và phép kế tiếp là phép toán $S$ của Mục 1.5.

## Phép kế tiếp và các số tự nhiên đầu tiên

::: definition def:zrel-successor (Phép kế tiếp)
*Số kế tiếp* của một tập $x$ là tập $S(x) = x \cup \{x\}$.
:::

::: lean def:zrel-successor
:::

$S(x)$ là một tập theo tiên đề cặp và tiên đề hợp. Các phần tử của nó là các phần tử của $x$ và chính $x$. Bắt đầu từ $\emptyset$, ta đặt tên cho các tập mà $S$ tạo ra:
$$ 0 = \emptyset, \quad 1 = S(0) = \{0\}, \quad 2 = S(1) = \{0, 1\}, \quad 3 = S(2) = \{0, 1, 2\}, \quad 4 = S(3) = \{0, 1, 2, 3\} . $$
Đây là các tập của @fig:zrel-opening. Trong mỗi trường hợp, số $n$ là một tập có $n$ phần tử, và các phần tử của nó là các số đứng trước nó. Vậy $n + 1 = S(n) = n \cup \{n\}$ thêm một phần tử, chính là $n$. Cách chọn này là của von Neumann, và Chương 3 mở rộng nó cho mọi số thứ tự.

Các tập $0, 1, 2, \dots$ có một tính chất mà phần lớn các tập không có. Mỗi phần tử của $3$ cũng là một tập con của $3$: $0 = \emptyset \subseteq 3$, $1 = \{0\} \subseteq 3$ và $2 = \{0, 1\} \subseteq 3$.

## Tập bắc cầu

::: definition def:zrel-transitive (Tập bắc cầu)
Một tập $x$ là một **tập bắc cầu** nếu mỗi phần tử của một phần tử của $x$ là một phần tử của $x$: nếu $z \in y$ và $y \in x$ thì $z \in x$.
:::

::: lean def:zrel-transitive
:::

Cái tên đến từ quan hệ $\in$: trên các phần tử của một tập bắc cầu, $z \in y \in x$ cho $z \in x$, một dạng yếu của tính bắc cầu trong F1 (@def:transitive). Hai dạng khác của định nghĩa cũng có ích. Một tập $x$ là bắc cầu khi và chỉ khi mỗi phần tử của $x$ là một tập con của $x$, và khi và chỉ khi $\bigcup x \subseteq x$. Cả hai đều nói lại rằng các phần tử của các phần tử của $x$ nằm trong $x$.

Trong các hình vẽ quan hệ thuộc của Chương 1, một tập là bắc cầu khi không có mũi tên nào từ bên ngoài đi vào nó: nếu $z \in y$ và $y$ nằm trong tập, thì $z$ cũng nằm trong tập. @fig:zrel-transitive cho thấy mỗi loại một tập.

::: figure fig:zrel-transitive {fig=f3-zrel-transitive width=0.9}
Các mũi tên thuộc: một mũi tên từ $u$ tới $v$ nghĩa là $u \in v$. Trái: tập $3 = \{0, 1, 2\}$ với mọi mũi tên giữa các phần tử của nó. Mỗi mũi tên đều bắt đầu bên trong hộp, nên $3$ là bắc cầu. Phải: tập $y = \{1, \{1\}\}$. Phần tử $1 = \{0\}$ của nó có phần tử $0$, mà $0$ không nằm trong $y$, nên có một mũi tên từ bên ngoài đi vào và $y$ không bắc cầu.
:::

::: example ex:zrel-transitive-sets (Bắc cầu hay không)
1. $\emptyset$ là bắc cầu: nó không có phần tử nào, nên điều kiện đúng.
2. $\{\emptyset\}$ và $\{\emptyset, \{\emptyset\}\}$ là bắc cầu, ta kiểm tra từng phần tử.
3. $\{\{\emptyset\}\}$ không bắc cầu: $\emptyset \in \{\emptyset\} \in \{\{\emptyset\}\}$, nhưng $\emptyset \notin \{\{\emptyset\}\}$.
4. $\{\emptyset, \{\{\emptyset\}\}\}$ không bắc cầu, vì phần tử $\{\{\emptyset\}\}$ của nó có phần tử $\{\emptyset\}$, mà phần tử này bị thiếu.
:::

Phép kế tiếp giữ tính chất này. Nếu $x$ bắc cầu và $z \in y \in S(x)$, thì $y \in x$ hoặc $y = x$. Trong trường hợp thứ nhất $z \in x$ vì $x$ bắc cầu, và trong trường hợp thứ hai $z \in x$ trực tiếp. Cả hai lần đều có $z \in x \subseteq S(x)$. Vậy $S(x)$ bắc cầu.

## Tập các số tự nhiên

Các số tự nhiên $0, 1, 2, \dots$ là các tập mà ta đi tới được từ $\emptyset$ bằng $S$. Để gom chúng vào một tập, ta dùng các tập quy nạp của Mục 1.5 (@def:zfc-inductive): các tập chứa $\emptyset$ và đóng với $S$. Tiên đề vô hạn nói rằng có một tập như vậy. Một tập quy nạp chứa mọi số tự nhiên, và nó cũng có thể chứa các tập khác. Các số tự nhiên là các tập nằm trong mọi tập quy nạp.

::: definition def:zrel-omega (Tập omega)
Tập $\omega$ là giao của mọi tập quy nạp:
$$ \omega = \{x \in I : x \in J \text{ với mọi tập quy nạp } J\} , $$
trong đó $I$ là một tập quy nạp bất kỳ. Các phần tử của nó là các **số tự nhiên von Neumann**, hay *số tự nhiên*.
:::

::: lean def:zrel-omega
:::

Tập này không phụ thuộc vào $I$: với hai tập quy nạp $I$ và $I'$, cả hai cách viết đều cho tập các $x$ nằm trong mọi tập quy nạp. @fig:zrel-omega-inductive cho thấy ý tưởng. Mỗi tập quy nạp chứa xích $0, 1, 2, \dots$ và có thể còn nhiều hơn, và phần chung của tất cả chúng là xích đó.

::: figure fig:zrel-omega-inductive {fig=f3-zrel-omega-inductive width=0.9}
Ba tập quy nạp $I_1$, $I_2$ và $I_3$. Mỗi tập chứa xích $0, 1, 2, \dots$ và một số tập khác, tô màu xám. Dải tô đậm, nơi tất cả chúng chồng lên nhau, chỉ chứa xích đó. Giao của mọi tập quy nạp là $\omega$.
:::

Ta cần hai sự kiện về $\omega$. Thứ nhất, $\omega$ là tập quy nạp. Tập $\emptyset$ nằm trong mọi tập quy nạp, nên $\emptyset \in \omega$. Nếu $n \in \omega$ thì $n$ nằm trong mọi tập quy nạp $J$, nên $S(n) \in J$ với mọi $J$, và $S(n) \in \omega$. Thứ hai, $\omega \subseteq J$ với mọi tập quy nạp $J$, theo định nghĩa. Vậy $\omega$ là tập quy nạp nhỏ nhất. Sự kiện thứ hai chính là nguyên lý quy nạp được ngụy trang, và Mục 2.5 phát biểu nó thành một định lý.

::: proposition prop:zrel-nat-transitive (Các số tự nhiên là bắc cầu)
Mỗi số tự nhiên là một tập bắc cầu, và $\omega$ là một tập bắc cầu.
:::

::: proof
Đặt $T = \{n \in \omega : n \text{ bắc cầu}\}$. Khi đó $0 = \emptyset \in T$, và nếu $n \in T$ thì $S(n)$ bắc cầu, như đã chỉ ra ở trên, nên $S(n) \in T$. Vậy $T$ là tập quy nạp, và $\omega \subseteq T$. Do đó $T = \omega$, và mỗi số tự nhiên đều bắc cầu.

Với $\omega$, đặt $U = \{n \in \omega : n \subseteq \omega\}$. Khi đó $\emptyset \in U$. Nếu $n \in U$ thì $n \subseteq \omega$ và $n \in \omega$, nên $S(n) = n \cup \{n\} \subseteq \omega$, và $S(n) \in U$. Vậy $U$ là tập quy nạp và $U = \omega$. Mỗi phần tử của $\omega$ là một tập con của $\omega$, nên $\omega$ bắc cầu.
:::

::: lean prop:zrel-nat-transitive
:::

Vậy mỗi phần tử của một số tự nhiên là một số tự nhiên. Trong Mục 2.6 ta chứng minh rằng các phần tử của $n$ đúng là các số tự nhiên nhỏ hơn $n$.

## Số tự nhiên như những mã

Mỗi số tự nhiên là hữu hạn di truyền, nên nó có một mã theo nghĩa của Mục 1.7. Phép kế tiếp thêm một phần tử $n$, có mã $c(n)$, nên
$$ c(S(n)) = c(n) + 2^{c(n)} . $$
Mã của $0, 1, 2, 3, 4$ là $0$, $1$, $3$, $11$ và $2059$, còn mã của $5$ là $2059 + 2^{2059}$, một số có 620 chữ số.

::: algorithm alg:zrel-nat (Số tự nhiên n dưới dạng mã)
1. đặt $c = 0$, mã của $\emptyset$
2. lặp $n$ lần: đặt bit $c$ của $c$ bằng 1, tức là cộng thêm $2^c$
3. trả về $c$
:::

```go file=examples/F3/hfset/hfset.go region=nat
c := new(big.Int) // the code of 0 = ∅
for i := 0; i < n; i++ {
    pos := int(c.Int64()) // the code of i, a bit position
    c.SetBit(c, pos, 1)   // i ∪ {i}: add 2^code(i)
}
return c
```

Các phép thử kiểm tra rằng mã của $n + 1$ là $c(n) + 2^{c(n)}$ với $n \le 4$, và các phần tử của $n$ giải mã thành $0, \dots, n - 1$. Chúng cũng kiểm tra rằng mã của $0$ tới $3$ qua phép thử `Transitive`, còn mã 2 của $\{\{\emptyset\}\}$ thì không qua.

::: check chk:zrel-von-neumann
1. Hãy viết $3$ chỉ bằng dấu ngoặc nhọn và $\emptyset$, và kiểm tra rằng nó có ba phần tử.
2. $\{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$ có bắc cầu không? Nó có phải là một số tự nhiên không?
3. Chứng tỏ rằng $\bigcup S(n) = n$ với mỗi số tự nhiên $n$.
:::
