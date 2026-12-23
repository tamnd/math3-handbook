---
title: "Tính các mã và các khoảng cách"
source: content/N16-ergodic-theory/09-ornstein-theorem/09-orn-computing.md
source_hash: "68e691ea"
translator: agent
reviewed_by: ""
---

Một chương trình chỉ thấy một đoạn hữu hạn của một văn bản, và một số ngoặc bạn nằm ngoài đoạn đó.

::: algorithm alg:orn-meshalkin (Mã Meshalkin trên một văn bản hữu hạn)
*Đầu vào:* các ký hiệu $(t_j, b_j)$ với $j = 1, \dots, N$. *Đầu ra:* $y_1, \dots, y_N$, trong đó một bit thứ nhất có thể chưa biết, và số các ngoặc mở không có ngoặc bạn.

1. Bắt đầu với một ngăn xếp rỗng. Làm các bước 2 và 3 với $j = 1, \dots, N$.
2. Nếu $t_j = 1$, đặt $b_j$ lên ngăn xếp và cho $y_j = o$.
3. Nếu $t_j = -1$ và ngăn xếp không rỗng, lấy bit $b$ ở đỉnh ra khỏi ngăn xếp và cho $y_j = (b, b_j)$. Nếu ngăn xếp rỗng, bit thứ nhất của $y_j$ là chưa biết.
4. Trả về $y$ và chiều cao của ngăn xếp.
:::

```go file=examples/N16/codes/codes.go region=encode
// Encode applies Meshalkin's code to a finite text. If the partner of a close
// bracket is before the text, its first bit is Unknown. The number open counts
// the open brackets without a partner in the text.
func Encode(x []Bracket) (y []Pair, open int) {
    y = make([]Pair, len(x))
    var stack []int
    for j, s := range x {
        if s.Open {
            stack = append(stack, s.Bit)
            y[j] = Pair{Open: true}
            continue
        }
        y[j] = Pair{First: Unknown, Second: s.Bit}
        if n := len(stack); n > 0 {
            y[j].First = stack[n-1]
            stack = stack[:n-1]
        }
    }
    return y, len(stack)
}
```

Thời gian chạy tăng như $N$. Theo @lem:orn-open số trung bình các ngoặc mở còn lại ở cuối là $\frac12 (1 + u_1 + \dots + u_{N-1})$, khoảng $\sqrt{2N/\pi}$. Với $N = 10^6$ trung bình này là $797$. Văn bản thử của gói, với hạt giống cố định $1$, kết thúc với $24$.

## Khoảng cách giữa các khối

Để tính $\bar d$ ta so sánh các khối. Gọi $d_n(\mu, \nu)$ là tỉ lệ trung bình nhỏ nhất của các vị trí $0, \dots, n - 1$ có $x_i \ne y_i$, lấy trên mọi phép ghép cặp của các phân phối của hai khối $x_0 \dots x_{n-1}$ và $y_0 \dots y_{n-1}$. Đây là một bài toán vận tải, và chương trình giải nó chính xác với $n$ nhỏ.

::: proposition prop:orn-blocks (Các khối cho khoảng cách)
Ta có $d_n(\mu, \nu) \le \bar d(\mu, \nu)$ với mỗi $n$, và $d_n(\mu, \nu) \to \bar d(\mu, \nu)$.
:::

::: proof
Lấy một $\lambda$ tốt nhất cho $\bar d$. Dưới $\lambda$ các khối của $x$ và $y$ được ghép cặp, và theo tính bất biến tỉ lệ trung bình là $\lambda \{ x_0 \ne y_0 \}$. Đó là khẳng định thứ nhất.

Bây giờ gọi $\omega_n$ là một độ đo trên các cặp văn bản mà các khối của chúng ở $0, \dots, n - 1$ có phép ghép cặp tốt nhất, còn các ký hiệu khác thì cố định. Đặt $\lambda_n = \frac1n \sum_{k<n} (\sigma \times \sigma)^k_* \omega_n$. Khi đó $\lambda_n \{ x_0 \ne y_0 \} = d_n(\mu, \nu)$. Một tập trụ của $x$ nằm bên trong khối với mọi phép dịch trừ ra một số cố định các phép dịch, và số này không phụ thuộc vào $n$. Vậy độ đo của nó theo $\lambda_n$ dần tới giá trị của nó với $\mu$. Điều tương tự đúng với $y$ và $\nu$. Theo tính compact, mỗi dãy con có một dãy con hội tụ yếu tới một độ đo $\lambda$. Độ đo này bất biến và có các ảnh $\mu$ và $\nu$. Vậy $\lim d_n = \lambda \{ x_0 \ne y_0 \} \ge \bar d(\mu, \nu)$ dọc theo dãy con này. Cùng với khẳng định thứ nhất, ta có dấu bằng.
:::

Với các đồng xu của @fig:orn-dbar chương trình cho $d_1 = d_2 = d_3 = 0.1$.

::: example ex:orn-sticky (Một đồng xu dính)
Cho một đồng xu giữ mặt vừa ra với xác suất $\frac34$. Hai mặt có tần suất bằng nhau, nên khoảng cách $d_1$ đến đồng xu cân đối bằng $0$. Với $n = 2, \dots, 6$ chương trình cho $\frac18$, $\frac5{48}$, $\frac18$, $\frac{153}{1280}$, $\frac{389}{3072}$. Vậy $d_n$ không nhất thiết tăng, và $\bar d \ge \frac{389}{3072} > 0.126$. Đồng xu dính có $0.811$ bit, nên @prop:orn-dbar-entropy chỉ cho $\bar d \ge 0.0288$.
:::

::: check chk:orn-computing
1. Chương trình có thể in $y_j$ ngay khi nó đã đọc $x_j$. Vì sao điều này không làm được với chiều ngược lại?
2. Chứng minh rằng $d_1(\mu, \nu)$ là khoảng cách biến phân toàn phần của các phân phối của một ký hiệu.
3. Điều gì suy ra nếu $d_n(\mu, \nu) = 0$ với mọi $n$?
:::
