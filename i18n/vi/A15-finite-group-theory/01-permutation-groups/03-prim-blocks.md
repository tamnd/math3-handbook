---
title: "Khối và nhóm nguyên thủy"
source: content/A15-finite-group-theory/01-permutation-groups/03-prim-blocks.md
source_hash: "038654f3"
translator: agent
reviewed_by: ""
---

Hãy tô xen kẽ màu đỏ và màu xanh cho các đỉnh $0, 1, \dots, 5$ của một hình lục giác. Mỗi phép đối xứng trong 12 phép đối xứng của hình lục giác giữ nguyên các màu hoặc đổi chỗ hai màu. Bây giờ, thay vì tô màu, hãy nối các đỉnh đối diện bằng một đoạn thẳng. Mỗi phép đối xứng hoán vị ba đoạn thẳng này. Vậy $D_6$ giữ nguyên hai cách chia sáu đỉnh, thành hai tam giác và thành ba cặp. @fig:prim-blocks vẽ hai cách chia đó.

::: figure fig:prim-blocks {fig=a15-prim-blocks width=0.9}
Hai hệ khối của $D_6$ trên các đỉnh của một hình lục giác. Trái: ba khối, mỗi khối gồm hai đỉnh đối diện. Phải: hai khối, mỗi khối gồm ba đỉnh, một khối vẽ bằng các điểm đặc và một khối vẽ bằng các điểm rỗng.
:::

Cách chia thành $\{0, 1\}, \{2, 3\}, \{4, 5\}$ thì khác. Phép quay 60 độ gửi $\{0, 1\}$ tới $\{1, 2\}$, và tập này có điểm chung với hai trong ba phần.

## Khối

::: definition def:prim-block (Khối, hệ khối) {lean="none: Mathlib có cả hai khái niệm, và chưa có liên kết nào của sách này trỏ tới chúng"}
Cho $G$ tác động bắc cầu lên $X$. Một **khối của nhóm hoán vị**, gọi tắt là *khối*, là một tập con khác rỗng $B$ của $X$ sao cho với mỗi $g \in G$, hoặc $gB = B$ hoặc $gB \cap B = \varnothing$. Các tập một điểm và tập $X$ là các khối *tầm thường*. Một **hệ khối** là một phân hoạch của $X$ mà các phần của nó được $G$ hoán vị.
:::

Hai khái niệm này ăn khớp với nhau. Nếu $B$ là một khối, thì các ảnh $gB$ của nó tạo thành một hệ khối: nếu hai ảnh $gB$ và $hB$ có một điểm chung, thì $h^{-1}gB \cap B \ne \varnothing$, nên $gB = hB$. Các ảnh phủ $X$, vì $G$ bắc cầu. Ngược lại, mỗi phần của một hệ khối là một khối, vì một phần tử $g$ gửi một phần tới một phần, và hai phần bằng nhau hoặc rời nhau. Mọi ảnh của $B$ có cùng số điểm. Vậy $|B|$ chia hết $|X|$, và số khối là $|X|/|B|$.

## Khối và nhóm con

Các khối chứa một điểm $x$ cho trước có thể đọc được từ các nhóm con của $G$. Cầu nối là nhóm con ổn định $G_{\{B\}}$ của tập $B$.

::: theorem thm:prim-blocks (Các khối và các nhóm con chứa một nhóm con ổn định) {lean="none: Mathlib có điều này dưới dạng một đẳng cấu thứ tự, và liên kết chưa được tạo"}
Cho $G$ tác động bắc cầu lên $X$, và cho $x \in X$. Ánh xạ $B \mapsto G_{\{B\}}$ là một song ánh từ tập các khối chứa $x$ tới tập các nhóm con $H$ với $G_x \le H \le G$. Ánh xạ ngược của nó gửi $H$ tới quỹ đạo $Hx$. Nếu $B$ tương ứng với $H$, thì $|B| = |H : G_x|$. Một khối $B$ nằm trong một khối $B'$ khi và chỉ khi $G_{\{B\}} \le G_{\{B'\}}$.
:::

::: proof
Cho $B$ là một khối với $x \in B$, và đặt $H = G_{\{B\}}$. Nếu $g \in G_x$, thì $x$ nằm trong $gB$ và trong $B$. Vậy $gB = B$ và $g \in H$. Điều này cho thấy $G_x \le H$. Tiếp theo ta chứng minh $Hx = B$. Ta có $Hx \subseteq B$ vì $hx \in hB = B$ với $h \in H$. Lấy $y \in B$, và chọn $g \in G$ với $gx = y$. Khi đó $y \in gB \cap B$, nên $gB = B$, $g \in H$ và $y \in Hx$.

Ngược lại, cho $G_x \le H \le G$ và $B = Hx$. Giả sử $gB$ và $B$ có một điểm chung $ghx = h'x$ với $h, h' \in H$. Khi đó $h'^{-1}gh$ giữ cố định $x$, nên nó nằm trong $G_x \le H$, và $g \in H$. Do đó $gB = gHx = Hx = B$. Vậy $B$ là một khối. Ta cũng đã chứng minh rằng $gB = B$ kéo theo $g \in H$, và do đó $G_{\{B\}} = H$.

