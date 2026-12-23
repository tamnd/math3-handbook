---
title: Tính khả li và cơ sở
source: content/N7-functional-analysis/01-banach-spaces/06-bsp-bases.md
source_hash: "1e8da29c"
translator: agent
reviewed_by: ""
---

Một không gian mêtric là [[separable-space|khả li]] khi nó có một tập con đếm được trù mật (@def:mtop-separable). Phần lớn các không gian của cuốn sách này là khả li, và khi đó một họ đếm được các phần tử đơn giản xấp xỉ được mọi phần tử.

- $\ell^p$ với $p < \infty$, và $c_0$. Cho $x$ và $\varepsilon > 0$, lấy $N$ sao cho phần đuôi $\sum_{k > N} |x_k|^p < \varepsilon^p$, hoặc sao cho $|x_k| < \varepsilon$ với $k > N$ trong $c_0$. Rồi thay $x_1, \dots, x_N$ bằng các số hữu tỉ gần đó. Vậy các dãy của $c_{00}$ có các số hạng hữu tỉ là trù mật.
- $C[0, 1]$, nơi các đa thức có hệ số hữu tỉ là trù mật (@cor:sw-separable).
- $L^p(\mathbb{R}^n)$ với $p < \infty$. Các hàm bậc thang là trù mật (@thm:lsp-dense), và mỗi hàm bậc thang gần một hàm bậc thang có giá trị hữu tỉ trên các hộp có đỉnh hữu tỉ.

## Một không gian không khả li

N3 đã chứng minh rằng $\ell^\infty$ không khả li (@thm:mtop-linf-not-separable). Hai dãy khác nhau gồm các số không và số một cách nhau một khoảng $1$, và có không đếm được các dãy như vậy. @fig:bsp-nonseparable cho thấy tám dãy trong số đó, qua ba số hạng đầu của chúng.

::: figure fig:bsp-nonseparable {fig=n7-bsp-nonseparable width=0.45}
Hình lập phương $[0, 1]^3$ với tám đỉnh, được đánh nhãn bằng ba chữ số $0$ hoặc $1$. Một đỉnh cho ba số hạng đầu của một dãy gồm các số không và số một. Hai đỉnh bất kỳ cách nhau một khoảng $1$ theo chuẩn max, dọc theo một cạnh cũng như dọc theo đường chéo nét đứt từ $000$ đến $111$.
:::

::: proposition prop:bsp-ellinfty-nonseparable (Hai không gian không khả li)
Các không gian $\ell^\infty$ và $L^\infty[0, 1]$ không khả li.
:::

::: proof
Trường hợp $\ell^\infty$ là @thm:mtop-linf-not-separable. Trong $L^\infty[0, 1]$, lấy các hàm $f_t = \mathbf{1}_{[0, t]}$ với $0 < t \le 1$. Với $s < t$, $|f_t - f_s| = 1$ trên khoảng $(s, t]$ có độ đo dương, nên $\lVert f_t - f_s \rVert_\infty = 1$. Vậy các hình cầu mở bán kính $\frac12$ quanh các $f_t$ là rời nhau. Một tập trù mật có một điểm trong mỗi hình cầu trong số không đếm được các hình cầu này, nên nó không đếm được.
:::

::: lean prop:bsp-ellinfty-nonseparable
:::

## Cơ sở Schauder

::: definition def:bsp-schauder-basis (Cơ sở Schauder)
Một dãy $(e_n)_{n \ge 1}$ trong một không gian Banach $X$ là một **cơ sở Schauder** nếu mỗi $x \in X$ có đúng một khai triển $x = \sum_{n = 1}^\infty a_n e_n$ với các $a_n$ thực, trong đó chuỗi hội tụ theo chuẩn.
:::

::: lean def:bsp-schauder-basis
:::

Thứ tự các số hạng là quan trọng, vì chuỗi không nhất thiết hội tụ tuyệt đối. Các vectơ đơn vị $e_n$ tạo thành một cơ sở Schauder của $\ell^p$ với $p < \infty$ và của $c_0$. Tổng riêng $\sum_{n \le N} x_n e_n$ sai khác $x$ một phần đuôi của $x$, mà phần đuôi này dần về $0$. Các hệ số là duy nhất, vì số hạng thứ $k$ của một tổng $\sum a_n e_n$ hội tụ theo chuẩn là $a_k$. Trong $\ell^\infty$ các vectơ đơn vị không phải là một cơ sở: mỗi tổ hợp hữu hạn của chúng có khoảng cách ít nhất là $1$ đến $\mathbf{1} = (1, 1, \ldots)$.

Không gian $c$ có cơ sở Schauder $\mathbf{1}, e_1, e_2, \ldots$ (@exr:bsp-basis-c).

## Hệ Faber-Schauder

