---
title: "Đếm các miền"
source: content/D13-posets-lattices-matroids/13-zaslavsky-theorem/04-zsl-counting.md
source_hash: "0b2e6550"
translator: agent
reviewed_by: ""
---

Với @thm:zsl-zaslavsky, mỗi đa thức đặc trưng của Chương 12 trở thành một phép đếm miền. Ta bắt đầu với vị trí tổng quát, ở đó tổng Whitney ngắn.

::: corollary cor:zsl-general-position (Vị trí tổng quát) {lean="none: Mathlib has `Nat.choose` but no regions of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp gồm $m$ siêu phẳng ở vị trí tổng quát trong $\mathbb{R}^n$ (@def:har-general-position). Khi đó
$$ R(\mathcal{A}) = \sum_{i=0}^{n} \binom{m}{i} , $$
và $B(\mathcal{A}) = \binom{m-1}{n}$ nếu $m \ge 1$. Sắp xếp rỗng có $B(\emptyset) = 1$.
:::

::: proof
Đặt $k = \min(m, n)$. Theo @def:har-general-position, một tập $\mathcal{B} \subseteq \mathcal{A}$ là tâm khi và chỉ khi $\lvert \mathcal{B} \rvert \le n$, và khi đó $\dim \bigcap \mathcal{B} = n - \lvert \mathcal{B} \rvert$. Vậy @eq:har-whitney cho
$$ \chi(\mathcal{A}, t) = \sum_{i=0}^{k} (-1)^i \binom{m}{i} t^{n-i} . $$
Các vectơ pháp tuyến của $k$ siêu phẳng của $\mathcal{A}$ là độc lập, và $k$ là số lớn nhất có tính chất này, nên $\operatorname{rank} \mathcal{A} = k$. Theo @eq:zsl-zaslavsky, $R(\mathcal{A}) = \sum_{i \le k} \binom{m}{i}$. Với $i > m$, hệ số nhị thức bằng $0$, nên tổng có thể chạy tới $n$.

Với $B$, cho $m \ge 1$. Quy tắc Pascal $\binom{m}{i} = \binom{m-1}{i} + \binom{m-1}{i-1}$ làm các hạng tử của tổng triệt tiêu dần:
$$ \sum_{i=0}^{k} (-1)^i \binom{m}{i} = \sum_{i=0}^{k} (-1)^i \binom{m-1}{i} - \sum_{i=1}^{k} (-1)^{i-1} \binom{m-1}{i-1} = (-1)^k \binom{m-1}{k} . $$
Vậy $B(\mathcal{A}) = (-1)^k \chi(\mathcal{A}, 1) = \binom{m-1}{k}$. Nếu $m > n$, thì $k = n$. Nếu $m \le n$, thì $k = m$, và cả $\binom{m-1}{m}$ lẫn $\binom{m-1}{n}$ đều bằng $0$.
:::

Với $1 \le m \le n$ siêu phẳng, cả $2^m$ vectơ dấu đều xuất hiện và không miền nào là bị chặn tương đối. Với các đường thẳng trong mặt phẳng, hệ quả cho $1 + m + \binom{m}{2}$ miền và $\binom{m-1}{2}$ miền bị chặn, nên với $m = 3$ ta được $7$ và $1$, như trong @fig:zsl-seven.

::: example ex:zsl-five-planes (Năm mặt phẳng)
Cho $\mathcal{A}$ gồm năm mặt phẳng ở vị trí tổng quát trong $\mathbb{R}^3$, ví dụ các mặt phẳng $k^2 x + k y + z = k^3$ với $k = 1, \dots, 5$. Ba vectơ pháp tuyến $(k^2, k, 1)$ bất kỳ trong số đó tạo thành một ma trận Vandermonde có định thức khác không. Một điểm nằm trên bốn mặt phẳng sẽ làm đa thức bậc ba $s^3 - x s^2 - y s - z$ bằng không tại bốn giá trị của $s$, và điều này không thể xảy ra. Vậy các mặt phẳng ở vị trí tổng quát, và
$$ R(\mathcal{A}) = 1 + 5 + 10 + 10 = 26 , \qquad B(\mathcal{A}) = \binom{4}{3} = 4 . $$
Chương trình `examples/D13/regions` tìm thấy cùng $26$ miền đó và $4$ miền bị chặn.
:::

Các sắp xếp của @sec:har-graphs và @sec:har-deformations cho thêm các ví dụ. Sắp xếp bện $\mathcal{B}_n$ có $\chi = t(t - 1) \cdots (t - n + 1)$ và có hạng $n - 1$ theo @prop:har-graphical, nên $R(\mathcal{B}_n) = n!$, và $B(\mathcal{B}_n) = 0$ với $n \ge 2$. Sắp xếp Shi có $\chi = t (t - n)^{n-1}$ theo @thm:har-shi và có hạng $n - 1$, nên
$$ R(\mathcal{S}_n) = (n + 1)^{n-1} . $$ {#eq:zsl-shi-regions}
*Sắp xếp Linial* gồm các siêu phẳng $x_i - x_j = 1$, và *sắp xếp nửa thứ tự* gồm các siêu phẳng $x_i - x_j = \pm 1$, với $1 \le i < j \le n$.

Trong bảng sau, mỗi ô với $n = 3$ và $n = 4$ cho $R(\mathcal{A})$ rồi đến $B(\mathcal{A})$. Chương trình `examples/D13/regions` kiểm tra mỗi ô bằng một danh sách các miền.

| Sắp xếp | $\chi(\mathcal{A}, t)$ | $n = 3$ | $n = 4$ |
| --- | --- | --- | --- |
| tọa độ | $(t - 1)^n$ | $8$, $0$ | $16$, $0$ |
| bện $\mathcal{B}_n$ | $t (t - 1) \cdots (t - n + 1)$ | $6$, $0$ | $24$, $0$ |
| Shi $\mathcal{S}_n$ | $t (t - n)^{n-1}$ | $16$, $4$ | $125$, $27$ |
| Catalan $\mathcal{C}_n$ | $t (t - n - 1) \cdots (t - 2n + 1)$ | $30$, $12$ | $336$, $120$ |
| Linial | xem @exr:har-linial | $7$, $1$ | $36$, $4$ |
| nửa thứ tự | xem @exr:har-semiorder | $19$, $7$ | $183$, $61$ |

Các ô của sắp xếp Linial và sắp xếp nửa thứ tự đến từ chương trình, và sau đó @eq:zsl-zaslavsky cho các giá trị của $\chi$ tại $\pm 1$. Một phép đếm miền thử từng vectơ dấu trong $2^{\lvert \mathcal{A} \rvert}$ vectơ dấu là chậm với các sắp xếp lớn. @thm:zsl-zaslavsky thay nó bằng tập sắp thứ tự $L(\mathcal{A})$, và thường bằng một công thức.

::: check chk:zsl-counting

1. Theo @cor:zsl-general-position, $m$ điểm ở vị trí tổng quát trên đường thẳng $\mathbb{R}$ tạo ra bao nhiêu miền? Hãy so sánh với @ex:zsl-line.
2. Dùng bảng để tìm $\chi(\mathcal{S}_3, -1)$ và $\chi(\mathcal{S}_3, 1)$, và kiểm tra chúng bằng @eq:har-shi.
:::
