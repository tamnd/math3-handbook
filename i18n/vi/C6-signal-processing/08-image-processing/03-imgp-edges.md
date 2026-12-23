---
title: "Các cạnh"
source: content/C6-signal-processing/08-image-processing/03-imgp-edges.md
source_hash: "801c0a90"
translator: agent
reviewed_by: ""
---

Một cạnh là một đường mà khi đi qua nó, mức xám thay đổi nhanh. Ta đo sự thay đổi này bằng một gradient.

::: definition def:imgp-gradient (Gradient của một ảnh)
Gradient của ảnh $f$ tại điểm ảnh $(i, j)$ là cặp $\nabla f[i,j] = (d_x, d_y)$ gồm các sai phân trung tâm
$$ d_x = \tfrac12 \big( f[i, j+1] - f[i, j-1] \big) , \qquad d_y = \tfrac12 \big( f[i+1, j] - f[i-1, j] \big) , $$ {#eq:imgp-gradient}
với điểm ảnh gần nhất khi một chỉ số nằm ngoài ảnh. Độ lớn của nó là $|\nabla f[i,j]| = \sqrt{d_x^2 + d_y^2}$.
:::

::: lean def:imgp-gradient
:::

## Phải làm trơn trước khi lấy đạo hàm

Cho ảnh có nhiễu trắng với độ lệch chuẩn $\sigma$. Khi đó một sai phân trung tâm có độ lệch chuẩn $\frac{\sigma}{\sqrt 2}$. Theo @eq:ltis-noise-gain, một bộ lọc nhân phương sai với tổng bình phương các trọng số của nó. Ta làm trơn trước, bằng một hàm Gauss có độ rộng $s$. Sai phân của nhiễu đã làm trơn gần với nhiễu được lọc bằng $\frac{\partial G_s}{\partial x}$, và
$$ \int_{\mathbb{R}^2} \Big( \frac{\partial G_s}{\partial x} \Big)^2 dx \, dy = \int_{\mathbb{R}^2} \frac{x^2}{s^4} \, G_s^2 \, dx \, dy = \frac{1}{8\pi s^4} . $$ {#eq:imgp-derivative-noise}
Vậy nhiễu giảm xuống còn khoảng $\frac{\sigma}{s^2 \sqrt{8\pi}}$. Với $s = 2$ đó là $0.0499 \, \sigma$, còn bộ lọc trên lưới cho $0.0470 \, \sigma$. Độ dốc của một cạnh cũng giảm, nhưng chậm hơn.

::: proposition prop:imgp-edge (Một bước nhảy đã làm trơn) {lean="none: the gradient of a smoothed step needs the convolution of a half plane indicator with the Gaussian and its derivative, which has no short proof from Mathlib"}
Cho $\nu \in \mathbb{R}^2$ là một vectơ đơn vị, $d \in \mathbb{R}$ và $A > 0$. Cho $f(x) = b + A$ ở nơi $\langle x, \nu \rangle > d$, và $f(x) = b$ ở những nơi khác. Khi đó $u = G_s * f$ có
$$ \nabla u(x) = \frac{A}{s \sqrt{2\pi}} \, e^{-r^2/(2s^2)} \, \nu , \qquad \Delta u(x) = -\frac{A \, r}{s^3 \sqrt{2\pi}} \, e^{-r^2/(2s^2)} , \qquad r = \langle x, \nu \rangle - d . $$ {#eq:imgp-edge}
Vậy $|\nabla u|$ lớn nhất đúng trên đường thẳng $r = 0$ của cạnh, gradient hướng ngang qua cạnh về phía sáng, và toán tử Laplace đổi dấu trên đường thẳng này.
:::

::: proof
Hàm Gauss không thay đổi qua các phép quay, nên ta có thể chọn tọa độ sao cho $\nu = (1, 0)$. Khi đó $f$ chỉ phụ thuộc vào $x_1$, và tích phân theo biến thứ hai là $1$. Vậy
$$ u(x) = b + A \int_{-\infty}^{x_1 - d} \frac{1}{s \sqrt{2\pi}} \, e^{-z^2/(2s^2)} \, dz . $$
Lấy đạo hàm một lần theo $x_1$ ta được $\nabla u$, và lấy lần thứ hai ta được $\Delta u$.
:::

Trên cạnh, độ dốc là $\frac{A}{s\sqrt{2\pi}}$. Chia cho nhiễu của @eq:imgp-derivative-noise, ta được $\frac{2sA}{\sigma}$, và số này tăng theo $s$. Trong bức ảnh mở đầu, $A = 1$, $\sigma = 0.2$ và $s = 2$, nên tỉ số là $20$. Với một sai phân duy nhất qua cạnh mà không làm trơn, độ dốc là $\frac12$ và nhiễu là $0.141$, với tỉ số $3.5$.

Độ rộng lớn có cái giá của nó. Nó làm dịch các cạnh cong và nhập các cạnh ở gần nhau làm một. Với một hình tròn bán kính $20$ trong mặt phẳng và $s = 2$, độ dốc dọc theo một bán kính lớn nhất ở khoảng cách $19.90$ đến tâm. Toán tử Laplace đổi dấu ở $20.10$.

## Các mặt nạ Sobel

Các *mặt nạ Sobel* làm trơn theo hướng vuông góc với hướng của sai phân, với các trọng số $\frac14 (1, 2, 1)$:
$$ \frac18 \begin{pmatrix} 1 & 0 & -1 \\ 2 & 0 & -2 \\ 1 & 0 & -1 \end{pmatrix} , \qquad \frac18 \begin{pmatrix} 1 & 2 & 1 \\ 0 & 0 & 0 \\ -1 & -2 & -1 \end{pmatrix} . $$ {#eq:imgp-sobel}
Trong @eq:imgp-filter, mặt nạ thứ nhất cho một sai phân dọc theo hàng. Các phần tử $-1$ ở bên phải của nó được nhân với các điểm ảnh ở bên trái.

::: example ex:imgp-sobel (Một thanh)
Một ảnh có $6 \times 6$ điểm ảnh bằng $8$ ở các hàng 1 đến 4 và các cột 3 và 4, đếm từ 1, và bằng $0$ ở những chỗ khác. Vậy có một thanh treo từ mép trên. Mặt nạ thứ nhất cho, theo từng hàng,
$$ \begin{pmatrix} 0 & 4 & 4 & -4 & -4 & 0 \\ 0 & 4 & 4 & -4 & -4 & 0 \\ 0 & 4 & 4 & -4 & -4 & 0 \\ 0 & 3 & 3 & -3 & -3 & 0 \\ 0 & 1 & 1 & -1 & -1 & 0 \\ 0 & 0 & 0 & 0 & 0 & 0 \end{pmatrix} . $$
Chẳng hạn ở hàng 4, các trọng số $\frac14 (1, 2, 1)$ gặp các giá trị $8, 8, 0$ của thanh và cho $6$, và một nửa của nó là $3$. Mặt nạ thứ hai cho $(0, -1, -3, -3, -1, 0)$ ở các hàng 4 và 5, và $0$ ở các hàng khác. Ở các hàng 1 đến 3, độ lớn của gradient là $4$ trên hai cạnh dài. Tại góc, ở hàng 4 và cột 3, nó là $\sqrt{3^2 + 3^2} = 4.24$, và hướng là hướng chéo.

Đầu trên của thanh không cho gì cả: ở ngoài ảnh, điểm ảnh gần nhất kéo dài thanh.
:::

## Bộ phát hiện của Canny

**Phát hiện cạnh** là đánh dấu các điểm ảnh nằm trên các cạnh. Một ngưỡng cho $|\nabla f|$ là chưa đủ, vì khi đó mỗi cạnh trở thành một dải dày. @prop:imgp-edge gợi ý một quy tắc tốt hơn: chỉ giữ một điểm ảnh nếu độ lớn tại đó là lớn nhất theo hướng ngang qua cạnh. Canny thêm một quy tắc thứ hai: các điểm yếu của cạnh chỉ được tính nếu chúng nối với các điểm mạnh.

::: algorithm alg:imgp-canny (Bộ phát hiện cạnh của Canny)
Đầu vào: một ảnh $f$, một độ rộng $s$ và hai ngưỡng `low` và `high`, với `low` không vượt quá `high`.

```go file=examples/C6/imaging/edges.go region=canny
dx, dy := Gradient(Smooth(f, s))
size := New(m, n, func(i, j int) float64 { return math.Hypot(dx[i][j], dy[i][j]) })
for i := range weak {
    for j := range weak[i] {
        // the step (a, b) to the neighbor nearest to the direction of the gradient
        t := math.Round(math.Atan2(dy[i][j], dx[i][j])*4/math.Pi) * math.Pi / 4
        a, b := int(math.Round(math.Sin(t))), int(math.Round(math.Cos(t)))
        z := size[i][j]
        weak[i][j] = z >= low && z > size.At(i+a, j+b) && z >= size.At(i-a, j-b)
    }
}
var follow func(i, j int)
follow = func(i, j int) {
    if !inside(i, j) || edge[i][j] || !weak[i][j] {
        return
    }
    edge[i][j] = true
    for k := 0; k < 9; k++ {
        follow(i+k/3-1, j+k%3-1)
    }
}
for i := range weak {
    for j := range weak[i] {
        if size[i][j] >= high {
            follow(i, j)
        }
    }
}
```
:::

Mỗi điểm ảnh so sánh độ lớn của gradient tại nó với hai điểm lân cận gần hướng của gradient nhất. Nếu độ lớn này lớn hơn ở điểm phía trước, ít nhất bằng ở điểm phía sau, và ít nhất bằng `low`, thì điểm ảnh là một ứng viên. Vòng lặp cuối bắt đầu tại các ứng viên có độ lớn ít nhất bằng `high` và đi theo các chuỗi điểm qua cả tám điểm lân cận.

Trong @fig:imgp-edges ta có $s = 2$, `low` $= 0.05$ và `high` $= 0.1$. Khi không có nhiễu, chương trình tìm được $148$ điểm ảnh, mỗi điểm cách đường tròn nhiều nhất $0.70$. Khi có nhiễu, nó tìm được $149$ điểm, mỗi điểm cách đường tròn nhiều nhất $0.80$, và khe hở lớn nhất tính theo góc nhỏ hơn $5$ độ. Các ngưỡng nằm giữa nhiễu cỡ $0.01$ và độ dốc $0.20$ của cạnh.

::: check chk:imgp-edges
1. Vì sao gradient của một bước nhảy đã làm trơn hướng ngang qua cạnh mà không dọc theo cạnh?
2. Ta cộng một hằng số vào ảnh. Các cạnh của @alg:imgp-canny thay đổi thế nào? Nếu nhân ảnh với $2$ thì sao?
3. Thuật toán trả về những điểm ảnh nào nếu `high` lớn hơn mọi độ lớn của gradient?
:::
