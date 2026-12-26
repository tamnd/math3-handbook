---
title: Diện tích bằng một tích phân đường
source: content/N2-multivariable-calculus/13-green/05-green-area.md
source_hash: "bfd26f20"
translator: agent
reviewed_by: ""
---

Nếu rot vô hướng của một trường bằng 1, định lý Green biến tích phân kép thành diện tích của miền. Ba trường có tính chất này cho ba công thức tính diện tích.

::: proposition prop:area-line-integral (Diện tích là một tích phân đường) {lean="none: thư viện này chỉ có trường hợp hình chữ nhật, chưa có trường hợp miền tổng quát"}
Cho $D$ là một miền mà định lý Green đúng với nó, như trong @thm:green-general. Khi đó
$$ \operatorname{area}(D) = \int_{\partial D} x \, dy = -\int_{\partial D} y \, dx = \frac{1}{2} \int_{\partial D} x \, dy - y \, dx . $$ {#eq:green-area}
:::

::: proof
Các trường $(0, x)$, $(-y, 0)$ và $\tfrac{1}{2}(-y, x)$ thuộc lớp $C^1$ trên $\mathbb{R}^2$, và mỗi trường có rot vô hướng bằng 1. Theo định lý Green, mỗi tích phân đường bằng $\iint_D 1 \, dA = \operatorname{area}(D)$.
:::

::: example ex:green-ellipse-area (Diện tích của một elip)
Elip $x^2/a^2 + y^2/b^2 = 1$ là đường cong $(a\cos t, b\sin t)$ với $0 \le t \le 2\pi$, chạy ngược chiều kim đồng hồ. Với công thức thứ ba,
$$ \operatorname{area} = \frac{1}{2} \int_0^{2\pi} \big( a\cos t \cdot b\cos t - b\sin t \cdot (-a\sin t) \big) \, dt = \frac{1}{2} \int_0^{2\pi} ab \, dt = \pi ab . $$
Với $a = b = r$, đây là diện tích $\pi r^2$ của một hình tròn.
:::

## Công thức dây giày

Với một đa giác, tích phân đường trở thành một tổng hữu hạn. Cho các đỉnh của một đa giác là $\mathbf{p}_1 = (x_1, y_1), \dots, \mathbf{p}_n = (x_n, y_n)$, theo thứ tự ngược chiều kim đồng hồ, và đặt $\mathbf{p}_{n+1} = \mathbf{p}_1$.

::: proposition prop:shoelace (Công thức dây giày) {lean="none: chứng minh cần định lý Green tổng quát cho một đa giác, mà thư viện này chưa phát biểu"}
Nếu biên của đa giác là một đường cong đóng đơn, thì
$$ \operatorname{area} = \frac{1}{2} \sum_{i=1}^{n} \big( x_i \, y_{i+1} - x_{i+1} \, y_i \big) . $$ {#eq:green-shoelace}
:::

::: proof
Đa giác có thể được cắt thành các tam giác, là các miền sơ cấp, nên @prop:area-line-integral áp dụng được. Ta tính $\tfrac{1}{2} \int x \, dy - y \, dx$ theo từng cạnh. Cạnh từ $\mathbf{p}_i$ đến $\mathbf{p}_{i+1}$ là $\mathbf{p}_i + t(\mathbf{p}_{i+1} - \mathbf{p}_i)$ với $0 \le t \le 1$. Đặt $\Delta x = x_{i+1} - x_i$ và $\Delta y = y_{i+1} - y_i$. Khi đó $dx = \Delta x \, dt$ và $dy = \Delta y \, dt$, và
$$ x \, dy - y \, dx = \big( (x_i + t \Delta x) \Delta y - (y_i + t \Delta y) \Delta x \big) \, dt = (x_i \Delta y - y_i \Delta x) \, dt . $$
Các số hạng chứa $t$ triệt tiêu nhau. Vậy cạnh đó cho $\tfrac{1}{2}(x_i \Delta y - y_i \Delta x) = \tfrac{1}{2}(x_i y_{i+1} - x_{i+1} y_i)$, và tổng trên các cạnh là @eq:green-shoelace.
:::

Số hạng $\tfrac{1}{2}(x_i y_{i+1} - x_{i+1} y_i)$ là diện tích có dấu của tam giác có các đỉnh $\mathbf{0}$, $\mathbf{p}_i$ và $\mathbf{p}_{i+1}$. Nó bằng một nửa định thức của ma trận có các cột $\mathbf{p}_i$ và $\mathbf{p}_{i+1}$, và theo @thm:det-volume, giá trị tuyệt đối của nó bằng một nửa diện tích của hình bình hành dựng trên hai vectơ này. Dấu là dương khi $\mathbf{p}_{i+1}$ nằm theo chiều ngược chiều kim đồng hồ so với $\mathbf{p}_i$. Vậy công thức cộng các tam giác nhìn từ gốc tọa độ, có kể dấu. Một phép tịnh tiến đa giác không làm thay đổi diện tích của nó, nên ta có thể lấy các tam giác từ một điểm bất kỳ thay cho gốc tọa độ. @fig:green-shoelace cho thấy cách các tam giác âm loại bỏ các phần nằm ngoài đa giác. Tên gọi đến từ dạng của các tích khi ta viết các tọa độ thành hai cột: các tích $x_i y_{i+1}$ và $x_{i+1} y_i$ đan chéo nhau như dây của một chiếc giày. Quy tắc này là **công thức dây giày**.

::: figure fig:green-shoelace {fig=n2-shoelace width=0.95}
Công thức dây giày cho ngũ giác có các đỉnh $(0, 0)$, $(4, 0)$, $(5, 3)$, $(2, 5)$ và $(-1, 2)$, được tính từ điểm $\mathbf{o} = (8, 2)$ nằm ngoài ngũ giác thay cho gốc tọa độ. Ở bên trái là các tam giác từ $\mathbf{o}$ đến ba cạnh xa, có diện tích có dấu dương. Ở bên phải là các tam giác đến hai cạnh gần, có diện tích có dấu âm. Các tam giác dương phủ ngũ giác và thêm một phần nữa, và các tam giác âm loại bỏ đúng phần thừa đó. Tổng là diện tích 20.
:::

::: example ex:green-pentagon (Một ngũ giác)
Với ngũ giác của @fig:green-shoelace, năm số hạng $x_i y_{i+1} - x_{i+1} y_i$ là
$$ 0 \cdot 0 - 4 \cdot 0 = 0, \quad 4 \cdot 3 - 5 \cdot 0 = 12, \quad 5 \cdot 5 - 2 \cdot 3 = 19, \quad 2 \cdot 2 - (-1) \cdot 5 = 9, \quad (-1) \cdot 0 - 0 \cdot 2 = 0 . $$
Tổng của chúng là 40, nên diện tích là 20.
:::

::: algorithm alg:shoelace (Công thức dây giày)
1. cho các đỉnh $(x_1, y_1), \ldots, (x_n, y_n)$ của một đa giác
2. đặt $s = 0$
3. với $i = 1, \ldots, n$
4. | đặt $j = i + 1$, hoặc $j = 1$ khi $i = n$
5. | cộng $x_i y_j - x_j y_i$ vào $s$
6. trả về $s/2$
:::

Kết quả là diện tích có dấu: nó dương khi các đỉnh chạy ngược chiều kim đồng hồ và âm khi chúng chạy theo chiều kim đồng hồ. Hàm `Area` của các ví dụ làm theo thuật toán này.

```go file=examples/N2/shoelace/shoelace.go region=shoelace
n := len(x)
s := 0.0
for i := 0; i < n; i++ {
    j := (i + 1) % n // the next corner; the last corner is followed by the first
    s += x[i]*y[j] - x[j]*y[i]
}
return s / 2
```

Bài kiểm thử của nó kiểm tra ngũ giác, một lục giác hình chữ L có diện tích 3 và một hình vuông chạy theo chiều kim đồng hồ có diện tích có dấu $-1$. Nó cũng kiểm tra các $n$-giác đều nội tiếp trong đường tròn đơn vị, có diện tích $\tfrac{n}{2}\sin(2\pi/n)$:

```text
    n           area  pi - area
    6   2.5980762114   5.44e-01
   12   3.0000000000   1.42e-01
   96   3.1393502030   2.24e-03
 1000   3.1415719828   2.07e-05
```

Sai số giảm như $1/n^2$, vì $\tfrac{n}{2}\sin(2\pi/n) = \pi - \tfrac{2\pi^3}{3n^2} + \dots$ theo chuỗi Taylor của hàm sin.

::: pitfall pit:green-shoelace-simple (Một đa giác tự cắt)
Công thức @eq:green-shoelace cần một biên đóng đơn. Với một hình số tám, nó cho diện tích của vòng chạy ngược chiều kim đồng hồ trừ đi diện tích của vòng chạy theo chiều kim đồng hồ. Tổng quát, mỗi điểm được đếm với số vòng quấn của đa giác quanh nó, nên kết quả có thể bằng 0 với một đa giác bao quanh một diện tích lớn.
:::

## Máy đo diện tích

Một [máy đo diện tích]{.idx} là một dụng cụ cơ học đo diện tích của một miền trên bản đồ hoặc bản vẽ. Bạn di chuyển một đầu dò một vòng quanh biên của miền, và một bánh xe nhỏ ghi lại một số. Định lý Green giải thích vì sao số này tỉ lệ với diện tích.

@fig:green-planimeter cho thấy loại đơn giản nhất, máy đo diện tích tuyến tính. Một tay đòn có độ dài $L$ nối đầu dò $T = (x, y)$ với một khớp $E = (e, 0)$, khớp này trượt dọc theo trục $x$. Cho $\theta$ là góc của tay đòn, sao cho $x = e + L\cos\theta$ và $y = L\sin\theta$. Bánh xe gắn trên tay đòn, với trục quay dọc theo tay đòn. Nó lăn khi tay đòn di chuyển theo phương vuông góc với chính nó, và nó trượt mà không lăn khi tay đòn di chuyển dọc theo phương của chính nó. Vậy khi đầu dò dịch chuyển một đoạn $d\mathbf{r} = (dx, dy)$, một bánh xe tại đầu dò lăn một đoạn bằng thành phần của $d\mathbf{r}$ theo vectơ pháp tuyến đơn vị $\mathbf{n} = (-\sin\theta, \cos\theta)$ của tay đòn.

Chừng nào đầu dò còn ở trong dải $|y| < L$, góc $\theta$ nằm trong $(-\pi/2, \pi/2)$, với $\sin\theta = y/L$ và $\cos\theta = \sqrt{L^2 - y^2}/L$. Tổng quãng lăn của bánh xe là tích phân đường
$$ \int_{\partial D} \mathbf{n} \cdot d\mathbf{r} = \int_{\partial D} -\frac{y}{L} \, dx + \frac{\sqrt{L^2 - y^2}}{L} \, dy . $$
Hệ số thứ hai chỉ phụ thuộc vào $y$, nên đạo hàm riêng của nó theo $x$ bằng 0. Rot vô hướng của trường là $0 - (-1/L) = 1/L$. Theo định lý Green, quãng lăn bằng $\operatorname{area}(D)/L$. Dụng cụ nhân quãng lăn với $L$ và hiển thị diện tích.

::: figure fig:green-planimeter {fig=n2-planimeter width=0.8}
Một máy đo diện tích tuyến tính. Khớp $E$ trượt trên thanh ray nằm ngang, và tay đòn có độ dài $L$ nối nó với đầu dò $T$ trên biên của một elip. Bánh xe tại $T$ lăn theo chuyển động của $T$ dọc theo vectơ pháp tuyến $\mathbf{n}$ của tay đòn. Sau một vòng quanh elip, tổng quãng lăn bằng diện tích chia cho $L$.
:::

Một bánh xe tại một điểm khác của tay đòn, cách khớp một khoảng $\ell$, lăn một đoạn $\mathbf{n} \cdot d\mathbf{r} - (L - \ell) \, d\theta$. Góc $\theta$ trở về giá trị ban đầu sau một vòng, nên tích phân của số hạng thêm vào bằng 0, và vị trí của bánh xe không quan trọng. Hàm `Planimeter` của các ví dụ mô phỏng dụng cụ này trên một đa giác có nhiều cạnh ngắn. Bài kiểm thử của nó dùng elip có các bán trục 2 và 1 và một tay đòn có độ dài $L = 4$. Nó in ra số cạnh $m$, tích của $L$ với quãng lăn, và sai số so với diện tích $2\pi$:

```text
     m       L * roll      error
    16   6.1229349178   1.60e-01
    64   6.2730969811   1.01e-02
   256   6.2825545019   6.31e-04
  1024   6.2831458807   3.94e-05
```

::: check chk:green-area
1. Tính diện tích của tam giác có các đỉnh $(1, 1)$, $(4, 2)$ và $(2, 5)$ bằng công thức dây giày.
2. Dùng @eq:green-area để tính diện tích bên trong đường cong $(\cos t, \sin 2t)$ với $-\pi/2 \le t \le \pi/2$, vòng bên phải của một đường cong hình số tám.
:::
