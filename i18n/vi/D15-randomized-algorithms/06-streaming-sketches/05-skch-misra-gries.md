---
title: "Các phần tử xuất hiện nhiều, không cần tính ngẫu nhiên"
source: content/D15-randomized-algorithms/06-streaming-sketches/05-skch-misra-gries.md
source_hash: "e5c37a4a"
translator: agent
reviewed_by: ""
---

Cho $0 < \varphi < 1$. Một **phần tử xuất hiện nhiều** của một luồng gồm $N$ phần tử là một phần tử $x$ có $f_x > \varphi N$. Nhiều nhất $\lfloor 1/\varphi \rfloor$ phần tử có thể xuất hiện nhiều, vì các số đếm của chúng cộng lại lớn hơn số các phần tử đó nhân với $\varphi N$. Với $\varphi = 1/2$, một phần tử xuất hiện nhiều là một phần tử đa số. **Bản tóm tắt Misra-Gries** của mục này tìm một danh sách ngắn chứa mọi phần tử xuất hiện nhiều, và nó không dùng một bit ngẫu nhiên nào.

::: algorithm alg:skch-misra-gries (Bản tóm tắt Misra-Gries)
Đầu vào: một số nguyên $k \ge 1$ và một luồng $a_1, \dots, a_N$ các phần tử. Trạng thái là một tập $T$ gồm nhiều nhất $k$ cặp $(x, \hat f_x)$ với $\hat f_x \ge 1$.

1. Bắt đầu với $T$ rỗng.
2. Với mỗi phần tử $x = a_j$:
3. $\quad$ nếu $x$ có một cặp trong $T$, cộng $1$ vào $\hat f_x$;
4. $\quad$ nếu không, và nếu $T$ có ít hơn $k$ cặp, đặt $(x, 1)$ vào $T$;
5. $\quad$ nếu không, giảm mọi $\hat f_y$ trong $T$ đi $1$, và xóa các cặp xuống tới $0$.
6. Khi kết thúc, báo $\hat f_x$ cho các phần tử $x$ trong $T$, và $\hat f_x = 0$ cho mọi phần tử khác.
:::

Bước 5 là một bước giảm. Trong bước này, phần tử vừa đến cũng bị bỏ, nên bước này lấy đi $k + 1$ đơn vị khỏi luồng: một đơn vị từ mỗi bộ đếm trong $k$ bộ đếm, và phần tử mới. Dưới đây là mã, từ gói Go của chương.

```go file=examples/D15/sketch/sketch.go region=misragries
// MisraGries runs the summary with k counters on the stream and returns the counters; an item without a
// counter has the estimate 0. It also returns the number of steps that lower all counters.
func MisraGries(stream []int, k int) (map[int]int64, int) {
    T := map[int]int64{}
    dec := 0
    for _, x := range stream {
        switch {
        case T[x] > 0:
            T[x]++
        case len(T) < k:
            T[x] = 1
        default:
            dec++
            for y := range T {
                T[y]--
                if T[y] == 0 {
                    delete(T, y)
                }
            }
        }
    }
    return T, dec
}
```

::: example ex:skch-misra-gries (Hai bộ đếm trên luồng)
Chạy bản tóm tắt với $k = 2$ trên luồng của @sec:skch-opening. Sau các phần tử $1, \dots, 6$, tức là $\mathtt{abacad}$, trạng thái là $\{(\mathtt{a}, 1)\}$, rồi $\{(\mathtt{a}, 1), (\mathtt{b}, 1)\}$, $\{(\mathtt{a}, 2), (\mathtt{b}, 1)\}$, $\{(\mathtt{a}, 1)\}$, $\{(\mathtt{a}, 2)\}$ và $\{(\mathtt{a}, 2), (\mathtt{d}, 1)\}$. Các phần tử $4$, $7$, $11$, $14$ và $18$ gây ra các bước giảm. Trạng thái cuối cùng là $\{(\mathtt{a}, 4), (\mathtt{e}, 1)\}$. Các bộ đếm của nó cộng lại bằng $5 = 20 - 3 \cdot 5$, vì mỗi bước trong $5$ bước giảm lấy đi $3$ đơn vị. @fig:skch-misra-gries cho thấy các bộ đếm theo thời gian. Ước lượng của $f_{\mathtt{a}} = 9$ là $4$, và $\mathtt{b}$, với $f_{\mathtt{b}} = 4$, nhận ước lượng $0$.
:::

::: figure fig:skch-misra-gries {fig=d15-skch-misra-gries width=0.85}
Lần chạy của @ex:skch-misra-gries với $k = 2$. Trục ngang cho thấy vị trí $j = 1, \dots, 20$ trong luồng, và trục dọc cho thấy các bộ đếm sau phần tử $j$. Đường liền nét là bộ đếm của $\mathtt{a}$, và các chấm cho thấy bộ đếm của cặp thứ hai, được ghi tên phần tử của nó. Các dải màu xám đánh dấu $5$ bước giảm, tại các phần tử $4$, $7$, $11$, $14$ và $18$. Khi kết thúc, $\mathtt{a}$ có $4$ và $\mathtt{e}$ có $1$.
:::

