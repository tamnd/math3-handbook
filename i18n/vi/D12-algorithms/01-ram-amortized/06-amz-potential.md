---
title: "Phương pháp thế năng"
source: content/D12-algorithms/01-ram-amortized/06-amz-potential.md
source_hash: "a8a0a073"
translator: agent
reviewed_by: ""
---

Thêm 9 phần tử vào một mảng động rỗng, rồi xóa một phần tử và thêm một phần tử, lặp đi lặp lại. Nếu mảng giảm khối của nó đi một nửa ngay khi khối còn một nửa, thì phép xóa sau phép thêm thứ chín sẽ giảm khối từ 16 xuống 8 và chép 8 phần tử. Phép thêm tiếp theo sẽ lại nhân đôi khối và chép 8 phần tử, và cứ như vậy mãi mãi. Mỗi cặp thao tác sẽ chép 16 phần tử. Mảng của @alg:amz-dynamic-array chờ cho đến khi khối chỉ còn một phần tư, và mục này chứng minh rằng điều đó là đủ. Công cụ ở đây cất tín dụng của @sec:amz-accounting không phải trên các phần tử mà trong một số duy nhất cho cả cấu trúc.

## Thế năng

::: definition def:amz-potential (Thế năng và phương pháp thế năng)
Một thế năng là một hàm $\Phi$ từ các trạng thái của một cấu trúc dữ liệu vào các số thực với $\Phi(D_0) = 0$ và $\Phi(D) \geq 0$ với mọi trạng thái $D$ mà các thao tác có thể đạt tới từ $D_0$. **Phương pháp thế năng** gán cho thao tác thứ $i$, đi từ $D_{i-1}$ đến $D_i$ với chi phí thực $c_i$, chi phí khấu hao
$$ \hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1}) . $$
:::

::: lean def:amz-potential
:::

Một thao tác làm tăng thế năng thì trả nhiều hơn chi phí của nó, và phần tăng là một khoản để dành. Một thao tác làm giảm thế năng thì được trả một phần bằng phần giảm. Định lý nói rằng các chi phí khấu hao này là các chi phí khấu hao theo nghĩa của @def:amz-amortized-cost.

::: theorem thm:amz-potential-method (Phương pháp thế năng)
Cho $\Phi$ là một thế năng. Với mọi dãy gồm $m$ thao tác xuất phát từ $D_0$,
$$ \sum_{i=1}^{m} c_i = \sum_{i=1}^{m} \hat{c}_i - \Phi(D_m) \le \sum_{i=1}^{m} \hat{c}_i . $$
:::

::: proof
Cộng các đẳng thức $c_i = \hat{c}_i - \Phi(D_i) + \Phi(D_{i-1})$ với $i = 1, \dots, m$. Các thế năng triệt tiêu dần, và tổng các $c_i$ là $\sum \hat{c}_i - \Phi(D_m) + \Phi(D_0)$. Giờ hãy dùng $\Phi(D_0) = 0$ và $\Phi(D_m) \geq 0$.
:::

::: lean thm:amz-potential-method
:::

Vậy công việc của phương pháp là chọn $\Phi$. Một thế năng tốt thì lớn khi cấu trúc ở gần một thao tác đắt, và thao tác đắt đó làm nó giảm.

::: example ex:amz-counter-potential (Lại là bộ đếm)
Với bộ đếm nhị phân, cho $\Phi$ là số chữ số một. Một phép tăng đổi $t$ chữ số một ở cuối thành chữ số không và một chữ số không thành chữ số một có $c_i = t + 1$ và làm $\Phi$ thay đổi $1 - t$. Vậy $\hat{c}_i = 2$ với mọi phép tăng. @thm:amz-potential-method cho số đếm chính xác: $n$ phép tăng lật $2n - \Phi(D_n) = 2n - s(n)$ bit, như ở @thm:amz-counter.
:::

Với mảng động chỉ có các phép thêm, $\Phi = 2n - c$ là bất biến của tín dụng ở @sec:amz-accounting. Nó bằng 0 lúc bắt đầu và ít nhất bằng 0 về sau, vì khối chứa ít nhất một nửa sau phép thêm đầu tiên. Mỗi phép thêm có chi phí khấu hao nhiều nhất là 3.

## Mảng lớn lên và co lại

::: pitfall pit:amz-thrashing (Giảm một nửa khi còn một nửa)
Giảm khối đi một nửa khi khối còn một nửa trông có vẻ tự nhiên, nhưng cách đó hỏng. Tại $n = c = 2^k$, một phép thêm nhân đôi khối, và phép xóa ngay sau đó làm khối còn một nửa và giảm nó đi một nửa. Mỗi thao tác trong hai thao tác chép khoảng $2^k$ phần tử, nên một dãy gồm $m$ cặp như vậy tốn khoảng $m 2^k$ bước. Khoảng cách giữa mức tải mà tại đó khối lớn lên và mức tải mà tại đó nó co lại là thứ cứu được cận.
:::

