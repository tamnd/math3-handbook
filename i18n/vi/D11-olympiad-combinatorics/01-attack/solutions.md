---
title: "Lời giải"
source: content/D11-olympiad-combinatorics/01-attack/solutions.md
source_hash: "23cdc088"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:atk-read
1. Có mười người. Một người không bắt tay chính mình hay người bạn đời của mình, nên còn lại nhiều nhất $10 - 2 = 8$ cái bắt tay. Để bắt tay 9 người, một người sẽ phải bắt tay người bạn đời của mình.
2. Bà Smith đã bắt tay 3 người, theo @prop:atk-handshake với $n = 3$. Các câu trả lời là $0, 1, \dots, 6$. Như trong chứng minh, người 6 và người 0 là vợ chồng; sau khi họ ra về, người 5 và người 1 trở thành người 4 và người 0 của bữa tiệc nhỏ hơn, nên họ cũng là vợ chồng. Vậy bạn đời của người 6 là người 0, và bạn đời của người 5 là người 1.
3. Không. Với một cặp được mời, Ann và Bob, và không có quy tắc nào về vợ chồng, mỗi người có thể bắt tay tới 3 người. Nếu Ann bắt tay Bob và ông Smith, các câu trả lời của bà Smith, Ann và Bob là $0, 2, 1$. Nếu thay vào đó mọi người bắt tay mọi người, trừ việc Ann và Bob không bắt tay nhau, và ông Smith không bắt tay Bob, các câu trả lời là $3, 2, 1$. Bà Smith nói 0 trong bữa tiệc thứ nhất và 3 trong bữa tiệc thứ hai, nên câu hỏi không có một đáp số duy nhất. Quy tắc về vợ chồng được dùng trong chứng minh, tại bước “người 8 và người 0 là vợ chồng”.
:::

::: answer chk:atk-small-cases
1. $16 = 2^4 + 0$ cho $J(16) = 1$; $17 = 2^4 + 1$ cho $J(17) = 3$; $31 = 2^4 + 15$ cho $J(31) = 31$; $32 = 2^5 + 0$ cho $J(32) = 1$. Trong trò chơi với 16 hay 32 người, mỗi vòng quanh vòng tròn loại một nửa số người và lượt quay về người 1, người không bao giờ bị loại.
2. Bốn điểm cho 4 cạnh và 2 đường chéo cắt nhau một lần: $1 + 6 + 1 = 8$ miền. Năm điểm ở vị trí tổng quát cho $1 + 10 + 5 = 16$, theo quy tắc được dẫn trong mục.
3. Số ước của $n!$ là $1, 2, 4, 8, 16$ với $n = 1, \dots, 5$, gợi ý 32 với $n = 6$. Nhưng $720 = 2^4 \cdot 3^2 \cdot 5$ có $(4 + 1)(2 + 1)(1 + 1) = 30$ ước. Lại một quy luật dừng ở mục thứ sáu.
:::

::: answer chk:atk-guess-to-proof
1. $J(20) = 2J(10) - 1 = 9$ và $J(21) = 2J(10) + 1 = 11$. Công thức khớp: $20 = 16 + 4$ và $21 = 16 + 5$.
2. Quả cân 1 có thể được chèn vào 3 vị trí. Đầu tiên, nơi nó phải đặt bên trái: “1 trái, 4 trái, 2 phải”. Sau quả 4: “4 trái, 1 trái, 2 phải” và “4 trái, 1 phải, 2 phải”. Ở cuối: “4 trái, 2 phải, 1 trái” và “4 trái, 2 phải, 1 phải”. Trong mỗi cách, đĩa trái giữ quả 4 từ lúc nó được đặt, và đĩa phải không bao giờ giữ quá $2 + 1 = 3$. Trước khi quả 4 được đặt, chỉ có quả cân 1 trên đĩa trái. Vậy cả năm cách đều hợp lệ.
3. Ba. Quả cân 1 đặt bên trái. Nếu quả 2 tới tiếp theo, nó là quả nặng nhất trên cân, nên nó đặt bên trái, và rồi quả 4 cũng đặt bên trái: 1 cách. Nếu quả 4 tới tiếp theo, nó đặt bên trái, và quả 2 có thể đặt trên đĩa nào cũng được: 2 cách.
:::

