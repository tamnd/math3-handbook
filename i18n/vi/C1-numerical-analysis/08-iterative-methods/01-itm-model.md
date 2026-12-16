---
title: Bài toán mẫu
source: content/C1-numerical-analysis/08-iterative-methods/01-itm-model.md
source_hash: "0702809a"
translator: agent
reviewed_by: ""
---

Lấy một sợi dây dài 1, cố định ở hai đầu, chịu một tải $f(x)$. Độ dịch chuyển $u$ của nó là nghiệm của $-u'' = f$ trên $(0, 1)$ với $u(0) = u(1) = 0$. Đặt $m$ điểm $x_j = jh$ bên trong khoảng, với $h = 1/(m + 1)$, và thay $u''(x_j)$ bằng sai phân trung tâm cấp hai của Chương 6. Khi đó các ẩn $u_j \approx u(x_j)$ là nghiệm của $m$ phương trình
$$ \frac{-u_{j - 1} + 2 u_j - u_{j + 1}}{h^{2}} = f(x_j) , \qquad j = 1, \dots, m , \qquad u_0 = u_{m + 1} = 0 . $$ {#eq:itm-1d}
Theo @prop:qdr-central-error, các phương trình chính xác đến bậc $h^{2}$. Trong một chiều, thuật toán Thomas của Chương 7 giải chúng với $8m$ flop; trong hai và ba chiều, các hệ khó hơn nhiều.

## Toán tử Laplace rời rạc

Trên hình vuông đơn vị, phương trình Poisson $-\Delta u = -u_{xx} - u_{yy} = f$ với $u = 0$ trên biên mô tả một màng chịu tải, hoặc nhiệt độ dừng của một tấm phẳng được đốt nóng. Dùng các điểm lưới $(jh, ih)$ với $1 \le i, j \le m$, và sai phân trung tâm theo mỗi hướng.

::: definition def:itm-discrete-laplacian (Toán tử Laplace rời rạc)
Cho $m \ge 1$ và $h = 1/(m + 1)$. **Toán tử Laplace rời rạc** một chiều là ma trận cỡ $m \times m$
$$ A_1 = \frac{1}{h^{2}} \begin{pmatrix} 2 & -1 & & \\ -1 & 2 & \ddots & \\ & \ddots & \ddots & -1 \\ & & -1 & 2 \end{pmatrix} . $$
Toán tử Laplace rời rạc hai chiều là ma trận $A_2$ cấp $n = m^{2}$ biến các giá trị lưới $u_{ij}$, $1 \le i, j \le m$, thành
$$ (A_2 u)_{ij} = \frac{4 u_{ij} - u_{i - 1, j} - u_{i + 1, j} - u_{i, j - 1} - u_{i, j + 1}}{h^{2}} , $$ {#eq:itm-five-point}
trong đó $u_{ij} = 0$ khi $i$ hoặc $j$ bằng 0 hoặc $m + 1$. Hệ $A_2 u = f$, với $f_{ij} = f(jh, ih)$, là [bài toán mẫu]{.idx} của chương này.
:::

Công thức @eq:itm-five-point là [khuôn]{.idx} năm điểm: trọng số 4 tại điểm đó và $-1$ tại bốn điểm lân cận của nó. Nếu đánh số các ẩn theo từng hàng, với $u_{ij}$ ở vị trí $(i - 1) m + j$, thì $A_2$ là ma trận ba đường chéo khối:
$$ A_2 = \frac{1}{h^{2}} \begin{pmatrix} T & -I & & \\ -I & T & \ddots & \\ & \ddots & \ddots & -I \\ & & -I & T \end{pmatrix} , \qquad T = \begin{pmatrix} 4 & -1 & & \\ -1 & 4 & \ddots & \\ & \ddots & \ddots & -1 \\ & & -1 & 4 \end{pmatrix} , $$
với $m$ khối cấp $m$. @fig:itm-laplacian cho thấy khuôn và mẫu phần tử khác không với $m = 4$. Theo ngôn ngữ của Chương 7, $A_2$ là một ma trận băng với độ rộng băng $p = q = m$, và nó có nhiều nhất năm phần tử khác không trên một hàng.

::: figure fig:itm-laplacian {fig=c1-itm-laplacian width=0.85}
(a) Khuôn năm điểm của @eq:itm-five-point. (b) Mẫu phần tử khác không của $h^{2} A_2$ với $m = 4$, đánh số theo từng hàng: đường chéo (màu nhấn) bằng 4, các phần tử được đánh dấu khác bằng $-1$, và các đường kẻ ngăn cách các khối $4 \times 4$.
:::

Một phương pháp lặp không cần ma trận dưới dạng một mảng. Nó cần một hàm tính $y = A_2 x$. Phương thức Go `Apply` của kiểu `Grid` đọc khuôn trực tiếp từ lưới:

```go file=examples/C1/iterative/iterative.go region=laplacian-2d
for i := 0; i < m; i++ {
    for j := 0; j < m; j++ {
        k := i*m + j
        v := 4 * x[k]
        if i > 0 {
            v -= x[k-m] // the neighbour below
        }
        if i < m-1 {
            v -= x[k+m] // the neighbour above
        }
        if j > 0 {
            v -= x[k-1] // the neighbour on the left
        }
        if j < m-1 {
            v -= x[k+1] // the neighbour on the right
        }
        y[k] = s * v
    }
}
```

Ví dụ: với $m = 1{,}000$, bài toán mẫu có $n = 10^{6}$ ẩn, và một phép nhân tốn khoảng $6n = 6 \cdot 10^{6}$ flop và không cần bộ nhớ nào ngoài hai vectơ.

Phản ví dụ: ma trận $\frac{1}{h^{2}} \operatorname{tridiag}(-1, 2, -1)$ thêm $-1$ ở hai góc, là ma trận của một sợi dây tuần hoàn, không phải là một toán tử Laplace rời rạc theo nghĩa của @def:itm-discrete-laplacian. Nó suy biến: mọi hàng có tổng bằng 0, nên vectơ gồm toàn số một nằm trong hạt nhân của nó.

## Giá trị riêng và vectơ riêng

Bài toán mẫu là một trong số ít ma trận lớn mà ta biết các giá trị riêng dưới dạng tường minh.

::: proposition prop:itm-laplacian-eigen (Giá trị riêng của toán tử Laplace rời rạc)
Cho $h = 1/(m + 1)$.

1. Với $k = 1, \dots, m$, vectơ $v_k$ có các thành phần $(v_k)_j = \sin(jk\pi h)$ là một vectơ riêng của $A_1$ với giá trị riêng $\lambda_k = \frac{4}{h^{2}} \sin^{2} \frac{k\pi h}{2}$. Đây là tất cả các giá trị riêng, và $0 < \lambda_1 < \dots < \lambda_m$.
2. Với $1 \le k, l \le m$, hàm lưới $v_{kl}$ có các giá trị $\sin(jk\pi h) \sin(il\pi h)$ là một vectơ riêng của $A_2$ với giá trị riêng $\lambda_k + \lambda_l$. Đây là tất cả các giá trị riêng của $A_2$.
3. $A_1$ và $A_2$ đối xứng xác định dương, và cả hai có số điều kiện $\kappa_2 = \cot^{2} \frac{\pi h}{2}$, nên $\kappa_2 \approx \frac{4}{\pi^{2} h^{2}}$ khi $h \to 0$.
:::

::: proof
1. Đặt $\theta = k\pi h$. Đồng nhất thức $\sin((j - 1)\theta) + \sin((j + 1)\theta) = 2 \sin(j\theta) \cos\theta$ cho
$$ -\sin((j - 1)\theta) + 2 \sin(j\theta) - \sin((j + 1)\theta) = (2 - 2\cos\theta) \sin(j\theta) = 4 \sin^{2} \tfrac{\theta}{2} \, \sin(j\theta) . $$
Với $j = 1$, số hạng đầu là $\sin 0 = 0$, và với $j = m$, số hạng cuối là $\sin((m + 1)k\pi h) = \sin(k\pi) = 0$. Vậy đồng nhất thức là hàng $j$ của $h^{2} A_1 v_k = 4 \sin^{2}(\theta/2) v_k$ với mọi $j$, kể cả hàng đầu và hàng cuối, nơi $A_1$ chỉ có hai phần tử. Vectơ $v_k$ khác không, vì $(v_k)_1 = \sin(k\pi h) > 0$. Các góc $k\pi h/2$ nằm trong $(0, \pi/2)$, nơi $\sin^{2}$ tăng, nên $m$ giá trị riêng phân biệt và dương, và chúng là tất cả các giá trị riêng của ma trận cỡ $m \times m$ là $A_1$.

2. Công thức năm điểm là tổng của công thức một chiều theo $j$ (dọc một hàng của lưới) và theo $i$ (dọc một cột): $(A_2 u)_{ij} = h^{-2}(2u_{ij} - u_{i, j - 1} - u_{i, j + 1}) + h^{-2}(2u_{ij} - u_{i - 1, j} - u_{i + 1, j})$. Với $u = v_{kl}$, phần thứ nhất là $\lambda_k v_{kl}$ theo mục 1 áp dụng theo $j$ với $i$ cố định, và phần thứ hai là $\lambda_l v_{kl}$. $m^{2}$ vectơ $v_{kl}$ trực giao với nhau, vì các $v_k$ là các vectơ riêng của ma trận đối xứng $A_1$ ứng với các giá trị riêng phân biệt, và $v_{kl}$ là tích của $v_k$ theo $j$ và $v_l$ theo $i$. Vậy chúng là một cơ sở của $\mathbb{R}^{n}$, và không có giá trị riêng nào khác.

3. Cả hai ma trận đối xứng với các giá trị riêng dương, nên chúng xác định dương, và $\kappa_2$ là giá trị riêng lớn nhất chia cho giá trị riêng nhỏ nhất. Với $A_1$, thương này là $\sin^{2}(m\pi h/2) / \sin^{2}(\pi h/2)$. Vì $m\pi h/2 = \pi/2 - \pi h/2$, tử số là $\cos^{2}(\pi h/2)$, và thương là $\cot^{2}(\pi h/2)$. Với $A_2$, thương là $2\lambda_m / 2\lambda_1$, cùng một số. Cuối cùng, $\cot x \approx 1/x$ với $x$ nhỏ.
:::

@fig:itm-eigenvectors cho thấy ba vectơ riêng với $m = 7$. Các vectơ trơn, với $k$ nhỏ, có giá trị riêng nhỏ. Vectơ với $k = m$ đổi dấu từ mỗi điểm sang điểm kế tiếp và có giá trị riêng lớn nhất. Theo ngôn ngữ của Chương 5, các vectơ riêng là các sóng sin rời rạc, và chỉ số $k$ là một tần số.

::: figure fig:itm-eigenvectors {fig=c1-itm-eigenvectors width=0.95}
Các vectơ riêng $v_1$, $v_2$ và $v_7$ của $A_1$ với $m = 7$, $h = 1/8$: các giá trị lưới (màu nhấn) nằm trên các đường cong $\sin(k\pi x)$, và các chấm rỗng là các giá trị biên 0. Dưới mỗi khung là $\lambda_k h^{2} = 4 \sin^{2}(k\pi/16)$. Vectơ trơn có giá trị riêng nhỏ nhất, và vectơ đi zíc zắc từ điểm này sang điểm kia có giá trị riêng lớn nhất.
:::

Ví dụ: với lưới ở đầu chương, $m = 64$ và $h = 1/65$. Giá trị riêng nhỏ nhất của $A_2$ là $\frac{8}{h^{2}} \sin^{2} \frac{\pi h}{2} \approx 2\pi^{2} \approx 19.7$, giá trị riêng lớn nhất khoảng $8/h^{2} \approx 33{,}800$, và $\kappa_2 = \cot^{2}(\pi/130) \approx 1{,}712$. Với $m = 1{,}000$, $\kappa_2 \approx 4 \cdot 10^{5}$. Số điều kiện tăng như $h^{-2}$: chia đôi $h$ thì nhân nó với 4.

::: pitfall pit:itm-not-near-singular
Số điều kiện lớn không có nghĩa là $A_2$ gần suy biến. Giá trị riêng nhỏ nhất tiến đến $2\pi^{2}$, không tiến đến 0. Sự tăng của $\kappa$ đến từ giá trị riêng lớn nhất $8/h^{2}$, ứng với các vectơ zíc zắc mà phương trình vi phân không quan tâm đến. Tuy vậy, chính các giá trị riêng này quyết định tốc độ của các phép lặp đơn giản ở dưới.
:::

## Vì sao không dùng phép khử?

Phân tích Cholesky băng tốn khoảng $n p^{2}$ flop với độ rộng băng $p$, và nhân tử lấp đầy băng (@prop:dls-band-lu, @fig:dls-laplacian-fill). Trong hai chiều, $p = m = n^{1/2}$: nhân tử có $n^{3/2}$ phần tử và tốn $n^{2}$ flop, với $m = 1{,}000$ điều này nghĩa là 8 gigabyte và $10^{12}$ flop. Trong ba chiều, độ rộng băng là $m^{2} = n^{2/3}$, nhân tử có $n^{5/3}$ phần tử và tốn $n^{7/3}$ flop. Các thứ tự tốt hơn làm giảm phần lấp đầy, nhưng không loại bỏ được nó.

Một phương pháp lặp lưu một vài vectơ độ dài $n$ và làm khoảng $10n$ flop mỗi bước. Phần còn lại của chương này nói về số bước.

::: check chk:itm-model
1. Với $m = 100$, $A_2$ có bao nhiêu ẩn và bao nhiêu phần tử khác không?
2. Với $m = 1$, $A_1$ và $A_2$ là gì, và các giá trị riêng của chúng là gì?
3. Khi $h$ chia cho 10, $\kappa_2(A_2)$ tăng khoảng bao nhiêu lần?
:::
