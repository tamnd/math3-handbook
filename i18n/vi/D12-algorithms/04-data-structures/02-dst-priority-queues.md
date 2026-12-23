---
title: "Hàng đợi ưu tiên"
source: content/D12-algorithms/04-data-structures/02-dst-priority-queues.md
source_hash: "2e0575ac"
translator: agent
reviewed_by: ""
---

Đống nhị phân của Chương 2 là một đống max của các khóa. Với một hàng đợi ưu tiên, ta đảo ngược thứ tự và thêm thao tác DecreaseKey. Khi đó đống cho mỗi thao tác của @def:dst-priority-queue trong $O(\log n)$ bước. Đống nhị thức thêm Union, và đống Fibonacci làm cho DecreaseKey còn rẻ hơn nữa.

## Đống nhị phân với DecreaseKey

Giả sử các phần tử là các số $0, \dots, N - 1$. Một đống min giữ chúng trong một mảng $h_0, \dots, h_{n-1}$ như trong @def:srt-heap, với thứ tự đảo ngược: khóa của mỗi phần tử nhiều nhất bằng các khóa của các con của nó, nên $h_0$ có khóa nhỏ nhất. Để tìm một phần tử, đống giữ một mảng thứ hai: $\mathrm{pos}(v)$ là vị trí $i$ với $h_i = v$. Mỗi lần di chuyển một phần tử trong đống cũng cập nhật $\mathrm{pos}$.

::: algorithm alg:dst-decrease-key (DecreaseKey trong một đống min nhị phân)
Đầu vào: một phần tử $v$ trong đống và một khóa $k \le \kappa(v)$.

1. đặt $\kappa(v) = k$ và $i = \mathrm{pos}(v)$
2. chừng nào $i > 0$ và $\kappa(h_p) > k$, với $p = \lfloor (i - 1)/2 \rfloor$:
3. $\quad$ đặt $h_i = h_p$ và $\mathrm{pos}(h_i) = i$, rồi đặt $i = p$
4. đặt $h_i = v$ và $\mathrm{pos}(v) = i$
:::

Vòng lặp đưa $v$ lên qua mỗi nút cha có khóa lớn hơn. Nó không ghi $v$ ở mỗi mức. Nó đưa nút cha xuống chỗ trống và ghi $v$ một lần ở cuối. Insert($v, k$) đặt $v$ ở vị trí $n$ với khóa $\infty$ và gọi DecreaseKey($v, k$). ExtractMin đưa $h_{n-1}$ về gốc và gọi phép sàng xuống của @alg:srt-sift-down với thứ tự đảo ngược, phép này cập nhật $\mathrm{pos}$ ở mỗi lần đổi chỗ.

```go file=examples/D12/dict/heap.go region=decrease-key
func (q *Heap) DecreaseKey(v, k int) {
    q.key[v] = k
    i := q.pos[v]
    for i > 0 {
        p := (i - 1) / 2
        q.Comparisons++
        if q.key[q.h[p]] <= k {
            break
        }
        q.h[i] = q.h[p] // move the parent down
        q.pos[q.h[i]] = i
        i = p
    }
    q.h[i] = v
    q.pos[v] = i
}
```

::: proposition prop:dst-heap-ops (Chi phí của một đống min nhị phân) {lean="none: thư viện này chưa phát biểu các thao tác của một đống nhị phân như các chương trình có đếm số bước"}
Một đống min nhị phân gồm $n$ phần tử làm Min trong $O(1)$ bước, làm Insert và DecreaseKey với nhiều nhất $\lfloor \log_2 n \rfloor$ phép so sánh khóa, và làm ExtractMin với nhiều nhất $2 \lfloor \log_2 n \rfloor$ phép so sánh. Mỗi thao tác giữ đúng thứ tự đống và mảng $\mathrm{pos}$.
:::

::: proof
Đọc vòng lặp của @alg:dst-decrease-key như thể $v$ ở vị trí $i$. Bất biến có hai phần. Mọi cặp gồm một nút cha và một nút con đều đúng thứ tự, có thể trừ cặp gồm $i$ và nút cha $p$ của nó. Nếu $i > 0$, thì $\kappa(h_p)$ nhiều nhất bằng các khóa của các con của $i$. Lúc bắt đầu, phần thứ nhất đúng, vì một khóa thấp hơn tại $v$ vẫn nhiều nhất bằng các khóa của các con của nó. Phần thứ hai đúng, vì $h_p$ nhiều nhất bằng khóa cũ của $v$, khóa này nhiều nhất bằng các khóa của các con của nó.

