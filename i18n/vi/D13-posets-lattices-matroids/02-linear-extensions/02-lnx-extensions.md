---
title: "Mở rộng tuyến tính"
source: content/D13-posets-lattices-matroids/02-linear-extensions/02-lnx-extensions.md
source_hash: "6adfde02"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa các mở rộng tuyến tính của một tập sắp thứ tự và chứng minh ba điều về chúng. Mỗi cặp không so sánh được có thể được đặt theo thứ tự nào cũng được. Do đó tập sắp thứ tự là giao của các mở rộng tuyến tính của nó. Và hai mở rộng tuyến tính bất kỳ được nối với nhau bằng một dãy bước nhỏ.

::: definition def:lnx-extension (Mở rộng tuyến tính) {lean="none: Mathlib has the type LinearExtension; planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn có $n$ phần tử. Một **mở rộng tuyến tính** của $P$ là một danh sách $x_1, x_2, \dots, x_n$ gồm các phần tử của $P$, mỗi phần tử xuất hiện một lần, sao cho $x_i < x_j$ kéo theo $i < j$. Số mở rộng tuyến tính của $P$ là $e(P)$. Nếu $x = x_i$, thì *vị trí* của $x$ trong mở rộng tuyến tính $L$ là $r_L(x) = i$.
:::

Ta thường viết một mở rộng tuyến tính như một từ, chẳng hạn $c \, a \, b$ cho danh sách $c, a, b$. Một danh sách các phần tử cũng chính là một thứ tự toàn phần $\preceq$ trên $P$, với $x_i \preceq x_j$ khi $i \le j$. Điều kiện trong định nghĩa nói rằng $x \le y$ kéo theo $x \preceq y$. Vậy một mở rộng tuyến tính là một thứ tự toàn phần trên cùng tập đó và chứa thứ tự của $P$. Đó là lý do của tên gọi.

Tập sắp thứ tự $2 + 1$ của @fig:lnx-judge có $e(2 + 1) = 3$, với ba mở rộng của @eq:lnx-three-orders. Một xích $x_1 < x_2 < \dots < x_n$ có đúng một mở rộng tuyến tính, đó là chính xích ấy. Một phản xích có $n$ phần tử có $n!$ mở rộng tuyến tính, vì mỗi danh sách các phần tử của nó là một mở rộng. Với mỗi tập sắp thứ tự có $n$ phần tử, $1 \le e(P) \le n!$; đoạn tiếp theo chứng minh cận dưới.

Mỗi tập sắp thứ tự hữu hạn có một mở rộng tuyến tính. Vẽ một cung từ $x$ đến $y$ cho mỗi cặp $x < y$. Một chu trình có hướng $x_1 \to x_2 \to \dots \to x_k \to x_1$ sẽ cho $x_1 < x_1$ theo tính bắc cầu, nên đồ thị có hướng này không có chu trình. Nhắc lại từ D3 rằng mỗi đồ thị có hướng không chu trình có một [[topological-order|thứ tự tôpô]] (@thm:dig-topological-order). Một thứ tự tôpô của đồ thị này chính là một mở rộng tuyến tính của $P$. Thuật toán của D3 (@alg:dig-topological) ở mỗi bước đưa ra một đỉnh nguồn, và ở đây một đỉnh nguồn là một phần tử tối tiểu trong số các phần tử chưa được đưa ra.

::: proposition prop:lnx-szpilrajn (Định lý Szpilrajn cho tập sắp thứ tự hữu hạn) {lean="none: Mathlib has extend_partialOrder; planned for Math3/D13/Ch02LinearExtensions.lean; see @exr:lnx-lean-extension"}
Cho $x$ và $y$ là hai phần tử không so sánh được của một tập sắp thứ tự hữu hạn $P$. Khi đó có một mở rộng tuyến tính của $P$ đặt $x$ trước $y$.
:::

::: proof
Định nghĩa một quan hệ $\le_Q$ trên tập $P$: đặt $u \le_Q v$ khi $u \le v$, hoặc khi $u \le x$ và $y \le v$. Ta chỉ ra rằng $\le_Q$ là một thứ tự bộ phận.

Quan hệ này có tính phản xạ, vì $u \le u$. Để chứng minh tính phản đối xứng, giả sử $u \le_Q v$ và $v \le_Q u$ với $u \ne v$. Hai quan hệ này không thể cùng đến từ $\le$, vì $\le$ có tính phản đối xứng. Nếu $u \le x$, $y \le v$ và $v \le u$, thì $y \le v \le u \le x$, nên $y \le x$. Nếu $v \le x$, $y \le u$ và $u \le v$, thì $y \le u \le v \le x$, nên ta lại có $y \le x$. Nếu cả hai quan hệ đều mới, thì $u \le x$ và $y \le u$, nên $y \le x$. Trường hợp nào cũng mâu thuẫn với cách chọn $x$ và $y$.

Để chứng minh tính bắc cầu, cho $u \le_Q v$ và $v \le_Q w$. Nếu cả hai quan hệ đều đến từ $\le$, thì $u \le w$. Nếu $u \le x$, $y \le v$ và $v \le w$, thì $y \le w$, nên $u \le_Q w$. Nếu $u \le v$, $v \le x$ và $y \le w$, thì $u \le x$, nên $u \le_Q w$. Hai quan hệ không thể cùng mới, vì $y \le v$ và $v \le x$ sẽ cho $y \le x$.

Vậy $Q = (P, \le_Q)$ là một tập sắp thứ tự hữu hạn, và nó có một mở rộng tuyến tính $L$. Nếu $u < v$ trong $P$, thì $u <_Q v$, nên $u$ đứng trước $v$ trong $L$. Vậy $L$ là một mở rộng tuyến tính của $P$. Vì $x \le x$ và $y \le y$, ta có $x \le_Q y$, và $L$ đặt $x$ trước $y$.
:::

E. Szpilrajn chứng minh năm 1930 rằng mỗi thứ tự bộ phận trên một tập, hữu hạn hay vô hạn, mở rộng được thành một thứ tự toàn phần trên cùng tập đó [@szpilrajn1930]. Cuốn sách F3 chứng minh trường hợp vô hạn bằng bổ đề Zorn, trong chương về tiên đề chọn, và bước chính của chứng minh ấy là quan hệ $\le_Q$ ở trên. Với các tập sắp thứ tự hữu hạn, không cần đến nguyên lý chọn nào.

::: corollary cor:lnx-intersection (Một tập sắp thứ tự là giao của các mở rộng tuyến tính của nó) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn và $x, y \in P$. Khi đó $x \le y$ khi và chỉ khi $x = y$ hoặc $x$ đứng trước $y$ trong mọi mở rộng tuyến tính của $P$. Do đó $P$ là một xích khi và chỉ khi $e(P) = 1$.
:::

::: proof
Nếu $x < y$, thì theo định nghĩa, $x$ đứng trước $y$ trong mọi mở rộng tuyến tính. Bây giờ cho $x \ne y$ với $x \not\le y$. Nếu $y < x$, thì mọi mở rộng tuyến tính đều đặt $y$ trước $x$, và có ít nhất một mở rộng tuyến tính. Nếu $x$ và $y$ không so sánh được, thì @prop:lnx-szpilrajn, với vai trò của $x$ và $y$ đổi cho nhau, cho một mở rộng tuyến tính đặt $y$ trước $x$. Trong cả hai trường hợp, không phải mọi mở rộng tuyến tính đều đặt $x$ trước $y$.

Một xích có đúng một mở rộng tuyến tính. Nếu $e(P) = 1$, thì theo phần thứ nhất, $x \le y$ đúng khi và chỉ khi $x$ đứng trước $y$ trong mở rộng duy nhất này, hoặc $x = y$. Vậy hai phần tử bất kỳ so sánh được, và $P$ là một xích.
:::

Hệ quả nói rằng một tập sắp thứ tự được xác định bởi tập các mở rộng tuyến tính của nó. Thường thì chỉ vài mở rộng trong số đó đã xác định nó. Chương 3 hỏi số ít nhất các mở rộng tuyến tính có giao bằng $P$.

Điều thứ hai nói về việc đi từ một mở rộng tuyến tính sang một mở rộng khác. Một *phép đổi chỗ* đổi chỗ hai phần tử kề nhau của một mở rộng tuyến tính, tức là hai phần tử ở các vị trí $i$ và $i + 1$. Phép đổi chỗ lại cho một mở rộng tuyến tính khi và chỉ khi hai phần tử kề nhau đó không so sánh được. Thật vậy, chỉ thứ tự của hai phần tử này thay đổi, và một cặp không so sánh được có thể đứng theo thứ tự nào cũng được.

::: proposition prop:lnx-swaps (Các mở rộng tuyến tính được nối bằng các phép đổi chỗ) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $L$ và $L'$ là hai mở rộng tuyến tính của một tập sắp thứ tự hữu hạn $P$, và gọi $d$ là số cặp phần tử mà $L$ và $L'$ đặt theo hai thứ tự khác nhau. Khi đó $L'$ nhận được từ $L$ bằng $d$ phép đổi chỗ hai phần tử kề nhau không so sánh được, với một mở rộng tuyến tính sau mỗi phép đổi chỗ, và không có dãy nào gồm ít phép đổi chỗ hơn làm được điều này.
:::

::: proof
Ta dùng phép quy nạp theo $d$. Nếu $d = 0$, thì $L$ và $L'$ đặt mỗi cặp theo cùng một thứ tự, nên $L = L'$.

Cho $d \ge 1$. Có hai phần tử kề nhau nào đó của $L$ đứng theo thứ tự ngược lại trong $L'$. Thật vậy, nếu với mỗi cặp phần tử kề nhau $x_i, x_{i+1}$ của $L$, $L'$ đều đặt $x_i$ trước $x_{i+1}$, thì $L'$ liệt kê $x_1, x_2, \dots, x_n$ theo đúng thứ tự này, và $d$ sẽ bằng $0$. Cho $x_i, x_{i+1}$ là hai phần tử kề nhau như vậy. Vì $L$ là một mở rộng tuyến tính đặt $x_i$ trước $x_{i+1}$, ta có $x_{i+1} \not< x_i$. Vì $L'$ là một mở rộng tuyến tính đặt $x_{i+1}$ trước $x_i$, ta có $x_i \not< x_{i+1}$. Vậy hai phần tử này không so sánh được.

Đổi chỗ chúng trong $L$, và gọi kết quả là $L_1$. Nó là một mở rộng tuyến tính, và $L_1$ khác $L'$ ở đúng $d - 1$ cặp: cặp $x_i, x_{i+1}$ bây giờ đã khớp, và không cặp nào khác thay đổi. Theo giả thiết quy nạp, thêm $d - 1$ phép đổi chỗ nữa đưa $L_1$ tới $L'$.

Mỗi phép đổi chỗ thay đổi thứ tự của đúng một cặp. Vậy một dãy phép đổi chỗ từ $L$ tới $L'$ có ít nhất $d$ phép đổi chỗ.
:::

::: example ex:lnx-two-plus-two (Các mở rộng của $2 + 2$)
Cho $P$ có bốn phần tử $a, b, c, d$ và chỉ có các quan hệ $a < b$ và $c < d$. Tập sắp thứ tự này là $2 + 2$, gồm hai xích hai phần tử đặt cạnh nhau. Một mở rộng tuyến tính đặt $a$ trước $b$ và $c$ trước $d$. Vậy nó được xác định bởi hai vị trí của $a$ và $b$, và có $\binom{4}{2} = 6$ mở rộng như vậy:
$$ a b c d, \quad a c b d, \quad a c d b, \quad c a b d, \quad c a d b, \quad c d a b . $$
@fig:lnx-swaps nối hai mở rộng khi một phép đổi chỗ đưa mở rộng này thành mở rộng kia. Các mở rộng $a b c d$ và $c d a b$ khác nhau ở bốn cặp $\{a, c\}$, $\{a, d\}$, $\{b, c\}$ và $\{b, d\}$. Vậy theo @prop:lnx-swaps, bốn phép đổi chỗ đưa mở rộng này thành mở rộng kia, và hình vẽ cho thấy hai đường đi như vậy.
:::

::: figure fig:lnx-swaps {fig=d13-lnx-swaps width=0.85}
Sáu mở rộng tuyến tính của $2 + 2$, với $a < b$ và $c < d$. Một đoạn thẳng nối hai mở rộng khi một phép đổi chỗ hai phần tử kề nhau không so sánh được đưa mở rộng này thành mở rộng kia, và nhãn của đoạn thẳng ghi cặp được đổi chỗ. Mỗi đường đi từ $a b c d$ đến $c d a b$ có ít nhất bốn đoạn thẳng.
:::

Hình vẽ cho thấy một đồ thị của các phép đổi chỗ. Theo @prop:lnx-swaps, đồ thị này liên thông, và khoảng cách giữa hai mở rộng trong đồ thị là số cặp mà hai mở rộng đặt khác nhau. Một chương trình có thể liệt kê mọi mở rộng tuyến tính nhờ điều này: nó bắt đầu từ một mở rộng và đi qua đồ thị.

::: check chk:lnx-extensions

1. Cho $a < b < c$ và $a < d$, và không có quan hệ nào khác. Liệt kê các mở rộng tuyến tính.
2. Cho $P$ là một phản xích có ba phần tử $x, y, z$. Viết ra quan hệ $\le_Q$ trong chứng minh của @prop:lnx-szpilrajn cho cặp $x, y$.
3. Trong một phản xích có ba phần tử, cần bao nhiêu phép đổi chỗ để đưa $x y z$ thành $z y x$? Nêu các phép đổi chỗ đó.
:::
