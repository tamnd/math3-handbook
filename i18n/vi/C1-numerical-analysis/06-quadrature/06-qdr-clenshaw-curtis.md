---
title: Cầu phương Clenshaw-Curtis
source: content/C1-numerical-analysis/06-quadrature/06-qdr-clenshaw-curtis.md
source_hash: "de7d38ad"
translator: agent
reviewed_by: ""
---

Các công thức Gauss có bậc cao nhất, nhưng các nút của chúng phải được tính, và các công thức với $n$ và $2n$ nút không dùng chung giá trị nào. Chương 4 đã chỉ ra rằng phép nội suy tại các điểm Chebyshev $x_j = \cos(j\pi/n)$ gần với xấp xỉ tốt nhất, và Chương 5 đã tính các hệ số Chebyshev của đa thức nội suy bằng một FFT. Lấy tích phân đa thức nội suy đó cho một công thức với các nút tường minh, các trọng số dương và một thuật toán nhanh. Với phần lớn các hàm dưới dấu tích phân, nó chính xác gần như Gauss.

## Công thức

Mỗi đa thức Chebyshev có một tích phân đơn giản. Với $x = \cos \theta$,
$$ \int_{-1}^{1} T_k(x) \, dx = \int_0^{\pi} \cos k\theta \, \sin \theta \, d\theta = \begin{cases} \dfrac{2}{1 - k^{2}} , & k \text{ chẵn} , \\ 0 , & k \text{ lẻ} , \end{cases} $$ {#eq:qdr-chebyshev-moments}
vì $2 \cos k\theta \sin \theta = \sin(k + 1)\theta - \sin(k - 1)\theta$ và $\int_0^{\pi} \sin m\theta \, d\theta = (1 - (-1)^{m})/m$ với $m \ne 0$. Trường hợp $k = 1$ tính trực tiếp.

::: definition def:qdr-clenshaw-curtis (Công thức Clenshaw-Curtis)
Cho $n \ge 1$ và cho $p_n = \sum_{k = 0}^{n} c_k T_k$ là đa thức nội suy của $f$ tại $n + 1$ điểm Chebyshev $x_j = \cos(j\pi/n)$ của @def:itp-chebyshev-points. Công thức Clenshaw-Curtis là
$$ Q^{\mathrm{CC}}_{n}(f) = \int_{-1}^{1} p_n(x) \, dx = \sum_{\substack{k = 0 \\ k \text{ chẵn}}}^{n} \frac{2 \, c_k}{1 - k^{2}} . $$
Phép lấy tích phân bằng các công thức này, trên các khoảng khác sau một phép đổi biến tuyến tính, được gọi là **cầu phương Clenshaw-Curtis**.
:::

::: lean def:qdr-clenshaw-curtis
:::

Các hệ số $c_k$ đến từ một FFT độ dài $2n$, theo @prop:tgi-chebyshev-dct, nên công thức tốn $O(n \log n)$ phép toán ngoài $n + 1$ giá trị của $f$. Hàm Go `ClenshawCurtis` gọi `ChebCoeffsFFT` của Chương 5 và cộng các số hạng chẵn. Công thức là nội suy với $n + 1$ nút, nên bậc chính xác của nó ít nhất là $n$, và nhờ tính đối xứng, bậc là $n + 1$ với $n$ chẵn.

## Các trọng số

Các trọng số suy ra bằng cách đưa @eq:bap-coeff-sum vào định nghĩa.

::: proposition prop:qdr-clenshaw-curtis-weights (Các trọng số Clenshaw-Curtis) {lean="none: chứng minh dài: các tổng côsin từ chuỗi Chebyshev của đa thức nội suy"}
Cho $n$ chẵn. Công thức Clenshaw-Curtis là $\sum_{j = 0}^{n} w_j f(x_j)$ với
$$ w_j = \frac{\gamma_j}{n} \Bigl( 1 - \sum_{k = 1}^{n/2} \frac{b_k}{4k^{2} - 1} \cos \frac{2kj\pi}{n} \Bigr) , $$ {#eq:qdr-cc-weights}
trong đó $\gamma_0 = \gamma_n = 1$ và $\gamma_j = 2$ trong các trường hợp còn lại, và $b_k = 2$ với $k < n/2$ và $b_{n/2} = 1$. Mọi trọng số đều dương.
:::

::: proof
Theo @eq:bap-coeff-sum, $c_k = \frac{2}{n} \sum''_{j} f(x_j) \cos(jk\pi/n)$, trong đó hai dấu phẩy chỉ việc chia đôi các số hạng $j = 0$ và $j = n$, và $c_0$ và $c_n$ lại được chia đôi thêm lần nữa. Đưa điều này vào định nghĩa và gom hệ số của $f(x_j)$. Số hạng $k = 0$ cho $\frac{2}{n} \cdot \frac{1}{2} \cdot 2 = \frac{2}{n}$. Một $k = 2m$ chẵn với $0 < 2m < n$ cho $\frac{2}{n} \cos(2mj\pi/n) \cdot \frac{2}{1 - 4m^{2}}$, và $k = n$ cho một nửa số đó. Đưa $\frac{2}{n}$ ra ngoài, cùng hệ số $\frac{1}{2}$ với $j = 0$ và $j = n$, ta được @eq:qdr-cc-weights. Về tính dương, $\frac{1}{4k^{2} - 1} = \frac{1}{2} \bigl( \frac{1}{2k - 1} - \frac{1}{2k + 1} \bigr)$, nên $\sum_{k \ge 1} \frac{2}{4k^{2} - 1} = 1$ do các số hạng triệt tiêu dần. Vì $b_{n/2} = 1 < 2$, tổng $\sum_{k} b_k/(4k^{2} - 1)$ nhỏ hơn 1, nên biểu thức trong ngoặc dương với mọi $j$.
:::

Với $n = 4$, các trọng số là $\frac{1}{15}, \frac{8}{15}, \frac{4}{5}, \frac{8}{15}, \frac{1}{15}$. Một biến đổi côsin tính mọi trọng số trong $O(n \log n)$ phép toán.

```go file=examples/C1/quad/quad.go region=clenshaw-curtis
w := make([]float64, n+1)
for j := 0; j <= n; j++ {
    s := 1.0 // the term k = 0
    for k := 1; k <= n/2; k++ {
        b := 2.0
        if 2*k == n {
            b = 1 // the last term is halved
        }
        s -= b / float64(4*k*k-1) * math.Cos(float64(2*k*j)*math.Pi/float64(n))
    }
    w[j] = 2 * s / float64(n)
}
w[0] /= 2
w[n] /= 2
return w
```

Phép thử Go kiểm tra rằng các trọng số dương và có tổng bằng 2. Các điểm Chebyshev với $n$ nằm trong các điểm với $2n$, nên khi gấp đôi $n$, mọi giá trị cũ được dùng lại, và điều này cho một ước lượng sai số không tốn thêm gì.

## Gauss so với Clenshaw-Curtis

Với $N$ giá trị của $f$, công thức Gauss có bậc $2N - 1$ và công thức Clenshaw-Curtis có bậc khoảng $N$. Người ta chờ đợi Gauss chỉ cần một nửa số giá trị. @fig:qdr-gauss-vs-cc cho thấy phép so sánh với ba hàm.

::: figure fig:qdr-gauss-vs-cc {fig=c1-qdr-gauss-vs-cc width=0.95}
Các sai số của Gauss-Legendre (các chấm đen) và Clenshaw-Curtis (các vòng tròn màu nhấn) trên $[-1, 1]$ theo số $N$ giá trị của $f$, với $N = 3, 5, \dots, 65$. (a) $f = e^{x}$: Gauss đạt mức làm tròn tại $N = 7$ và Clenshaw-Curtis tại $N = 13$. (b) $f = 1/(1 + 16x^{2})$: hai sai số gần nhau cho đến khoảng $10^{-10}$, và tại $N = 65$, chúng là $1.3 \cdot 10^{-14}$ và $9.5 \cdot 10^{-13}$. (c) $f = \lvert x \rvert^{3}$: cả hai sai số giảm như $N^{-4}$, và tại $N = 65$, chúng là $8.8 \cdot 10^{-8}$ và $9.7 \cdot 10^{-8}$.
:::

Chỉ với hàm nguyên $e^{x}$ mới thấy được hệ số 2. Ví dụ Go in ra phép so sánh với hàm thứ hai, với $n$ nút Gauss và $n + 1$ điểm Chebyshev:

```text
4   1.5e-01  2.6e-01
8   2.3e-02  3.1e-02
16  4.4e-04  5.8e-04
32  1.6e-07  2.3e-07
```

Trefethen đã giải thích điều này [@trefethen2008]. Clenshaw-Curtis chỉ chính xác đến bậc $n + 1$, nhưng nó lấy tích phân $T_k$ với $n < k < 2n$ gần như đúng. Tại các điểm $x_j$, $T_k$ nhận cùng các giá trị như $T_{2n - k}$, đó là chồng phổ như trong Chương 5, nên công thức trả về $\int T_{2n - k} = 2/(1 - (2n - k)^{2})$ thay cho $2/(1 - k^{2})$. Hai số này chỉ khác nhau nhiều khi $k$ gần $2n$, và ở đó, hệ số của $T_k$ trong một hàm trơn đã nhỏ ngang sai số của Gauss. Vậy sai số của công thức trên $f = \sum a_k T_k$ xấp xỉ $\sum_{k > n} \lvert a_k \rvert$ nhân với các hệ số nhỏ. Với một hàm giải tích trong $E_\rho$, các hệ số giảm như $\rho^{-k}$, và sai số Clenshaw-Curtis là $O(\rho^{-n})$, so với $O(\rho^{-2n})$ của Gauss. Trefethen cũng chỉ ra rằng sai số Clenshaw-Curtis lúc đầu giảm với tốc độ gần bằng tốc độ Gauss $\rho^{-2n}$, và chỉ chuyển sang tốc độ chậm hơn khi nó đã nhỏ; trong hình (b), sự chuyển đổi xảy ra gần $10^{-10}$. Với một hàm có $k$ đạo hàm có biến phân bị chặn, cả hai sai số đều là $O(n^{-k})$, với các hằng số tương tự [@trefethen2008].

Một phản ví dụ: các công thức Clenshaw-Curtis với các nút cách đều thay cho các điểm Chebyshev sẽ là các công thức Newton-Cotes, với các trọng số âm của chúng. Tính dương của @prop:qdr-clenshaw-curtis-weights phụ thuộc vào việc các điểm dồn về gần $\pm 1$.

::: pitfall pit:qdr-count-values
Hãy so sánh các công thức với cùng số giá trị của $f$, không phải với cùng $n$. Hàm Go `ClenshawCurtis(f, n)` dùng $n + 1$ giá trị, còn `Gauss(f, a, b, n)` dùng $n$. Với các hàm dưới dấu tích phân tốn kém, số giá trị chính là chi phí, và việc dùng lại các giá trị khi $n$ gấp đôi cũng là một điểm lợi cho Clenshaw-Curtis.
:::

::: check chk:qdr-clenshaw-curtis
1. Dùng @eq:qdr-cc-weights để chứng minh rằng công thức Clenshaw-Curtis với $n = 2$ là công thức Simpson.
2. Kiểm tra rằng các trọng số với $n = 4$ có tổng bằng 2.
3. Với hàm nào trong ba hàm của @fig:qdr-gauss-vs-cc, bạn sẽ chọn Gauss, và vì sao?
:::