Một cơ sở của $C[0, 1]$ được dựng từ các hàm lều. Với $j \ge 0$ và $0 \le k < 2^j$, hàm lều $h_{j,k}$ ở mức $j$ và vị trí $k$ là hàm bằng $0$ ngoài $[k 2^{-j}, (k + 1) 2^{-j}]$, bằng $1$ tại trung điểm của khoảng này, và tuyến tính trên mỗi nửa. **Hệ Faber-Schauder** là dãy
$$ 1, \; x, \; h_{0,0}, \; h_{1,0}, \; h_{1,1}, \; h_{2,0}, \dots, h_{2,3}, \; h_{3,0}, \dots $$
với các mức theo thứ tự và các vị trí theo thứ tự bên trong một mức. @fig:bsp-faber-schauder cho thấy bảy hàm lều đầu tiên của nó.

::: figure fig:bsp-faber-schauder {fig=n7-bsp-faber-schauder width=0.95}
Các hàm lều ở các mức $0$, $1$ và $2$ của hệ Faber-Schauder: một hàm lều trên $[0, 1]$, hai hàm trên các nửa, và bốn hàm trên các phần tư. Mỗi hàm lều có chiều cao $1$ tại trung điểm của khoảng của nó.
:::

Các hệ số của một hàm $f \in C[0, 1]$ đến từ các giá trị của nó tại các điểm nhị phân $m/2^n$. Cho $L_n f$ là đường gấp khúc đi qua các điểm $(m/2^n, f(m/2^n))$, $m = 0, \dots, 2^n$, hàm nội suy của $f$ ở mức $n$. Khi đó $L_0 f = f(0) + (f(1) - f(0)) x$. Hiệu $L_{j+1} f - L_j f$ là một đường gấp khúc triệt tiêu tại các điểm $m/2^j$, nên nó là một tổng các hàm lều ở mức $j$. Giá trị của nó tại trung điểm của một hàm lều cho hệ số
$$ a_{j,k} = f\big((2k + 1) 2^{-j-1}\big) - \tfrac12 \big( f(k 2^{-j}) + f((k + 1) 2^{-j}) \big) , $$
và $L_n f = f(0) + (f(1) - f(0)) x + \sum_{j < n} \sum_k a_{j,k} h_{j,k}$.

::: example ex:bsp-faber-square (Parabol)
Với $f(x) = x^2$ và một hàm lều trên $[l, r]$ với $r - l = 2^{-j}$, hệ số là $\big(\frac{l + r}{2}\big)^2 - \frac{l^2 + r^2}{2} = -\frac{(r - l)^2}{4} = -4^{-j-1}$. Trên một ô $[l, r]$ có độ rộng $2^{-n}$, $L_n f(x) - f(x) = (x - l)(r - x)$, nên $\lVert L_n f - f \rVert_\infty = 4^{-n-1}$. Mỗi mức mới chia sai số cho $4$. @fig:bsp-interpolants cho thấy $L_1 f$, $L_2 f$ và các độ chênh.
:::

::: figure fig:bsp-interpolants {fig=n7-bsp-interpolants width=0.95}
Bên trái: $f(x) = x^2$ với các đường gấp khúc $L_1 f$ và $L_2 f$ của nó, trùng với $f$ tại các điểm nhị phân. Bên phải: các độ chênh $L_n f - f$ với $n = 1, \dots, 4$. Mỗi đường cong có số vòm gấp đôi hàng trước, cao bằng một phần tư: $\frac1{16}$, $\frac1{64}$, $\frac1{256}$ và $\frac1{1024}$.
:::

::: theorem thm:bsp-faber-schauder (Cơ sở Faber-Schauder)
Hệ Faber-Schauder là một cơ sở Schauder của $C[0, 1]$. Các hệ số của $f$ là $f(0)$, $f(1) - f(0)$ và các số $a_{j,k}$.
:::

::: proof
1. Một tổng riêng của chuỗi của $f$ có ít nhất một hàm lều thì dừng sau một hàm lều $h_{n,k}$. Nó bằng $L_n f$ cộng các hàm lều $h_{n,0}, \dots, h_{n,k}$ với các hệ số của chúng, nên nó là đường gấp khúc đi qua các điểm của $f$ tại các điểm nhị phân $m 2^{-n-1}$ trong $[0, (k + 1) 2^{-n}]$ và $m 2^{-n}$ trong phần còn lại của $[0, 1]$. Hai điểm kề nhau cách nhau không quá $2^{-n}$.
2. Cho $g$ là một đường gấp khúc đi qua các điểm của $f$ tại các nút cách nhau không quá $\eta$. Trên một khúc $[u, v]$, giá trị $g(x)$ nằm giữa $f(u)$ và $f(v)$, nên $|g(x) - f(x)| \le \max(|f(u) - f(x)|, |f(v) - f(x)|)$. Theo tính liên tục đều, đại lượng này dần về $0$ cùng với $\eta$, đều theo $x$. Cùng với bước 1, các tổng riêng hội tụ về $f$ trong $C[0, 1]$.
3. Với tính duy nhất, cho một chuỗi $b_0 + b_1 x + \sum b_{j,k} h_{j,k}$ theo thứ tự của hệ hội tụ đều về $0$. Mọi hàm lều đều triệt tiêu tại $0$ và $1$, nên $b_0 = 0$ và $b_0 + b_1 = 0$. Tại trung điểm $t = (2k + 1) 2^{-j-1}$ của $h_{j,k}$, mỗi hàm lều đứng sau đều triệt tiêu. Một hàm lều $h_{j,k'}$ với $k' > k$ bằng $0$ ngoài $[k' 2^{-j}, (k' + 1) 2^{-j}]$, khoảng không chứa $t$. Một hàm lều ở mức $j' > j$ bằng $0$ tại $t$, vì $t$ là một bội của $2^{-j'}$. Vậy giá trị của chuỗi tại $t$ là $b_{j,k}$ cộng các số hạng đứng trước. Bằng quy nạp theo thứ tự, mọi hệ số đều bằng $0$. Áp dụng điều này cho hiệu của hai khai triển của $f$.
:::