Với quy tắc của @alg:amz-dynamic-array, mức tải $n/c$ vẫn ít nhất là $1/4$ khi mảng khác rỗng. Một thế năng có ích phải lớn cả khi khối gần đầy lẫn khi khối gần còn một phần tư. Lấy
$$ \Phi(n, c) = \max\Bigl(2n - c, \; \frac{c}{2} - n\Bigr) . $$
Số hạng thứ nhất chiếm ưu thế khi $n \geq c/2$ và số hạng thứ hai khi $n < c/2$. Hai số hạng không thể cùng âm, vì điều đó cần $n > c/2$ và $n < c/2$. Vậy $\Phi \geq 0$, và $\Phi(0, 0) = 0$.

::: proposition prop:amz-shrinking-array (Mảng lớn lên và co lại)
Với thế năng $\Phi$ ở trên, mọi phép thêm và mọi phép xóa của @alg:amz-dynamic-array có chi phí khấu hao nhiều nhất là 3. Vậy $m$ phép thêm và phép xóa bất kỳ xuất phát từ một mảng rỗng tốn nhiều nhất $3m$ bước.
:::

::: proof
Cho $n$ và $c$ là các giá trị trước thao tác. Ta dùng một sự kiện: nếu $f$ thay đổi nhiều nhất $\delta$ và $g$ thay đổi nhiều nhất $\varepsilon$ thì $\max(f, g)$ thay đổi nhiều nhất $\max(\delta, \varepsilon)$.

1. Phép thêm với $n < c$. Chi phí là 1. Số hạng $2n - c$ tăng 2 và $c/2 - n$ giảm 1, nên $\Phi$ tăng nhiều nhất 2, và $\hat{c} \le 3$.
2. Phép thêm với $n = c \geq 1$. Chi phí là $1 + c$. Trước đó, $\Phi = c$. Sau đó, $n = c + 1$ và sức chứa là $2c$, nên $\Phi = \max(2, -1) = 2$. Khi đó $\hat{c} = 1 + c + 2 - c = 3$. Với $n = c = 0$, $\hat{c} = 1 + 1 - 0 = 2$.
3. Phép xóa không giảm khối. Chi phí là 1. Số hạng $2n - c$ giảm 2 và $c/2 - n$ tăng 1, nên $\hat{c} \le 2$.
4. Phép xóa có giảm khối. Viết $n' = n - 1$ cho số phần tử sau phép xóa, nên $4n' < c$, và chi phí là $1 + n'$. Nếu $c = 1$ thì $n' = 0$, $\Phi$ giảm từ 1 xuống 0, và $\hat{c} = 0$. Ngược lại, $c$ là một lũy thừa của 2 với $c \geq 2$, và $c \geq 2n' + 2$. Trước đó, $\Phi = c/2 - n' - 1$. Sau đó, sức chứa là $c/2 > 4n'/2$, nên $\Phi = c/4 - n'$. Khi đó $\hat{c} = 1 + n' + c/4 - n' - c/2 + n' + 1 = 2 + n' - c/4 < 2$, vì $4n' < c$.

Cận $3m$ suy ra từ @thm:amz-potential-method.
:::

::: lean prop:amz-shrinking-array
:::

@fig:amz-potential cho thấy một lần chạy gồm 9 phép thêm, 7 phép xóa và 7 phép thêm. Thế năng tăng lên trước mỗi lần chép và giảm xuống tại lần chép đó, và các chi phí khấu hao không bao giờ vượt quá 3. Đây là phép xóa viết bằng Go:

```go file=examples/D12/amortized/array.go region=delete
d.n--
x := d.block[d.n]
d.Steps++
if 4*d.n < len(d.block) { // less than a quarter in use: halve the block
    d.move(len(d.block) / 2)
}
```

::: figure fig:amz-potential {fig=d12-amz-potential width=0.95}
Mảng động của @alg:amz-dynamic-array dưới 9 phép thêm, 7 phép xóa (dải màu xám) và 7 phép thêm. Các cột là chi phí thực, các chấm là chi phí khấu hao, và đường nét đứt là $\Phi$ sau mỗi thao tác. Các lần chép tại các phép thêm 2, 3, 5, 9 và 23 và tại phép xóa 15 được trả bằng các lần giảm của $\Phi$. 23 thao tác tốn 49 bước.
:::

Phép thử Go kiểm tra chứng minh tại mỗi bước của $10^5$ phép thêm và phép xóa ngẫu nhiên. Nó tính $2\Phi$, một số nguyên, và kiểm tra rằng chi phí thực cộng với độ thay đổi của $\Phi$ nhiều nhất là 3.

::: check chk:amz-potential
1. Trong @ex:amz-counter-potential, vì sao cần $\Phi(D_0) = 0$, và điều gì sai với một bộ đếm bắt đầu từ $2^k - 1$?
2. Tính $\Phi$ với $(n, c) = (5, 8)$, $(4, 8)$, $(3, 8)$ và $(2, 8)$.
3. $\Phi = c - n$ có phải là một thế năng tốt cho @alg:amz-dynamic-array không? Hãy xét một phép xóa làm giảm khối đi một nửa.
:::