::: answer chk:atk-change
1. Bạn muốn nói các tổng $1, 12, 23, \dots, 89, 100$, là các tổng có số dư 1 khi chia cho 11. Chừng nào đối thủ còn nói các tổng này, bạn không thể nói một tổng như vậy. Giả sử đối thủ nói một tổng $t$ không có dạng này. Tổng tiếp theo có dạng này lớn hơn $t$ nhiều nhất 10, nên bạn có thể nói nó. Từ đó trở đi bạn chơi theo chiến lược của người đi trước và thắng.
2. Có $2^5 = 32$ xâu và $F_7 = 13$ xâu không có hai số 1 liền nhau, nên $32 - 13 = 19$ xâu chứa khối 11. 13 xâu đó là 00000; năm xâu có một số 1; sáu xâu có hai số 1 tách rời: 10100, 10010, 10001, 01010, 01001, 00101; và 10101.
3. Theo @prop:atk-consecutive-product với $k = 4$, tích chia hết cho $4! = 24$. Với $5 \cdot 6 \cdot 7 \cdot 8 = 1680$, chứng minh viết nó thành $24 \binom{8}{4} = 24 \cdot 70$.
:::

::: answer chk:atk-generalize
1. Cho $t(n) = \frac{7}{4} - \frac{1}{n}$. Với $n = 2$, $s(2) = \frac{5}{4} = t(2)$. Nếu $s(n) \le t(n)$, thì $s(n + 1) \le \frac{7}{4} - \frac{1}{n} + \frac{1}{(n+1)^2}$, và giá trị này không quá $t(n + 1)$ vì $\frac{1}{(n+1)^2} < \frac{1}{n(n+1)} = \frac{1}{n} - \frac{1}{n+1}$. Vậy $s(n) \le \frac{7}{4} - \frac{1}{n} < \frac{7}{4}$ với $n \ge 2$, và $s(1) = 1 < \frac{7}{4}$.
2. Bảy. Có $m = 3$ dây cung và $c = 3$ giao điểm, nên @lem:atk-chords cho $1 + 3 + 3 = 7$.
3. $R(7) = 1 + 21 + 35 = 57$ và $R(8) = 1 + 28 + 70 = 99$.
:::

::: answer chk:atk-write
1. $A = \{1, 4, 5, 8, 9, 12\}$ và $B = \{2, 3, 6, 7, 10, 11\}$. Cả hai tổng đều là 39, một nửa của $78 = 1 + \dots + 12$.
2. Khẳng định “vế trái tăng nhanh hơn” là toàn bộ cái khó, và nó không có chứng minh. Nó phải được làm cho chính xác, chẳng hạn thành một bước quy nạp: nếu bất đẳng thức đúng với $n$, nó đúng với $n + 1$. Ba giá trị đã kiểm tra không thêm được gì vào đó.
3. “Bà Smith đã bắt tay 4 người. Một bữa tiệc với các điều kiện này tồn tại: nó được vẽ trong @fig:atk-handshake. Trong mọi bữa tiệc như vậy bà Smith đã bắt tay 4 người: theo @prop:atk-handshake với $n = 4$, có chứng minh là ...” tiếp theo là phép quy nạp. Đáp số đến trước, rồi sự tồn tại, rồi chứng minh rằng không có số nào khác là có thể.
:::

## Bài tập

::: solution exr:atk-josephus-values
Viết $n = 2^m + l$. Với $n = 17, \dots, 24$ ta có $m = 4$ và $l = 1, \dots, 8$, nên $J(n) = 3, 5, 7, 9, 11, 13, 15, 17$. Với $100 = 64 + 36$, $J(100) = 73$. Với $1000 = 512 + 488$, $J(1000) = 977$. Với 18 người, vòng đầu tiên loại $2, 4, \dots, 18$ và quay về người 1, người được bỏ qua. Sau đó $3, 7, 11, 15, 1, 9, 17, 13$ rời đi theo thứ tự này, và 5 ở lại: $J(18) = 5$. Với 19 người, vòng đầu tiên loại $2, 4, \dots, 18$, rồi 19 được bỏ qua và 1 rời đi. Sau đó $5, 9, 13, 17, 3, 11, 19, 15$ rời đi theo thứ tự này, và 7 ở lại: $J(19) = 7$.
:::

