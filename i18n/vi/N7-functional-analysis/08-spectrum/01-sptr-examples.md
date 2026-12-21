---
title: Trị riêng là chưa đủ
source: content/N7-functional-analysis/08-spectrum/01-sptr-examples.md
source_hash: "76cc16fb"
translator: agent
reviewed_by: ""
---

Với một ma trận $A$, các số $z$ mà tại đó $z - A$ không khả nghịch chính là các trị riêng. Với các toán tử, các trị riêng có thể bỏ sót những số này, nên ta cần một tập lớn hơn.

## Ma trận

Cho $A$ là một ma trận phức cỡ $n \times n$. Theo định lý ma trận khả nghịch (@thm:invertible-matrix), $z - A$ khả nghịch khi và chỉ khi $(z - A) x = 0$ chỉ xảy ra với $x = 0$, tức là khi $z$ không là một [[eigenvalue|trị riêng]] của $A$. Vậy $z - A$ chỉ không khả nghịch tại các trị riêng, một tập hữu hạn. Ngoài các điểm đó, các phần tử của $(z - A)^{-1}$ là các hàm hữu tỉ của $z$, và chuẩn của $(z - A)^{-1}$ tăng không bị chặn ở gần mỗi trị riêng.

@fig:sptr-matrix minh họa điều này với ma trận
$$ A = \begin{pmatrix} 0 & 1 & 0 \\ -1 & 0 & 1 \\ 0 & 0 & -1 \end{pmatrix} . $$
Ma trận này là tam giác trên theo khối, nên các trị riêng của nó là các trị riêng của khối $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$, tức là $\pm i$, và phần tử đường chéo cuối cùng $-1$.

::: figure fig:sptr-matrix {fig=n7-sptr-matrix width=0.6}
Các trị riêng $i$, $-i$ và $-1$ của ma trận $A$ (các chấm), và các đường mức của chuẩn $\lVert (z - A)^{-1} \rVert$ với các mức $1$, $2$, $4$ và $8$. Mỗi đường bao quanh các điểm mà tại đó chuẩn lớn hơn, và các miền này co lại về các trị riêng khi mức tăng lên.
:::

Chuẩn trong hình là chuẩn toán tử ứng với chuẩn Euclid trên $\mathbb{C}^3$, tức là giá trị kỳ dị lớn nhất. Thuật toán sau tính chuẩn này trên một lưới các điểm $z$.

::: algorithm alg:sptr-resolvent (Chuẩn của giải thức của một ma trận)
1. cho một ma trận phức $A$ cỡ $n \times n$ và các điểm $z_1, \dots, z_m$
2. với $k = 1, \dots, m$: nghịch đảo $z_k - A$ bằng phép khử Gauss-Jordan với phép chọn trụ một phần
3. nếu một phần tử trụ có môđun nhỏ hơn $10^{-14}$, trả về $r_k = \infty$
4. nếu không, trả về $r_k = \lVert (z_k - A)^{-1} \rVert$, tức giá trị kỳ dị lớn nhất, bằng phương pháp lũy thừa trên $B^* B$, trong đó $B$ là $(z_k - A)^{-1}$ chia cho môđun lớn nhất của các phần tử của nó, và hệ số này được nhân trở lại ở cuối
:::

```go file=examples/N7/spectrum/spectrum.go region=resolvent
r := make([]float64, len(zs))
for k, z := range zs {
    inv, ok := Inverse(shift(a, z))
    if !ok {
        r[k] = math.Inf(1)
        continue
    }
    r[k] = Norm(inv)
}
```

## Các toán tử không có trị riêng

Ba trong bốn toán tử của Chương 3 hoàn toàn không có trị riêng. Tuy vậy, với một số $z$, toán tử $z - T$ không có nghịch đảo bị chặn.

::: example ex:sptr-volterra-no-eigenvalue (Toán tử Volterra)
Cho $V f = \lambda f$ với $f \in L^2[0, 1]$. Nếu $\lambda = 0$, thì $V f = 0$, và $f = 0$ vì $V$ là đơn ánh (@prop:bop-volterra-range). Nếu $\lambda \ne 0$, thì $f = V f / \lambda$ liên tục, nên $V f$ có đạo hàm $f$, và $f$ có đạo hàm $f/\lambda$. Ngoài ra $f(0) = V f(0)/\lambda = 0$. Vậy $(e^{-x/\lambda} f)' = 0$ và $f = 0$. Do đó $V$ không có trị riêng nào.

