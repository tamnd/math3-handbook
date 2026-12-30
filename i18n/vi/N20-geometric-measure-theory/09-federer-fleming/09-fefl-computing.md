---
title: "Tính toán"
source: content/N20-geometric-measure-theory/09-federer-fleming/09-fefl-computing.md
source_hash: "c71d5b80"
translator: agent
reviewed_by: ""
---

Máy tính có thể tìm khối lượng nhỏ nhất trên một lưới. Với đối chiều $1$, bài toán là một quy hoạch tuyến tính, và ít nhất một trong các nghiệm của nó có số bội nguyên. Đối ngẫu của nó là một dạng định cỡ.

Lấy một hình hộp trong $\mathbb{R}^{m+1}$ được cắt thành các hình lập phương đơn vị $s$ với các mặt $e$ có số chiều $m$. Một xích là một số cho mỗi mặt. Gọi $D$ là ma trận có một hàng cho mỗi mặt và một cột cho mỗi hình lập phương. Ta đặt $D_{es} = \pm 1$ nếu $e$ thuộc biên của $s$, với dấu của định hướng, và $0$ trong trường hợp còn lại. Cho $c$ là một xích với các số nguyên. Các xích có cùng biên trong hình hộp là $c + Dy$ với một vectơ $y$ trên các hình lập phương.

::: proposition prop:fefl-grid (Khối lượng nhỏ nhất trên một lưới) {lean="none: a statement about our grid chains, and the Go tests check it"}
1. Nếu $w$ là một xích với $|w_e| \le 1$ và $D^{\mathsf T} w = 0$ thì $\sum_e |(c + Dy)_e| \ge \sum_e w_e c_e$ với mỗi $y$ thực.
2. Giá trị nhỏ nhất của $\sum_e |(c + Dy)_e|$ trên các $y$ thực đạt được tại một $y$ có các thành phần nguyên.
:::

::: proof
1. Vế trái ít nhất là $\sum_e w_e (c + Dy)_e = \sum_e w_e c_e + \sum_s (D^{\mathsf T} w)_s \, y_s$, và tổng cuối bằng $0$.

