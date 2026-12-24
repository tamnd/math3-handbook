---
title: "Tính toán"
source: content/N20-geometric-measure-theory/10-varifolds-allard/09-vrfd-computing.md
source_hash: "ffb9ff20"
translator: agent
reviewed_by: ""
---

Máy tính có thể tìm một mặt ở trạng thái cân bằng: bắt đầu với một mặt bất kỳ có đúng biên cần có, rồi di chuyển nó sao cho diện tích giảm. Ta làm điều này cho các mạng gồm các đoạn thẳng và cho các mặt gồm các tam giác. Trong cả hai trường hợp, một hình là một danh sách các đỉnh $p_1, \dots, p_N \in \mathbb{R}^3$ và một danh sách các ô, tức là các cặp hoặc bộ ba đỉnh. Một số đỉnh là cố định.

## Gradient

Cho $A(p_1, \dots, p_N)$ là tổng các độ dài hoặc diện tích của các ô. Gradient của nó là biến phân bậc nhất của hình ứng với các trường tuyến tính trên mỗi ô. Một đoạn thẳng từ $a$ tới $b$ đóng góp
$$ \frac{\partial |b - a|}{\partial a} = - \frac{b - a}{|b - a|} , \qquad \frac{\partial |b - a|}{\partial b} = \frac{b - a}{|b - a|} . $$ {#eq:vrfd-edge-gradient}
Với một tam giác có các đỉnh $a, b, c$, cho $N = \frac{(b - a) \times (c - a)}{|(b - a) \times (c - a)|}$. Khi $a$ di chuyển, diện tích thay đổi như chiều cao trên cạnh từ $b$ tới $c$, nên
$$ \frac{\partial \operatorname{area}}{\partial a} = \tfrac12 N \times (c - b) . $$ {#eq:vrfd-triangle-gradient}
Vectơ này nằm trong mặt phẳng của tam giác, trực giao với cạnh đối diện, và hướng ra xa cạnh đó. Với một nút của một mạng, gradient là $- \sum_i u_i$. Vậy gradient bằng $0$ khi và chỉ khi mỗi nút tự do cân bằng. Khi đó một nút tự do với ba đoạn thẳng có các góc $120°$.

::: algorithm alg:vrfd-gradient (Phương pháp giảm cho độ dài hoặc diện tích)
Đầu vào: các đỉnh $p$, một số trong đó cố định, một danh sách các ô, và các số $\varepsilon > 0$ và $\sigma > 0$.
Đầu ra: các đỉnh $p$ với $|\nabla A(p)| \le \varepsilon$, hoặc một thông báo rằng một ô đã trở nên quá nhỏ.

1. Đặt $t = 1$.
2. Tính $A(p)$ và $g = \nabla A(p)$, và đặt $g = 0$ tại các đỉnh cố định.
3. Nếu một ô có độ dài hoặc diện tích nhỏ hơn $\sigma$, hãy thông báo điều này và dừng. Nếu $|g| \le \varepsilon$, trả về $p$.
4. Cho $q = p - t g$. Chừng nào $A(q) > A(p) - \frac t2 |g|^2$, hãy thay $t$ bằng $\frac t2$ và tính lại $q$.
5. Đặt $p = q$ và $t = 2t$. Trở lại bước 2.
:::

Với $t$ nhỏ, ta có $A(p - tg) = A(p) - t|g|^2 + O(t^2)$, nên vòng lặp của bước 4 kết thúc. Nếu mọi ô luôn lớn hơn một cỡ cố định thì các đạo hàm bậc hai của $A$ bị chặn dọc đường đi, và mọi bước $t$ luôn nằm trên một số dương. Tổng các số $\frac t2 |g|^2$ không quá độ dài hoặc diện tích lúc bắt đầu. Vậy $|g|$ tiến tới $0$, và thuật toán kết thúc. Giới hạn có sự cân bằng. Nó không nhất thiết là mạng ngắn nhất, và danh sách các ô không bao giờ thay đổi.

```go file=examples/N20/varifolds/varifolds.go region=descend
// Descend moves the free corners against the gradient until its length is at
// most tol. It stops with done = false if a cell gets smaller than tiny, or
// after the given number of steps.
func (s *Shape) Descend(tol, tiny float64, steps int) (total float64, done bool) {
    total, grad, least := s.Measure(s.P)
    for t := 1.0; steps > 0 && least >= tiny; steps-- {
        g2 := 0.0
        for _, g := range grad {
            g2 += dot(g, g)
        }
        if g2 <= tol*tol {
            return total, true
        }
        for {
            q := make([]Vec, len(s.P))
            for i := range q {
                q[i] = add(s.P[i], grad[i], -t)
            }
            if m, g, l := s.Measure(q); m <= total-t*g2/2 {
                s.P, total, grad, least = q, m, g, l
                break
            }
            t /= 2
        }
        t *= 2
    }
    return total, false
}
```

Với quy tắc này, một dung sai gần $10^{-8}$ là giới hạn. Khi đó $\frac t2 |g|^2$ nhỏ hơn sai số làm tròn của $A$, và bước 4 không thể phân biệt một sự giảm với nhiễu.

## Mạng

::: example ex:vrfd-networks (Bốn điểm cố định)
Lấy các đỉnh của một hình chữ nhật có chiều rộng $w$ và chiều cao $1$. Hai nút tự do được nối với nhau, nút thứ nhất nối với hai đỉnh bên trái và nút thứ hai nối với hai đỉnh bên phải.

Với $w = 1$, chương trình kết thúc với độ dài $2.7321$, tức là $1 + \sqrt3$ như trong @eq:vrfd-square-network. Các góc là $120°$, với sai số nhỏ hơn $10^{-5}$ của cosin. @fig:vrfd-network cho thấy lúc bắt đầu và lúc kết thúc.

Với $w = \frac12$, hình này không có vị trí cân bằng. Hai điểm nối ba sẽ cần khoảng cách $w - \frac{1}{\sqrt3} < 0$. Chương trình di chuyển chúng lại gần nhau và dừng khi khoảng cách của chúng nhỏ hơn $\sigma = 10^{-3}$. Lúc này mạng gần như là hai đường chéo. Chúng cân bằng, theo @ex:vrfd-junctions. Nhưng một danh sách ô khác, với một nút cho cạnh trên và một nút cho cạnh dưới, cho độ dài ngắn hơn $1 + \frac{\sqrt3}{2} = 1.8660$. Hai đường chéo có $\sqrt5 = 2.2361$. Chương trình không thực hiện sự thay đổi này. Một người hoặc một chương trình khác phải làm điều đó.
:::

::: figure fig:vrfd-network {fig=n20-vrfd-network width=0.95}
(a) Mạng lúc bắt đầu (nét đứt) và sau khi chạy phương pháp giảm, cho hình vuông đơn vị. (b) Một hình chữ nhật có chiều rộng $\frac12$. Hai điểm nối ba gặp nhau, và chương trình dừng. (c) Cùng bốn điểm đó với danh sách ô kia. Mạng này có sự cân bằng và ngắn hơn.
:::

## Một mặt giữa hai đường tròn

Lấy hai đường tròn đơn vị trong hai mặt phẳng song song cách nhau một khoảng $h$, với các tâm trên cùng một trục. Một mặt dây xích $\{ |(x_1, x_2)| = c \cosh \frac{x_3}{c} \}$ gặp cả hai đường tròn nếu $c \cosh \frac{h}{2c} = 1$. Hàm $c \mapsto c \cosh \frac{h}{2c}$ là lồi, nên phương trình này có hai nghiệm, một nghiệm hoặc không có nghiệm nào. Có nghiệm cho tới khoảng cách $h = 1.3255$. Với $h$ lớn hơn, không có mặt dây xích nào nối hai đường tròn.

::: example ex:vrfd-descent-catenoid (Các tam giác và một mặt dây xích)
Với $h = 1$, nghiệm lớn hơn là $c = 0.8483$. Diện tích của mặt dây xích là $\pi c (h + c \sinh \frac hc) = 5.9918$. Hình trụ giữa hai đường tròn có diện tích $2\pi = 6.2832$. Chương trình bắt đầu với một hình trụ có $j + 1$ đường tròn, mỗi đường tròn có $k$ đỉnh. Phương pháp giảm cho

| $k$ | $j$ | diện tích | hiệu so với $5.9918$ |
| --- | --- | --- | --- |
| $12$ | $4$ | $5.9546$ | $0.0372$ |
| $24$ | $8$ | $5.9828$ | $0.0090$ |

Khi cỡ của các tam giác giảm một nửa, hiệu được chia cho khoảng $4$. Diện tích này quá nhỏ, vì một đa giác nội tiếp thay cho đường tròn. Với $h = 1.4$, cổ mỏng dần cho tới khi một tam giác nhỏ hơn $\sigma$, và chương trình dừng. Một màng xà phòng vỡ vào lúc này và để lại hai hình tròn.
:::

Các phương pháp tốt hơn cho các mặt được chia tam giác giải một phương trình tuyến tính trong mỗi bước, với các hệ số là cotang của các góc [@pinkallpolthier1993].

::: check chk:vrfd-computing
1. Cộng ba gradient @eq:vrfd-triangle-gradient cho các đỉnh của một tam giác. Vì sao tổng phải bằng $0$?
2. Thuật toán làm gì nếu lúc bắt đầu là cặp đường chéo với một nút tự do ở tâm?
3. Vì sao chương trình không tìm ra hai hình tròn khi $h = 1.4$?
:::
