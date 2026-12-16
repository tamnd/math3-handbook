---
title: Đường thẳng và miền
source: content/D11-olympiad-combinatorics/10-combinatorial-geometry/02-cgeo-lines.md
source_hash: "a008389d"
translator: agent
reviewed_by: ""
---

Các đường thẳng trên mặt phẳng ở vị trí tổng quát khi không có hai đường nào song song và không có ba đường nào đi qua một điểm. D1 đã đếm các miền tạo bởi các đường thẳng như vậy: $n$ đường thẳng ở vị trí tổng quát cắt mặt phẳng thành $1 + \frac{n(n+1)}{2}$ miền (@prop:lines-regions). Một số miền bị chặn và các miền còn lại kéo dài ra vô cực. Mỗi miền là tập các điểm nằm ở các phía cố định của mọi đường thẳng, nên nó là giao của các nửa mặt phẳng mở, và nó lồi.

## Các miền bị chặn

::: proposition prop:cgeo-bounded (Các miền bị chặn)
Cho $n \ge 2$. Khi đó $n$ đường thẳng ở vị trí tổng quát cắt mặt phẳng thành đúng $2n$ miền không bị chặn và $\binom{n-1}{2}$ miền bị chặn.
:::

::: proof
Vẽ một đường tròn đủ lớn để cả $\binom{n}{2}$ giao điểm của các đường thẳng nằm bên trong nó, như trong @fig:cgeo-regions. Mỗi đường thẳng cắt đường tròn tại hai điểm, và $2n$ điểm này khác nhau, vì hai đường thẳng chỉ cắt nhau bên trong đường tròn. Chúng cắt đường tròn thành $2n$ cung.

Hai đường thẳng cắt nhau bên trong đường tròn, nên hai đầu của một đường thẳng tách hai đầu của đường kia trên đường tròn. Do đó đường tròn gặp các đầu theo thứ tự $e_1, e_2, \dots, e_n, e_1', e_2', \dots, e_n'$, trong đó $e_i$ và $e_i'$ là hai đầu của cùng một đường thẳng.

Bên ngoài đường tròn, các đường thẳng trở thành $2n$ tia không gặp nhau. Chúng cắt phần bên ngoài thành $2n$ mảnh, mỗi mảnh nằm ngoài một cung, và mỗi mảnh nằm trong một miền. Một miền bị chặn là một đa giác lồi có các đỉnh là giao điểm, nên nó nằm bên trong đường tròn và không chứa mảnh nào. Một miền không bị chặn không nằm gọn trong đường tròn, nên nó chứa ít nhất một mảnh.

Hai mảnh khác nhau $A$ và $B$ nằm trong hai miền khác nhau. Các đầu của các đường thẳng chia thành những đầu nằm trên cung từ $A$ đến $B$ và những đầu nằm trên cung từ $B$ đến $A$, và cả hai tập đều khác rỗng. Giả sử mọi đường thẳng đều có cả hai đầu trên một trong hai cung. Khi đó một đường thẳng có cả hai đầu trên cung thứ nhất và một đường thẳng có cả hai đầu trên cung thứ hai sẽ không cắt nhau bên trong đường tròn. Vậy có một đường thẳng có một đầu trên mỗi cung. Đường thẳng này tách $A$ khỏi $B$.

Vậy có đúng $2n$ miền không bị chặn, mỗi miền ứng với một mảnh, và số miền bị chặn là
$$1 + \frac{n(n+1)}{2} - 2n = \frac{n^2 - 3n + 2}{2} = \binom{n-1}{2}.$$
:::

::: figure fig:cgeo-regions {fig=d11-cgeo-regions}
Bốn đường thẳng ở vị trí tổng quát. Chúng tạo ra 11 miền, và ba miền bị chặn được tô đậm. Một đường tròn lớn bao quanh sáu giao điểm cắt các đường thẳng tại 8 điểm, và mỗi miền trong 8 miền không bị chặn chứa một cung của đường tròn nằm giữa hai điểm như vậy.
:::

## Điểm đỏ và điểm xanh

Bài toán tiếp theo yêu cầu các đường thẳng tách hai màu. Một tập đường thẳng là tốt đối với một tập điểm được tô màu khi không có đường thẳng nào đi qua một điểm và không có miền nào của các đường thẳng chứa điểm của cả hai màu.

::: example ex:cgeo-imo2013 (IMO 2013, Bài 2)
Một cấu hình gồm 4027 điểm trên mặt phẳng được gọi là cấu hình Colombia nếu nó gồm 2013 điểm đỏ và 2014 điểm xanh, và không có ba điểm nào của cấu hình thẳng hàng. Bằng cách vẽ một số đường thẳng, mặt phẳng được chia thành nhiều miền. Một cách sắp xếp các đường thẳng là tốt đối với một cấu hình Colombia nếu hai điều kiện sau được thỏa mãn: không có đường thẳng nào đi qua điểm nào của cấu hình, và không có miền nào chứa điểm của cả hai màu. Tìm giá trị nhỏ nhất của $k$ sao cho với mọi cấu hình Colombia gồm 4027 điểm, có một cách sắp xếp tốt gồm $k$ đường thẳng.

Đây là Bài 2 của kỳ thi Olympic tổ chức tại Santa Marta, Colombia [@imo2013]. Câu trả lời là $k = 2013$. Ta chứng minh khẳng định cho $n$ điểm đỏ và $n + 1$ điểm xanh; bài toán là trường hợp $n = 2013$.
:::

Cận trên dùng một bổ đề nhỏ: hai đường thẳng có thể cắt riêng ra hai điểm cùng một màu.

