---
title: "Lập luận trao đổi"
source: content/D12-algorithms/07-greedy/02-grd-exchange.md
source_hash: "fd3fdea9"
translator: agent
reviewed_by: ""
---

## Phân hoạch khoảng

Bây giờ giảng đường có nhiều phòng, và mọi yêu cầu đều phải nhận một phòng. Hai yêu cầu trong cùng một phòng phải tương thích. Cần bao nhiêu phòng? Độ sâu của một tập khoảng là số lớn nhất các khoảng cùng chứa một thời điểm. Nếu $d$ khoảng chứa thời điểm $t$, chúng cần $d$ phòng khác nhau, nên cần ít nhất số phòng bằng độ sâu. Các khoảng của @fig:grd-opening có độ sâu 4: các khoảng $3, 5, 6, 7$ đều chứa thời điểm $6.5$. Một quy tắc tham lam đạt cận này.

::: algorithm alg:grd-interval-partitioning (Phân hoạch khoảng)
Đầu vào: các khoảng $[s_1, f_1), \dots, [s_n, f_n)$.

1. sắp xếp các khoảng sao cho $s_1 \le s_2 \le \dots \le s_n$, và cho $H$ là một đống min rỗng các phòng, với khóa là thời điểm kết thúc của khoảng cuối cùng trong phòng
2. với $i = 1, \dots, n$:
3. $\quad$ nếu $H$ không rỗng và khóa nhỏ nhất của nó nhiều nhất là $s_i$: lấy phòng đó ra khỏi $H$, đặt $i$ vào phòng, và chèn phòng lại với khóa $f_i$
4. $\quad$ ngược lại: mở một phòng mới, đặt $i$ vào phòng, và chèn phòng vào $H$ với khóa $f_i$
5. trả về các phòng
:::

::: proposition prop:grd-interval-partitioning (Số phòng bằng độ sâu) {lean="none: chứng minh theo dõi việc gán phòng tham lam theo thứ tự thời điểm bắt đầu, và chứng minh này dài"}
@alg:grd-interval-partitioning cho mỗi khoảng một phòng sao cho các khoảng trong mỗi phòng đôi một tương thích. Số phòng bằng độ sâu $d$, là số nhỏ nhất có thể. Thuật toán chạy trong $O(n \log n)$ bước.
:::

::: proof
Khóa của một phòng là thời điểm kết thúc của khoảng cuối cùng của nó. Ở dòng 3, khoảng mới bắt đầu đúng lúc hoặc sau thời điểm kết thúc này, nên nó tương thích với khoảng cuối cùng của phòng. Các khoảng trước đó của phòng kết thúc còn sớm hơn, vì phòng nhận các khoảng của nó theo thứ tự tăng dần của thời điểm bắt đầu. Vậy mỗi phòng chứa các khoảng tương thích.

Giả sử dòng 4 mở phòng số $k + 1$ cho khoảng $i$. Khi đó cả $k$ phòng đều có khóa lớn hơn $s_i$. Khoảng cuối cùng của mỗi phòng đã bắt đầu đúng lúc hoặc trước $s_i$, theo thứ tự của các thời điểm bắt đầu, và nó kết thúc sau $s_i$. Vậy $k$ khoảng này và khoảng $i$ đều chứa thời điểm $s_i$, và $k + 1 \le d$. Do đó thuật toán mở nhiều nhất $d$ phòng. Mỗi phòng chứa các khoảng tương thích, nên nó chứa nhiều nhất một trong $d$ khoảng chứa một điểm có độ sâu $d$. Do đó có ít nhất $d$ phòng. Phép sắp xếp mất $O(n \log n)$ bước, và mỗi bước của vòng lặp thực hiện $O(1)$ thao tác đống, mỗi thao tác $O(\log n)$ bước (@prop:dst-heap-ops).
:::

@fig:grd-rooms cho thấy bốn phòng cho các khoảng của @fig:grd-opening. Trong hàm Go `Partition`, đống chứa các cặp gồm một thời điểm kết thúc và một số phòng.

::: figure fig:grd-rooms {fig=d12-grd-rooms width=0.95}
Các phòng mà @alg:grd-interval-partitioning cho mười hai khoảng của @fig:grd-opening, mỗi phòng một hàng. Đường nét đứt tại thời điểm $6.5$ gặp bốn khoảng, nên độ sâu là 4, và thuật toán mở bốn phòng.
:::

