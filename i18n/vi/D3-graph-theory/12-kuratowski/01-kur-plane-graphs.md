---
title: "Nhắc lại về đồ thị phẳng đã vẽ"
source: content/D3-graph-theory/12-kuratowski/01-kur-plane-graphs.md
source_hash: "fa6b4de6"
translator: agent
reviewed_by: ""
---

D1 đã vẽ đồ thị với các cạnh là các cung gấp khúc (@def:plane-graph), và một hình vẽ chia phần còn lại của mặt phẳng thành các mặt (@def:face). Một đồ thị phẳng đã vẽ là một đồ thị cùng với một hình vẽ như vậy. Mục này thêm đồ thị đối ngẫu của một đồ thị phẳng đã vẽ và các tam giác phân phẳng.

## Các sự kiện từ tôpô của mặt phẳng

Các chứng minh của chương này dùng định lý đường cong Jordan (@thm:col-jordan) và ba sự kiện nữa về hình vẽ. Ta phát biểu chúng mà không chứng minh, vì các chứng minh dài; xem [@diestel2017, Chapter 4].

::: theorem thm:kur-plane-facts (Các sự kiện về hình vẽ) {lean="none: needs the topology of plane drawings, such as the Jordan curve theorem, which Mathlib does not have"}
Cho $G$ là một đồ thị phẳng đã vẽ.

1. Một cạnh của $G$ nằm trên một chu trình có hai mặt khác nhau ở hai phía của nó. Một cầu có cùng một mặt ở cả hai phía.
2. Cho $F$ là một mặt có biên là một chu trình $C$, và cho $P$ là một đường đi từ $a$ tới $b$ với $a, b \in C$, được vẽ trong $F$ trừ hai đầu mút. Khi đó $P$ chia $F$ thành hai mặt. Biên của chúng là hai chu trình mà $P$ tạo thành với hai đường đi của $C$ từ $a$ tới $b$.
3. Với mỗi mặt $F$ của $G$ có một hình vẽ của $G$ mà mặt ngoài có cùng biên với $F$.
:::

Sự kiện 1 có trong D1. Sự kiện 2 suy ra từ định lý đường cong Jordan. Với sự kiện 3, đặt mặt phẳng lên một mặt cầu sao cho mỗi điểm của mặt phẳng đi tới một điểm của mặt cầu khác cực bắc. Xoay mặt cầu cho đến khi một điểm của $F$ nằm ở cực bắc, và đặt mặt cầu trở lại mặt phẳng. Mặt $F$ bây giờ chứa mọi điểm ở xa gốc tọa độ, nên nó là mặt ngoài. Qua ánh xạ này các đường thẳng trở thành các đường tròn, nên các cạnh bây giờ được tạo bởi các cung tròn, và ta thay mỗi cung như vậy bằng một cung gấp khúc gần nó.

::: proposition prop:kur-face-cycles (Các mặt của đồ thị 2-liên thông) {lean="none: needs the faces of plane drawings, which Mathlib does not have"}
Trong một đồ thị phẳng đã vẽ 2-liên thông, biên của mỗi mặt là một chu trình.
:::

::: proof
Theo @thm:kcon-whitney-two-connected đồ thị $G$ có một phân tích tai $G_0 \subseteq G_1 \subseteq \dots \subseteq G_k = G$, trong đó $G_0$ là một chu trình và mỗi $G_{i+1}$ thêm một đường đi $P$ có hai đầu mút nằm trong $G_i$. Ta vẽ mỗi $G_i$ như một phần của hình vẽ của $G$, và quy nạp theo $i$. Hình vẽ của chu trình $G_0$ có hai mặt, cả hai đều có biên là $G_0$, theo định lý đường cong Jordan. Các điểm trong của $P$ không gặp $G_i$, nên chúng nằm trong một mặt $F$ của $G_i$, có biên là một chu trình $C$ theo giả thiết quy nạp. Theo sự kiện 2, $P$ chia $F$ thành hai mặt có biên là các chu trình. Các mặt khác của $G_i$ vẫn là các mặt của $G_{i+1}$.
:::

## Đồ thị đối ngẫu của một đồ thị phẳng đã vẽ

Tô màu các nước trên một bản đồ, với các màu khác nhau cho các nước có chung biên giới. Đây là một cách tô màu các mặt của một đồ thị phẳng đã vẽ, và nó trở thành một cách tô màu các đỉnh khi ta chuyển sang đồ thị đối ngẫu. Đồ thị đối ngẫu có thể có khuyên và cạnh bội, nên chúng là [[multigraph|đa đồ thị]].