::: solution exr:atk-handshake-small
Bà Smith đã bắt tay $n = 3$ người. Một bữa tiệc phù hợp: các cặp vợ chồng là $6$ và $0$, $5$ và $1$, $4$ và $2$, và bà Smith, được đánh dấu 3, với ông Smith. Hai người bắt tay nhau khi họ không phải vợ chồng và tổng các số đánh dấu của họ ít nhất là 7, với ông Smith được tính là 3. Khi đó người 6 bắt tay với $5, 4, 3, 2, 1$ và ông Smith, người 5 với $6, 4, 3, 2$ và ông Smith, và người 4 với $6, 5, 3$ và ông Smith. Bà Smith bắt tay với $6, 5, 4$, người 2 với $6$ và $5$, người 1 với $6$, và người 0 không bắt tay ai. Các số đếm là $6, 5, 4, 3, 2, 1, 0$ như đã đánh dấu, và ông Smith đã bắt tay 3 người: người 6, người 5 và người 4.
:::

::: solution exr:atk-complement-digits
1. Có $10^4$ mã, và $9^4 = 6561$ mã trong đó không có chữ số 7. Vậy $10000 - 6561 = 3439$ mã chứa chữ số 7.
2. Số mã có bốn chữ số khác nhau là $10 \cdot 9 \cdot 8 \cdot 7 = 5040$, nên $10000 - 5040 = 4960$ mã có hai chữ số bằng nhau.
3. Các mã không có 3: $9^4$; không có 7: $9^4$; không có cả hai: $8^4$. Số mã thiếu 3 hoặc thiếu 7 là $2 \cdot 6561 - 4096 = 9026$, vì các mã không có cả hai bị đếm hai lần. Vậy $10000 - 9026 = 974$ mã chứa cả hai.
:::

::: solution exr:atk-bachet-small
Người nói 30 thắng. Từ 26, mọi nước đi dẫn tới 27, 28 hoặc 29, và từ mỗi tổng này người chơi tiếp theo có thể nói 30. Lùi lại mỗi lần 4, người thắng nói $30, 26, 22, \dots, 6, 2$: các tổng có số dư 2 khi chia cho 4. Người đi trước thắng: nói 2, và đáp lại mỗi nước cộng $a$ bằng cách cộng $4 - a$.
:::

::: solution exr:atk-josephus-binary
1. Nếu $n = 2^m + l$ với $0 \le l < 2^m$, các chữ số nhị phân của $n$ là một số 1 theo sau bởi $m$ chữ số của $l$, được thêm các số 0 ở đầu. Chuyển số 1 xuống cuối cho các chữ số của $l$ theo sau bởi một số 1, tức là $2l + 1 = J(n)$.
2. $J(n) = 2l + 1 \le 2^m + l = n$ vì $l + 1 \le 2^m$, với dấu bằng đúng khi $l = 2^m - 1$, tức là $n = 2^{m+1} - 1$.
3. $100 = (1100100)_2$ cho $(1001001)_2 = 73$, rồi $(0010011)_2 = 19$, rồi $(00111)_2 = 7$, và $J(7) = 7$. Mỗi bước giữ nguyên số chữ số 1 và không làm tăng số đó. Nó mất chữ số khi các số 0 lên đầu, và nó dừng khi không còn gì để mất, điều chỉ xảy ra khi mọi chữ số đều là 1. Vậy nó dừng tại $2^k - 1$, trong đó $k$ là số chữ số 1 trong biểu diễn nhị phân của $n$.
:::

::: solution exr:atk-balance-orders
1. Theo @lem:atk-heaviest, cách đặt hợp lệ khi và chỉ khi ở mỗi bước, quả cân nặng nhất trên cân nằm bên trái. Một kỷ lục là quả cân nặng nhất trên cân khi nó được đặt, nên nó phải đặt bên trái. Một quả cân không phải kỷ lục đến sau một quả cân nặng hơn, quả đó nằm bên trái, và đặt nó lên đĩa nào cũng không thay đổi quả cân nặng nhất. Vậy nó có thể đặt lên đĩa nào cũng được. Lựa chọn cho $n - r$ quả cân còn lại là tự do, cho $2^{n - r}$ cách đặt.
2. Thứ tự $1, 2, 4$ có các kỷ lục 1, 2 và 4, và 1 cách đặt. Các thứ tự $1, 4, 2$ (kỷ lục 1 và 4), $2, 1, 4$ và $2, 4, 1$ (kỷ lục 2 và 4) mỗi thứ tự có 2 cách đặt, còn $4, 1, 2$ và $4, 2, 1$ (chỉ kỷ lục 4) mỗi thứ tự có 4 cách. Tổng là $1 + 2 + 2 + 2 + 4 + 4 = 15$.
:::

