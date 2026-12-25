---
title: "Các phương pháp nhanh và dữ liệu Fourier"
source: content/C6-signal-processing/10-compressed-sensing/08-cpsr-algorithms.md
source_hash: "7e8417d4"
translator: agent
reviewed_by: ""
---

Trong thực tế $N$ có thể là nhiều triệu. Khi đó ta không thể lưu một ma trận với các phần tử có phân phối chuẩn, và phương pháp đơn hình mất quá nhiều thời gian. Ta xét các ma trận có phép nhân nhanh, xét hai phương pháp chỉ dùng các tích với $A$ và $A^*$, và trở lại chiếc máy chụp ở đầu chương.

## Các hàng của ma trận Fourier

Máy chụp chọn các tần số, nên ma trận của nó gồm các hàng của ma trận Fourier. Một phép nhân với ma trận này tốn một lần biến đổi Fourier nhanh.

::: proposition prop:cpsr-fourier (Tần số ngẫu nhiên, phát biểu không chứng minh) {lean="none: the book states this result without a proof, and its proof needs chaining bounds for random processes that Mathlib does not have"}
Có một hằng số $C$ với tính chất sau. Cho $0 < \delta < 1$ và $m \ge C \delta^{-2} k (\log N)^4$. Chọn $m$ tần số $j_1, \dots, j_m$ từ $\{0, \dots, N - 1\}$, độc lập và với xác suất bằng nhau, và cho $A$ có các phần tử $\frac{1}{\sqrt m} e^{-2\pi i j_l n/N}$ với $1 \le l \le m$ và $0 \le n < N$. Khi đó $\delta_k \le \delta$ với xác suất ít nhất $1 - N^{-(\log N)^3}$.
:::

Có thể xem một chứng minh trong [@foucartrauhut2013, Chapter 12], và @exr:cpsr-fourier tường thuật về nó. Các hàng độc lập, nhưng các phần tử trong một hàng thì không. Vì vậy cận đuôi cho một vectơ yếu hơn @lem:cpsr-concentration, và cận hợp trên một lưới mất quá nhiều. Chứng minh cần một cách chọn lưới tinh hơn [@rudelsonvershynin2008]. Với $\delta$ cố định và xác suất gần $1$, Haviv và Regev đã hạ số mũ từ $4$ xuống $3$ [@havivregev2016]. Người ta chưa biết số mũ nhỏ nhất có thể.

## Phép tách

