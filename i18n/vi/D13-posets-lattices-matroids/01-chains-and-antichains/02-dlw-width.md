---
title: "Độ rộng, chiều cao và phủ"
source: content/D13-posets-lattices-matroids/01-chains-and-antichains/02-dlw-width.md
source_hash: "a61946a4"
translator: agent
reviewed_by: ""
---

Mục này đặt tên cho hai con số của @sec:dlw-opening và cho hai loại phủ. Sau đó mục này chứng minh nửa dễ của cả hai định lý: mỗi phủ cho một cận, vì một xích và một phản xích có chung nhiều nhất một phần tử.

Cho $P$ là một tập sắp thứ tự. Nhắc lại từ D2 rằng một [[poset-chain|xích]] của $P$ là một tập con trong đó hai phần tử bất kỳ so sánh được (@def:mob-chain). Một [[antichain|phản xích]] là một tập con trong đó không có hai phần tử khác nhau nào so sánh được (@def:mob-antichain). Tập rỗng và mỗi tập một phần tử vừa là xích vừa là phản xích. Một tập con của một xích là một xích, và một tập con của một phản xích là một phản xích. Ta viết $x < y$ khi $x \le y$ và $x \ne y$.

::: definition def:dlw-width (Độ rộng và chiều cao) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. **Độ rộng** $w(P)$ là số phần tử lớn nhất của một phản xích của $P$. **Chiều cao** $h(P)$ là số phần tử lớn nhất của một xích của $P$. Một phản xích có $w(P)$ phần tử là một *phản xích cực đại*, và một xích có $h(P)$ phần tử là một *xích dài nhất*.
:::

Tập sắp thứ tự rỗng có $w = h = 0$, và mỗi tập sắp thứ tự khác rỗng có $w \ge 1$ và $h \ge 1$. Một xích có $n$ phần tử có độ rộng $1$ và chiều cao $n$. Một phản xích có $n$ phần tử có độ rộng $n$ và chiều cao $1$. Với các số từ 1 đến 10, @sec:dlw-opening đã tìm được một phản xích có năm phần tử và một xích có bốn phần tử. Các phủ ở đó, cùng với @prop:dlw-easy dưới đây, chỉ ra rằng không có xích hay phản xích nào lớn hơn. Vậy $w = 5$ và $h = 4$.

Chiều cao đếm số phần tử, không đếm số bước. D2 gán cho một xích có $k + 1$ phần tử độ dài $k$, là số bước từ phần tử nhỏ nhất đến phần tử lớn nhất của nó. Vậy một tập sắp thứ tự khác rỗng có chiều cao $h$ có một xích dài nhất với độ dài $h - 1$. Các sách khác gọi độ dài của một xích dài nhất là chiều cao. Trong cuốn sách này, $h(P)$ luôn đếm số phần tử.

Nếu $P$ là hợp rời của hai tập sắp thứ tự $Q$ và $R$, và không phần tử nào của $Q$ so sánh được với một phần tử của $R$, thì $w(P) = w(Q) + w(R)$ và $h(P) = \max(h(Q), h(R))$. Một phản xích của $P$ gồm một phản xích của $Q$ cùng với một phản xích của $R$, còn một xích của $P$ nằm trong $Q$ hoặc trong $R$.

::: definition def:dlw-cover (Phủ bằng xích và phủ bằng phản xích) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. Một *phủ bằng xích* của $P$ là một họ các xích $C_1, \dots, C_k$ của $P$ với $C_1 \cup \dots \cup C_k = P$. Nó là một **phân hoạch thành xích** nếu thêm vào đó các thành viên của nó khác rỗng và đôi một rời nhau. *Phủ bằng phản xích* và *phân hoạch thành phản xích* được định nghĩa theo cùng cách, với phản xích thay cho xích. Số $k$ là kích thước của phủ.
:::

Trong một phủ, một phần tử có thể nằm trong hai thành viên. Các xích $\{1, 2, 4, 8\}$, $\{1, 3, 6\}$, $\{1, 5, 10\}$, $\{7\}$, $\{9\}$ phủ các số từ 1 đến 10, và số $1$ nằm trong ba xích. Một số chứng minh cần một phân hoạch. Mệnh đề tiếp theo đổi một phủ thành một phân hoạch mà không có thêm thành viên.

::: proposition prop:dlw-partition (Từ phủ đến phân hoạch) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Cho $C_1, \dots, C_k$ là một phủ bằng xích của một tập sắp thứ tự hữu hạn $P$. Đặt $D_i = C_i \setminus (C_1 \cup \dots \cup C_{i-1})$ với $i = 1, \dots, k$. Khi đó các tập $D_i$ khác rỗng lập thành một phân hoạch của $P$ thành nhiều nhất $k$ xích. Điều tương tự đúng cho các phủ bằng phản xích.
:::

