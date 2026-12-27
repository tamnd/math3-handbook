---
title: "Đồ thị quỹ đạo"
source: content/A15-finite-group-theory/01-permutation-groups/05-prim-orbitals.md
source_hash: "67500b24"
translator: agent
reviewed_by: ""
---

Một hệ khối cho biết những cặp điểm nào nằm cùng nhau. Vậy hãy xét các cặp. Nếu $G$ tác động lên $X$, thì nó cũng tác động lên các cặp có thứ tự, theo $g(x, y) = (gx, gy)$. Điều này biến câu hỏi về các khối thành một câu hỏi về các đường đi trong đồ thị.

## Quỹ đạo trên các cặp

::: definition def:prim-orbital (Quỹ đạo cặp, đồ thị quỹ đạo, quỹ đạo con) {lean="none: không có trong Mathlib"}
Cho $G$ tác động bắc cầu lên $X$. Một *quỹ đạo cặp* (orbital) là một quỹ đạo $\Delta$ của $G$ trên $X \times X$. Quỹ đạo cặp $\{(x, x) : x \in X\}$ là *đường chéo*. **Đồ thị quỹ đạo** của $\Delta$ là đồ thị có hướng với tập đỉnh $X$ và một cung từ $x$ tới $y$ cho mỗi $(x, y) \in \Delta$. Một **quỹ đạo con** là một quỹ đạo trên $X$ của nhóm con ổn định $G_x$ của một điểm.
:::

Đường chéo là một quỹ đạo cặp vì $G$ bắc cầu. Số quỹ đạo cặp là hạng của tác động (@def:indr-rank). A8 đã chứng minh rằng đó cũng là số quỹ đạo con của $G_x$ (@prop:indr-rank). Ta cần song ánh đứng sau đẳng thức này. Với một quỹ đạo cặp $\Delta$, đặt

$$
\Delta(x) = \{y \in X : (x, y) \in \Delta\} .
$$ {#eq:prim-suborbit}

Đây là tập các điểm có một cung từ $x$ đi tới. Nếu $y$ và $y'$ nằm trong $\Delta(x)$, thì có một $g$ gửi $(x, y)$ tới $(x, y')$, và $g \in G_x$. Vậy $\Delta(x)$ là một quỹ đạo của $G_x$, và $\Delta \mapsto \Delta(x)$ là một song ánh từ các quỹ đạo cặp tới các quỹ đạo con của $G_x$. Đường chéo tương ứng với $\{x\}$.

Hạng chỉ bằng 1 khi có đúng một điểm. Hạng bằng 2 khi và chỉ khi $|X| \ge 2$ và mỗi cặp điểm khác nhau chuyển được tới mọi cặp điểm khác nhau khác, tức là đúng cho các tác động 2-bắc cầu.

Nếu $\Delta$ là một quỹ đạo cặp, thì $\Delta^* = \{(y, x) : (x, y) \in \Delta\}$ cũng vậy. Nó được gọi là *quỹ đạo cặp ngược* của $\Delta$, và đồ thị của nó có mọi cung bị đảo chiều. Nếu $\Delta = \Delta^*$, thì các cung đi theo cả hai chiều, và ta vẽ đồ thị quỹ đạo bằng các cạnh vô hướng.

::: example ex:prim-petersen (Mười cặp từ năm điểm)
Cho $S_5$ tác động lên mười tập $\{a, b\}$ gồm hai phần tử của $\{1, 2, 3, 4, 5\}$. Nhóm con ổn định của $\{1, 2\}$ hoán vị tùy ý $1, 2$ và hoán vị tùy ý $3, 4, 5$. Các quỹ đạo của nó là chính $\{1, 2\}$, 3 cặp rời với $\{1, 2\}$, và 6 cặp có một phần tử chung với $\{1, 2\}$. Vậy hạng bằng 3, với các quỹ đạo con có cỡ 1, 3 và 6. Mỗi quỹ đạo cặp trong hai quỹ đạo cặp ngoài đường chéo là ngược của chính nó. Trong đồ thị thứ nhất, hai cặp kề nhau nếu chúng rời nhau. Đây là đồ thị Petersen, có 15 cạnh. Đồ thị thứ hai là đồ thị bù của nó, có 30 cạnh, xem @fig:prim-orbitals.
:::

::: figure fig:prim-orbitals {fig=a15-prim-orbitals width=0.98}
Hai đồ thị quỹ đạo của $S_5$ trên mười cặp, không kể đường chéo. Trái: hai cặp được nối nếu chúng rời nhau, và ta được đồ thị Petersen. Phải: hai cặp được nối nếu chúng có đúng một phần tử chung. Trong cả hai hình, các đỉnh kề của cặp 12 được tô đặc. Có 3 đỉnh như thế ở hình trái và 6 đỉnh ở hình phải. Cả hai đồ thị đều liên thông.
:::

::: example ex:prim-seven-orbitals (Các mũi tên không quay ngược lại)
Cho $G$ là nhóm gồm 21 ánh xạ $t \mapsto at + b$ của $\mathbb{Z}/7$ với $a \in \{1, 2, 4\}$. Nhóm con ổn định của 0 có các quỹ đạo $\{0\}$, $\{1, 2, 4\}$ và $\{3, 5, 6\}$. Trong đồ thị quỹ đạo của $\{1, 2, 4\}$, có một cung từ $x$ tới $x + 1$, $x + 2$ và $x + 4$. Giữa hai điểm khác nhau có đúng một cung, vì $-1, -2, -4$ là $6, 5, 3$. Vậy hai quỹ đạo cặp này là ngược của nhau. Không phần tử nào của $G$ đổi chỗ hai điểm. Điều này còn rõ theo một cách khác: 21 là số lẻ, nên $G$ không có phần tử cấp chẵn.
:::

