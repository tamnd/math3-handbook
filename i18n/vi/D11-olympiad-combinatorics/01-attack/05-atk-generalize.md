---
title: "Tổng quát hóa để dễ hơn"
source: content/D11-olympiad-combinatorics/01-attack/05-atk-generalize.md
source_hash: "7030dcbf"
translator: agent
reviewed_by: ""
---

Nghe có vẻ sai, nhưng một câu hỏi tổng quát hơn thường dễ trả lời hơn một câu hỏi riêng. Pólya gọi điều này là nghịch lý của nhà phát minh [@polya2014]. Một mệnh đề tổng quát cho chứng minh nhiều thứ hơn để làm việc. Trong một phép quy nạp, một mệnh đề mạnh hơn là một giả thiết mạnh hơn cho bước tiếp theo. Một quy tắc tổng quát có thể được chứng minh từng bước một, trong khi trường hợp riêng không cho chỗ nào để nắm lấy.

## Một mệnh đề mạnh hơn cho quy nạp

::: example ex:atk-inverse-squares-weak (Một cận không chịu khuất phục trước quy nạp)
Chứng minh rằng với mỗi $n \ge 1$,
$$ 1 + \frac{1}{4} + \frac{1}{9} + \dots + \frac{1}{n^2} < 2 . $$
:::

Viết $s(n)$ cho tổng. Hãy thử quy nạp. Bước cơ sở đúng: $s(1) = 1 < 2$. Với bước quy nạp, giả sử $s(n) < 2$. Khi đó $s(n + 1) = s(n) + \frac{1}{(n+1)^2} < 2 + \frac{1}{(n+1)^2}$, và điều này không chứng tỏ $s(n + 1) < 2$. Giả thiết $s(n) < 2$ không để lại chỗ trống nào: nó cho phép $s(n)$ thấp hơn 2 một chút, và khi đó bất kỳ số hạng dương nào cũng đẩy tổng vượt qua.

Vậy ta cần một giả thiết để lại chỗ cho số hạng tiếp theo, và chỗ trống phải co lại khi $n$ tăng. Một mệnh đề dạng $s(n) \le 2 - g(n)$, với $g(n) > 0$, sẽ được việc, nếu bước quy nạp thành công. Thử $g(n) = 1/n$. Tại $n = 1$ nó cho cận $2 - 1 = 1 = s(1)$, nên bước cơ sở đúng với dấu bằng, và $g(n)$ tiến tới 0 khi $n$ tăng.

::: proposition prop:atk-inverse-squares (Một cận mạnh hơn)
Với mỗi $n \ge 1$,
$$ 1 + \frac{1}{4} + \dots + \frac{1}{n^2} \le 2 - \frac{1}{n} . $$
Đặc biệt, tổng nhỏ hơn 2.
:::

::: proof
Với $n = 1$, cả hai vế bằng 1. Giả sử cận đúng với $n$. Khi đó
$$ s(n + 1) \le 2 - \frac{1}{n} + \frac{1}{(n+1)^2} , $$
và ta muốn biểu thức này không vượt quá $2 - \frac{1}{n+1}$. Điều đó tương đương với
$$ \frac{1}{(n+1)^2} \le \frac{1}{n} - \frac{1}{n+1} = \frac{1}{n(n+1)} , $$
đúng vì $n(n+1) \le (n+1)^2$. Vậy cận đúng với $n + 1$.
:::

::: lean prop:atk-inverse-squares
:::

Mệnh đề mạnh hơn dễ chứng minh hơn, vì giả thiết mạnh hơn. @fig:atk-strengthen so sánh các tổng với cận $2 - 1/n$. Tìm ra cách làm mạnh đúng đắn cần vài lần thử. Hãy viết ra bước bạn cần, xem nó đòi hỏi gì ở giả thiết, và chọn giả thiết cho phù hợp; ở đây bước quy nạp cần $\frac{1}{(n+1)^2} \le g(n) - g(n+1)$, và $g(n) = 1/n$ là lựa chọn đơn giản nhất.

