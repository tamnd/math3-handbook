---
title: Bài tập
source: content/D1-discrete-mathematics/02-permutations-combinations/exercises.md
source_hash: "e28abe5d"
translator: agent
reviewed_by: ""
---

::: exercise exr:sel-club {level=1}
Một câu lạc bộ có 12 thành viên.

1. Câu lạc bộ có bao nhiêu cách chọn một chủ tịch, một thư ký và một thủ quỹ là ba người khác nhau?
2. Câu lạc bộ có bao nhiêu cách chọn một ủy ban 3 người?
3. Câu lạc bộ có bao nhiêu cách chọn một ủy ban 3 người, trong đó một người làm chủ tịch?
:::

::: exercise exr:sel-seatings {level=1}
Sáu người bạn đi xem phim.

1. Họ có bao nhiêu cách ngồi vào một hàng 6 ghế?
2. Có bao nhiêu cách, nếu Ana và Ben phải ngồi cạnh nhau?
3. Họ có bao nhiêu cách ngồi quanh một bàn tròn, nếu các phép xoay được xem là như nhau?
:::

::: exercise exr:sel-anagrams {level=1}
1. Từ BANANA có bao nhiêu từ đảo chữ?
2. Từ LETTER có bao nhiêu từ đảo chữ?
3. Có bao nhiêu từ đảo chữ của BANANA bắt đầu bằng B?
:::

::: exercise exr:sel-poker {level=2}
Một ván bài poker là một tập 5 lá trong 52 lá bài, gồm 13 giá trị và 4 chất.

1. Một bộ tứ quý gồm 4 lá cùng một giá trị và một lá khác. Có bao nhiêu ván bài là tứ quý?
2. Một bộ cù lũ gồm 3 lá cùng một giá trị và 2 lá cùng một giá trị khác. Có bao nhiêu ván bài là cù lũ?
3. Khi mọi ván bài đều có khả năng như nhau, bộ nào trong hai bộ trên dễ xảy ra hơn?
:::

::: exercise exr:sel-paths-through {level=2}
Xét các đường đi trên lưới từ $(0, 0)$ tới $(6, 4)$.

1. Có bao nhiêu đường đi như thế?
2. Có bao nhiêu đường đi qua điểm $(3, 2)$?
3. Có bao nhiêu đường đi không qua $(3, 2)$?
:::

::: exercise exr:sel-nonneg-solutions {level=2}
Xét phương trình $x_1 + x_2 + x_3 + x_4 = 10$.

1. Phương trình có bao nhiêu nghiệm nguyên không âm?
2. Có bao nhiêu nghiệm nguyên dương?
3. Có bao nhiêu nghiệm nguyên không âm với $x_1 \le 2$? (Gợi ý: đếm các nghiệm với $x_1 \ge 3$ rồi dùng phần bù.)
:::

::: exercise exr:sel-dice {level=2}
Ba con xúc xắc cùng màu cho 56 kết quả (@ex:sel-dice), còn ba con xúc xắc khác màu cho 216 kết quả.

1. Phân loại 56 kết quả theo số mặt khác nhau xuất hiện: 1, 2 hoặc 3. Mỗi nhóm có bao nhiêu kết quả?
2. Với một kết quả trong mỗi nhóm, có bao nhiêu lần gieo xúc xắc khác màu cho ra kết quả đó?
3. Kiểm tra rằng ba nhóm cộng lại cho $216$ lần gieo xúc xắc khác màu.
:::

::: exercise exr:sel-couples {level=2}
Bốn cặp vợ chồng ngồi quanh một bàn tròn, các phép xoay được xem là như nhau. Có bao nhiêu cách xếp họ ngồi sao cho nam và nữ ngồi xen kẽ? (Gợi ý: xếp chỗ cho các người chồng trước, rồi xếp các người vợ vào các chỗ trống giữa họ.)
:::

