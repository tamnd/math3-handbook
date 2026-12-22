---
title: "Bài tập"
source: content/D11-olympiad-combinatorics/01-attack/exercises.md
source_hash: "551a3b24"
translator: agent
reviewed_by: ""
---

::: exercise exr:atk-josephus-values {level=1}
Dùng @prop:atk-josephus để tính $J(n)$ với $n = 17, 18, \dots, 24$, và $J(100)$ và $J(1000)$. Kiểm tra $J(18)$ và $J(19)$ bằng cách chơi trò chơi.
:::

::: exercise exr:atk-handshake-small {level=1}
Vợ chồng Smith mời ba cặp vợ chồng, và bảy người khác ông Smith đưa ra bảy câu trả lời khác nhau. Dùng @prop:atk-handshake để tìm xem bà Smith đã bắt tay bao nhiêu người. Sau đó vẽ một bữa tiệc thỏa mãn các điều kiện, với mỗi người được đánh dấu bằng số người đã bắt tay, như trong @fig:atk-handshake. Trong bữa tiệc của bạn, ông Smith đã bắt tay bao nhiêu người?
:::

::: exercise exr:atk-complement-digits {level=1}
Một mã là một xâu gồm 4 chữ số thập phân, từ 0000 tới 9999.

1. Có bao nhiêu mã chứa ít nhất một chữ số 7?
2. Có bao nhiêu mã chứa ít nhất hai chữ số bằng nhau?
3. Có bao nhiêu mã chứa cả chữ số 3 và chữ số 7? (Đếm các mã không có 3, các mã không có 7, và các mã không có cả hai.)
:::

::: exercise exr:atk-bachet-small {level=1}
Hai người chơi bắt đầu từ 0 và lần lượt cộng 1, 2 hoặc 3 vào một tổng. Người nói 30 thắng. Hãy làm ngược, như trong @ex:atk-bachet, để tìm các tổng mà người thắng nói. Người chơi nào thắng, và nước đi đầu tiên là gì?
:::

::: exercise exr:atk-josephus-binary {level=2}
Viết $n$ trong cơ số 2.

1. Chứng minh rằng $J(n)$ nhận được bằng cách chuyển chữ số nhị phân đầu tiên của $n$, là một số 1, xuống cuối. Ví dụ, $n = 10 = (1010)_2$ cho $(0101)_2 = 5$.
2. Chứng minh rằng $J(n) \le n$, và $J(n) = n$ khi và chỉ khi $n = 2^k - 1$ với một $k \ge 1$ nào đó.
3. Bắt đầu từ $n = 100$ và áp dụng $J$ lặp đi lặp lại. Nó dừng ở đâu, và vì sao nó luôn dừng tại một số nguyên dạng $2^k - 1$?
:::

::: exercise exr:atk-balance-orders {level=2}
Trong bài toán cái cân, cố định thứ tự đặt các quả cân $1, 2, \dots, 2^{n-1}$, và gọi một quả cân là một kỷ lục nếu nó nặng hơn mọi quả cân được đặt trước nó. Quả cân đầu tiên là một kỷ lục.

1. Chứng minh rằng nếu thứ tự có $r$ kỷ lục, nó có thể được hoàn thiện thành đúng $2^{n - r}$ cách đặt hợp lệ.
2. Với $n = 3$, liệt kê 6 thứ tự cùng các kỷ lục của chúng, và kiểm tra rằng các số đếm cộng lại bằng $f(3) = 15$.
:::

::: exercise exr:atk-consecutive-square {level=2}
1. Chứng minh rằng $n(n + 1)(n + 2)(n + 3) + 1 = (n^2 + 3n + 1)^2$ với mọi số nguyên $n$. (Nhân hai thừa số ngoài và hai thừa số trong trước.)
2. Suy ra rằng tích của bốn số nguyên dương liên tiếp không bao giờ là một số chính phương.
:::

::: exercise exr:atk-bachet-general {level=2}
Hai người chơi bắt đầu từ 0 và lần lượt cộng một số tự nhiên từ 1 tới $k$ vào một tổng. Người nói $N$ thắng. Chứng minh rằng người đi trước có thể chắc chắn thắng khi và chỉ khi $k + 1$ không chia hết $N$, và mô tả chiến lược của người thắng trong mỗi trường hợp.
:::

::: exercise exr:atk-induction-gap {level=2}
Một học sinh viết chứng minh sau rằng $2^n > n^2$ với $n \ge 5$.

“Với $n = 5$: $32 > 25$. Giả sử $2^n > n^2$. Khi đó $2^{n+1} = 2 \cdot 2^n > 2n^2 > (n + 1)^2$. Vậy khẳng định đúng với mọi $n$.”