::: figure fig:atk-strengthen {fig=d11-atk-strengthen}
Các tổng $s(n) = 1 + \frac14 + \dots + \frac{1}{n^2}$, chấm đặc, và cận $2 - \frac{1}{n}$, chấm rỗng. Cận bắt đầu bằng tổng và luôn nằm trên nó, với một khoảng cách tăng dần. Đường nét đứt là độ cao 2, mà mệnh đề yếu dùng.
:::

::: pitfall pit:atk-too-strong
Một cách làm mạnh có thể đi quá xa. Cận $s(n) \le 2 - \frac{2}{n}$ đã sai ngay với $n = 1$, và $s(n) \le \frac{3}{2} - \frac{1}{2n}$ đúng với $n = 1$ và $n = 2$ nhưng sai với $n = 3$, khi $s(3) \approx 1.361 > 1.333$. Trước khi thử chứng minh một mệnh đề mạnh hơn, hãy kiểm tra nó trên các trường hợp nhỏ, như trong Mục 2.
:::

## Hình tròn, bằng một quy tắc tổng quát

Ta quay lại hình tròn của hình mở đầu. Đếm các miền cho $n$ điểm là khó nếu ta chỉ nhìn vào các điểm trên một đường tròn. Vậy ta đặt một câu hỏi tổng quát hơn: các dây cung bất kỳ tạo ra bao nhiêu miền, dù chúng nằm ở đâu? Một dây cung ở đây là một đoạn thẳng có hai đầu mút nằm trên đường tròn. Lấy một tập hữu hạn bất kỳ các dây cung sao cho không điểm nào bên trong hình tròn nằm trên ba dây cung trong số đó. Hóa ra đáp số chỉ cần hai số: có bao nhiêu dây cung và chúng cắt nhau bao nhiêu lần.

::: lemma lem:atk-chords (Các miền từ các dây cung)
Vẽ $m$ dây cung của một đường tròn, sao cho không điểm nào bên trong hình tròn nằm trên ba dây cung trở lên, và cho $c$ là số điểm bên trong hình tròn nơi hai dây cung cắt nhau. Khi đó các dây cung cắt hình tròn thành đúng $1 + m + c$ miền.
:::

Kiểm tra quy tắc trên các trường hợp nhỏ: một dây cung cho $1 + 1 + 0 = 2$ miền, hai dây cung cắt nhau cho $1 + 2 + 1 = 4$, và hai dây cung không cắt nhau cho $1 + 2 + 0 = 3$. Quy tắc cho phép các dây cung bất kỳ, nên ta có thể chứng minh nó bằng cách thêm từng dây cung một. Trường hợp riêng của $n$ điểm không có bước như vậy.

::: proof
Trước hết ta mô tả các miền. Đường thẳng chứa một dây cung chỉ gặp hình tròn tại chính dây cung đó, vì các đầu mút của dây cung nằm trên đường tròn. Vậy dây cung chia phần còn lại của hình tròn thành hai phía mở của đường thẳng chứa nó. Một điểm của hình tròn không nằm trên dây cung nào thì, với mỗi dây cung, nằm ở một phía của đường thẳng chứa dây cung đó. Hai điểm như vậy nằm trong cùng một miền khi và chỉ khi chúng nằm cùng phía với mọi dây cung. Nếu chúng nằm cùng phía với mỗi đường thẳng, đoạn thẳng nối chúng không cắt dây cung nào. Nếu chúng nằm khác phía với một đường thẳng nào đó, mọi đường nối chúng trong hình tròn đều cắt dây cung đó. Vậy mỗi miền là phần của hình tròn mở nằm ở những phía cho trước của mọi đường thẳng, và là giao của một hình tròn với các nửa mặt phẳng, nó là một tập lồi.

Bây giờ vẽ từng dây cung một. Trước dây cung đầu tiên có một miền, là hình tròn. Giả sử một số dây cung đã được vẽ, và dây cung mới cắt $j$ dây cung trong số đó bên trong hình tròn. $j$ giao điểm là khác nhau, vì không điểm nào nằm trên ba dây cung, nên chúng cắt dây cung mới thành $j + 1$ mảnh. Mỗi mảnh không gặp dây cung cũ nào, nên nó nằm trong một miền cũ, và nó chạy ngang qua miền đó từ bên này sang bên kia. Vì miền là lồi, đường thẳng chứa dây cung mới cắt nó thành hai phần lồi. Hai mảnh không thể nằm trong cùng một miền: miền là lồi, nên nó sẽ chứa phần của dây cung mới nằm giữa hai mảnh, nhưng phần đó chứa một giao điểm, nằm trên một dây cung cũ. Vậy dây cung mới chia đúng $j + 1$ miền cũ, mỗi miền thành hai, và thêm $j + 1$ miền. @fig:atk-chord-add cho thấy một bước với $j = 3$.

