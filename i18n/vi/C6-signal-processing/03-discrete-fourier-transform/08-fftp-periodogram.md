---
title: "Nhiễu trong một phổ"
source: content/C6-signal-processing/03-discrete-fourier-transform/08-fftp-periodogram.md
source_hash: "9a1b93b0"
translator: agent
reviewed_by: ""
---

Một bản ghi thật thì có nhiễu, và nhiễu cũng có phổ. Phổ đó trông như thế nào, và khi nào một đỉnh trong đó là một âm?

::: definition def:fftp-periodogram (Chu kỳ đồ)
Cho $x[0], \dots, x[N-1]$ là một bản ghi thực có biến đổi $X$. **Chu kỳ đồ** của nó là danh sách
$$ I[k] = \frac{1}{N} \lvert X[k] \rvert^2 , \qquad 0 \le k \le \tfrac N2 . $$
Các số $I[k]$ là các [tung độ]{.idx} của nó.
:::

::: lean def:fftp-periodogram
:::

Với thừa số $\frac1N$, độ lớn của $I[k]$ với nhiễu không phụ thuộc vào $N$. Cho các $x[n]$ là nhiễu trắng có phương sai $\sigma^2$. Khi đó $\mathbb{E}\, \lvert X[k] \rvert^2 = \sum_{n, m} \mathbb{E}(x[n]\, x[m])\, e^{-2\pi i k(n - m)/N} = N\sigma^2$, vì chỉ các số hạng có $n = m$ còn lại. Vậy $\mathbb{E}\, I[k] = \sigma^2$ tại mọi ngăn. Để biết phân phối của $I[k]$, ta cần nhiều hơn phương sai. Ta lấy [nhiễu trắng Gauss]{.idx}: các $x[n]$ độc lập và có phân phối $\mathcal{N}(0, \sigma^2)$.

::: lemma lem:fftp-rotation (Quay các vectơ chuẩn)
Cho $Z = (Z_1, \dots, Z_N)$ có các phần tử độc lập với phân phối chuẩn tắc, và cho $Q$ là một ma trận trực giao $N \times N$. Khi đó các phần tử của $QZ$ cũng độc lập và có phân phối chuẩn tắc.
:::

::: lean lem:fftp-rotation
:::

Bạn chứng minh điều này trong @exr:fftp-rotation. Lý do là mật độ đồng thời chỉ phụ thuộc vào khoảng cách đến gốc tọa độ.

::: theorem thm:fftp-periodogram (Chu kỳ đồ của nhiễu trắng Gauss) {lean="none: the independence and the exponential laws of the periodogram ordinates need the rotation of a Gaussian vector and the chi-squared law with two degrees, which Mathlib does not combine"}
Cho $N$ chẵn, và cho $x[0], \dots, x[N-1]$ độc lập với phân phối $\mathcal{N}(0, \sigma^2)$, $\sigma > 0$. Khi đó

(a) $\frac N2 + 1$ tung độ $I[0], \dots, I[\frac N2]$ độc lập;

(b) với $0 < k < \frac N2$, tung độ $I[k]$ có phân phối mũ với trung bình $\sigma^2$, nên $\mathbb{P}(I[k] > s\sigma^2) = e^{-s}$ với $s \ge 0$, và phương sai của nó là $\sigma^4$;

(c) $I[0]$ và $I[\frac N2]$ có phân phối của $\sigma^2 Y$, trong đó $Y$ có phân phối $\chi^2(1)$. Trung bình là $\sigma^2$, và phương sai là $2\sigma^4$.
:::

