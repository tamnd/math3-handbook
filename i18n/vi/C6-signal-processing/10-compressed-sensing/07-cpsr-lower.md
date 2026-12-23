---
title: "Không phương pháp ổn định nào cần ít hơn nhiều"
source: content/C6-signal-processing/10-compressed-sensing/07-cpsr-lower.md
source_hash: "0ec9b286"
translator: agent
reviewed_by: ""
---

Các ma trận ngẫu nhiên cần khoảng $k \log \frac Nk$ hàng. Một ma trận khéo chọn có thể cần ít hơn không? Với theo đuổi cơ sở, câu trả lời là không, nếu không kể một thừa số hằng. Nhưng nếu ta bỏ tính ổn định, $2k$ số là đủ.

## Một cận dưới cho theo đuổi cơ sở

Ý tưởng là tìm nhiều vectơ thưa cách xa nhau theo chuẩn 1. Khi đó các ảnh của chúng cũng phải cách xa nhau, theo một chuẩn thích hợp trên $\mathbb{R}^m$. Nhưng trong $\mathbb{R}^m$ chỉ có chỗ cho $3^m$ điểm như vậy. Chứng minh theo [@foucartrauhut2013, Chapter 10].

::: lemma lem:cpsr-packing (Nhiều tập có giao nhỏ) {lean="none: the packing of k-sets with small intersections needs a counting argument with binomial coefficients and a greedy choice, which has no short proof from Mathlib"}
Cho $1 \le k \le \frac N2$. Có ít nhất $\big( \frac{N}{4k} \big)^{k/2}$ tập gồm $k$ chỉ số từ $\{1, \dots, N\}$ sao cho hai tập bất kỳ trong số đó có ít hơn $\frac k2$ chỉ số chung.
:::

::: proof
Chọn lần lượt từng tập. Sau mỗi lần chọn, gạch bỏ mọi tập có $k$ phần tử có ít nhất $\frac k2$ chỉ số chung với tập vừa chọn. Cho $p = \lfloor \frac k2 \rfloor$ và $q = \lceil \frac k2 \rceil$, nên $p + q = k$. Một tập bị gạch bỏ có $j \ge q$ chỉ số trong tập vừa chọn và $k - j \le p$ chỉ số ở ngoài. Vậy số các tập bị gạch bỏ không vượt quá
$$ \sum_{j=q}^{k} \binom kj \binom{N-k}{k-j} \le 2^k \binom{N-k}{p} . $$
Ở đây ta đã dùng việc $\binom{N-k}{i}$ tăng theo $i$ cho đến $\frac{N-k}{2}$, và $p \le \frac k2 \le \frac{N-k}{2}$. Ta có thể tiếp tục chừng nào còn một tập. Vậy số các tập được chọn ít nhất là
$$ \frac{\binom Nk}{2^k \binom{N-k}{p}} = \frac{1}{2^k} \cdot \frac{N (N-1) \cdots (N-k+1)}{(N-k) \cdots (N-k-p+1)} \cdot \frac{p!}{k!} \ge \frac{1}{2^k} \prod_{i=0}^{q-1} \frac{N-i}{k-i} \ge \frac{1}{2^k} \Big( \frac Nk \Big)^{q} . $$
Trong bất đẳng thức thứ nhất, $p$ thừa số cuối của tử số không nhỏ hơn $p$ thừa số của mẫu số. Vì $q \ge \frac k2$, kết quả ít nhất là $\big( \frac{N}{4k} \big)^{k/2}$.
:::

