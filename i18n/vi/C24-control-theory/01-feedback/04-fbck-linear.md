---
title: Hệ tuyến tính, chính xác và xấp xỉ
source: content/C24-control-theory/01-feedback/04-fbck-linear.md
source_hash: "895d4d19"
translator: agent
reviewed_by: ""
---

Chiếc xe của Mục 1.2 tuân theo $x_1' = x_2$, $x_2' = u$. Ở dạng ma trận, đây là $x' = A x + B u$ với
$$ A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ 1 \end{bmatrix} . $$
Phần lớn cuốn sách này làm việc với các hệ tuyến tính như vậy. Chúng xuất hiện theo hai cách: là định luật chính xác của một cỗ máy đơn giản, và là phần cấp một của một hệ phi tuyến gần một điểm cân bằng. Máy tính thêm vào một dạng thứ ba, vì nó chỉ thay đổi điều khiển tại các nhịp đồng hồ của nó.

## Hệ tuyến tính

Một hệ tuyến tính là hệ điều khiển
$$ x' = A x + B u , \qquad y = C x + D u , $$ {#eq:fbck-linear-system}
với $X = \mathbb{R}^n$, $U \subseteq \mathbb{R}^m$ và các ma trận thực $A \in \mathbb{R}^{n \times n}$, $B \in \mathbb{R}^{n \times m}$, $C \in \mathbb{R}^{p \times n}$ và $D \in \mathbb{R}^{p \times m}$. Vectơ $y \in \mathbb{R}^p$ là đầu ra, tức là phần của trạng thái và điều khiển mà ta đo. Vế phải $A x + B u$ thỏa giả thiết của @cor:fbck-linear-growth, nên mỗi nghiệm sống lâu bằng điều khiển của nó.