Mỗi giao điểm nằm trên đúng hai dây cung, nên nó được đếm một lần, tại dây cung vẽ sau trong hai dây cung của nó. Cộng lại theo các dây cung, số miền ở cuối là
$$ 1 + \sum_{\text{dây cung}} (j + 1) = 1 + m + c . $$
:::

::: figure fig:atk-chord-add {fig=d11-atk-chord-add}
Một dây cung mới, tô màu nhấn, cắt ba trong bốn dây cung cũ. Ba giao điểm cắt nó thành bốn mảnh, đánh số dọc theo dây cung. Mỗi mảnh cắt ngang một miền cũ và chia nó làm hai, nên số miền đi từ $1 + 4 + 4 = 9$ lên $1 + 5 + 7 = 13$.
:::

Bây giờ trường hợp riêng là một phép đếm giao điểm.

::: proposition prop:atk-circle-regions (Các điểm trên một đường tròn)
Đặt $n$ điểm trên một đường tròn và vẽ mọi dây cung giữa chúng, sao cho không có ba dây cung nào đi qua một điểm bên trong hình tròn. Khi đó các dây cung cắt hình tròn thành
$$ R(n) = 1 + \binom{n}{2} + \binom{n}{4} $$
miền.
:::

::: proof
Có $m = \binom{n}{2}$ dây cung, mỗi dây ứng với một cặp điểm. Hai dây cung có chung một đầu mút chỉ gặp nhau trên đường tròn. Lấy hai dây cung có bốn đầu mút khác nhau $A, B, C, D$, theo thứ tự này quanh đường tròn. Chúng cắt nhau bên trong hình tròn khi và chỉ khi chúng là các đường chéo $AC$ và $BD$ của tứ giác lồi $ABCD$. Hai cách ghép cặp bốn điểm còn lại cho các cạnh $AB, CD$ hoặc $AD, BC$, không cắt nhau. Vậy mỗi tập 4 điểm cho đúng một giao điểm, và theo điều kiện về các dây cung, các tập khác nhau cho các giao điểm khác nhau. Do đó $c = \binom{n}{4}$, và @lem:atk-chords cho công thức.
:::

Công thức cho $1, 2, 4, 8, 16, 31, 57, 99, 163, 256$ với $n = 1, \dots, 10$. Các bài tập cho thấy vì sao năm giá trị đầu tiên là lũy thừa của 2, và mở rộng @lem:atk-chords cho lục giác của @fig:atk-circle-six, nơi ba dây cung gặp nhau tại tâm.

Chương trình `CircleRegions` trong `examples/D11/smallcases` đếm các miền theo cách thứ ba: nó tìm các giao điểm, dựng đồ thị phẳng của hình vẽ và dùng công thức Euler, @thm:euler-formula của D1 Chương 13. Trên các điểm ngẫu nhiên, nó khớp với @prop:atk-circle-regions, và trên các đỉnh của một lục giác đều nó cho 30.

Trong cả hai phần của mục này, mệnh đề tổng quát không phải là mục đích tự thân. Nó là một công cụ, và trường hợp riêng rơi ra từ nó.

::: check chk:atk-generalize
1. Chứng minh bằng quy nạp rằng $s(n) \le \frac{7}{4} - \frac{1}{n}$ với $n \ge 2$, và suy ra $s(n) < \frac{7}{4}$ với mọi $n \ge 1$.
2. Hai dây cung cắt nhau, và một dây cung thứ ba cắt cả hai tại hai điểm khác nhau. Có bao nhiêu miền? Kiểm tra bằng @lem:atk-chords.
3. Tính $R(7)$ và $R(8)$ từ @prop:atk-circle-regions.
:::