1. Tìm bước không có lý do, và đưa ra lý do, cùng các giá trị của $n$ mà nó đúng.
2. Câu cuối nói “với mọi $n$”. Chứng minh rằng khẳng định sai với $n = 3$ và $n = 4$, và giải thích vì sao cùng chứng minh đó, nếu bắt đầu tại $n = 1$, sẽ “chứng minh” một mệnh đề sai.
3. Viết một chứng minh đúng theo dạng của Mục 6.
:::

::: exercise exr:atk-strengthen-product {level=2}
Cho $P_n = \frac{1}{2} \cdot \frac{3}{4} \cdots \frac{2n - 1}{2n}$.

1. Thử chứng minh $P_n \le \frac{1}{\sqrt{3n}}$ bằng quy nạp theo $n$, và chỉ ra rằng bước quy nạp thất bại.
2. Chứng minh cận mạnh hơn $P_n \le \frac{1}{\sqrt{3n + 1}}$ bằng quy nạp, và suy ra cận thứ nhất.
:::

::: exercise exr:atk-greedy-split {level=2}
Dựng hai tập từ $\{1, 2, \dots, n\}$ theo kiểu tham lam: lấy các số theo thứ tự $n, n - 1, \dots, 1$, và đặt mỗi số vào tập có tổng nhỏ hơn cho tới lúc đó, hoặc vào $A$ nếu hai tổng bằng nhau. Chứng minh rằng với mọi $n \equiv 0$ hoặc $3 \pmod 4$, hai tổng cuối cùng bằng nhau. (Hãy nhìn vào hiệu của hai tổng sau mỗi khối bốn số.)
:::

::: exercise exr:atk-balance-code {level=2 compute=true}
Sửa chương trình `Balance` của Mục 3 để nó nhận một danh sách quả cân bất kỳ. Đếm các cách đặt hợp lệ cho các quả cân $1, 2, 3$, cho $1, 3, 9$, cho $1, 2, 3, 4$ và cho $1, 3, 9, 27$. Những danh sách nào trong số này cho số đếm $1 \cdot 3 \cdots (2n - 1)$, và chúng có điểm chung gì?
:::

::: exercise exr:atk-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, định nghĩa hàm người sống sót bằng hệ thức truy hồi của @lem:atk-josephus-rec và phát biểu @prop:atk-josephus dưới dạng `J (2 ^ m + l) = 2 * l + 1` với `l < 2 ^ m`. Chứng minh nó bằng quy nạp theo `m`. Sau đó kiểm tra các giá trị $R(n) = 1 + \binom{n}{2} + \binom{n}{4}$ của @prop:atk-circle-regions với $n \le 10$ bằng `decide`, dùng `Nat.choose`, và phát biểu @prop:atk-balance bằng giai thừa kép `Nat.doubleFactorial`, viết là `(2 * n - 1)‼`.
:::

::: exercise exr:atk-euler-regions {level=3}
Chứng minh lại @prop:atk-circle-regions, bằng công thức Euler $V - E + F = 2$ cho đồ thị phẳng liên thông (@thm:euler-formula). Lấy làm đỉnh $n$ điểm trên đường tròn và $\binom{n}{4}$ giao điểm, và làm cạnh các cung của đường tròn giữa các điểm kề nhau và các mảnh của dây cung giữa các đỉnh. Đếm $V$ và $E$, và tìm $F$.
:::

::: exercise exr:atk-josephus-three {level=3}
Trong một trò chơi mới, cứ ba người thì một người rời đi: ta bỏ qua 1 và 2, loại 3, bỏ qua 4 và 5, loại 6, và cứ thế quanh vòng tròn. Cho $J_3(n)$ là người sống sót.

1. Chứng minh rằng $J_3(1) = 1$ và $J_3(n) = \big((J_3(n - 1) + 2) \bmod n\big) + 1$ với $n \ge 2$, trong đó $a \bmod n$ là số dư của $a$ khi chia cho $n$.
2. Tính $J_3(n)$ với $n \le 12$, và kiểm tra $J_3(7)$ bằng cách chơi trò chơi.
3. Trong bảng, các giá trị tăng 3 trong một lúc rồi giảm xuống. Chứng minh từ hệ thức truy hồi rằng $J_3(n) = J_3(n - 1) + 3$ khi $J_3(n - 1) \le n - 3$, và tìm $J_3(n)$ trong các trường hợp còn lại.
:::

::: exercise exr:atk-three-sets {level=3}
Tìm mọi số nguyên dương $n$ sao cho $\{1, 2, \dots, n\}$ có thể được chia thành ba tập có cùng tổng. Viết lời giải theo ba phần của Mục 6.
:::

