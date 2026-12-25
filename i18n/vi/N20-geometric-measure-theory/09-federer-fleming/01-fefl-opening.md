---
title: "Các lá mỏng"
source: content/N20-geometric-measure-theory/09-federer-fleming/01-fefl-opening.md
source_hash: "809cd9ee"
translator: agent
reviewed_by: ""
---

Một khung dây là biên của nhiều mặt. Mặt nào có diện tích nhỏ nhất? Phương pháp trực tiếp lấy các mặt $T_j$ có diện tích tiến tới cận dưới đúng, rồi tìm một giới hạn. Chương 8 cho ta một giới hạn: chỉ cần một cận cho các khối lượng là có một dãy con hội tụ yếu. Nhưng giới hạn có còn là một mặt không?

::: example ex:fefl-segments (Các đoạn thẳng tan ra)
Với $k \ge 1$, lấy $k$ đoạn thẳng song song trong hình vuông đơn vị, và cho mỗi đoạn số bội $\frac1k$:
$$ T_k = \frac1k \sum_{j=1}^k [\![(0, \tfrac jk), (1, \tfrac jk)]\!] , \qquad T_k(\omega) = \int_0^1 \Big( \frac1k \sum_{j=1}^k \omega_1(x, \tfrac jk) \Big) dx $$ {#eq:fefl-segments}
với $\omega = \omega_1 \, dx + \omega_2 \, dy$. Tổng trong tích phân là một tổng Riemann. Do đó $T_k(\omega) \to \int_{[0, 1]^2} \omega_1 \, dx \, dy$, và giới hạn là luồng $T$ của @ex:curr-spread. Mọi khối lượng đều bị chặn: $\mathbf{M}(T_k) = 1$ và $\mathbf{M}(\partial T_k) = 2$ với mọi $k$, còn $\mathbf{M}(T) = 1$ và $\mathbf{M}(\partial T) = 2$. Không có gì mất đi, vậy mà giới hạn vẫn không phải là đường cong. Khối lượng của nó trải ra trên cả hình vuông, và không tập $1$-khả trường nào mang nó.

*Các lát cắt.* Cắt $T_k$ dọc theo đường thẳng đứng tại $x \in (0, 1)$, bằng hàm $f(x, y) = x$. Lát cắt là $\frac1k \sum_j [\![(x, \frac jk)]\!]$, một tổng của $k$ điểm với số bội $\frac1k$. Ở giới hạn các điểm lấp đầy đường thẳng, và lát cắt của $T$ là độ đo Lebesgue trên $\{x\} \times [0, 1]$.
:::

Bây giờ ta đòi hỏi các số bội nguyên. Nếu mỗi đoạn thẳng có số bội $1$ thì các khối lượng bằng $k$, và không có cận nào. Đây là lý do các số nguyên giúp được ta. Một tổng các điểm với số bội nguyên và với khối lượng không quá $C$ có không quá $C$ điểm. Các tổng như vậy không thể tan ra: khi chúng hội tụ, giới hạn lại là một tổng của không quá $C$ điểm (@lem:fefl-point-sums). Các lát cắt của một dòng nguyên là các tổng thuộc loại này. Vì vậy một cận cho khối lượng kiểm soát hầu hết mọi lát cắt, và các lát cắt kiểm soát dòng.

Đây là kế hoạch của chương:

- @sec:fefl-deformation đẩy một dòng lên các mặt của một lưới. Với số chiều $m$, lưới chỉ có hữu hạn mặt trong một hình cầu, nên các số bội nguyên chỉ để lại hữu hạn lựa chọn. @sec:fefl-isoperimetric lấp các chu trình và chứng minh rằng hội tụ yếu là hội tụ phẳng.
- @sec:fefl-slices-bv và @sec:fefl-rectifiable-slices cắt một dòng chuẩn tắc theo mọi phép chiếu tọa độ. Nếu các lát cắt là tổng hữu hạn các điểm với số bội nguyên thì dòng đó khả trường.
- @sec:fefl-compactness ghép các phần lại: một dãy bị chặn các dòng nguyên có một dãy con với giới hạn là một dòng nguyên.
- @sec:fefl-plateau tìm mặt có khối lượng nhỏ nhất, @sec:fefl-calibrations chứng minh cho các mặt cho trước rằng không mặt nào khác có khối lượng nhỏ hơn, và @sec:fefl-computing tính toán trên một lưới.

Trong chương này, mỗi dòng là một dòng trên $\mathbb{R}^n$ có giá compact, trừ khi ta nói khác đi. *Chuẩn tắc* nghĩa là chuẩn tắc theo nghĩa của @def:curr-normal. Các dòng *khả trường* và các dòng *nguyên* có số bội nguyên, như trong @def:curr-rectifiable và @def:curr-integral. Chữ $c$ chỉ một hằng số chỉ phụ thuộc vào $n$ và $m$, và nó có thể thay đổi từ dòng chữ này sang dòng chữ khác.

::: check chk:fefl-opening
1. Gọi $T_k'$ là dòng gồm $k$ đoạn thẳng của @ex:fefl-segments với số bội $\frac1{\sqrt k}$. Tìm $\mathbf{M}(T_k')$ và giới hạn của $\frac{1}{\sqrt k} T_k'$.
2. Lấy các lát cắt của $T_k$ theo $f(x, y) = y$. Bạn được gì với một độ cao $r$ không phải là bội của $\frac1k$?
3. Một tổng các điểm với số bội nguyên có khối lượng $5$. Nó có thể có bao nhiêu điểm khác nhau?
:::
