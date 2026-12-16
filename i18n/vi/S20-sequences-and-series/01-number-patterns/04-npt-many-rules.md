---
title: "Nhiều quy tắc khớp với cùng một phần đầu"
source: content/S20-sequences-and-series/01-number-patterns/04-npt-many-rules.md
source_hash: "80dcd565"
translator: agent
reviewed_by: ""
---

Một câu đố hỏi: số hạng tiếp theo của $1, 2, 4, \dots$ là gì? Ana nói là 8, vì mỗi số hạng gấp đôi số hạng đứng trước nó. Minh nói là 7, vì các bước là $+1$ và $+2$, nên bước tiếp theo là $+3$. Ai đúng?

## Hai câu trả lời cho một câu đố

Cả hai quy tắc đều là quy tắc tốt. Quy tắc của Ana là $a_n = 2^{n-1}$. Nó tiếp tục với $1, 2, 4, 8, 16, 32$. Quy tắc của Minh lần lượt cộng $1, 2, 3, \dots$. Các hiệu bậc hai của nó đều bằng 1, nên theo @thm:npt-second công thức của nó là bậc hai, và từ ba số hạng đầu ta tìm được $b_n = \frac{n^2 - n + 2}{2}$. Nó tiếp tục với $1, 2, 4, 7, 11, 16$. Hai quy tắc trùng nhau tại $n = 1, 2, 3$ và tách ra sau đó (@fig:npt-forks).

::: figure fig:npt-forks {fig=s20-npt-forks width=0.62}
Hai quy tắc có cùng ba số hạng đầu $1, 2, 4$. Quy tắc gấp đôi tiếp tục với 8, 16 và 32. Quy tắc cộng $1, 2, 3, \dots$ tiếp tục với 7, 11 và 16.
:::

Ba số hạng không đủ để chọn giữa Ana và Minh. Câu đố có nhiều hơn một câu trả lời, và thật ra nó có bao nhiêu câu trả lời cũng được.

## Số hạng tiếp theo có thể là bất kỳ số nào

::: proposition prop:npt-any-next (Số hạng tiếp theo là tự do)
Cho $f(n)$ là một công thức, $k \ge 1$ là một số nguyên dương, và $c$ là một số bất kỳ. Có một công thức $g(n)$ với $g(n) = f(n)$ khi $n = 1, 2, \dots, k$ và với $g(k + 1) = c$.
:::

::: proof
Cho $t$ là một số mà ta sẽ chọn ở dưới, và đặt
$$ g(n) = f(n) + t\,(n - 1)(n - 2)\cdots(n - k). $$
Với $n = 1, 2, \dots, k$, một trong các thừa số $n - 1, \dots, n - k$ bằng 0. Vậy tích bằng 0, và $g(n) = f(n)$.

Với $n = k + 1$, các thừa số là $k, k - 1, \dots, 1$, và tích của chúng là $k! = 1 \cdot 2 \cdots k$. Vậy $g(k + 1) = f(k + 1) + t \cdot k!$. Ta chọn $t = \frac{c - f(k + 1)}{k!}$, và khi đó $g(k + 1) = c$.
:::

Tích được cộng thêm bằng 0 tại $k$ vị trí đầu tiên, nên nó không làm thay đổi phần đầu. Sau đó nó khác 0, và nó làm dịch chuyển các số hạng. @fig:npt-wiggle cho thấy điều này với $f(n) = 2n$ và $k = 3$.

::: figure fig:npt-wiggle {fig=s20-npt-wiggle width=0.55}
Hai dãy số $2n$ và $2n + (n - 1)(n - 2)(n - 3)$. Cả hai đều bắt đầu bằng $2, 4, 6$. Tại $n = 4$, dãy thứ nhất cho 8 và dãy thứ hai cho 14.
:::

::: example ex:npt-odd-then
Tìm một công thức có bốn số hạng đầu là $1, 3, 5, 7$ và số hạng thứ năm là 100.