Theo đuổi cơ sở đòi hỏi chuẩn 1 nhỏ và đòi hỏi $Ax = y$. ADMM (@def:prox-admm) lần lượt xử lý hai đòi hỏi này. Ta viết bài toán với hai bản sao của ẩn, $x$ và $z$:
$$ \text{cực tiểu hóa } \lVert z \rVert_1 \quad \text{với ràng buộc} \quad Ax = y , \ \ x - z = 0 . $$
Một bước với tham số $\rho > 0$ chiếu lên tập nghiệm của $Ax = y$, áp dụng ngưỡng mềm, rồi hiệu chỉnh nhân tử $u$:
$$ \begin{aligned} x_{n+1} &= v + A^{\mathsf T} (A A^{\mathsf T})^{-1} (y - Av) , \qquad v = z_n - u_n , \\ z_{n+1} &= S_{1/\rho} (x_{n+1} + u_n) , \\ u_{n+1} &= u_n + x_{n+1} - z_{n+1} . \end{aligned} $$ {#eq:cpsr-splitting}

::: algorithm alg:cpsr-basis-pursuit (Theo đuổi cơ sở bằng phép tách)
Ma trận là một danh sách các cột của nó, và các hàng của nó phải độc lập tuyến tính. Chương trình tính thừa số tam giác của $AA^{\mathsf T}$ một lần và dùng nó trong mọi bước.

```go file=examples/C6/sensing/splitting.go region=splitting

// Splitting runs n steps of the method of multipliers for basis pursuit. The
// rows of A must be independent.
func Splitting(a [][]float64, y []float64, rho float64, n int) []float64 {
    l := factor(a) // A A^T = L L^T
    z, u := make([]float64, len(a)), make([]float64, len(a))
    for range n {
        v := make([]float64, len(a))
        for j := range v {
            v[j] = z[j] - u[j]
        }
        r := Image(a, v)
        for i := range r {
            r[i] = y[i] - r[i]
        }
        w := solve(l, r)
        for j := range v {
            x := v[j] + Dot(a[j], w) // the point of Ax = y next to v
            z[j] = sparse.Soft(x+u[j], 1/rho)
            u[j] += x - z[j]
        }
    }
    return z
}

```
:::

Theo @thm:prox-admm-convergence, $x_n - z_n \to 0$ và $\lVert z_n \rVert_1$ tiến đến chuẩn 1 nhỏ nhất. Vậy nếu theo đuổi cơ sở chỉ có một nghiệm, thì $z_n$ tiến đến nghiệm đó. Thừa số tam giác tốn khoảng $m^2 N$ phép tính, và mỗi bước tốn khoảng $4mN$. Trên $20$ cặp đầu tiên của @ex:cpsr-rows với $m = 64$ và với $\rho = 1$, $200$ bước tìm được $13$ vectơ với sai số không quá $10^{-6}$ ở mỗi thành phần, và $1000$ bước tìm được cả $20$. Phương pháp đơn hình, mà chúng tôi đã dùng để đếm, cho kết quả chính xác sau hữu hạn bước, nhưng mỗi bước thay đổi cả một bảng có $m$ hàng và $N$ cột.

## Lấy ngưỡng cứng lặp

Nếu ta biết $k$, có một phương pháp đơn giản hơn. **Lấy ngưỡng cứng lặp** thực hiện một bước gradient cho $\frac12 \lVert Ax - y \rVert^2$ rồi chỉ giữ lại $k$ thành phần lớn nhất. Cho $H_k(u)$ là vectơ trùng với $u$ ở $k$ thành phần có độ lớn lớn nhất và bằng $0$ ở các chỗ khác. Nếu có nhiều cách chọn, ta lấy một trong số đó. Phương pháp bắt đầu với $x_0 = 0$ và đặt
$$ x_{n+1} = H_k \big( x_n + A^* (y - A x_n) \big) . $$ {#eq:cpsr-hard}

::: algorithm alg:cpsr-hard-thresholding (Lấy ngưỡng cứng lặp)
Hàm `Hard` là $H_k$, và `Dot(a[j], r)` là thành phần thứ $j$ của $A^{\mathsf T} r$.

```go file=examples/C6/sensing/sensing.go region=threshold

// Threshold runs n steps of iterative hard thresholding for y = Ax, where x
// has at most k entries that are not 0.
func Threshold(a [][]float64, y []float64, k, n int) []float64 {
    x := make([]float64, len(a))
    for range n {
        r := Image(a, x)
        for i := range r {
            r[i] = y[i] - r[i]
        }
        u := make([]float64, len(a))
        for j := range a {
            u[j] = x[j] + Dot(a[j], r)
        }
        x = Hard(u, k)
    }
    return x
}

```
:::

::: theorem thm:cpsr-hard-thresholding (Sai số của phương pháp lấy ngưỡng cứng lặp) {lean="none: the error of iterative hard thresholding needs the best k-term approximation as an operator and the bound for products of sparse vectors, which the Lean files do not state"}
Cho $3k \le N$, cho $x \in \mathbb{K}^N$ là $k$-thưa, và cho $y = Ax + e$. Khi đó các vectơ trong @eq:cpsr-hard thỏa mãn
$$ \lVert x_{n+1} - x \rVert \le 2 \delta_{3k} \lVert x_n - x \rVert + 2 \sqrt{1 + \delta_{2k}} \, \lVert e \rVert . $$ {#eq:cpsr-hard-error}
Nếu $\delta_{3k} < \frac12$ và $e = 0$, thì $x_n \to x$.
:::

::: proof
Cho $u = x_n + A^* (y - A x_n)$, nên $x_{n+1} = H_k(u)$. Trong mọi vectơ $k$-thưa, $x_{n+1}$ là một vectơ gần $u$ nhất, và $x$ là $k$-thưa. Vậy $\lVert x_{n+1} - u \rVert^2 \le \lVert x - u \rVert^2$. Ta viết $x_{n+1} - u = v - (u - x)$ với $v = x_{n+1} - x$ và khai triển bình phương:
$$ \lVert v \rVert^2 \le 2 \operatorname{Re} \langle v, u - x \rangle . $$ {#eq:cpsr-hard-step}
Với $w = x_n - x$ ta có $y - A x_n = e - Aw$ và $u - x = w - A^* A w + A^* e$. Do đó
$$ \langle v, u - x \rangle = \langle v, w \rangle - \langle Av, Aw \rangle + \langle Av, e \rangle . $$
Các giá của $x$, $x_n$ và $x_{n+1}$ hợp lại có nhiều nhất $3k$ phần tử, và chúng chứa giá của $v$ và của $w$. Theo @lem:cpsr-disjoint, hai số hạng đầu khác nhau nhiều nhất $\delta_{3k} \lVert v \rVert \lVert w \rVert$. Vì $v$ là $2k$-thưa, số hạng cuối không vượt quá $\sqrt{1 + \delta_{2k}} \, \lVert v \rVert \lVert e \rVert$. Ta thay các điều này vào @eq:cpsr-hard-step và chia cho $\lVert v \rVert$. Nếu $v = 0$ thì không có gì phải chứng minh.
:::

Với $\delta_{3k} \le \frac14$, mỗi bước giảm sai số đi một nửa, và $20$ bước giảm sai số một triệu lần. Khi dữ liệu có sai số $e$, sai số sau $n$ bước không vượt quá $2^{-n} \lVert x - x_0 \rVert + 4 \sqrt{1 + \delta_{2k}} \, \lVert e \rVert$.

::: example ex:cpsr-hard (Lấy ngưỡng so với theo đuổi cơ sở)
Ta chạy $300$ bước với $k = 8$ và $N = 256$, trên $200$ cặp ngẫu nhiên cho mỗi $m$.

| $m$ | 64 | 96 | 128 | 160 | 192 |
| --- | --- | --- | --- | --- | --- |
| số vectơ tìm được, trong $200$ | 5 | 118 | 197 | 199 | 200 |

Theo đuổi cơ sở tìm được cả $200$ vectơ với $64$ hàng. Phương pháp đơn giản này cần số hàng gấp khoảng ba lần. Định lý của nó cũng không giải thích được các kết quả tốt. Với $m = 160$, một phép tìm kiếm ngẫu nhiên như trong @fig:cpsr-isometry cho $\delta_8 \ge 0.70$, nên $2\delta_{24} > 1$.
:::

## Một đường biên trong các thí nghiệm

@fig:cpsr-transition cho thấy một thí nghiệm với theo đuổi cơ sở khi $N = 128$ và với nhiều cặp $(m, k)$. Phía dưới một đường cong, gần như mọi vectơ ngẫu nhiên đều được tìm thấy, còn phía trên gần như không có vectơ nào. Miền nằm giữa thì hẹp. Đây là hiện tượng **chuyển pha của khôi phục thưa**. Với $m = 64$, cả $20$ vectơ được khôi phục với mọi $k \le 16$ đã thử, và $1$ trong $20$ vectơ với $k = 32$. Nếu $m$, $N$ và $k$ tăng theo các tỉ lệ cố định, miền này hẹp lại, và với các ma trận chuẩn ngẫu nhiên người ta tính được đường cong giới hạn [@donohotanner2009]. Trong các thí nghiệm của chúng tôi, công thức đơn giản $m = k \log \frac{eN}{k}$ gần với đường biên. Đây là một quy tắc rút ra từ các thí nghiệm với vectơ ngẫu nhiên, và nó tốt hơn nhiều so với các cận mà ta đã chứng minh cho mọi vectơ.

::: figure fig:cpsr-transition {fig=c6-cpsr-transition width=0.7}
Tỉ lệ các vectơ mà theo đuổi cơ sở tìm được từ $m$ phép đo ngẫu nhiên, trong số $20$ vectơ ngẫu nhiên trong $\mathbb{R}^{128}$ có $k$ thành phần khác không. Ô đậm nghĩa là mọi vectơ đều được tìm thấy. Đường cong là $m = k \log \frac{eN}{k}$.
:::

## Trở lại hình mẫu

Ta trở lại @fig:cpsr-scan. Ẩn là một bức ảnh $f$ với $128 \times 128 = 16\,384$ giá trị. Bản thân các giá trị không thưa, nhưng bức ảnh là hằng trên các miền lớn: chỉ $1004$ điểm khác với điểm bên phải hoặc điểm bên dưới. Vậy vectơ các hiệu là thưa. Chuẩn 1 của nó, trong đó hai hiệu tại một điểm được gộp lại thành một vectơ của mặt phẳng, là biến phân toàn phần của @sec:imgp-total-variation. Phương pháp là
$$ \text{cực tiểu hóa } \operatorname{TV}(g) \quad \text{với ràng buộc} \quad \hat g(\kappa) = \hat f(\kappa) \ \text{ với các tần số đã đo } \kappa . $$ {#eq:cpsr-tv}
ADMM giải bài toán này. Phép chiếu lên ràng buộc và bài toán bình phương tối thiểu cho các hiệu đều đơn giản khi viết theo tần số, và phép lấy ngưỡng tác động lên các hiệu tại từng điểm. Chúng tôi đã chạy $1500$ bước.

| số đường | tỉ lệ tần số đã đo | sai số khi đặt $0$ cho các tần số khác | sai số của @eq:cpsr-tv |
| --- | --- | --- | --- |
| 16 | 12.5 phần trăm | 37.6 phần trăm | 1.8 phần trăm |
| 17 | 14.0 phần trăm | 35.6 phần trăm | dưới $10^{-9}$ phần trăm |

Các định lý của ta nói gì về bức ảnh này? Không nói gì trực tiếp. Các tần số nằm trên các đường thẳng và không ngẫu nhiên. Vectơ thưa gồm các hiệu, và các hiệu này phải khớp với nhau thành một bức ảnh. Và $m = 2049$ phép đo cho khoảng $1000$ bước nhảy thì khác xa các con số trong các chứng minh. Lý thuyết giải thích vì sao một phương pháp như vậy có thể thành công, và với những ma trận nào thì nó chắc chắn thành công. Việc nó thành công với lần chụp này là một quan sát. Một thí nghiệm cùng loại, với $22$ đường, nằm ở đầu bài báo của Candès, Romberg và Tao [@candesrombergtao2006], và các máy chụp trong bệnh viện dùng ý tưởng này với các tập tần số khác [@lustig2007].

::: check chk:cpsr-algorithms
1. Phương pháp lấy ngưỡng cứng lặp trả về vectơ nào sau một bước nếu $A$ là một ma trận trực giao?
2. Giả sử $\delta_{3k} = 0.1$ và $e = 0$. Sau bao nhiêu bước thì sai số không vượt quá $10^{-6} \lVert x \rVert$?
3. Vì sao tập các tần số đã đo phải chứa tần số $0$ thì @eq:cpsr-tv mới có thể chỉ có một nghiệm?
:::
