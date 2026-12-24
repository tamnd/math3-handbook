---
title: "Bốn đỉnh, mỗi lần ba đỉnh"
source: content/D7-extremal-combinatorics/02-erdos-stone-simonovits/07-esst-tetrahedron.md
source_hash: "88be782c"
translator: agent
reviewed_by: ""
---

Viết $K_s^{(k)}$ cho siêu đồ thị $k$-đều trên $s \ge k$ đỉnh có tất cả $\binom{s}{k}$ cạnh. Với $k = 2$, định lý Turán cho $\pi(K_s)$ với mọi $s$. Với $k \ge 3$, hiện chưa biết một giá trị $\pi(K_s^{(k)})$ nào với $s > k$ [@keevash2011]. Trường hợp nhỏ nhất là $K_4^{(3)}$, còn được gọi là khối tứ diện: 4 đỉnh và cả 4 bộ ba. Turán đã hỏi về $\operatorname{ex}(n, K_4^{(3)})$ năm 1941, trong bài báo có định lý của ông cho đồ thị [@turan1941].

## Cách dựng Turán

Chia $n$ đỉnh thành ba lớp $V_0, V_1, V_2$, và đọc các chỉ số theo modulo 3. Lấy mọi bộ ba thuộc hai loại:

- một đỉnh trong mỗi lớp;
- hai đỉnh trong $V_i$ và một đỉnh trong $V_{i+1}$, với $i = 0, 1, 2$.

@fig:esst-turan-construction cho thấy một bộ ba của mỗi loại.

::: figure fig:esst-turan-construction {fig=d7-esst-turan-construction width=1}
Cách dựng Turán. (a) Một cạnh thuộc loại thứ nhất có một đỉnh trong mỗi lớp. (b) Một cạnh thuộc loại thứ hai có hai đỉnh trong một lớp và một đỉnh trong lớp tiếp theo, theo chiều các mũi tên. Một bộ ba có hai đỉnh trong $V_1$ và một đỉnh trong $V_0$, ngược chiều mũi tên, không phải là một cạnh.
:::

::: proposition prop:esst-turan-construction (Cách dựng Turán)
Với mọi kích thước $a_0, a_1, a_2 \ge 0$ của các lớp, cách dựng không chứa $K_4^{(3)}$. Nó có
$$ a_0 a_1 a_2 + \binom{a_0}{2} a_1 + \binom{a_1}{2} a_2 + \binom{a_2}{2} a_0 $$
cạnh. Với $n = 3a$ và $a_0 = a_1 = a_2 = a$, số cạnh là $\frac{1}{2}(5a^3 - 3a^2)$. Vậy $\pi(K_4^{(3)}) \ge \frac{5}{9}$.
:::

::: proof
Cho $Q$ là một tập gồm bốn đỉnh. Ta tìm một bộ ba trong $Q$ không phải là cạnh.

- Nếu ba đỉnh của $Q$ nằm trong cùng một lớp, bộ ba đó không phải là cạnh.
- Nếu hai đỉnh nằm trong $V_i$ và hai đỉnh nằm trong $V_{i+1}$, thì một đỉnh trong $V_i$ cùng hai đỉnh trong $V_{i+1}$ không tạo thành cạnh.
- Nếu hai đỉnh $x, y$ nằm trong $V_i$ và mỗi lớp còn lại có một đỉnh, thì $x$, $y$ và đỉnh trong $V_{i-1}$ không tạo thành cạnh.

Bốn đỉnh trong ba lớp luôn có một trong các dạng này. Số cạnh là tổng trên hai loại. Khi các lớp bằng nhau, nó là $a^3 + 3 \cdot \frac{a^2(a-1)}{2}$. Thương của nó với $\binom{3a}{3}$ tiến tới $\frac{5/2}{27/6} = \frac{5}{9}$, và giới hạn $\pi(K_4^{(3)})$ tồn tại theo @prop:esst-density-exists.
:::

