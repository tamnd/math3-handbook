---
title: "Tính khoảng cách"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/09-phj-computing.md
source_hash: "94805e7d"
translator: agent
reviewed_by: ""
---

## Cực tiểu trên một lưới

Cho $n = 1$ và $H(p) = \frac12 p^2$, và giả sử $g$ được biết tại các điểm lưới $x_j = jh$, $0 \le j < N$. Ta thay cực tiểu theo $y$ bằng một cực tiểu trên lưới:
$$ U_i = \min_{0 \le j < N} \Big\{ \frac{(x_i - x_j)^2}{2t} + g(x_j) \Big\} . $$ {#eq:phj-grid-min}
Sai số lớn đến đâu? Cho $y$ là một điểm cực tiểu của $u(x_i, t)$, và cho $x_j$ là một điểm lưới với $|x_j - y| \le \frac h2$. Vì $u(x_i, t) \le U_i$ và $|x_i - y| \le Kt$ (@exr:phj-lipschitz-slope) nên ta được
$$ 0 \le U_i - u(x_i, t) \le \frac{|x_i - y|}{t} \cdot \frac h2 + \frac{h^2}{8t} + \frac{Kh}{2} \le Kh + \frac{h^2}{8t} , $$ {#eq:phj-grid-error}
miễn là $[x_i - Kt, x_i + Kt]$ nằm trong khoảng của lưới.

Cách tính trực tiếp cần $N^2$ bước. Trong phương pháp tiếp theo, số bước tỉ lệ với $N$. Mỗi $j$ cho một parabol $\frac{(x - x_j)^2}{2t} + g(x_j)$, và $u$ là bao dưới của các parabol. Tất cả chúng có cùng hệ số cao nhất, nên hai parabol bất kỳ cắt nhau đúng một lần. Với $x = \xi h$ và $a = \frac{h^2}{2t}$, các parabol $i < j$ cắt nhau tại
$$ \xi = \frac{i + j}{2} + \frac{g(x_j) - g(x_i)}{2a(j - i)} , $$ {#eq:phj-crossing}
và ở bên phải điểm này, parabol $j$ thấp hơn. Vậy ta giữ một danh sách các parabol trên bao dưới, cùng với các vị trí nơi chúng bắt đầu.

::: algorithm alg:phj-hopf-lax (Công thức Hopf-Lax trên một lưới)
1. đầu vào: các giá trị $g_0, \dots, g_{N-1}$, bước $h$ và thời điểm $t$
2. với $j = 0, 1, \dots, N - 1$: tính giao điểm @eq:phj-crossing của parabol $j$ với parabol cuối cùng $i$ của danh sách. Chừng nào giao điểm không nằm bên phải vị trí nơi $i$ bắt đầu, xóa $i$ và thử parabol đứng trước nó. Sau đó thêm $j$ vào danh sách với giao điểm này làm vị trí nơi nó bắt đầu
3. đi qua các điểm lưới từ trái sang phải, đồng thời với danh sách, và tại mỗi điểm tính giá trị của parabol thấp nhất ở đó
4. trả về các giá trị $U_0, \dots, U_{N-1}$
:::

```go file=examples/N9/hopflax/hopflax.go region=envelope
a := h * h / (2 * t)
var hull []int     // the parabolas on the envelope, from left to right
var from []float64 // parabola hull[k] is the lowest one from from[k] on
for j := range g {
    s := math.Inf(-1)
    for len(hull) > 0 {
        i := hull[len(hull)-1]
        s = float64(i+j)/2 + (g[j]-g[i])/(2*a*float64(j-i))
        if s > from[len(from)-1] {
            break
        }
        hull, from = hull[:len(hull)-1], from[:len(from)-1]
    }
    hull, from = append(hull, j), append(from, s)
}
u, k := make([]float64, len(g)), 0
for i := range u {
    for k+1 < len(hull) && from[k+1] <= float64(i) {
        k++
    }
    d := float64(i - hull[k])
    u[i] = a*d*d + g[hull[k]]
}
return u
```

Một parabol $i$ đã bị xóa thì không cần ở đâu cả: trước điểm bắt đầu của nó, một parabol cũ hơn thấp hơn, và sau điểm đó thì parabol $j$ thấp hơn. Mỗi parabol được thêm vào một lần và bị xóa nhiều nhất một lần, nên số bước tỉ lệ với $N$. Phương pháp này là của Felzenszwalb và Huttenlocher [@felzenszwalbhuttenlocher2012]. Với các nghiệm của @ex:phj-corners, $h = \frac{1}{100}$ và $t = \frac12, 1, \frac32$, chương trình cho kết quả chính xác tới sai số làm tròn, vì các điểm cực tiểu là điểm lưới.

## Phương pháp quét nhanh

Với $|\nabla u| = 1$ trên một lưới vuông có bước $h$, ta thay các đạo hàm bằng các sai phân nhìn về phía mà mặt sóng đi tới. Tại một điểm lưới, gọi $a$ là giá trị nhỏ hơn của hai điểm kề theo phương ngang, và $b$ là giá trị nhỏ hơn của hai điểm kề theo phương thẳng đứng. Giá trị $U$ tại điểm đó được định nghĩa bởi
$$ \max(U - a, 0)^2 + \max(U - b, 0)^2 = h^2 . $$ {#eq:phj-upwind}
Vế trái tăng theo $U$ khi $U > \min(a, b)$, nên có đúng một nghiệm:
$$ U = \begin{cases} \min(a, b) + h , & |a - b| \ge h , \\ \frac12 \big( a + b + \sqrt{2h^2 - (a - b)^2} \big) , & |a - b| < h . \end{cases} $$ {#eq:phj-update}

::: algorithm alg:phj-sweeping (Quét nhanh để tính khoảng cách)
1. đầu vào: một lưới vuông có bước $h$, với giá trị $0$ tại các nguồn và $\infty$ tại mọi điểm khác
2. đi qua mọi điểm của lưới và thay mỗi giá trị bằng số @eq:phj-update nếu số này nhỏ hơn
3. lặp lại bước 2 với ba thứ tự khác của các điểm: mỗi chỉ số trong hai chỉ số chạy lên hoặc chạy xuống
4. lặp lại các bước 2 và 3 cho tới khi không giá trị nào thay đổi, rồi trả về các giá trị
:::

```go file=examples/N9/hopflax/hopflax.go region=update
func update(a, b, h float64) float64 {
    if a > b {
        a, b = b, a
    }
    if !(b-a < h) { // also true if a and b are infinite
        return a + h
    }
    return (a + b + math.Sqrt(2*h*h-(b-a)*(b-a))) / 2
}
```

Mỗi giá trị chỉ phụ thuộc vào các điểm kề có giá trị nhỏ hơn, nên thông tin chạy dọc theo các đường đặc trưng. Một lượt quét với các chỉ số tăng dần mang thông tin dọc theo mọi đường đặc trưng đi lên và sang phải, chỉ trong một lần đi qua. Bốn thứ tự phục vụ bốn góc phần tư của các hướng. Zhao đã chứng minh sự hội tụ và các chặn sai số [@zhao2005].

Với một nguồn tại tâm của hình vuông đơn vị, một vòng gồm bốn lượt quét cho các giá trị cuối cùng. Các sai số lớn nhất với $h = \frac{1}{40}, \frac{1}{80}, \frac{1}{160}, \frac{1}{320}$ là $0.0256$, $0.0155$, $0.0092$ và $0.0053$. Tỉ số giữa sai số và $h|\log h|$ nằm giữa $0.27$ và $0.30$. Lôgarit đến từ nguồn, nơi các đạo hàm cấp hai của khoảng cách có cấp $\frac1r$.

::: check chk:phj-computing
1. Hãy tìm $U$ từ @eq:phj-update với $h = 1$ và $a = b = 0$. Đây là khoảng cách tới đường thẳng nào?
2. Vì sao parabol với $j = 0$ không bao giờ bị xóa trong @alg:phj-hopf-lax?
:::
