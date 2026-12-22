---
title: Định lý năm màu
source: content/D1-discrete-mathematics/13-colorings-planar/07-five-colors.md
source_hash: "84e12b58"
translator: agent
reviewed_by: ""
---

Bây giờ ta trở lại câu hỏi của chương: một bản đồ cần bao nhiêu màu? Bỏ một đỉnh bậc nhiều nhất 5 đi, tô màu phần còn lại, rồi đặt nó trở lại. Kế hoạch này cho sáu màu, và với phép đổi hai màu dọc theo một xích nó cho năm màu.

## Sáu màu

::: proposition prop:col-six-colors (Sáu màu là đủ) {lean="none: rests on cor:col-degree-five and the deletion of a vertex from a drawing"}
Mỗi đồ thị phẳng tô được bằng 6 màu.
:::

::: proof
Ta dùng quy nạp theo số đỉnh $n$. Một đồ thị có nhiều nhất 6 đỉnh tô được bằng 6 màu, vì mỗi đỉnh có thể có một màu riêng. Cho $G$ là đồ thị phẳng có $n \ge 7$ đỉnh. Theo @cor:col-degree-five nó có một đỉnh $v$ bậc nhiều nhất 5. Đồ thị $G - v$ là phẳng, vì một hình vẽ của $G$ bỏ đi điểm của $v$ và các cung tại $v$ là một hình vẽ của $G - v$. Theo giả thiết quy nạp nó có một cách tô 6 màu. Các đỉnh kề của $v$ dùng nhiều nhất 5 màu, nên một trong 6 màu còn trống cho $v$.
:::

## Xích Kempe

Với năm màu kế hoạch đó chỉ thất bại khi $v$ có năm đỉnh kề với năm màu khác nhau. Khi đó ta thay đổi cách tô màu $G - v$ để giải phóng một màu, bằng một công cụ mà A. B. Kempe đã dùng năm 1879 trong một lần thử chứng minh rằng bốn màu là đủ [@kempe1879].

::: definition def:col-kempe-chain (Xích Kempe)
Cho $c$ là một cách tô màu một đồ thị $G$, và cho $i \ne j$ là hai màu. Cho $G_{ij}$ là đồ thị con của $G$ cảm sinh bởi các đỉnh có màu $i$ hoặc $j$. Một **xích Kempe** theo các màu $i$ và $j$ là một thành phần liên thông của $G_{ij}$. Với một đỉnh $u$ có màu $i$ hoặc $j$, xích Kempe của $u$ là thành phần liên thông của $G_{ij}$ chứa $u$.
:::

::: lean def:col-kempe-chain
:::

::: lemma lem:col-kempe-swap (Đổi các màu trên một xích)
Cho $c$ là một cách tô màu $G$, và cho $K$ là một xích Kempe theo các màu $i$ và $j$. Đổi chỗ các màu $i$ và $j$ trên các đỉnh của $K$, và giữ nguyên mọi màu khác. Kết quả là một cách tô màu $G$.
:::

::: proof
Cho $xy$ là một cạnh. Nếu không đầu mút nào nằm trong $K$, không có gì thay đổi tại $xy$. Nếu cả hai đầu mút nằm trong $K$, cả hai màu đều được đổi chỗ, và chúng vẫn khác nhau. Giả sử $x \in K$ và $y \notin K$. Nếu $c(y)$ là $i$ hoặc $j$, thì $y$ sẽ là một đỉnh của $G_{ij}$ nối với $x$, và do đó nó nằm trong thành phần liên thông $K$ của $x$. Vậy $c(y)$ không phải là $i$ cũng không phải là $j$, và màu mới của $x$, là $i$ hoặc $j$, khác $c(y)$.
:::

::: lean lem:col-kempe-swap
:::

## Năm màu

::: theorem thm:five-color (Định lý năm màu) {lean="none: rests on cor:col-degree-five and on the order of the neighbours of a vertex in a drawing"}
Mỗi đồ thị phẳng tô được bằng 5 màu.
:::

::: proof
Ta dùng quy nạp theo số đỉnh $n$. Một đồ thị có nhiều nhất 5 đỉnh tô được bằng 5 màu. Cho $G$ là một đồ thị phẳng đã vẽ có $n \ge 6$ đỉnh. Theo @cor:col-degree-five nó có một đỉnh $v$ bậc nhiều nhất 5, và theo giả thiết quy nạp $G - v$ có một cách tô 5 màu $c$. Nếu các đỉnh kề của $v$ dùng nhiều nhất 4 màu theo $c$, ta cho $v$ một màu thứ năm và xong.

Vậy giả sử $v$ có năm đỉnh kề với năm màu khác nhau. Đặt tên chúng là $v_1, \dots, v_5$ theo thứ tự chiều kim đồng hồ mà các cung của chúng rời khỏi $v$, và đặt tên các màu sao cho $c(v_k) = k$. @fig:five-color-kempe cho thấy tình huống này.

