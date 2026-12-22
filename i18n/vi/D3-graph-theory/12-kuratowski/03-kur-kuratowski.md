---
title: "Định lý Kuratowski"
source: content/D3-graph-theory/12-kuratowski/03-kur-kuratowski.md
source_hash: "b9fa0d3f"
translator: agent
reviewed_by: ""
---

Bây giờ ta chứng minh định lý mà D1 đã phát biểu ở @thm:col-kuratowski. Chứng minh này là của C. Thomassen [@thomassen1981]. Nó đưa định lý về các đồ thị 3-liên thông, co một cạnh nhờ bổ đề Thomassen (@thm:kcon-contractible-edge), vẽ đồ thị nhỏ hơn bằng quy nạp, rồi kéo cạnh đó ra trở lại.

::: theorem thm:kur-kuratowski (Định lý Kuratowski) {lean="none: Kuratowski's theorem is not in Mathlib, and it needs plane drawings"}
Một đồ thị là phẳng khi và chỉ khi nó không có đồ thị con Kuratowski nào.
:::

Một đồ thị phẳng không có đồ thị con Kuratowski nào, theo @cor:col-k5-k33 và nhận xét sau @def:kur-subdivision. Phần còn lại của mục này chứng minh chiều ngược lại. Giả sử chiều này sai, và cho $G$ là một đồ thị không phẳng và không có đồ thị con Kuratowski nào, với số cạnh ít nhất có thể. Ta suy ra một mâu thuẫn trong hai bước.

## Đưa về đồ thị 3-liên thông

::: lemma lem:kur-three-connected-reduction (Phản ví dụ nhỏ nhất là 3-liên thông) {lean="none: a step in the proof of Kuratowski's theorem, which needs plane drawings"}
Đồ thị $G$ là 3-liên thông.
:::

::: proof
Ta có thể xóa các đỉnh cô lập khỏi $G$. Các đồ thị có nhiều nhất bốn đỉnh đều phẳng, nên $G$ có ít nhất năm đỉnh. Các đồ thị con của $G$ không có đồ thị con Kuratowski nào, nên mọi đồ thị con của $G$ có ít cạnh hơn đều phẳng.

Trước hết giả sử $G$ không 2-liên thông. Khi đó $G = G_1 \cup G_2$, trong đó $G_1$ và $G_2$ có cạnh, và chúng có chung nhiều nhất một đỉnh $x$. Mỗi $G_i$ có ít cạnh hơn $G$, nên nó phẳng. Theo sự kiện 3 của @thm:kur-plane-facts ta vẽ $G_2$ với $x$ trên mặt ngoài của nó. Thu nhỏ hình vẽ này và đặt nó vào trong một mặt của $G_1$ tại $x$, với hai bản sao của $x$ tại cùng một điểm. Nếu không có đỉnh chung, mặt nào của $G_1$ cũng được. Đây là một hình vẽ của $G$, một mâu thuẫn.

Tiếp theo giả sử $G$ là 2-liên thông và có một tập tách $\{x, y\}$. Khi đó $G = G_1 \cup G_2$, trong đó $G_1$ và $G_2$ chỉ có chung $x$ và $y$, và mỗi đồ thị có một đỉnh nằm ngoài $\{x, y\}$. Đặt $H_i = G_i + xy$, với cạnh $xy$ được thêm vào nếu nó chưa có. Một đỉnh của $G_2$ nằm ngoài $\{x, y\}$ có bậc ít nhất 2, nên $G_2$ có ít nhất hai cạnh, và $H_1$ có ít cạnh hơn $G$. Điều tương tự đúng với $H_2$.

Nếu $H_1$ có một đồ thị con Kuratowski $K$, thì $K$ dùng cạnh $xy$, vì $G_1$ không có đồ thị con nào như vậy. Đồ thị $G_2$ có một đường đi từ $x$ tới $y$ qua một đỉnh nằm ngoài $\{x, y\}$, theo tính 2-liên thông. Thay $xy$ bằng đường đi này, và ta được một đồ thị con Kuratowski của $G$. Vậy $H_1$, và tương tự $H_2$, không có đồ thị con Kuratowski nào, và cả hai đều phẳng theo cách chọn $G$. Vẽ $H_2$ với $xy$ trên mặt ngoài, và đặt hình vẽ này vào một mặt của $H_1$ tại cạnh $xy$, sao cho hai bản sao của $xy$ trùng nhau. Sau đó xóa $xy$ nếu $G$ không chứa nó. Đây là một hình vẽ của $G$, một mâu thuẫn.
:::

