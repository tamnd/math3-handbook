---
title: "Hiệu"
source: content/S20-sequences-and-series/01-number-patterns/03-npt-differences.md
source_hash: "ac92205b"
translator: agent
reviewed_by: ""
---

Để tìm quy tắc của một mẫu, hãy nhìn vào các bước đi từ mỗi số hạng tới số hạng tiếp theo. Trong mục này ta biến các bước đó thành một dãy số mới, và ta chứng minh chúng cho ta biết điều gì về công thức.

## Dãy hiệu

::: definition def:npt-differences (Hiệu)
Cho $a_1, a_2, a_3, \dots$ là một dãy số. **Dãy hiệu** của nó là dãy số $d_1, d_2, d_3, \dots$ với
$$ d_n = a_{n+1} - a_n. $$
Các hiệu của dãy số $(d_n)$ là các **hiệu bậc hai** của $(a_n)$.
:::

Một bảng cho thấy các hiệu rất rõ. Viết các số hạng thành một hàng. Viết mỗi hiệu ở bên dưới và ở giữa hai số hạng tạo nên nó. @fig:npt-table làm như vậy cho các viên gạch của câu hỏi mở đầu.

::: figure fig:npt-table {fig=s20-npt-table width=0.85}
Bảng hiệu của các số gạch $1, 5, 13, 25, 41, 61$. Mỗi số ở một hàng dưới bằng số phía trên nó bên phải trừ số phía trên nó bên trái. Các hiệu bậc nhất tăng thêm 4, và mọi hiệu bậc hai đều bằng 4.
:::

Các hiệu bậc nhất của số gạch là $4, 8, 12, 16, 20$, và các hiệu bậc hai đều bằng 4. Một danh sách hữu hạn gồm $k$ số hạng có $k - 1$ hiệu và $k - 2$ hiệu bậc hai. Mỗi hàng của bảng ngắn hơn hàng phía trên nó một chỗ.

@fig:npt-rises cho thấy các hiệu trên một đồ thị. Hiệu $d_n$ là độ tăng từ chấm tại $n$ tới chấm tại $n + 1$. Với $3n + 1$, mọi độ tăng đều bằng 3. Với $n^2$, các độ tăng là $3, 5, 7, 9, 11$, và chúng tăng thêm 2 sau mỗi bước.

::: figure fig:npt-rises {fig=s20-npt-rises width=1}
Hiệu là độ tăng. (a) Các chấm của $3n + 1$ tăng 3 sau mỗi bước. (b) Các chấm của $n^2$ tăng 3, 5, 7, 9 và 11, nên các hiệu bậc hai đều bằng 2.
:::

## Hiệu không đổi

Khi mọi hiệu đều bằng cùng một số, công thức là bậc nhất.

::: proposition prop:npt-linear (Hiệu không đổi)
Cho $(a_n)$ là một dãy số và $d$ là một số. Mọi hiệu $a_{n+1} - a_n$ đều bằng $d$ khi và chỉ khi
$$ a_n = a_1 + (n - 1)d \quad \text{với mọi } n \ge 1. $$
:::

::: proof
Trước hết giả sử $a_n = a_1 + (n - 1)d$ với mọi $n$. Khi đó
$$ a_{n+1} - a_n = \left(a_1 + nd\right) - \left(a_1 + (n - 1)d\right) = d. $$

Bây giờ giả sử mọi hiệu đều bằng $d$. Viết $a_n$ thành số hạng thứ nhất cộng với các bước đi tới $a_n$:
$$ a_n = a_1 + (a_2 - a_1) + (a_3 - a_2) + \dots + (a_n - a_{n-1}). $$
Đẳng thức này đúng, vì ở vế phải mỗi số hạng từ $a_2$ đến $a_{n-1}$ được cộng một lần và bị trừ một lần. Chỉ còn lại $a_n$. Có $n - 1$ dấu ngoặc, và mỗi ngoặc bằng $d$. Vậy $a_n = a_1 + (n - 1)d$.
:::

Công thức $a_1 + (n - 1)d$ bằng $dn + (a_1 - d)$, một công thức bậc nhất $pn + q$ với $p = d$. Theo chiều ngược lại, các hiệu của $pn + q$ đều bằng $p$. Vậy một dãy số có hiệu không đổi khi và chỉ khi công thức của nó là bậc nhất, và hệ số góc của các chấm chính là hiệu. Chương 2 nghiên cứu các dãy số này, các cấp số cộng (@thm:ari-linear).

## Hiệu bậc hai không đổi

Các số chính phương có hiệu bậc hai bằng 2. Bây giờ ta chứng tỏ rằng mọi công thức bậc hai đều có hiệu bậc hai không đổi.

::: proposition prop:npt-quadratic (Hiệu của một công thức bậc hai)
Cho $p$, $q$ và $r$ là các số, và cho $a_n = pn^2 + qn + r$. Khi đó
$$ a_{n+1} - a_n = 2pn + p + q, $$
và mọi hiệu bậc hai của $(a_n)$ đều bằng $2p$.
:::

::: proof
Ta khai triển $(n + 1)^2 = n^2 + 2n + 1$:
$$ a_{n+1} - a_n = p(n^2 + 2n + 1) + q(n + 1) + r - (pn^2 + qn + r) = 2pn + p + q. $$
Đây là một công thức bậc nhất theo $n$ với hệ số góc $2p$. Theo @prop:npt-linear, các hiệu của nó đều bằng $2p$.
:::

Mệnh đề đảo mới là phần có ích. Nó biến một bảng thành một công thức.