::: lemma lem:cgeo-strip (Một dải cho hai điểm)
Cho $A$ và $B$ là hai điểm của một tập hữu hạn ở vị trí tổng quát. Có hai đường thẳng song song với $AB$, mỗi đường ở một phía của nó, sao cho $A$ và $B$ nằm giữa chúng và mọi điểm khác của tập nằm ngoài dải giữa chúng.
:::

::: proof
Không có điểm nào khác nằm trên đường thẳng $AB$, nên mọi điểm khác có khoảng cách dương đến đường thẳng này. Cho $\varepsilon$ nhỏ hơn mọi khoảng cách đó, và lấy hai đường thẳng song song với $AB$ cách nó một khoảng $\varepsilon$.
:::

::: proposition prop:cgeo-colombian (Tách hai màu)
Cho $n \ge 1$. Với mọi tập gồm $n$ điểm đỏ và $n + 1$ điểm xanh ở vị trí tổng quát, có một tập tốt gồm $n$ đường thẳng. Với một số tập như vậy, không có tập tốt nào gồm $n - 1$ đường thẳng.
:::

::: proof
Trước hết ta tìm $n$ đường thẳng. Chỉ cần bảo đảm rằng mọi điểm đỏ được tách khỏi mọi điểm xanh bởi ít nhất một đường thẳng. Nếu hai điểm đỏ $A$ và $B$ nhận hai đường thẳng của @lem:cgeo-strip, thì $A$ và $B$ nằm trong dải và mọi điểm xanh nằm ngoài dải. Vậy một trong hai đường thẳng tách mỗi điểm $A$ và $B$ khỏi mỗi điểm xanh. Điều tương tự đúng khi đổi vai trò hai màu.

Nếu $n$ chẵn, chia các điểm đỏ thành $\frac{n}{2}$ cặp và cho mỗi cặp một dải. Cách này dùng $n$ đường thẳng. Nếu $n$ lẻ, xét các đỉnh của bao lồi. Có ít nhất ba đỉnh, vì $2n + 1 \ge 3$ điểm không nằm trên một đường thẳng.

- Có một đỉnh $C$ màu đỏ. Có một đường thẳng qua $C$ mà mọi điểm khác nằm về một phía; dời nó một chút về phía các điểm đó. Lúc này nó tách $C$ khỏi mọi điểm khác. Chia $n - 1$ điểm đỏ còn lại thành các cặp và cho mỗi cặp một dải. Cách này dùng $1 + (n - 1) = n$ đường thẳng.
- Mọi đỉnh đều màu xanh. Lấy hai đỉnh kề nhau $B_1$ và $B_2$ của bao lồi. Mọi điểm khác nằm về một phía của đường thẳng $B_1 B_2$; dời nó một chút về phía các điểm đó, sao cho nó tách $B_1$ và $B_2$ khỏi phần còn lại. Chia $n - 1$ điểm xanh còn lại thành các cặp và cho mỗi cặp một dải. Một lần nữa cách này dùng $n$ đường thẳng.

Trong mỗi trường hợp, mọi điểm đỏ được tách khỏi mọi điểm xanh, nên $n$ đường thẳng là tốt.

Bây giờ đặt $2n + 1$ điểm trên một đường tròn, với các màu xen kẽ trừ tại một chỗ, nơi hai điểm xanh đứng cạnh nhau. @fig:cgeo-colombian cho thấy trường hợp $n = 3$. Đi vòng quanh đường tròn, màu thay đổi $2n$ lần. Cho $x$ và $y$ là hai điểm cạnh nhau trên đường tròn có màu khác nhau. Một đường thẳng nào đó của tập tốt tách chúng, nên nó cắt đoạn thẳng $xy$. Đoạn thẳng và cung từ $x$ đến $y$ bao một miền không chứa điểm nào khác; đường thẳng đi vào miền này qua đoạn thẳng và phải đi ra qua cung. Vậy mỗi cung trong $2n$ cung giữa hai điểm cạnh nhau khác màu đều gặp một đường thẳng. Một đường thẳng cắt đường tròn nhiều nhất hai lần, nên cần ít nhất $n$ đường thẳng.
:::

::: figure fig:cgeo-colombian {fig=d11-cgeo-colombian}
Điểm đỏ là các chấm đặc và điểm xanh là các chấm rỗng. Trái: ba điểm đỏ và bốn điểm xanh trên một đường tròn. Màu thay đổi sáu lần quanh đường tròn, và mỗi đường thẳng gặp nhiều nhất hai trong sáu cung, nên cần ba đường thẳng; ba đường thẳng, mỗi đường cắt riêng ra một điểm đỏ, là đủ. Phải: dải của @lem:cgeo-strip cho hai điểm đỏ $A$ và $B$.
:::

Hai nửa của chứng minh có hình dạng khác nhau. Cận dưới là một phép đếm: cấu hình trên đường tròn có $2n$ chỗ cần một đường thẳng, và mỗi đường thẳng phục vụ nhiều nhất hai chỗ. Cận trên là một phép xây dựng, và với $n$ lẻ, bao lồi cung cấp một điểm hoặc một cặp điểm mà một đường thẳng có thể cắt riêng ra.

::: check chk:cgeo-lines
1. 5 đường thẳng ở vị trí tổng quát cắt mặt phẳng thành bao nhiêu miền? Bao nhiêu miền trong số đó bị chặn?
2. Ba đường thẳng đi qua một điểm, và không có hai đường nào song song. Có bao nhiêu miền, và bao nhiêu miền bị chặn?
3. Hai điểm đỏ và ba điểm xanh nằm trên một đường tròn, và các màu xen kẽ trừ tại một chỗ. Một tập tốt cần bao nhiêu đường thẳng?
4. Trong chứng minh của @lem:cgeo-strip, điều gì sai nếu $\varepsilon$ lớn hơn khoảng cách từ một điểm khác nào đó đến đường thẳng $AB$?
:::
