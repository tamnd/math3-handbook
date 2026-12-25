---
title: Các ứng dụng của phân hoạch đơn vị
source: content/G4-manifolds/04-partitions-whitney/03-pou-uses.md
source_hash: "45bff0ac"
translator: agent
reviewed_by: ""
---

Một phân hoạch đơn vị biến các cách dựng địa phương thành các cách dựng toàn cục. Mục này đưa ra bốn ứng dụng mà phần còn lại của cuốn sách cần đến: hàm bướu cho các tập đóng, mở rộng các hàm trơn, hàm vét cạn, và tập đóng như tập không điểm. Cuối mục, ta xem đối tượng nào có thể dán được và đối tượng nào không.

## Hàm bướu cho các tập đóng

::: proposition prop:pou-cutoff (Sự tồn tại của hàm bướu)
Cho $M$ là một đa tạp trơn, $A \subseteq M$ đóng và $U \supseteq A$ mở. Khi đó có một hàm bướu cho $A$ có giá trong $U$. Đặc biệt, nếu $A$ và $B$ là hai tập đóng rời nhau thì có một hàm trơn $\psi \colon M \to [0, 1]$ với $\psi = 1$ trên $A$ và $\psi = 0$ trên $B$.
:::

::: proof
Các tập mở $U$ và $M \setminus A$ phủ $M$. Lấy một phân hoạch đơn vị trơn $(\psi_U, \psi_0)$ phụ thuộc phủ này theo @thm:pou-partition-exists, và đặt $\psi = \psi_U$. Khi đó $\operatorname{supp} \psi \subseteq U$. Trên $A$ ta có $\psi_0 = 0$, vì $\operatorname{supp} \psi_0 \subseteq M \setminus A$, nên $\psi = 1 - \psi_0 = 1$. Với khẳng định thứ hai, lấy $U = M \setminus B$.
:::

::: lean prop:pou-cutoff
:::

Đây là dạng trơn của bổ đề Urysohn trong G1. Trong Mathlib, nó là `exists_contMDiffMap_zero_one_of_isClosed` (@exr:pou-lean).

## Mở rộng các hàm trơn

Một hàm trên một tập đóng $A \subseteq M$ là trơn trên $A$ khi mỗi điểm $p \in A$ có một lân cận mở $W_p$ trong $M$ và một hàm trơn trên $W_p$ trùng với $f$ trên $A \cap W_p$. Với một đa tạp con đóng, điều này giống như tính trơn của $f$ như một ánh xạ giữa các đa tạp, nhờ các bản đồ lát cắt của Chương 3.

::: proposition prop:pou-extension (Mở rộng các hàm trơn) {lean="none: thư viện này có các phân hoạch đơn vị trơn, nhưng không có kết quả này"}
Cho $A \subseteq M$ đóng, $f \colon A \to \mathbb{R}^k$ trơn trên $A$, và $U \supseteq A$ mở. Khi đó có một ánh xạ trơn $F \colon M \to \mathbb{R}^k$ với $F = f$ trên $A$ và $\operatorname{supp} F \subseteq U$.
:::

::: proof
Với mỗi $p \in A$, chọn $W_p$ và một hàm trơn $\tilde{f}_p$ trên $W_p$ trùng với $f$ trên $A \cap W_p$. Ta có thể thay $W_p$ bởi $W_p \cap U$. Các tập $W_p$, $p \in A$, và $M \setminus A$ tạo thành một phủ mở của $M$. Lấy một phân hoạch đơn vị trơn $(\psi_p)_{p \in A}$, $\psi_0$ phụ thuộc phủ này, và đặt
$$ F = \sum_{p \in A} \psi_p \tilde{f}_p , $$
trong đó mỗi số hạng bằng $0$ bên ngoài $W_p$. Mỗi số hạng trơn trên $M$ theo quy tắc dán theo giá, và tổng này hữu hạn địa phương, nên $F$ trơn. Với $x \in A$, $\psi_0(x) = 0$ và $\tilde{f}_p(x) = f(x)$ mỗi khi $\psi_p(x) \ne 0$, nên $F(x) = \sum_p \psi_p(x) f(x) = f(x)$. Giá của $F$ nằm trong hợp các giá của các $\psi_p$, hợp này đóng nhờ tính hữu hạn địa phương và nằm trong $U$.
:::

Tập $A$ phải đóng. Trên $A = (0, \infty) \subseteq \mathbb{R}$, một tập không đóng, hàm trơn $f(x) = 1/x$ không có mở rộng liên tục nào lên $\mathbb{R}$.

## Hàm vét cạn

