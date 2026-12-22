---
title: "Phân tích gộp"
source: content/D12-algorithms/01-ram-amortized/04-amz-aggregate.md
source_hash: "aa112ebd"
translator: agent
reviewed_by: ""
---

Một bộ đếm nhị phân bắt đầu từ 0, và mỗi phép tăng cộng thêm 1. Để cộng 1, đổi các chữ số một ở cuối thành các chữ số không, và đổi chữ số không thấp nhất thành một chữ số một. Phép tăng từ 7 = 0111 lên 8 = 1000 lật bốn bit, và phép tăng từ 15 lên 16 lật năm bit. Vậy một phép tăng của một bộ đếm $k$ bit có thể lật $k$ bit. Giờ hãy đếm mọi lần lật của 16 phép tăng đầu tiên, như trong @fig:amz-counter. Chúng là $1, 2, 1, 3, 1, 2, 1, 4, \dots$, và tổng là 31, ít hơn 2 cho mỗi phép tăng.

::: figure fig:amz-counter {fig=d12-amz-counter width=0.95}
Các bit của một bộ đếm nhị phân sau mỗi phép tăng trong 16 phép tăng, với bit 0 ở dưới cùng. Một ô tô đậm là một bit mà phép tăng đã lật, và số lần lật nằm dưới các cột. Bit $j$ lật ở mỗi phép tăng thứ $2^j$, nên tổng là $16 + 8 + 4 + 2 + 1 = 31$.
:::

## Chi phí khấu hao

Một cấu trúc dữ liệu bắt đầu ở một trạng thái $D_0$, và một dãy các thao tác biến nó thành các trạng thái $D_1, D_2, \dots$. Gọi $c_i$ là chi phí thực của thao tác thứ $i$. Một cận riêng cho mỗi $c_i$ có thể quá lớn, như với bộ đếm. Thứ mà một chương trình cần là một cận cho tổng.

::: definition def:amz-amortized-cost (Chi phí khấu hao)
Gán cho mỗi thao tác $i$ một số $\hat{c}_i$, tính từ loại của thao tác và trạng thái trước nó. Mỗi $\hat{c}_i$ được gọi là **chi phí khấu hao** của thao tác $i$ nếu mọi dãy các thao tác xuất phát từ $D_0$ đều thỏa, với mỗi $m$,
$$ \sum_{i=1}^{m} c_i \le \sum_{i=1}^{m} \hat{c}_i . $$
:::

::: lean def:amz-amortized-cost
:::

Một chi phí khấu hao bằng 2 cho phép tăng là một lời hứa về mọi dãy: $m$ phép tăng tốn nhiều nhất $2m$. Một phép tăng riêng lẻ có thể tốn hơn 2, và khi đó một số phép tăng trước đó tốn ít hơn. Chi phí khấu hao là các cận trong trường hợp xấu nhất cho các dãy. Chúng không dùng xác suất.

Cách đơn giản nhất để tìm chúng là **phân tích gộp**: chặn tổng chi phí $T(m)$ của một dãy bất kỳ gồm $m$ thao tác, và gán cho mỗi thao tác chi phí khấu hao $T(m)/m$. Hai mục tiếp theo đưa ra thêm hai cách, có thể gán các chi phí khấu hao khác nhau cho các loại thao tác khác nhau.

## Bộ đếm nhị phân

::: algorithm alg:amz-counter (Phép tăng của một bộ đếm nhị phân)
Đầu vào: các bit $b_0, b_1, \dots, b_{k-1}$ của một bộ đếm, với $b_0$ là bit thấp nhất.

1. đặt $j = 0$
2. chừng nào $j < k$ và $b_j = 1$:
3. $\quad$ đặt $b_j = 0$ và $j = j + 1$
4. nếu $j = k$: thêm một bit mới $b_k$ và đặt $k = k + 1$
5. đặt $b_j = 1$
:::

::: theorem thm:amz-counter (Đếm các lần lật)
Cho một bộ đếm nhị phân bắt đầu từ 0. Khi đó $n$ phép tăng lật đúng $2n - s(n)$ bit, trong đó $s(n)$ là số chữ số một trong dạng nhị phân của $n$. Nói riêng, chúng lật ít hơn $2n$ bit.
:::

::: proof
Phép tăng từ $i - 1$ lên $i$ lật các bit $0, 1, \dots, t$, trong đó $t$ là số chữ số một ở cuối của $i - 1$. Các chữ số một này trở thành chữ số không, và do đó $i$ kết thúc bằng đúng $t$ chữ số không. Vậy phép tăng lật bit $j$ đúng khi $2^j$ chia hết $i$. Trong các số $1, \dots, n$ có $\lfloor n/2^j \rfloor$ bội của $2^j$, nên tổng là $\sum_{j \geq 0} \lfloor n/2^j \rfloor$.

Viết $n = \sum_t d_t 2^t$ với các chữ số nhị phân $d_t$. Khi đó $\lfloor n/2^j \rfloor = \sum_{t \geq j} d_t 2^{t-j}$. Trong tổng theo $j$, chữ số $d_t$ có thừa số $2^t + 2^{t-1} + \dots + 1 = 2^{t+1} - 1$. Vậy tổng là $\sum_t d_t (2^{t+1} - 1) = 2n - s(n)$. Vì $s(n) \geq 1$ với $n \geq 1$, tổng nhỏ hơn $2n$.
:::

::: lean thm:amz-counter
:::

Phương thức Go `Increment` làm theo @alg:amz-counter. Nó giữ các bit trong một slice, bit thấp nhất đứng đầu:

