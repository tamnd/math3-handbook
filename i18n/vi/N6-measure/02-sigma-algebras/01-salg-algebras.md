---
title: Đo những tập nào
source: content/N6-measure/02-sigma-algebras/01-salg-algebras.md
source_hash: "1f4306f8"
translator: agent
reviewed_by: ""
---

Chương 1 đã chỉ ra rằng không có độ dài nào trên mọi tập con của $\mathbb{R}$ thỏa ba quy tắc của Lebesgue. Vì vậy một độ đo chỉ gán kích thước cho một số tập. Mục này hỏi họ tập nào là đủ tốt: nếu ta đo được một số tập, thì ta phải đo được thêm những tập nào nữa?

## Một trường hợp cụ thể

Hãy xem lại tập $X = \{1, 2, \dots, 8\}$ của @fig:salg-opening, chia thành ba ô $A = \{1, 2, 3\}$, $B = \{4, 5\}$ và $C = \{6, 7, 8\}$. Một người quan sát chỉ thấy ô chứa một điểm, chứ không thấy chính điểm đó. Cô ấy nói được một điểm có nằm trong $\{1, 2, 3, 4, 5\}$ hay không: điểm nằm trong đó khi ô của nó là $A$ hoặc $B$. Cô ấy không nói được điểm có nằm trong $\{1, 2\}$ hay không, vì hai điểm $2$ và $3$ nằm trong cùng một ô. Các tập mà cô ấy quyết định được là các hợp của các ô. Có $2^3 = 8$ tập như vậy, mỗi tập ứng với một cách chọn ô:
$$ \emptyset, \quad A, \quad B, \quad C, \quad A \cup B, \quad A \cup C, \quad B \cup C, \quad X . $$
Hình bên phải của @fig:salg-opening vẽ các tập này, với một đoạn nối từ mỗi tập lên mỗi tập có thêm một ô.

Họ này chứa $X$. Phần bù của một hợp các ô là hợp của các ô còn lại, và một hợp của các hợp các ô là một hợp các ô. Nói bằng lời: nếu người quan sát quyết định được $E$ và $F$, thì cô ấy quyết định được $E^c$ và $E \cup F$. Đó là các quy tắc của định nghĩa tiếp theo.

## Đại số và σ-đại số

Cho $X$ là một tập. Với $E \subseteq X$ ta viết $E^c = X \setminus E$ cho phần bù của $E$ trong $X$.

::: definition def:salg-algebra (Đại số tập hợp)
Một họ $\mathcal{A}$ các tập con của một tập $X$ là một **đại số tập hợp** trên $X$ nếu

1. $X \in \mathcal{A}$;
2. $E^c \in \mathcal{A}$ mỗi khi $E \in \mathcal{A}$;
3. $E \cup F \in \mathcal{A}$ mỗi khi $E, F \in \mathcal{A}$.
:::

Từ ba quy tắc này suy ra các quy tắc khác. Tập rỗng $\emptyset = X^c$ thuộc $\mathcal{A}$. Bằng quy nạp, một hợp hữu hạn $E_1 \cup \dots \cup E_n$ của các phần tử là một phần tử. Theo các luật De Morgan, $E \cap F = (E^c \cup F^c)^c$, nên các giao hữu hạn là phần tử, và $E \setminus F = E \cap F^c$ cũng vậy.

Các giới hạn của Chương 1 cần nhiều hơn thế. Tập $\{f > 0\}$ của một giới hạn $f = \lim f_n$ được dựng từ đếm được các tập $\{f_n > t\}$, và các tổng Lebesgue của một hàm cần các tập mức của nó ở đếm được các mức. Vì vậy ta đòi hỏi các hợp đếm được.

::: definition def:salg-sigma-algebra (σ-đại số)
Một họ $\mathcal{A}$ các tập con của một tập $X$ là một **σ-đại số** trên $X$ nếu

1. $X \in \mathcal{A}$;
2. $E^c \in \mathcal{A}$ mỗi khi $E \in \mathcal{A}$;
3. $\bigcup_{n=1}^\infty E_n \in \mathcal{A}$ mỗi khi $E_1, E_2, \dots \in \mathcal{A}$.

Khi đó cặp $(X, \mathcal{A})$ là một **không gian đo được**, và các phần tử của $\mathcal{A}$ là các **tập đo được** của $(X, \mathcal{A})$.
:::

Chữ σ là viết tắt của "sum" (tổng), từ cũ chỉ phép hợp, như chữ $\sigma$ trong $\sum$. Một σ-đại số là một đại số: lấy $E_1 = E$, $E_2 = F$ và $E_n = \emptyset$ với $n \ge 3$. Một giao đếm được là một phần tử, vì $\bigcap_n E_n = \left(\bigcup_n E_n^c\right)^c$. Một đại số hữu hạn là một σ-đại số, vì một dãy các phần tử của nó chỉ nhận hữu hạn giá trị, nên hợp của dãy là một hợp hữu hạn.

Các hợp và giao đếm được cho ta những tập mà các giới hạn cần đến. Đây là một tập mà các chương sau sẽ dùng. Cho $E_1, E_2, \dots$ đo được. Một điểm $x$ nằm trong vô hạn tập $E_n$ khi và chỉ khi với mỗi $n$ có một $k \ge n$ sao cho $x \in E_k$. Vì vậy
$$ \{x : x \in E_k \text{ với vô hạn } k\} = \bigcap_{n=1}^\infty \bigcup_{k=n}^\infty E_k , $$
và tập này đo được. Tập $\bigcup_n \bigcap_{k \ge n} E_k$ gồm các điểm nằm trong mọi $E_k$ kể từ một chỉ số nào đó trở đi cũng đo được.