::: definition def:pou-exhaustion (Hàm vét cạn)
Một hàm liên tục $f \colon M \to \mathbb{R}$ là một **hàm vét cạn** khi mỗi tập mức dưới $f^{-1}\big( (-\infty, c] \big)$, $c \in \mathbb{R}$, của nó đều compact.
:::

::: lean def:pou-exhaustion
:::

Trên một đa tạp compact, mọi hàm liên tục đều là hàm vét cạn. Trên $\mathbb{R}^n$, $f(\mathbf{x}) = \lVert \mathbf{x} \rVert^2$ là một hàm vét cạn, với các tập mức dưới là các quả cầu đóng. Trên khoảng mở $(0, 1)$, $f(x) = 1/x + 1/(1 - x)$ là một hàm vét cạn: nó tiến tới $\infty$ ở cả hai đầu. Một hàm vét cạn nhận giá trị lớn ở xa trong $M$. Nó đo một điểm cách một tập compact cố định bao xa, mà không cần khoảng cách nào trên $M$.

Một hàm vét cạn là một ánh xạ riêng theo nghĩa của G1 (@def:tcpt-proper). Một tập compact $K \subseteq \mathbb{R}$ nằm trong một $(-\infty, c]$ nào đó, nên $f^{-1}(K)$ là một tập con đóng của tập compact $f^{-1}\big( (-\infty, c] \big)$, và nó compact. Chiều ngược lại cần một cận dưới: một hàm riêng bị chặn dưới là một hàm vét cạn. Hàm $x \mapsto x$ trên $\mathbb{R}$ là riêng nhưng không phải là hàm vét cạn, vì $(-\infty, 0]$ không compact. Hàm $x \mapsto e^x$ không riêng, vì nghịch ảnh của $[0, 1]$ là $(-\infty, 0]$.

::: proposition prop:pou-exhaustion (Sự tồn tại của hàm vét cạn) {lean="none: thư viện này có các phân hoạch đơn vị trơn, nhưng không có kết quả này"}
Mỗi đa tạp trơn $M$ có một hàm vét cạn trơn $f \colon M \to [1, \infty)$.
:::

::: proof
Như trong chứng minh của @lem:pou-compact-exhaustion, có đếm được tập mở $V_1, V_2, \dots$ có bao đóng compact phủ $M$. Lấy một phân hoạch đơn vị trơn $(\psi_j)$ phụ thuộc $(V_j)$, và đặt
$$ f = \sum_{j \ge 1} j \, \psi_j . $$
Tổng này hữu hạn địa phương, nên $f$ trơn, và $f \ge \sum_j \psi_j = 1$. Cho $c \in \mathbb{R}$, và lấy một số nguyên $N \ge c$. Nếu $p \notin \bar{V}_1 \cup \dots \cup \bar{V}_N$ thì $\psi_j(p) = 0$ với $j \le N$, nên $f(p) = \sum_{j > N} j \psi_j(p) \ge (N + 1) \sum_{j > N} \psi_j(p) = N + 1 > c$. Vậy tập mức dưới $f^{-1}\big( (-\infty, c] \big)$ nằm trong tập compact $\bar{V}_1 \cup \dots \cup \bar{V}_N$. Nó đóng vì $f$ liên tục, nên nó compact.
:::

Các tập mức dưới $f^{-1}\big( (-\infty, j] \big)$ của một hàm vét cạn trơn tạo thành một dãy vét cạn compact, và định lý Sard của @sec:pou-sard sẽ làm cho biên của chúng trơn với hầu hết các mức. @sec:pou-whitney dùng một hàm vét cạn để nhúng một đa tạp không compact thành một tập con đóng của $\mathbb{R}^N$.

## Tập đóng như tập không điểm

Trên $\mathbb{R}$, một tập đóng có thể rất lởm chởm, như tập Cantor. Dù vậy, mỗi tập đóng là tập không điểm của một hàm trơn.

::: proposition prop:pou-zero-set (Tập đóng là tập không điểm)
Cho $A$ là một tập con đóng của một đa tạp trơn $M$. Khi đó có một hàm trơn $f \colon M \to [0, 1]$ với $f^{-1}(0) = A$.
:::

