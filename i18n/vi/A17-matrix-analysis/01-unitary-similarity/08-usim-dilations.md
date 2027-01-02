---
title: Ma trận co bên trong ma trận unita
source: content/A17-matrix-analysis/01-unitary-similarity/08-usim-dilations.md
source_hash: "9653ee69"
translator: agent
reviewed_by: ""
---

Một ma trận $A$ với $\lVert A \rVert \le 1$ là một [ma trận co]{.idx}. Một ma trận unita là một ma trận co, và mỗi khối góc của nó cũng vậy: nếu $U$ unita và $A$ là khối $n \times n$ trên bên trái của nó thì $\lVert A \rVert \le \lVert U \rVert = 1$. Mục này chứng minh điều ngược lại, và cả cho các lũy thừa của $A$. Khi đó các sự kiện về ma trận unita, vốn là ma trận chuẩn tắc, được chuyển xuống mọi ma trận co.

## Phép giãn Halmos

Cho $A \in M_n$ là một ma trận co. Khi đó $\langle x, (I - A^*A)x \rangle = \lVert x \rVert^2 - \lVert Ax \rVert^2 \ge 0$, nên $I - A^*A$ nửa xác định dương, và $I - AA^*$ cũng vậy, vì $\lVert A^* \rVert = \lVert A \rVert$. Theo @thm:spec-square-root, chúng có các căn bậc hai dương $D_A = (I - A^*A)^{1/2}$ và $D_{A^*} = (I - AA^*)^{1/2}$.

::: lemma lem:usim-defect (Hai căn bậc hai và A) {lean="none: không có trong Mathlib"}
Với một ma trận co $A \in M_n$, $AD_A = D_{A^*}A$ và $D_AA^* = A^*D_{A^*}$.
:::

::: proof
Từ $A(I - A^*A) = (I - AA^*)A$, ta được $Ap(I - A^*A) = p(I - AA^*)A$ với mỗi đa thức $p$. Chọn $p$ sao cho $p(t) = \sqrt t$ tại các trị riêng của $I - A^*A$ và của $I - AA^*$. Với một ma trận $M = \sum_i \mu_i u_iu_i^*$ như vậy, ma trận $p(M) = \sum_i \sqrt{\mu_i}\, u_iu_i^*$ nửa xác định dương và có bình phương bằng $M$, nên $p(M) = M^{1/2}$ theo tính duy nhất trong @thm:spec-square-root. Điều này cho đẳng thức thứ nhất. Đẳng thức thứ hai là chuyển vị liên hợp của nó.
:::