Giả sử dòng 3 chạy, vậy $\kappa(h_p) > k$. Phần tử $h_p$ đi xuống $i$, và nó đúng thứ tự với các con của $i$ theo phần thứ hai. Khóa $k$ giờ ở $p$ và nhỏ hơn $\kappa(h_p)$. Vậy $p$ đúng thứ tự với cả hai con của nó, vì con kia của $p$ có khóa ít nhất bằng $\kappa(h_p)$. Nút cha của $p$ nhiều nhất bằng $h_p$ cũ và nhiều nhất bằng con kia của $p$, nên phần thứ hai đúng ở vị trí mới. Khi vòng lặp dừng, $i = 0$ hoặc nút cha của $i$ nhiều nhất bằng $k$, và đống đúng thứ tự. Mỗi lượt đi lên một mức, và đống có chiều cao $\lfloor \log_2 n \rfloor$, nên có nhiều nhất $\lfloor \log_2 n \rfloor$ phép so sánh. Insert làm một DecreaseKey. ExtractMin làm một phép sàng xuống từ gốc, với nhiều nhất 2 phép so sánh ở mỗi mức, như trong @thm:srt-heapsort.
:::

Phép thử của `examples/D12/dict` chạy song song 200000 thao tác ngẫu nhiên trên một đống và trên một map của Go. Sau mỗi thao tác, nó kiểm tra thứ tự đống, mảng `pos` và cận của @prop:dst-heap-ops.

## Thuật toán Dijkstra với một đống

Thuật toán Dijkstra (@alg:dijkstra) tìm các đường đi ngắn nhất từ một đỉnh $s$ trong một đồ thị có $n$ đỉnh, $m$ cạnh và các trọng số $w(e) \ge 0$. Dòng 3 chọn đỉnh $u$ ngoài $F$ có $D(u)$ nhỏ nhất, và dòng 5 hạ $D(v)$. Với một đống min chứa các đỉnh $v \notin F$ có $D(v) < \infty$, lấy $D(v)$ làm khóa, dòng 3 là một lần ExtractMin. Dòng 5 là một lần Insert, nếu $D(v)$ đã là $\infty$, hoặc một lần DecreaseKey. Mỗi đỉnh được lấy ra nhiều nhất một lần, và mỗi cạnh được nới lỏng nhiều nhất hai lần, một lần từ mỗi đầu. Vậy thuật toán gọi ExtractMin nhiều nhất $n$ lần và gọi hai thao tác kia nhiều nhất $2m$ lần, mỗi lần trong $O(\log n)$ bước. Với danh sách các cạnh tại mỗi đỉnh, thuật toán Dijkstra chạy trong $O((n + m) \log n)$ bước, và trong $O(m \log n)$ bước khi mọi đỉnh đều tới được từ $s$. Thay vào đó, việc duyệt mọi đỉnh ở dòng 3 tốn $O(n)$ bước, và tổng cộng $O(n^2)$. Đống nhanh hơn khi $m$ nhỏ hơn nhiều so với $n^2 / \log n$. Hàm Go `Dijkstra` làm theo kế hoạch này, và phép thử của nó so sánh các khoảng cách với khoảng cách của phương pháp chậm của Bellman và Ford trên các đồ thị ngẫu nhiên.

Một đống $d$-phân cho mỗi nút $d$ con, ở các vị trí $di + 1, \dots, di + d$. Chiều cao của nó khoảng $\log_d n$. DecreaseKey tốn $O(\log_d n)$ bước và ExtractMin tốn $O(d \log_d n)$, vì một phép sàng xuống so sánh $d$ con ở mỗi mức. Thuật toán Dijkstra gọi DecreaseKey nhiều hơn nhiều so với ExtractMin khi $m$ lớn hơn nhiều so với $n$, và khi đó một $d$ lớn có lợi (@exr:dst-d-ary).

## Đống nhị thức

Một đống nhị phân không thể trộn hai đống nhanh hơn việc dựng một đống mới gồm mọi khóa, trong $O(n)$ bước. Đống nhị thức, do Vuillemin [@vuillemin1978], làm việc đó trong $O(\log n)$ bước. [Cây nhị thức]{.idx} $B_0$ là một nút. Với $k \ge 1$, cây $B_k$ gồm hai bản sao của $B_{k-1}$, trong đó gốc của một bản sao trở thành con trái nhất của gốc của bản sao kia. Bằng quy nạp theo $k$, cây $B_k$ có $2^k$ nút và chiều cao $k$, và gốc của nó có $k$ con, là gốc của các bản sao của $B_{k-1}, B_{k-2}, \dots, B_0$.

Một **đống nhị thức** gồm $n$ khóa là một danh sách các cây nhị thức, nhiều nhất một $B_k$ cho mỗi $k$, với một khóa tại mỗi nút. Trong mỗi cây, mỗi khóa nhiều nhất bằng các khóa của các con của nó. Cây $B_k$ xuất hiện đúng khi bit có trọng số $2^k$ của $n$ bằng 1. Vậy một đống nhị thức gồm $n \ge 1$ khóa có nhiều nhất $\lfloor \log_2 n \rfloor + 1$ cây, và khóa nhỏ nhất của nó là một trong các gốc của chúng.

