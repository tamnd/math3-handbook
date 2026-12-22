---
title: Các ứng dụng kinh điển
source: content/D1-discrete-mathematics/04-pigeonhole/03-classic-uses.md
source_hash: "5ac01135"
translator: agent
reviewed_by: ""
---

Mục này tập hợp bốn ứng dụng kinh điển của nguyên lý. Mỗi ứng dụng cho thấy một cách chọn hộp khác nhau: số dư của các tổng riêng, tổng của các tập con, phần lẻ của các số, và các hình vuông nhỏ.

## Các tổng chia hết cho $n$

::: proposition prop:pig-block-sum (Một khối có tổng chia hết cho n)
Cho $a_1, \dots, a_n$ là các số nguyên. Khi đó có các chỉ số $0 \le i < j \le n$ sao cho tổng khối $a_{i+1} + a_{i+2} + \dots + a_j$ chia hết cho $n$.
:::

::: proof
Đặt $s_0 = 0$ và $s_k = a_1 + \dots + a_k$ với $1 \le k \le n$. Đây là $n + 1$ số nguyên, và có $n$ số dư khi chia cho $n$. Theo @ex:pig-remainders, có hai số trong đó, $s_i$ và $s_j$ với $i < j$, có hiệu chia hết cho $n$. Hiệu đó là $s_j - s_i = a_{i+1} + \dots + a_j$.
:::

::: lean prop:pig-block-sum
:::

Với dãy $3, 5, 1, 4, 2$ và $n = 5$, các tổng riêng là $0, 3, 8, 9, 13, 15$, với các số dư $0, 3, 3, 4, 3, 0$. Cặp $s_1, s_2$ cho khối $a_2 = 5$, và cặp $s_0, s_5$ cho toàn bộ tổng 15. Chứng minh không chọn hộp cho chính các số $a_k$, vì chúng có thể đều có số dư 1. Nó chọn hộp cho các tổng riêng, và đó chính là ý tưởng.

::: example ex:pig-equal-sums (Hai tập con có tổng bằng nhau)
Chọn 10 số khác nhau từ $\{1, 2, \dots, 100\}$. Khi đó có hai tập con khác rỗng rời nhau của các số được chọn có cùng tổng. Các vật là $2^{10} - 1 = 1023$ tập con khác rỗng của 10 số. Tổng của một tập con như thế ít nhất bằng 1 và nhiều nhất bằng $91 + 92 + \dots + 100 = 955$, nên có nhiều nhất 955 hộp. Vậy có hai tập con khác nhau $S$ và $T$ có cùng tổng. Bỏ đi các phần tử chung của chúng: $S \setminus T$ và $T \setminus S$ rời nhau và vẫn có tổng bằng nhau. Chúng không cùng rỗng, vì $S \ne T$, và một tập các số dương có cùng tổng với một tập khác rỗng thì không rỗng. Vậy cả hai đều khác rỗng.
:::

## Một cặp ước trong $n + 1$ số

P. Erdős thích hỏi các bạn học sinh trẻ câu hỏi sau, và lời giải là một mẫu mực về cách chọn hộp khéo léo [@aigner2018].

::: proposition prop:divisor-pair (Một cặp ước)
Trong $n + 1$ số bất kỳ từ $\{1, 2, \dots, 2n\}$, có một số chia hết một số khác.
:::

::: proof
Mỗi số nguyên dương $x$ viết được theo đúng một cách dưới dạng $x = m \cdot 2^k$ với $m$ lẻ và $k \ge 0$: chia cho 2 cho đến khi được một số lẻ. Gọi $m$ là phần lẻ của $x$. Với $x \le 2n$, phần lẻ là một trong $n$ số lẻ $1, 3, \dots, 2n - 1$. Đó là các hộp. Trong $n + 1$ số, có hai số có cùng phần lẻ $m$, chẳng hạn $x = m 2^k$ và $y = m 2^l$ với $k < l$. Khi đó $y = 2^{l - k} x$, nên $x$ chia hết $y$.
:::

::: lean prop:divisor-pair
:::

@fig:divisor-chains vẽ mười hộp với $n = 10$. Trong một hộp, các số tạo thành một chuỗi, trong đó mỗi số chia hết số tiếp theo, nên hai số bất kỳ trong cùng một hộp tạo thành một cặp ước. Chặn này là tốt nhất. Các $n$ số $n + 1, n + 2, \dots, 2n$ không chứa cặp ước nào, vì $2x > 2n$ với mỗi số trong đó, nên không số nào chia hết một số lớn hơn nó. Chúng nằm trong $n$ hộp khác nhau, mỗi hộp một số.

::: figure fig:divisor-chains {fig=d1-divisor-chains width=0.95}
Các số từ 1 đến 20, xếp theo phần lẻ $m$ của chúng. Cột $m$ chứa $m, 2m, 4m, \dots$ cho đến 20, và mỗi số chia hết mọi số nằm phía trên nó. Mười một số từ 1 đến 20 buộc có hai số cùng một cột.
:::

Gói `examples/D1/lis` có một hàm `DivisorPair` tìm cặp ước theo đúng chứng minh này, với một lượt duyệt qua các số và một bảng các phần lẻ. Kiểm thử của nó kiểm tra hàm trên 2000 tập ngẫu nhiên.

## Các điểm trong một hình vuông

F1 Chương 10 đã cắt một hình vuông cạnh 2 thành bốn hình vuông cạnh 1 và tìm được, trong năm điểm, hai điểm cách nhau không quá $\sqrt{2}$. Cách cắt đó vẫn dùng được với nhiều mảnh hơn.

::: example ex:pig-square-points (Các điểm trong một hình vuông)
Đặt $n^2 + 1$ điểm vào một hình vuông cạnh 1. Khi đó có hai điểm cách nhau không quá $\sqrt{2}/n$. Cắt hình vuông thành $n^2$ hình vuông nhỏ cạnh $1/n$ bằng $n - 1$ đường thẳng đứng và $n - 1$ đường nằm ngang. Một điểm nằm trên đường cắt thì thuộc hai hoặc bốn hình vuông nhỏ; hãy xếp nó vào một hình vuông bất kỳ trong số đó. Khi đó $n^2 + 1$ điểm trong $n^2$ hình vuông nhỏ buộc có hai điểm cùng một hình vuông nhỏ. Hai điểm của một hình vuông cạnh $1/n$ cách nhau không quá đường chéo $\sqrt{2}/n$ của nó.
:::

@fig:square-points vẽ trường hợp $n = 3$. Chặn $\sqrt{2}/n$ không phải tốt nhất với mọi $n$, nhưng nó có bậc đúng: $n^2$ điểm tại tâm các hình vuông nhỏ cách nhau ít nhất $1/n$.

::: figure fig:square-points {fig=d1-square-points width=0.5}
Mười điểm trong một hình vuông đơn vị được cắt thành chín hình vuông cạnh $1/3$. Hai trong số các điểm cùng nằm trong hình vuông được tô màu, nên khoảng cách giữa chúng không quá $\sqrt{2}/3 \approx 0.47$.
:::

::: check chk:pig-classic
1. Tìm một khối có tổng chia hết cho 4 trong $1, 1, 1, 1$, và trong $2, 3, 2, 3$.
2. Hãy đưa ra 10 số từ $\{1, \dots, 20\}$ không có cặp ước nào, khác với $11, 12, \dots, 20$.
3. Theo @ex:pig-square-points, cần bao nhiêu điểm trong một hình vuông cạnh 1 để chắc chắn có hai điểm cách nhau không quá $0.15$?
:::