::: proof
Mỗi $D_i$ là một tập con của xích $C_i$, nên nó là một xích. Cho $x \in P$, và gọi $i$ là chỉ số nhỏ nhất với $x \in C_i$. Khi đó $x \in D_i$, và $x \notin D_j$ với $j \ne i$: với $j < i$ là do $x \notin C_j$, còn với $j > i$ là do $x \in C_i$ bị loại khỏi $D_j$. Vậy mỗi phần tử nằm trong đúng một tập $D_i$. Ta bỏ các tập $D_i$ rỗng, và còn lại nhiều nhất $k$ tập. Với các phản xích, chứng minh giống như vậy, vì một tập con của một phản xích là một phản xích.
:::

Vậy kích thước nhỏ nhất của một phủ bằng xích là kích thước nhỏ nhất của một phân hoạch thành xích, và điều tương tự đúng cho các phản xích. Quy tắc này đổi phủ ở trên thành phân hoạch @eq:dlw-five-chains.

::: pitfall pit:dlw-two-covers (Hai nghĩa của từ phủ)
Từ *phủ* có hai nghĩa trong cuốn sách này. Một phần tử $y$ phủ $x$, viết là $x \lessdot y$, khi $x < y$ và không có phần tử $z$ nào thỏa mãn $x < z < y$; các đoạn thẳng của một biểu đồ Hasse, như trong @fig:dlw-ten, biểu thị quan hệ này. Một phủ của $P$ là một họ tập con có hợp bằng $P$, như trong @def:dlw-cover. Xích $\{1, 2, 4, 8\}$ đi theo các đoạn thẳng của biểu đồ, nhưng $\{1, 8\}$ cũng là một xích, và $8$ không phủ $1$. Một xích của một phủ bằng xích không nhất thiết đi theo các đoạn thẳng.
:::

::: proposition prop:dlw-easy (Một xích gặp một phản xích nhiều nhất một lần) {lean="none: planned for Math3/D13/Ch01Dilworth.lean; see @exr:dlw-lean-easy"}
Cho $C$ là một xích và $A$ là một phản xích của một tập sắp thứ tự $P$. Khi đó $\lvert C \cap A \rvert \le 1$. Vậy với một tập sắp thứ tự hữu hạn $P$:

1. nếu $P$ có một phủ bằng xích với kích thước $k$, thì $w(P) \le k$;
2. nếu $P$ có một phủ bằng phản xích với kích thước $k$, thì $h(P) \le k$.
:::

::: proof
Nếu $C \cap A$ chứa hai phần tử khác nhau $x$ và $y$, thì $x$ và $y$ so sánh được, vì cả hai thuộc $C$, và không so sánh được, vì cả hai thuộc $A$. Vậy $\lvert C \cap A \rvert \le 1$.

Với khẳng định thứ nhất, cho $C_1, \dots, C_k$ là một phủ bằng xích và $A$ là một phản xích. Mỗi phần tử của $A$ nằm trong một $C_i$ nào đó, nên
$$ \lvert A \rvert \le \lvert A \cap C_1 \rvert + \dots + \lvert A \cap C_k \rvert \le k . $$
Điều này đúng với mỗi phản xích, kể cả khi các $C_i$ có phần chung, nên $w(P) \le k$. Khẳng định thứ hai có cùng chứng minh, với vai trò của xích và phản xích đổi cho nhau.
:::

Vậy một phủ bằng xích với kích thước $k$ và một phản xích có $k$ phần tử cùng nhau chứng minh rằng $w(P) = k$ và rằng không có phủ bằng xích nào có ít hơn $k$ thành viên. Theo cùng cách, một phủ bằng phản xích với kích thước $k$ và một xích có $k$ phần tử chứng minh rằng $h(P) = k$. @sec:dlw-opening đã dùng đúng hai lập luận này. Tập sắp thứ tự rỗng cũng phù hợp: họ rỗng là một phủ có kích thước $0$, và $w = h = 0$.

::: example ex:dlw-chain-of-four (Hai trường hợp cực đoan)
Cho $P$ là một xích có bốn phần tử. Một xích phủ được $P$, và mỗi phản xích khác rỗng có một phần tử, nên $w(P) = 1$. Một phủ bằng phản xích cần bốn phản xích, mỗi phần tử một phản xích, và chính $P$ là một xích có bốn phần tử, nên $h(P) = 4$. Với một phản xích có bốn phần tử, các vai trò đổi cho nhau: $w = 4$ và $h = 1$.
:::

::: check chk:dlw-width

1. Cho $P$ là hợp rời của một xích có ba phần tử và hai điểm đơn lẻ. Tìm $w(P)$ và $h(P)$, và với mỗi giá trị hãy cho một phủ cùng với một xích hoặc một phản xích.
2. Một tập sắp thứ tự có một phủ bằng xích với kích thước 6. Phát biểu nào suy ra được: $w(P) \le 6$ hay $w(P) \ge 6$?
3. Áp dụng quy tắc của @prop:dlw-partition cho phủ $\{1, 5, 10\}$, $\{1, 2, 4, 8\}$, $\{1, 3, 6\}$, $\{7\}$, $\{9\}$, theo thứ tự này.
:::
