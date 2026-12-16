---
title: "Các mẫu đơn điệu"
source: content/D11-olympiad-combinatorics/05-pigeonhole-arguments/06-php-patterns.md
source_hash: "7a482bcf"
translator: agent
reviewed_by: ""
---

Định lý Erdős-Szekeres ở D1 Chương 4 nói rằng mọi dãy gồm $rs + 1$ số thực khác nhau đều có một dãy con tăng độ dài $r + 1$ hoặc một dãy con giảm độ dài $s + 1$ (@thm:erdos-szekeres). Chứng minh của nó là một bước chuồng bồ câu. Gán cho mỗi số hạng độ dài của dãy con tăng dài nhất kết thúc tại nó. Nếu không nhãn nào vượt quá $r$, thì $rs + 1$ số hạng chia nhau $r$ nhãn, và có một nhãn được $s + 1$ số hạng dùng chung. Hai số hạng có cùng nhãn không thể tăng từ trái sang phải, vì khi đó số hạng sau sẽ có nhãn lớn hơn. Vậy $s + 1$ số hạng đó giảm.

Định lý tìm ra trật tự trong mọi dãy đủ dài. Mục này dùng nó, rồi chứng minh một phiên bản cho các điểm trong mặt phẳng, nơi trật tự nằm ở các hệ số góc.

## Dùng các dãy

::: example ex:php-points-chain (Một chuỗi điểm)
Cho $n^2 + 1$ điểm trong mặt phẳng có các hoành độ $x$ khác nhau và các tung độ $y$ khác nhau. Khi đó có $n + 1$ điểm trong số đó tạo thành một chuỗi đi lên từ trái sang phải, hoặc một chuỗi đi xuống. Sắp các điểm theo $x$, và đọc các tung độ $y$ của chúng theo thứ tự đó. Đây là một dãy gồm $n^2 + 1$ số khác nhau, và @thm:erdos-szekeres với $r = s = n$ cho một dãy con tăng hoặc giảm độ dài $n + 1$.
:::

Bước đi từ các dãy sang các điểm là sắp theo một tọa độ và đọc tọa độ kia. Với nhiều tọa độ hơn, áp dụng định lý lần nữa cho chuỗi mà nó cho. @exr:php-chain-space làm điều này cho các điểm trong không gian.

## Chén và nắp

Một tập điểm ở vị trí tổng quát khi không có ba điểm nào của nó nằm trên một đường thẳng và không có hai điểm nào có cùng hoành độ $x$. Với các điểm như vậy, sắp theo $x$, một chuỗi đi lên là một chuỗi trong đó mọi hệ số góc giữa hai điểm kề nhau đều dương. Sau đây là một mẫu tinh hơn. Một chén $k$ điểm là một danh sách $k$ điểm $p_1, \dots, p_k$, sắp theo $x$, trong đó các hệ số góc của các đoạn $p_1 p_2, p_2 p_3, \dots, p_{k-1} p_k$ tăng. Danh sách cong lên, như đồ thị của $x^2$. Một nắp $k$ điểm là một danh sách trong đó các hệ số góc giảm, nên nó cong xuống. Hai điểm vừa tạo thành một chén 2 điểm vừa tạo thành một nắp 2 điểm.

::: theorem thm:php-cups-caps (Chén và nắp)
Cho $k, l \ge 2$, và đặt $f(k, l) = \binom{k + l - 4}{k - 2} + 1$. Khi đó mọi tập gồm $f(k, l)$ điểm ở vị trí tổng quát đều chứa một chén $k$ điểm hoặc một nắp $l$ điểm [@erdos1935].
:::

Với $k = 2$ hoặc $l = 2$, số $f(k, l)$ bằng 2, và hai điểm tạo thành một chén 2 điểm và một nắp 2 điểm. Với $k$ và $l$ lớn hơn, quy tắc Pascal cho $f(k - 1, l) + f(k, l - 1) - 1 = f(k, l)$, vì
$$ \binom{k + l - 5}{k - 3} + \binom{k + l - 5}{k - 2} = \binom{k + l - 4}{k - 2} . $$

::: proof
Ta quy nạp theo $k + l$, và các trường hợp $k = 2$ hoặc $l = 2$ đều đúng. Cho $k, l \ge 3$, và cho $S$ là một tập gồm $f(k, l)$ điểm ở vị trí tổng quát không có chén $k$ điểm và không có nắp $l$ điểm. Gọi $T$ là tập các điểm của $S$ là điểm cuối của một chén $(k - 1)$ điểm nào đó.

Tập $S \setminus T$ không có chén $(k - 1)$ điểm, vì điểm cuối của một chén như vậy sẽ nằm trong $T$. Nó cũng không có nắp $l$ điểm. Vậy $\lvert S \setminus T \rvert < f(k - 1, l)$ theo giả thiết quy nạp, tức là $\lvert S \setminus T \rvert \le f(k - 1, l) - 1$. Khi đó
$$ \lvert T \rvert \ge f(k, l) - f(k - 1, l) + 1 = f(k, l - 1) . $$
Theo giả thiết quy nạp, $T$ chứa một chén $k$ điểm hoặc một nắp $(l - 1)$ điểm. Chén $k$ điểm bị loại trừ, nên $T$ chứa một nắp $(l - 1)$ điểm $q_1, q_2, \dots, q_{l-1}$, sắp theo $x$.