## Bước quy nạp

Theo @lem:kur-three-connected-reduction, $G$ là 3-liên thông, và $G \ne K_4$ vì $K_4$ phẳng. Theo @thm:kcon-contractible-edge, $G$ có một cạnh $e = xy$ sao cho $G/e$ là 3-liên thông. Đồ thị $G/e$ có ít cạnh hơn $G$, và nó không có đồ thị con Kuratowski nào theo @lem:kur-contraction. Vậy $G/e$ phẳng. Khi đó bổ đề tiếp theo chỉ ra rằng $G$ phẳng, mâu thuẫn này chứng minh @thm:kur-kuratowski.

::: lemma lem:kur-extend-embedding (Kéo một cạnh ra) {lean="none: needs plane drawings and their faces"}
Cho $G$ là một đồ thị 3-liên thông không có đồ thị con Kuratowski nào, và cho $e = xy$ là một cạnh sao cho $G/e$ là 3-liên thông và phẳng. Khi đó $G$ phẳng.
:::

::: proof
Vẽ $G/e$, và cho $z$ là đỉnh mà $e$ trở thành. Đồ thị $G/e - z$ là 2-liên thông, nên mặt của $G/e - z$ chứa điểm $z$ có biên là một chu trình $C$, theo @prop:kur-face-cycles. Mọi đỉnh kề của $z$ nằm trên $C$, vì các cung từ $z$ tới chúng nằm bên trong mặt đó. Cho $X$ là tập các đỉnh kề của $x$ trong $G$ khác $y$, và $Y$ là tập các đỉnh kề của $y$ khác $x$. Cả hai đều nằm trên $C$, và $|X|, |Y| \ge 2$, vì $G$ có bậc nhỏ nhất ít nhất 3.

Cho $x_1, \dots, x_k$ là các đỉnh của $X$ theo thứ tự của chúng trên $C$. Với mỗi $i$ cho $P_i$ là đường đi của $C$ từ $x_i$ tới $x_{i+1}$ không chứa đỉnh nào khác của $X$, với $x_{k+1} = x_1$. Có ba trường hợp.

**Trường hợp 1: $Y$ nằm trên một đường đi $P_i$.** Xóa các cung từ $z$ tới các đỉnh của $Y \setminus X$, và bây giờ gọi $z$ là $x$. Trong hình vẽ còn lại, các cung từ $x$ tới $x_i$ và tới $x_{i+1}$ cùng đường đi $P_i$ bao một mặt $F$. Đặt $y$ trong $F$ gần $x$, và nối nó với $x$ bằng một đoạn thẳng ngắn. Với mỗi $u \in Y$ vẽ cạnh $yu$ dọc theo cung cũ từ $z$ tới $u$, gần cung đó và bên trong $F$. @fig:kur-thomassen cho thấy điều này. Ta được một hình vẽ của $G$.

**Trường hợp 2: $X$ và $Y$ có ba đỉnh chung $u_1, u_2, u_3$.** Chu trình $C$ là hợp của ba đường đi giữa các đỉnh này. Các đường đi này, cùng các cạnh từ $x$ và từ $y$ tới $u_1, u_2, u_3$ và cạnh $xy$, tạo thành một phép chia nhỏ của $K_5$ với các đỉnh nhánh $x, y, u_1, u_2, u_3$.

**Trường hợp 3: có $y_1, y_2 \in Y$ và $x_i, x_j \in X$, bốn đỉnh khác nhau, theo thứ tự $y_1, x_i, y_2, x_j$ quanh $C$.** Lấy bốn đường đi của $C$ giữa các đỉnh này và các cạnh $x x_i$, $x x_j$, $y y_1$, $y y_2$ và $xy$. Chúng tạo thành một phép chia nhỏ của $K_{3,3}$ với các phần $\{x, y_1, y_2\}$ và $\{y, x_i, x_j\}$.