Cho $K$ là xích Kempe của $v_1$ theo các màu 1 và 3 đối với cách tô $c$ của $G - v$. Trước hết giả sử $v_3 \notin K$. Đổi các màu 1 và 3 trên $K$. Theo @lem:col-kempe-swap kết quả là một cách tô màu $G - v$. Bây giờ $v_1$ có màu 3, và $v_3$ vẫn có màu 3, vì nó không nằm trong $K$. Các đỉnh kề khác giữ các màu 2, 4 và 5. Không đỉnh kề nào của $v$ có màu 1, nên $v$ có thể nhận màu đó.

Tiếp theo giả sử $v_3 \in K$. Khi đó $G - v$ có một đường đi $P$ từ $v_1$ tới $v_3$ mà mọi đỉnh của nó có màu 1 hoặc 3. Cùng với các cạnh $v v_1$ và $v v_3$ nó tạo thành một chu trình $C$ qua $v$, được vẽ thành một đa giác khép kín. Gần $v$, các cung tới $v_1$ và $v_3$ chia một hình tròn nhỏ quanh $v$ thành hai hình quạt. Cung tới $v_2$ bắt đầu trong một hình quạt và các cung tới $v_4$ và $v_5$ bắt đầu trong hình quạt kia, do thứ tự theo chiều kim đồng hồ. Các cung này không gặp $C$ ngoài tại $v$, nên theo @thm:col-jordan đỉnh $v_2$ nằm ở một phía của $C$ và $v_4$ nằm ở phía kia. Do đó mọi đường đi từ $v_2$ tới $v_4$ trong $G - v$ đều gặp một đỉnh của $C$ khác $v$, và các đỉnh này có màu 1 hoặc 3. Vậy xích Kempe $L$ của $v_2$ theo các màu 2 và 4 không chứa $v_4$. Đổi các màu 2 và 4 trên $L$. Bây giờ $v_2$ có màu 4, $v_4$ vẫn có màu 4, và không đỉnh kề nào của $v$ có màu 2. Cho $v$ màu 2.
:::

::: figure fig:five-color-kempe {fig=d1-five-color-kempe width=1.0}
Bước của chứng minh định lý năm màu. Đỉnh $v$ chưa được tô, và các đỉnh kề $v_1, \dots, v_5$ của nó có các màu từ 1 tới 5. (a) Xích Kempe của $v_1$ theo các màu 1 và 3, được vẽ đậm, không tới được $v_3$. (b) Sau khi đổi 1 và 3 trên xích đó, không đỉnh kề nào của $v$ có màu 1, và $v$ nhận màu đó. (c) Trong một đồ thị khác, xích của $v_1$ tới được $v_3$. Cùng với $v$ nó khép thành một chu trình, được tô bóng, có $v_2$ ở bên trong và $v_4$ ở bên ngoài, nên xích của $v_2$ theo các màu 2 và 4 không thể tới được $v_4$.
:::

Chứng minh là một thuật toán: nó lần lượt bỏ từng đỉnh bậc nhiều nhất 5 rồi đặt chúng trở lại theo thứ tự ngược lại, mỗi lần với nhiều nhất một phép đổi dọc theo một xích. @exr:col-five-color yêu cầu bạn viết nó ra đầy đủ.

## Bốn màu

::: theorem thm:four-color (Định lý bốn màu) {lean="none: every known proof checks hundreds of configurations by computer, and there is no Lean form of it to build on"}
Mỗi đồ thị phẳng tô được bằng 4 màu.
:::

Chứng minh năm 1879 của Kempe được chấp nhận trong mười một năm, cho tới khi P. J. Heawood tìm ra một đồ thị mà trên đó nó sai. Chứng minh đúng đầu tiên, của K. Appel và W. Haken năm 1976 [@appel1977], quy định lý về 1936 cấu hình, mỗi cấu hình được máy tính kiểm tra.

Mathlib chưa có đồ thị phẳng, nên cuốn sách này ghi lại định lý bốn màu trong Lean như một phát biểu, `def FourColorTheorem : Prop`, không có chứng minh. Cận bốn là tốt nhất có thể, vì $K_4$ là phẳng và cần bốn màu, cũng như bản đồ của @fig:map-coloring.

::: pitfall pit:col-kempe-error (Hai phép đổi cùng lúc có thể thất bại)
Kempe đã thử chứng minh bốn màu theo cùng cách đó. Trong trường hợp khó, $v$ có bậc 5 và các đỉnh kề của nó dùng bốn màu, một màu dùng hai lần, và Kempe thực hiện hai phép đổi dọc theo hai xích, mỗi phép tự nó giải phóng một màu. Nhưng phép đổi thứ nhất có thể làm thay đổi xích thứ hai, và ví dụ của Heawood cho thấy hai phép đổi cùng nhau có thể không để lại màu trống nào. Hãy tính lại mỗi xích sau mỗi phép đổi.
:::

::: check chk:col-five-colors
1. Một cách tô 5 màu của $G - v$ cho năm đỉnh kề của $v$ các màu 1, 2, 2, 3, 4. Đỉnh $v$ có thể nhận màu nào?
2. Trong chứng minh, vì sao ta chọn các màu 1 và 3, chứ không phải 1 và 2, cho xích thứ nhất?
3. Vì sao chứng minh của @prop:col-six-colors, ở dạng hiện tại, không cho 5 màu?
:::
