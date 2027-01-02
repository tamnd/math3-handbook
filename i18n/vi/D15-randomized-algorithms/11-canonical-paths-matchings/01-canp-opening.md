---
title: "Các lộ trình trên một hình lập phương"
source: content/D15-randomized-algorithms/11-canonical-paths-matchings/01-canp-opening.md
source_hash: "f176768e"
translator: agent
reviewed_by: ""
---

Hình lập phương $\{0, 1\}^3$ có $8$ từ $x = x_1 x_2 x_3$ gồm ba bit làm các đỉnh, và một cạnh nối hai từ khác nhau ở đúng một bit. Giả sử mỗi đỉnh $x$ gửi một đơn vị hàng hóa đến mỗi đỉnh $y$ khác, nên có $8 \cdot 7 = 56$ đơn vị di chuyển. Mỗi đơn vị đi theo một lộ trình cố định: với $i = 1, 2, 3$ theo thứ tự này, nếu $x_i \ne y_i$ thì lật bit $i$. Vậy lộ trình từ $010$ đến $101$ là
$$
010 \to 110 \to 100 \to 101 .
$$
Một cạnh có thể chở hàng theo cả hai chiều, nên chúng ta đếm các lộ trình trên mỗi cạnh trong $24$ cạnh có hướng. @fig:canp-cube cho câu trả lời: mỗi cạnh có hướng mang đúng $4$ lộ trình.

::: example ex:canp-cube-loads (Các tải trên hình lập phương)
Lấy hình lập phương $\{0, 1\}^d$ và các lộ trình sửa các bit từ trái sang phải. Chúng ta chứng minh rằng mỗi cạnh có hướng mang đúng $2^{d-1}$ lộ trình. Cho cạnh đi từ $z$ đến từ $z'$ khác $z$ ở bit $i$. Lộ trình từ $x$ đến $y$ xử lý bit $i$ tại từ $y_1 \dots y_{i-1} x_i \dots x_d$. Vậy nó dùng cạnh từ $z$ đến $z'$ khi và chỉ khi
$$
y_j = z_j \ (j < i), \qquad x_j = z_j \ (j \ge i), \qquad y_i \ne z_i .
$$
Các bit $x_1, \dots, x_{i-1}$ và $y_{i+1}, \dots, y_d$ là tự do, và mọi bit khác đều cố định. Điều này cho $2^{i-1} \cdot 2^{d-i} = 2^{d-1}$ cặp có thứ tự. Với $d = 3$, tải là $4$. Để kiểm tra, tổng các tải của $24$ cạnh có hướng là $96$. Đây là tổng các độ dài của $56$ lộ trình, vì từ mỗi từ trong $8$ từ, các từ khác có tổng cộng $3 \cdot 4 = 12$ bit khác biệt.
:::

Phép thử `TestCube` dựng các lộ trình này với $d = 2$, $3$ và $4$, và nó đếm các cặp có thứ tự trên mỗi cạnh có hướng.

```go file=examples/D15/matchings/routes.go region=cube-route
// CubeRoute returns the route from x to y on {0,1}^d that fixes the bits
// from left to right; bit d-1 is the leftmost bit.
func CubeRoute(d int) func(x, y uint64) []uint64 {
    return func(x, y uint64) []uint64 {
        r := []uint64{x}
        for b := d - 1; b >= 0; b-- {
            if (x^y)>>uint(b)&1 == 1 {
                x ^= 1 << uint(b)
                r = append(r, x)
            }
        }
        return r
    }
}
```

Các tải bằng nhau nói rằng hình lập phương không có lối đi hẹp nào. Hãy so sánh với hai đồ thị đầy đủ, mỗi đồ thị có $k$ đỉnh, được nối với nhau bằng một cạnh. Mọi lộ trình từ nửa này sang nửa kia đều đi qua cạnh đó, nên cạnh đó mang ít nhất $k^2$ lộ trình theo mỗi chiều, trong khi các cạnh khác có thể mang ít lộ trình. Chương 9 và P4 Chương 4 đã chỉ ra rằng một lối đi hẹp kiểu này làm cho một bước ngẫu nhiên chậm (@prop:mixt-bottleneck). Câu hỏi của chương này là chiều ngược lại. Nếu một cách chọn các lộ trình nào đó chỉ đặt một tải nhỏ lên mọi cạnh, thì bước ngẫu nhiên có trộn nhanh không?

@sec:canp-dirichlet cho công cụ: một công thức của khe phổ dưới dạng một giá trị nhỏ nhất của dạng Dirichlet của xích. @sec:canp-paths trả lời câu hỏi. Mục đó gán cho mỗi lộ trình một trọng số theo phân phối dừng và cho mỗi bước chuyển một trọng số theo luồng của nó, và chứng minh rằng nghịch đảo của khe phổ không quá tải có trọng số lớn nhất nhân với độ dài của lộ trình dài nhất. @sec:canp-monomer-dimer và @sec:canp-count áp dụng điều này cho xích trên tất cả các cặp ghép của một đồ thị và đếm các cặp ghép. @sec:canp-broder, @sec:canp-dense và @sec:canp-fails xét các cặp ghép hoàn hảo của các đồ thị hai phía, nơi phương pháp thành công với các đồ thị dày và thất bại với một số đồ thị thưa.

::: check chk:canp-opening

1. $4$ cặp có thứ tự $(x, y)$ nào của $\{0, 1\}^3$ có một lộ trình dùng cạnh có hướng từ $110$ đến $111$?
2. Thay vào đó, hãy sửa các bit từ phải sang trái. Mỗi cạnh có hướng có còn được $4$ lộ trình dùng không?
:::