::: proof
Trước hết cho $M = \mathbb{R}^n$, và $W = \mathbb{R}^n \setminus A$. Tập mở $W$ là hợp của đếm được quả cầu mở $B_j = B_{r_j}(\mathbf{a}_j)$, chẳng hạn các quả cầu có tâm và bán kính hữu tỉ nằm trong $W$. Đặt $b_j(\mathbf{x}) = g\big( r_j^2 - \lVert \mathbf{x} - \mathbf{a}_j \rVert^2 \big)$, với hàm phẳng $g$ của @eq:pou-flat. Nó trơn, dương trên $B_j$ và bằng $0$ bên ngoài $B_j$. Cho $c_j$ là giá trị tuyệt đối lớn nhất của một đạo hàm riêng của $b_j$ có cấp không quá $j$; số này hữu hạn, vì các đạo hàm này liên tục và triệt tiêu bên ngoài quả cầu compact $\bar{B}_j$. Đặt
$$ f = \sum_{j \ge 1} \frac{b_j}{2^j (1 + c_j)} . $$
Với mỗi đa chỉ số $\alpha$, chuỗi các đạo hàm riêng $\partial^\alpha$ của các số hạng bị chặn trội bởi $\sum 2^{-j}$ kể từ $j = \lvert \alpha \rvert$, nên nó hội tụ đều. Theo @thm:uniform-limit-derivative, áp dụng cho từng biến một, $f$ trơn và các đạo hàm của nó là tổng các đạo hàm của các số hạng. Hàm $f$ dương đúng trên hợp của các $B_j$, tức là $W$. Ngoài ra $f \le \sum 2^{-j} \le 1$.

Bây giờ cho $M$ là một đa tạp. Lấy một phủ mở của $M$ bởi các miền của các bản đồ $(U_i, \varphi_i)$ và một phân hoạch đơn vị trơn $(\psi_i)$ phụ thuộc phủ đó. Tập $\varphi_i(U_i \setminus A)$ mở trong $\mathbb{R}^n$, nên bước thứ nhất cho một hàm trơn $f_i \colon \mathbb{R}^n \to [0, 1]$ dương đúng trên tập đó. Đặt $f = \sum_i \psi_i \, (f_i \circ \varphi_i)$, mỗi số hạng được đặt bằng $0$ bên ngoài $U_i$. Nó trơn và nhận giá trị trong $[0, 1]$. Nếu $p \in A$ thì mỗi số hạng triệt tiêu tại $p$. Nếu $p \notin A$ thì có $\psi_i(p) > 0$, nên $p \in U_i \setminus A$ và $f_i(\varphi_i(p)) > 0$. Vậy $f(p) > 0$.
:::

::: lean prop:pou-zero-set
:::

Vậy trên một đa tạp, các tập đóng chính là các tập không điểm của các hàm trơn. Tập không điểm của các hàm giải tích đặc biệt hơn nhiều: trên $\mathbb{R}$, chúng rời rạc hoặc là toàn bộ $\mathbb{R}$.

## Dán

Một phân hoạch đơn vị dán được các đối tượng địa phương mỗi khi các đối tượng đó có thể cộng lại với các trọng số trong $[0, 1]$, và tính chất ta muốn vẫn còn sau những tổng như vậy. Chương 7 dùng điều này để dựng một mêtric Riemann, tức một tích trong trên mỗi không gian tiếp xúc thay đổi trơn theo điểm. Trong một bản đồ $(U_\alpha, \varphi_\alpha)$, ta có tích trong của $\mathbb{R}^n$, được chuyển sang $T_pM$ bởi $d(\varphi_\alpha)_p$. Gọi nó là $\langle \cdot, \cdot \rangle_\alpha$. Khi đó
$$ \langle v, w \rangle_p = \sum_\alpha \psi_\alpha(p) \, \langle v, w \rangle_{\alpha, p} $$
lại là một tích trong trên $T_pM$: nó đối xứng và song tuyến tính, và $\langle v, v \rangle_p > 0$ với $v \ne 0$, vì mỗi số hạng ít nhất bằng $0$ và một số hạng nào đó với $\psi_\alpha(p) > 0$ là dương. Tổ hợp lồi của các tích trong là tích trong.

Không phải tính chất nào cũng còn lại. Một trường vectơ không có không điểm tồn tại trong mỗi bản đồ của $S^2$, dưới dạng một trường hằng. Một tổng các vectơ khác không với trọng số dương có thể bằng $0$, nên dán các trường như vậy có thể tạo ra không điểm. G3 đã chứng minh rằng mọi trường vectơ trên $S^2$ đều có một không điểm, nên thất bại này không thể sửa được. Tính khác không không phải là một điều kiện lồi, và phân hoạch đơn vị chỉ dán được các điều kiện lồi.

::: check chk:pou-uses
1. Tìm một hàm bướu trên $\mathbb{R}$ cho $[-1, 1]$ có giá trong $(-2, 2)$, bằng hàm bậc thang $h$.
2. Hàm $f(x, y) = x^2 + y^4$ có phải là hàm vét cạn trên $\mathbb{R}^2$ không? Còn $f(x, y) = x^2$ thì sao?
3. Chứng minh rằng một hàm vét cạn trơn trên một đa tạp không compact thì không bị chặn trên.
:::
