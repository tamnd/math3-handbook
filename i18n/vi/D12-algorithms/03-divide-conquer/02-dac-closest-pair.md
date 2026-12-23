---
title: "Cặp điểm gần nhất"
source: content/D12-algorithms/03-divide-conquer/02-dac-closest-pair.md
source_hash: "159c9c6a"
translator: agent
reviewed_by: ""
---

Một kiểm soát viên không lưu theo dõi $n$ máy bay trên một bản đồ và muốn tìm hai chiếc gần nhau nhất. Kiểm tra mọi $\binom{n}{2}$ cặp cần $\Theta(n^2)$ bước. Chia để trị tìm ra cặp đó trong $O(n \log n)$ bước. Bước kết hợp là phần thú vị của phương pháp, và một lập luận hình học nhỏ chặn chi phí của nó.

## Bài toán

::: definition def:dac-closest-pair (Bài toán cặp điểm gần nhất)
**Bài toán cặp điểm gần nhất** là: cho $n \ge 2$ điểm $p_1, \dots, p_n$ trong mặt phẳng, tìm khoảng cách nhỏ nhất $\delta = \min_{i < j} |p_i - p_j|$ và một cặp đạt khoảng cách đó.
:::

::: lean def:dac-closest-pair
:::

Các điểm có thể lặp lại, và khi đó $\delta = 0$. Ở đây mỗi bước của máy RAM theo từ xử lý một tọa độ thực. Thuật toán sắp xếp các điểm theo $x$ một lần, trước lời gọi đầu tiên. Sau đó mỗi lời gọi nhận các điểm của nó đã sắp xếp theo $x$, và trả chúng về đã sắp xếp theo $y$, như sắp xếp trộn làm.

Giả sử $n$ điểm của một lời gọi đã được sắp xếp theo $x$. Đặt $m = \lfloor n/2 \rfloor$ điểm đầu tiên vào nửa trái $P_L$ và các điểm còn lại vào nửa phải $P_R$, và gọi $x_m$ là $x$ của điểm đầu tiên của $P_R$. Mỗi điểm của $P_L$ có $x \le x_m$, và mỗi điểm của $P_R$ có $x \ge x_m$. Hai lời gọi cho các khoảng cách nhỏ nhất $\delta_L$ trong $P_L$ và $\delta_R$ trong $P_R$. Đặt $\delta = \min(\delta_L, \delta_R)$. Một cặp có khoảng cách nhỏ hơn $\delta$ phải có mỗi nửa một điểm. Khi đó cả hai điểm của nó nằm trong dải $|x - x_m| < \delta$, vì các $x$ của chúng chênh nhau ít hơn $\delta$ và nằm ở hai phía của $x_m$. @fig:dac-closest-pair cho thấy dải này.

::: figure fig:dac-closest-pair {fig=d12-dac-closest-pair width=0.85}
Phép tách 24 điểm tại đường nét đứt $x = x_m$, với các khoảng cách nhỏ nhất $\delta_L$ và $\delta_R$ bên trong các nửa. Dải được tô bóng có độ rộng $2\delta$ chứa mọi cặp có thể gần hơn. Phía trên một điểm $p$ của dải, hình chữ nhật có chiều cao $\delta$ chia thành tám hình vuông cạnh $\delta/2$, và mỗi hình vuông chứa nhiều nhất một điểm.
:::

Trong trường hợp xấu nhất, dải chứa cả $n$ điểm, nên việc kiểm tra mọi cặp của nó lại cần $\Theta(n^2)$ bước. Mệnh đề tiếp theo loại bỏ phần lớn các phép kiểm tra này.

::: proposition prop:dac-strip (Bảy điểm trong dải) {lean="none: chứng minh xếp các điểm vào các hình vuông của dải, và chứng minh này dài"}
Giả sử các điểm của dải đã được sắp xếp theo $y$, và gọi $p$ là một trong số chúng. Có nhiều nhất bảy điểm đứng sau $p$ theo thứ tự này có $y$ nhỏ hơn $y_p + \delta$.
:::

::: proof
Một điểm $q$ như vậy nằm trong hình chữ nhật $[x_m - \delta, x_m + \delta] \times [y_p, y_p + \delta]$. Chia phần trái $[x_m - \delta, x_m] \times [y_p, y_p + \delta]$ thành bốn hình vuông đóng cạnh $\delta/2$. Hai điểm trong cùng một hình vuông cách nhau nhiều nhất $\delta/\sqrt2 < \delta$, còn hai điểm của $P_L$ cách nhau ít nhất $\delta_L \ge \delta$. Vậy mỗi hình vuông chứa nhiều nhất một điểm của $P_L$, và phần trái chứa nhiều nhất bốn điểm của $P_L$. Tương tự, phần phải chứa nhiều nhất bốn điểm của $P_R$. Một điểm của $P_L$ trong hình chữ nhật có $x \le x_m$, nên nó nằm trong phần trái, và một điểm của $P_R$ nằm trong phần phải. Vậy hình chữ nhật chứa nhiều nhất tám điểm của dải, và $p$ là một trong số đó.
:::

