---
title: "Đặc trưng Euler"
source: content/G5-algebraic-topology/08-cellular-homology/05-cell-euler.md
source_hash: "174b16a6"
translator: agent
reviewed_by: ""
---

Khối hai mươi mặt và mặt cầu với hai ô cho cùng một số $2$ trong @sec:cell-examples. Đồng điều tế bào giải thích vì sao, và nó cho thấy không có cấu trúc ô nào khác trên mặt cầu có thể cho một số khác.

::: definition def:cell-euler (Đặc trưng Euler của một phức CW)
Cho $X$ là một phức CW hữu hạn với $c_k$ ô có số chiều $k$. Số nguyên sau đây là **đặc trưng Euler của một phức CW** $X$:
$$ \chi(X) = \sum_{k \ge 0} (-1)^k c_k = c_0 - c_1 + c_2 - \cdots . $$
:::

::: lean def:cell-euler
:::

Theo định nghĩa, $\chi(X)$ phụ thuộc vào các ô. Định lý tiếp theo cho thấy nó chỉ phụ thuộc vào đồng điều của $X$, do đó chỉ phụ thuộc vào kiểu đồng luân của nó. Đây là lời hứa của G3, Mục 10.4, nơi số $V - E + F$ của một mặt được tam giác phân đã được chứng tỏ là như nhau với mọi phép tam giác phân nhờ độ cong, và chỉ cho các mặt trơn.