::: theorem thm:usim-halmos (Phép giãn Halmos) {lean="none: không có trong Mathlib"}
Cho $A \in M_n$ là một ma trận co. Khi đó
$$ U = \begin{pmatrix} A & D_{A^*} \\ D_A & -A^* \end{pmatrix} \in M_{2n} $$ {#eq:usim-halmos}
là ma trận unita, và $A$ là khối $n \times n$ trên bên trái của nó.
:::

::: proof
Các ma trận $D_A$ và $D_{A^*}$ là ma trận Hermite. Vậy
$$ U^*U = \begin{pmatrix} A^* & D_A \\ D_{A^*} & -A \end{pmatrix} \begin{pmatrix} A & D_{A^*} \\ D_A & -A^* \end{pmatrix} = \begin{pmatrix} A^*A + D_A^2 & A^*D_{A^*} - D_AA^* \\ D_{A^*}A - AD_A & D_{A^*}^2 + AA^* \end{pmatrix} . $$
Các khối trên đường chéo bằng $I$ theo định nghĩa của $D_A$ và $D_{A^*}$, và các khối còn lại bằng $0$ theo @lem:usim-defect.
:::

Một ma trận unita $U \in M_m$ với $m \ge n$ có khối $n \times n$ trên bên trái bằng $A$ là một **phép giãn unita** (unitary dilation) của $A$. Ma trận của @eq:usim-halmos là phép giãn Halmos [@halmos1950b]. Với một số, hình ảnh là hình học phẳng.

::: example ex:usim-halmos-number (Ma trận Halmos của một số)
Cho $A = \tfrac35$, một ma trận co trong $M_1$. Khi đó $D_A = D_{A^*} = (1 - \tfrac{9}{25})^{1/2} = \tfrac45$ và $U = \begin{pmatrix} \tfrac35 & \tfrac45 \\ \tfrac45 & -\tfrac35 \end{pmatrix}$. Đây là phép phản xạ của mặt phẳng qua đường thẳng đi qua $0$ có góc nghiêng $\alpha$ với $\cos 2\alpha = \tfrac35$. Nó biến $e_1$ thành $(\tfrac35, \tfrac45)$, và tọa độ thứ nhất của $Ue_1$ là khối góc $\tfrac35$ (@fig:usim-dilation).
:::

::: figure fig:usim-dilation {fig=a17-usim-dilation width=0.9}
Một ma trận co là một khối góc của một ma trận unita. (a) Các khối của phép giãn Halmos, với khối góc $A$ được tô bóng. (b) Với $A = \tfrac35$, phép giãn là một phép phản xạ, và khối góc là tọa độ thứ nhất của $Ue_1$.
:::

Khối góc của $U^2$ là $A^2 + D_{A^*}D_A$, và nói chung nó không bằng $A^2$. Với số $\tfrac35$, nó bằng $\tfrac{9}{25} + \tfrac{16}{25} = 1$, vì $U^2 = I$. Một ma trận lớn hơn sửa được điều này.

::: theorem thm:usim-egervary (Phép giãn Egerváry) {lean="none: không có trong Mathlib"}
Cho $A \in M_n$ là một ma trận co và $N \ge 1$. Có một ma trận unita $U \in M_{(N+1)n}$ sao cho khối $n \times n$ trên bên trái của $U^k$ là $A^k$ với $k = 0, 1, \dots, N$.
:::

::: proof
Viết các vectơ của $\mathbb{C}^{(N+1)n}$ dưới dạng các cột khối $v = (v_0, v_1, \dots, v_N)$ với $v_j \in \mathbb{C}^n$. Định nghĩa $U$ bởi
$$ (Uv)_0 = Av_0 + D_{A^*}v_N , \qquad (Uv)_1 = D_Av_0 - A^*v_N , \qquad (Uv)_j = v_{j-1} \quad (2 \le j \le N) . $$
Như vậy $U$ dời $v_1, \dots, v_{N-1}$ xuống một vị trí, và tác động lên cặp $(v_0, v_N)$ bằng ma trận Halmos của @eq:usim-halmos, với kết quả ở các vị trí $0$ và $1$. Cả hai phần đều giữ nguyên độ dài, và ảnh của chúng nằm trong các khối trực giao với nhau. Vậy $\lVert Uv \rVert = \lVert v \rVert$ với mọi $v$, và ma trận vuông $U$ là ma trận unita.

Cố định $x \in \mathbb{C}^n$ và đặt $v^{(k)} = U^k(x, 0, \dots, 0)$. Ta khẳng định rằng với $0 \le k \le N$, $v^{(k)}$ có $A^kx$ ở vị trí $0$, có $D_AA^{k-j}x$ ở vị trí $j$ với $1 \le j \le k$, và có $0$ ở các vị trí $j > k$. Với $k = 0$, đây là định nghĩa. Nếu điều này đúng với một $k < N$ nào đó thì $v^{(k)}_N = 0$, nên $(Uv^{(k)})_0 = A^{k+1}x$, $(Uv^{(k)})_1 = D_AA^kx$, và các khối còn lại dời xuống một vị trí. Đây là khẳng định với $k + 1$. Khối $0$ của $v^{(k)}$ là $A^kx$, nên khối góc của $U^k$ là $A^k$.
:::

Chứng minh cho thấy vì sao $N$ quan trọng. Tại $k = N + 1$, khối $v^{(N)}_N = D_Ax$ quay lại vị trí $0$, và khối góc của $U^{N+1}$ là $A^{N+1} + D_{A^*}D_A$. Egerváry đưa ra cách dựng này năm 1954 [@egervary1954].

## Bất đẳng thức von Neumann

::: theorem thm:usim-von-neumann (Bất đẳng thức von Neumann) {lean="none: không có trong Mathlib"}
Cho $A \in M_n$ là một ma trận co và $p$ là một đa thức có hệ số phức. Khi đó
$$ \lVert p(A) \rVert \le \max_{|z| \le 1} |p(z)| . $$
:::

::: proof
Đặt $N = \max(\deg p, 1)$, với $N = 1$ khi $p = 0$, và lấy $U$ từ @thm:usim-egervary. Gọi $E$ là ma trận cỡ $(N+1)n \times n$ có các khối $I, 0, \dots, 0$. Khi đó $E^*U^kE = A^k$ với $0 \le k \le N$, nên $p(A) = E^*p(U)E$, và $\lVert p(A) \rVert \le \lVert p(U) \rVert$ vì $\lVert E \rVert = 1$. Ma trận unita $U$ chuẩn tắc, với các trị riêng $\mu_i$ có môđun $1$. Theo @thm:spec-complex, $U = VMV^*$ với $V$ unita và $M$ là ma trận chéo có các phần tử $\mu_i$. Khi đó $p(U) = Vp(M)V^*$, và các thừa số unita không làm thay đổi chuẩn, nên
$$ \lVert p(A) \rVert \le \lVert p(U) \rVert = \lVert p(M) \rVert = \max_i |p(\mu_i)| \le \max_{|z| = 1} |p(z)| \le \max_{|z| \le 1} |p(z)| . $$
:::

Kết quả này là **bất đẳng thức von Neumann**. Von Neumann đã chứng minh nó cho các toán tử co trên mọi không gian Hilbert [@vonneumann1951b]. Bất đẳng thức nói rằng hình tròn đơn vị đóng là một *tập phổ* với mỗi ma trận co: một đa thức nhỏ trên hình tròn thì nhỏ tại $A$. Định lý cần $\lVert A \rVert \le 1$, và $w(A) \le 1$ không đủ. Miền giá trị số của $\begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$ nằm trong hình tròn đơn vị đóng, vì bán kính số của ma trận này là $1$, nhưng bất đẳng thức sai với ma trận này (@exr:usim-von-neumann-fails).

## Trung bình của các ma trận unita

::: proposition prop:usim-average (Một ma trận co là trung bình của hai ma trận unita) {lean="none: không có trong Mathlib"}
Mỗi ma trận co $A \in M_n$ bằng $\tfrac12(U_+ + U_-)$ với hai ma trận unita $U_+, U_- \in M_n$ nào đó.
:::

::: proof
Theo @cor:spec-svd, $A = V\Sigma W^*$ với $V, W$ unita và $\Sigma = \operatorname{diag}(\sigma_1, \dots, \sigma_n)$. Ở đây $0 \le \sigma_i \le \sigma_1 = \lVert A \rVert \le 1$ (@prop:man-norm-formulas). Đặt $U_\pm = V\bigl( \Sigma \pm i(I - \Sigma^2)^{1/2} \bigr)W^*$. Thừa số ở giữa là ma trận chéo với các phần tử $\sigma_i \pm i(1 - \sigma_i^2)^{1/2}$, có môđun $1$. Vậy nó là ma trận unita, và $U_\pm$ cũng vậy. Trung bình của $U_+$ và $U_-$ là $V\Sigma W^* = A$.
:::

Với $n = 1$, đây là sự kiện hình học phẳng của @fig:usim-average. Ngược lại, một trung bình của các ma trận unita có chuẩn nhiều nhất là $1$. Vậy các ma trận co đúng là các tổ hợp lồi của các ma trận unita.

::: figure fig:usim-average {fig=a17-usim-average width=0.5}
Một số $a$ với $|a| \le 1$ là trung điểm của một dây cung của đường tròn đơn vị: dây cung qua $a$ vuông góc với bán kính. Hai đầu mút của nó là $u_\pm = e^{i\varphi}\bigl( r \pm i(1 - r^2)^{1/2} \bigr)$ với $a = re^{i\varphi}$.
:::

Hai ma trận unita nữa với các khối cho trước sẽ có ích về sau, khi nghiên cứu các hàm lồi của ma trận.

::: proposition prop:usim-complete-isometry (Các ma trận unita có các khối cho trước) {lean="none: không có trong Mathlib"}
Cho $A_1, \dots, A_m \in M_n$ thỏa mãn $\sum_{i=1}^m A_i^*A_i = I$. Khi đó có một ma trận unita $U \in M_{mn}$ có cột khối thứ nhất là $(A_1, A_2, \dots, A_m)$. Ngoài ra, với mọi $A, B \in M_n$, ma trận unita
$$ Q = \frac{1}{\sqrt 2} \begin{pmatrix} I & I \\ I & -I \end{pmatrix} \quad \text{cho} \quad Q^* \begin{pmatrix} A & 0 \\ 0 & B \end{pmatrix} Q = \frac12 \begin{pmatrix} A + B & A - B \\ A - B & A + B \end{pmatrix} . $$
:::

::: proof
Gọi $V \in \mathbb{C}^{mn \times n}$ là cột khối có các khối $A_i$. Khi đó $V^*V = \sum_i A_i^*A_i = I$, nên các cột của $V$ trực chuẩn. Bổ sung chúng thành một cơ sở trực chuẩn của $\mathbb{C}^{mn}$ (@alg:cip-gram-schmidt), và lấy cơ sở này làm các cột của $U$. Với phần thứ hai, $Q^* = Q$ và $Q^2 = I$, và tích suy ra bằng phép nhân khối.
:::

## Một câu hỏi của Crouzeix

Bất đẳng thức von Neumann so sánh $p(A)$ với $p$ trên hình tròn. Crouzeix hỏi một cận với $W(A)$ thay cho hình tròn: có hay không một hằng số $C$ sao cho
$$ \lVert p(A) \rVert \le C \max_{z \in W(A)} |p(z)| $$ {#eq:usim-crouzeix}
với mọi $n$, mọi $A \in M_n$ và mọi đa thức $p$? Ma trận lũy linh $N$ với $p(z) = z$ cho thấy $C \ge 2$ (@exr:usim-crouzeix-two). Năm 2007, Crouzeix chứng minh rằng $C = 11.08$ là đủ [@crouzeix2007]. Ông và Palencia hạ hằng số xuống $C = 1 + \sqrt 2$ [@crouzeixpalencia2017]. Chúng tôi chỉ phát biểu hai cận này, không chứng minh. Crouzeix đặt giả thuyết rằng $C = 2$ là đủ. Ba bản thảo năm 2026 khẳng định có một chứng minh với $C = 2$, và cả ba đều được công bố nhưng chưa phản biện: bản của Jin ngày 27 tháng 7 [@jin2026], bản của Lorist và Schwenninger ngày 4 tháng 8 [@lorist2026], và bản của Luo ngày 25 tháng 8 [@luo2026]. Ngày 23 tháng 9 năm 2026, OpenAI đăng một bản thảo, được công bố nhưng chưa phản biện, khẳng định rằng hằng số $2$ là đủ cho mọi toán tử bị chặn và cho các đa thức có hệ số ma trận [@openai2026crouzeix]. Đến ngày 31 tháng 12 năm 2026, chúng tôi chưa biết bản đã qua phản biện nào của bốn công trình này, nên các khẳng định của chúng không phải là định lý của cuốn sách này.

::: check chk:usim-dilations
1. Viết ra phép giãn Halmos của số $A = 0$ và của $A = 1$.
2. Cho $A = \tfrac12 I_2$. Tìm hai ma trận unita có trung bình bằng $A$.
3. Kiểm tra bất đẳng thức von Neumann với $A = \tfrac12$ và $p(z) = z^2 - z$.
:::
