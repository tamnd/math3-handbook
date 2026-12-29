---
title: "Mười lăm phân hoạch"
source: content/D13-posets-lattices-matroids/09-geometric-lattices/01-glt-opening.md
source_hash: "9e81832d"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với hai danh sách, mỗi danh sách gồm mười lăm đối tượng. Danh sách thứ nhất gồm các phẳng của matroid của đồ thị đầy đủ $K_4$, mà Chương 8 đã tìm ra. Danh sách thứ hai gồm các phân hoạch của tập $\{1, 2, 3, 4\}$, mà D2 sắp thứ tự theo quan hệ mịn hơn. Ở từng hạng, hai danh sách có cùng số phần tử. Mục này tìm lý do, và phần còn lại của chương tìm các luật mà mọi thứ tự của các phẳng tuân theo.

## Các phẳng của $K_4$

Cho $M(K_4)$ là matroid chu trình của $K_4$, với các đỉnh $1, 2, 3, 4$ và sáu cạnh $12, 13, 14, 23, 24, 34$. Theo @eq:mtd-graph-rank, một tập cạnh $A$ có hạng $r(A) = 4 - c(A)$, trong đó $c(A)$ là số thành phần liên thông của đồ thị $(V, A)$ với $V = \{1, 2, 3, 4\}$. Một [[matroid-flat|phẳng]] là một tập $F$ có $\operatorname{cl}(F) = F$: mỗi cạnh nằm ngoài $F$ đều làm tăng hạng (@def:mtd-flat). @ex:mtd-k4-flats liệt kê các phẳng theo hạng.

- Hạng 0: tập rỗng.
- Hạng 1: sáu tập có một cạnh.
- Hạng 2: bốn tam giác, chẳng hạn $\{12, 13, 23\}$, và ba cặp cạnh đối nhau $\{12, 34\}$, $\{13, 24\}$ và $\{14, 23\}$.
- Hạng 3: tập gồm cả sáu cạnh.

Vậy số phẳng có hạng $0, 1, 2, 3$ lần lượt là $1, 6, 7, 1$, tổng cộng mười lăm phẳng. Một tập gồm hai cạnh có chung một đầu mút, chẳng hạn $\{12, 23\}$, không phải là một phẳng. Cạnh $13$ khép kín chu trình $12, 23, 13$, nên nó không làm tăng hạng, và $13 \in \operatorname{cl}(\{12, 23\})$.

## Các phân hoạch của một tập có bốn phần tử

Một phân hoạch của tập $\{1, 2, 3, 4\}$ là một tập gồm các khối khác rỗng, đôi một rời nhau, có hợp bằng $\{1, 2, 3, 4\}$. Ta viết $12|34$ cho phân hoạch có các khối $\{1, 2\}$ và $\{3, 4\}$, và $1|2|3|4$ cho phân hoạch thành các điểm riêng lẻ. [[partition-lattice|Dàn phân hoạch]] $\Pi_4$ sắp thứ tự các phân hoạch theo quan hệ mịn hơn (@def:mob-partition-lattice), và một phân hoạch có $k$ khối thì có hạng $4 - k$ (@sec:dml-semimodular). Các phân hoạch theo hạng như sau.

- Hạng 0: phân hoạch $1|2|3|4$.
- Hạng 1: sáu phân hoạch có một khối gồm hai điểm, chẳng hạn $12|3|4$.
- Hạng 2: bốn phân hoạch như $123|4$ và ba phân hoạch $12|34$, $13|24$, $14|23$.
- Hạng 3: phân hoạch $1234$ có một khối.

Một lần nữa, số phần tử có hạng $0, 1, 2, 3$ lần lượt là $1, 6, 7, 1$. Tổng $15$ là số Bell $B_4$ (@def:bell-number).

## Phân hoạch nào đi với phẳng nào?

Cho mỗi tập cạnh $F$ tương ứng với phân hoạch $\pi(F)$ của $V$ thành các thành phần liên thông của đồ thị $(V, F)$. Khi đó $\pi(F)$ có $c(F)$ khối, nên hạng $4 - c(F)$ của nó bằng hạng $r(F)$. Tam giác $\{12, 13, 23\}$ tương ứng với $123|4$, và cặp $\{12, 34\}$ tương ứng với $12|34$. Theo chiều ngược lại, cho mỗi phân hoạch $\sigma$ tương ứng với tập $E(\sigma)$ gồm các cạnh có hai đầu mút nằm trong cùng một khối của $\sigma$. @fig:glt-partitions cho thấy các phẳng hạng 1 và hạng 2 cùng với các phân hoạch của chúng.