::: lean thm:bsp-faber-schauder
:::

Thuật toán tính các hệ số của các mức dưới $n$ từ $2^n + 1$ giá trị $f(m/2^n)$.

::: algorithm alg:bsp-faber (Các hệ số Faber-Schauder)
1. cho $f$ trên $[0, 1]$ và một mức $n$
2. đặt $a_0 = f(0)$ và $a_1 = f(1) - f(0)$
3. với $j = 0, \dots, n - 1$
4. | đặt $w = 2^{-j}$
5. | với $k = 0, \dots, 2^j - 1$
6. | | đặt $a_{j,k} = f(kw + w/2) - \frac12 (f(kw) + f(kw + w))$
7. trả về $a_0$, $a_1$ và các $a_{j,k}$
:::

```go file=examples/N7/normspace/normspace.go region=faber
a0, a1 = f(0), f(1)-f(0)
c = make([][]float64, n)
for j := 0; j < n; j++ {
    w := math.Ldexp(1, -j) // the width of a hat of level j
    c[j] = make([]float64, 1<<j)
    for k := range c[j] {
        l := float64(k) * w
        c[j][k] = f(l+w/2) - (f(l)+f(l+w))/2
    }
}
return a0, a1, c
```

Các phép thử kiểm tra rằng chuỗi của các hệ số này bằng $L_n f$, rằng mọi hệ số của $x^2$ ở mức $j$ đều bằng $-4^{-j-1}$, và rằng $\lVert L_n x^2 - x^2 \rVert_\infty = 4^{-n-1}$.

## Cơ sở cho tính khả li

::: theorem thm:bsp-basis-separable (Một cơ sở làm cho không gian khả li)
Một không gian Banach có một cơ sở Schauder thì khả li.
:::

::: proof
Cho $(e_n)$ là một cơ sở Schauder của $X$. Các tổng hữu hạn $\sum_{n \le N} q_n e_n$ với các $q_n$ hữu tỉ tạo thành một tập đếm được $D$. Cho $x = \sum a_n e_n$ và $\varepsilon > 0$, lấy $N$ với $\lVert x - \sum_{n \le N} a_n e_n \rVert < \varepsilon/2$. Rồi lấy các số hữu tỉ $q_n$ với $|a_n - q_n| \, \lVert e_n \rVert < \varepsilon/(2N)$ với $n \le N$. Bất đẳng thức tam giác cho $\lVert x - \sum_{n \le N} q_n e_n \rVert < \varepsilon$, nên $D$ trù mật.
:::

::: lean thm:bsp-basis-separable
:::

Vậy $\ell^\infty$ và $L^\infty[0, 1]$ không có cơ sở Schauder. Trong cuốn sách năm 1932 của mình, Banach hỏi liệu mỗi không gian Banach khả li có một cơ sở Schauder hay không [@banach1932]. Năm 1973, Enflo trả lời là không [@enflo1973]. Ông dựng một không gian Banach khả li không có tính chất yếu hơn sau đây. Một không gian Banach $X$ có **tính chất xấp xỉ** nếu nó có tính chất sau với mỗi tập compact $K \subseteq X$ và mỗi $\varepsilon > 0$. Có một toán tử bị chặn $T$ trên $X$ có ảnh hữu hạn chiều và $\lVert T x - x \rVert < \varepsilon$ với mọi $x \in K$. Một không gian có cơ sở Schauder thì có tính chất xấp xỉ. Chứng minh chặn các ánh xạ tổng riêng bằng định lý ánh xạ mở và nguyên lý bị chặn đều của Chương 5, và ở đây ta chỉ phát biểu kết quả.

::: check chk:bsp-bases
1. Tìm các hệ số Faber-Schauder của $f(x) = |2x - 1|$.
2. Chứng minh rằng các dãy gồm các số không và số một chỉ có hữu hạn số một tạo thành một tập đếm được. Vì sao điều này không mâu thuẫn với @prop:bsp-ellinfty-nonseparable?
3. Dãy $(e_1, e_1 + e_2, e_1 + e_2 + e_3, \ldots)$ có phải là một cơ sở Schauder của $c_0$ không?
:::
