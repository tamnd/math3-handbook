---
title: "Phép chia nhỏ và minor"
source: content/D3-graph-theory/12-kuratowski/02-kur-minors.md
source_hash: "c80acddc"
translator: agent
reviewed_by: ""
---

Một đồ thị chứa một đồ thị không phẳng thì không phẳng. "Chứa" có thể có ba nghĩa: như một đồ thị con, như một phép chia nhỏ, hoặc như một minor. Mục này so sánh chúng với $K_5$ và $K_{3,3}$.

## Phép chia nhỏ

::: definition def:kur-subdivision (Phép chia nhỏ và minor tôpô)
Một **phép chia nhỏ** của một đồ thị $H$ thay mỗi cạnh $uv$ của $H$ bằng một đường đi từ $u$ tới $v$. Các đỉnh trong của các đường đi là mới, và các đường đi khác nhau không có đỉnh trong nào chung. Các đỉnh của $H$ là các [đỉnh nhánh]{.idx} của phép chia nhỏ. Một đồ thị $H$ là một **minor tôpô** của $G$ nếu $G$ có một đồ thị con là một phép chia nhỏ của $H$.
:::

::: lean def:kur-subdivision
:::

Đường đi độ dài 1 được cho phép, nên $H$ là một phép chia nhỏ của chính nó. Một hình vẽ của một phép chia nhỏ của $H$ là một hình vẽ của $H$, nếu ta đọc mỗi đường đi như một cung. Vậy một đồ thị có một minor tôpô không phẳng thì không phẳng. Một [đồ thị con Kuratowski]{.idx} của $G$ là một đồ thị con là một phép chia nhỏ của $K_5$ hoặc của $K_{3,3}$. @fig:kur-subdivision cho thấy một đồ thị con như vậy trong đồ thị Petersen.

::: figure fig:kur-subdivision {fig=d3-kur-subdivision width=0.42}
Một đồ thị con Kuratowski của đồ thị Petersen, vẽ đậm. Các đỉnh nhánh của một phần của $K_{3,3}$ là các chấm, và các đỉnh nhánh của phần kia là các hình vuông. Các đường đi đậm có một hoặc hai cạnh. Đỉnh rỗng và ba cạnh chấm chấm của nó không được dùng.
:::

Một phép chia nhỏ của $H$ có các bậc của $H$ tại các đỉnh nhánh và bậc 2 tại các đỉnh khác. Đồ thị Petersen là đồ thị bậc ba, nên nó không có phép chia nhỏ nào của $K_5$, vì các đỉnh nhánh của một phép chia nhỏ như vậy cần bậc 4.

## Minor

::: definition def:kur-minor (Minor)
Một đồ thị $H$ là một **minor của đồ thị** $G$ nếu $G$ có các tập đỉnh rời nhau $V_h$, mỗi tập ứng với một đỉnh $h$ của $H$, với hai tính chất. Mỗi $G[V_h]$ liên thông, và với mỗi cạnh $hk$ của $H$ có một cạnh của $G$ nối $V_h$ với $V_k$. Các tập $V_h$ là các [tập nhánh]{.idx}.
:::

::: lean def:kur-minor
:::

Co mọi cạnh bên trong mỗi tập nhánh, xóa các đỉnh còn lại, và xóa các cạnh mà $H$ không cần. Kết quả là $H$. Ngược lại, một dãy các phép xóa và phép co (@def:kcon-contraction) cho một minor, có các tập nhánh là các tập đỉnh đã được gộp lại. Một minor của một minor là một minor: lấy hợp của các tập nhánh.

Một phép chia nhỏ của $H$ trong $G$ cho $H$ như một minor. Với một tập nhánh, lấy một đỉnh nhánh cùng với các đỉnh trong của các đường đi bắt đầu tại nó, trừ một đỉnh trong của mỗi đường đi có đỉnh trong. Vậy một minor tôpô là một minor. Chiều ngược lại không đúng. @fig:kur-minor co năm nan hoa của đồ thị Petersen để được $K_5$, nhưng đồ thị Petersen không có phép chia nhỏ nào của $K_5$.