Trên các phẳng, hai ánh xạ này là ngược của nhau. Thứ nhất, $E(\sigma)$ là một phẳng với mọi phân hoạch $\sigma$. Một cạnh $uv$ nằm ngoài $E(\sigma)$ nối hai khối của $\sigma$. Mỗi khối liên thông trong $(V, E(\sigma))$, nên hai khối này là hai thành phần liên thông, và cạnh $uv$ nối chúng. Khi đó $c$ giảm đi một và hạng tăng thêm một. Các thành phần liên thông của $(V, E(\sigma))$ là các khối của $\sigma$, nên $\pi(E(\sigma)) = \sigma$.

Thứ hai, $E(\pi(F)) = F$ với mọi phẳng $F$. Mỗi cạnh của $F$ có hai đầu mút nằm trong cùng một thành phần liên thông, nên $F \subseteq E(\pi(F))$. Ngược lại, cho $uv$ là một cạnh mà $u$ và $v$ nằm trong cùng một thành phần liên thông của $(V, F)$. Khi đó có một đường đi gồm các cạnh của $F$ đi từ $u$ đến $v$. Giả sử $uv \notin F$. Khi đó đường đi này cùng với $uv$ tạo thành một chu trình, nên $uv$ không làm tăng hạng, và $uv \in \operatorname{cl}(F) = F$. Đây là một mâu thuẫn, nên $uv \in F$.

Cả hai ánh xạ đều bảo toàn thứ tự. Nếu $F \subseteq G$, thì mỗi thành phần liên thông của $(V, F)$ nằm trong một thành phần liên thông của $(V, G)$, nên $\pi(F) \le \pi(G)$. Nếu $\sigma \le \tau$, thì mỗi khối của $\sigma$ nằm trong một khối của $\tau$, nên $E(\sigma) \subseteq E(\tau)$. Do đó các phẳng của $M(K_4)$, sắp theo quan hệ bao hàm, lập thành một tập sắp thứ tự đẳng cấu với $\Pi_4$. Lập luận này không cần đến việc có bốn đỉnh, và @sec:glt-examples làm điều tương tự cho mọi đồ thị.

Một tập cạnh không phải là phẳng cũng có một phân hoạch. Tập $\{12, 23\}$ tương ứng với $123|4$, cùng phân hoạch với bao đóng $\{12, 13, 23\}$ của nó. Nhiều tập cạnh có chung một phân hoạch, và phẳng là tập lớn nhất trong số đó.

## Điều chung của hai thứ tự

Hai luật đúng trong cả hai thứ tự. Thứ nhất, mỗi phần tử là hội của các phần tử có hạng 1. Một phẳng là hội của các phẳng $\{e\}$ với $e$ chạy qua các cạnh của nó, và một phân hoạch là hội của các phân hoạch gộp hai điểm của cùng một khối. Thứ hai, hạng thỏa mãn bất đẳng thức $\rho(x) + \rho(y) \ge \rho(x \vee y) + \rho(x \wedge y)$ của @thm:dml-semimodular. @prop:dml-partitions chứng minh bất đẳng thức này cho $\Pi_n$, và @fig:dml-partitions cho thấy dấu bất đẳng thức có thể là ngặt. @sec:glt-flats chỉ ra rằng hai luật này mô tả chính xác các thứ tự của các phẳng.

Các số trong hai thứ tự này cũng khớp với các cách tô màu của $K_4$. Số cách tô màu đúng của $K_4$ bằng $t$ màu là $t(t - 1)(t - 2)(t - 3)$. Chia cho $t$, ta được
$$ (t - 1)(t - 2)(t - 3) = t^3 - 6 t^2 + 11 t - 6 . $$ {#eq:glt-k4-poly}
Ở đây $6$ là số phẳng có hạng 1, và $-6 = \mu(\hat{0}, \hat{1})$ trong $\Pi_4$ (@thm:mob-partition-lattice). @sec:glt-characteristic giải thích mỗi hệ số như một tổng các giá trị Möbius, và @sec:glt-broken-circuits đếm hệ số đó bằng các tập cạnh.

::: check chk:glt-opening

1. Phân hoạch nào tương ứng với phẳng $\{13, 24\}$, và phẳng nào tương ứng với $14|2|3$?
2. Tìm bao đóng của $\{12, 13, 24\}$, và phân hoạch thành các thành phần liên thông của nó.
3. Tìm mọi tập cạnh có phân hoạch là $123|4$. Những tập nào trong số đó là phẳng?
:::