::: definition def:kur-dual (Đồ thị đối ngẫu) {lean="none: needs the faces of plane drawings, which Mathlib does not have"}
Cho $G$ là một đồ thị phẳng đã vẽ liên thông. **Đồ thị đối ngẫu** $G^{*}$ của nó là đa đồ thị phẳng đã vẽ có một đỉnh $f^{*}$ trong mỗi mặt $f$ của $G$. Với mỗi cạnh $e$ của $G$ nó có một cạnh $e^{*}$ nối các đỉnh của hai mặt ở hai phía của $e$. Cung của $e^{*}$ cắt cung của $e$ một lần và không gặp phần nào khác của hình vẽ của $G$.
:::

Nếu $e$ là một cầu, cả hai phía của $e$ nằm trong một mặt theo sự kiện 1, và $e^{*}$ là một khuyên. Nếu hai mặt có chung hai cạnh, đồ thị đối ngẫu có hai cạnh giữa các đỉnh của chúng. @fig:kur-dual cho thấy một đồ thị phẳng đã vẽ và đồ thị đối ngẫu của nó.

::: figure fig:kur-dual {fig=d3-kur-dual width=0.55}
Một đồ thị phẳng đã vẽ $G$ (chấm, cạnh nét liền) có 5 đỉnh, 6 cạnh và 3 mặt, và đồ thị đối ngẫu $G^{*}$ của nó (vòng tròn, cạnh nét đứt). Cầu của $G$ tại đỉnh bậc 1 cho một khuyên của $G^{*}$. Mặt ngoài có chung hai cạnh với mỗi tam giác trong hai tam giác, nên $G^{*}$ có hai cạnh từ đỉnh ngoài tới mỗi đỉnh còn lại.
:::

::: proposition prop:kur-dual-faces (Các số đếm của đồ thị đối ngẫu) {lean="none: needs the faces of plane drawings and Euler's formula"}
Cho $G$ là một đồ thị phẳng đã vẽ liên thông có $n$ đỉnh, $m$ cạnh và $f$ mặt. Khi đó $G^{*}$ liên thông và có $f$ đỉnh, $m$ cạnh và $n$ mặt. Bậc của $f^{*}$ trong $G^{*}$ là độ dài của mặt $f$.
:::

::: proof
Số đỉnh và số cạnh đúng theo cách dựng. Hai mặt của $G$ được nối bởi một đường cong tránh các đỉnh của $G$ và cắt các cạnh từng cạnh một. Mỗi lần cắt một cạnh $e$ là một bước dọc theo $e^{*}$, nên $G^{*}$ liên thông. Công thức Euler đúng với các đa đồ thị phẳng đã vẽ với cùng chứng minh như @thm:euler-formula, nên $G^{*}$ có $2 - f + m$ mặt, và số này bằng $n$ theo công thức Euler cho $G$. Mặt $f$ có độ dài $\ell$ khi có $\ell$ phía của các cạnh nằm trên nó, trong đó một cầu nằm bên trong $f$ được đếm hai lần. Mỗi phía cho một đầu mút của một cạnh tại $f^{*}$, nên $f^{*}$ có bậc $\ell$, trong đó một khuyên được đếm hai lần.
:::

Thật ra mỗi mặt của $G^{*}$ chứa đúng một đỉnh của $G$, và $(G^{*})^{*}$ lại là $G$; @exr:kur-dual-dual yêu cầu chứng minh điều này. Một cách tô màu các mặt của $G$ trong đó các mặt có chung một cạnh nhận các màu khác nhau là một cách tô màu các đỉnh của $G^{*}$. Vậy định lý bốn màu cho bản đồ chính là định lý bốn màu cho đồ thị phẳng, áp dụng cho các đồ thị đối ngẫu.

## Tam giác phân

Một đồ thị phẳng đã vẽ có nhiều cạnh thì có các mặt ngắn. Trường hợp cực đoan chỉ có các tam giác.

::: definition def:kur-triangulation (Tam giác phân phẳng) {lean="none: needs the faces of plane drawings, which Mathlib does not have"}
Một **tam giác phân phẳng** là một đồ thị phẳng đã vẽ có ít nhất ba đỉnh trong đó biên của mọi mặt là một tam giác. Một đồ thị phẳng là một **đồ thị phẳng cực đại** nếu việc thêm bất kỳ cạnh mới nào cũng cho một đồ thị không phẳng.
:::

