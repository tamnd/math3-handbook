---
title: "Tính các trị riêng"
source: content/N9-partial-differential-equations/07-separation-eigenfunctions/09-psv-computing.md
source_hash: "9601764c"
translator: agent
reviewed_by: ""
---

## Ma trận năm điểm

Đặt một lưới với bước $h$ lên một miền phẳng $U$, và cho $u_{i,j}$ là các giá trị tại các điểm lưới nằm bên trong. Như trong @sec:plp-discrete, ta thay $-\Delta u$ bằng
$$ (A u)_{i,j} = \frac{4 u_{i,j} - u_{i+1,j} - u_{i-1,j} - u_{i,j+1} - u_{i,j-1}}{h^2} , $$ {#eq:psv-five-point}
với giá trị $0$ tại mọi điểm lân cận nằm ngoài $U$. Ma trận $A$ đối xứng và xác định dương. Trị riêng nhỏ nhất $\lambda_1^h$ của nó là xấp xỉ của ta cho $\lambda_1$.

Với hình vuông đơn vị và $h = \frac1n$, các tích của sin là các vectơ riêng, và
$$ \lambda_1^h = \frac{8}{h^2} \sin^2 \frac{\pi h}{2} = 2\pi^2 - \frac{\pi^4}{6} h^2 + O(h^4) . $$ {#eq:psv-square-discrete}
Giá trị này là $19.577$ với $h = \frac{1}{10}$ và $19.699$ với $h = \frac{1}{20}$, so với $2\pi^2 = 19.739$. Khi $h$ giảm một nửa, sai số được chia cho $4$.

## Phép lặp nghịch đảo

Để tìm trị riêng nhỏ nhất, hãy áp dụng $A^{-1}$ nhiều lần. Trong các tọa độ theo các vectơ riêng, mỗi bước nhân tọa độ thứ $k$ với $\frac{1}{\lambda_k^h}$, nên tọa độ thứ nhất chiếm ưu thế, giống như phương trình truyền nhiệt khi $t$ lớn.

::: algorithm alg:psv-inverse-iteration (Phép lặp nghịch đảo cho trị riêng thứ nhất)
Đầu vào: lưới và số bước. Đầu ra: các xấp xỉ của $\lambda_1^h$ và của vectơ riêng $u$ của nó, với $|u| = 1$.

1. Bắt đầu với một vectơ hằng $u$ có độ dài $1$.
2. Giải $A v = u$ bằng phương pháp gradient liên hợp, phương pháp này chỉ cần các tích của $A$ với các vectơ. Thay $u$ bằng $\frac{v}{|v|}$.
3. Sau bước cuối cùng, trả về $\lambda = u \cdot Au$ và $u$.
:::

```go file=examples/N9/eigen/eigen.go region=inverse
// First returns the smallest eigenvalue of the five-point matrix and its
// eigenvector of length 1, by the given number of steps of inverse iteration.
func (g *Grid) First(steps int) (float64, []float64) {
    u := make([]float64, len(g.Near))
    for i := range u {
        u[i] = 1 / math.Sqrt(float64(len(u)))
    }
    lambda := 0.0
    for ; steps > 0; steps-- {
        v := g.Solve(u, 1e-8)
        size := math.Sqrt(dot(v, v))
        for i := range u {
            u[i] = v[i] / size
        }
        lambda = dot(u, g.Apply(u))
    }
    return lambda, u
}
```

Nếu $\lambda_1^h < \lambda_2^h$ và vectơ xuất phát không trực giao với vectơ riêng thứ nhất thì mỗi bước giảm sai số của vectơ theo thừa số $\frac{\lambda_1^h}{\lambda_2^h}$. Thương Rayleigh có sai số cấp hai (@ex:psv-trial), nên sai số của nó giảm theo bình phương của thừa số này. Với hình vuông, thừa số đó là $\big( \frac25 \big)^2 = 0.16$ trong giới hạn $h \to 0$.

## Ba miền

Gói chương trình cho các trị riêng thứ nhất sau đây. Miền hình chữ L là miền trong @fig:psv-general.

| $h$ | hình tròn đơn vị | miền hình chữ L |
|---|---|---|
| $\frac{1}{10}$ | $5.5096$ | $9.6883$ |
| $\frac{1}{20}$ | $5.6183$ | $9.6670$ |
| $\frac{1}{40}$ | $5.6902$ | $9.6525$ |
| $\frac{1}{80}$ | $5.7404$ | $9.6453$ |
| chính xác | $5.7832$ | $9.6397$ |

Với hình tròn, lưới thay đường tròn bằng một đường bậc thang. Sai số gần như tỉ lệ với $h$, và giá trị cuối cùng vẫn còn nhỏ hơn $0.7$ phần trăm. Với miền hình chữ L, các cạnh khớp với lưới. Ở đó khó khăn nằm ở góc lõm, nơi gradient của $\varphi_1$ không bị chặn. Ở đây các giá trị quá lớn, lần lượt thừa $0.0486$, $0.0272$, $0.0128$ và $0.0056$. Các sai số này giảm chậm hơn so với hình vuông, như @fig:psv-lshape cho thấy.

::: figure fig:psv-lshape {fig=n9-psv-lshape width=0.8}
Sai số $|\lambda_1^h - \lambda_1|$ theo bước lưới $h$ trên thang lôgarit, với ba miền. Tại $h = \frac{1}{10}$, từ trên xuống dưới, chúng là hình tròn đơn vị, hình vuông đơn vị và miền hình chữ L. Các đường nét đứt, theo thứ tự đó, có hệ số góc $1$, $2$ và $\frac43$.
:::

Fox, Henrici và Moler đã tính các trị riêng đầu tiên của miền hình chữ L đến nhiều chữ số [@foxhenricimoler1967]. Ý tưởng của họ gần với chương này. Họ lấy các tổ hợp của các tích giữa hàm Bessel và sin quanh góc lõm. Mỗi tổ hợp như vậy giải đúng $-\Delta u = \lambda u$, nên chỉ còn phải khớp các giá trị biên. Ta chưa chứng minh $\lambda_1^h \to \lambda_1$ cho một miền tổng quát. Dù vậy, các chặn của chương này vẫn cho một phép kiểm tra: theo @cor:psv-monotone, miền hình chữ L có $4.93 \le \lambda_1 \le 12.34$.

::: check chk:psv-computing
1. Cần bao nhiêu bước lặp nghịch đảo để giảm sai số của thương Rayleigh cho hình vuông theo thừa số $10^{-6}$?
2. Hãy ngoại suy: dùng @eq:psv-square-discrete với $h = \frac{1}{10}$ và $h = \frac{1}{20}$ để cải thiện giá trị cho hình vuông.
:::
