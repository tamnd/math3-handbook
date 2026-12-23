---
title: "Các mặt"
source: content/G9-differential-topology/07-handle-decompositions/07-hndl-surfaces.md
source_hash: "e6323ac1"
translator: agent
reviewed_by: ""
---

G5 phân loại các mặt đóng bằng các từ của các đa giác (@thm:cw-classification). Mục này tìm ra cùng danh sách đó bằng các dải trượt trên một đĩa. Chứng minh ngắn hơn, và cho một vi phôi chứ không chỉ một phép đồng phôi.

## Các dải trên một đĩa

Cho $\Sigma$ là một mặt đóng liên thông. Theo @prop:hndl-one-zero-handle, nó có một phân tích với một đĩa $D$, một số dải và một nắp. Hợp $A$ của đĩa và các dải có một đường tròn biên, vì nắp đậy kín nó.

Một dải có hai *chân* trên đường tròn $\partial D$. Hãy đi một vòng quanh đường tròn và ghi lại một chữ cái cho mỗi chân. Kết quả là một từ vòng trong đó mỗi chữ cái xuất hiện hai lần, ví dụ $a\,a$ hoặc $a\,b\,a\,b$. Với mỗi chữ cái, ta cũng ghi lại dải là *không xoắn*, tức là đĩa cùng với dải này định hướng được, hay là *xoắn*. Theo @prop:hndl-isotopy, từ này và các loại dải xác định $A$ sai khác một vi phôi. Ta có thể di chuyển vị trí của một chân dọc theo đường tròn bằng một phép đẳng luân, miễn là nó không gặp một chân khác, và tại mỗi chân chỉ có hướng là quan trọng.

Hai dải $a$ và $b$ *xen kẽ* nhau nếu các chân của chúng luân phiên nhau dọc theo đường tròn, $a\,b\,a\,b$. Một chữ cái có hai chân kề nhau, $a\,a$, đứng bên cạnh phần còn lại của mặt. Vậy với hai từ $w_1$ và $w_2$, mặt của $w_1w_2$ là tổng liên thông theo biên của các mặt của $w_1$ và $w_2$.

*Phép trượt.* Giả sử một chân của $a$ đứng ngay bên cạnh một chân của $b$. Chân này trượt được dọc theo mép của $b$ đến chân kia của $b$. @fig:hndl-surface-edges cho biết chỗ mà chân này đến.

::: figure fig:hndl-surface-edges {fig=g9-hndl-surface-edges width=0.9}
Các mép của một dải $b$ trên một đĩa. Biên của đĩa được vẽ như một đường thẳng, và đĩa nằm ở phía dưới đường này. (a) Nếu $b$ không xoắn thì mỗi mép nối phía trái của một chân với phía phải của chân kia. (b) Nếu $b$ xoắn thì một mép nối hai phía trái và mép kia nối hai phía phải.
:::

- Nếu $b$ không xoắn thì một chân ở bên trái một chân của $b$ đến bên phải chân kia của $b$, và ngược lại. Loại của $a$ giữ nguyên.
- Nếu $b$ xoắn thì một chân ở bên trái một chân của $b$ đến bên trái chân kia, và phía phải cũng vậy. Loại của $a$ thay đổi, vì bây giờ $a$ cũng chạy qua nửa vòng xoắn của $b$.

::: lemma lem:hndl-three-bands (Một dải xoắn làm thay đổi hai dải không xoắn) {lean="none: Mathlib không có phép dán các đa tạp dọc theo biên"}
Một đĩa với một dải xoắn $c$ và hai dải không xoắn xen kẽ nhau $a$, $b$, có từ $c\,c\,a\,b\,a\,b$, qua sáu phép trượt trở thành một đĩa với ba dải xoắn và từ $c\,c\,b\,b\,a\,a$.
:::

::: proof
Trong bảng, chân di chuyển được đánh dấu bằng một dấu mũ, và cột cuối liệt kê các dải xoắn.

| Bước | Phép trượt | Từ sau phép trượt | Các dải xoắn |
| --- | --- | --- | --- |
| bắt đầu | | $c\,c\,a\,b\,a\,b$ | $c$ |
| 1 | $a$ qua $c$ | $c\,\hat{a}\,c\,b\,a\,b$ | $a, c$ |
| 2 | $b$ qua $a$ | $c\,\hat{b}\,a\,c\,a\,b$ | $a, b, c$ |
| 3 | $c$ qua $a$ | $c\,b\,\hat{c}\,a\,a\,b$ | $a, b$ |
| 4 | $b$ qua $a$ | $c\,b\,c\,a\,\hat{b}\,a$ | $a$ |
| 5 | $b$ qua $a$ | $c\,b\,c\,\hat{b}\,a\,a$ | $a, b$ |
| 6 | $c$ qua $b$ | $c\,\hat{c}\,b\,b\,a\,a$ | $a, b, c$ |