## Đồ thị liên thông và nhóm nguyên thủy

Mỗi phần tử của $G$ là một tự đẳng cấu của mọi đồ thị quỹ đạo. Vậy một đồ thị rã thành nhiều mảnh cho ta một cách chia các điểm.

::: theorem thm:prim-higman (Tiêu chuẩn Higman) {lean="none: không có trong Mathlib"}
Cho $G$ tác động bắc cầu lên $X$ với $|X| \ge 2$. Tác động là nguyên thủy khi và chỉ khi đồ thị quỹ đạo của mỗi quỹ đạo cặp khác đường chéo là liên thông. Ở đây liên thông có nghĩa là hai đỉnh bất kỳ được nối bằng một đường đi, trong đó chiều của các cung không quan trọng.
:::

::: proof
Giả sử $\Delta$ là một quỹ đạo cặp khác đường chéo có đồ thị không liên thông. Gọi $B$ là thành phần liên thông của một điểm $x$. Một phần tử $g \in G$ là một tự đẳng cấu của đồ thị, nên nó gửi các thành phần tới các thành phần. Vậy các thành phần tạo thành một hệ khối. Thành phần $B$ không phải là $X$, và nó có nhiều hơn một điểm, vì có một cung bắt đầu ở $x$ và kết thúc ở một điểm khác. Vậy tác động không nguyên thủy.

Ngược lại, giả sử $B$ là một khối với $1 < |B| < |X|$. Lấy hai điểm khác nhau $x, y \in B$ và quỹ đạo cặp $\Delta$ của $(x, y)$. Mỗi cung của đồ thị của nó có dạng $(gx, gy)$, và cả hai đầu nằm trong khối $gB$. Vậy không cung nào nối hai khối khác nhau của hệ, và đồ thị không liên thông.
:::

Với $S_5$ trên mười cặp, cả hai đồ thị của @fig:prim-orbitals đều liên thông. Vậy tác động là nguyên thủy, và nhóm con ổn định của một cặp, một nhóm cấp 12, là một nhóm con tối đại của $S_5$. Bây giờ lấy $S_4$ trên sáu cặp. Cặp $\{1, 2\}$ chỉ rời với một cặp khác, là $\{3, 4\}$. Đồ thị của các cặp rời nhau gồm ba cạnh tách biệt, nên tác động này không nguyên thủy. Các khối của nó là ba cạnh ấy.

## Các đường đi theo chiều mũi tên

Trong một đồ thị có hướng, có thể xảy ra trường hợp bạn đi được từ $x$ tới $y$ theo chiều mũi tên mà không đi ngược lại được. Trong một đồ thị quỹ đạo của một nhóm hữu hạn, điều này không thể xảy ra.

::: proposition prop:prim-strongly-connected (Liên thông kéo theo liên thông mạnh) {lean="none: không có trong Mathlib"}
Cho $G$ hữu hạn và bắc cầu trên $X$. Nếu một đồ thị quỹ đạo của $G$ là liên thông, thì từ mỗi điểm $x$ có một đường đi tới mỗi điểm $y$ theo đúng chiều của các cung.
:::

::: proof
Với $x \in X$, gọi $R(x)$ là tập các điểm mà bạn có thể tới được từ $x$ bằng một đường đi theo chiều các cung, kể cả chính $x$. Các phần tử của $G$ gửi đường đi tới đường đi, nên $gR(x) = R(gx)$, và mọi tập $R(x)$ có cùng cỡ. Nếu $y \in R(x)$, thì $R(y) \subseteq R(x)$, vì có thể đi tiếp từ cuối một đường đi từ $x$ tới $y$. Hai cỡ bằng nhau và hữu hạn, nên $R(y) = R(x)$. Nói riêng, $x \in R(y)$. Vậy mỗi khi có một cung đi từ $x$ tới $y$, có một đường đi quay lại từ $y$ tới $x$. Hãy thay mỗi cung mà một đường đi dùng sai chiều bằng một đường đi như thế. Khi đó một đường đi không để ý đến chiều trở thành một đường đi theo đúng chiều.
:::

Khi không có tính hữu hạn thì điều này không đúng. Cho $\mathbb{Z}$ tác động lên chính nó bằng các phép tịnh tiến. Đồ thị quỹ đạo của $(0, 1)$ là một đường thẳng vô hạn với mọi mũi tên hướng sang phải, và nó liên thông. Không có đường đi nào từ 1 quay lại 0.

Mệnh đề này có một hệ quả hữu ích cho việc đếm. Nếu $G$ nguyên thủy có hạng $r$, thì từ một điểm $x$ ta tới được mọi điểm khác bằng một đường đi theo chiều các cung của bất kỳ đồ thị quỹ đạo nào ngoài đường chéo. Các điểm ở khoảng cách $j$ từ $x$ tạo thành một hợp của các quỹ đạo con, nên có nhiều nhất $r - 1$ khoảng cách dương khác nhau. @exr:prim-rank-bound biến điều này thành một cận cho bậc.

::: check chk:prim-orbitals
1. Nhóm nhị diện $D_6$ tác động lên các đỉnh của một hình lục giác. Tìm các quỹ đạo con của đỉnh 0 và tìm hạng. Những đồ thị quỹ đạo nào là liên thông?
2. Trong @ex:prim-seven-orbitals, tìm một đường đi theo chiều các cung từ 1 tới 0 trong đồ thị quỹ đạo của $\{1, 2, 4\}$. $G$ có nguyên thủy không?
3. Một nhóm nguyên thủy có hạng 4 và các quỹ đạo con có cỡ 1, 2, 2 và 2. Bậc của nó là bao nhiêu? Hãy nêu một nhóm như vậy.
:::