::: solution exr:atk-consecutive-square
1. $n(n + 3) = n^2 + 3n$ và $(n + 1)(n + 2) = n^2 + 3n + 2$. Với $x = n^2 + 3n + 1$, tích là $(x - 1)(x + 1) = x^2 - 1$, nên tích cộng 1 là $x^2$.
2. Với $n \ge 1$, tích là $x^2 - 1$ với $x = n^2 + 3n + 1 \ge 5$. Nó nằm ngặt giữa $(x - 1)^2 = x^2 - 2x + 1$ và $x^2$, vì $2x - 1 > 1$. Không có số chính phương nào nằm ngặt giữa hai số chính phương liền nhau, nên tích không phải số chính phương.
:::

::: solution exr:atk-bachet-general
Làm ngược như trong @ex:atk-bachet. Người nói $N$ thắng; từ $N - k - 1$, mọi nước đi dẫn tới một tổng từ $N - k$ tới $N - 1$, từ đó người chơi tiếp theo nói $N$. Lùi lại mỗi lần $k + 1$, các tổng cần nói là các tổng đồng dư với $N$ theo môđun $k + 1$. Đáp lại một nước cộng $a$ bằng $k + 1 - a$, cũng là một số từ 1 tới $k$, người chơi đã nói một tổng như vậy có thể nói tổng tiếp theo.

Nếu $k + 1$ không chia hết $N$, cho $r$ là số dư của $N$ khi chia cho $k + 1$, nên $1 \le r \le k$. Người đi trước nói $r$ và giữ các tổng đồng dư với $N$, và thắng. Nếu $k + 1$ chia hết $N$, các tổng được đánh dấu là $0, k + 1, 2(k + 1), \dots, N$. Tổng 0 đã được nói sẵn, nên người đi sau có thể theo cùng chiến lược và thắng. Người đi trước không bao giờ nói được một tổng được đánh dấu, vì chúng cách nhau $k + 1$ và một nước đi cộng nhiều nhất $k$.
:::

::: solution exr:atk-induction-gap
1. Bước $2n^2 > (n + 1)^2$ không có lý do. Nó tương đương với $n^2 > 2n + 1$, tức là $(n - 1)^2 > 2$, đúng với $n \ge 3$ và sai với $n = 1, 2$.
2. $2^3 = 8 < 9 = 3^2$ và $2^4 = 16 = 4^2$, nên khẳng định sai với $n = 3$ và $n = 4$. Bắt đầu tại $n = 1$, nơi $2 > 1$ đúng, cùng văn bản đó sẽ kết luận $2^n > n^2$ với mọi $n \ge 1$, điều này sai. Văn bản không dùng $n \ge 5$ ở bất kỳ đâu trong bước quy nạp, và đó là dấu hiệu của lỗ hổng.
3. **Khẳng định.** $2^n > n^2$ với mọi số nguyên $n \ge 5$. **Chứng minh.** Bằng quy nạp theo $n$. Với $n = 5$, $32 > 25$. Cho $n \ge 5$ và giả sử $2^n > n^2$. Khi đó $2^{n+1} > 2n^2 = n^2 + n^2 \ge n^2 + 5n > n^2 + 2n + 1 = (n + 1)^2$, trong đó $n^2 \ge 5n$ dùng $n \ge 5$, và $5n > 2n + 1$ dùng $n \ge 1$.
:::