::: exercise exr:atk-balance-superincreasing {level=3}
1. Cho $w_1 < w_2 < \dots < w_n$ là các quả cân sao cho mỗi quả cân nặng hơn tổng của mọi quả cân nhẹ hơn: $w_k > w_1 + \dots + w_{k-1}$ với $k \ge 2$. Chứng minh rằng các quả cân có thể được đặt theo đúng $1 \cdot 3 \cdots (2n - 1)$ cách, theo quy tắc của @ex:atk-balance-problem.
2. Đếm bằng tay các cách đặt hợp lệ của các quả cân $1, 2, 3$, vốn không thỏa mãn điều kiện này. Phân loại các cách đặt theo quả cân được đặt đầu tiên.
:::

::: exercise exr:atk-circle-multiplicity {level=3}
Bỏ điều kiện “không có ba dây cung nào đi qua một điểm” khỏi @lem:atk-chords. Cho $m$ dây cung của một đường tròn được vẽ, và với mỗi điểm $P$ bên trong hình tròn nơi hai dây cung trở lên gặp nhau, cho $k_P$ là số dây cung đi qua $P$.

1. Chứng minh rằng các dây cung cắt hình tròn thành $1 + m + \sum_P (k_P - 1)$ miền.
2. Áp dụng điều này cho lục giác đều của @fig:atk-circle-six, và xác nhận số đếm 30.
:::

::: exercise exr:atk-circle-polynomial {level=3}
1. Chứng minh rằng $1 + \binom{n}{2} + \binom{n}{4} = \binom{n-1}{0} + \binom{n-1}{1} + \binom{n-1}{2} + \binom{n-1}{3} + \binom{n-1}{4}$ với $n \ge 1$.
2. Suy ra rằng $R(n) = 2^{n-1}$ với $n \le 5$ và $R(n) < 2^{n-1}$ với $n \ge 6$.
3. Chứng minh rằng $R(n)$ là đa thức duy nhất theo $n$ có bậc không quá 4 nhận các giá trị $1, 2, 4, 8, 16$ tại $n = 1, 2, 3, 4, 5$. Vậy trong số các quy tắc đơn giản phù hợp với năm giá trị, đáp số đúng cũng tự nhiên như đáp số sai.
:::

::: exercise exr:atk-no-prime-polynomial {level=3}
Cho $p$ là một đa thức hệ số nguyên khác hằng. Chứng minh rằng $p(n)$ không phải số nguyên tố với một số nguyên dương $n$ nào đó.
:::

::: exercise exr:atk-josephus-general {level=4 source=graham1994}
Cho $f(1) = \alpha$, $f(2n) = 2f(n) + \beta$ và $f(2n + 1) = 2f(n) + \gamma$ với $n \ge 1$. Chứng minh rằng $f(n) = 2^m \alpha + (2^m - 1 - l) \beta + l \gamma$ với $n = 2^m + l$ và $0 \le l < 2^m$, và kiểm tra rằng điều này cho @prop:atk-josephus. (Tìm ba hàm của $n$ nhân với $\alpha$, $\beta$ và $\gamma$ bằng cách thử những lựa chọn đơn giản của $f$, chẳng hạn $f(n) = 1$ và $f(n) = n$.)
:::

## Cùng trao đổi

- Bốn giai đoạn của Pólya được vẽ thành một vòng lặp trong @fig:atk-polya-loop. Hãy nghĩ tới bài toán gần nhất đã làm bạn mất hơn một giờ, trong toán học hay ở nơi khác, và trao đổi với một người bạn về chỗ bạn đã đi vòng quanh vòng lặp, và chỗ bạn đã bỏ qua một giai đoạn.
- Bảng của $R(n)$ đã đánh lừa nhiều người, còn bảng của $J(n)$ thì không. Hãy thảo luận xem, trước khi có chứng minh, điều gì có thể làm bạn tin một quy luật hơn một quy luật khác: số mục, một lý do đằng sau quy luật, hay một lần kiểm tra trên một mục mới.
- Mục 6 nói rằng giám khảo chỉ đọc trang giấy. Hãy trao đổi một lời giải viết ra với một người bạn, đọc lời giải của nhau như một giám khảo, và đánh dấu mỗi bước không có lý do.
- Hãy dạy câu đố bắt tay cho một người chưa từng thấy nó. Để họ thử trong mười phút trước. Sau đó dẫn họ tới đáp số chỉ bằng các câu hỏi, theo thứ tự của Mục 1: cái gì đã cho, đáp số có dạng gì, và các câu trả lời cực đoan cho ta biết điều gì.
- Một dự án nhỏ: viết một chương trình vẽ $n$ điểm ngẫu nhiên trên một đường tròn, đếm các miền bằng `CircleRegions` từ `examples/D11/smallcases`, và so sánh số đếm với $1 + \binom{n}{2} + \binom{n}{4}$. Sau đó đặt các điểm tại các đỉnh của một $n$-giác đều, và lập bảng xem mất bao nhiêu miền, với $n$ từ 6 tới 12.
