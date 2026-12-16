---
title: "Số các tổ hợp"
source: content/S21-counting-and-probability/03-choosing-subsets/02-cmb-formula.md
source_hash: "a78abeab"
translator: agent
reviewed_by: ""
---

Khi thứ tự không quan trọng, ta chọn một tập con.

::: definition def:cmb-combination (Tổ hợp và hệ số nhị thức)
Cho $S$ là một tập gồm $n$ đồ vật, và cho $0 \le k \le n$. Một tổ hợp chập $k$ từ $S$ là một tập con của $S$ có $k$ phần tử. Số các tập con này được viết là $\binom{n}{k}$, đọc là “$n$ chọn $k$”.
:::

Một tập con có $k$ phần tử của $S$ là một **tổ hợp** chập $k$ từ $S$. Số $\binom{n}{k}$ là một **hệ số nhị thức**. Tên gọi này đến từ Chương 5, ở đó các số này là các hệ số của các lũy thừa của nhị thức $a + b$ (@thm:bnt-binomial).

Chẳng hạn, các tổ hợp chập 2 từ $\{A, B, C, D\}$ là
$$ \{A, B\}, \ \{A, C\}, \ \{A, D\}, \ \{B, C\}, \ \{B, D\}, \ \{C, D\}, $$
nên $\binom{4}{2} = 6$. Một số giá trị thấy ngay. Có một tập con không có phần tử nào, đó là tập rỗng, nên $\binom{n}{0} = 1$. Có một tập con có cả $n$ phần tử, nên $\binom{n}{n} = 1$. Có $n$ tập con có một phần tử, nên $\binom{n}{1} = n$.

## Công thức

::: theorem thm:cmb-formula (Số các tổ hợp)
Cho $0 \le k \le n$. Khi đó
$$ \binom{n}{k} = \frac{n (n - 1) \cdots (n - k + 1)}{k!} = \frac{n!}{k! \, (n - k)!}. $$
:::

::: proof
Đếm các chỉnh hợp chập $k$ của $n$ đồ vật theo hai cách. Theo @thm:pmn-some, có $\frac{n!}{(n - k)!}$ chỉnh hợp như vậy.

Ta cũng có thể tạo mỗi chỉnh hợp theo hai bước. Đầu tiên chọn tập gồm $k$ đồ vật của nó: có $\binom{n}{k}$ cách. Sau đó xếp $k$ đồ vật của tập này theo thứ tự: có $k!$ cách, theo @thm:pmn-orders. Mỗi chỉnh hợp đến từ đúng một tập và một thứ tự. Theo @thm:mpr-product, có $\binom{n}{k} \cdot k!$ chỉnh hợp. Vậy
$$ \binom{n}{k} \cdot k! = \frac{n!}{(n - k)!}. $$
Chia cho $k!$. Dạng thứ nhất của định lý đến từ dạng thứ nhất của @thm:pmn-some theo cùng cách đó.
:::

Với câu lạc bộ thứ nhất của chương, $\binom{10}{3} = \frac{10 \cdot 9 \cdot 8}{3 \cdot 2 \cdot 1} = 120$. Để tính $\binom{n}{k}$ bằng tay, hãy dùng dạng thứ nhất: viết $k$ thừa số giảm dần từ $n$ ở trên gạch phân số và $k!$ ở dưới, rồi giản ước.

::: example ex:cmb-hands (Các bộ bài trên tay)
Một cỗ bài có 52 lá. Một bộ 5 lá bài trên tay là một tập gồm 5 lá bài, vì thứ tự bạn nhận các lá bài không quan trọng. Vậy có
$$ \binom{52}{5} = \frac{52 \cdot 51 \cdot 50 \cdot 49 \cdot 48}{5 \cdot 4 \cdot 3 \cdot 2 \cdot 1} = 2\,598\,960 $$
bộ bài trên tay.
:::

::: example ex:cmb-lottery (Một trò xổ số)
Trong một trò xổ số, người chơi đánh dấu 6 trong các số từ 1 đến 45. Thứ tự đánh dấu không quan trọng. Vậy có $\binom{45}{6} = 8\,145\,060$ vé có các dấu khác nhau. Chỉ một vé trong số đó có 6 số được quay ra.
:::

## Một chứng minh thứ hai bằng một phép ghép

Có một cách thứ hai để thấy công thức. Đánh số $n$ đồ vật từ 1 đến $n$. Với một tập con, viết một xâu gồm $n$ chữ cái: chữ cái thứ $j$ là Y nếu đồ vật $j$ thuộc tập con, và là N nếu không thuộc. Đây là phép ghép của @sec:mpr-words. Một tập con có $k$ phần tử cho một xâu có $k$ chữ cái Y và $n - k$ chữ cái N, và mỗi xâu như vậy đến từ đúng một tập con.

Chẳng hạn, với 10 người, ban gồm các người 2, 5 và 9 cho xâu NYNNYNNNYN. Vậy các ban 3 người từ 10 người ghép với các xâu gồm ba chữ Y và bảy chữ N. Theo @thm:pmn-repeats, có $\frac{10!}{3! \, 7!} = 120$ xâu như vậy. Tổng quát, điều này lại cho $\binom{n}{k} = \frac{n!}{k! \, (n - k)!}$.

Phép ghép cũng đúng theo chiều ngược lại. Một xâu gồm $n$ chữ cái có $k$ chữ cái Y được xác định khi ta biết $k$ vị trí của các chữ cái Y. Có $\binom{n}{k}$ cách chọn các vị trí này.

::: pitfall pit:cmb-no-cancel (Đừng tính các giai thừa lớn)
Để tính $\binom{52}{5}$, Sam nhập $52!$ vào máy tính, và máy tính báo lỗi. Số $52!$ có 68 chữ số. Các giai thừa $47!$ và $52!$ có chung thừa số lớn $47!$. Hãy giản ước nó trước, và dùng dạng thứ nhất của @thm:cmb-formula.
:::

::: check chk:cmb-formula
1. Liệt kê các tổ hợp chập 3 từ $\{A, B, C, D\}$. Có bao nhiêu tổ hợp?
2. Tính $\binom{8}{3}$ và $\binom{12}{2}$.
3. Một giáo viên có thể chọn 4 trong 20 học sinh của một lớp đi tham quan theo bao nhiêu cách?
4. Tập con nào của $\{1, 2, \dots, 6\}$ ghép với xâu YNNYYN? Xâu nào ghép với $\{2, 3\}$?
:::
