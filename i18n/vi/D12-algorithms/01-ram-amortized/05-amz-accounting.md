---
title: "Phương pháp kế toán"
source: content/D12-algorithms/01-ram-amortized/05-amz-accounting.md
source_hash: "ad7f753e"
translator: agent
reviewed_by: ""
---

Một cửa hàng bán một dịch vụ giá 3 đồng xu mà nó tốn 1 đồng để cung cấp, và nó để dành 2 đồng còn lại. Thỉnh thoảng một hóa đơn lớn tới, và tiền để dành trả hóa đơn đó. Nếu tiền để dành không bao giờ cạn thì tính tổng lại, cửa hàng không bao giờ trả hơn 3 đồng cho mỗi lần bán. Mảng động của @sec:amz-aggregate hoạt động theo cùng cách: phần lớn các phép thêm tốn 1, và các lần chép hiếm hoi được trả từ tiền để dành.

## Tín dụng

**Phương pháp kế toán** tính cho mỗi thao tác một chi phí khấu hao $\hat{c}_i$, có thể khác với chi phí thực $c_i$ của nó. Khi $\hat{c}_i > c_i$, phần chênh lệch được cất làm tín dụng trong cấu trúc dữ liệu, thường là trên một số phần tử. Khi $\hat{c}_i < c_i$, tín dụng đã cất trả phần chênh lệch. Quy tắc là tín dụng đã cất không bao giờ âm. Tín dụng cất được sau $m$ thao tác là $\sum_{i \le m} (\hat{c}_i - c_i) \geq 0$, nên các $\hat{c}_i$ là các chi phí khấu hao theo nghĩa của @def:amz-amortized-cost.

Phương pháp này cần một cách chọn mức tính tốt và một bất biến về tín dụng đã cất để chỉ ra rằng chúng đủ. Nó có thể tính các mức khác nhau cho các loại thao tác khác nhau, điều mà phân tích gộp không làm được.

## Mảng động với ba tín dụng

Tính 3 tín dụng cho mỗi phép thêm. Một tín dụng trả cho việc ghi phần tử mới, và hai tín dụng còn lại được để dành. Bất biến là tín dụng để dành ít nhất bằng $2n - c$, với $n$ phần tử và sức chứa $c$.

Bất biến đúng lúc bắt đầu, khi $n = c = 0$. Một phép thêm vào một khối chưa đầy cộng 2 vào tiền để dành và cộng 2 vào $2n - c$. Một phép thêm vào một khối đầy có $n = c$, nên tiền để dành ít nhất là $2c - c = c$, và chúng trả cho $c$ lần chép. Sau phép thêm, $n = c + 1$ và sức chứa là $2c$, nên bất biến cần $2(c+1) - 2c = 2$ tín dụng, và phép thêm để dành đúng 2. Với $c = 0$, nó cần 1. Vậy tín dụng không bao giờ cạn, và $n$ phép thêm tốn nhiều nhất $3n$ bước. Đây lại là @thm:amz-dynamic-array, mà không cần tổng các lũy thừa của 2.

## Một hàng đợi làm từ hai ngăn xếp

Một hàng đợi trả về các phần tử của nó theo thứ tự chúng đến, vào trước thì ra trước. Nhiều hệ thống chỉ cho các ngăn xếp, trả về phần tử cuối cùng trước tiên. Hai ngăn xếp làm thành một hàng đợi. Các phần tử mới đi vào ngăn xếp vào. Để lấy một phần tử ở đầu hàng, hãy dùng ngăn xếp ra, và khi nó rỗng, chuyển ngăn xếp vào sang nó từng phần tử một. Phép chuyển này đảo ngược thứ tự, nên phần tử cũ nhất lên đỉnh của ngăn xếp ra, như @fig:amz-two-stacks cho thấy.

::: algorithm alg:amz-two-stack-queue (Hàng đợi từ hai ngăn xếp)
Đầu vào: hai ngăn xếp $\mathit{In}$ và $\mathit{Out}$, cả hai đều rỗng lúc bắt đầu.