::: solution exr:atk-strengthen-product
1. Giả sử $P_n \le \frac{1}{\sqrt{3n}}$. Khi đó $P_{n+1} = P_n \frac{2n + 1}{2n + 2} \le \frac{2n + 1}{(2n + 2)\sqrt{3n}}$, và bước quy nạp cần giá trị này không quá $\frac{1}{\sqrt{3n + 3}}$, tức là $(2n + 1)^2 (3n + 3) \le (2n + 2)^2 \cdot 3n$. Chia cho 3, vế trái là $4n^3 + 8n^2 + 5n + 1$ và vế phải là $4n^3 + 8n^2 + 4n$. Vế trái lớn hơn $n + 1$, nên bước quy nạp thất bại với mọi $n$.
2. Với $n = 1$, $P_1 = \frac12 = \frac{1}{\sqrt4}$. Nếu $P_n \le \frac{1}{\sqrt{3n + 1}}$, thì $P_{n+1} \le \frac{2n + 1}{(2n + 2)\sqrt{3n + 1}}$, và giá trị này không quá $\frac{1}{\sqrt{3n + 4}}$ khi $(2n + 1)^2 (3n + 4) \le (2n + 2)^2 (3n + 1)$. Vế trái là $12n^3 + 28n^2 + 19n + 4$ và vế phải là $12n^3 + 28n^2 + 20n + 4$, nên bất đẳng thức đúng, với khoảng dư $n$. Cuối cùng $\frac{1}{\sqrt{3n + 1}} < \frac{1}{\sqrt{3n}}$. Như trong Mục 5, mệnh đề mạnh hơn cho phép quy nạp một giả thiết mạnh hơn để làm việc.
:::

::: solution exr:atk-greedy-split
Cho $d$ là tổng của $A$ trừ tổng của $B$. Giả sử $d = 0$ trước các số $a + 3, a + 2, a + 1, a$, trong đó $a \ge 1$. Các tổng bằng nhau, nên $a + 3$ vào $A$ và $d = a + 3 > 0$. Rồi $a + 2$ vào $B$ và $d = 1 > 0$. Rồi $a + 1$ vào $B$ và $d = -a < 0$. Rồi $a$ vào $A$ và $d = 0$. Vậy sau mỗi khối bốn số, các tổng lại bằng nhau.

Nếu $n = 4q$, các số từ $n$ xuống 1 tạo thành $q$ khối như vậy, với $a = n - 3, n - 7, \dots, 1$, và các tổng kết thúc bằng nhau. Nếu $n = 4q + 3$, $q$ khối với $a = n - 3, \dots, 4$ đến trước và để lại $d = 0$; rồi 3 vào $A$ ($d = 3$), 2 vào $B$ ($d = 1$) và 1 vào $B$ ($d = 0$). Trong cả hai trường hợp các tổng bằng nhau. Cách chia tham lam chính là cách chia của @prop:atk-equal-split, đọc từ đầu kia.
:::

::: solution exr:atk-balance-code
Thay các quả cân $2^i$ bằng các phần tử của một slice `w`, và giữ phần còn lại: phép đệ quy trên các quả cân chưa dùng, hai đĩa cân, và bước kiểm tra rằng đĩa phải không nặng hơn. Các số đếm là 17 cho $1, 2, 3$; 15 cho $1, 3, 9$; 115 cho $1, 2, 3, 4$; và 105 cho $1, 3, 9, 27$. Các danh sách $1, 3, 9$ và $1, 3, 9, 27$ cho $1 \cdot 3 \cdots (2n - 1)$, giống như các lũy thừa của 2. Trong các danh sách này mỗi quả cân nặng hơn mọi quả cân nhẹ hơn gộp lại, nên quả cân nặng nhất trên cân quyết định, như trong @lem:atk-heaviest. @exr:atk-balance-superincreasing chứng minh rằng điều kiện này là đủ.
:::

::: solution exr:atk-lean
Một định nghĩa bằng phép đệ quy chia đôi cần một chứng minh rằng $n / 2 < n$ với $n \ge 2$, điều mà `omega` cung cấp trong một mệnh đề `decreasing_by`. Phép quy nạp theo `m` khi đó tách theo tính chẵn lẻ của `l`, như trong chứng minh của @prop:atk-josephus, và viết lại `2 ^ (m + 1) + l` thành hai lần `2 ^ m + l / 2`, hoặc giá trị đó cộng 1. Các giá trị của $R(n)$ với $n \le 10$ là một phép tính hữu hạn, nên `decide` kiểm tra chúng. Số đếm của bài toán cái cân được phát biểu là `f n = (2 * n - 1)‼`.
:::

::: solution exr:atk-euler-regions
Với $n = 1$ không có dây cung nào và có 1 miền, nên cho $n \ge 2$. Mỗi giao điểm nằm trên đúng hai dây cung, và mỗi tập 4 điểm trong $n$ điểm cho đúng một giao điểm, giao điểm của hai đường chéo của tứ giác mà chúng tạo thành. Vậy $V = n + \binom{n}{4}$.