Với $n = 4, \dots, 9$ và các lớp có kích thước đều nhau nhất có thể, các con số là $3, 7, 14, 23, 36, 54$. Turán đã nêu giả thuyết rằng cách dựng này là tốt nhất với mọi $n$, nên $\pi(K_4^{(3)}) = \frac{5}{9}$. Điều này vẫn còn mở. Nếu giả thuyết đúng, thì có nhiều siêu đồ thị cực trị: @exr:esst-second-construction cho các siêu đồ thị khác có cùng số cạnh.

## Cận của de Caen

Từ $\operatorname{ex}(4, K_4^{(3)}) = 3$ và @prop:esst-density-exists ta có $\pi(K_4^{(3)}) \le \frac{3}{4}$. Đếm các cặp bộ ba theo hai cách cho một cận tốt hơn.

::: theorem thm:esst-decaen (De Caen)
Với mọi $n \ge 3$,
$$ \operatorname{ex}(n, K_4^{(3)}) \le \left( 1 - \frac{n - 3}{3(n - 2)} \right) \binom{n}{3} . $$
Vậy $\pi(K_4^{(3)}) \le \frac{2}{3}$.
:::

::: proof
Cho $\mathcal{G}$ là một siêu đồ thị không chứa $K_4^{(3)}$ trên $n$ đỉnh và có $e$ cạnh. Ta có thể giả sử $e > 0$. Ta đếm tập $P$ gồm các cặp $(A, B)$ sao cho $A$ là một cạnh, $B$ là một bộ ba không phải là cạnh, và $\lvert A \cap B \rvert = 2$.

*Cận dưới.* Cho $A$ là một cạnh và $v$ là một trong $n - 3$ đỉnh còn lại. Bốn đỉnh $A \cup \{v\}$ không tạo thành một $K_4^{(3)}$, và $A$ là một cạnh. Vậy một trong ba bộ ba còn lại trong $A \cup \{v\}$ không phải là cạnh. Bộ ba đó chứa $v$ và hai đỉnh của $A$. Các $v$ khác nhau cho các bộ ba $B$ khác nhau, nên $\lvert P \rvert \ge (n - 3) \, e$.

*Tính chính xác.* Với một cặp đỉnh $S$, gọi $d(S)$ là số cạnh chứa $S$. Có $n - 2$ bộ ba chứa $S$, nên có $d(S) (n - 2 - d(S))$ cặp trong $P$ với $A \cap B = S$. Ta dùng $\sum_S d(S) = 3e$ và bất đẳng thức $\sum_S d(S)^2 \ge (\sum_S d(S))^2 / \binom{n}{2}$ của Cauchy và Schwarz (@thm:cauchy-schwarz-expectation):
$$ \lvert P \rvert = \sum_S d(S) (n - 2 - d(S)) = 3 (n - 2) e - \sum_S d(S)^2 \le 3 (n - 2) e - \frac{9 e^2}{\binom{n}{2}} . $$
So sánh hai cận và chia cho $e$, ta được
$$ \frac{9 e}{\binom{n}{2}} \le 3 (n - 2) - (n - 3) . $$
Vì $\binom{n}{3} = \frac{n - 2}{3} \binom{n}{2}$, điều này có nghĩa là
$$ e \le \frac{3(n - 2) - (n - 3)}{9} \binom{n}{2} = \left( 1 - \frac{n - 3}{3 (n - 2)} \right) \binom{n}{3} . $$
Thừa số trong ngoặc tiến tới $1 - \frac{1}{3} = \frac{2}{3}$.
:::

::: example ex:esst-decaen-small (Cận của de Caen với $n$ nhỏ)
Cận này là $\frac{2n - 3}{3(n - 2)} \binom{n}{3}$. Sau khi làm tròn xuống, nó cho hàng thứ ba.

| $n$ | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- |
| Cách dựng Turán | 3 | 7 | 14 | 23 | 36 | 54 |
| Cận của de Caen | 3 | 7 | 15 | 25 | 40 | 60 |

