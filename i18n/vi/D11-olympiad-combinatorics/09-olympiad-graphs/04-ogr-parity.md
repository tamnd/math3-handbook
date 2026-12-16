---
title: "Hành trình và tính chẵn lẻ"
source: content/D11-olympiad-combinatorics/09-olympiad-graphs/04-ogr-parity.md
source_hash: "c3f210da"
translator: agent
reviewed_by: ""
---

Bổ đề bắt tay là một khẳng định về tính chẵn lẻ, và tính chẵn lẻ xuất hiện trong nhiều bài toán đồ thị. Định lý Euler từ D1 là ví dụ đầu tiên: một đồ thị liên thông có một hành trình khép kín dùng mỗi cạnh đúng một lần khi và chỉ khi mọi bậc đều chẵn (@thm:euler-trail). Chứng minh đi dọc theo các cạnh chưa dùng cho đến khi bị kẹt, và các bậc chẵn cho biết nó có thể bị kẹt ở đâu. Mục này dùng cùng hành trình đó để gán nhãn các cạnh, và sau đó chia một đồ thị thành hai phần có bậc chẵn.

## Gán nhãn dọc theo một hành trình

::: proposition prop:ogr-imo1991 (IMO 1991, Bài 4)
Cho $G$ là một đồ thị liên thông có $k$ cạnh. Khi đó các cạnh có thể được gán nhãn $1, 2, \dots, k$ sao cho tại mỗi đỉnh nằm trên hai cạnh trở lên, [[greatest-common-divisor|ước chung lớn nhất]] của các nhãn tại đỉnh đó bằng 1.
:::

Hai số nguyên liên tiếp $j$ và $j + 1$ có ước chung lớn nhất bằng 1, vì một ước chung chia hết hiệu của chúng, là 1. Vậy chỉ cần cho mỗi đỉnh bậc ít nhất 2 hai nhãn liên tiếp, hoặc nhãn 1. Một hành trình làm được điều này: một đỉnh ở giữa một hành trình nhận nhãn của cạnh đi vào nó và nhãn của cạnh đi ra khỏi nó.

::: proof
Chọn một đỉnh $v_0$ và đi từ nó dọc theo các cạnh chưa được gán nhãn. Gán nhãn các cạnh $1, 2, 3, \dots$ theo thứ tự của hành trình, và dừng khi đỉnh hiện tại không còn cạnh nào chưa có nhãn. Nếu vẫn còn cạnh chưa có nhãn, thì có một đỉnh đã nằm trên một cạnh có nhãn và có một cạnh chưa có nhãn, vì $G$ liên thông. Bắt đầu một hành trình mới ở đó, và tiếp tục các nhãn từ chỗ hành trình trước dừng lại. Lặp lại cho đến khi mọi cạnh đều có nhãn.

Mỗi hành trình sau hành trình đầu tiên bắt đầu tại một đỉnh đã nằm trên một cạnh có nhãn. Vậy lần đầu tiên một đỉnh $u \ne v_0$ nhận một nhãn, một cạnh có nhãn $j$ nào đó đi vào $u$ ở giữa một hành trình. Tại thời điểm đó, đúng một cạnh tại $u$ có nhãn. Nếu $\deg(u) \ge 2$, hành trình không bị kẹt tại $u$, và nó rời $u$ dọc theo một cạnh có nhãn $j + 1$. Vậy $u$ có các nhãn $j$ và $j + 1$, và ước chung lớn nhất của chúng bằng 1. Đỉnh $v_0$ có nhãn 1.
:::

@fig:ogr-labels chạy chứng minh trên một đồ thị có mười cạnh.

::: figure fig:ogr-labels {fig=d11-ogr-labels}
Một đồ thị có 7 đỉnh và 10 cạnh, được gán nhãn bằng các hành trình trong chứng minh. Hành trình đầu tiên bắt đầu tại $v_0$, dùng các nhãn từ 1 đến 5 (tô màu), và dừng tại một đỉnh mà mọi cạnh đều có nhãn. Hành trình thứ hai lại bắt đầu tại $v_0$ và dùng các nhãn từ 6 đến 9, và hành trình thứ ba dùng nhãn 10. Mỗi đỉnh khác $v_0$ có hai nhãn liên tiếp.
:::

## Hai phần có bậc chẵn

Định lý tiếp theo có trước bài thi Olympic, và chứng minh của nó là một phép quy nạp cẩn thận. Với một tập đỉnh $A$, đồ thị con cảm sinh bởi $A$ có các đỉnh của $A$ và các cạnh của $G$ có cả hai đầu trong $A$ (một [[induced-subgraph|đồ thị con cảm sinh]]). Viết $N(v)$ cho tập các láng giềng của $v$.

::: theorem thm:ogr-gallai-even (Gallai)
Các đỉnh của mọi đồ thị có thể được chia thành hai tập $A$ và $B$ sao cho trong đồ thị con cảm sinh bởi $A$, và trong đồ thị con cảm sinh bởi $B$, mọi bậc đều chẵn.
:::