Một dây cung có $c$ giao điểm trên nó bị cắt thành $c + 1$ mảnh. Mỗi giao điểm nằm trên hai dây cung, nên số giao điểm trên mọi dây cung cộng lại là $2\binom{n}{4}$, và các dây cung cho $\binom{n}{2} + 2\binom{n}{4}$ cạnh. Đường tròn cho $n$ cung. Để tránh hai cạnh có cùng hai đầu, đặt thêm một đỉnh ở giữa mỗi cung; điều này thêm $n$ vào $V$ và $n$ vào $E$, và không thay đổi $V - E$. Không tính các đỉnh thêm,
$$ V - E = n + \binom{n}{4} - n - \binom{n}{2} - 2\binom{n}{4} = -\binom{n}{2} - \binom{n}{4} . $$
Đồ thị liên thông, vì các cung nối mọi điểm trên đường tròn và mỗi giao điểm nằm trên một dây cung giữa hai điểm trong số đó. Công thức Euler cho $F = 2 - V + E = 2 + \binom{n}{2} + \binom{n}{4}$. Một mặt là phần bên ngoài đường tròn, nên hình tròn có $1 + \binom{n}{2} + \binom{n}{4}$ miền.
:::

::: solution exr:atk-josephus-three
1. Với một người, người đó sống sót. Cho $n \ge 2$. Đếm $1, 2, 3$ quanh vòng tròn, người đầu tiên rời đi là $q = (2 \bmod n) + 1$: người 3 nếu $n \ge 3$, và người 1 nếu $n = 2$. Việc đếm tiếp tục từ người sau $q$. Đặt cho $n - 1$ người còn lại các tên mới $1, \dots, n - 1$ theo thứ tự quanh vòng tròn, bắt đầu từ người sau $q$. Trò chơi tiếp tục đúng như một trò chơi với $n - 1$ người, và tên mới $i$ thuộc về người cũ $((q + i - 1) \bmod n) + 1$. Vì $q - 1 = 2 \bmod n$, đây là $((i + 2) \bmod n) + 1$. Người sống sót của trò chơi nhỏ có tên mới $J_3(n - 1)$, nên $J_3(n) = ((J_3(n - 1) + 2) \bmod n) + 1$.
2. $J_3(n) = 1, 2, 2, 1, 4, 1, 4, 7, 1, 4, 7, 10$ với $n = 1, \dots, 12$. Với 7 người, thứ tự rời đi là $3, 6, 2, 7, 5, 1$, và 4 còn lại.
3. Nếu $J_3(n - 1) \le n - 3$, thì $J_3(n - 1) + 2 < n$, nên số dư là $J_3(n - 1) + 2$ và $J_3(n) = J_3(n - 1) + 3$. Vì $J_3(n - 1) \le n - 1$, các trường hợp còn lại là $J_3(n - 1) = n - 2$, cho $J_3(n) = 1$, và $J_3(n - 1) = n - 1$, cho $J_3(n) = 2$. Vậy các giá trị tăng 3 chừng nào còn có thể và giảm về 1 hoặc 2.
:::

::: hint exr:atk-josephus-three
Sau khi người đầu tiên rời đi, đặt lại tên cho những người còn lại là $1, \dots, n - 1$, bắt đầu từ người sau người vừa rời đi. Tên mới $i$ thuộc về người cũ $i + 3$, đếm quanh vòng tròn.
:::

::: solution exr:atk-three-sets
**Đáp số.** Các số nguyên $n \ge 5$ với $n \equiv 0$ hoặc $2 \pmod 3$.

**Không giá trị nào khác thỏa mãn.** Nếu ba tập có cùng tổng $s$, thì $3s = n(n + 1)/2$, nên 3 chia hết $n(n + 1)$, và $n \equiv 0$ hoặc $2 \pmod 3$. Tập chứa $n$ có tổng ít nhất là $n$, nên $n(n + 1)/6 \ge n$, và $n \ge 5$.

