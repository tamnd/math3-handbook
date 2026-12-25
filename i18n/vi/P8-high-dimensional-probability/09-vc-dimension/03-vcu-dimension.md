---
title: "Các tập mà một lớp có thể cắt ra"
source: content/P8-high-dimensional-probability/09-vc-dimension/03-vcu-dimension.md
source_hash: "6630f71c"
translator: agent
reviewed_by: ""
---

Với một lớp tập hợp $\mathcal{A}$, các tổng có dấu trong @thm:vcu-symmetrization chỉ phụ thuộc vào các tập $A \cap \{X_1, \ldots, X_N\}$. Ngay cả khi $\mathcal{A}$ không đếm được, có nhiều nhất $2^N$ tập như vậy. Với các nửa đường thẳng và $N$ điểm khác nhau, chỉ có $N + 1$ tập. Số này quyết định độ lớn của sai số lớn nhất.

::: definition def:vcu-dimension (Tách hoàn toàn, hàm tăng trưởng, số chiều VC) {lean="none: Mathlib chỉ có Finset.Shatters và Finset.vcDim cho các họ hữu hạn; liên kết đang được dự định"}
Cho $\mathcal{A}$ là một lớp khác rỗng gồm các tập con của một tập khác rỗng $S$.

1. Lớp $\mathcal{A}$ cắt ra tập con $B$ từ tập hữu hạn $F \subset S$ nếu $B = A \cap F$ với một $A \in \mathcal{A}$ nào đó. Ta nói rằng $\mathcal{A}$ tách hoàn toàn (shatter) $F$, và $F$ là một **tập bị tách hoàn toàn**, nếu $\mathcal{A}$ cắt ra cả $2^{\lvert F \rvert}$ tập con của $F$.
2. **Hàm tăng trưởng của một lớp** là $\Pi(N)$, số lớn nhất các vectơ khác nhau $(\mathbf{1}_A(x_1), \ldots, \mathbf{1}_A(x_N))$ với $A \in \mathcal{A}$, trên mọi cách chọn $x_1, \ldots, x_N \in S$.
3. **Số chiều VC** của $\mathcal{A}$ là số phần tử lớn nhất của một tập bị tách hoàn toàn, hoặc là $\infty$ nếu có các tập bị tách hoàn toàn với mọi số phần tử.
:::

Chữ VC lấy từ họ của Vladimir Vapnik và Alexey Chervonenkis. Tập rỗng luôn bị tách hoàn toàn, nên số chiều ít nhất là $0$. Số chiều bằng $0$ chỉ khi lớp có đúng một phần tử, vì hai tập khác nhau $A$ và $A'$ tách hoàn toàn mỗi điểm của $A \mathbin{\triangle} A'$. Mọi tập con của một tập bị tách hoàn toàn cũng bị tách hoàn toàn. Vậy $\Pi(N) = 2^N$ khi $N$ không vượt quá số chiều, và $\Pi(N) < 2^N$ khi $N$ lớn hơn số chiều.

::: example ex:vcu-classes (Bốn lớp)
*Các nửa đường thẳng* $(-\infty, t]$ có số chiều $1$. Với $x < y$, không có nửa đường thẳng nào cắt ra $\{y\}$.

*Các đoạn bị chặn* có số chiều $2$. Chúng tách hoàn toàn hai điểm. Với $x < y < z$, không có đoạn nào cắt ra $\{x, z\}$.

*Các hình chữ nhật* $[a, b] \times [c, d]$ trong mặt phẳng có số chiều $4$. @fig:vcu-rectangles cho thấy bốn điểm bị tách hoàn toàn. Trong năm điểm, ta lấy một điểm xa nhất về bên trái, một điểm xa nhất về bên phải, một điểm cao nhất và một điểm thấp nhất. Có nhiều nhất bốn điểm như vậy, và một hình chữ nhật chứa các điểm này sẽ chứa cả năm điểm.

*Các tập lồi compact* của mặt phẳng có số chiều $\infty$. Lấy $N$ điểm trên một đường tròn và một tập con $B$ tùy ý của các điểm đó. Bao lồi của $B$ chỉ cắt đường tròn tại các điểm của $B$ (@fig:vcu-convex).
:::

::: figure fig:vcu-rectangles {fig=p8-vcu-rectangles width=0.85 panels=2}
(a) Bốn điểm mà các hình chữ nhật tách hoàn toàn. Các hình chữ nhật được vẽ cắt ra một điểm đơn lẻ, hai cặp và một bộ ba. (b) Hình chữ nhật nhỏ nhất bao quanh bốn điểm ngoài chứa điểm thứ năm (chấm rỗng), nên không có hình chữ nhật nào cắt ra bốn điểm ngoài.
:::

::: figure fig:vcu-convex {fig=p8-vcu-convex width=0.4}
Mười hai điểm trên một đường tròn, và đa giác có đỉnh tại năm điểm trong số đó (chấm đặc). Đa giác này không chứa điểm nào trong bảy điểm còn lại (chấm rỗng).
:::