Trong bước 1, chân của $a$ ở bên phải chân thứ hai của $c$, và $c$ xoắn, nên chân này đến bên phải chân thứ nhất. Trong bước 2, chân thứ nhất của $b$ ở bên trái chân thứ hai của $a$. Trong bước 3, chân thứ hai của $c$ ở bên trái cùng chân đó của $a$. Trong bước 4, chân thứ hai của $b$ ở bên phải chân đó, và trong bước 5 nó ở bên trái chân đó. Trong bước 6, chân thứ hai của $c$ ở bên trái chân thứ hai của $b$. Cả sáu phép trượt này đều đi qua một dải xoắn, nên mỗi phép trượt làm thay đổi loại của dải di chuyển.
:::

Một đĩa với một dải xoắn chứa một dải Möbius, nên nó không định hướng được. Vậy khi đĩa cùng với các dải định hướng được, mọi dải đều không xoắn.

## Sự phân loại

Gọi $T_1$ là mặt của $a\,b\,a\,b$ với các dải không xoắn, và gọi $M_1$ là dải Möbius, tức là mặt của $c\,c$ với một dải xoắn. Cả hai mặt đều có một đường tròn biên. Khi thêm một nắp, từ $T_1$ ta được mặt xuyến, và từ $M_1$ ta được $\mathbb{R}P^2$. Thật vậy, theo @ex:hndl-spheres, mặt xuyến là một đĩa với hai dải và một nắp. Các dải không xoắn vì mặt xuyến định hướng được, và chúng xen kẽ nhau vì nếu không thì $A$ có ba đường tròn biên.

::: theorem thm:hndl-surfaces (Các mặt đóng sai khác một vi phôi) {lean="none: Mathlib không có sự phân loại các mặt"}
Mỗi mặt đóng liên thông vi phôi với đúng một trong các mặt
$$ S^2 , \qquad \#^g \, T^2 \ (g \geq 1) , \qquad \#^h \, \mathbb{R}P^2 \ (h \geq 1) . $$ {#eq:hndl-surface-list}
Hai loại đầu định hướng được, với $\chi = 2$ và $\chi = 2 - 2g$. Loại cuối không định hướng được, với $\chi = 2 - h$.
:::

::: proof
*Bước 1, các khối.* Cho $A$ là một đĩa với $k \geq 1$ dải và với một đường tròn biên. Ta chứng tỏ rằng các phép trượt cho một từ gồm các khối $c\,c$ với $c$ xoắn và các khối $a\,b\,a\,b$ với $a$, $b$ không xoắn.

Giả sử có một dải xoắn $c$. Đĩa với $c$ là một dải Möbius, và biên của dải Möbius này là một đường tròn. Mọi dải khác đều có các chân trên đường tròn này. Bằng một phép đẳng luân của đường tròn, ta di chuyển tất cả các chân này vào một cung nhỏ của đường tròn này nằm trong $\partial D$. Trên đường đi, chúng trượt qua $c$. Bây giờ từ là $c\,c\,w$.

Giả sử mọi dải đều không xoắn. Lấy một dải $a$ trong số đó. Đĩa với $a$ là một hình vành khăn. Nếu mỗi dải khác có cả hai chân trên cùng một đường tròn trong hai đường tròn biên thì $\partial A$ có ít nhất một thành phần cho mỗi đường tròn này. Vậy có một dải $b$ có một chân trên mỗi đường tròn. Khi đó $a$ và $b$ xen kẽ nhau. Ta đi theo biên của đĩa với $a$ và $b$. Bắt đầu ở phía trái của chân thứ nhất. Mép ở đó dẫn đến phía phải của chân thứ ba, rồi $\partial D$ dẫn đến phía trái của chân thứ tư. Trong mỗi bước như thế, ta đi từ phía trái của một chân đến phía phải của chân kia của cùng dải, rồi dọc theo $\partial D$ đến phía trái của chân tiếp theo. Sau bốn bước, cả bốn mép đều đã được dùng, nên đây là một đường tròn. Hãy di chuyển các chân của mọi dải khác trên đường tròn này vào một cung nhỏ trong $\partial D$. Từ là $a\,b\,a\,b\,w$.

Trong cả hai trường hợp, $A$ là tổng liên thông theo biên của một khối và mặt $A'$ của $w$. Một tổng liên thông theo biên của hai mặt có $r$ và $s$ đường tròn biên có $r + s - 1$ đường tròn biên. Vậy $\partial A'$ là một đường tròn, và $A'$ có ít dải hơn. Ta tiếp tục với $A'$. Các phép trượt của các chân trong $w$ không chạm đến các khối đã xong.