2. Hàm này tuyến tính từng khúc và bị chặn dưới, nên nó có cực tiểu tại một $y$ thực nào đó. Với $t \in [0, 1)$, gọi $y^t_s$ là số nguyên lớn nhất không quá $y_s + t$. Mỗi mặt nằm trong không quá hai hình lập phương, và khi nằm trong hai thì với dấu ngược nhau. Do đó $(c + Dy)_e = \pm (a - b)$, trong đó $a = y_s \pm c_e$ và $b = y_{s'}$, hoặc $b = 0$. Vì $c_e$ nguyên, $(c + Dy^t)_e = \pm (a^t - b^t)$. Với mọi $t$, hiệu này có cùng dấu hoặc bằng $0$, và trung bình của nó theo $t$ là $\pm (a - b)$. Vậy trung bình theo $t$ của các khối lượng của $c + Dy^t$ là khối lượng của $c + Dy$. Do đó một $y^t$ nào đó cũng tốt như $y$.
:::

Dạng $w$ là một dạng định cỡ trên lưới. Điều kiện $D^{\mathsf T} w = 0$ nói rằng nó đóng, và $|w_e| \le 1$ nói rằng đối khối lượng của nó không quá $1$. Trong phần 2, mỗi hàng của $D$ có không quá một phần tử $1$ và không quá một phần tử $-1$. Một ma trận như vậy là *hoàn toàn đơn modula* (totally unimodular): mỗi khối vuông có định thức $0$ hoặc $\pm 1$ (@exr:fefl-unimodular).

::: algorithm alg:fefl-lp (Khối lượng nhỏ nhất bằng một quy hoạch tuyến tính)
Đầu vào: $D$ và một xích nguyên $c$. Đầu ra: một xích $c + Dy$ có khối lượng nhỏ nhất, và một dạng $w$ chứng minh điều đó.

1. Viết $c + Dy = p - q$ với các vectơ $p, q \ge 0$. Mục tiêu là $\sum_e (p_e + q_e)$ nhỏ nhất.
2. Bắt đầu với $y = 0$, khi đó $p$ và $q$ là phần dương và phần âm của $c$. Đây là một đỉnh của quy hoạch.
3. Chừng nào còn một biến bằng $0$ có chi phí âm, hãy cho nó tăng tới khi một biến khác bằng $0$, rồi đổi chỗ hai biến đó. Trong mọi ứng viên, lấy ứng viên đầu tiên.
4. Trả về $p - q$ và dạng $w_e = 1 - \text{chi phí của } p_e$.
:::

Khi kết thúc, các chi phí $1 - w_e$ của $p_e$ và $1 + w_e$ của $q_e$ không âm, và chi phí $(D^{\mathsf T} w)_s$ của $y_s$ là $0$. Vậy $w$ thỏa mãn phần 1, với dấu bằng. Quy tắc trong bước 3 là của Bland, và nó ngăn việc lặp vô hạn. Chương trình tính với các phân số chính xác:

```go file=examples/N20/plateau/plateau.go region=simplex
// Simplex improves a corner of the program until no price is negative. The
// table t has one row for each equation and a last row for the prices. Its
// last column holds the values of the variables in base.
func Simplex(t [][]*big.Rat, base []int) {
    prices, last := t[len(base)], len(t[0])-1
    for {
        in := 0
        for in < last && prices[in].Sign() >= 0 {
            in++
        }
        if in == last {
            return
        }
        out := -1
        best := new(big.Rat)
        for i := range base {
            if t[i][in].Sign() <= 0 {
                continue
            }
            q := new(big.Rat).Quo(t[i][last], t[i][in])
            if out < 0 || q.Cmp(best) < 0 || q.Cmp(best) == 0 && base[i] < base[out] {
                out, best = i, q
            }
        }
        pivot(t, out, in)
        base[out] = in
    }
}
```

::: example ex:fefl-grid-values (Các giá trị trên lưới)
Lấy hình lập phương cạnh $2$ không có nắp, với diện tích $20$. Chương trình trả về cái nắp, với diện tích $4$. Với hai hình vuông song song cạnh $3$ cách nhau một khoảng $h$, ống có diện tích $12h$, và hai hình vuông có diện tích $18$. Chương trình tìm được $12, 18, 18$ với $h = 1, 2, 3$. Với $c$ trong mặt phẳng từ $(0, 0)$ tới $(3, 4)$, nó tìm được $7$.
:::

::: pitfall pit:fefl-grid (Lưới có khối lượng riêng của nó)
Đoạn thẳng từ $(0, 0)$ tới $(3, 4)$ có độ dài $5$, và giá trị $7$ trên lưới không tốt lên khi lưới mịn hơn. Chương trình giải bài toán Plateau cho một loại diện tích khác, trong đó các mảnh nghiêng tốn nhiều hơn. Giá trị trên lưới chỉ là một cận trên cho khối lượng nhỏ nhất.
:::

Nếu một mặt nằm trong hai ô với cùng dấu thì có thể không có nghiệm tốt nhất nào là nguyên. Lấy năm tam giác với các đỉnh $i, i+1, i+2$ modulo $5$. Chúng tạo thành một băng Möbius. Cho $c$ là đường đi kín qua năm cạnh từ $i$ tới $i + 1$, và cho mỗi cạnh có chi phí $1$. Khi đó $y_s = -\frac12$ với mọi tam giác cho biên của băng với số bội $\frac12$ và khối lượng $\frac52$. Xích nguyên tốt nhất có khối lượng $3$. Khối của $D$ ứng với năm cạnh trong có định thức $2$. Với đối chiều $2$ hoặc cao hơn, một mặt có thể nằm trong nhiều ô, và chứng minh của phần 2 không dùng được vì cùng lý do.

::: check chk:fefl-computing
1. Đưa ra một dạng $w$ chứng minh giá trị $18$ cho hai hình vuông cạnh $3$ cách nhau một khoảng $h = 3$ với định hướng ngược nhau. Các giá trị của nó có thể là phân số.
2. Tìm $p$, $q$ và tổng trong bước 2 nếu $c \ge 0$.
3. Trong băng gồm năm tam giác, tìm một đường đi kín gồm ba cạnh có dạng $c + Dy$ với một $y$ nguyên.
:::