## Ví dụ

::: example ex:salg-examples (Bốn σ-đại số)
Cho $X$ là một tập.

1. [[power-set|Tập lũy thừa]] $\mathcal{P}(X)$, họ mọi tập con của $X$, là một σ-đại số. Đó là σ-đại số lớn nhất trên $X$.
2. Họ $\{\emptyset, X\}$ là một σ-đại số, σ-đại số nhỏ nhất trên $X$.
3. Cho $X$ là hợp rời nhau của đếm được các ô $P_1, P_2, \dots$. Các hợp $\bigcup_{i \in I} P_i$, mỗi hợp ứng với một tập chỉ số $I$, lập thành một σ-đại số. Phần bù của một hợp như thế là hợp trên các chỉ số còn lại, và một hợp của các hợp như thế là hợp trên hợp của các tập chỉ số. Họ của @fig:salg-opening là trường hợp ba ô.
4. Họ các tập $E \subseteq X$ sao cho $E$ hoặc $E^c$ là [[countable-set|đếm được]] là một σ-đại số. Họ này chứa $X$, vì phần bù $\emptyset$ của $X$ đếm được, và họ đóng với phép lấy phần bù, vì quy tắc là như nhau đối với $E$ và $E^c$. Cho $E_1, E_2, \dots$ là các phần tử. Nếu tất cả đều đếm được thì hợp của chúng cũng đếm được (@prop:card-countable-union). Nếu có một $E_m^c$ đếm được thì $\left(\bigcup_n E_n\right)^c \subseteq E_m^c$ đếm được.
:::

Khi $X$ đếm được, họ thứ tư là tập lũy thừa. Khi $X = \mathbb{R}$ thì họ này nhỏ hơn nhiều: đoạn $[0, 1]$ không thuộc họ, vì cả $[0, 1]$ lẫn phần bù của nó đều không đếm được.

Bây giờ là một đại số không phải là σ-đại số. Cho $X = (0, 1]$, và cho $\mathcal{E}$ là họ các hợp hữu hạn của các khoảng $(a, b]$ với $0 \le a \le b \le 1$, trong đó $(a, a] = \emptyset$.

::: proposition prop:salg-intervals-algebra (Các hợp hữu hạn của khoảng)
Họ $\mathcal{E}$ là một đại số trên $(0, 1]$. Nó không phải là một σ-đại số.
:::

::: proof
Tập $(0, 1]$ thuộc $\mathcal{E}$, và các hợp hữu hạn của các phần tử là các hợp hữu hạn của khoảng. Giao của hai khoảng $(a, b]$ và $(c, d]$ là khoảng $(\max(a, c), \min(b, d)]$, hoặc là tập rỗng, nên giao của hai phần tử của $\mathcal{E}$ lại là một hợp hữu hạn của khoảng. Phần bù của $(a, b]$ là $(0, a] \cup (b, 1]$, một phần tử. Vì vậy phần bù của $(a_1, b_1] \cup \dots \cup (a_n, b_n]$ là giao của $n$ phần tử, một phần tử. Do đó $\mathcal{E}$ là một đại số.

Với $k \ge 1$ đặt $E_k = \left(\frac1{2k+1}, \frac1{2k}\right]$. Các khoảng này rời nhau, và giữa $E_{k+1}$ và $E_k$ là khe $\left(\frac1{2k+2}, \frac1{2k+1}\right]$, như trong @fig:salg-not-sigma. Giả sử $U = \bigcup_k E_k$ là hợp của $n$ khoảng $I_1, \dots, I_n$. Mỗi $I_j$ nằm trong $U$ nên không gặp khe nào, vì vậy mỗi $I_j$ nằm trong một $E_k$. Khi đó $n$ khoảng gặp nhiều nhất $n$ tập $E_k$, và chúng không phủ $U$. Do đó $U \notin \mathcal{E}$.
:::

::: figure fig:salg-not-sigma {fig=n6-salg-not-sigma width=0.9}
Các hợp $E_1 \cup \dots \cup E_n$ của các khoảng $E_k = \left(\frac1{2k+1}, \frac1{2k}\right]$ với $n = 1, 2, 3, 6$, và ở dưới cùng là hợp của tất cả các khoảng đó. Mỗi hợp hữu hạn là một phần tử của đại số $\mathcal{E}$. Hợp toàn bộ có vô hạn mảnh dồn về $0$, và không có danh sách hữu hạn khoảng nào cho ra nó.
:::

Vì vậy tính cộng tính đếm được, quy tắc mà các giới hạn cần đến, thậm chí không phát biểu được cho mọi dãy trong $\mathcal{E}$. Chương 3 mở rộng độ dài từ $\mathcal{E}$ lên một σ-đại số. Mục tiếp theo tìm σ-đại số nhỏ nhất chứa một họ cho trước, chẳng hạn $\mathcal{E}$.

::: check chk:salg-algebras
1. Cho $X = \{1, 2, 3, 4\}$. Họ $\{\emptyset, \{1\}, \{2, 3, 4\}, X\}$ có phải là một đại số không? Họ $\{\emptyset, \{1\}, \{2\}, X\}$ thì sao?
2. Chứng minh rằng một đại số $\mathcal{A}$ là một σ-đại số nếu nó đóng với hợp của các dãy tăng $E_1 \subseteq E_2 \subseteq \dots$.
3. Cho $X = \mathbb{N}$. Họ các tập hữu hạn và phần bù của chúng có phải là một đại số không? Có phải là một σ-đại số không?
:::