*Bước 2, một loại.* Thứ tự của các khối không quan trọng. Một phép đẳng luân của đường tròn biên di chuyển một cung chứa mọi chân của một khối dọc theo các khối khác, và cuối cùng khối này vẫn có từ như cũ, có thể đọc theo chiều ngược lại. Nếu có một khối $c\,c$ thì ta dùng khối này với @lem:hndl-three-bands để thay mỗi khối $a\,b\,a\,b$ bằng hai khối gồm các dải xoắn. Vậy $A$ vi phôi với $\natural^g T_1$ hoặc với $\natural^h M_1$, hoặc là một đĩa.

*Bước 3, nắp.* Nắp được gắn bằng một vi phôi của một đường tròn. Theo @exr:tubn-two-discs, vi phôi này đẳng luân với ánh xạ đồng nhất hoặc với một phép phản xạ, và một phép phản xạ mở rộng được ra nắp. Vậy theo @prop:hndl-isotopy, $\Sigma$ được xác định bởi $A$. Đĩa $A = D$ cho $S^2$.

Ta so sánh với tổng liên thông. Trong mặt của $w_1 w_2$ có thêm một nắp, gọi $A_1$ và $A_2$ là hai nửa của $D$ với các dải của $w_1$ và của $w_2$, được làm nhỏ đi một chút. Phần còn lại gồm một dải của $D$ nằm giữa hai phần này, cùng với cái nắp. Nắp chạm vào dải dọc theo hai mép tự do của dải. Vậy phần còn lại là một hình vành khăn có một đường tròn biên trên $A_1$ và một đường tròn biên trên $A_2$. Đây là một vành cổ, và $\Sigma$ là $A_1$ và $A_2$ được dán dọc theo các đường tròn biên của chúng. Các mặt $A_i$ có thêm một nắp, rồi bỏ nắp đi, cho cùng kết quả đó. Ánh xạ dán không quan trọng: một phép phản xạ của từ $a\,b\,a\,b$ hoặc $c\,c$ là một vi phôi của $T_1$ hoặc $M_1$ đảo ngược đường tròn biên. Vậy $\natural^g T_1$ có thêm một nắp là $\#^g T^2$, và $\natural^h M_1$ có thêm một nắp là $\#^h \mathbb{R}P^2$.

*Bước 4, không có lặp lại.* Theo @eq:hndl-euler, một mặt có $k$ dải có $\chi = 1 - k + 1$, với $k = 2g$ hoặc $k = h$. Mặt này định hướng được khi và chỉ khi mọi dải đều không xoắn. Số $\chi$ và tính định hướng được không thay đổi dưới các vi phôi, và chúng cùng nhau xác định vị trí trong danh sách @eq:hndl-surface-list.
:::

Đặc trưng Euler và tính định hướng được cũng là các bất biến của các phép đồng phôi (@cor:cw-distinct-surfaces). Vậy hai mặt trơn đóng đồng phôi với nhau thì vi phôi với nhau. Trong số chiều $4$ và trong số chiều $7$, khẳng định này sai, và Chương 10 có một ví dụ trong số chiều $7$.

::: example ex:hndl-surface-word (Tìm mặt)
Bốn dải không xoắn có từ $a\,b\,c\,d\,a\,b\,c\,d$. Ta đếm các đường tròn biên. Đánh số các chân từ $0$ đến $7$. Từ phía phải của chân $i$, ta đi dọc theo đĩa đến phía trái của chân $i + 1$. Dải của chân này không xoắn, nên mép của dải dẫn đến phía phải của chân $i + 1 + 4$. Vậy trong mỗi bước, số thứ tự của chân tăng thêm $5$ modulo $8$. Vì $5$ nguyên tố cùng nhau với $8$, một đường tròn dùng cả tám mép. Một nắp đậy kín mặt này, và $\chi = 1 - 4 + 1 = -2$. Mọi dải đều không xoắn, nên mặt này là $T^2 \# T^2$.

Với ba dải không xoắn $a\,b\,c\,a\,b\,c$, mỗi bước tăng $4$ modulo $6$. Có hai đường tròn, mỗi đường tròn có ba mép. Hai nắp cho $\chi = 1 - 3 + 2 = 0$, và mặt này là một mặt xuyến.
:::

::: check chk:hndl-surfaces
1. Một đĩa có hai dải xen kẽ nhau, cả hai đều xoắn, và một nắp nếu có thể. Có bao nhiêu đường tròn biên, và đây là mặt nào?
2. Trong danh sách, $T^2 \# T^2 \# \mathbb{R}P^2$ là mặt nào?
3. Bước 1 dùng tính liên thông của $\partial A$ ở chỗ nào?
4. Các phép trượt trong @lem:hndl-three-bands có làm thay đổi số đường tròn biên không?
:::
