---
title: Không gian chính quy hoàn toàn
source: content/G1-topology/07-urysohn-tietze/05-ury-completely-regular.md
source_hash: "04841942"
translator: agent
reviewed_by: ""
---

Bổ đề Urysohn tách hai tập đóng bằng một hàm trong một không gian chuẩn tắc. Tính chuẩn tắc là một điều kiện mạnh, và nó không truyền sang không gian con và tích, như Chương 6 đã chỉ ra. Một điều kiện yếu hơn chỉ đòi một hàm giữa một điểm và một tập đóng. Nó truyền sang không gian con và tích, và nó là điều kiện mà các chương sau dùng.

::: definition def:ury-completely-regular (Không gian chính quy hoàn toàn)
Một không gian $T_1$ $X$ là **chính quy hoàn toàn** khi với mỗi tập đóng $F$ và mỗi điểm $x \notin F$ có một hàm liên tục $f \colon X \to [0, 1]$ với $f(x) = 0$ và $f = 1$ trên $F$.
:::

::: lean def:ury-completely-regular
:::

Không gian chính quy hoàn toàn còn được gọi là không gian Tychonoff, theo tên Tychonoff, người đã nghiên cứu chúng năm 1930 [@tychonoff1930], và không gian $T_{3\frac12}$, vì chúng nằm giữa các không gian chính quy và các không gian chuẩn tắc.

::: proposition prop:ury-hierarchy (Không gian chính quy hoàn toàn)
1. Một không gian chuẩn tắc là chính quy hoàn toàn.
2. Một không gian chính quy hoàn toàn là chính quy.
3. Một không gian con của một không gian chính quy hoàn toàn là chính quy hoàn toàn, và một tích của các không gian chính quy hoàn toàn là chính quy hoàn toàn.
:::

::: proof
1. Trong một không gian $T_1$ tập một điểm $\{ x \}$ đóng, nên @thm:ury-urysohn áp dụng được cho $\{ x \}$ và $F$.

2. Đây là @exr:ury-cr-regular.

3. Tính chất $T_1$ truyền sang không gian con và tích theo @prop:sax-products. Cho $A$ là một không gian con của $X$, cho $F$ đóng trong $A$ và $x \in A \setminus F$. Khi đó $F = C \cap A$ với $C$ đóng trong $X$ và $x \notin C$. Một hàm cho $x$ và $C$ trên $X$, thu hẹp về $A$, là một hàm cho $x$ và $F$.

Với một tích $X = \prod_i X_i$, cho $F$ đóng và $x \notin F$. Tập mở $X \setminus F$ chứa một tập mở cơ sở $\prod_i U_i$ chứa $x$, với $U_i = X_i$ khi $i$ nằm ngoài một tập hữu hạn $K$. Nếu $K$ rỗng thì $F$ rỗng và $f = 0$ là được. Nếu không, với mỗi $k \in K$ chọn một hàm liên tục $f_k \colon X_k \to [0, 1]$ với $f_k(x_k) = 0$ và $f_k = 1$ trên $X_k \setminus U_k$, và đặt $f(y) = \max_{k \in K} f_k(y_k)$. Nó liên tục theo @exr:tmap-subbasis-order, và $f(x) = 0$. Một điểm $y \in F$ không thuộc $\prod_i U_i$, nên $y_k \notin U_k$ với một $k \in K$ nào đó, và $f(y) = 1$.
:::

::: lean prop:ury-hierarchy
:::

Vậy một không gian con của một không gian chuẩn tắc là chính quy hoàn toàn, ngay cả khi nó không chuẩn tắc. Cả bốn bao hàm trong @fig:ury-hierarchy đều thực sự.

- Đường thẳng Sorgenfrey $\mathbb{R}_{\ell}$ chuẩn tắc, nên bình phương $\mathbb{R}_{\ell}^2$ của nó chính quy hoàn toàn theo phần 3. Nó không chuẩn tắc theo @prop:sax-sorgenfrey-plane. @exr:ury-sorgenfrey-cr cho một chứng minh trực tiếp rằng $\mathbb{R}_{\ell}$ chính quy hoàn toàn.
- Mặt phẳng Moore chính quy hoàn toàn, theo @exr:ury-moore-cr, và nó không chuẩn tắc theo @prop:sax-moore-plane.
- Có những không gian chính quy nhưng không chính quy hoàn toàn. Năm 1946 Hewitt đưa ra một không gian chính quy có nhiều hơn một điểm, trên đó mỗi hàm liên tục vào $\mathbb{R}$ đều là hằng [@hewitt1946]. Một không gian như vậy có quá ít hàm để tách các điểm của nó khỏi các tập đóng của nó. Cách dựng dài, và ta không trình bày nó.

::: figure fig:ury-hierarchy {fig=g1-ury-hierarchy width=0.85}
Các lớp không gian như các hộp lồng nhau, từ các không gian Hausdorff ở ngoài cùng đến các không gian khả mêtric ở trong cùng. Mỗi dải chứa các không gian của lớp bên ngoài mà không thuộc lớp bên trong. Từ ngoài vào trong, chúng là $\mathbb{R}$ với $K$-tôpô của @ex:sax-k-line, không gian Hewitt, mặt phẳng Sorgenfrey và mặt phẳng Moore, không gian $[0, \omega_1)$ và đường thẳng Sorgenfrey, và đường thẳng $\mathbb{R}$.
:::

Không gian chính quy hoàn toàn có một mô tả hoàn toàn không dùng đến hàm. Một khối lập phương $[0, 1]^J$, tích của các bản sao của $[0, 1]$ đánh chỉ số bởi một tập $J$, là chính quy hoàn toàn theo @prop:ury-hierarchy, và mỗi không gian con của nó cũng vậy. Điều ngược lại cũng đúng.

::: theorem thm:ury-cube-embedding (Nhúng vào một khối lập phương)
Một không gian $X$ là chính quy hoàn toàn khi và chỉ khi nó đồng phôi với một không gian con của một khối lập phương $[0, 1]^J$ với một tập $J$ nào đó.
:::

Với chiều khó, cho $J$ là tập tất cả các hàm liên tục $f \colon X \to [0, 1]$, và ánh xạ $X$ vào $[0, 1]^J$ bởi $e(x) = (f(x))_{f \in J}$. Ánh xạ $e$ liên tục theo @thm:spq-product-universal, vì mỗi tọa độ liên tục. Tính chính quy hoàn toàn làm cho $e$ đơn ánh và là một phép nhúng. @exr:ury-cube-proof yêu cầu các chi tiết.

Chương 9 chứng minh rằng $[0, 1]^J$ compact. Khi đó định lý nói rằng các không gian chính quy hoàn toàn là các không gian con của các không gian Hausdorff compact. Chương 10 dùng cùng ánh xạ đó với một họ đếm được các hàm và khối lập phương $[0, 1]^{\mathbb{N}}$, tức khối lập phương Hilbert, là một không gian mêtric. Đây là ý tưởng của định lý mêtric hóa Urysohn.

::: check chk:ury-completely-regular
1. Vì sao phần 1 của @prop:ury-hierarchy cần tính chất $T_1$?
2. $\mathbb{R}$ với $K$-tôpô của @ex:sax-k-line có chính quy hoàn toàn không?
3. Trong ánh xạ $e$ của @thm:ury-cube-embedding, tọa độ nào của $e(x)$ khác tọa độ tương ứng của $e(y)$ khi $x \ne y$?
:::