::: theorem thm:npt-second (Hiệu bậc hai không đổi)
Cho $(a_n)$ là một dãy số có mọi hiệu bậc hai đều bằng số $s$. Khi đó có các số $q$ và $r$ sao cho
$$ a_n = \frac{s}{2}\,n^2 + qn + r \quad \text{với mọi } n \ge 1. $$
:::

::: proof
Đặt $b_n = a_n - \frac{s}{2}n^2$. Một hiệu của $(b_n)$ bằng một hiệu của $(a_n)$ trừ đi một hiệu của $\left(\frac s2 n^2\right)$, vì
$$ b_{n+1} - b_n = \left(a_{n+1} - a_n\right) - \left(\tfrac s2 (n + 1)^2 - \tfrac s2 n^2\right). $$
Cũng vì lý do đó, một hiệu bậc hai của $(b_n)$ bằng một hiệu bậc hai của $(a_n)$ trừ đi một hiệu bậc hai của $\left(\frac s2 n^2\right)$. Số thứ nhất bằng $s$ theo giả thiết, và số thứ hai bằng $2 \cdot \frac s2 = s$ theo @prop:npt-quadratic. Vậy mọi hiệu bậc hai của $(b_n)$ đều bằng 0.

Hiệu bậc hai bằng 0 có nghĩa là mọi hiệu bậc nhất của $(b_n)$ đều bằng cùng một số. Gọi số đó là $e$. Theo @prop:npt-linear, $b_n = b_1 + (n - 1)e = en + (b_1 - e)$. Vậy $a_n = \frac s2 n^2 + en + (b_1 - e)$, và ta lấy $q = e$ và $r = b_1 - e$.
:::

Chứng minh này cũng là một phương pháp. Trừ $\frac s2 n^2$ khỏi các số hạng, rồi tìm quy tắc bậc nhất của phần còn lại.

::: example ex:npt-tiles (Các viên gạch của phần mở đầu)
Các số gạch là $1, 5, 13, 25, 41, \dots$ và các hiệu bậc hai của chúng bằng 4. Giả sử các hiệu bậc hai vẫn luôn bằng 4. Tìm công thức, và số viên gạch của hình 100.

Ở đây $s = 4$, nên ta trừ đi $2n^2$. Các số $a_n - 2n^2$ là $1 - 2 = -1$, $5 - 8 = -3$, $13 - 18 = -5$ và $25 - 32 = -7$. Các hiệu của chúng đều bằng $-2$, nên $a_n - 2n^2 = -1 + (n - 1)(-2) = -2n + 1$. Vậy
$$ a_n = 2n^2 - 2n + 1, \qquad a_{100} = 20\,000 - 200 + 1 = 19\,801. $$
:::

Ví dụ trên đã giả sử các hiệu bậc hai vẫn luôn bằng 4. Với các viên gạch, ta có thể chứng minh công thức bằng một hình vẽ. Tô màu các viên gạch của hình $n$ như một bàn cờ vua. Các viên gạch cùng màu với bốn viên ở góc tạo thành một hình vuông nghiêng gồm $n$ hàng, mỗi hàng $n$ viên. Các viên gạch màu kia tạo thành một hình vuông nghiêng gồm $n - 1$ hàng, mỗi hàng $n - 1$ viên. Vậy hình $n$ có $n^2 + (n - 1)^2 = 2n^2 - 2n + 1$ viên gạch, với mọi $n$.

Một phương pháp thứ hai dùng ba số hạng và ba ẩn. Với $a_n = pn^2 + qn + r$, ba số hạng đầu cho ba phương trình.

::: example ex:npt-system
Một dãy số có công thức bậc hai và bắt đầu bằng $3, 8, 15, \dots$ Tìm công thức.

Ta cần $p + q + r = 3$, $4p + 2q + r = 8$ và $9p + 3q + r = 15$. Lấy phương trình thứ hai trừ phương trình thứ nhất, và phương trình thứ ba trừ phương trình thứ hai: $3p + q = 5$ và $5p + q = 7$. Trừ thêm một lần nữa: $2p = 2$, nên $p = 1$. Khi đó $q = 2$ và $r = 0$. Công thức là $a_n = n^2 + 2n$, và $a_4 = 24$.
:::

Các phép trừ trong @ex:npt-system chính là các hiệu của bảng trong một bộ áo mới: $5$ và $7$ là các hiệu bậc nhất, và $2 = 2p$ là hiệu bậc hai.

::: pitfall pit:npt-constant-check (Kiểm tra cả hàng)
Dãy số $1, 2, 4, 8, 16, \dots$ có các hiệu $1, 2, 4, 8, \dots$, lại chính là các số đó. Các hiệu bậc hai cũng là $1, 2, 4, \dots$, và không hàng nào của bảng là không đổi. Vậy không công thức bậc hai nào khớp với các lũy thừa của 2. Trước khi dùng @thm:npt-second, hãy kiểm tra rằng cả hàng hiệu bậc hai là không đổi, chứ không chỉ hai số đầu của nó.
:::

::: check chk:npt-differences
1. Viết các hiệu và các hiệu bậc hai của $2, 7, 14, 23, 34$.
2. Tìm công thức của dãy số ở câu 1, nếu các hiệu bậc hai của nó vẫn không đổi.
3. Các hiệu của một dãy số đều bằng $-4$, và $a_1 = 30$. Tìm $a_n$ và $a_{20}$.
4. Tính các hiệu bậc hai của $a_n = 5n^2 - n + 7$ mà không cần lập bảng.
:::