1. Enqueue($x$): đẩy $x$ vào $\mathit{In}$
2. Dequeue:
3. $\quad$ nếu $\mathit{Out}$ rỗng: chừng nào $\mathit{In}$ khác rỗng, lấy một phần tử ra khỏi $\mathit{In}$ và đẩy nó vào $\mathit{Out}$
4. $\quad$ nếu $\mathit{Out}$ rỗng: trả về “rỗng”
5. $\quad$ lấy một phần tử ra khỏi $\mathit{Out}$ và trả về nó
:::

::: figure fig:amz-two-stacks {fig=d12-amz-two-stacks width=0.9}
Một phép dequeue sau các phép enqueue 1, 2, 3 và 4. Ngăn xếp ra rỗng, nên bốn phần tử chuyển từ ngăn xếp vào sang ngăn xếp ra, làm đảo ngược thứ tự của chúng. Rồi phép lấy ra trả về 1, phần tử cũ nhất. Phép dequeue này tốn 9 lần đẩy vào và lấy ra, và ba phép tiếp theo mỗi phép tốn 1.
:::

Trong Go, phép dequeue đếm mỗi lần đẩy vào và mỗi lần lấy ra là một bước:

```go file=examples/D12/amortized/queue.go region=dequeue
if len(q.out) == 0 { // move the in-stack onto the out-stack
    for len(q.in) > 0 {
        x := q.in[len(q.in)-1]
        q.in = q.in[:len(q.in)-1]
        q.out = append(q.out, x)
        q.Steps += 2 // one pop and one push
    }
}
if len(q.out) == 0 {
    return 0, false
}
x := q.out[len(q.out)-1]
q.out = q.out[:len(q.out)-1]
q.Steps++
```

::: proposition prop:amz-two-stack-queue (Một hàng đợi từ hai ngăn xếp)
@alg:amz-two-stack-queue trả về các phần tử theo thứ tự các phép enqueue của chúng. Bắt đầu từ các ngăn xếp rỗng, một dãy gồm $e$ phép enqueue và $d$ phép dequeue tốn nhiều nhất $3e + d$ lần đẩy vào và lấy ra, nên $m$ thao tác tốn nhiều nhất $3m$.
:::

::: proof
Tính đúng. Bất biến là: các phần tử của hàng đợi, từ cũ nhất đến mới nhất, là các phần tử của $\mathit{Out}$ từ đỉnh xuống, tiếp theo là các phần tử của $\mathit{In}$ từ đáy lên. Bất biến đúng với các ngăn xếp rỗng. Một phép enqueue đặt phần tử mới nhất lên đỉnh của $\mathit{In}$, ở cuối thứ tự. Phép chuyển ở dòng 3 chỉ xảy ra khi $\mathit{Out}$ rỗng, và nó đặt phần tử ở đáy của $\mathit{In}$ lên đỉnh của $\mathit{Out}$, nên nó giữ thứ tự. Rồi dòng 5 lấy ra phần tử cũ nhất.

Chi phí. Tính 3 cho mỗi phép enqueue và 1 cho mỗi phép dequeue. Một phép enqueue trả 1 cho lần đẩy vào của nó và để lại 2 tín dụng trên phần tử mới. Một phần tử được chuyển tốn một lần lấy ra khỏi $\mathit{In}$ và một lần đẩy vào $\mathit{Out}$, được trả bằng 2 tín dụng của nó. Lần lấy ra ở dòng 5 được trả bằng mức tính của phép dequeue. Vậy bất biến “mỗi phần tử trên $\mathit{In}$ giữ 2 tín dụng” luôn đúng, và tín dụng không bao giờ âm.
:::

::: lean prop:amz-two-stack-queue
:::

Phép thử của gói chạy $10^5$ thao tác ngẫu nhiên trên hàng đợi Go và trên một slice Go dùng làm hàng đợi. Nó kiểm tra rằng cả hai cho cùng các phần tử, và rằng chi phí vẫn dưới $3m$.

::: check chk:amz-accounting
1. Trong mảng động, vì sao các phép thêm vào một khối chưa đầy để dành 2 tín dụng mà không phải 1?
2. Enqueue 1, 2, 3, dequeue hai lần, enqueue 4 và 5, và dequeue ba lần. Hãy cho các ngăn xếp sau mỗi thao tác và tổng chi phí.
3. Trong @alg:amz-two-stack-queue, điều gì sai nếu dòng 3 chuyển ngăn xếp vào cả khi $\mathit{Out}$ khác rỗng?
:::