Điểm $q_1$ thuộc $T$, nên nó là điểm cuối của một chén $(k - 1)$ điểm $p_1, \dots, p_{k-2}, q_1$. So sánh hệ số góc $a$ của $p_{k-2} q_1$ với hệ số góc $b$ của $q_1 q_2$. Chúng khác nhau, vì không có ba điểm nào nằm trên một đường thẳng. Nếu $a < b$, thì $p_1, \dots, p_{k-2}, q_1, q_2$ là một chén $k$ điểm. Nếu $a > b$, thì $p_{k-2}, q_1, q_2, \dots, q_{l-1}$ là một nắp $l$ điểm. Cả hai đều bị loại trừ, và mâu thuẫn này chứng minh định lý.
:::

Nguyên lý chuồng bồ câu là bước chia $S$ thành $T$ và $S \setminus T$: một phần phải lớn. Chứng minh nối một chén kết thúc tại $q_1$ với một nắp bắt đầu tại $q_1$, và một trong hai phải dài thêm một điểm.

Số này là chính xác: với mọi $k$ và $l$ đều có các tập gồm $f(k, l) - 1$ điểm ở vị trí tổng quát không có chén $k$ điểm và không có nắp $l$ điểm. Với $k = l = 4$, số này là $\binom42 + 1 = 7$, và @fig:php-patterns cho thấy sáu điểm không có chén 4 điểm và không có nắp 4 điểm.

## Đa giác lồi

Một chén, nối theo thứ tự và khép lại bằng đoạn từ điểm cuối về điểm đầu, là một đa giác lồi, vì mọi chỗ rẽ của nó đều theo cùng một chiều. Một nắp cũng vậy. Với $k = l = n$, @thm:php-cups-caps cho hệ quả tiếp theo. Với các điểm không có ba điểm nào thẳng hàng, xoay mặt phẳng một chút để không có hai điểm nào có cùng hoành độ $x$.

::: corollary cor:php-convex-polygon (Đa giác lồi)
Trong $\binom{2n - 4}{n - 2} + 1$ điểm bất kỳ của mặt phẳng, không có ba điểm nào thẳng hàng, có $n$ điểm là các đỉnh của một đa giác lồi.
:::

Với $n = 4$, hệ quả đòi hỏi 7 điểm, nhưng 5 điểm là đủ. Đây là câu hỏi của Esther Klein đã khởi đầu chủ đề này.

::: proposition prop:php-klein (Năm điểm)
Trong năm điểm bất kỳ của mặt phẳng, không có ba điểm nào thẳng hàng, có bốn điểm là các đỉnh của một tứ giác lồi.
:::

::: proof
Đa giác lồi nhỏ nhất chứa năm điểm có một số điểm trong số đó làm đỉnh. Nếu nó có bốn hoặc năm đỉnh, bốn trong các đỉnh đó tạo thành một tứ giác lồi. Nếu không, nó là một tam giác $ABC$, và hai điểm còn lại $P$ và $Q$ nằm bên trong nó. Đường thẳng $PQ$ không đi qua đỉnh nào, nên nó để hai đỉnh ở một phía, chẳng hạn $A$ và $B$, và đỉnh thứ ba ở phía kia. Ta chỉ ra rằng không điểm nào trong $A$, $B$, $P$, $Q$ nằm trong tam giác của ba điểm còn lại. Tam giác $ABQ$ chỉ gặp đường thẳng $PQ$ tại $Q$, nên nó không chứa $P$, và tương tự $ABP$ không chứa $Q$. Tam giác $BPQ$ nằm trong $ABC$, và một đỉnh của $ABC$ không nằm giữa hai điểm khác của $ABC$. Vậy $BPQ$ chứa $A$ chỉ khi $A$ là một trong $B$, $P$, $Q$, mà điều đó không đúng. Tương tự $APQ$ không chứa $B$. Vậy bốn điểm là các đỉnh của một tứ giác lồi.
:::

::: figure fig:php-patterns {fig=d11-php-patterns}
Trái: năm điểm, ba điểm trên tam giác bao quanh chúng và hai điểm bên trong. Đường thẳng qua hai điểm bên trong để hai đỉnh ở một phía, và bốn điểm này tạo thành tứ giác lồi được tô bóng. Phải: sáu điểm không có chén 4 điểm và không có nắp 4 điểm. Đường liền nét là một chén 3 điểm và đường nét đứt là một nắp 3 điểm.
:::

Câu hỏi của Klein hỏi số điểm nhỏ nhất buộc phải có một $n$-giác lồi. Câu trả lời là 5 với $n = 4$, theo @prop:php-klein, và 9 với $n = 5$. Hệ quả cho cận trên $\binom{2n-4}{n-2} + 1$, cao hơn rất nhiều so với giá trị thật, và câu trả lời chính xác chưa được biết với $n$ lớn.

::: check chk:php-patterns
1. Tìm dãy con tăng dài nhất và dãy con giảm dài nhất của $3, 1, 4, 5, 9, 2, 6, 8, 7$, và so sánh độ dài của chúng với @thm:erdos-szekeres.
2. Chứng tỏ rằng các điểm $(0, 0)$, $(1, 1)$, $(2, 4)$, $(3, 9)$ tạo thành một chén 4 điểm. Những danh sách điểm nào tạo thành một nắp $n$ điểm với mọi $n$?
3. Trong chứng minh của @thm:php-cups-caps, vì sao $T$ khác rỗng?
:::