Hai bản sao có thứ tự đống của $B_k$ được nối thành một $B_{k+1}$ với một phép so sánh: gốc có khóa lớn hơn trở thành con trái nhất của gốc kia. Phép hợp của hai đống nhị thức đi qua các bậc $k = 0, 1, 2, \dots$ như trong phép cộng hai số trong cơ số 2. Ở bậc $k$ có từ không tới ba cây: một từ mỗi đống và một lượt nhớ từ bậc $k - 1$. Nếu có hai hoặc ba cây, hai trong số chúng được nối thành một lượt nhớ cho bậc $k + 1$, và cây còn lại, nếu có, ở lại bậc $k$.

::: proposition prop:dst-binomial-union (Hợp của các đống nhị thức) {lean="none: thư viện này chưa có đống nhị thức"}
Phép hợp của hai đống nhị thức gồm $n_1$ và $n_2$ khóa cho một đống nhị thức gồm $n_1 + n_2$ khóa trong $O(\log(n_1 + n_2))$ bước. Vậy một đống nhị thức làm Insert, Min và ExtractMin trong $O(\log n)$ bước.
:::

::: proof
Một phép nối giữ thứ tự đống, vì gốc lớn hơn đi xuống dưới gốc nhỏ hơn, và nó làm một $B_{k+1}$ từ hai bản sao của $B_k$. Ở cuối có nhiều nhất một cây của mỗi bậc, và số nút cộng lại bằng $n_1 + n_2$. Mỗi bậc tốn $O(1)$ bước, và bậc lớn nhất nhiều nhất bằng $\log_2(n_1 + n_2)$. Insert là phép hợp với một đống gồm một khóa. Min duyệt nhiều nhất $\lfloor \log_2 n \rfloor + 1$ gốc. ExtractMin bỏ gốc có khóa nhỏ nhất khỏi cây $B_k$ của nó. Các con của gốc đó là gốc của $B_{k-1}, \dots, B_0$, chúng tạo thành một đống nhị thức. Hợp của chúng với phần còn lại của đống tốn $O(\log n)$ bước.
:::

@fig:dst-binomial-heap cho thấy một phép hợp. Đống $H_1$ có $7$ khóa và các cây $B_2, B_1, B_0$, và $H_2$ có $6$ khóa và các cây $B_2, B_1$. Ở bậc 0, cây 41 ở lại. Ở bậc 1, các cây có gốc 28 và 8 được nối thành một $B_2$ có gốc 8, một lượt nhớ. Ở bậc 2 có ba cây. Lượt nhớ ở lại, và các cây có gốc 7 và 3 được nối thành một $B_3$ có gốc 3. Kết quả có $13 = 1101_2$ khóa và các cây $B_3, B_2, B_0$.

::: figure fig:dst-binomial-heap {fig=d12-dst-binomial-heap width=0.9}
Phép hợp của hai đống nhị thức. Ở trên, $H_1$ với các khóa 12, 7, 25, 15, 28, 33, 41 và các cây $B_2, B_1, B_0$, và $H_2$ với các khóa 18, 3, 37, 10, 8, 29 và các cây $B_2, B_1$. Ở dưới, hợp của chúng với 13 khóa và các cây $B_3, B_2, B_0$. Các gốc được tô bóng, và khóa nhỏ nhất 3 nằm ở một gốc.
:::

DecreaseKey trong một đống nhị thức đưa khóa lên trên cây của nó, như trong @alg:dst-decrease-key, trong $O(\log n)$ bước. Fredman và Tarjan làm nó rẻ hơn bằng [đống Fibonacci]{.idx} [@fredman1987]. Nó làm Insert, Min, Union và DecreaseKey trong $O(1)$ bước khấu hao, và ExtractMin trong $O(\log n)$ bước khấu hao. Phép phân tích nó dùng phương pháp thế năng của @thm:amz-potential-method, và các số Fibonacci chặn kích thước các cây của nó. Với một đống Fibonacci, thuật toán Dijkstra gọi ExtractMin $n$ lần và gọi các thao tác rẻ nhiều nhất $2m$ lần, nên nó chạy trong $O(m + n \log n)$ bước [@fredman1987].

::: check chk:dst-priority-queues
1. Một đống min chứa các khóa $2, 5, 3, 9, 6, 4, 8$ theo thứ tự này. Hạ khóa 6 xuống 1 bằng @alg:dst-decrease-key. Cho mảng và số phép so sánh.
2. Một đống nhị thức gồm 100 khóa có bao nhiêu cây, và chúng có bậc nào?
3. Thuật toán Dijkstra chạy với một đống nhị phân trên một đồ thị có $n = 1000$ đỉnh và $m = 5000$ cạnh. Chặn số lần gọi mỗi thao tác của đống.
:::
