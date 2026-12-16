---
title: "Nhiều màu hơn"
source: content/D11-olympiad-combinatorics/08-colouring-tiling/02-tile-more-colours.md
source_hash: "dd72c189"
translator: agent
reviewed_by: ""
---

Một quân domino có hai ô, và hai màu hợp với nó. Một thanh gồm $k$ ô trên một hàng hoặc một cột, thanh $1 \times k$, hợp với $k$ màu. Cho ô $(x, y)$ màu $(x + y) \bmod k$, một trong các số $0, 1, \dots, k - 1$. Dọc một hàng, các màu đi theo thứ tự $0, 1, \dots, k - 1, 0, 1, \dots$, và điều tương tự đúng dọc một cột. Vậy mỗi thanh gồm $k$ ô liên tiếp trên một hàng hoặc một cột phủ mỗi màu đúng một lần. Một bảng được lát bằng $t$ thanh có đúng $t$ ô mỗi màu.

## Thanh độ dài k

::: theorem thm:tile-bars (Thanh)
Cho $k \ge 1$. Bảng $a \times b$ lát được bằng các thanh $1 \times k$, theo hàng và theo cột, khi và chỉ khi $k$ chia hết $a$ hoặc $k$ chia hết $b$.
:::

::: proof
Nếu $k$ chia hết $b$, đặt $b/k$ thanh nối đuôi nhau trên mỗi hàng. Nếu $k$ chia hết $a$, làm như vậy trên mỗi cột.

Bây giờ giả sử $k$ không chia hết $a$ và cũng không chia hết $b$. Viết $a = qk + r$ và $b = sk + t$ với $0 < r < k$ và $0 < t < k$, và do tính đối xứng giữa hàng và cột, giả sử $r \le t$. Cắt bảng thành ba phần, như ở bên phải của @fig:tile-strips. Các hàng từ 0 đến $qk - 1$ tạo thành một bảng có $qk$ hàng. Phần còn lại của các cột từ 0 đến $sk - 1$ tạo thành một bảng có $sk$ cột. Góc còn thừa có $r$ hàng và $t$ cột. Hai phần đầu lát được bằng thanh, nên chúng chứa mỗi màu số lần như nhau. Còn phải chứng minh rằng góc thì không.

Đánh số các ô của góc là $(u, v)$ tính từ góc dưới bên trái của chính nó, với $0 \le u < t$ và $0 \le v < r$. Màu của một ô là $(u + v) \bmod k$, vì góc bắt đầu tại ô $(sk, qk)$. Tổng $u + v$ không vượt quá $r + t - 2 < 2k$. Màu $r - 1$ chỉ đến từ tổng $u + v = r - 1$, vì $r - 1 + k > r + t - 2$. Tổng đó có $r$ nghiệm, với $v = 0, 1, \dots, r - 1$. Màu $t$ chỉ đến từ tổng $u + v = t$, có $r - 1$ nghiệm với $v = 1, \dots, r - 1$, vì $u \le t - 1$ đòi hỏi $v \ge 1$. Các màu $r - 1$ và $t$ khác nhau, vì $r - 1 < t < k$. Vậy góc, và cùng với nó cả bảng, có nhiều ô màu $r - 1$ hơn ô màu $t$. Một cách lát bằng thanh sẽ cho các số bằng nhau, nên không có cách lát nào.
:::

::: figure fig:tile-strips {fig=d11-tile-strips}
Màu $(x + y) \bmod 4$ trên bảng $6 \times 6$. Trái: mỗi thanh bốn ô phủ các màu 0, 1, 2, 3 mỗi màu một lần, nhưng bảng có 9, 10, 9 và 8 ô của bốn màu. Phải: bảng chia thành một phần $4 \times 6$, một phần $2 \times 4$ và một góc $2 \times 2$. Hai phần chứa mỗi màu số lần như nhau, còn góc có hai ô màu 1 và không có ô màu 3 nào.
:::