Vậy hai ánh xạ là ngược của nhau. Định lý quỹ đạo-nhóm con ổn định cho $H$ trên $B = Hx$ cho $|B| = |H : G_x|$. Nếu $H \le H'$, thì $Hx \subseteq H'x$. Nếu $B \subseteq B'$ là hai khối chứa $x$ và $gB = B$, thì $gB'$ và $B'$ có điểm chung $gx \in B$, nên $gB' = B'$.
:::

::: example ex:prim-hexagon-lattice (Các khối của hình lục giác)
Trong $D_6$, gọi $\rho$ là phép quay $t \mapsto t + 1$ và $\sigma$ là phép phản xạ $t \mapsto -t$. Nhóm con ổn định của 0 là $\langle \sigma \rangle$. Một nhóm con chứa $\sigma$ có dạng $\langle \rho^d, \sigma \rangle$ với $d$ là một ước của 6, vì các phép quay của nó tạo thành một nhóm cyclic. Vậy có bốn nhóm con như thế, và chúng cho bốn khối chứa đỉnh 0:
$$
\begin{array}{lcccc} \text{nhóm con} & \langle \sigma \rangle & \langle \rho^3, \sigma \rangle & \langle \rho^2, \sigma \rangle & D_6 \\ \text{cấp} & 2 & 4 & 6 & 12 \\ \text{khối} & \{0\} & \{0, 3\} & \{0, 2, 4\} & X \end{array}
$$
@fig:prim-lattice vẽ các nhóm con bên cạnh các khối. Ngoài hai hệ khối của @fig:prim-blocks và hai hệ khối tầm thường, hình lục giác không có hệ khối nào khác.
:::

::: figure fig:prim-lattice {fig=a15-prim-lattice width=0.9}
Trái: các nhóm con của $D_6$ chứa nhóm con ổn định $\langle \sigma \rangle$ của đỉnh 0. Mỗi đoạn thẳng nối một nhóm con với một nhóm con lớn hơn ở phía trên, và số ghi cạnh đoạn thẳng là chỉ số. Phải: các khối tương ứng chứa đỉnh 0, với các đoạn thẳng giống như vậy cho quan hệ bao hàm. Số ghi cạnh đoạn thẳng là thương của hai cỡ.
:::

## Nhóm nguyên thủy

::: definition def:prim-primitive (Nhóm nguyên thủy) {lean="none: Mathlib có các tác động nguyên thủy, và liên kết chưa được tạo"}
Cho $G$ tác động bắc cầu lên một tập $X$ với $|X| \ge 2$. Tác động là *nguyên thủy* nếu nó chỉ có các khối tầm thường, và là *không nguyên thủy* nếu ngược lại. Một **nhóm hoán vị nguyên thủy** là một nhóm con của $\operatorname{Sym}(X)$ có tác động lên $X$ là nguyên thủy.
:::

Từ "nguyên thủy" chỉ dùng cho các tác động bắc cầu. Một nhóm giữ cố định cả hai điểm của một tập hai điểm chỉ giữ nguyên các cách chia tầm thường, nhưng ta vẫn không gọi nó là nguyên thủy.

::: corollary cor:prim-maximal (Nhóm con ổn định tối đại) {lean="none: Mathlib có điều này cho các tác động nguyên thủy của nó, và liên kết chưa được tạo"}
Cho $G$ tác động bắc cầu lên $X$ với $|X| \ge 2$. Tác động là nguyên thủy khi và chỉ khi $G_x$ là một nhóm con tối đại của $G$.
:::

::: proof
Theo @thm:prim-blocks, các khối chứa $x$ tương ứng với các nhóm con nằm giữa $G_x$ và $G$. Khối $\{x\}$ tương ứng với $G_x$, và $X$ tương ứng với $G$. Vậy $\{x\}$ và $X$ là các khối duy nhất chứa điểm $x$ khi và chỉ khi không có nhóm con nào nằm thực sự ở giữa. Mỗi khối có một ảnh chứa $x$, nên chỉ cần xét điểm $x$ là đủ cho mọi khối.
:::

Vậy phân loại các tác động nguyên thủy cũng là phân loại các nhóm con tối đại. Đây là lý do khiến các nhóm nguyên thủy quan trọng đối với cấu trúc của mọi nhóm hữu hạn.

::: proposition prop:prim-two-transitive (Hai nguồn nhóm nguyên thủy) {lean="none: Mathlib có phần thứ nhất, và liên kết chưa được tạo"}
1. Một tác động 2-bắc cầu (@def:indr-doubly-transitive) là nguyên thủy.
2. Một tác động bắc cầu trên một tập có số điểm là số nguyên tố thì nguyên thủy.
:::

::: proof
Với phần 1, cho $B$ là một khối có hai điểm khác nhau $x$ và $y$, và cho $z$ là một điểm thứ ba. Có một $g \in G$ với $gx = x$ và $gy = z$. Khi đó $x \in gB \cap B$, nên $gB = B$ và $z \in B$. Do đó $B = X$. Với phần 2, cỡ của một khối chia hết số nguyên tố $|X|$.
:::