::: proof
Các vectơ $e^{2\pi i jk/N}$, $0 \le k < N$, trực giao trong $\mathbb{C}^N$ với bình phương chuẩn $N$ (@prop:cip-dft-unitary). Lấy phần thực và phần ảo. $N$ vectơ thực có các phần tử
$$ \tfrac{1}{\sqrt N} , \quad \tfrac{(-1)^n}{\sqrt N} , \quad \sqrt{\tfrac 2N} \cos \tfrac{2\pi kn}{N} , \quad \sqrt{\tfrac 2N} \sin \tfrac{2\pi kn}{N} \qquad \big( 0 < k < \tfrac N2 \big) $$ {#eq:fftp-real-basis}
là một cơ sở trực chuẩn của $\mathbb{R}^N$. Chẳng hạn, nếu viết $e_k$ cho vectơ của các hàm mũ thì $\cos$ là $\frac12 (e_k + e_{N-k})$, với bình phương chuẩn $\frac14 (N + N) = \frac N2$. Các vectơ trong danh sách có $k$ khác nhau dùng các hàm mũ khác nhau, nên chúng trực giao. Với côsin và sin của cùng một $k$, dùng $(e_k + e_{N-k}) \perp (e_k - e_{N-k})$.

Cho $Q$ là ma trận trực giao có các hàng này, và $Z = \frac1\sigma Qx$. Theo @lem:fftp-rotation, các phần tử của $Z$ độc lập và có phân phối chuẩn tắc. Gọi chúng là $A_0$, $A_{N/2}$, $A_k$ và $B_k$ theo thứ tự của @eq:fftp-real-basis. Khi đó $X[0] = \sigma \sqrt N A_0$, $X[\frac N2] = \sigma \sqrt N A_{N/2}$ và $X[k] = \sigma \sqrt{\frac N2}\, (A_k - i B_k)$. Vậy
$$ I[0] = \sigma^2 A_0^2 , \qquad I[\tfrac N2] = \sigma^2 A_{N/2}^2 , \qquad I[k] = \frac{\sigma^2}{2} \big( A_k^2 + B_k^2 \big) . $$ {#eq:fftp-ordinates}
Các tung độ khác nhau dùng các phần tử khác nhau của $Z$, và các hàm của những nhóm rời nhau gồm các biến độc lập có mật độ thì độc lập (@prop:jd-functions-independent, cùng nhận xét sau chứng minh của nó). Đó là (a). Tổng $A_k^2 + B_k^2$ có phân phối $\chi^2(2)$, chính là phân phối mũ với trung bình 2 (@def:cl-chi-squared). Một nửa của nó có trung bình 1. Điều này cho (b), với phương sai lấy từ @prop:cl-exponential-moments, và cho (c) với trung bình 1 và phương sai 2 của $\chi^2(1)$.
:::

Số $N$ không xuất hiện trong phân phối ở (b). Một bản ghi dài gấp 16 lần có số tung độ gấp 16 lần, và mỗi tung độ vẫn bất định như trước: độ lệch chuẩn của nó bằng trung bình của nó. Một bản ghi dài hơn không làm cho phổ của nhiễu trơn hơn (@fig:fftp-periodogram).

## Lấy trung bình

Để có một phổ trơn, ta từ bỏ một phần độ phân giải. Hãy cắt bản ghi thành $K$ đoạn độ dài $N$ và lấy trung bình các chu kỳ đồ của chúng.

::: proposition prop:fftp-averaging (Trung bình trên các đoạn rời nhau) {lean="none: the mean and variance of an averaged periodogram need the laws of thm:fftp-periodogram, which the Lean files do not state"}
Cho $x[0], \dots, x[KN - 1]$ độc lập với phân phối $\mathcal{N}(0, \sigma^2)$ và $N$ chẵn. Cho $I_j$ là chu kỳ đồ của đoạn $x[jN], \dots, x[jN + N - 1]$, và $P[k] = \frac1K \sum_{j=0}^{K-1} I_j[k]$. Với $0 < k < \frac N2$, số $P[k]$ có trung bình $\sigma^2$ và phương sai $\frac{\sigma^4}{K}$, và $\frac{2K}{\sigma^2} P[k]$ có phân phối $\chi^2(2K)$.
:::

::: proof
Các đoạn không có mẫu nào chung, nên theo cùng sự kiện đã dùng ở trên, $I_0[k], \dots, I_{K-1}[k]$ độc lập, mỗi số có trung bình $\sigma^2$ và phương sai $\sigma^4$ theo @thm:fftp-periodogram. Phương sai của tổng là $K\sigma^4$ theo @thm:variance-of-sum, và thừa số $\frac1K$ cho $\frac{\sigma^4}{K}$. Theo @eq:fftp-ordinates, $\frac{2K}{\sigma^2} P[k]$ là một tổng của $2K$ bình phương của các biến chuẩn tắc độc lập.
:::

Khi có cửa sổ, các mẫu ở hai đầu mỗi đoạn gần như không được tính đến. Vì vậy năm 1967, Welch đề xuất cho các đoạn chồng lên nhau. **Phương pháp Welch** là trung bình của các chu kỳ đồ của những đoạn chồng lên nhau, mỗi đoạn có một cửa sổ.

::: algorithm alg:fftp-welch (Phương pháp Welch)
Đầu vào: một bản ghi $x$, một cửa sổ $w$ độ dài $N$, một bước dời $S$ với $1 \le S \le N$.

1. $U \leftarrow \sum_n w[n]^2$, và $P[k] \leftarrow 0$ với $0 \le k \le \frac N2$
2. với mỗi $j = 0, 1, \dots, K - 1$, chừng nào đoạn $x[jS], \dots, x[jS + N - 1]$ còn nằm trong bản ghi
3. | $X \leftarrow$ biến đổi của $w[n]\, x[jS + n]$, $0 \le n < N$
4. | $P[k] \leftarrow P[k] + \lvert X[k] \rvert^2$
5. trả về $\frac{P[k]}{KU}$
:::

```go file=examples/C6/fft/periodogram.go region=welch
N, K := len(w), 0.0
P := make([]float64, N/2+1)
for s := 0; s+N <= len(x); s += step {
    X := Mixed(complexes(Times(x[s:s+N], w), N))
    for k := range P {
        P[k] += real(X[k])*real(X[k]) + imag(X[k])*imag(X[k])
    }
    K++
}
for k := range P {
    P[k] /= K * dot(w, w)
}
return P
```

Với nhiễu trắng, phép chia cho $U$ lại cho trung bình $\sigma^2$ (@exr:fftp-noise-bandwidth). Với $S = N$ và cửa sổ chữ nhật, đây là @prop:fftp-averaging. Với $S < N$, các đoạn có chung một số mẫu, các tung độ của chúng phụ thuộc nhau, và mệnh đề không áp dụng được. Với cửa sổ Hann và $S = \frac N2$, sự phụ thuộc này yếu. Trong mô phỏng của chúng tôi với 15 đoạn như vậy, phương sai là khoảng $1.05 \cdot \frac{\sigma^4}{15}$, ở xa hai đầu của phổ. Cùng bản ghi đó chỉ có 8 đoạn rời nhau. Vậy việc chồng các đoạn làm phương sai giảm gần một nửa.

::: figure fig:fftp-periodogram {fig=c6-fftp-periodogram width=1}
Nhiễu trắng với $\sigma = 1$. Bên trái: chu kỳ đồ của 256 mẫu. Ở giữa: của 4096 mẫu, với nhiều tung độ hơn nhưng không kém phần phân tán. Bên phải: trung bình của các chu kỳ đồ của 16 đoạn rời nhau, mỗi đoạn 256 mẫu, lấy từ chính 4096 mẫu đó. Trục ngang là tần số tính theo phần của tốc độ lấy mẫu. Đường nét đứt là trung bình $\sigma^2 = 1$ của mọi tung độ.
:::

## Có một âm hay không?

Một âm thuần có biên độ $A$ tại một ngăn $k$ với $0 < k < \frac N2$ nâng trung bình của $I[k]$ lên thêm $\frac{A^2 N}{4}$. Số hạng này tăng theo $N$, còn nhiễu thì không. Vậy một bản ghi dài hơn thật sự giúp tìm ra một âm. Nhưng một đỉnh phải cao đến đâu? Một tung độ riêng lẻ vượt quá $3.00\, \sigma^2$ với xác suất $0.05$. Trong 511 tung độ, gần như chắc chắn sẽ có vài tung độ như vậy, nên ta phải xét tung độ lớn nhất.

::: proposition prop:fftp-largest-ordinate (Tung độ lớn nhất) {lean="none: the law of the largest ordinate needs the independence and the exponential laws of thm:fftp-periodogram, which the Lean files do not state"}
Cho $x$ như trong @thm:fftp-periodogram, cho $m = \frac N2 - 1 \ge 1$, và cho $\sigma^2$ đã biết. Với $s \ge 0$,
$$ \mathbb{P}\Big( \max_{0 < k < N/2} I[k] > s \sigma^2 \Big) = 1 - (1 - e^{-s})^m . $$ {#eq:fftp-largest}
Xác suất này bằng $\alpha \in (0, 1)$ với $s = s_\alpha = -\log\big( 1 - (1 - \alpha)^{1/m} \big)$.
:::

Bạn chứng minh điều này trong @exr:fftp-largest-ordinate. Với $N = 1024$, ta có $m = 511$, và $s_\alpha = 9.207$ khi $\alpha = 0.05$ và $10.84$ khi $\alpha = 0.01$. Số $s_\alpha$ chỉ tăng như $\log m$.

Điều này cho một phép kiểm định. Hãy nhìn các ngăn giữa $0$ và $\frac N2$, và báo có một âm nếu tung độ lớn nhất vượt quá $s_\alpha \sigma^2$. Nếu bản ghi là nhiễu có phương sai $\sigma^2$ thì báo động giả này có xác suất $\alpha$. Phương sai phải được biết trước, chẳng hạn từ một bản ghi dài không có âm. Nếu ta ước lượng nó từ chính các tung độ đó thì ta cần một phân phối khác, mà Fisher đã tìm ra năm 1929 [@fisher1929].

::: example ex:fftp-hidden-tone (Một âm ẩn trong nhiễu)
Ta lấy $N = 1024$ giá trị nhiễu với $\sigma = 1$ từ bộ sinh số của chúng tôi với hạt giống 1. Tung độ lớn nhất là $6.62$, tại ngăn 52. Nó thấp hơn $9.207$, và ta không báo gì.

Bây giờ ta cộng thêm âm 440 Hz với biên độ $A = 0.3$. Trên đồ thị của các mẫu, bạn không nhìn thấy nó: công suất trung bình $\frac{A^2}{2} = 0.045$ của nó thấp hơn công suất 1 của nhiễu 13.5 dB. Tung độ lớn nhất bây giờ là $21.34$, tại ngăn 56. Theo @eq:fftp-largest, nhiễu đạt đến độ cao này với xác suất $2.8 \cdot 10^{-7}$. Tung độ lớn thứ hai là $6.03$. Từ phần mở đầu, ta biết phần đóng góp của âm: $\frac{A^2 N}{4} \cdot 0.840^2 = 16.26$.

Phép kiểm định mắc sai lầm thuộc cả hai loại. Trong các hạt giống từ 1 đến 8, nhiễu của hạt giống 4 có một tung độ $9.47$ mà không có âm nào, một báo động giả. Với hạt giống 6, bản ghi có âm chỉ đạt đến $9.02$, và ta bỏ sót âm đó.
:::

Nếu nhiễu không trắng thì trung bình của $I[k]$ phụ thuộc vào tần số, và dùng một mức chung cho mọi ngăn là sai. Chương 4 xét vấn đề này.

::: check chk:fftp-periodogram
1. Một bản ghi nhiễu có 2048 mẫu. Bạn cắt nó thành 8 đoạn rời nhau. Trung bình và độ lệch chuẩn của $P[k]$ là bao nhiêu với $\sigma = 1$, và còn lại bao nhiêu ngăn giữa $0$ và tần số gấp?
2. Ai đó tìm thấy một tung độ $5\sigma^2$ tại ngăn 100, và có 511 tung độ. Xác suất có một giá trị như vậy tại ngăn này là bao nhiêu? Xác suất để tung độ lớn nhất cao đến thế là bao nhiêu?
3. Vì sao phải để các ngăn $0$ và $\frac N2$ ngoài @eq:fftp-largest?
:::