::: theorem thm:cell-euler-invariance (Đặc trưng Euler là một bất biến đồng luân) {lean="none: chứng minh cần đồng điều tế bào, mà Mathlib không có"}
Cho $X$ là một phức CW hữu hạn. Khi đó
$$ \chi(X) = \sum_{k \ge 0} (-1)^k b_k(X) , $$ {#eq:cell-euler-betti}
trong đó $b_k(X)$ là số Betti của @def:shom-betti. Vậy hai phức CW hữu hạn có cùng kiểu đồng luân thì có cùng đặc trưng Euler, bất kể các ô của chúng là gì.
:::

::: proof
Cho $N$ là số chiều của $X$, và cho $D_k$ là ma trận nguyên của $d_k$ trong cơ sở gồm các ô, với $c_{k-1}$ hàng và $c_k$ cột. Xem $D_k$ như một ánh xạ tuyến tính $\mathbb{Q}^{c_k} \to \mathbb{Q}^{c_{k-1}}$, với hạng $r_k$ và số khuyết $z_k = \dim \ker D_k$. Đặt $r_0 = r_{N+1} = 0$. Theo định lý hạng và số khuyết, $c_k = z_k + r_k$ với mỗi $k$.

Hạng $r_k$ cũng là số các nhân tử bất biến của $D_k$, vì dạng chuẩn Smith đạt được bằng các phép biến đổi hàng và cột khả nghịch. Vậy @thm:shom-snf-homology và @thm:cell-cellular-singular cho $b_k(X) = c_k - r_k - r_{k+1} = z_k - r_{k+1}$. Do đó
$$ \sum_k (-1)^k c_k = \sum_k (-1)^k (b_k + r_{k+1} + r_k) = \sum_k (-1)^k b_k + \sum_k (-1)^k (r_k + r_{k+1}) . $$
Trong tổng cuối, mỗi $r_k$ với $1 \le k \le N$ xuất hiện hai lần, với các dấu $(-1)^k$ và $(-1)^{k-1}$, nên tổng đó bằng $0$. Các không gian tương đương đồng luân có đồng điều đẳng cấu (@thm:shom-homotopy-invariance), nên vế phải của @eq:cell-euler-betti chỉ phụ thuộc vào kiểu đồng luân.
:::

Phép tính tương tự là @prop:shom-euler cho mọi phức xích tự do hữu hạn. Trên một trường, đó là phát biểu của @exr:quo-alternating-proof, áp dụng cho các dãy khớp $0 \to \ker D_k \to \mathbb{Q}^{c_k} \to \operatorname{im} D_k \to 0$. Bước $c_k = z_k + r_k$ là bước mà @exr:cell-lean-rank-nullity kiểm tra trong Lean.

::: algorithm alg:cell-euler (Đặc trưng Euler theo hai cách)
1. đầu vào: các số ô $c_0, \ldots, c_N$ và các ma trận biên $D_1, \ldots, D_N$ của một phức CW hữu hạn
2. đặt $\chi_1 = \sum_k (-1)^k c_k$
3. tìm các số Betti $b_k$ bằng @alg:shom-homology, và đặt $\chi_2 = \sum_k (-1)^k b_k$
4. trả về $\chi_1$ và $\chi_2$; theo @thm:cell-euler-invariance chúng bằng nhau
:::

Các hàm `EulerCells` và `EulerBetti` của gói `cellular` tính $\chi_1$ và $\chi_2$. Với $\mathbb{R}P^n$, các ô cho $1 - 1 + 1 - \cdots \pm 1$, bằng $1$ khi $n$ chẵn và bằng $0$ khi $n$ lẻ. Các số Betti của @prop:cell-rpn cho cùng kết quả: $b_0 = 1$, và $b_n = 1$ khi $n$ lẻ. Với $\mathbb{C}P^n$ cả hai cách đều cho $n + 1$. Các mặt của @prop:cell-surfaces cho $\chi(S^2) = 2$, $\chi(M_g) = 1 - 2 g + 1 = 2 - 2 g$ và $\chi(N_h) = 2 - h$. Mặt xuyến $T^n$ với $n \ge 1$ cho $\sum_k (-1)^k \binom{n}{k} = 0$.

## Các khối đa diện

Một khối đa diện lồi $P$ trong $\mathbb{R}^3$ có $V$ đỉnh, $E$ cạnh và $F$ mặt. Chọn một điểm $o$ bên trong $P$. Mỗi tia xuất phát từ $o$ gặp biên $\partial P$ tại đúng một điểm, do tính lồi, và điều này cho một phép đồng phôi từ $\partial P$ lên mặt cầu đơn vị tâm $o$. Các đỉnh, các cạnh mở và các mặt mở là các ô của một cấu trúc CW trên $\partial P$. Mỗi mặt là một đa giác lồi, một đĩa đóng có biên là một chu trình các cạnh.

::: corollary cor:cell-euler-polyhedra (Công thức Euler) {lean="none: chứng minh cần tính bất biến của đặc trưng Euler, mà thư viện này chưa phát biểu"}
Với một khối đa diện lồi có $V$ đỉnh, $E$ cạnh và $F$ mặt, $V - E + F = 2$.
:::

::: proof
Các ô của $\partial P$ cho $\chi(\partial P) = V - E + F$. Theo @thm:cell-euler-invariance, số này bằng $\chi$ của cấu trúc trên $S^2$ với một điểm và một ô $2$ chiều, tức là $1 + 1 = 2$.
:::

@fig:cell-polyhedra liệt kê năm khối Platon. Chúng có $(V, E, F)$ bằng $(4, 6, 4)$, $(8, 12, 6)$, $(6, 12, 8)$, $(20, 30, 12)$ và $(12, 30, 20)$, và mỗi khối cho $2$. Euler phát biểu công thức này năm 1758 cho mọi khối đa diện lồi. Tính lồi chỉ có vai trò qua phép đồng phôi với $S^2$. Một mặt xuyến đa diện, chẳng hạn một khung tranh dựng từ các ống vuông, có $V - E + F = 0 = \chi(T^2)$.

::: figure fig:cell-polyhedra {fig=g5-cell-polyhedra width=1}
Năm khối Platon với số đỉnh, số cạnh và số mặt của chúng. Khối tứ diện $4 - 6 + 4$, khối lập phương $8 - 12 + 6$, khối bát diện $6 - 12 + 8$, khối mười hai mặt $20 - 30 + 12$, khối hai mươi mặt $12 - 30 + 20$. Mỗi tổng đan dấu bằng $2$, đặc trưng Euler của mặt cầu.
:::

Lập luận tương tự đúng trong mọi số chiều. Biên của một đa diện lồi có số chiều $d$ đồng phôi với $S^{d-1}$, và các mặt có số chiều $k < d$ của nó là các ô. Nếu nó có $f_k$ mặt có số chiều $k$ thì
$$ f_0 - f_1 + f_2 - \cdots + (-1)^{d-1} f_{d-1} = \chi(S^{d-1}) = 1 + (-1)^{d-1} . $$ {#eq:cell-euler-poincare}
Khối lập phương $4$ chiều có $16$ đỉnh, $32$ cạnh, $24$ hình vuông và $8$ khối lập phương trên biên của nó, và $16 - 32 + 24 - 8 = 0$. Poincaré đã chứng minh công thức @eq:cell-euler-betti cho các phức của ông [@poincare1895; @poincare1899b], và @eq:cell-euler-poincare là một trong những ứng dụng đầu tiên của nó. @exr:cell-compute-polytopes kiểm tra nó trên thêm nhiều ví dụ.

## Các phép phủ

Một phép phủ $k$ lá của một phức hữu hạn nâng mỗi ô lên $k$ lần. Vậy nó nhân mọi số đếm $c_n$ với $k$.

::: proposition prop:cell-covering-euler (Đặc trưng Euler của một phép phủ) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $X$ là một phức CW hữu hạn liên thông, và cho $p \colon \tilde{X} \to X$ là một ánh xạ phủ $k$ lá, $1 \le k < \infty$. Khi đó $\tilde{X}$ là một phức CW hữu hạn với $k c_n$ ô có số chiều $n$, trong đó $c_n$ là số ô $n$ chiều của $X$. Do đó $\chi(\tilde{X}) = k \, \chi(X)$.
:::

::: proof
Cho $\Phi_\alpha \colon D^n \to X$ là một ánh xạ đặc trưng. Đĩa $D^n$ đơn liên và liên thông đường địa phương. Vậy với mỗi điểm trong $k$ điểm $\tilde{x}$ nằm trên $\Phi_\alpha(0)$, có đúng một phép nâng $\tilde{\Phi}$ của $\Phi_\alpha$ với $\tilde{\Phi}(0) = \tilde{x}$ (@cor:covr-simply-connected-lift). Hai phép nâng như vậy mà trùng nhau tại một điểm thì bằng nhau, theo tính duy nhất trong @thm:covr-lifting-criterion, nên ảnh của đĩa mở qua chúng rời nhau. Mỗi điểm $\tilde{y}$ nằm trên ô mở $e_\alpha$ thuộc một trong các ảnh này. Thật vậy, nếu $p(\tilde{y}) = \Phi_\alpha(u)$ thì phép nâng với $\tilde{\Phi}(u) = \tilde{y}$ là một trong $k$ phép nâng. Trên đĩa mở, mỗi phép nâng là đơn ánh, vì $\Phi_\alpha$ là đơn ánh.

Vậy $\tilde{X}$ là hợp rời của $k c_n$ ô mở $\tilde{\Phi}(\operatorname{int} D^n)$. Đặt $\tilde{X}^n = p^{-1}(X^n)$. Mỗi phép nâng biến $S^{n-1}$ vào $\tilde{X}^{n-1}$, vì $\Phi_\alpha$ biến nó vào $X^{n-1}$. Không gian $X$ là compact Hausdorff (@prop:cw-finite-hausdorff). Một không gian phủ của một không gian Hausdorff là Hausdorff, và $\tilde{X}^n$ là một hợp hữu hạn của các ảnh compact $\tilde{\Phi}(D^m)$ với $m \le n$. Vậy @lem:cw-recognize cho thấy $\tilde{X}^n$ thu được từ $\tilde{X}^{n-1}$ bằng cách dán các ô đã nâng dọc theo hạn chế của chúng trên $S^{n-1}$. Phức này hữu hạn, nên điều kiện 3 của @def:cw-complex được thỏa mãn. Phép đếm ô cho $\chi(\tilde{X}) = \sum_n (-1)^n k c_n = k \, \chi(X)$.
:::

@fig:cell-covering cho thấy một phép phủ kép $M_3 \to M_2$. Đặt $M_3$ trong không gian với một phép quay $\rho$ góc $\pi$ quanh một trục đi qua lỗ ở giữa của nó, trục này không gặp mặt tại điểm nào. Không gian quỹ đạo là $M_2$. Phép phủ nhân đặc trưng Euler $-2$ của $M_2$ với $2$, thành $-4 = \chi(M_3)$. Tổng quát, $\chi(\tilde{X}) = k \chi(X)$ buộc $2 - 2 \tilde{g} = k (2 - 2 g)$ với một phép phủ $M_{\tilde{g}} \to M_g$. Vậy $\tilde{g} = k (g - 1) + 1$, và một mặt $M_{\tilde{g}}$ phủ mặt xuyến chỉ khi $\tilde{g} = 1$. Mặt cầu không phủ mặt $M_g$ hay $N_h$ nào ngoài chính nó và $N_1 = \mathbb{R}P^2$, vì $2 = k \chi(X)$ buộc $k \le 2$.

::: figure fig:cell-covering {fig=g5-cell-covering width=0.9}
Một phép phủ kép của mặt $M_2$ có giống $2$ bởi mặt $M_3$ có giống $3$. Phép quay góc $\pi$ quanh trục thẳng đứng đi qua lỗ ở giữa của $M_3$ không có điểm bất động nào trên mặt. Nó hoán đổi hai quai bên ngoài và biến quai ở giữa thành chính nó. Mỗi ô của $M_2$ có hai phép nâng, và $\chi(M_3) = -4 = 2 \chi(M_2)$.
:::

Mệnh đề này một lần nữa cho hạng của một nhóm con của một nhóm tự do. Cho $X$ là bó $n$ đường tròn, với một đỉnh và $n$ cạnh, nên $\chi(X) = 1 - n$ và $\pi_1(X) = F_n$. Một nhóm con $H$ có chỉ số $k$ ứng với một phép phủ liên thông $\tilde{X} \to X$ có $k$ lá (@thm:covr-classification, @prop:covr-sheets). Không gian phủ là một đồ thị liên thông, đồ thị Schreier của nó (@prop:covr-schreier). Theo @prop:cw-graph-bouquet, nó có kiểu đồng luân của một bó $1 - \chi(\tilde{X})$ đường tròn: các cạnh nằm ngoài một cây tối đại, cây này có $c_0 - 1$ cạnh. Vậy $H \cong \pi_1(\tilde{X})$ là nhóm tự do có hạng
$$ 1 - \chi(\tilde{X}) = 1 - k (1 - n) = k (n - 1) + 1 , $$
công thức của @prop:pres-schreier-index. Với $n = 2$ và $k = 2$, hạng là $3$: một nhóm con chỉ số $2$ trong $F_2$ là nhóm tự do trên ba phần tử.

::: check chk:cell-euler
1. Hãy tìm $\chi$ của $S^1 \times S^1 \times S^2$ từ các ô và từ các số Betti.
2. Một quả bóng đá được khâu từ các ngũ giác và lục giác, với ba mặt tại mỗi đỉnh. Hãy dùng $V - E + F = 2$ để chứng tỏ rằng nó có $12$ ngũ giác.
3. Chai Klein $N_2$ có thể phủ $\mathbb{R}P^2$ không? $N_3$ có thể phủ $N_2$ không?
:::