::: figure fig:kur-minor {fig=d3-kur-minor width=0.42}
Đồ thị Petersen với năm tập nhánh của một minor $K_5$, mỗi tập một màu. Mỗi tập nhánh là một nan hoa, nối một đỉnh ngoài với một đỉnh trong. Hai tập nhánh bất kỳ được nối bởi một cạnh của chu trình ngoài hoặc của ngôi sao năm cánh bên trong.
:::

Một họ đồ thị là **đóng với minor** nếu nó chứa mọi minor của mỗi đồ thị của nó.

::: theorem thm:kur-minor-closed (Họ đồ thị phẳng đóng với minor) {lean="none: needs graph minors and planarity, which Mathlib does not have"}
Mọi minor của một đồ thị phẳng đều phẳng.
:::

::: proof
Một hình vẽ của $G$ chứa một hình vẽ của $G - v$ và của $G - e$. Vậy theo nhận xét sau @def:kur-minor, chỉ cần vẽ $G/e$ với một cạnh $e = xy$ của một đồ thị phẳng đã vẽ $G$. Cho $A$ là cung của $e$. Các điểm đủ gần $A$ tạo thành một dải mỏng quanh $A$ chỉ gặp các cạnh tại $x$ và tại $y$, mỗi cạnh trong một đoạn ngắn gần đầu mút của nó. Xóa $A$. Mỗi cạnh $yz$ với $z \ne x$ bây giờ kết thúc tại điểm mà nó đi vào dải. Kéo dài nó bên trong dải, dọc theo $A$, tới $x$, và giữ các phần kéo dài ở các khoảng cách khác nhau tới $A$, theo thứ tự của các cạnh quanh $y$. Chúng không cắt nhau, và đỉnh $x$ bây giờ đóng vai trò của đỉnh mới của $G/e$. Ở chỗ hai cạnh bây giờ nối $x$ với cùng một đỉnh, xóa một trong hai cạnh.
:::

Với hai đồ thị có bậc lớn nhất 3, hai khái niệm này trùng nhau. Chứng minh dùng bổ đề sau về ba đỉnh trong một đồ thị liên thông.

::: lemma lem:kur-tripod (Ba đỉnh trong một đồ thị liên thông) {lean="none: Mathlib has no internally disjoint paths; the proof is long"}
Cho $D$ là một đồ thị liên thông và $a, b, c$ là các đỉnh của $D$. Khi đó $D$ có một đỉnh $z$ và ba đường đi từ $z$ tới $a$, $b$ và $c$ chỉ gặp nhau tại $z$. Một đường đi có thể có độ dài 0.
:::

::: proof
Lấy một đường đi $P$ từ $a$ tới $b$ trong $D$, và một đường đi ngắn nhất $Q$ từ $c$ tới một đỉnh của $P$. Cho $z$ là đầu mút của $Q$ trên $P$. Hai phần của $P$ từ $z$ tới $a$ và tới $b$, và $Q$ từ $z$ tới $c$, chỉ gặp nhau tại $z$, vì $Q$ chỉ có $z$ nằm trên $P$.
:::

::: theorem thm:kur-k5-k33-minor (Minor và phép chia nhỏ của các đồ thị Kuratowski) {lean="none: needs graph minors and subdivisions, which Mathlib does not have"}
1. Nếu $K_{3,3}$ là một minor của $G$, thì $G$ có một phép chia nhỏ của $K_{3,3}$.
2. Nếu $K_5$ là một minor của $G$, thì $G$ có một phép chia nhỏ của $K_5$ hoặc của $K_{3,3}$.

Vậy $G$ có một minor $K_5$ hoặc $K_{3,3}$ khi và chỉ khi $G$ có một đồ thị con Kuratowski.
:::