Trường hợp 2 và trường hợp 3 không thể xảy ra, vì $G$ không có đồ thị con Kuratowski nào. @fig:kur-thomassen-cases cho thấy hai đồ thị con này. Còn phải chỉ ra rằng một trong ba trường hợp luôn xảy ra. Giả sử trường hợp 1 không xảy ra. Nếu $Y$ có một đỉnh $y_1 \notin X$, đỉnh này nằm bên trong một đường đi $P_i$, khác các đầu mút. Vì trường hợp 1 không xảy ra, có một $y_2 \in Y$ không nằm trên $P_i$, và $y_1, x_{i+1}, y_2, x_i$ là trường hợp 3. Nếu $Y \subseteq X$ và $|Y| \ge 3$, ta có trường hợp 2. Nếu $Y = \{x_a, x_b\} \subseteq X$, hai đỉnh này không liên tiếp trong $X$, vì trường hợp 1 không xảy ra. Vậy mỗi đường đi trong hai đường đi của $C$ giữa chúng chứa một đỉnh của $X$, và với hai đỉnh này ta có trường hợp 3.
:::

::: figure fig:kur-thomassen {fig=d3-kur-thomassen width=1.0}
Trường hợp 1 của @lem:kur-extend-embedding. (a) Hình vẽ của $G/e$: đỉnh $z$ bên trong chu trình $C$, với các đỉnh kề $x_1, \dots, x_4$ của $x$ (chấm) và các đỉnh kề của $y$ (hình vuông), tất cả nằm trên đường đi $P_1$ từ $x_1$ tới $x_2$. (b) Hình vẽ của $G$: $x$ thế chỗ của $z$, và $y$ nằm giữa các cung tới $x_1$ và $x_2$ và giữ các cung của nó tới $P_1$.
:::

::: figure fig:kur-thomassen-cases {fig=d3-kur-thomassen-cases width=1.0}
Hai trường hợp còn lại của @lem:kur-extend-embedding, vẽ đậm. (a) Ba đỉnh kề chung $u_1, u_2, u_3$ của $x$ và $y$ trên $C$ cho một phép chia nhỏ của $K_5$. (b) Các đỉnh kề $y_1, x_i, y_2, x_j$ theo thứ tự xen kẽ quanh $C$ cho một phép chia nhỏ của $K_{3,3}$.
:::

Điều này hoàn thành chứng minh của @thm:kur-kuratowski. Chứng minh này là một thuật toán trá hình: nó co các cạnh cho đến khi còn $K_4$, và trên đường trở lại nó hoặc mở rộng hình vẽ hoặc tìm ra một đồ thị con Kuratowski.

## Định lý Wagner

K. Wagner phát biểu định lý bằng minor năm 1937 [@wagner1937].

::: theorem thm:kur-wagner (Định lý Wagner) {lean="none: rests on Kuratowski's theorem and graph minors"}
Một đồ thị là phẳng khi và chỉ khi nó không có $K_5$ và cũng không có $K_{3,3}$ là minor.
:::

::: proof
Theo @thm:kur-k5-k33-minor, $G$ có một minor $K_5$ hoặc $K_{3,3}$ đúng khi nó có một đồ thị con Kuratowski. Theo @thm:kur-kuratowski điều này xảy ra đúng khi $G$ không phẳng.
:::

Dạng của Wagner hợp với họ đóng với minor gồm các đồ thị phẳng (@thm:kur-minor-closed): họ này được mô tả bởi hai đồ thị không thuộc nó, và nó chứa mọi đồ thị không có đồ thị nào trong hai đồ thị đó là minor. Phần ghi chú cho biết ý tưởng này đi xa đến đâu.

Đồ thị Petersen không phẳng: nó có minor $K_5$ của @fig:kur-minor và phép chia nhỏ $K_{3,3}$ của @fig:kur-subdivision.

::: check chk:kur-kuratowski
1. Bước nào của chứng minh @lem:kur-three-connected-reduction cần cạnh $xy$ nằm trên mặt ngoài của hình vẽ của $H_2$?
2. Trường hợp nào của @lem:kur-extend-embedding xảy ra khi $Y = \{x_i, x_{i+1}\}$ với hai đỉnh liên tiếp của $X$?
3. Chứng minh của @lem:kur-extend-embedding dùng việc $G/e$ là 3-liên thông, chứ không chỉ phẳng, ở đâu?
:::
