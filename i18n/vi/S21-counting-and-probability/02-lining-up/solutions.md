---
title: Lời giải
source: content/S21-counting-and-probability/02-lining-up/solutions.md
source_hash: "f41992d3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pmn-orders
1. 123, 132, 213, 231, 312, 321.
2. $6! = 720$.
3. 5 chữ cái còn lại điền 5 vị trí đầu theo thứ tự bất kỳ, nên có $5! = 120$ hoán vị kết thúc bằng T.
4. Có $4^4 = 256$ xâu và $4! = 24$ hoán vị, nên có $256 - 24 = 232$ xâu không phải là hoán vị.
:::

::: answer chk:pmn-factorial
1. $7! = 5040$ và $\frac{8!}{6!} = 8 \cdot 7 = 56$.
2. $\frac{(n + 2)!}{n!} = (n + 2)(n + 1)$.
3. Kim có 2 phương án, là hai đầu hàng. Với mỗi phương án, 6 người còn lại điền 6 ghế còn lại theo $6! = 720$ thứ tự. Vậy có $2 \cdot 720 = 1440$ thứ tự.
4. Quy tắc $n! = n \cdot (n - 1)!$ với $n = 1$ cần $0! = 1$. Ngoài ra, một tập không có đồ vật nào có đúng một hoán vị, đó là danh sách rỗng.
:::

::: answer chk:pmn-some
1. $5 \cdot 4 = 20$.
2. $10 \cdot 9 = 90$, và $10! = 3\,628\,800$.
3. $26 \cdot 25 \cdot 24 = 15\,600$.
4. (a) dùng chỉnh hợp, vì thứ tự các chữ số là quan trọng: có $10 \cdot 9 \cdot 8 \cdot 7 = 5040$ mã. (b) thì không, vì một đội không có thứ tự.
:::

::: answer chk:pmn-repeats
1. LEVEL có hai chữ L, hai chữ E và một chữ V, nên có $\frac{5!}{2! \, 2! \, 1!} = 30$.
2. AABBB, ABABB, ABBAB, ABBBA, BAABB, BABAB, BABBA, BBAAB, BBABA, BBBAA. Có 10 hoán vị, và $\frac{5!}{2! \, 3!} = 10$.
3. COFFEE có một chữ C, một chữ O, hai chữ F và hai chữ E, nên có $\frac{6!}{2! \, 2!} = 180$.
4. $\frac{7!}{3! \, 2! \, 2!} = \frac{5040}{24} = 210$.
:::

::: answer chk:pmn-circle
1. $5! = 120$.
2. Buộc Ann và Ben thành một khối. Khối đó và 3 người còn lại là 4 đơn vị, và chúng ngồi quanh bàn theo $3! = 6$ thứ tự. Bên trong khối có 2 thứ tự. Vậy có 12 cách ngồi.
3. Có $5! = 120$ thứ tự quanh vòng cổ, và mỗi vòng cổ xuất hiện hai lần, nên có 60 vòng cổ.
4. Khi các chỗ được đánh số, một phép xoay bàn đưa mỗi người đến một chỗ có số mới, nên cách ngồi thay đổi. Chỗ 1 có $n$ phương án, chỗ 2 có $n - 1$ phương án, và cứ thế, ta được $n!$.
:::

## Bài tập

::: solution exr:pmn-compute
$6! = 720$. $\frac{9!}{7!} = 9 \cdot 8 = 72$. $\frac{12!}{10! \, 2!} = \frac{12 \cdot 11}{2} = 66$.
:::

::: solution exr:pmn-line
Có $8! = 40\,320$ thứ tự. Nếu em cao nhất đứng đầu, 7 em còn lại đứng theo $7! = 5040$ thứ tự.
:::

::: solution exr:pmn-podium
$12 \cdot 11 \cdot 10 = 1320$.
:::

::: solution exr:pmn-triangle
8 chữ cái của TRIANGLE đều khác nhau, nên có $8! = 40\,320$ hoán vị. Trong số đó, $7! = 5040$ hoán vị bắt đầu bằng T.
:::

::: solution exr:pmn-statistics
STATISTICS có 10 chữ cái: ba chữ S, ba chữ T, hai chữ I, một chữ A và một chữ C. Vậy có $\frac{10!}{3! \, 3! \, 2!} = \frac{3\,628\,800}{72} = 50\,400$ hoán vị.
:::

::: solution exr:pmn-round
Theo @thm:pmn-circle, có $7! = 5040$ cách ngồi.
:::

::: solution exr:pmn-shelf
Buộc ba cuốn sách toán thành một khối. Khối đó và 4 cuốn sách còn lại là 5 đơn vị, có $5! = 120$ thứ tự. Bên trong khối, ba cuốn sách có $3! = 6$ thứ tự. Vậy có $120 \cdot 6 = 720$ thứ tự.
:::

::: solution exr:pmn-apart
5 bạn nam đứng theo $5! = 120$ thứ tự. Các bạn tạo ra 6 khoảng trống: một trước bạn nam đầu tiên, bốn giữa các bạn nam và một sau bạn nam cuối cùng. Mỗi bạn nữ đứng ở một khoảng trống khác nhau. Bạn nữ thứ nhất có 6 khoảng trống, bạn thứ hai có 5 và bạn thứ ba có 4, nên các bạn nữ có $6 \cdot 5 \cdot 4 = 120$ phương án. Tổng cộng có $120 \cdot 120 = 14\,400$ thứ tự.
:::