Với bảng $6 \times 6$ và $k = 4$, chứng minh có $r = t = 2$, và góc có hai ô màu $r - 1 = 1$ và một ô màu $t = 2$. Diện tích của bảng, 36, chia hết cho 4, nên việc đếm ô không loại trừ được một cách lát. Cách tô màu thì loại trừ được.

## Viên gạch

Một hình chữ nhật được lát bằng các hình chữ nhật lớn hơn quy về trường hợp thanh. Một viên gạch là một hình chữ nhật $a \times b$, đặt trên bảng theo hướng nào cũng được.

::: corollary cor:tile-bricks (Gạch trong mặt phẳng)
Nếu bảng $m \times n$ lát được bằng các viên gạch $a \times b$, thì $a$ chia hết $m$ hoặc $n$, và $b$ chia hết $m$ hoặc $n$.
:::

::: proof
Mỗi viên gạch, theo hướng nào cũng vậy, cắt được thành các thanh $1 \times a$: nó gồm $b$ thanh độ dài $a$ đặt cạnh nhau. Vậy một cách lát bằng gạch cho một cách lát bằng các thanh $1 \times a$, và @thm:tile-bars cho thấy $a$ chia hết $m$ hoặc $n$. Điều tương tự đúng với $b$.
:::

Hai phép chia có thể dùng cùng một cạnh. Các viên gạch $1 \times 2$ lát được bảng $2 \times 3$, và 1 và 2 đều chia hết 2. N. G. de Bruijn chứng minh kết quả này cho các hộp trong không gian, và tìm ra những viên gạch nào luôn lấp đầy một hộp theo cách này [@debruijn1969]. Chứng minh của ông dùng cách tô màu bằng số phức của @sec:tile-weights.

## Đường chéo theo hai hướng

Một cách tô màu cũng có thể xác định vị trí của một mảnh bị thiếu. Ở đây một bảng được lát bằng các thanh và một ô đơn.

::: example ex:tile-monomino (Thanh ba ô và một ô)
Bảng $8 \times 8$ được lát bằng 21 thanh $1 \times 3$ và một ô đơn. Ô đơn có thể nằm ở đâu?

Tô ô $(x, y)$ bằng $(x + y) \bmod 3$. Mỗi thanh phủ mỗi màu một lần, và bảng có 22 ô màu 1 và 21 ô của mỗi màu 0 và 2. 21 thanh phủ 21 ô mỗi màu, nên ô đơn có màu 1: $x + y \equiv 1 \pmod 3$. Lấy đối xứng bảng qua đường thẳng đứng ở giữa, phép này biến $(x, y)$ thành $(7 - x, y)$. Cách lát đối xứng có ô đơn tại $(7 - x, y)$, nên cũng có $7 - x + y \equiv 1$, tức là $x - y \equiv 0 \pmod 3$. Khi đó $2x \equiv 1$, nên $x \equiv 2$ và $y \equiv 2 \pmod 3$. Ô đơn là một trong các ô $(2, 2)$, $(2, 5)$, $(5, 2)$ và $(5, 5)$. Cả bốn vị trí đều được: @exr:tile-monomino-build yêu cầu tìm cách lát.
:::

Cách tô màu thứ hai, $(x - y) \bmod 3$, chạy dọc theo các đường chéo kia. Nó xuất hiện ở đây nhờ một phép đối xứng của bảng. Đây là một mẹo thường gặp: khi một cách tô màu để lại nhiều ứng viên, hãy áp dụng một phép đối xứng của bảng vào cách tô màu và lấy giao.

::: check chk:tile-more-colours
1. Bảng nào trong các bảng $6 \times 10$, $8 \times 9$ và $10 \times 15$ lát được bằng các thanh $1 \times 4$? Còn bằng các thanh $1 \times 6$ thì sao?
2. Trong chứng minh của @thm:tile-bars với $k = 5$, $r = 2$ và $t = 3$, liệt kê các ô của góc có màu 1 và màu 3.
3. Bảng $12 \times 15$ có lát được bằng các viên gạch $2 \times 8$ không?
:::