```go file=examples/D12/greedy/intervals.go region=partition
assign := make([]int, len(iv))
h := &rooms{}
for _, i := range idx { // the intervals by increasing start time
    if h.Len() > 0 && (*h)[0].free <= iv[i].S { // the room that frees first is free
        r := heap.Pop(h).(room)
        assign[i] = r.id
        heap.Push(h, room{iv[i].F, r.id})
    } else { // open a new room
        assign[i] = h.Len()
        heap.Push(h, room{iv[i].F, h.Len()})
    }
}
```

Phân hoạch khoảng là phép tô màu một đồ thị khoảng: các đỉnh là các khoảng, và hai đỉnh kề nhau khi các khoảng chồng lên nhau. Thuật toán là tô màu tham lam (@alg:greedy-coloring) theo thứ tự các thời điểm bắt đầu, và độ sâu là kích thước của clique lớn nhất. Vậy các đồ thị khoảng chỉ cần số màu bằng kích thước clique lớn nhất của chúng.

## Độ trễ

Một máy phải chạy $n$ công việc, từng công việc một và không nghỉ. Công việc $j$ cần thời gian $p_j > 0$ và có hạn chót $d_j$. Một lịch là một thứ tự của các công việc. Lịch bắt đầu tại thời điểm 0, và công việc $j$ kết thúc tại thời điểm $C_j$, tổng các thời gian của các công việc tới và kể cả $j$.

::: definition def:grd-lateness (Độ trễ)
Độ trễ của công việc $j$ trong một lịch là $L_j = \max(0, C_j - d_j)$. Độ trễ lớn nhất của lịch là $L_{\max} = \max_j L_j$. Một cặp công việc là một nghịch thế nếu $i$ chạy trước $j$ nhưng $d_i > d_j$.
:::

::: lean def:grd-lateness
:::

Quy tắc hạn chót sớm nhất trước (EDF) chạy các công việc theo thứ tự tăng dần của hạn chót, và nó bỏ qua các thời gian $p_j$. Nó mất $O(n \log n)$ bước cho phép sắp xếp.

::: algorithm alg:grd-edf (Hạn chót sớm nhất trước)
Đầu vào: các công việc với thời gian $p_j$ và hạn chót $d_j$.

1. sắp xếp các công việc sao cho $d_1 \le d_2 \le \dots \le d_n$
2. chạy các công việc theo thứ tự này từ thời điểm 0, không nghỉ
:::

```go file=examples/D12/greedy/lateness.go region=edf
order := make([]int, len(jobs))
for i := range order {
    order[i] = i
}
slices.SortStableFunc(order, func(a, b int) int { return jobs[a].D - jobs[b].D })
```

Chứng minh rằng EDF tối ưu dùng một phương pháp mới. Lấy một lịch tối ưu bất kỳ. Thay đổi nó, từng bước một, thành lịch tham lam. Mỗi bước đổi chỗ hai công việc, và không bước nào làm lịch tệ hơn. Cuối cùng, lịch tham lam tốt bằng lịch tối ưu. Một chứng minh có dạng này là một **lập luận trao đổi**.

::: theorem thm:grd-lateness (Hạn chót sớm nhất trước là tối ưu) {lean="none: thư viện này có độ trễ và nghịch thế, nhưng không có lập luận đổi chỗ loại bỏ các nghịch thế"}
Lịch của @alg:grd-edf có độ trễ lớn nhất nhỏ nhất trong mọi lịch.
:::

::: proof
Ta cần hai sự kiện. Thứ nhất, mọi lịch không có nghịch thế đều có cùng độ trễ lớn nhất. Các lịch như vậy chỉ khác nhau ở thứ tự của các công việc có hạn chót bằng nhau. Các công việc có cùng một hạn chót $d$ chạy thành một khối, và khối kết thúc tại cùng một thời điểm với mọi thứ tự. Độ trễ lớn nhất trong khối là độ trễ của công việc cuối cùng của nó, $\max(0, C - d)$ với $C$ là thời điểm kết thúc của khối. Vậy $L_{\max}$ là như nhau.

Thứ hai, nếu một lịch có một nghịch thế, nó có một nghịch thế của hai công việc kề nhau. Thật vậy, nếu các hạn chót không giảm ở bước nào giữa $i$ và $j$, thì $d_i \le d_j$. Cho $i$ chạy ngay trước $j$ với $d_i > d_j$, và đổi chỗ chúng. Các công việc khác giữ nguyên thời điểm kết thúc. Công việc $j$ bây giờ kết thúc sớm hơn, nên độ trễ của nó không tăng. Công việc $i$ bây giờ kết thúc tại thời điểm cũ $C_j$, nên độ trễ mới của nó là $\max(0, C_j - d_i) \le \max(0, C_j - d_j)$, độ trễ cũ của $j$. Vậy $L_{\max}$ không tăng, và số nghịch thế giảm đi một.