Lớp các nửa không gian là cơ sở của các quy tắc quyết định tuyến tính. @fig:vcu-half-planes cho thấy rằng các nửa mặt phẳng tách hoàn toàn ba điểm.

::: proposition prop:vcu-half-spaces (Nửa không gian) {lean="none: được dự định cho đường thẳng; Mathlib không có số chiều VC của một lớp vô hạn"}
Các nửa không gian $\{x : \langle a, x \rangle \le b\}$ của $\mathbb{R}^n$ với $a \in \mathbb{R}^n$ và $b \in \mathbb{R}$ có số chiều VC là $n + 1$. Các nửa không gian với $b = 0$ có số chiều VC là $n$. Cả hai khẳng định vẫn đúng khi thay $\le$ bằng $<$.
:::

::: figure fig:vcu-half-planes {fig=p8-vcu-half-planes width=0.95 panels=8}
Tám tập con của ba điểm (chấm đặc), mỗi tập con có một nửa mặt phẳng (màu xám).
:::

Cận trên là một kết quả của đại số tuyến tính, và cận này đúng với nhiều lớp khác.

::: proposition prop:vcu-linear (Các tập dương của một không gian tuyến tính) {lean="none: Mathlib không có số chiều VC của một lớp vô hạn"}
Cho $L$ là một không gian tuyến tính gồm các hàm thực trên $S$, có số chiều hữu hạn $k$. Khi đó lớp các tập $\{f > 0\}$ với $f \in L$ có số chiều VC là $k$.
:::

Ý tưởng như sau: tại $k + 1$ điểm, các vectơ $(f(x_1), \ldots, f(x_{k+1}))$ không lấp đầy $\mathbb{R}^{k+1}$, nên chúng trực giao với một vectơ $v \ne 0$. Khi đó các dấu của $v$ là một dãy dấu mà không hàm $f$ nào có. @exr:vcu-linear yêu cầu chứng minh đầy đủ. Với một phần của một không gian tuyến tính, số chiều VC có thể nhỏ hơn, và khi đó $k$ chỉ là một cận trên.

::: proof (Chứng minh @prop:vcu-half-spaces)
Phần bù của $\{x : \langle a, x \rangle \le b\}$ là $\{f > 0\}$ với $f(x) = \langle a, x \rangle - b$. Các hàm $f$ này tạo thành một không gian tuyến tính có số chiều $n + 1$, hoặc $n$ nếu $b = 0$. Theo @prop:vcu-linear, các phần bù có số chiều VC là $n + 1$ hoặc $n$. Một lớp và lớp các phần bù tách hoàn toàn những tập như nhau (@exr:vcu-complement). Bản thân các tập $\{x : \langle a, x \rangle < b\}$ cũng có dạng $\{f > 0\}$.
:::

Với các nửa mặt phẳng, kết quả này cho số chiều $3$. @fig:vcu-four-points cho thấy hai vị trí có thể có của bốn điểm trong đó không có ba điểm nào thẳng hàng.

::: figure fig:vcu-four-points {fig=p8-vcu-four-points width=0.8 panels=2}
Bốn điểm của mặt phẳng. (a) Các chấm đặc là hai đỉnh đối nhau. Đoạn thẳng nối chúng cắt đoạn thẳng nối hai chấm rỗng. (b) Các chấm đặc là các đỉnh của một tam giác bao quanh chấm rỗng. Trong cả hai trường hợp, một nửa mặt phẳng chứa các chấm đặc sẽ chứa một điểm của bao lồi của các chấm rỗng, nên chứa một chấm rỗng.
:::

Số tham số của một lớp không cho biết gì về số chiều của lớp đó.

::: example ex:vcu-sine (Một tham số và số chiều vô cực)
Với $m = 1, 2, 3, \ldots$, ta đặt $A_m = \{x \in \mathbb{R} : \sin(\pi m x) > 0\}$. Lớp này tách hoàn toàn các điểm $x_i = 2^{-i}$, $i = 1, \ldots, N$, với mọi $N$. Với một tập con $B$, đặt $y_i = 1$ nếu $x_i \in B$ và $y_i = 0$ nếu không, và lấy $m = 1 + \sum_{i=1}^N (1 - y_i) 2^i$. Khi đó $\sin(\pi m x_j) > 0$ khi và chỉ khi $y_j = 1$ (@exr:vcu-sine). Chẳng hạn, $N = 3$ và $B = \{\frac12, \frac18\}$ cho $m = 5$, và ba giá trị sin là $1$, $-0.71$ và $0.92$.
:::

::: check chk:vcu-dimension
1. Hãy tìm $\Pi(N)$ với các nửa đường thẳng và với các đoạn bị chặn của $\mathbb{R}$ (kể cả đoạn rỗng).
2. Hai lớp thỏa mãn $\mathcal{A} \subset \mathcal{B}$. Hãy so sánh số chiều của chúng.
3. Qua @prop:vcu-linear, tập hàm số $L$ nào cho một cận của số chiều của lớp gồm mọi hình tròn $\{x : \lvert x - c \rvert^2 < r^2\}$ trong mặt phẳng? Cận đó là bao nhiêu?
:::