Một trong hai tập có thể rỗng. Nếu mọi bậc của $G$ đều chẵn, thì $A = V$ và $B = \varnothing$ thỏa mãn. Phép quy nạp bỏ một đỉnh bậc lẻ, và thay đổi đồ thị gần đỉnh đó để tính chẵn lẻ được đảm bảo.

::: proof
Ta quy nạp theo số đỉnh $n$. Với $n = 0$ không có gì để chứng minh. Cho $n \ge 1$. Nếu mọi bậc đều chẵn, lấy $A = V$ và $B = \varnothing$. Nếu không, cho $v$ là một đỉnh bậc lẻ.

Dựng một đồ thị $G'$ trên $n - 1$ đỉnh còn lại. Hai đỉnh cùng thuộc $N(v)$ được nối trong $G'$ khi và chỉ khi chúng không được nối trong $G$. Mọi cặp khác được nối trong $G'$ khi và chỉ khi chúng được nối trong $G$. Theo giả thiết quy nạp, các đỉnh của $G'$ chia thành $A'$ và $B'$ với mọi bậc đều chẵn trong các đồ thị con của $G'$ mà chúng cảm sinh.

Đặt $a = \lvert N(v) \cap A' \rvert$ và $b = \lvert N(v) \cap B' \rvert$. Khi đó $a + b = \deg(v)$ lẻ, nên đúng một trong hai số $a$ và $b$ chẵn. Giả sử $a$ chẵn; trường hợp kia tương tự khi đổi tên. Đặt $A = A' \cup \{v\}$ và $B = B'$. Ta kiểm tra từng đỉnh trong $G$.

Đỉnh $v$ có $a$ láng giềng trong $A$, một số chẵn. Một đỉnh $u \notin N(v)$ có các cạnh đến các đỉnh khác trong tập của nó trong $G$ giống như trong $G'$, và nó không được nối với $v$. Vậy bậc của nó vẫn chẵn.

Bây giờ cho $u \in N(v) \cap A'$. Trong $A'$, đỉnh $u$ có $a - 1$ đỉnh khác thuộc $N(v)$. Giả sử $u$ được nối với $x$ đỉnh trong số đó trong $G$, vậy với $a - 1 - x$ đỉnh trong số đó trong $G'$. Mọi cạnh khác của $u$ bên trong $A'$ đều giống nhau trong cả hai đồ thị. Trong $G$, đỉnh $u$ còn có cạnh đến $v \in A$. Vậy bậc của $u$ bên trong $A$ trong $G$ bằng bậc của nó bên trong $A'$ trong $G'$, thay đổi một lượng
$$ x - (a - 1 - x) + 1 = 2x - a + 2 , $$
là số chẵn vì $a$ chẵn. Cuối cùng, cho $u \in N(v) \cap B'$. Cùng phép đếm đó, với $b - 1$ thay cho $a - 1$ và không có cạnh đến $v$ trong $B$, cho lượng thay đổi $x - (b - 1 - x) = 2x - b + 1$. Số này chẵn vì $b$ lẻ. Vậy mọi bậc bên trong $A$ và bên trong $B$ đều chẵn.
:::

@fig:ogr-even-split cho thấy một cách chia như vậy. Chứng minh cho một cách tính nó, bằng cách lần lượt bỏ từng đỉnh bậc lẻ.

::: figure fig:ogr-even-split {fig=d11-ogr-even-split}
Một đồ thị có 8 đỉnh với các bậc $4, 3, 3, 5, 3, 2, 3, 5$, được chia bằng phép quy nạp của @thm:ogr-gallai-even. Bốn đỉnh bên trái cảm sinh một chu trình, và bốn đỉnh bên phải cũng vậy, nên mọi bậc bên trong một tập đều bằng 2. Các cạnh xám nét đứt đi giữa hai tập, và chúng không được tính.
:::

T. Gallai chứng minh định lý này trong những năm 1960, và nó là một bài tập trong cuốn sách của Lovász [@lovasz1993]. Một mẹo ngắn biến định lý thành một cách chia trong đó mọi bậc bên trong $A$ đều chẵn và mọi bậc bên trong $B$ đều lẻ (@exr:ogr-gallai-odd).

::: check chk:ogr-parity
1. Gán nhãn các cạnh của đường đi có 3 cạnh bằng phương pháp của @prop:ogr-imo1991, với hành trình đầu tiên bắt đầu tại một đầu mút. Rồi gán nhãn lại, với hành trình đầu tiên bắt đầu tại một đỉnh bậc 2. Kiểm tra điều kiện cả hai lần.
2. Chia các đỉnh của tam giác $K_3$ như trong @thm:ogr-gallai-even. Làm tương tự cho đường đi có 3 đỉnh.
3. Trong chứng minh của @thm:ogr-gallai-even, đỉnh $v$ có bậc 3, và $a = 1$, $b = 2$. Đỉnh $v$ vào tập nào?
4. Vì sao trong bước của chứng minh không thể chọn $v$ có bậc chẵn?
:::