Đồ thị $K_4$ vẽ như một tam giác có một đỉnh bên trong là một tam giác phân phẳng, và khối bát diện và khối hai mươi mặt của @fig:platonic-graphs cũng vậy. Chương 7 đã dùng các gần tam giác phân (@def:lcol-near-triangulation), trong đó mặt ngoài có thể dài hơn.

::: proposition prop:kur-triangulation-edges (Tam giác phân) {lean="none: needs the faces of plane drawings and Euler's formula"}
Cho $n \ge 3$.

1. Một tam giác phân phẳng có $n$ đỉnh có $3n - 6$ cạnh và $2n - 4$ mặt.
2. Một đồ thị phẳng có $n$ đỉnh là phẳng cực đại khi và chỉ khi nó có $3n - 6$ cạnh. Khi đó mỗi hình vẽ của nó là một tam giác phân phẳng.
3. Mỗi đồ thị phẳng có $n$ đỉnh là một đồ thị con bao trùm của một đồ thị phẳng cực đại.
4. Một tam giác phân phẳng có $n \ge 4$ đỉnh là 3-liên thông.
:::

::: proof
1. Một mặt có biên là một tam giác chỉ chạm một thành phần liên thông, nên một tam giác phân phẳng là liên thông. Mỗi mặt có độ dài 3, nên $3f = 2m$. Khi đó công thức Euler $n - m + f = 2$ cho $m = 3n - 6$ và $f = 2n - 4$.

2. Một đồ thị có $3n - 6$ cạnh là phẳng cực đại, vì thêm một cạnh sẽ vi phạm @eq:col-planar-edges. Ngược lại, cho $G$ là phẳng cực đại và vẽ nó. Nếu một mặt không có biên là một tam giác, một cạnh mới đặt vừa bên trong mặt đó [@diestel2017, Section 4.2], trái với tính cực đại. Vậy hình vẽ là một tam giác phân, và nó có $3n - 6$ cạnh theo phần 1.

3. Thêm cạnh vào đồ thị phẳng chừng nào nó còn phẳng. Quá trình này dừng, và nó kết thúc với một đồ thị phẳng cực đại.

4. Cho $T$ là một tam giác phân phẳng và $x$ là một đỉnh. Các mặt tại $x$ là các tam giác $x u_1 u_2, x u_2 u_3, \dots, x u_d u_1$, trong đó $u_1, \dots, u_d$ là các đỉnh kề của $x$ theo thứ tự của chúng quanh $x$. Vậy các đỉnh kề của $x$ nằm trên một chu trình $L_x$ của $T - x$, gọi là [vòng liên kết]{.idx} của $x$. Nếu $d = 2$, cả hai mặt tại $x$ đều có biên là tam giác $x u_1 u_2$, nên tam giác này là toàn bộ $T$, trái với $n \ge 4$. Do đó $d \ge 3$.

Trước hết, $T - x$ liên thông. Mỗi thành phần liên thông của $T - x$ chứa một đỉnh kề của $x$, và mọi đỉnh kề của $x$ nằm trên đồ thị liên thông $L_x$. Vậy $T$ là 2-liên thông. Tiếp theo, cho $y \ne x$. Mỗi thành phần liên thông của $T - \{x, y\}$ chứa một đỉnh kề của $x$, nếu không $\{y\}$ sẽ tách nó khỏi $x$, trái với tính 2-liên thông. Các đỉnh kề của $x$ khác $y$ nằm trên $L_x - y$, là một đường đi hoặc một chu trình nên liên thông. Do đó $T - \{x, y\}$ liên thông, và $T$ là 3-liên thông.
:::

Theo phần 3 và phần 4, Chương 7 và Chương 6 có thể thêm cạnh vào một đồ thị phẳng đã vẽ cho đến khi nó là một tam giác phân. Đồ thị đối ngẫu của một tam giác phân có $n \ge 4$ đỉnh là đồ thị bậc ba, vì mỗi mặt có độ dài 3, và nó không có cầu, vì $T$ không có khuyên (@exr:kur-dual-loops).

::: check chk:kur-plane-graphs
1. Một tam giác phân phẳng có 12 đỉnh. Nó có bao nhiêu cạnh và bao nhiêu mặt?
2. Vẽ đồ thị đối ngẫu của đồ thị phẳng đã vẽ $C_5$. Đó là đa đồ thị nào?
3. Khối lập phương $Q_3$ có 8 đỉnh và 12 cạnh. Nó có phẳng cực đại không?
:::