Nhưng $0 - V = -V$ không có nghịch đảo bị chặn. Mỗi $V f$ là một hàm liên tục với $V f(0) = 0$, và hằng số $1$ không có dạng này.
:::

::: example ex:sptr-shift-no-eigenvalue (Phép dịch phải)
Cho $S x = z x$ với $x \in \ell^2$. Các số hạng đầu tiên cho $0 = z x_1$, và các số hạng sau đó cho $x_k = z x_{k+1}$ với $k \ge 1$. Nếu $z = 0$, thì $S x = 0$ và $x = 0$, vì $S$ bảo toàn chuẩn. Nếu $z \ne 0$, thì $x_1 = 0$, rồi $x_2 = x_1/z = 0$, và cứ thế, nên $x = 0$. Do đó $S$ không có trị riêng nào. Nhưng $S$ không là toàn ánh, vì mỗi $S x$ có số hạng đầu tiên bằng $0$ (@prop:bop-shift-isometry). Vậy $0 - S$ không có nghịch đảo.
:::

::: example ex:sptr-multiplication-no-eigenvalue (Phép nhân với $x$)
Cho $M f = z f$, khi đó $(x - z) f(x) = 0$ với hầu hết $x$. Thừa số $x - z$ bằng $0$ tại nhiều nhất một điểm, nên $f = 0$ hầu khắp nơi, và $M$ không có trị riêng nào. Bây giờ cho $z \in [0, 1]$. Nếu $(z - M) f = 1$, thì $f(x) = 1/(z - x)$ với hầu hết $x$. Nhưng $\int_0^1 |z - x|^{-2} \, dx = \infty$, nên $f \notin L^2[0, 1]$. Vậy $z - M$ không là toàn ánh với mỗi $z \in [0, 1]$.
:::

Với ba toán tử này, các số $z$ tìm được ở đây nằm trong các tập của @fig:sptr-opening. Mục 8.3 chứng minh rằng các tập này gồm đúng các số $z$ mà $z - T$ không có nghịch đảo bị chặn.

## Vô hướng thực là chưa đủ

Phép quay một góc vuông của $\mathbb{R}^2$ có ma trận $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Với $t$ thực, ma trận $t I$ trừ đi ma trận này có định thức $t^2 + 1 > 0$, nên nó khả nghịch. Với vô hướng thực, không có số nào nằm trong phổ của phép quay này. Trên $\mathbb{C}$, nó có các trị riêng $\pm i$. Mục 8.4 chứng minh rằng trên $\mathbb{C}$, phổ của một toán tử bị chặn không bao giờ rỗng. Vì vậy trong chương này các vô hướng là số phức.

## Kế hoạch của chương

Mục 8.2 dựng toán tử liên hợp $T^*$ của một toán tử bị chặn trên một không gian Hilbert, và ánh xạ đối ngẫu $T'$ trên một không gian Banach. Mục 8.3 định nghĩa phổ $\sigma(T)$, tách nó thành ba phần, và tính nó cho các phép dịch và cho $M$. Mục 8.4 chứng minh rằng $\sigma(T)$ khác rỗng, và Mục 8.5 tìm môđun lớn nhất của các điểm của nó. Mục 8.6 định vị phổ của một toán tử tự liên hợp. Mục 8.7 xem phép dịch như phép nhân với $z$ trên một không gian các hàm chỉnh hình.

::: check chk:sptr-examples
1. Tìm $\lVert (z - A)^{-1} \rVert$ với ma trận đường chéo $A$ có các phần tử $1$ và $-1$, tại $z = 0$ và tại $z = 2i$.
2. Chứng minh rằng $z - M$ là đơn ánh với mỗi $z \in \mathbb{C}$. Tìm nghịch đảo của $2 - M$ và chuẩn của nó.
3. Tìm một vectơ của $\ell^2$ không nằm trong ảnh của $S$, và chứng minh rằng khoảng cách từ nó đến ảnh đó bằng $1$.
:::