```go file=examples/D12/amortized/counter.go region=increment
i := 0
for i < len(c.bits) && c.bits[i] { // the trailing ones become zeros
    c.bits[i] = false
    i++
}
if i == len(c.bits) {
    c.bits = append(c.bits, false)
}
c.bits[i] = true // the lowest zero becomes a one
```

Phép thử của gói kiểm tra số đếm chính xác $2n - s(n)$ với mọi $n \le 10^5$.

## Ngăn xếp có multipop

Một ngăn xếp có các thao tác đẩy vào và lấy ra, và một thao tác thứ ba, multipop($k$), lấy ra $\min(k, \text{kích thước})$ phần tử. Đẩy vào và lấy ra tốn 1, còn multipop($k$) tốn bằng số phần tử mà nó lấy ra. Một multipop có thể tốn $m - 1$ sau $m - 1$ lần đẩy vào, nên cận cho một thao tác là khoảng $m$.

::: example ex:amz-multipop (Ngăn xếp có multipop)
Bắt đầu với một ngăn xếp rỗng và thực hiện $m$ thao tác bất kỳ. Mỗi phần tử bị lấy ra nhiều nhất một lần sau khi nó được đẩy vào, bởi một phép lấy ra hay bởi một multipop. Vậy số phần tử bị lấy ra nhiều nhất là bằng số lần đẩy vào, tức là nhiều nhất $m$. Tổng chi phí là số lần đẩy vào cộng số phần tử bị lấy ra, nhiều nhất là $2m$. Chi phí khấu hao của mỗi thao tác là 2, dù một multipop có thể tốn $m - 1$.
:::

## Mảng động

Một **mảng động** giữ các phần tử của nó trong một khối bộ nhớ có kích thước cố định $c$, gọi là sức chứa, và lớn lên khi khối đầy. Một phép thêm vào một khối đầy xin một khối mới có kích thước gấp đôi và chép $n$ phần tử sang đó. Một phép xóa lấy đi phần tử cuối cùng, và một khối chứa ít hơn một phần tư sức chứa thì bị giảm một nửa. Ta đếm một bước cho mỗi phần tử được ghi hay được chép, và không tính gì cho việc xin một khối mới. Việc xin đó tốn $O(1)$ bước trên máy RAM theo từ và đi kèm một lần ghi, nên nó thay đổi số đếm nhiều nhất một thừa số hằng.

::: algorithm alg:amz-dynamic-array (Mảng động)
Đầu vào: một khối $A[1..c]$ chứa các phần tử $A[1], \dots, A[n]$, với $c = n = 0$ lúc bắt đầu.

1. Append($x$):
2. $\quad$ nếu $n = c$: chép $A[1..n]$ sang một khối mới có kích thước $\max(1, 2c)$, và đặt $c$ bằng kích thước đó
3. $\quad$ đặt $n = n + 1$ và $A[n] = x$
4. Delete, với $n \geq 1$:
5. $\quad$ đặt $x = A[n]$ và $n = n - 1$
6. $\quad$ nếu $4n < c$: chép $A[1..n]$ sang một khối mới có kích thước $\lfloor c/2 \rfloor$, và đặt $c$ bằng kích thước đó
7. $\quad$ trả về $x$
:::

Sức chứa luôn là 0 hoặc một lũy thừa của 2. Đây là phép thêm viết bằng Go:

```go file=examples/D12/amortized/array.go region=append
if d.n == len(d.block) { // full: move to a block twice as large
    d.move(max(1, 2*len(d.block)))
}
d.block[d.n] = x
d.n++
d.Steps++
```

::: theorem thm:amz-dynamic-array (Các phép thêm vào một mảng động)
Bắt đầu với một mảng động rỗng. Khi đó $n$ phép thêm tốn ít hơn $3n$ bước.
:::

::: proof
Khi chỉ có các phép thêm, sức chứa sau $i$ phép thêm là lũy thừa nhỏ nhất của 2 mà ít nhất bằng $i$. Vậy phép thêm thứ $i$ gặp khối đầy đúng khi $i - 1$ bằng 0 hoặc là một lũy thừa của 2, và khi đó nó chép $i - 1$ phần tử. Các lần chép của $n$ phép thêm tốn
$$ \sum_{0 \le j \le \log_2 (n-1)} 2^j = 2^{\lfloor \log_2 (n - 1) \rfloor + 1} - 1 < 2(n - 1) $$
bước với $n \geq 2$, và 0 bước với $n = 1$. Các lần ghi tốn $n$ bước. Tổng nhỏ hơn $3n$.
:::

::: lean thm:amz-dynamic-array
:::

@fig:amz-opening đã cho thấy 64 phép thêm: tổng là 127 bước, và trung bình của $i$ chi phí đầu tiên nhiều nhất là $32/11 \approx 2.91$, tại $i = 33$. Cận 3 không cần đến hệ số nhân đôi 2. Một hệ số $g > 1$ cho cận $(2g - 1)/(g - 1)$, như @exr:amz-growth-three-halves và @exr:amz-growth-compute chỉ ra. Các phép xóa cần cẩn thận hơn, và @sec:amz-potential xử lý chúng.

::: check chk:amz-aggregate
1. Các phép tăng từ 0 lên 100 lật tất cả bao nhiêu bit? Hãy dùng $100 = 1100100_2$.
2. Một dãy gồm 6 lần đẩy vào, một multipop(4), 3 lần đẩy vào và một multipop(10). Chi phí của nó là bao nhiêu, và cận của @ex:amz-multipop là bao nhiêu?
3. Sau 100 phép thêm vào một mảng động rỗng, sức chứa là bao nhiêu, và bao nhiêu phần tử đã được chép?
:::
