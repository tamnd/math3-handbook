---
title: Hàm hiệp phương sai
source: content/P4-stochastic-processes/09-gaussian-processes/02-gpr-covariance.md
source_hash: "9e5f4152"
translator: agent
reviewed_by: ""
---

Nhắc lại từ P3 rằng $(X_t)_{t \in T}$ là một [[gaussian-process|quá trình Gauss]] khi mỗi vectơ $(X_{t_1}, \ldots, X_{t_n})$ là một vectơ Gauss (@def:brown-gaussian-process). Tập chỉ số $T$ có thể là một tập khác rỗng bất kỳ. Một quá trình như vậy được gọi là quy tâm khi mọi kỳ vọng của nó bằng $0$.

::: definition def:gpr-covariance-function (Hàm hiệp phương sai)
Cho $T$ là một tập khác rỗng. Một hàm $K \colon T \times T \to \mathbb{R}$ là một **hàm hiệp phương sai** trên $T$ nếu $K(s, t) = K(t, s)$ với mọi $s, t \in T$, và
$$ \sum_{i=1}^{n} \sum_{j=1}^{n} a_i a_j K(t_i, t_j) \ge 0 $$ {#eq:gpr-psd}
với mọi $n \ge 1$, mọi $t_1, \ldots, t_n \in T$ và mọi số thực $a_1, \ldots, a_n$.
:::

::: lean def:gpr-covariance-function
:::

Nói cách khác, mỗi ma trận $(K(t_i, t_j))$ đối xứng và nửa xác định dương.

::: theorem thm:gpr-existence (Hàm hiệp phương sai và quá trình Gauss)
Cho $T$ là một tập khác rỗng.

1. Nếu $(X_t)_{t \in T}$ là một quá trình thực với $\mathbb{E}[X_t^2] < \infty$ với mọi $t$, thì $K(s, t) = \operatorname{Cov}(X_s, X_t)$ là một hàm hiệp phương sai.
2. Với mỗi hàm hiệp phương sai $K$ trên $T$ và mỗi $m \colon T \to \mathbb{R}$, tồn tại một quá trình Gauss có kỳ vọng $m$ và hiệp phương sai $K$. Mọi quá trình như vậy có cùng các phân phối hữu hạn chiều.
:::

::: proof
1. Hiệp phương sai có tính đối xứng, và tổng kép trong @eq:gpr-psd bằng $\operatorname{Var}\big( \sum_i a_i X_{t_i} \big) \ge 0$.

2. Đây là phần 2 của @cor:kext-existence, cùng với chứng minh của nó. Với một tập hữu hạn $J \subseteq T$, ma trận $K_J = (K(s, t))_{s, t \in J}$ đối xứng và nửa xác định dương, nên có một vectơ Gauss với phân phối $\mu_J = \mathcal{N}(m_J, K_J)$, trong đó $m_J = (m(t))_{t \in J}$ (@prop:lind-gaussian-linear). Việc bỏ đi một số tọa độ là một ánh xạ tuyến tính. Vậy với $I \subseteq J$, ảnh của $\mu_J$ trên $\mathbb{R}^I$ là $\mathcal{N}(m_I, K_I) = \mu_I$, và họ $(\mu_J)$ là một họ xạ ảnh. Theo @cor:kext-existence, có một quá trình với các phân phối hữu hạn chiều này. Quá trình đó là quá trình Gauss, có kỳ vọng $m$ và hiệp phương sai $K$. Một vectơ Gauss được xác định bởi kỳ vọng và ma trận hiệp phương sai của nó (@def:lind-gaussian-vector), nên không có cách chọn nào khác cho các $\mu_J$.
:::

::: lean thm:gpr-existence
:::

Các ma trận $K_J$ không nhất thiết khả nghịch. Với $n$ thời điểm khác nhau, $K_J$ suy biến khi và chỉ khi có một tổ hợp $\sum a_i X_{t_i}$ với $a \ne 0$ bằng hằng số hầu chắc chắn. Chuyển động Brown có điều này tại thời điểm $0$, nơi $B_0 = 0$. Vì vậy một công thức chứa $K_J^{-1}$ cần một giả thiết mạnh hơn: @eq:gpr-psd với dấu $> 0$ cho các thời điểm khác nhau và $a \ne 0$.

## Hiệp phương sai mới từ hiệp phương sai cũ

::: proposition prop:gpr-closure (Các phép toán trên hàm hiệp phương sai)
Cho $K_1$ và $K_2$ là các hàm hiệp phương sai trên $T$.

1. Hàm $a K_1 + b K_2$ là một hàm hiệp phương sai với mọi $a, b \ge 0$.
2. Tích $K_1(s, t) K_2(s, t)$ là một hàm hiệp phương sai.
3. Nếu các hàm hiệp phương sai $K_n$ hội tụ tại mỗi điểm $(s, t)$ đến một giới hạn hữu hạn $K(s, t)$, thì $K$ là một hàm hiệp phương sai.
4. Với mỗi $f \colon T \to \mathbb{R}$, hàm $f(s) K_1(s, t) f(t)$ là một hàm hiệp phương sai trên $T$. Với mỗi ánh xạ $g \colon S \to T$, hàm $K_1(g(s), g(t))$ là một hàm hiệp phương sai trên $S$.
:::

::: proof
Theo @thm:gpr-existence, có các quá trình Gauss quy tâm $X$ và $Y$ với các hiệp phương sai $K_1$ và $K_2$. Ta lấy chúng độc lập, trên một không gian tích.

1. Quá trình $\sqrt{a} X_t + \sqrt{b} Y_t$ có hiệp phương sai $a K_1 + b K_2$.
2. Quá trình $X_t Y_t$ có kỳ vọng $0$. Nhờ tính độc lập, $\mathbb{E}[X_s Y_s X_t Y_t] = K_1(s, t) K_2(s, t)$, và đại lượng này hữu hạn.
3. Tính đối xứng và bất đẳng thức @eq:gpr-psd chỉ chứa hữu hạn giá trị của $K_n$, nên chúng vẫn đúng khi qua giới hạn.
4. Đây là các hiệp phương sai của $f(t) X_t$ và của $X_{g(s)}$.
:::

::: lean prop:gpr-closure
:::

::: example ex:gpr-four-covariances (Bốn hàm hiệp phương sai)
@fig:gpr-kernels vẽ các quỹ đạo cho mỗi hàm.

1. Chuyển động Brown có hiệp phương sai $\min(s, t)$ trên $[0, \infty)$.
2. Cho $\lambda > 0$. Trên $\mathbb{R}$ ta có $e^{-\lambda |s - t|} = e^{-\lambda s} \min(e^{2 \lambda s}, e^{2 \lambda t}) \, e^{-\lambda t}$. Đây là phần 4 với $g(t) = e^{2 \lambda t}$ và $f(t) = e^{-\lambda t}$.
3. Cho $Z$ là một biến chuẩn tắc. Hàm $1$ là hiệp phương sai của quá trình hằng $Z$, và $st$ là hiệp phương sai của $tZ$. Theo các phần 1 đến 3, $e^{st} = \sum_k (st)^k / k!$ là một hàm hiệp phương sai trên $\mathbb{R}$. Cho $\ell > 0$. Khi đó
$$ e^{-(s - t)^2 / (2 \ell^2)} = e^{-s^2/(2\ell^2)} \, e^{st / \ell^2} \, e^{-t^2/(2\ell^2)} $$
cũng là một hàm hiệp phương sai, theo phần 4. Nó được gọi là hiệp phương sai mũ bình phương với độ dài $\ell$.
4. Hàm $\cos(2\pi(s - t)) = \cos 2\pi s \cos 2\pi t + \sin 2\pi s \sin 2\pi t$ là tổng của hai hàm có dạng $f(s) f(t)$. Như trong 3, $\exp(\cos(2\pi(s - t))/\ell^2)$ là một hàm hiệp phương sai. Vì $\cos 2x = 1 - 2 \sin^2 x$, hàm sau đây cũng vậy:
$$ \exp\Big( -\frac{2 \sin^2(\pi (s - t))}{\ell^2} \Big) = e^{-1/\ell^2} \exp\Big( \frac{\cos(2\pi(s - t))}{\ell^2} \Big) . $$ {#eq:gpr-periodic}
Một quá trình Gauss quy tâm với hiệp phương sai này có $\operatorname{Var}(X_{t+1} - X_t) = 0$. Vậy nó tuần hoàn với chu kỳ $1$, hầu chắc chắn tại mỗi thời điểm.
:::

::: figure fig:gpr-kernels {fig=p4-gpr-kernels width=1.0 panels=4}
Ba quỹ đạo mô phỏng trên $[0, 3]$ cho mỗi hàm trong bốn hàm hiệp phương sai: (a) $\min(s, t)$, (b) $e^{-|s - t|}$, (c) mũ bình phương với $\ell = \frac12$, (d) tuần hoàn với $\ell = 1$. Mọi ô dùng cùng các số chuẩn, lấy từ hạt giống numpy $9$.
:::

Với Mauna Loa, ta dùng một hiệp phương sai mũ bình phương có độ dài lớn cho xu hướng. Cho chu kỳ mùa, ta dùng tích của một hàm tuần hoàn với một hàm giảm chậm, để hình dạng của chu kỳ mùa có thể thay đổi theo thời gian.

## Lấy mẫu trên một lưới

Với các thời điểm $t_1, \ldots, t_n$, viết $K_J = L L^{\mathsf T}$ với một ma trận tam giác dưới $L$. Nếu $Z$ có các tọa độ chuẩn tắc độc lập thì $m_J + LZ$ có phân phối $\mathcal{N}(m_J, K_J)$ (@prop:lind-gaussian-linear). Với một ma trận xác định dương, đây là phân tích Cholesky (@thm:cholesky). Một ma trận $K_J$ suy biến cũng có một nhân tử như vậy. Một phần tử trụ là phương sai của $X_{t_j}$ còn lại khi đã biết $X_{t_1}, \ldots, X_{t_{j-1}}$. Khi phần tử trụ bằng $0$, cả cột bên dưới nó bằng $0$.

::: algorithm alg:gpr-sample (Lấy mẫu một quá trình Gauss trên một lưới)
Hàm `Factor` nhận cả các ma trận nửa xác định dương. Trong số học dấu phẩy động, một phần tử trụ bằng không hiện ra thành một số nhỏ, thường là số âm. Vì vậy các phần tử trụ không vượt quá một ngưỡng dung sai được tính là $0$. Chi phí vào khoảng $n^3/6$ phép nhân.

```go file=examples/P4/gaussproc/gaussproc.go region=sample
// Factor returns a lower triangular L with L L^T = K for a symmetric positive
// semidefinite K. A pivot of size at most tol counts as 0 and gives a zero column.
func Factor(K [][]float64, tol float64) ([][]float64, error) {
    L := make([][]float64, len(K))
    for i := range L {
        L[i] = make([]float64, i+1)
        for j := 0; j <= i; j++ {
            s := K[i][j]
            for k := 0; k < j; k++ {
                s -= L[i][k] * L[j][k]
            }
            if i > j && L[j][j] > 0 {
                L[i][j] = s / L[j][j]
            } else if i == j && s > tol {
                L[i][i] = math.Sqrt(s)
            } else if i == j && s < -tol {
                return nil, errors.New("gaussproc: matrix not positive semidefinite")
            }
        }
    }
    return L, nil
}
```
:::

::: lean alg:gpr-sample
:::

Hiệp phương sai mũ bình phương cho thấy vì sao cần điều đó. Nó xác định dương, nhưng trên một lưới mịn, các phần tử trụ về sau của nó nhỏ hơn sai số làm tròn.

## Tính liên tục theo trung bình bình phương

Một hàm hiệp phương sai cho biết khi nào hai giá trị của quá trình gần nhau theo trung bình.

::: lemma lem:gpr-mean-square (Tính liên tục theo trung bình bình phương)
Cho $(X_t)$ là một quá trình quy tâm trên một khoảng $T$, với $\mathbb{E}[X_t^2] < \infty$ và hiệp phương sai $K$. Khi đó
$$ \mathbb{E}[(X_s - X_t)^2] = K(s, s) - 2 K(s, t) + K(t, t) . $$ {#eq:gpr-variogram}
Nếu $K$ liên tục tại mỗi điểm $(t, t)$ thì $\mathbb{E}[(X_s - X_t)^2] \to 0$ khi $s \to t$, với mỗi $t$. Ngược lại, nếu điều này đúng với mỗi $t$ thì $K$ liên tục trên $T \times T$.
:::

::: proof
Công thức có được bằng cách khai triển bình phương, và khẳng định thứ nhất suy ra từ nó. Với chiều ngược lại, cho $(s, t) \to (s_0, t_0)$. Theo bất đẳng thức Cauchy-Schwarz
$$ |K(s, t) - K(s_0, t_0)| \le |\mathbb{E}[X_s (X_t - X_{t_0})]| + |\mathbb{E}[(X_s - X_{s_0}) X_{t_0}]| \to 0 , $$
vì $\mathbb{E}[X_s^2]$ vẫn bị chặn ở gần $s_0$.
:::

::: lean lem:gpr-mean-square
:::

Đây là một phát biểu về các cặp thời điểm, không phải về các quỹ đạo. Theo @prop:kext-continuous-not-measurable, có hai quá trình với hiệp phương sai $\min(s, t)$ trên $[0, 1]$ khác nhau về quỹ đạo. Mọi quỹ đạo của quá trình thứ nhất liên tục, còn quá trình thứ hai không có quỹ đạo liên tục nào. Điều tương tự xảy ra với mọi $K$. Cho $U$ có phân phối đều trên $[0, 1]$ và độc lập với $X$. Nếu thay $X_t$ bằng $X_t + \mathbf{1}\{t = U\}$ thì tại mỗi thời điểm cố định, giá trị hầu chắc chắn không đổi. Nhưng các quỹ đạo liên tục trở thành gián đoạn. Vậy không điều kiện nào trên $K$ có thể buộc mọi quá trình có quỹ đạo liên tục. Câu hỏi đúng là liệu có một quá trình nào đó với hiệp phương sai này có quỹ đạo liên tục hay không. Chương 10 cho một tiêu chuẩn, còn trong chương này ta lấy các quỹ đạo liên tục từ chuyển động Brown.

::: check chk:gpr-covariance
1. Hàm $K(s, t) = |s - t|$ có phải là một hàm hiệp phương sai trên $\mathbb{R}$ không?
2. Với những tập thời điểm khác nhau nào thì ma trận của $\min(s, t)$ khả nghịch?
3. Quá trình nào có hàm hiệp phương sai $K(s, t) = 1$ với mọi $s, t$?
:::
