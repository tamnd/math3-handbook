---
title: Cây và rừng
source: content/D1-discrete-mathematics/11-trees/01-trees-forests.md
source_hash: "16b8f6f5"
translator: agent
reviewed_by: ""
---

Cây là một đồ thị gắn liền với nhau và không có gì thừa so với điều cần để gắn liền. Mục này đưa ra định nghĩa, đếm số cạnh của cây và rừng, và chứng minh rằng sáu cách mô tả một cây là như nhau.

## Định nghĩa

::: definition def:tree (Cây)
Một **cây** là một đồ thị liên thông không có chu trình.
:::

::: lean def:tree
:::

::: definition def:forest (Rừng)
Một **rừng** là một đồ thị không có chu trình. Một đồ thị không có chu trình còn được gọi là [phi chu trình]{.idx}.
:::

::: lean def:forest
:::

Mỗi thành phần liên thông của một rừng là một đồ thị liên thông không có chu trình, nên nó là một cây, và một rừng là hợp của các cây không có đỉnh chung. Đường đi $P_n$ và hình sao $K_{1,n-1}$ là cây. Chu trình $C_n$ không phải là cây, và $K_n$ với $n \ge 3$ cũng vậy. Đồ thị có một đỉnh là một cây, còn đồ thị không có đỉnh nào thì không, vì nó không có thành phần liên thông nào và ta không gọi nó là liên thông.

## Đếm số cạnh

Theo @prop:conn-edges-components, một đồ thị có $n$ đỉnh, $m$ cạnh và $c$ thành phần liên thông thỏa mãn $c \ge n - m$, nên $m \ge n - c$. Rừng chính là các đồ thị đạt đúng cận này.

::: proposition prop:tree-forest-edges (Số cạnh của một rừng)
Cho $G$ là một đồ thị có $n$ đỉnh, $m$ cạnh và $c$ thành phần liên thông. Khi đó $m = n - c$ nếu $G$ là một rừng, và $m > n - c$ nếu $G$ có một chu trình.
:::

::: proof
Ta dùng hai sự kiện từ Chương 10. Một cạnh không nằm trên chu trình nào khi và chỉ khi nó là một cầu (@prop:conn-bridge-cycle). Chứng minh của @prop:conn-edges-components cho thấy một cạnh mới làm số thành phần liên thông giảm nhiều nhất 1, nên việc bỏ một cầu làm số đó tăng đúng 1.

Cho $G$ là một rừng. Ta quy nạp theo $m$. Với $m = 0$, mỗi đỉnh là một thành phần liên thông, và $c = n$. Với $m \ge 1$, lấy một cạnh $e$. Cạnh này không nằm trên chu trình nào, nên nó là một cầu, và $G - e$ là một rừng có $m - 1$ cạnh và $c + 1$ thành phần liên thông. Theo giả thiết quy nạp $m - 1 = n - (c + 1)$, nên $m = n - c$.

Cho $G$ có một chu trình, và cho $e$ là một cạnh của chu trình đó. Khi đó $e$ không phải là cầu, nên $G - e$ có $n$ đỉnh, $m - 1$ cạnh và $c$ thành phần liên thông. Theo @prop:conn-edges-components, $c \ge n - (m - 1)$, nên $m \ge n - c + 1$.
:::

::: lean prop:tree-forest-edges
:::

Một cây là một rừng liên thông, nên một cây có $n$ đỉnh có đúng $n - 1$ cạnh. Một rừng gồm 3 cây trên 20 đỉnh có 17 cạnh, dù các cây có hình dạng thế nào.

## Sáu cách mô tả một cây

::: theorem thm:tree-characterizations (Các cách mô tả một cây)
Cho $G$ là một đồ thị có $n \ge 1$ đỉnh và $m$ cạnh. Các mệnh đề sau là tương đương.

1. $G$ liên thông và không có chu trình.
2. Với mỗi hai đỉnh $u$ và $v$, $G$ có đúng một đường đi từ $u$ tới $v$.
3. $G$ liên thông, và $m = n - 1$.
4. $G$ không có chu trình, và $m = n - 1$.
5. $G$ liên thông, và mỗi cạnh của $G$ là một cầu.
6. $G$ không có chu trình, và với mỗi hai đỉnh $u$ và $v$ không kề nhau, $G + uv$ có một chu trình.
:::