::: exercise exr:sel-chair-identity {level=2}
Chứng minh rằng $k \binom{n}{k} = n \binom{n-1}{k-1}$ với $1 \le k \le n$ bằng cách đếm theo hai cách các ủy ban $k$ người có một chủ tịch, chọn từ $n$ người.
:::

::: exercise exr:sel-no-consecutive {level=3}
Một tập con của $[n]$ không chứa hai phần tử liên tiếp nếu nó không chứa đồng thời $i$ và $i + 1$ với bất kỳ $i$ nào.

1. Liệt kê các tập con 3 phần tử của $[7]$ không chứa hai phần tử liên tiếp.
2. Với một tập con $k$ phần tử $\{a_1 < a_2 < \dots < a_k\}$ của $[n]$ không chứa hai phần tử liên tiếp, đặt $b_i = a_i - (i - 1)$. Chứng minh rằng $\{b_1, \dots, b_k\}$ là một tập con $k$ phần tử của $[n - k + 1]$, và ánh xạ này là một song ánh.
3. Suy ra rằng có $\binom{n - k + 1}{k}$ tập con như thế.
:::

::: exercise exr:sel-multiset-shift {level=3}
Hãy đưa ra một chứng minh thứ hai cho @thm:stars-and-bars. Viết một đa tập $k$ phần tử trên $[n]$ dưới dạng $a_1 \le a_2 \le \dots \le a_k$, và gửi nó tới $\{a_1, a_2 + 1, a_3 + 2, \dots, a_k + k - 1\}$. Chứng minh rằng đây là một song ánh từ tập các đa tập $k$ phần tử trên $[n]$ tới tập các tập con $k$ phần tử của $[n + k - 1]$.
:::

::: exercise exr:sel-multinomial-recurrence {level=3}
1. Cho $k_1, \dots, k_m \ge 1$ có tổng bằng $n$. Bằng cách đếm các từ theo chữ cái đầu tiên, chứng minh rằng
$$ \binom{n}{k_1, \dots, k_m} = \sum_{i = 1}^{m} \binom{n - 1}{k_1, \dots, k_i - 1, \dots, k_m} . $$
2. Giải thích điều gì thay đổi khi một số $k_i$ bằng 0.
3. Chứng minh định lý đa thức (@thm:sel-multinomial-theorem) bằng quy nạp theo $n$, bằng cách viết $(x_1 + \cdots + x_m)^n = (x_1 + \cdots + x_m)^{n-1} (x_1 + \cdots + x_m)$ và dùng phần 1.
:::

::: exercise exr:sel-rooks {level=3}
Một quân xe tấn công theo hàng và theo cột của nó. Các quân xe trên một bàn cờ không tấn công nhau nếu không có hai quân nào cùng hàng hoặc cùng cột.

1. Có bao nhiêu cách đặt 8 quân xe không tấn công nhau trên một bàn cờ $8 \times 8$?
2. Chứng minh bằng hai cách rằng có thể đặt $k$ quân xe không tấn công nhau trên một bàn cờ $n \times n$ theo $\binom{n}{k}^2 k!$ cách và theo $\binom{n}{k} n^{\underline{k}}$ cách, rồi kiểm tra rằng hai đáp số trùng nhau.
:::

::: exercise exr:sel-lex-rank {level=2 compute=true}
Dùng `NextPermutation` từ `examples/D1/permutations` để liệt kê các hoán vị của $[n]$ theo thứ tự từ điển, đánh số từ 1.

1. Tìm vị trí của 3142 trong danh sách với $n = 4$.
2. Tìm hoán vị ở vị trí 100 trong danh sách với $n = 5$.
3. Giải thích vì sao hoán vị ở vị trí $r$ bắt đầu bằng chữ cái $1 + \lfloor (r - 1) / (n - 1)! \rfloor$, và dùng điều này để tìm đáp số của phần 2 bằng tay.
:::

