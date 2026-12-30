---
title: "Bộ hiện thực"
source: content/D13-posets-lattices-matroids/03-order-dimension/02-odm-realizers.md
source_hash: "f29407af"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa số chiều và chứng minh rằng số chiều cũng là số nhỏ nhất các xích mà tích của chúng chứa một bản sao của tập sắp thứ tự. Một mở rộng tuyến tính $L$ của $P$ là một danh sách các phần tử (@def:lnx-extension). Ta viết $x <_L y$ khi $x$ đứng trước $y$ trong $L$.

::: definition def:odm-dimension (Bộ hiện thực và số chiều) {lean="none: Mathlib has LinearExtension but no order dimension; planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. Một họ $L_1, \dots, L_t$ gồm các mở rộng tuyến tính của $P$ là một **bộ hiện thực** (realizer) của $P$ khi họ đó có tính chất sau. Với mọi $x, y \in P$, ta có $x \le y$ trong $P$ khi và chỉ khi $x = y$ hoặc $x <_{L_i} y$ với mọi $i$. Nếu $P$ khác rỗng, thì **số chiều của tập sắp thứ tự** $P$, ký hiệu là $\dim P$, là số $t \ge 1$ nhỏ nhất sao cho $P$ có một bộ hiện thực gồm $t$ mở rộng tuyến tính. Tập sắp thứ tự rỗng có số chiều $0$.
:::

Nói cách khác, một bộ hiện thực là một họ các mở rộng tuyến tính có giao bằng thứ tự của $P$. Theo @cor:lnx-intersection, họ gồm mọi mở rộng tuyến tính là một bộ hiện thực, nên số chiều tồn tại và $\dim P \le e(P)$. Cùng một mở rộng có thể xuất hiện hai lần trong một bộ hiện thực. Vậy nếu $P$ có một bộ hiện thực gồm $t$ mở rộng, thì $P$ có bộ hiện thực với mọi số mở rộng lớn hơn, và $\dim P \le t$.

Nếu $x < y$, thì mỗi mở rộng tuyến tính đều đặt $x$ trước $y$. Vậy một họ các mở rộng tuyến tính là một bộ hiện thực khi và chỉ khi họ đó làm được điều sau: với mỗi cặp có thứ tự $(x, y)$ mà $x \parallel y$, có một $L_i$ nào đó đặt $y$ trước $x$. Ta dùng dạng này trong mọi chứng minh dưới đây.

Sau đây là các trường hợp đầu tiên. Cho $P$ là một tập sắp thứ tự khác rỗng.

- Ta có $\dim P = 1$ khi và chỉ khi $P$ là một xích. Thật vậy, một bộ hiện thực gồm một mở rộng $L$ cho $x \le y$ khi và chỉ khi $x = y$ hoặc $x <_L y$, nên hai phần tử bất kỳ đều so sánh được. Một xích là mở rộng tuyến tính duy nhất của chính nó.
- Một phản xích $x_1, \dots, x_n$ với $n \ge 2$ có số chiều $2$. Danh sách $x_1, \dots, x_n$ và danh sách đảo ngược của nó đặt mỗi cặp theo cả hai thứ tự, và phản xích không phải là xích.
- Cho $Q$ là một tập con khác rỗng của $P$, với thứ tự của $P$. Khi đó $\dim Q \le \dim P$. Hãy xóa các phần tử nằm ngoài $Q$ khỏi mỗi danh sách của một bộ hiện thực của $P$. Các kết quả là những mở rộng tuyến tính của $Q$, và chúng vẫn đặt mỗi cặp không so sánh được của $Q$ theo cả hai thứ tự.

::: example ex:odm-two-plus-one (Một bộ hiện thực của $2 + 1$)
Cho $P = 2 + 1$, trong đó $a < b$ và phần tử thứ ba $c$ không so sánh được với cả $a$ lẫn $b$. Lấy hai mở rộng tuyến tính
$$ L_1 = a \, b \, c, \qquad L_2 = c \, a \, b . $$
Các cặp có thứ tự không so sánh được là $(a, c)$, $(c, a)$, $(b, c)$ và $(c, b)$. Mở rộng $L_2$ đặt $c$ trước $a$ và trước $b$, còn $L_1$ đặt $a$ và $b$ trước $c$. Vậy $L_1, L_2$ là một bộ hiện thực. Vì $P$ không phải là xích, $\dim (2 + 1) = 2$. @fig:odm-realizer cho thấy hai danh sách đó.
:::

::: figure fig:odm-realizer {fig=d13-odm-realizer width=0.6}
Bên trái: tập sắp thứ tự $2 + 1$. Ở giữa và bên phải: các mở rộng tuyến tính $L_1 = a \, b \, c$ và $L_2 = c \, a \, b$, mỗi mở rộng đọc từ dưới lên trên. Cặp $a, c$ đứng theo một thứ tự trong $L_1$ và theo thứ tự kia trong $L_2$, và cặp $b, c$ cũng vậy. Cặp $a, b$ có $a$ đứng trước trong cả hai mở rộng.
:::

Dạng thứ hai của số chiều dùng tích. *Tích* của các tập sắp thứ tự $P_1, \dots, P_d$ là tập $P_1 \times \dots \times P_d$ gồm các bộ $(u_1, \dots, u_d)$, trong đó $(u_1, \dots, u_d) \le (v_1, \dots, v_d)$ khi $u_i \le v_i$ với mọi $i$. Một ánh xạ $f \colon P \to Q$ giữa hai tập sắp thứ tự là một *phép nhúng thứ tự* khi $x \le y$ đúng khi và chỉ khi $f(x) \le f(y)$. Một phép nhúng thứ tự là một đơn ánh: $f(x) = f(y)$ cho $x \le y$ và $y \le x$.

::: proposition prop:odm-embedding (Số chiều qua tích các xích) {lean="none: Mathlib has OrderEmbedding and Pi.partialOrder; planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn khác rỗng và $d \ge 1$. Khi đó $\dim P \le d$ khi và chỉ khi có các xích $C_1, \dots, C_d$ và một phép nhúng thứ tự $f \colon P \to C_1 \times \dots \times C_d$. Vậy $\dim P$ là số $d \ge 1$ nhỏ nhất sao cho có một phép nhúng như vậy.
:::

::: proof
Cho $L_1, \dots, L_d$ là một bộ hiện thực của $P$, có lặp lại nếu $\dim P < d$. Gọi $f_i(x)$ là vị trí của $x$ trong $L_i$, một số trong xích $1 < 2 < \dots < n$, và đặt $f(x) = (f_1(x), \dots, f_d(x))$. Nếu $x \le y$, thì $f_i(x) \le f_i(y)$ với mọi $i$. Nếu $f(x) \le f(y)$ và $x \ne y$, thì vị trí của $x$ và vị trí của $y$ khác nhau trong mỗi danh sách, nên $x <_{L_i} y$ với mọi $i$, và $x < y$ vì các danh sách lập thành một bộ hiện thực. Vậy $f$ là một phép nhúng thứ tự vào một tích của $d$ xích.

Ngược lại, cho $f = (f_1, \dots, f_d)$ là một phép nhúng thứ tự vào $C_1 \times \dots \times C_d$. Cố định một mở rộng tuyến tính $M$ của $P$. Với mỗi $i$, cho $L_i$ liệt kê các phần tử của $P$ sao cho $x$ đứng trước $y$ khi $f_i(x) < f_i(y)$, hoặc khi $f_i(x) = f_i(y)$ và $x <_M y$. Cách này sắp xếp $P$ theo $f_i$ và dùng $M$ để phân xử khi hai giá trị bằng nhau, nên $L_i$ là một danh sách gồm mọi phần tử. Nó là một mở rộng tuyến tính: nếu $x < y$, thì $f_i(x) \le f_i(y)$, và trong trường hợp bằng nhau thì $x <_M y$. Bây giờ cho $x \ne y$ sao cho $x <_{L_i} y$ với mọi $i$. Khi đó $f_i(x) \le f_i(y)$ với mọi $i$, nên $f(x) \le f(y)$, và $x < y$ vì $f$ là một phép nhúng thứ tự. Vậy $L_1, \dots, L_d$ là một bộ hiện thực, và $\dim P \le d$.
:::

Nửa sau của chứng minh này biến một phép nhúng thành một bộ hiện thực.

::: example ex:odm-twelve (Các ước của $12$ trong mặt phẳng)
Mỗi ước của $12$ có dạng $2^a 3^b$ với $0 \le a \le 2$ và $0 \le b \le 1$, và $2^a 3^b$ là ước của $2^{a'} 3^{b'}$ khi và chỉ khi $a \le a'$ và $b \le b'$. Vậy ánh xạ $2^a 3^b \mapsto (a, b)$ là một phép nhúng thứ tự vào tích của các xích $0 < 1 < 2$ và $0 < 1$. Theo @prop:odm-embedding, số chiều nhiều nhất là $2$, và số chiều bằng $2$ vì $2 \parallel 3$. Lấy $M = 1 \, 2 \, 3 \, 4 \, 6 \, 12$ để phân xử khi hai giá trị bằng nhau. Sắp xếp theo $a$, rồi theo $b$, cho bộ hiện thực
$$ L_1 = 1 \, 3 \, 2 \, 6 \, 4 \, 12, \qquad L_2 = 1 \, 2 \, 4 \, 3 \, 6 \, 12 . $$
:::

::: check chk:odm-realizers

1. Cho $P$ có ba phần tử $a$, $b$ và $c$, và chỉ có các quan hệ $a < c$ và $b < c$. Tìm $\dim P$ và một bộ hiện thực.
2. Tìm một phép nhúng thứ tự của tập các ước của $18$ vào một tích của hai xích, và một bộ hiện thực gồm hai mở rộng.
3. Vì sao một bộ hiện thực của một tập sắp thứ tự có $n \ge 2$ phần tử không bao giờ chỉ gồm một mở rộng lặp lại, trừ khi tập sắp thứ tự là một xích?
:::