Với $A$ hằng, ma trận nghiệm chính của @prop:fbck-linear là $\Phi(t, s) = e^{A (t - s)}$, tức là [[matrix-exponential|hàm mũ ma trận]]. Thật vậy, theo @prop:lsys-exp-derivative, $t \mapsto e^{A (t - s)}$ có đạo hàm $A e^{A (t - s)}$ và có giá trị $I$ tại $t = s$, và phần 1 của @prop:fbck-linear cho tính duy nhất. Với $b = B u$, @eq:fbck-variation trở thành
$$ x(t) = e^{A (t - t_0)} x^0 + \int_{t_0}^t e^{A (t - s)} B u(s) \, ds . $$ {#eq:fbck-linear-solution}

## Tuyến tính hóa

::: definition def:fbck-linearization (Tuyến tính hóa) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $x' = f(x, u)$ là một hệ điều khiển với $f$ thuộc lớp $C^1$ trên $X \times \mathbb{R}^m$. Cho $\bar x \in X$ và $\bar u \in U$ với $f(\bar x, \bar u) = 0$, để $x = \bar x$ là một nghiệm với điều khiển hằng $\bar u$. Với $A = D_x f(\bar x, \bar u)$ và $B = D_u f(\bar x, \bar u)$, **hệ điều khiển tuyến tính hóa** tại $(\bar x, \bar u)$ là $\xi' = A \xi + B v$. Ở đây $\xi$ thay cho $x - \bar x$, và $v$ thay cho $u - \bar u$.
:::

Với điều khiển cố định $\bar u$, đây là [[linearization|tuyến tính hóa]] của $x' = f(x, \bar u)$ tại điểm cân bằng $\bar x$ của nó, với điều khiển là một biến thứ hai. @thm:fbck-variational làm cho mối liên hệ này chính xác. Tại cặp $(\bar x, \bar u)$, đạo hàm của ánh xạ điểm cuối là
$$ D E_T(\bar x, \bar u)(\eta, v) = e^{A T} \eta + \int_0^T e^{A (T - s)} B v(s) \, ds , $$
vì ở đây $A(s) = A$ và $B(s) = B$ là hằng. Đây là điểm cuối của hệ tuyến tính hóa từ $\xi(0) = \eta$ dưới điều khiển $v$. Vậy hệ tuyến tính hóa mô tả thay đổi cấp một của điểm cuối, khi điểm xuất phát và điều khiển thay đổi ít.

## Điều khiển hằng trên từng bước

Máy tính đọc trạng thái tại các thời điểm $k h$, với một bước $h > 0$ và $k = 0, 1, 2, \dots$, và giữ điều khiển của nó không đổi cho tới lần đọc tiếp theo.

::: proposition prop:fbck-sampling (Lấy mẫu một hệ tuyến tính) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $x$ là nghiệm của $x' = A x + B u$, trong đó $u(t) = u_k$ với $t \in [k h, (k + 1) h)$ và $k \ge 0$. Khi đó $x_k = x(k h)$ thỏa
$$ x_{k + 1} = A_d x_k + B_d u_k , \qquad A_d = e^{A h} , \quad B_d = \int_0^h e^{A s} \, ds \, B . $$ {#eq:fbck-sampled}
Nếu $A$ khả nghịch, thì $B_d = A^{-1} (e^{A h} - I) B$.
:::

::: proof
Áp dụng @eq:fbck-linear-solution từ $t_0 = k h$ tới $t = (k + 1) h$. Trên khoảng này điều khiển bằng $u_k$, trừ tại một điểm, nên
$$ x_{k + 1} = e^{A h} x_k + \int_{k h}^{(k + 1) h} e^{A ((k + 1) h - s)} \, ds \, B u_k . $$
Phép đổi biến $\sigma = (k + 1) h - s$ biến tích phân thành $\int_0^h e^{A \sigma} \, d\sigma$. Nếu $A$ khả nghịch, thì theo @prop:lsys-exp-derivative, $s \mapsto A^{-1} e^{A s}$ có đạo hàm $e^{A s}$, và các giá trị của nó tại $h$ và $0$ cho khẳng định cuối.
:::

Cặp phương trình @eq:fbck-sampled là **hệ lấy mẫu** với bước $h$. Đó là một hệ trong thời gian rời rạc, và từ đây trở đi các hệ như vậy đứng cạnh các hệ trong thời gian liên tục. Giữa các lần đọc, trạng thái vẫn chuyển động theo @eq:fbck-linear-solution, nhưng hệ lấy mẫu chỉ thấy nó tại các thời điểm $k h$.

## Ví dụ

Với chiếc xe, $A^2 = 0$, nên chuỗi của $e^{A s}$ dừng sau hai số hạng và $e^{A s} = I + A s$. Khi đó
$$ A_d = \begin{bmatrix} 1 & h \\ 0 & 1 \end{bmatrix} , \qquad B_d = \int_0^h \begin{bmatrix} s \\ 1 \end{bmatrix} ds = \begin{bmatrix} h^2 / 2 \\ h \end{bmatrix} . $$
Đây là quy tắc của một vật dưới một lực không đổi: vị trí tăng thêm $h$ lần vận tốc cộng $h^2 / 2$ lần gia tốc. Ở đây $A$ không khả nghịch, và công thức $A^{-1} (e^{A h} - I) B$ không có nghĩa. Tích phân trong @eq:fbck-sampled vẫn cho $B_d$.

Một chương trình lấy cả hai ma trận từ một hàm mũ. Cho $M$ là ma trận vuông có các khối $A$ và $B$ ở hàng khối thứ nhất và các số không ở bên dưới. Khi đó với $k \ge 1$, $M^k$ có các khối $A^k$ và $A^{k - 1} B$ ở hàng khối thứ nhất, và các số không ở bên dưới. Vì $\sum_{k \ge 1} h^k A^{k - 1} / k! = \int_0^h e^{A s} \, ds$, hàng khối thứ nhất của $e^{M h}$ là $(A_d, B_d)$. Hàm `Sample` dùng điều này, và các kiểm thử của hàm này kiểm tra chiếc xe với ba bước $h$.

```go file=examples/C24/simulate/sample.go region=sample
func Sample(A, B Matrix, h float64) (Ad, Bd Matrix) {
    n, m := len(A), len(B[0])
    M := Zeros(n+m, n+m)
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            M[i][j] = A[i][j] * h
        }
        for j := 0; j < m; j++ {
            M[i][n+j] = B[i][j] * h
        }
    }
    E := Expm(M)
    Ad, Bd = Zeros(n, n), Zeros(n, m)
    for i := 0; i < n; i++ {
        copy(Ad[i], E[i][:n])
        copy(Bd[i], E[i][n:])
    }
    return Ad, Bd
}
```

Bây giờ đặt cây chổi của Mục 1.1 lên một chiếc xe có vị trí $p$ và có gia tốc $u$ do ta chọn. Định luật Newton trong hệ quy chiếu gắn với xe cho
$$ p'' = u , \qquad \theta'' = \frac{g}{\ell} \sin \theta - \frac{u}{\ell} \cos \theta . $$
Với trạng thái $x = (p, p', \theta, \theta')$, cây chổi đứng thẳng và đứng yên là cặp $\bar x = 0$, $\bar u = 0$. Các đạo hàm của $\frac{g}{\ell} \sin \theta - \frac{u}{\ell} \cos \theta$ tại $\theta = 0$, $u = 0$ là $g / \ell$ theo $\theta$ và $-1 / \ell$ theo $u$. Vậy hệ tuyến tính hóa có
$$ A = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & g / \ell & 0 \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ 1 \\ 0 \\ -1 / \ell \end{bmatrix} . $$
Nếu ta đo vị trí và góc, thì $C$ có các hàng $(1, 0, 0, 0)$ và $(0, 0, 1, 0)$, và $D = 0$.

Tuyến tính hóa có thể làm mất điều quan trọng. Hệ $x' = u^3$ với $U = \mathbb{R}$ có $f(0, 0) = 0$, và $A = 0$ và $B = 0$ tại $(0, 0)$. Hệ tuyến tính hóa $\xi' = 0$ không thể chuyển động, nhưng chính hệ ban đầu tới được mọi điểm $x^1$ tại thời điểm $1$ với điều khiển hằng $u = (x^1 - x^0)^{1/3}$.

::: check chk:fbck-linear
1. Cho $A_d$ và $B_d$ của chiếc xe với bước $h = 0.5$.
2. Tuyến tính hóa $x' = x - x^3 + u$ tại các cặp $(0, 0)$ và $(1, 0)$.
3. Lấy mẫu $x' = -x + u$ với bước $h$.
:::
