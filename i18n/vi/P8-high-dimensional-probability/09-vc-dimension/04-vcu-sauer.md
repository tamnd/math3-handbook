---
title: "Bổ đề Sauer-Shelah"
source: content/P8-high-dimensional-probability/09-vc-dimension/04-vcu-sauer.md
source_hash: "adfea03e"
translator: agent
reviewed_by: ""
---

Khi $N$ lớn hơn số chiều VC $d$, hàm tăng trưởng nhỏ hơn $2^N$. Hàm này vẫn có thể bằng $2^N - 1$. Thật ra, hàm này không vượt quá một đa thức bậc $d$ theo $N$, và lý do là một phép đếm các tập bị tách hoàn toàn.

::: lemma lem:vcu-pajor (Bổ đề Pajor) {lean="none: Mathlib có bổ đề này dưới tên Finset.card_le_card_shatterer; liên kết đang được dự định"}
Cho $\mathcal{A}$ là một lớp gồm các tập con của một tập hữu hạn $F$. Khi đó $\mathcal{A}$ tách hoàn toàn ít nhất $\lvert \mathcal{A} \rvert$ tập con của $F$.
:::

Chứng minh dùng quy nạp theo số phần tử của $F$ (@exr:vcu-pajor). Chia $\mathcal{A}$ thành các phần tử không chứa một điểm $x$ và các phần tử chứa $x$. Nếu cả hai phần tách hoàn toàn cùng một tập $B$ không chứa $x$ thì $\mathcal{A}$ tách hoàn toàn $B$ và $B \cup \{x\}$, nên không có gì bị mất khi cộng hai số đếm.

::: theorem thm:vcu-sauer (Bổ đề Sauer-Shelah) {lean="none: trong Mathlib, cận thứ nhất cho các họ hữu hạn suy ra từ Finset.card_le_card_shatterer và Finset.card_shatterer_le_sum_vcDim; liên kết đang được dự định"}
Cho $\mathcal{A}$ có số chiều VC hữu hạn $d$. Khi đó với mọi $N \ge 1$
$$ \Pi(N) \le \sum_{k=0}^d \binom Nk , \qquad \text{và} \qquad \Pi(N) \le \Big( \frac{eN}{d} \Big)^d \quad \text{nếu } N \ge d \ge 1 . $$ {#eq:vcu-sauer}
:::

::: proof
Cho $x_1, \ldots, x_N \in S$, và cho $F$ là tập gồm các điểm này, có $m \le N$ phần tử. Số các vectơ $(\mathbf{1}_A(x_i))_{i \le N}$ bằng số các tập $A \cap F$. Theo @lem:vcu-pajor, lớp các tập này tách hoàn toàn ít nhất bấy nhiêu tập con của $F$. Một tập con bị lớp này tách hoàn toàn cũng bị $\mathcal{A}$ tách hoàn toàn, nên có nhiều nhất $d$ điểm. Có $\sum_{k \le d} \binom mk \le \sum_{k \le d} \binom Nk$ tập con có nhiều nhất $d$ điểm (@thm:choose-counts-subsets).

Với cận thứ hai, cho $N \ge d \ge 1$. Vì $d/N \le 1$, ta có $1 \le (N/d)^d (d/N)^k$ với $k \le d$. Vậy
$$ \sum_{k=0}^d \binom Nk \le \Big( \frac Nd \Big)^d \sum_{k=0}^N \binom Nk \Big( \frac dN \Big)^k = \Big( \frac Nd \Big)^d \Big( 1 + \frac dN \Big)^N \le \Big( \frac{eN}{d} \Big)^d . $$ {#eq:vcu-binomial}
:::

Vậy hoặc $\Pi(N)$ bằng $2^N$ với mọi $N$, hoặc $\Pi(N)$ không vượt quá một đa thức theo $N$. Đây là **bổ đề Sauer-Shelah**. Không thể cải thiện cận thứ nhất: lớp gồm mọi tập con có nhiều nhất $d$ điểm của một tập vô hạn thì có số chiều $d$ và đạt dấu bằng với mọi $N$.

Với một lớp đặc biệt, hàm tăng trưởng có thể nhỏ hơn. Ta đếm các tập con mà các nửa mặt phẳng cắt ra từ $N$ điểm của mặt phẳng ở vị trí tổng quát, nghĩa là không có ba điểm nào thẳng hàng.

::: example ex:vcu-count (Nửa mặt phẳng)
Gọi $c(N)$ là số này, với $c(1) = 2$. Thêm một điểm $p$ vào $N$ điểm sao cho vị trí vẫn là tổng quát. Một tập con $B$ của các điểm cũ cho hai tập con của các điểm mới khi và chỉ khi các nửa mặt phẳng cắt ra cả $B$ và $B \cup \{p\}$. Điều này xảy ra khi và chỉ khi có một đường thẳng đi qua $p$, không đi qua điểm cũ nào, có $B$ ở một phía và các điểm cũ còn lại ở phía kia. (Gọi $f$ và $g$ là các hàm $\langle a, x \rangle - b$ của hai nửa mặt phẳng, được chọn sao cho không bằng $0$ tại các điểm. Một trung bình có trọng số của $f$ và $g$ bằng $0$ tại $p$, và có cùng dấu với $f$ và $g$ tại các điểm cũ.)

Quay một đường thẳng có hướng quanh $p$ một vòng. Đường thẳng này đi qua mỗi điểm trong $N$ điểm cũ hai lần, tại $2N$ hướng khác nhau. Giữa các hướng này có $2N$ cung. Các cung ứng với $2N$ tập khác nhau ở bên trái. Thật vậy, một trong hai cách đi từ một cung đến một cung khác dài nhiều nhất là nửa vòng. Trên cách đi này, đường thẳng đi qua một điểm cũ nào đó đúng một lần, và điểm đó chỉ nằm ở bên trái với một trong hai cung. Vậy $c(N + 1) = c(N) + 2N$ và
$$ c(N) = N^2 - N + 2 = 2 \sum_{k=0}^2 \binom{N-1}{k} . $$ {#eq:vcu-count}
Với $N = 3, 4, 10$, số này là $8$, $14$ và $92$. Cận trong @thm:vcu-sauer với $d = 3$ cho $8$, $15$ và $176$. Với bốn điểm, hai tập con bị thiếu là tập các chấm đặc và tập các chấm rỗng trong @fig:vcu-four-points.
:::

@fig:vcu-growth so sánh các số này.

::: figure fig:vcu-growth {fig=p8-vcu-growth width=0.75}
Số $2^N$ của mọi tập con, cận $\sum_{k \le 3} \binom Nk$ và số $c(N) = N^2 - N + 2$ của các nửa mặt phẳng, với $N \le 20$, trên thang lôgarit. Ba số này bằng nhau cho đến $N = 3$. Tại $N = 20$, chúng là $1048576$, $1351$ và $382$.
:::

Trong không gian $n$ chiều, số đếm là $2 \sum_{k \le n} \binom{N-1}{k}$. Thomas Cover đã suy ra số này cho các quy tắc quyết định tuyến tính [@cover1965].

::: check chk:vcu-sauer
1. Một lớp có $\Pi(10) = 200$. Số chiều VC nhỏ nhất có thể là bao nhiêu?
2. Hãy viết ra $8$ tập có nhiều nhất một điểm trong $F = \{1, \ldots, 7\}$. Lớp này tách hoàn toàn bao nhiêu tập con của $F$?
3. Cho $\mathcal{A}$ có số chiều $5$. Có thể có $\Pi(6) = 63$ không? Còn $\Pi(7) = 127$ thì sao?
:::