::: solution exr:pmn-even
Có $7 \cdot 6 \cdot 5 \cdot 4 = 840$ số. Một số là số chẵn khi chữ số cuối của nó là 2, 4 hoặc 6. Bắt đầu với chữ số cuối: 3 phương án. Sau đó ba vị trí còn lại nhận $6 \cdot 5 \cdot 4 = 120$ chỉnh hợp của 6 chữ số còn lại. Vậy có $3 \cdot 120 = 360$ số chẵn.
:::

::: solution exr:pmn-solve
$\frac{n!}{(n - 2)!} = n(n - 1)$. Ta cần $n(n - 1) = 56 = 8 \cdot 7$, nên $n = 8$. Với $n < 8$ tích nhỏ hơn 56 và với $n > 8$ tích lớn hơn 56, nên $n = 8$ là đáp số duy nhất.
:::

::: solution exr:pmn-alternate
Xoay mỗi cách ngồi để một người đàn ông, Tom, ngồi ở chỗ trên cùng. Khi đó các chỗ cho nam và các chỗ cho nữ được cố định. 3 người đàn ông còn lại điền 3 chỗ còn lại cho nam theo $3! = 6$ thứ tự, và 4 người phụ nữ điền 4 chỗ cho nữ theo $4! = 24$ thứ tự. Vậy có $6 \cdot 24 = 144$ cách ngồi.
:::

::: solution exr:pmn-rank
Các hoán vị bắt đầu bằng 1 hoặc 2 đứng trước: có $2 \cdot 4! = 48$ hoán vị như vậy. Tiếp theo là các hoán vị bắt đầu bằng 31. Trong số đó, 31245 và 31254 đứng trước, rồi đến 31425 và 31452, rồi đến 31524. Vậy 31524 ở vị trí $48 + 2 + 2 + 1 = 53$.
:::

::: hint exr:pmn-zeros
Đếm các thừa số 5 trong các số từ 1 đến 20. Có nhiều thừa số 2 hơn thừa số 5. Với $100!$, hãy nhớ rằng 25, 50, 75 và 100 mỗi số cho hai thừa số 5.
:::

::: solution exr:pmn-zeros
Số chữ số 0 ở cuối $n!$ là số thừa số 10. Mỗi thừa số 10 cần một thừa số 2 và một thừa số 5, và $n!$ có nhiều thừa số 2 hơn thừa số 5. Vậy ta đếm các thừa số 5.

Từ 1 đến 20, các số 5, 10, 15 và 20 mỗi số có một thừa số 5. Vậy $20!$ kết thúc bằng 4 chữ số 0. Thật vậy, $20! = 2\,432\,902\,008\,176\,640\,000$.

Từ 1 đến 100, có 20 bội của 5, và 4 bội của 25 mỗi số cho thêm một thừa số 5. Vậy $100!$ kết thúc bằng $20 + 4 = 24$ chữ số 0.
:::

::: hint exr:pmn-telescope
Chứng tỏ rằng $k \cdot k! = (k + 1)! - k!$. Sau đó viết mỗi số hạng của tổng dưới dạng này.
:::

::: solution exr:pmn-telescope
Với mỗi $k \ge 1$, $(k + 1)! - k! = (k + 1) \cdot k! - k! = k \cdot k!$. Vậy
$$ 1 \cdot 1! + 2 \cdot 2! + \dots + n \cdot n! = (2! - 1!) + (3! - 2!) + \dots + \bigl((n + 1)! - n!\bigr). $$
Mỗi giai thừa từ $2!$ đến $n!$ xuất hiện một lần với dấu $+$ và một lần với dấu $-$, nên tổng bằng $(n + 1)! - 1! = (n + 1)! - 1$. Một chứng minh bằng quy nạp theo $n$ cũng được.
:::

::: hint exr:pmn-left
Đổi chỗ hai chữ cái $A$ và $B$ trong một hoán vị. Điều gì xảy ra với câu hỏi “$A$ có ở bên trái $B$ không”?
:::

::: solution exr:pmn-left
Ghép 120 hoán vị thành từng cặp: mỗi hoán vị và hoán vị có $A$ và $B$ đổi chỗ cho nhau. Trong mỗi cặp, đúng một hoán vị có $A$ ở bên trái $B$. Vậy đáp số là $\frac{120}{2} = 60$.
:::

::: hint exr:pmn-consecutive
Viết tích thành một thương của các giai thừa. Sau đó chia cho $k!$, và tìm một phép đếm các từ ở @sec:pmn-repeats cho ra kết quả này.
:::

::: solution exr:pmn-consecutive
Theo @thm:pmn-some, $n (n - 1) \cdots (n - k + 1) = \frac{n!}{(n - k)!}$. Vậy
$$ \frac{n (n - 1) \cdots (n - k + 1)}{k!} = \frac{n!}{k! \, (n - k)!}. $$
Theo @thm:pmn-repeats, vế phải là số các hoán vị khác nhau của $k$ chữ cái A và $n - k$ chữ cái B. Kết quả đếm này là một số tự nhiên, nên $k!$ chia hết tích.
:::