Với $n = 4$ và $n = 5$, hai hàng trùng nhau, nên $\operatorname{ex}(4, K_4^{(3)}) = 3$ và $\operatorname{ex}(5, K_4^{(3)}) = 7$. Cách dựng là tốt nhất với mọi $n \le 9$, như @sec:esst-computing chỉ ra.
:::

Chứng minh của de Caen dùng được cho mọi $K_s^{(k)}$ [@decaen1983]. Nó cho $\pi(K_s^{(k)}) \le 1 - 1/\binom{s-1}{k-1}$, và @exr:esst-decaen-five hỏi về trường hợp $K_5^{(3)}$.

## Những gì đã biết

Razborov đã chứng minh $\pi(K_4^{(3)}) \le 0.561666$ bằng phương pháp đại số cờ của ông [@razborov2010]. Chương 10 trình bày phương pháp này. Một bản thảo của Baber từ năm 2012 tuyên bố cận $0.5615$ [@baber2012]. Năm 2026, có thêm hai bản thảo tuyên bố các cận trên nhỏ hơn. Theo như ta biết, chưa bản nào trong ba bản thảo này có phiên bản được bình duyệt, và ta không dùng chúng ở bất kỳ đâu.

- Jeong, Park, Im, Lee và Yang tuyên bố $\pi(K_4^{(3)}) < 0.557789$. Bản thảo của họ đưa ra một chứng chỉ chính xác và một chứng minh hình thức trong Lean [@jeong2026]. Đó là bài arXiv 2609.27495, phiên bản 1 ngày 23 tháng 9 năm 2026 và phiên bản 2 ngày 2 tháng 10 năm 2026.
- Lidický và Volec thông báo cận $0.55753$ từ một phép tính số (arXiv 2610.33850, ngày 24 tháng 10 năm 2026) [@lidickyvolec2026].

Cả hai số đều lớn hơn $\frac{5}{9} = 0.5555\dots$, nên giả thuyết Turán vẫn còn mở.

Với các siêu đồ thị đầy đủ lớn hơn, giá trị được nêu trong giả thuyết là $\pi(K_s^{(3)}) = 1 - \frac{4}{(s-1)^2}$, và giá trị này bằng $\frac59$ khi $s = 4$. Một bản thảo của J. Ma và Z. Zhao, ngày 17 tháng 12 năm 2026, tuyên bố rằng $\pi(K_s^{(3)})$ lớn hơn giá trị này với mọi $s \ge 5$ [@mazhao2026]. Bản thảo này chưa được bình duyệt, và khẳng định của bản thảo không bao gồm $K_4^{(3)}$.

Một vài mật độ Turán khác đã được biết. Mặt phẳng Fano là siêu đồ thị 3-đều gồm 7 đường thẳng trong @fig:fmm-fano. Chia các đỉnh thành hai nửa, và lấy mọi bộ ba giao với cả hai nửa. Siêu đồ thị này có mật độ tiến tới $1 - 2 \cdot \frac{1}{8} = \frac{3}{4}$. Nó không chứa mặt phẳng Fano, vì mỗi cách tô 7 điểm bằng hai màu có một đường thẳng chỉ có một màu (@prop:fmm-m3). De Caen và Füredi đã chứng minh rằng đây là siêu đồ thị tốt nhất: mặt phẳng Fano có mật độ Turán $\frac{3}{4}$ [@decaenfuredi2000]. Ta phát biểu điều này mà không chứng minh.

::: check chk:esst-tetrahedron
1. Những bộ ba nào trong $\{x, y\} \cup \{z, w\}$, với $x, y \in V_2$ và $z, w \in V_0$, là cạnh của cách dựng Turán?
2. Trong chứng minh của @thm:esst-decaen, khi nào thì $\lvert P \rvert = (n - 3) e$?
3. Tính số cạnh của cách dựng với $(a_0, a_1, a_2) = (3, 3, 1)$ và so sánh nó với $(3, 2, 2)$.
:::