Bắt đầu từ $f(n) = 2n - 1$, với $f(5) = 9$. Ta cần $t \cdot 4! = 100 - 9$, nên $t = \frac{91}{24}$. Công thức
$$ g(n) = 2n - 1 + \frac{91}{24}(n - 1)(n - 2)(n - 3)(n - 4) $$
cho $1, 3, 5, 7$ và sau đó là $9 + \frac{91}{24} \cdot 24 = 100$.
:::

S17 cho một cách chứng minh thứ hai. Lấy $k + 1$ điểm $(1, a_1), \dots, (k, a_k)$ và $(k + 1, c)$. Theo @thm:rft-interpolation, có đúng một [[interpolating-polynomial]] đi qua chúng, và các giá trị của nó tại $1, 2, \dots, k + 1$ là các số hạng ta cần. @pit:rft-next-term của S17 nêu cùng ý này với các lũy thừa của 2.

Vậy một câu đố “tìm số hạng tiếp theo” không bao giờ chỉ có một câu trả lời đúng. Nó hỏi quy tắc đơn giản nhất, và “đơn giản nhất” là chuyện sở thích, không phải chuyện chứng minh. Một câu trả lời tốt nêu quy tắc, chứ không chỉ nêu số tiếp theo.

## Các miền của một hình tròn

Sau đây là một mẫu từ hình học trông có vẻ chắc chắn nhưng lại sai. Đặt $n$ điểm trên một đường tròn, và nối mỗi cặp điểm bằng một dây cung thẳng. Đặt các điểm sao cho không có ba dây cung nào đi qua cùng một điểm bên trong đường tròn. Rồi đếm số miền mà các dây cung chia hình tròn ra.

Một điểm cho 1 miền, và hai điểm cho 2 miền. Với 3, 4 và 5 điểm, @fig:npt-circles cho thấy 4, 8 và 16 miền. Các số đếm $1, 2, 4, 8, 16$ là các lũy thừa của 2, và phần lớn người đọc đoán là 32 với sáu điểm. Nhưng sáu điểm cho 31 miền. Quy tắc “số miền tăng gấp đôi” là sai, và hình tròn với sáu điểm là một [[counterexample]] cho nó.

::: figure fig:npt-circles {fig=s20-npt-circles width=1}
Các điểm trên một đường tròn và mọi dây cung nối chúng. Không có ba dây cung nào gặp nhau tại một điểm. Với 3, 4, 5 và 6 điểm, có 4, 8, 16 và 31 miền.
:::

Số miền đúng có một công thức. Mỗi dây cung và mỗi giao điểm của hai dây cung thêm một miền, và điều này cho
$$ r_n = \frac{n^4 - 6n^3 + 23n^2 - 18n + 24}{24}. $$
Các giá trị của nó với $n = 1, \dots, 6$ là $1, 2, 4, 8, 16, 31$. Nó là một đa thức bậc 4 theo $n$, và nó trùng với $2^{n-1}$ tại năm vị trí. Theo @thm:rft-interpolation, nó là đa thức của @pit:rft-next-term với $n - 1$ thay cho $x$. Chương 8 quay lại các mẫu loại này.

::: pitfall pit:npt-few-terms (Một bảng không phải là một chứng minh)
Lan kiểm tra một quy tắc với năm số hạng đầu, và lần nào nó cũng khớp. Bạn ấy viết “vậy quy tắc đúng với mọi $n$”. Đó không phải là một chứng minh. Các số hạng đầu khớp với nhiều quy tắc, và hình tròn cho thấy một quy tắc có thể khớp năm số hạng rồi sai ở số hạng thứ sáu. Một chứng minh cần một lý do đúng với mọi $n$, như các màu bàn cờ của @sec:npt-differences cho các viên gạch.
:::

::: check chk:npt-many-rules
1. Nêu hai quy tắc cùng bắt đầu bằng $2, 4, \dots$ và khác nhau ở số hạng thứ ba.
2. Tìm một công thức có ba số hạng đầu là $5, 5, 5$ và số hạng thứ tư là 11.
3. Không có dây cung nào, một hình tròn với 1 điểm có bao nhiêu miền? Với 2 điểm và một dây cung thì sao?
4. Khẳng định “mọi số hạng của $1, 2, 4, 8, 16, 31, \dots$ đều là một lũy thừa của 2” có đúng không? Nêu lý do.
:::
