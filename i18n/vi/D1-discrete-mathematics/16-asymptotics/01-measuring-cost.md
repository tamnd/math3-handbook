---
title: Cách đo chi phí
source: content/D1-discrete-mathematics/16-asymptotics/01-measuring-cost.md
source_hash: "1d11d47c"
translator: agent
reviewed_by: ""
---

Một thuật toán là một danh sách hữu hạn các chỉ thị biến một đầu vào thành một đầu ra. Các Chương 10 đến 13 đã đưa ra một vài thuật toán: tìm kiếm theo chiều rộng, thuật toán Kruskal, tô màu tham lam. Để so sánh hai thuật toán cho cùng một nhiệm vụ, ta cần một thước đo chi phí của chúng không phụ thuộc vào máy tính hay vào ngôn ngữ lập trình. Mục này thiết lập một thước đo như vậy.

## Các bước

Ta đếm các bước trên một mô hình máy tính đơn giản. Máy có một bộ nhớ gồm các ô được đánh số, và mỗi ô chứa một số nguyên có kích thước vừa phải. Một *bước* là một phép toán số học (cộng, trừ, nhân hoặc chia) trên hai số nguyên trong các ô, một phép so sánh hai số nguyên như vậy, việc đọc hoặc ghi một ô, hoặc một lệnh nhảy tới một chỉ thị khác. Một máy tính thật thực hiện mỗi phép toán này trong không quá một thời gian cố định, ngày nay là vài nano giây. Vì vậy thời gian của một chương trình không quá một hằng số nhân với số bước của nó, và hằng số này phụ thuộc vào máy nhưng không phụ thuộc vào đầu vào.

Ta cũng không đếm các bước một cách chính xác. Một dòng chương trình như `a[j] = a[j-1]` mất vài bước, và con số chính xác phụ thuộc vào cách dịch sang các chỉ thị máy. Ta đếm một đơn vị cho mỗi lần đi qua một dòng như vậy, hoặc ta chỉ đếm một loại phép toán, chẳng hạn các phép so sánh giữa các phần tử của đầu vào. Mục 2 làm rõ vì sao những cách đếm như vậy chỉ mất đi một thừa số hằng.

Chi phí phụ thuộc vào đầu vào. Các đầu vào lớn hơn tốn kém hơn, nên ta đo chi phí như một hàm của một kích thước $n$ của đầu vào: độ dài của một danh sách, hoặc số đỉnh và số cạnh của một đồ thị. Các đầu vào cùng một kích thước vẫn có thể có chi phí khác nhau, và ta lấy đầu vào tệ nhất.

::: definition def:running-time (Thời gian chạy)
Cho $A$ là một thuật toán, và cho mỗi đầu vào của $A$ có một kích thước, là một số tự nhiên. **Thời gian chạy** của $A$ là hàm $T_A$ với
$$ T_A(n) = \max \{ \text{số bước của } A \text{ trên } x : x \text{ là một đầu vào kích thước } n \} . $$
:::

Đây là thời gian chạy trong trường hợp xấu nhất. Trường hợp xấu nhất là một sự bảo đảm: không đầu vào nào có kích thước $n$ tốn kém hơn. Chi phí trong trường hợp tốt nhất dùng giá trị nhỏ nhất thay vào đó, và nó hiếm khi hữu ích. Chi phí trung bình cần một xác suất trên các đầu vào kích thước $n$, và nó là kỳ vọng của số bước, như trong Chương 15. Mục 4 tính một giá trị trung bình như vậy cho sắp xếp chèn.

::: example ex:asy-linear-search (Tìm kiếm tuyến tính)
Để tìm một số $x$ trong một danh sách $a_0, a_1, \dots, a_{n-1}$, hãy so sánh $x$ với $a_0$, rồi với $a_1$, và cứ thế, cho đến khi bạn tìm thấy $x$ hoặc đi đến cuối. Nếu $x$ không có trong danh sách, việc này mất $n$ phép so sánh, nên trường hợp xấu nhất là $n$ phép so sánh. Nếu $x$ có trong danh sách tại một vị trí $i$ được chọn ngẫu nhiên đều, số phép so sánh là $i + 1$, với kỳ vọng
$$ \frac{1}{n} \sum_{i=0}^{n-1} (i + 1) = \frac{n + 1}{2} . $$
:::