Bây giờ bắt đầu với một lịch tối ưu và đổi chỗ các nghịch thế kề nhau cho tới khi không còn nghịch thế nào. Việc này mất nhiều nhất $\binom{n}{2}$ lần đổi chỗ, và kết quả vẫn tối ưu. Nó không có nghịch thế, và lịch EDF cũng vậy. Theo sự kiện thứ nhất, hai lịch có cùng độ trễ lớn nhất.
:::

@fig:grd-lateness cho thấy một lần đổi chỗ. Công việc $x$ có hạn chót 6 chạy trước công việc $y$ có hạn chót 4. Sau khi đổi chỗ, $y$ đúng hạn và $x$ kết thúc tại thời điểm kết thúc cũ của $y$, vẫn trong hạn chót của nó.

::: figure fig:grd-lateness {fig=d12-grd-lateness width=0.95}
Các công việc $a$, $x$ và $y$ có các thời gian $1, 3, 2$ và các hạn chót $2, 6, 4$, đánh dấu phía trên mỗi hàng. Trong thứ tự $a, x, y$, cặp $x, y$ là một nghịch thế, và $y$ trễ 2. Sau khi đổi chỗ, thứ tự là $a, y, x$, và không công việc nào trễ.
:::

## Quy tắc Smith

Bây giờ mỗi công việc có một trọng số $w_j > 0$, và mục tiêu là tổng có trọng số nhỏ nhất $\sum_j w_j C_j$ của các thời điểm kết thúc. Khi mọi trọng số bằng 1, đây là thời gian trung bình một công việc chờ kết quả của nó, và công việc ngắn nhất nên chạy trước. Trong trường hợp tổng quát, tỉ số $p_j / w_j$ quyết định.

::: proposition prop:grd-smith (Quy tắc Smith) {lean="none: chứng minh cần một lập luận đổi chỗ trên các lịch có trọng số, mà thư viện này chưa phát biểu"}
Một lịch có tổng có trọng số $\sum_j w_j C_j$ nhỏ nhất khi và chỉ khi nó chạy các công việc theo thứ tự tăng dần của $p_j / w_j$, với thứ tự bất kỳ giữa các công việc có cùng tỉ số.
:::

::: proof
Cho $i$ chạy ngay trước $j$ trong một lịch, và đổi chỗ chúng. Các công việc trước và sau cặp này giữ nguyên thời điểm kết thúc. Thời điểm kết thúc của $i$ tăng thêm $p_j$ và thời điểm kết thúc của $j$ giảm đi $p_i$. Vậy tổng thay đổi một lượng $w_i p_j - w_j p_i$. Lượng này âm khi và chỉ khi $p_i / w_i > p_j / w_j$.

Vậy một lịch tối ưu không có cặp kề nhau nào với $p_i / w_i > p_j / w_j$, và do đó nó chạy các công việc theo thứ tự tăng dần của tỉ số. Hai lịch theo thứ tự này chỉ khác nhau bên trong các khối có cùng tỉ số. Một lần đổi chỗ hai công việc kề nhau có cùng tỉ số không làm thay đổi tổng, và các lần đổi chỗ như vậy biến một thứ tự của một khối thành bất kỳ thứ tự nào khác. Vậy mọi lịch theo thứ tự này có cùng tổng, và khi đó tổng này là nhỏ nhất.
:::

Hàm Go `SmithOrder` so sánh $p_a w_b$ với $p_b w_a$, nên nó không cần phép chia. EDF và quy tắc Smith đều là các lập luận trao đổi trên các cặp kề nhau, nhưng hai quy tắc nhìn vào các dữ liệu khác nhau. EDF bỏ qua các thời gian, và quy tắc Smith bỏ qua các hạn chót. @exr:grd-smith-exchange áp dụng cùng phép đổi chỗ cho các mục tiêu khác.

::: check chk:grd-exchange
1. Tìm độ sâu của $[0, 4)$, $[1, 3)$, $[2, 5)$, $[3, 6)$, $[5, 7)$ và các phòng mà @alg:grd-interval-partitioning cho.
2. Ba công việc có các thời gian $2, 1, 3$ và các hạn chót $4, 2, 3$. Tìm lịch EDF và độ trễ lớn nhất của nó.
3. Hai công việc có $p = 3, w = 1$ và $p = 1, w = 2$. Theo quy tắc Smith, công việc nào chạy trước, và tổng có trọng số là bao nhiêu?
:::
