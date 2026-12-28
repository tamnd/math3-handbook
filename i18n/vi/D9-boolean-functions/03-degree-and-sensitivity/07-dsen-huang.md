---
title: "Định lý Huang"
source: content/D9-boolean-functions/03-degree-and-sensitivity/07-dsen-huang.md
source_hash: "cd160e5d"
translator: agent
reviewed_by: ""
---

Bây giờ ta trả lời câu hỏi của @sec:dsen-opening. Lấy một tập $H$ gồm $2^{n-1} + 1$ đỉnh của $Q_n$, và ma trận con chính của $A_n$ trên $H$. Một mặt, ma trận con này lớn đến mức không thể tránh được trị riêng $\sqrt{n}$, trị riêng chiếm một nửa phổ của $A_n$. Mặt khác, một trị riêng của một ma trận có các phần tử $0$ và $\pm 1$ không lớn hơn số phần tử khác không trong một hàng nào đó. Trong ma trận con, số đó là bậc của một đỉnh trong đồ thị con cảm sinh bởi $H$.

## Tính đan xen

Với một ma trận thực đối xứng $A$ cỡ $N$, ta viết $\lambda_1(A) \ge \lambda_2(A) \ge \dots \ge \lambda_N(A)$ cho các trị riêng của nó, đếm cả bội. Với một tập chỉ số $H$, *ma trận con chính* $A_H$ giữ lại các hàng và các cột có chỉ số thuộc $H$.

::: lemma lem:dsen-interlacing (Tính đan xen cho trị riêng lớn nhất) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Cho $A$ là một ma trận thực đối xứng cỡ $N$, và cho $H$ là một tập gồm $m$ chỉ số, với $1 \le m \le N$. Khi đó $\lambda_1(A_H) \ge \lambda_{N - m + 1}(A)$.
:::

::: proof
Kế hoạch: tìm một vectơ khác không có giá nằm trong $H$ và thuộc bao tuyến tính của $N - m + 1$ vectơ riêng đầu tiên của $A$. Sau đó so sánh các thương Rayleigh của nó đối với $A$ và đối với $A_H$.

Theo @thm:spectral-real, có một cơ sở trực chuẩn $q_1, \dots, q_N$ với $A q_i = \lambda_i(A) q_i$. Gọi $W$ là bao tuyến tính của $q_1, \dots, q_{N-m+1}$, và gọi $V$ là không gian các vectơ $x$ có $x_j = 0$ với $j \notin H$. Khi đó $\dim W + \dim V = N + 1 > N$. Theo công thức số chiều cho hai không gian con, $\dim (W \cap V) \ge 1$, nên có một $x \ne 0$ thuộc cả hai không gian.

Viết $x = \sum_{i \le N-m+1} c_i q_i$. Khi đó

$$ x^{\mathsf{T}} A x = \sum_{i \le N-m+1} \lambda_i(A) \, c_i^2 \ge \lambda_{N-m+1}(A) \sum_i c_i^2 = \lambda_{N-m+1}(A) \, |x|^2 . $$

Gọi $y$ là vectơ gồm các thành phần $x_j$ với $j \in H$. Vì $x$ bằng $0$ ngoài $H$, ta được $x^{\mathsf{T}} A x = y^{\mathsf{T}} A_H y$ và $|y| = |x| > 0$. Theo @thm:rayleigh cho $A_H$, $y^{\mathsf{T}} A_H y \le \lambda_1(A_H) |y|^2$. Ở đây $|x|$ là độ dài Euclid. Hai cận này cho $\lambda_1(A_H) \ge \lambda_{N-m+1}(A)$.
:::

Định lý đan xen đầy đủ cho $\lambda_i(A) \ge \lambda_i(A_H) \ge \lambda_{i + N - m}(A)$ với mỗi $i \le m$. Ta chỉ cần trường hợp $i = 1$ của bất đẳng thức thứ hai. @thm:gmx-interlacing phát biểu dạng đầy đủ cho các ma trận kề của đồ thị, nhưng $A_n$ có các phần tử âm.