::: example ex:asy-bfs-cost (Tìm kiếm theo chiều rộng)
Tìm kiếm theo chiều rộng (@alg:bfs) trên một đồ thị có $n$ đỉnh và $m$ cạnh, lưu dưới dạng danh sách kề, đưa mỗi đỉnh vào hàng đợi nhiều nhất một lần và lấy nó ra nhiều nhất một lần. Khi lấy ra một đỉnh $u$, nó đọc danh sách các láng giềng của $u$, danh sách này có $\deg(u)$ mục. Vậy số lần đi qua vòng lặp trong không quá $\sum_u \deg(u) = 2m$, theo bổ đề bắt tay (@thm:handshake). Mỗi lần đi qua và mỗi đỉnh tốn một số bước bị chặn, nên thời gian chạy không quá $c (n + m)$ với một hằng số $c$.
:::

## Tìm kiếm nhị phân

Nếu danh sách đã được sắp xếp, ta có thể làm tốt hơn nhiều so với tìm kiếm tuyến tính. So sánh $x$ với phần tử ở giữa. Nếu $x$ lớn hơn, thì $x$ chỉ có thể nằm ở nửa bên phải, và ngược lại thì chỉ ở nửa bên trái. Một phép so sánh chia đôi phần danh sách còn phải tìm.

::: algorithm alg:binary-search (Tìm kiếm nhị phân)
Đầu vào: các số $a_0 \le a_1 \le \dots \le a_{n-1}$ và một số $x$.

1. đặt $\mathit{lo} = 0$ và $\mathit{hi} = n$
2. chừng nào $\mathit{lo} < \mathit{hi}$:
3. $\quad$ đặt $\mathit{mid} = \mathit{lo} + \lfloor (\mathit{hi} - \mathit{lo})/2 \rfloor$
4. $\quad$ nếu $a_{\mathit{mid}} = x$: trả về $\mathit{mid}$
5. $\quad$ nếu $a_{\mathit{mid}} < x$: đặt $\mathit{lo} = \mathit{mid} + 1$; ngược lại đặt $\mathit{hi} = \mathit{mid}$
6. trả về “không tìm thấy”
:::

Các vị trí $i$ với $\mathit{lo} \le i < \mathit{hi}$ tạo thành khoảng còn phải tìm. @fig:binary-search cho thấy một lần tìm kiếm trong một danh sách 16 số. Hàm `Search` của `examples/D1/binsearch` thực hiện cùng các bước đó và đếm số vòng:

```go file=examples/D1/binsearch/binsearch.go region=search
lo, hi := 0, len(a) // invariant: if x is in a, then x is in a[lo:hi]
for lo < hi {
    rounds++
    mid := lo + (hi-lo)/2
    switch {
    case a[mid] == x:
        return mid, rounds
    case a[mid] < x:
        lo = mid + 1 // x is not in a[lo:mid+1]
    default:
        hi = mid // x is not in a[mid:hi]
    }
}
```

::: figure fig:binary-search {fig=d1-binary-search width=1.0}
Tìm kiếm nhị phân cho $x = 37$ trong một danh sách đã sắp xếp gồm 16 số. Mỗi hàng cho thấy khoảng từ $\mathit{lo}$ đến $\mathit{hi} - 1$ còn phải tìm, và vòng tròn đánh dấu phần tử ở giữa. Việc tìm kiếm so sánh $x$ với 29, 50, 41 và 37, và tìm thấy $x$ ở vòng thứ tư. Mỗi vòng giảm khoảng đi ít nhất một nửa.
:::

Vì sao tìm kiếm nhị phân đúng? Các chú thích trong mã phát biểu một tính chất mà vòng lặp giữ nguyên. Một tính chất như vậy là công cụ chính để chứng minh rằng một vòng lặp làm đúng việc nó phải làm.

::: definition def:loop-invariant (Bất biến vòng lặp)
Một **bất biến vòng lặp** của một vòng lặp là một mệnh đề về các biến của thuật toán có hai tính chất. Nó đúng khi vòng lặp bắt đầu. Nếu nó đúng trước một lần đi qua vòng lặp, thì nó đúng sau lần đi qua đó.
:::

Bằng quy nạp theo số lần đi qua, một bất biến vòng lặp đúng sau mọi lần đi qua, và do đó nó đúng khi vòng lặp dừng. Để chứng minh một vòng lặp đúng, ta chọn một bất biến mà, cùng với điều kiện làm vòng lặp dừng, cho kết quả ta muốn.

::: proposition prop:asy-binary-search (Tìm kiếm nhị phân đúng và nhanh)
Trên một danh sách đã sắp xếp có độ dài $n \ge 1$, tìm kiếm nhị phân trả về một vị trí của $x$ nếu $x$ có trong danh sách, và trả về “không tìm thấy” nếu ngược lại. Nó thực hiện nhiều nhất $\lfloor \log_2 n \rfloor + 1$ vòng.
:::