**Các giá trị này thỏa mãn.** Với $n = 5$: $\{5\}, \{1, 4\}, \{2, 3\}$. Với $n = 6$: $\{1, 6\}, \{2, 5\}, \{3, 4\}$. Với $n = 8$: $\{1, 3, 8\}, \{2, 4, 6\}, \{5, 7\}$, mỗi tập có tổng 12. Với $n = 9$: $\{6, 9\}, \{7, 8\}, \{1, 2, 3, 4, 5\}$, mỗi tập có tổng 15. Nếu $\{1, \dots, n\}$ chia được, thì $\{1, \dots, n + 6\}$ cũng vậy: các số mới tạo thành các cặp $(n + 1, n + 6)$, $(n + 2, n + 5)$, $(n + 3, n + 4)$, mỗi cặp có tổng $2n + 7$, và ta thêm một cặp vào mỗi tập. Các số $n \ge 5$ với $n \equiv 0$ hoặc $2 \pmod 3$ có số dư 5, 0, 2 hoặc 3 khi chia cho 6, và số nhỏ nhất của mỗi loại là 5, 6, 8 và 9. Cộng thêm 6 lặp đi lặp lại từ các số này đạt tới mọi số như vậy.
:::

::: hint exr:atk-three-sets
Tổng $n(n + 1)/2$ phải chia hết cho 3, và mỗi tập phải có tổng ít nhất $n$. Để xây dựng, tìm cách chia cho $n = 5, 6, 8, 9$ bằng tay, và thêm mỗi lần sáu số liên tiếp thành ba cặp có tổng bằng nhau.
:::

::: solution exr:atk-balance-superincreasing
1. Chứng minh của @lem:atk-heaviest chỉ dùng việc mỗi quả cân nặng hơn mọi quả cân nhẹ hơn gộp lại. Vậy bổ đề cũng đúng với các quả cân này: một cách đặt hợp lệ khi và chỉ khi quả cân nặng nhất trên cân luôn nằm bên trái. Bây giờ lặp lại chứng minh của @prop:atk-balance với $w_1$ thay cho quả cân 1. Các quả cân $w_2, \dots, w_n$ lại thỏa mãn điều kiện, nên theo quy nạp theo $n$ (cho mọi danh sách như vậy cùng lúc) chúng có thể được đặt theo $1 \cdot 3 \cdots (2n - 3)$ cách. Quả cân $w_1$ có thể được chèn vào đầu tiên, bên trái, hoặc sau bất kỳ bước nào trong $n - 1$ bước kia, trên đĩa nào cũng được, cho $2n - 1$ cách, và bỏ nó đi là ánh xạ ngược. Vậy số đếm là $1 \cdot 3 \cdots (2n - 1)$.
2. Có 17 cách đặt. Nếu quả 3 được đặt đầu tiên, nó đặt bên trái, và khi đó đĩa phải không bao giờ giữ quá $1 + 2 = 3$, nên hai quả cân còn lại đặt theo thứ tự nào, trên đĩa nào cũng được: 8 cách đặt. Nếu quả 2 đặt đầu tiên, nó đặt bên trái. Khi đó “1 trái, 3 trái”, “1 trái, 3 phải” (3 đối 3), “1 phải, 3 trái”, “3 trái, 1 trái” và “3 trái, 1 phải” là hợp lệ: 5 cách đặt. Nhưng “1 phải, 3 phải” không hợp lệ, và không cách đặt nào bắt đầu bằng “3 phải” hợp lệ. Nếu quả 1 đặt đầu tiên, nó đặt bên trái. Khi đó “2 trái, 3 trái”, “2 trái, 3 phải”, “3 trái, 2 trái” và “3 trái, 2 phải” là hợp lệ: 4 cách đặt. Tổng là $8 + 5 + 4 = 17$, không phải 15. Cách đặt “1 trái, 2 trái, 3 phải” hợp lệ mặc dù quả cân nặng nhất nằm bên phải, nên @lem:atk-heaviest không đúng với các quả cân này.
:::

::: hint exr:atk-balance-superincreasing
Với phần 1, kiểm tra xem các chứng minh của @lem:atk-heaviest và @prop:atk-balance dùng những tính chất nào của lũy thừa của 2. Với phần 2, đĩa phải có thể bằng đĩa trái.
:::