::: algorithm alg:dac-closest-pair (Cặp điểm gần nhất)
1. cho $n \ge 2$ điểm đã sắp xếp theo $x$; thuật toán trả về $\delta$ và để lại các điểm đã sắp xếp theo $y$
2. nếu $n \le 3$, kiểm tra mọi cặp, sắp xếp các điểm theo $y$ và trả về khoảng cách nhỏ nhất
3. đặt $m = \lfloor n/2 \rfloor$ và gọi $x_m$ là $x$ của điểm $m + 1$
4. đặt $\delta = \min(\delta_L, \delta_R)$, với các lời gọi trên các điểm $1, \dots, m$ và $m + 1, \dots, n$
5. trộn hai nửa theo $y$, như trong sắp xếp trộn
6. gọi $s_1, \dots, s_t$ là các điểm có $|x - x_m| < \delta$, theo thứ tự của $y$
7. với $i = 1$ tới $t$
8. | với $j = i + 1, i + 2, \dots$ chừng nào $j \le t$ và $y(s_j) - y(s_i) < \delta$
9. | | đặt $\delta = \min(\delta, |s_i - s_j|)$
10. trả về $\delta$
:::

Hàm Go `ClosestPair` của `examples/D12/divide` sắp xếp các điểm theo $x$ và gọi `closest`, hàm này làm theo thuật toán:

```go file=examples/D12/divide/closest.go region=closest-pair
func closest(p []Point) float64 {
    n := len(p)
    if n <= 3 {
        d := BruteClosest(p)
        slices.SortFunc(p, byY)
        return d
    }
    m := n / 2
    xm := p[m].X
    d := min(closest(p[:m]), closest(p[m:]))
    merged := make([]Point, 0, n)
    i, j := 0, m
    for i < m || j < n {
        if j == n || (i < m && p[i].Y <= p[j].Y) {
            merged = append(merged, p[i])
            i++
        } else {
            merged = append(merged, p[j])
            j++
        }
    }
    copy(p, merged)
    strip := merged[:0]
    for _, q := range p {
        if math.Abs(q.X-xm) < d {
            strip = append(strip, q)
        }
    }
    for i := range strip {
        // at most seven later points of the strip are closer than d in y
        for j := i + 1; j < len(strip) && strip[j].Y-strip[i].Y < d; j++ {
            d = min(d, Dist(strip[i], strip[j]))
        }
    }
    return d
}
```

::: theorem thm:dac-closest-pair (Cặp điểm gần nhất trong $O(n \log n)$) {lean="none: chứng minh cần cận cho số điểm trong dải, mà thư viện này chưa phát biểu"}
@alg:dac-closest-pair, sau một lần sắp xếp theo $x$, trả về khoảng cách nhỏ nhất của $n \ge 2$ điểm trong $O(n \log n)$ bước.
:::

::: proof
Tính đúng được chứng minh bằng quy nạp mạnh theo $n$. Với $n \le 3$, dòng 2 kiểm tra mọi cặp. Ngược lại, gọi $p$ và $q$ là một cặp gần nhất, với $q$ đứng sau $p$ theo thứ tự của $y$. Nếu cả hai nằm trong cùng một nửa, lời gọi trên nửa đó tìm ra khoảng cách của chúng. Ngược lại, hoặc $|p - q| \ge \delta$, và $\delta$ đã đúng, hoặc $|p - q| < \delta$, và cả hai điểm nằm trong dải. Khi đó $y(q) - y(p) \le |p - q|$, và giá trị này vẫn nhỏ hơn $\delta$ hiện tại cho đến khi dòng 9 tới cặp này, vì $\delta$ chỉ giảm tới các giá trị ít nhất là $|p - q|$. Vậy vòng lặp của dòng 8 tới được $q$, và dòng 9 tìm ra $|p - q|$.

Về chi phí, theo @prop:dac-strip, dòng 8 kiểm tra nhiều nhất bảy điểm $s_j$ với mỗi $s_i$. Vậy các dòng 5 đến 9 cần $O(n)$ bước, và $T(n) = T(\lfloor n/2 \rfloor) + T(\lceil n/2 \rceil) + O(n)$. Đây là hệ thức truy hồi của sắp xếp trộn, nên $T(n) = O(n \log n)$, và lần sắp xếp đầu tiên theo $x$ cũng cần $O(n \log n)$ bước.
:::

Cận bảy là lỏng. Một cách đếm tinh hơn trên hình chữ nhật cho thấy cần kiểm tra ít điểm hơn, nhưng mỗi hằng số đều cho $O(n)$ bước cho dải. Phép kiểm thử trong gói Go so sánh `ClosestPair` với việc kiểm tra mọi cặp trên 2,000 điểm ngẫu nhiên trong mỗi lần thử trong 20 lần thử, và trong một nửa số lần thử, nhiều điểm có chung một $x$.

::: check chk:dac-closest-pair
1. Tại sao thuật toán trả về các điểm đã sắp xếp theo $y$, mà không sắp xếp dải trong mỗi lời gọi?
2. Các điểm là $(0, 0)$, $(1, 0)$, $(3, 0)$, $(3, 1)$. $x_m$, $\delta_L$, $\delta_R$ và dải là gì?
3. Hai điểm của dải nằm cùng một phía của $x_m$ có thể gần nhau hơn $\delta$ không?
:::