::: proof
Bất biến là: nếu $x$ có trong danh sách, thì $x = a_i$ với một $i$ nào đó thỏa $\mathit{lo} \le i < \mathit{hi}$. Nó đúng lúc bắt đầu, với $\mathit{lo} = 0$ và $\mathit{hi} = n$. Giả sử nó đúng trước một vòng không trả về. Nếu $a_{\mathit{mid}} < x$, thì $a_i \le a_{\mathit{mid}} < x$ với mọi $i \le \mathit{mid}$, vì danh sách đã được sắp xếp. Vậy $x$ không nằm ở vị trí nào cho đến $\mathit{mid}$, và khoảng mới từ $\mathit{mid} + 1$ đến $\mathit{hi}$ vẫn chứa mọi vị trí của $x$. Nếu $a_{\mathit{mid}} > x$, thì theo cách tương tự, $x$ không nằm ở vị trí nào từ $\mathit{mid}$ trở đi, và việc đặt $\mathit{hi} = \mathit{mid}$ giữ nguyên bất biến.

Thuật toán chỉ trả về $\mathit{mid}$ khi $a_{\mathit{mid}} = x$, nên một vị trí được trả về là đúng. Nếu vòng lặp dừng, thì $\mathit{lo} \ge \mathit{hi}$, không vị trí $i$ nào thỏa $\mathit{lo} \le i < \mathit{hi}$, và bất biến nói rằng $x$ không có trong danh sách.

Bây giờ ta đếm số vòng. Gọi $L = \mathit{hi} - \mathit{lo}$ là độ dài của khoảng trước một vòng, và đặt $h = \lfloor L/2 \rfloor$, để $\mathit{mid} = \mathit{lo} + h$. Phần bên trái có độ dài $h$, và phần bên phải có độ dài $L - h - 1 \le h$. Vậy sau vòng đó, độ dài không quá $\lfloor L/2 \rfloor$. Sau $k$ vòng, độ dài không quá $\lfloor n / 2^k \rfloor$, vì $\lfloor \lfloor m/2 \rfloor / 2 \rfloor = \lfloor m/4 \rfloor$, và cứ thế. Đặt $k = \lfloor \log_2 n \rfloor + 1$. Khi đó $2^k > n$, nên sau $k$ vòng độ dài bằng 0, và vòng lặp dừng nếu nó chưa trả về trước đó.
:::

::: lean prop:asy-binary-search
:::

Với một danh sách đã sắp xếp gồm một triệu cái tên, tìm kiếm nhị phân cần nhiều nhất $\lfloor \log_2 10^6 \rfloor + 1 = 20$ phép so sánh, còn tìm kiếm tuyến tính có thể cần một triệu. Trong @exr:asy-binary-cost, bạn chỉ ra rằng một số lần tìm kiếm cần đủ cả $\lfloor \log_2 n \rfloor + 1$ vòng.

::: pitfall pit:asy-mid-overflow (Tính phần tử ở giữa)
Dòng 3 tính $\mathit{lo} + \lfloor (\mathit{hi} - \mathit{lo})/2 \rfloor$ chứ không phải $\lfloor (\mathit{lo} + \mathit{hi})/2 \rfloor$. Trong toán học, hai biểu thức này bằng nhau. Trong một chương trình với các số nguyên có kích thước cố định, tổng $\mathit{lo} + \mathit{hi}$ có thể vượt quá số nguyên lớn nhất khi danh sách dài, còn $\mathit{hi} - \mathit{lo}$ thì không. Lỗi này đã tồn tại trong các thư viện được dùng rộng rãi suốt nhiều năm.
:::

## Bước và giây

Một số đếm các bước dự đoán thời gian tăng như thế nào, nhưng không dự đoán bản thân thời gian. Thừa số hằng giữa số bước và số giây phụ thuộc vào máy, vào trình biên dịch và vào bộ nhớ. Mục 4 đo thời gian chạy của hai chương trình Go và so sánh các số đo với các số đếm. Với các đầu vào lớn, tốc độ tăng của số đếm quyết định thuật toán nào nhanh hơn, và các Mục 2 và 3 đưa ra các công cụ để so sánh tốc độ tăng.

::: check chk:asy-cost
1. Tìm kiếm tuyến tính thực hiện bao nhiêu phép so sánh trong trường hợp tốt nhất? Trong trường hợp xấu nhất khi $x$ có trong danh sách?
2. Chạy tìm kiếm nhị phân cho $x = 40$ trên danh sách của @fig:binary-search. Nó so sánh những phần tử nào với $x$, và nó trả về gì?
3. Trong chứng minh của @prop:asy-binary-search, vì sao phần bên phải của khoảng không bao giờ dài hơn phần bên trái?
:::