## Định lý

::: theorem thm:dsen-huang (Huang) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean; the Mathlib Archive has it as huang_degree_theorem in Archive/Sensitivity.lean"}
Cho $n \ge 1$ và cho $H$ là một tập gồm $2^{n-1} + 1$ đỉnh của $Q_n$. Khi đó có một đỉnh của $H$ có ít nhất $\sqrt{n}$ đỉnh kề trong $H$.
:::

::: proof
Kế hoạch: theo tính đan xen, ma trận con chính của $A_n$ trên $H$ có một trị riêng ít nhất bằng $\sqrt{n}$. Lấy một vectơ riêng, và xét thành phần lớn nhất của nó. Hàng của thành phần đó chặn trị riêng bằng một bậc trong $H$.

Đặt $N = 2^n$ và $m = 2^{n-1} + 1$, và gọi $B$ là ma trận con chính của $A_n$ trên các số của các điểm thuộc $H$. Ở đây $N - m + 1 = 2^{n-1}$. Theo @lem:dsen-signed-matrix, $2^{n-1}$ trị riêng lớn nhất của $A_n$ đều bằng $\sqrt{n}$, nên $\lambda_{2^{n-1}}(A_n) = \sqrt{n}$. Khi đó @lem:dsen-interlacing cho $\theta = \lambda_1(B) \ge \sqrt{n}$.

Theo @thm:spectral-real, $B$ có một vectơ riêng $v \ne 0$ với $B v = \theta v$. Các thành phần $v_w$ của nó có các chỉ số $w \in H$. Chọn $u \in H$ sao cho $|v_u|$ lớn nhất có thể, nên $|v_u| > 0$. Hàng $u$ của $B v = \theta v$ là

$$ \theta \, v_u = \sum_{w \in H} (A_n)_{u w} \, v_w . $$

Theo @lem:dsen-signed-matrix, $(A_n)_{uw}$ bằng $\pm 1$ khi $w$ là một đỉnh kề của $u$, và bằng $0$ trong trường hợp ngược lại. Gọi $k$ là số đỉnh kề của $u$ trong $H$. Vì $\theta > 0$,

$$ \theta \, |v_u| \le \sum_{w \in H, \ w \sim u} |v_w| \le k \, |v_u| . $$

Chia cho $|v_u|$: khi đó $k \ge \theta \ge \sqrt{n}$.
:::

Chứng minh cho nhiều hơn điều định lý phát biểu. Một tập có nhiều hơn $2^{n-1}$ đỉnh chứa một tập có đúng $2^{n-1} + 1$ đỉnh. Bậc của một đỉnh trong đồ thị con cảm sinh trên tập nhỏ không vượt quá bậc của nó trong đồ thị con cảm sinh trên tập lớn. Vậy mọi tập có nhiều hơn $2^{n-1}$ đỉnh đều có một đỉnh có ít nhất $\sqrt{n}$ đỉnh kề trong tập đó. Cùng với @sec:dsen-equivalence, định lý cho **định lý độ nhạy của Huang**: $s(f) \ge \sqrt{\deg f}$ với mọi hàm Boole $f$.

Chứng minh hình thức trong Mathlib Archive tránh dùng tính đan xen [@mathlib2026]. Không gian riêng của $\sqrt{n}$ có số chiều $2^{n-1}$, và các vectơ có giá nằm trong $H$ tạo thành một không gian có số chiều $2^{n-1} + 1$. Vậy hai không gian có chung một vectơ $z \ne 0$, và lập luận theo hàng của chứng minh dùng được cho $z$.

::: example ex:dsen-five-test (Năm đỉnh và vectơ thử)
Lấy $n = 3$ và đường đi của @sec:dsen-opening. Theo cách đánh số của @sec:dsen-signs, các điểm của nó là $1, 3, 2, 6, 4$, theo thứ tự của đường đi. Theo thứ tự này, ma trận con $B$ của $A_3$ có các phần tử $1, -1, 1, -1$ cạnh đường chéo và $0$ ở các chỗ khác:

$$ B = \begin{pmatrix} 0 & 1 & 0 & 0 & 0 \\ 1 & 0 & -1 & 0 & 0 \\ 0 & -1 & 0 & 1 & 0 \\ 0 & 0 & 1 & 0 & -1 \\ 0 & 0 & 0 & -1 & 0 \end{pmatrix} . $$

Các trị riêng của nó là $-\sqrt{3}, -1, 0, 1, \sqrt{3}$, và @fig:dsen-interlacing so sánh chúng với các trị riêng của $A_3$. Trị riêng lớn nhất là $\sqrt{3}$, đúng như tính đan xen đòi hỏi. Một vectơ riêng ứng với $\sqrt{3}$ có các thành phần $\frac{1}{2}, \frac{\sqrt{3}}{2}, -1, -\frac{\sqrt{3}}{2}, \frac{1}{2}$ tại các điểm $1, 3, 2, 6, 4$. Đặt $0$ tại ba điểm còn lại, và gọi kết quả là $z$. Tại các điểm $0$, $5$ và $7$, các thành phần của $A_3 z$ là $z_1 + z_2 + z_4 = 0$, $z_1 - z_4 - z_7 = 0$ và $z_3 - z_5 + z_6 = 0$. Vậy $A_3 z = \sqrt{3} z$, và $z$ cũng là một vectơ chung như trong cách làm của Mathlib Archive.

Thành phần có giá trị tuyệt đối lớn nhất của $z$ là $z_2 = -1$, tại điểm $2$. Hàng của nó trong $A_3$ có các phần tử $1$ tại $0$, $-1$ tại $3$ và $1$ tại $6$. Vì $z_0 = 0$, thành phần của $A_3 z$ tại điểm $2$ là $-z_3 + z_6 = -\frac{\sqrt{3}}{2} - \frac{\sqrt{3}}{2} = -\sqrt{3} = \sqrt{3} \, z_2$. Điểm $2$ có hai đỉnh kề trong $H$, là các điểm $3$ và $6$, và quả thật $2 \ge \sqrt{3}$.
:::

::: figure fig:dsen-interlacing {fig=d9-dsen-interlacing width=0.8}
Hai trục số. Trục trên mang các trị riêng của $A_3$: $-\sqrt{3}$ và $\sqrt{3}$, mỗi trị riêng bốn lần. Trục dưới mang năm trị riêng của ma trận đường đi $B$. Trị riêng lớn nhất trong số đó, $\sqrt{3}$, ít nhất bằng $\lambda_4(A_3) = \sqrt{3}$.
:::

## Cận là chặt

::: proposition prop:dsen-sharp (Chung, Füredi, Graham và Seymour) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Cho $n \ge 1$. Có một tập gồm $2^{n-1} + 1$ đỉnh của $Q_n$ trong đó mỗi đỉnh có không quá $\lceil \sqrt{n} \rceil$ đỉnh kề. Vậy $h(n) = \lceil \sqrt{n} \rceil$.
:::

::: proof
Kế hoạch: lấy AND của $k = \lceil \sqrt{n} \rceil$ hàm OR trên các khối rời nhau. Gọi $H$ là tập các điểm tại đó $f \chi_{[n]}$ có một dấu cố định. Với $x$ thuộc $H$, một đỉnh kề của $x$ cũng thuộc $H$ khi và chỉ khi tọa độ mà tại đó hai đỉnh khác nhau là nhạy đối với $f$ tại $x$. Hệ số $\hat{f}([n])$ cho kích thước của $H$.

Vì $1 \le k \le n \le k^2$, ta có thể chia $[n]$ thành $k$ khối $B_1, \dots, B_k$, mỗi khối có từ $1$ đến $k$ phần tử. Đặt $f(x) = -1$ nếu mỗi khối có một tọa độ $x_i = -1$, và $f(x) = 1$ trong trường hợp ngược lại.