::: exercise exr:sel-injections-lean {level=2 lean=true}
Trong Lean với Mathlib, `α ↪ β` là kiểu các hàm đơn ánh từ `α` tới `β`, và `Nat.descFactorial n k` là $n^{\underline{k}}$. Định lý `Fintype.card_embedding_eq` nói rằng `Fintype.card (α ↪ β) = (Fintype.card β).descFactorial (Fintype.card α)`.

1. Chứng minh rằng số đơn ánh từ `Fin 3` tới `Fin 8` là 336.
2. Phát biểu @thm:count-injections cho `Fin k ↪ Fin n` và chứng minh nó.
:::

::: lean exr:sel-injections-lean
:::

::: exercise exr:sel-burnside {level=4 source=burnside1897}
Cố định $n \ge 1$ và $k \ge 1$, và gọi $X$ là tập các từ độ dài $n$ trên $k$ màu, với các vị trí đánh số $0, \dots, n - 1$. Với $0 \le r < n$, phép xoay $t_r$ gửi từ $w$ tới từ có chữ cái ở vị trí $i + r$ (mod $n$) là $w_i$. Một vòng cổ là một lớp các từ dưới tác động của các phép xoay, như ở Mục 5. Gọi $\operatorname{fix}(r)$ là số từ thỏa mãn $t_r(w) = w$, và $\operatorname{st}(w)$ là số các $r$ thỏa mãn $t_r(w) = w$.

1. Cho $w$ và $v$ là hai từ trong cùng một vòng cổ, và cho $t_{r_0}(w) = v$. Chứng minh rằng $t_r(w) = v$ khi và chỉ khi $t_{r - r_0}(w) = w$, với $r - r_0$ lấy theo mod $n$. Suy ra $\operatorname{st}(w) \cdot \lvert C \rvert = n$, trong đó $C$ là vòng cổ của $w$.
2. Đếm bằng hai cách các cặp $(r, w)$ với $t_r(w) = w$, và chứng minh bổ đề Burnside: số vòng cổ là
$$ \frac{1}{n} \sum_{r = 0}^{n - 1} \operatorname{fix}(r) . $$
3. Chứng minh rằng $\operatorname{fix}(r) = k^{\gcd(r, n)}$, với $\gcd(0, n) = n$. (Gợi ý: $t_r(w) = w$ nghĩa là $w_i = w_{i + r}$ với mọi $i$, theo mod $n$; khi đó các vị trí $i$ và $j$ buộc phải mang cùng một chữ cái khi và chỉ khi $i \equiv j$ mod $\gcd(r, n)$.)
4. Đếm các vòng cổ có 4 hạt và có 6 hạt với 2 màu, rồi so sánh với @fig:necklace-rotations.
5. Cho $p$ là một số nguyên tố. Chứng minh rằng có $(k^p - k)/p + k$ vòng cổ có $p$ hạt với $k$ màu, và suy ra $p$ chia hết $k^p - k$.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn sự khác nhau giữa $26^3$ và $26 \cdot 25 \cdot 24$, lấy một mã khóa và một bục trao giải làm ví dụ.
- Chứng minh của @thm:count-combinations chia cho $k!$, còn các con xúc xắc ở Mục 3 cho thấy phép chia có thể thất bại. Hãy thảo luận xem hai trường hợp có điểm gì chung và khác nhau ở đâu.
- Chọn một ô của @fig:twelvefold-way và nghĩ ra một bài toán trong đời sống hằng ngày rơi vào ô đó. Đố một người bạn tìm ra ô đó.
- Công thức $\binom{n}{k} = n! / (k! \, (n-k)!)$ hay quy tắc Pascal là định nghĩa tốt hơn cho $\binom{n}{k}$? Hãy thảo luận xem mỗi cách làm cho điều gì trở nên dễ dàng.
- Hãy thảo luận vì sao một chương trình liệt kê mọi hoán vị vẫn có ích ngay cả khi một công thức đã cho biết số lượng của chúng.