::: proof
1. Cho $V_h$ là các tập nhánh. Với mỗi cạnh $hk$ của $K_{3,3}$ chọn một cạnh của $G$ từ $V_h$ tới $V_k$. Mỗi $V_h$ gặp ba cạnh đã chọn, tại các đỉnh $a$, $b$ và $c$ của $V_h$, không nhất thiết phân biệt. @lem:kur-tripod trong $G[V_h]$ cho một đỉnh $z_h$ với ba đường đi tới $a$, $b$ và $c$ chỉ gặp nhau tại $z_h$. Các đỉnh $z_h$, các đường đi và các cạnh đã chọn tạo thành một phép chia nhỏ của $K_{3,3}$ với các đỉnh nhánh $z_h$.

2. Chọn các cạnh giữa các tập nhánh như trên. Bây giờ mỗi $V_h$ gặp bốn cạnh đã chọn, tại $a, b, c, d$. @lem:kur-tripod cho một đỉnh $z$ với các đường đi tới $a$, $b$ và $c$ trong $G[V_h]$ chỉ gặp nhau tại $z$. Lấy một đường đi ngắn nhất $Q$ từ $d$ tới một đỉnh $y$ của ba đường đi này. Nếu $y = z$, bốn đường đi đi từ $z$ tới $a, b, c, d$ và chỉ gặp nhau tại $z$; ta gọi $V_h$ là một hình sao. Nếu cả năm tập nhánh đều là hình sao, ta được một phép chia nhỏ của $K_5$ như trong phần 1.

Nếu không, có một $V_v$ không phải là hình sao, và $y \ne z$ nằm trên một trong ba đường đi, chẳng hạn trên đường đi tới $c$. Đặt $x = z$, và cho $R$ là phần của đường đi đó từ $x$ tới $y$. Khi đó hai đường đi đi từ $x$ tới $a$ và $b$, hai đường đi đi từ $y$ tới $c$ và $d$, và các đường đi này cùng $R$ chỉ gặp nhau tại các đầu mút. Cho $a_1, a_2$ là hai tập nhánh mà các cạnh đã chọn ở phía $x$ đi tới, và $b_1, b_2$ là hai tập nhánh ở phía $y$. Trong mỗi tập $V_{a_1}, V_{a_2}, V_{b_1}, V_{b_2}$, @lem:kur-tripod cho một tâm với ba đường đi: trong $V_{a_i}$ tới các cạnh đã chọn hướng về $V_v$, $V_{b_1}$ và $V_{b_2}$, và trong $V_{b_i}$ tới các cạnh hướng về $V_v$, $V_{a_1}$ và $V_{a_2}$. Đây là một phép chia nhỏ của $K_{3,3}$ với các phần $\{x, b_1, b_2\}$ và $\{y, a_1, a_2\}$, trong đó $b_i$ và $a_i$ chỉ các tâm. Đường đi $R$ cho cạnh từ $x$ tới $y$.

Khẳng định cuối suy ra, vì một đồ thị con Kuratowski cho một minor theo các nhận xét ở trên.
:::

::: lemma lem:kur-contraction (Phép co giữ đồ thị con Kuratowski) {lean="none: needs edge contraction and subdivisions, which Mathlib does not have"}
Nếu $G/e$ có một đồ thị con Kuratowski, thì $G$ cũng có.
:::

::: proof
Theo @thm:kur-k5-k33-minor đồ thị $G/e$ có $K_5$ hoặc $K_{3,3}$ là một minor. Một minor của $G/e$ là một minor của $G$. Vậy $G$ có cùng minor đó, và @thm:kur-k5-k33-minor cho một đồ thị con Kuratowski của $G$.
:::

::: check chk:kur-minors
1. $K_4$ có phải là một minor của khối lập phương $Q_3$ không? Nó có phải là một minor tôpô không?
2. Bạn được đồ thị nào từ chu trình $C_6$ khi co hai cạnh đối diện?
3. Vì sao một phép chia nhỏ của $K_5$ có ít nhất năm đỉnh bậc 4?
:::