::: proposition prop:skch-misra-gries (Cận Misra-Gries) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Cho $k \ge 1$. Với mọi luồng gồm $N$ phần tử và mọi phần tử $x$, bản tóm tắt của @alg:skch-misra-gries cho
$$
f_x - \frac{N}{k+1} \le \hat f_x \le f_x .
$$
Nói riêng, mọi phần tử có $f_x > N/(k+1)$ đều có một cặp trong $T$ khi kết thúc.
:::

::: proof
Một bộ đếm chỉ tăng ở các bước 3 và 4, khi phần tử của nó đến, nên $\hat f_x \le f_x$.

Cho $D$ là số bước giảm. Các bộ đếm bắt đầu ở $0$ và không bao giờ âm. Mỗi phần tử cộng $1$ vào tổng của chúng ở bước 3 hoặc bước 4, hoặc lấy đi $k$ khỏi tổng đó ở bước 5. Vậy khi kết thúc, tổng là $(N - D) - kD = N - (k+1)D \ge 0$, và $D \le N/(k+1)$.

Cố định $x$. Mỗi lần đến của $x$, trong $f_x$ lần, cộng $1$ vào $\hat f_x$, trừ khi nó gây ra một bước giảm. Ngoài các lần đến này, $\hat f_x$ chỉ đi xuống trong các bước giảm, mỗi bước đi $1$. Trong một bước giảm do $x$ gây ra, phần tử $x$ không có bộ đếm, nên nó không mất thêm gì. Do đó mỗi bước giảm làm $\hat f_x$ mất nhiều nhất $1$, và $\hat f_x \ge f_x - D \ge f_x - N/(k+1)$.

Nếu $f_x > N/(k+1)$ thì $\hat f_x > 0$, nên $x$ có một cặp trong $T$.
:::

Cận này đúng cho mọi luồng, không có xác suất thất bại nào. Với $k = \lceil 1/\varepsilon \rceil - 1$ bộ đếm, sai số nhiều nhất là $\varepsilon N$, và với $k = \lceil 1/\varepsilon \rceil$, nó nhỏ hơn $\varepsilon N$. Một trạng thái gồm $k$ cặp chiếm $k(\lceil \log_2 n \rceil + \lceil \log_2(N+1) \rceil)$ bit. Với $\varepsilon = 0.1$, đó là $9$ cặp, so với $140$ bộ đếm của Count-Min trong @sec:skch-count-min. Misra và Gries tìm ra bản tóm tắt này vào năm 1982 [@misragries1982].

Bản tóm tắt trả lời một câu hỏi yếu hơn câu “phần tử nào có $f_x > N/(k+1)$?” Nó trả về nhiều nhất $k$ phần tử, trong đó có mọi phần tử như vậy, nhưng danh sách cũng có thể chứa các phần tử có số đếm nhỏ hơn. Trong @ex:skch-misra-gries, ngưỡng là $20/3$, nên danh sách $\{\mathtt{a}, \mathtt{e}\}$ phải chứa $\mathtt{a}$, và nó cũng chứa $\mathtt{e}$ với $f_{\mathtt{e}} = 2$. Các bộ đếm không phân biệt được hai trường hợp này: một phần tử có $\hat f_x = 1$ có thể có số đếm bất kỳ từ $1$ tới $1 + N/(k+1)$. Một lượt đọc thứ hai qua luồng đếm chính xác các ứng viên, có nhiều nhất $k$ ứng viên. Bản tóm tắt cũng không nói gì về $F_0$ hay $F_2$. Nó không có bước nào cho phép xóa, nên nó cần một luồng mà trong đó các phần tử chỉ đến.

Với $k = 1$, trạng thái là một ứng viên cùng một bộ đếm. Đây là phép bỏ phiếu đa số của Boyer và Moore: nếu một phần tử nào đó đến hơn $N/2$ lần thì nó là ứng viên khi kết thúc. Trên luồng của @sec:skch-opening, ở dạng của @alg:skch-misra-gries, bước giảm cuối cùng xóa cặp của $\mathtt{a}$, nên $T$ rỗng khi kết thúc. Theo @prop:skch-misra-gries, không phần tử nào đến hơn $10$ lần, và điều này phù hợp với $f_{\mathtt{a}} = 9$.

::: check chk:skch-misra-gries

1. Chạy @alg:skch-misra-gries với $k = 1$ trên $\mathtt{aabca}$.
2. @prop:skch-misra-gries cần bao nhiêu bộ đếm để có sai số nhiều nhất là $N/100$?
3. Vì sao một bước giảm lấy đi $k + 1$ đơn vị, chứ không phải $k$?
:::