Trước hết, $s(f) \le k$. Nếu $f(x) = -1$ thì một tọa độ nhạy là $-1$ duy nhất trong khối của nó, nên mỗi khối có không quá một tọa độ nhạy. Nếu $f(x) = 1$ thì có một khối không có $-1$. Nếu có hai khối không có $-1$ thì không tọa độ nào nhạy. Nếu chỉ một khối không có $-1$ thì chỉ các tọa độ của khối đó có thể nhạy, và có không quá $k$ tọa độ như vậy.

Tiếp theo là hệ số bậc cao nhất. Viết $f = 1 - 2 \cdot 1_{\{f = -1\}}$. Vì $n \ge 1$, tổng của $\chi_{[n]}$ trên hình lập phương bằng $0$. Tập $\{f = -1\}$ là tích của các tập “khối có một $-1$” với $k$ khối, nên

$$ \begin{aligned} \sum_x f(x) \chi_{[n]}(x) &= -2 \prod_{j=1}^k \sum_{y \in \{-1,1\}^{B_j}, \ y \ne (1, \dots, 1)} \chi_{B_j}(y) \\ &= -2 \, (-1)^k . \end{aligned} $$

Mỗi tổng bên trong bằng $0 - 1 = -1$, vì tổng đầy đủ của $\chi_{B_j}$ trên $\{-1, 1\}^{B_j}$ bằng $0$. Vậy $\hat{f}([n]) = (-1)^{k+1} 2^{1-n}$.

Đặt $c = (-1)^{k+1}$ và $H = \{x : f(x) \chi_{[n]}(x) = c\}$. Số điểm của $H$ là

$$ \begin{aligned} |H| &= \frac{1}{2} \sum_x \big( 1 + c f(x) \chi_{[n]}(x) \big) \\ &= 2^{n-1} + c \, 2^{n-1} \hat{f}([n]) = 2^{n-1} + 1 . \end{aligned} $$

Lấy $x \in H$ và một đỉnh kề $y = x^{\oplus \{i\}}$. Khi đó $\chi_{[n]}(y) = -\chi_{[n]}(x)$, nên $y \in H$ khi và chỉ khi $f(y) = -f(x)$, tức là khi $i$ nhạy đối với $f$ tại $x$. Vậy $x$ có $s(f, x) \le k$ đỉnh kề trong $H$.

Vậy $h(n) \le k$. Theo @thm:dsen-huang, $h(n) \ge \sqrt{n}$, và $h(n)$ là một số nguyên, nên $h(n) \ge k$.
:::

Tập đầu tiên thuộc loại này là của F. Chung, Z. Füredi, R. Graham và P. Seymour [@chungetal1988]. Tập ở trên được dựng từ hàm của @ex:dsen-and-or; Huang nêu hàm này như một trường hợp mà cận của ông là chặt [@huang2019]. Với $n = 3$, ta được $k = 2$ và các khối có kích thước 2 và 1. Tập $H$ có 5 điểm $(-1, 1, 1)$, $(-1, 1, -1)$, $(1, 1, -1)$, $(1, -1, -1)$ và $(1, -1, 1)$. Chúng tạo thành một đường đi, giống như tập của @fig:dsen-five, nên mỗi điểm có không quá 2 đỉnh kề trong tập.

::: check chk:dsen-huang

1. Với $n = 4$, tập $H$ trong @thm:dsen-huang có bao nhiêu đỉnh, và một đỉnh nào đó phải đạt bậc nào?
2. Trong @lem:dsen-interlacing, lấy $N = 8$ và $m = 5$. Trị riêng nào của $A$ chặn dưới $\lambda_1(A_H)$?
3. Chỉ ra rằng ma trận con chính của $A_3$ trên bốn điểm chẵn $0, 3, 5, 6$ là ma trận không. Vì sao điều này không mâu thuẫn với @lem:dsen-interlacing?
:::