Chiều ngược lại của phần 1 không đúng. Nhóm nhị diện $D_5$ nguyên thủy trên năm đỉnh của một hình ngũ giác, theo phần 2. Nhưng nó không thể gửi hai đỉnh kề nhau tới hai đỉnh không kề nhau.

Ở Mục 1.1 ta đã thấy bằng tay rằng nhóm của hai cách tráo $r$ và $s$ là 2-bắc cầu. Vậy nó nguyên thủy. Nhóm của hai cách tráo hoàn hảo có các khối $\{t, 11 - t\}$ nên không nguyên thủy.

## Nhóm con chuẩn tắc

Các quỹ đạo của một nhóm con $H$ của $G$ không nhất thiết là khối. Trong $D_6$, phép phản xạ $\sigma$ có các quỹ đạo $\{0\}, \{1, 5\}, \{2, 4\}, \{3\}$. Chúng thậm chí không có cùng cỡ. Với một nhóm con chuẩn tắc thì điều này không thể xảy ra.

::: theorem thm:prim-normal-transitive (Quỹ đạo của một nhóm con chuẩn tắc) {lean="none: Mathlib có phần thứ nhất cho các khối, và liên kết chưa được tạo"}
Cho $G$ tác động bắc cầu lên $X$, và cho $N$ là một nhóm con chuẩn tắc của $G$. Khi đó các quỹ đạo của $N$ tạo thành một hệ khối. Nếu $G$ là một nhóm hoán vị nguyên thủy và $N \ne 1$, thì $N$ bắc cầu trên $X$.
:::

::: proof
Với $g \in G$ và $x \in X$ ta có $g(Nx) = (gNg^{-1})gx = N(gx)$. Vậy $g$ gửi một quỹ đạo của $N$ tới một quỹ đạo của $N$, và các quỹ đạo tạo thành một hệ khối. Giả sử $G$ nguyên thủy. Khi đó hoặc mỗi quỹ đạo của $N$ có một điểm, hoặc $X$ là một quỹ đạo. Trong trường hợp thứ nhất, mỗi phần tử của $N$ giữ cố định mọi điểm, và $N = 1$, vì $G$ là một nhóm con của $\operatorname{Sym}(X)$.
:::

Định lý này là công cụ chính của chương. Nó nói rằng một nhóm nguyên thủy không có nhóm con chuẩn tắc nhỏ: theo @lem:prim-transitive, mỗi nhóm con chuẩn tắc $N \ne 1$ thỏa mãn $G = NG_x$, và cấp của nó là một bội của $|X|$.

::: pitfall pit:prim-quasiprimitive (Điều ngược lại không đúng)
Có thể xảy ra trường hợp mọi nhóm con chuẩn tắc khác 1 đều bắc cầu mà nhóm vẫn không nguyên thủy. Cho $A_5$ tác động lên các lớp kề của một nhóm con $H$ cấp 5. Bậc là 12, và tác động trung thành vì $A_5$ là nhóm đơn. Nhóm con chuẩn tắc duy nhất khác 1 là chính $A_5$, và nó bắc cầu. Nhưng $H$ nằm trong một nhóm con nhị diện cấp 10, nên $H$ không tối đại và có các khối gồm hai điểm. Bạn có thể thấy tác động này trên mười hai đỉnh của một khối hai mươi mặt đều, và các khối là sáu cặp đỉnh đối diện.
:::

Các nhóm bắc cầu nhỏ nhất là các nhóm chính quy.

::: corollary cor:prim-regular-primitive (Chính quy và nguyên thủy) {lean="none: một hệ quả ngắn mà không thư viện nào về sau dùng"}
Một tác động chính quy của $G \ne 1$ là nguyên thủy khi và chỉ khi $|G|$ là một số nguyên tố.
:::

::: proof
Nhóm con ổn định là $1$. Nó tối đại khi và chỉ khi $G$ không có nhóm con nào khác $1$ và $G$. Khi đó $G$ được sinh bởi một phần tử $a \ne 1$ bất kỳ, và một nhóm cyclic không có nhóm con nào khác thì có cấp nguyên tố. Ngược lại, một nhóm có cấp nguyên tố không có nhóm con nào khác.
:::

::: check chk:prim-blocks
1. Nhóm $D_4$ tác động lên các đỉnh $0, 1, 2, 3$ của một hình vuông. Tìm mọi khối chứa 0, và các nhóm con tương ứng với chúng.
2. Một nhóm bắc cầu trên 12 điểm có một khối gồm 3 điểm và một khối gồm 4 điểm, và cả hai chứa điểm $x$. Chứng minh rằng giao của chúng là một khối. Giao đó có bao nhiêu điểm?
3. Cho $N \ne 1$ là một nhóm con chuẩn tắc của một nhóm nguyên thủy bậc 10. Theo @thm:prim-normal-transitive, những cấp nào từ 1 đến 40 là có thể đối với $N$?
:::