::: theorem thm:cpsr-lower-bound (Một cận dưới cho số phép đo) {lean="none: the lower bound for the measurements needs the packing lemma and a volume argument for the images of the 1-balls, which Mathlib does not give in this form"}
Cho $A$ là một ma trận thực $m \times N$ với $2k \le N$, và giả sử mọi vectơ $2k$-thưa $x \in \mathbb{R}^N$ là một nghiệm của theo đuổi cơ sở đối với $y = Ax$. Khi đó
$$ m \ge \frac{1}{\log 9} \, k \log \frac{N}{4k} . $$ {#eq:cpsr-lower}
:::

::: proof
Với $w$ trong tập giá trị của $A$, cho $\lVert w \rVert_A$ là giá trị nhỏ nhất của $\lVert z \rVert_1$ trên mọi $z$ với $Az = w$. Đây là một chuẩn trên tập giá trị (@exr:cpsr-quotient). Giả thiết nói rằng $\lVert Ax \rVert_A = \lVert x \rVert_1$ với mọi vectơ $2k$-thưa $x$.

Cho $T_1, \dots, T_n$ là các tập của @lem:cpsr-packing, và cho $x_i$ có các thành phần $\frac1k$ trên $T_i$ và $0$ ở các chỗ khác. Khi đó $\lVert x_i \rVert_1 = 1$. Hiệu $x_i - x_j$ là $2k$-thưa, và nó có nhiều hơn $2 (k - \frac k2) = k$ thành phần khác không có độ lớn $\frac1k$. Vậy
$$ \lVert A x_i \rVert_A = 1 \qquad \text{và} \qquad \lVert A x_i - A x_j \rVert_A = \lVert x_i - x_j \rVert_1 > 1 \quad (i \ne j) . $$

Tập giá trị có một số chiều $r \le m$. Theo chuẩn $\lVert \cdot \rVert_A$, các quả cầu bán kính $\frac12$ quanh $n$ điểm $Ax_i$ rời nhau, và chúng nằm trong quả cầu bán kính $\frac32$ quanh $0$. Ta so sánh các thể tích trong $\mathbb{R}^r$ và được $n \big( \frac12 \big)^r \le \big( \frac32 \big)^r$, nên $n \le 3^r \le 3^m$. Cùng với bổ đề,
$$ m \log 3 \ge \log n \ge \frac k2 \log \frac{N}{4k} . $$
Ta chia cho $\log 3$.
:::

Vậy không thể cải thiện cỡ $k \log \frac Nk$ trong @thm:cpsr-gaussian. Hằng số $\frac{1}{\log 9} = 0.455$ là nhỏ, và với $N$ vừa phải thì một phép đếm đơn giản mạnh hơn. Cho $4k \le N$. Nếu mọi vectơ $2k$-thưa là nghiệm duy nhất, thì $4k$ cột bất kỳ độc lập tuyến tính (@exr:cpsr-injective), và $m \ge 4k$. Với $N = 10^6$ và $k = 10$, định lý cho $m \ge 47$, và phép đếm cho $m \ge 40$. Với $N = 256$ và $k = 8$ chúng cho $8$ và $32$. Lôgarit là một phát biểu về các $N$ lớn.

## Phương pháp Prony

Năm 1795 Prony nghiên cứu áp suất của các chất hơi và muốn viết các giá trị đo được thành tổng của các hàm mũ [@prony1795]. **Phương pháp Prony** giải bài toán của ta với $2k$ số.

::: proposition prop:cpsr-prony (Vectơ thưa từ $2k$ số) {lean="none: Prony's method needs the Hankel matrices of the power sums as products of Vandermonde matrices with their ranks and the polynomial with the given zeros, which has no short proof from Mathlib"}
Cho $t_1, \dots, t_N \in \mathbb{K}$ khác nhau từng đôi, cho $x \in \mathbb{K}^N$ là $k$-thưa với $2k \le N$, và cho
$$ y_j = \sum_{i=1}^{N} x_i t_i^{\,j} , \qquad j = 0, 1, \dots, 2k - 1 . $$ {#eq:cpsr-powers}
Với $1 \le n \le k$, cho $H_n$ là ma trận $n \times n$ có các phần tử $y_{i+j}$, $0 \le i, j < n$. Cho $r = \lVert x \rVert_0 \ge 1$.

1. $H_r$ khả nghịch, và $H_n$ không khả nghịch với $r < n \le k$.
2. Hệ $H_r c = -(y_r, \dots, y_{2r-1})$ có một nghiệm duy nhất $c = (c_0, \dots, c_{r-1})$. Các không điểm của $p(z) = z^r + c_{r-1} z^{r-1} + \dots + c_0$ là các số $t_i$ có $x_i \ne 0$.

Vậy $x$ được xác định bởi $2k$ số $y_0, \dots, y_{2k-1}$.
:::

Ý tưởng là dãy $y_j$ thỏa mãn một phương trình sai phân, như trong @sec:ztrf-difference. Cho $p$ là đa thức monic có các không điểm là $r$ số $t_i$ với $x_i \ne 0$. Ta nhân $p(t_i) = 0$ với $x_i t_i^{\,j}$ và cộng theo $i$:
$$ y_{j+r} + c_{r-1} y_{j+r-1} + \dots + c_0 y_j = 0 , \qquad j = 0, \dots, r - 1 . $$ {#eq:cpsr-recurrence}
Đây là $r$ phương trình tuyến tính cho các hệ số. Khi ta đã biết các không điểm, các giá trị $x_i$ có được từ một hệ với một ma trận Vandermonde (@def:itp-vandermonde). @exr:cpsr-prony hỏi chứng minh.

Với $t_i = e^{-2\pi i (i-1)/N}$, trong đó chữ $i$ đứng trước dấu ngoặc là đơn vị ảo, $2k$ số này là $2k$ hệ số đầu tiên của biến đổi Fourier rời rạc của $x$, không có thừa số $\frac{1}{\sqrt N}$ (@def:cip-dft). Với vectơ xuyên suốt, $16$ số phức là đủ, thay cho $64$ số thực.

::: example ex:cpsr-prony (Phương pháp Prony trên bốn số)
Cho $k = 2$ và $y = (5, -0.5, 2.75, -1.625)$. Hệ phương trình cho $c$ là
$$ \begin{aligned} 5 c_0 - 0.5 c_1 &= -2.75 , \\ -0.5 c_0 + 2.75 c_1 &= 1.625 , \end{aligned} $$
với nghiệm $c_0 = -0.5$, $c_1 = 0.5$. Đa thức là $z^2 + 0.5 z - 0.5 = (z + 1)(z - 0.5)$. Các trọng số thỏa mãn $w_1 + w_2 = 5$ và $-w_1 + 0.5 w_2 = -0.5$, nên $w_1 = 2$ và $w_2 = 3$. Dữ liệu là
$$ y_j = 2 \cdot (-1)^j + 3 \cdot 0.5^j . $$

Bây giờ cho số cuối có một sai số $0.01$, tức là $y_3 = -1.615$. Cùng các bước ấy cho các không điểm $-0.99778$ và $0.50148$ và các trọng số $2.0059$ và $2.9941$. Ở đây một sai số nhỏ có ảnh hưởng nhỏ.
:::

::: algorithm alg:cpsr-prony (Phương pháp Prony)
Các số $t_i$ là các phần tử của `node`. Hàm `gauss` giải một hệ tuyến tính và trả về `false` nếu ma trận suy biến trong phạm vi sai số làm tròn. Chương trình thử $n = k, k - 1, \dots$ cho đến khi $H_n$ khả nghịch, và chọn $r$ nút mà tại đó $|p|$ nhỏ nhất.

```go file=examples/C6/sensing/prony.go region=prony

// Prony returns the vector x with at most k entries that are not 0 and with
// y[i] = sum over l of x[l] node[l]^i for i = 0, ..., 2k-1.
func Prony(y, node []complex128, k int) []complex128 {
    x := make([]complex128, len(node))
    for r := k; r > 0; r-- {
        h, b := make([][]complex128, r), make([]complex128, r)
        for i := range h {
            h[i], b[i] = append([]complex128(nil), y[i:i+r]...), -y[i+r]
        }
        c, ok := gauss(h, b)
        if !ok {
            continue // x has fewer than r entries that are not 0
        }
        order, size := make([]int, len(node)), make([]float64, len(node))
        for l, z := range node {
            p := complex(1, 0)
            for i := r - 1; i >= 0; i-- {
                p = p*z + c[i]
            }
            order[l], size[l] = l, cmplx.Abs(p)
        }
        sort.Slice(order, func(i, j int) bool { return size[order[i]] < size[order[j]] })
        v := make([][]complex128, r)
        for i := range v {
            v[i] = make([]complex128, r)
            for j, l := range order[:r] { // the r nodes nearest to a zero
                v[i][j] = cmplx.Pow(node[l], complex(float64(i), 0))
            }
        }
        if w, ok := gauss(v, append([]complex128(nil), y[:r]...)); ok {
            for j, l := range order[:r] {
                x[l] = w[j]
            }
        }
        break
    }
    return x
}

```
:::

Với dữ liệu chính xác, phương pháp này hoàn hảo, còn với dữ liệu có nhiễu nó có thể thất bại hoàn toàn. Chúng tôi đã chạy chương trình trên $200$ vectơ ngẫu nhiên có $8$ thành phần khác không trong $\mathbb{R}^{256}$ và $16$ hệ số Fourier đầu tiên. Chúng tôi cộng vào phần thực và phần ảo của mỗi số một sai số có phân phối chuẩn với độ lệch chuẩn $s$. Bảng cho biết giá tìm được đúng bao nhiêu lần.

| $s$ | $0$ | $10^{-9}$ | $10^{-6}$ | $10^{-4}$ | $10^{-2}$ |
| --- | --- | --- | --- | --- | --- |
| số lần giá đúng, trong $200$ | 200 | 196 | 145 | 72 | 4 |

Lý do là một số thành phần khác không của $x$ nằm gần nhau. Trong $178$ của $200$ vectơ, có hai thành phần như vậy cách nhau nhiều nhất $8$ vị trí, đếm theo vòng tròn. Khi đó hai trong số các số $t_i$ khác nhau chưa đến $0.2$, và với hai vị trí kề nhau thì chỉ $0.025$. Các lũy thừa của chúng cho đến lũy thừa thứ $15$ gần giống nhau, và $H_8$ gần như suy biến.

Vậy hai nửa của mục này không mâu thuẫn với nhau. Cận dưới nói về theo đuổi cơ sở. Một cận tương tự đúng với mọi phương pháp có một cận sai số ổn định như @eq:cpsr-stable: nó cần $m \ge c \, k \log \frac Nk$ phép đo [@foucartrauhut2013, Chapter 10]. Thừa số $\log \frac Nk$ là cái giá của sự ổn định.

::: check chk:cpsr-lower
1. Chứng minh của @thm:cpsr-lower-bound dùng ở đâu các vectơ có $2k$ chứ không chỉ $k$ thành phần khác không?
2. $H_1$ và $H_2$ là gì với $x$ có một thành phần khác không $x_i = 4$ và $t_i = 3$?
3. Cần bao nhiêu hệ số Fourier đầu tiên để tìm một vectơ có một thành phần khác không, và làm sao tìm vị trí của thành phần đó?
:::