::: proof
1, 3 và 4 là tương đương. Nếu 1 đúng thì $G$ là một rừng với $c = 1$, nên $m = n - 1$ theo @prop:tree-forest-edges, và 3 và 4 đúng. Nếu 3 đúng thì $c = 1$ và $m = n - c$, nên $G$ không có chu trình theo @prop:tree-forest-edges. Nếu 4 đúng thì $G$ là một rừng, nên $m = n - c$, và $m = n - 1$ cho $c = 1$.

1 và 5 là tương đương, vì một cạnh là cầu khi và chỉ khi nó không nằm trên chu trình nào (@prop:conn-bridge-cycle).

2 suy ra 5. Theo 2, đồ thị liên thông. Cho $uv$ là một cạnh. Đường đi $(u, v)$ là đường đi duy nhất từ $u$ tới $v$, nên $G - uv$ không có đường đi nào từ $u$ tới $v$, và $uv$ là một cầu.

5 suy ra 2. Theo 5, đồ thị liên thông, nên có một đường đi từ $u$ tới $v$. Giả sử $P$ và $Q$ là hai đường đi khác nhau từ $u$ tới $v$. Ta đi theo cả hai từ $u$. Tại mỗi đỉnh của $Q$ chỉ có một cạnh của $Q$ đi tiếp, nên nếu mọi cạnh của $P$ đều là cạnh của $Q$ thì $P$ sẽ đi theo $Q$ từng bước một, và $P = Q$. Vậy $P$ có một cạnh $xy$ không nằm trên $Q$, với $x$ đứng trước $y$ trên $P$. Trong $G - xy$ có một hành trình từ $x$ tới $y$: đi theo $P$ ngược từ $x$ về $u$, theo $Q$ tới $v$, và theo $P$ ngược từ $v$ về $y$. Vậy $xy$ không phải là cầu, trái với 5.

1 và 6 là tương đương. Cho 1 đúng, và cho $u$, $v$ là hai đỉnh không kề nhau. Một đường đi từ $u$ tới $v$ cùng với cạnh mới $vu$ tạo thành một chu trình của $G + uv$. Ngược lại, cho 6 đúng, và giả sử $u$ và $v$ nằm trong hai thành phần liên thông khác nhau. Một chu trình của $G + uv$ phải dùng cạnh mới, vì $G$ không có chu trình, và phần còn lại của chu trình là một đường đi từ $u$ tới $v$ trong $G$. Điều này mâu thuẫn với cách chọn $u$ và $v$. Vậy $G$ liên thông, và 1 đúng.
:::

::: lean thm:tree-characterizations
:::

Mệnh đề 5 nói rằng một cây là một đồ thị liên thông tối tiểu: không bỏ được cạnh nào. Mệnh đề 6 nói rằng một cây là một đồ thị không có chu trình tối đại: không thêm được cạnh nào. Mệnh đề 3 là mệnh đề nên dùng khi bạn đếm, và mệnh đề 2 là mệnh đề nên dùng khi bạn đi trong một cây.

::: example ex:tree-check (Kiểm tra một cây)
Một đồ thị có các đỉnh $1, \dots, 7$ và các cạnh $12$, $23$, $24$, $45$, $56$, $57$. Nó có $6 = 7 - 1$ cạnh, và một lần tìm kiếm từ 1 đi tới mọi đỉnh, nên nó là một cây theo mệnh đề 3. Thêm cạnh $36$. Theo mệnh đề 6, bây giờ có một chu trình: đường đi $(3, 2, 4, 5, 6)$ của cây khép lại bằng cạnh $63$.
:::

::: pitfall pit:tree-edge-count (Hai điều kiện, không phải một)
Một đồ thị có $n$ đỉnh và $n - 1$ cạnh chưa chắc là một cây. Hợp rời của một tam giác và một đỉnh đơn lẻ có 4 đỉnh và 3 cạnh, và nó không liên thông mà cũng không phải không có chu trình. Mệnh đề 3 và mệnh đề 4 đều cần điều kiện thứ hai của mình.
:::

::: check chk:tree-forests
1. Một rừng có 50 đỉnh và 42 cạnh. Rừng đó có bao nhiêu cây?
2. Đồ thị có các đỉnh $1, \dots, 6$ và các cạnh $12$, $13$, $23$, $45$, $56$ có phải là một cây không? Những mệnh đề nào của @thm:tree-characterizations không đúng?
3. Chứng minh rằng một cây có ít nhất một cạnh là đồ thị hai phía.
:::