::: solution exr:atk-circle-multiplicity
1. Vẽ các dây cung lần lượt từng cái. Khi một dây cung được vẽ, các điểm nơi nó gặp các dây cung đã vẽ trước cắt nó thành các mảnh. Như trong chứng minh của @lem:atk-chords, mỗi mảnh chia một miền thành hai, vì các miền là lồi. Nếu dây cung mới gặp các dây cung cũ tại $t$ điểm khác nhau, nó có $t + 1$ mảnh và thêm $t + 1$ miền. Vậy số miền là $1 + \sum (t + 1) = 1 + m + \sum t$, trong đó tổng chạy trên các dây cung. Bây giờ đếm $\sum t$ theo các điểm: một điểm $P$ trên $k_P$ dây cung được đếm một lần cho mỗi dây cung trong số này trừ dây cung đầu tiên được vẽ qua nó, tức là $k_P - 1$ lần. Do đó $\sum t = \sum_P (k_P - 1)$. Khi không có ba dây cung nào gặp nhau tại một điểm, mỗi $k_P = 2$, và công thức chính là @lem:atk-chords.
2. Lục giác đều có $m = 15$ dây cung. Ba đường chéo dài gặp nhau tại tâm, nên tại đó $k_P = 3$. Mọi cặp dây cung cắt nhau khác gặp nhau tại điểm riêng của nó: trong $\binom{6}{4} = 15$ giao điểm của các cặp dây cung, ba giao điểm ở tâm, và 12 giao điểm còn lại ở 12 điểm khác nhau. Vậy $\sum_P (k_P - 1) = 2 + 12 = 14$, và có $1 + 15 + 14 = 30$ miền.
:::

::: hint exr:atk-circle-multiplicity
Lặp lại chứng minh của @lem:atk-chords, nhưng đếm các điểm nơi dây cung mới gặp các dây cung cũ, không phải các dây cung mà nó cắt.
:::

::: solution exr:atk-circle-polynomial
1. Theo quy tắc Pascal, $\binom{n}{2} = \binom{n-1}{1} + \binom{n-1}{2}$ và $\binom{n}{4} = \binom{n-1}{3} + \binom{n-1}{4}$, và $1 = \binom{n-1}{0}$. Cộng lại cho đẳng thức.
2. $2^{n-1} = \sum_{k=0}^{n-1} \binom{n-1}{k}$. Với $n \le 5$, tổng không có số hạng nào với $k > 4$, và nó bằng tổng trong phần 1. Với $n \ge 6$, nó có thêm các số hạng dương $k = 5, \dots, n - 1$, nên $2^{n-1} > R(n)$.
3. $R(n)$ là một đa thức theo $n$ bậc 4 và nhận các giá trị $1, 2, 4, 8, 16$ theo phần 2. Nếu $q$ là một đa thức khác có bậc không quá 4 với các giá trị này, thì $R - q$ có bậc không quá 4 và có năm nghiệm $1, 2, 3, 4, 5$, nên nó là đa thức không.
:::

::: hint exr:atk-circle-polynomial
Dùng quy tắc Pascal $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$, và định lý nhị thức cho $2^{n-1} = (1 + 1)^{n-1}$. Một đa thức khác không có bậc không quá 4 có nhiều nhất 4 nghiệm.
:::

::: solution exr:atk-no-prime-polynomial
Giả sử $p(n)$ là số nguyên tố với mọi số nguyên dương $n$. Cho $q = p(1)$, một số nguyên tố. Với mọi số nguyên $k \ge 1$, số $1 + kq$ đồng dư với 1 theo môđun $q$, và do đó $p(1 + kq) \equiv p(1) \equiv 0 \pmod q$, vì một đa thức hệ số nguyên bảo toàn đồng dư. Vậy $p(1 + kq)$ là một số nguyên tố chia hết cho $q$, tức là $p(1 + kq) = q$ với mọi $k \ge 1$. Khi đó đa thức $p(x) - q$ có vô số nghiệm $1 + q, 1 + 2q, \dots$, nên nó là đa thức không, và $p$ là hằng. Điều này mâu thuẫn với giả thiết.
:::

::: hint exr:atk-no-prime-polynomial
Cho $q = p(1)$, và xét $p(1 + kq)$ theo môđun $q$.
:::

::: hint exr:atk-josephus-general
Đáp số có dạng $f(n) = \alpha A(n) + \beta B(n) + \gamma C(n)$, trong đó $A$, $B$, $C$ không phụ thuộc vào $\alpha, \beta, \gamma$. Với $\beta = \gamma = 0$, hệ thức truy hồi cho $A(n) = 2^m$. Hàm $f(n) = 1$ thỏa mãn hệ thức truy hồi với $\alpha = 1$, $\beta = \gamma = -1$, và $f(n) = n$ thỏa mãn nó với $\alpha = 1$, $\beta = 0$, $\gamma = 1$. Điều này cho hai phương trình cho $B$ và $C$. Sau đó chứng minh công thức bằng quy nạp theo $m$, như trong @prop:atk-josephus.
:::
