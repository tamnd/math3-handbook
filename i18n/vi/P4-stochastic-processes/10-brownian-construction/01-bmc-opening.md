---
title: Quỹ đạo trên các lưới mịn dần
source: content/P4-stochastic-processes/10-brownian-construction/01-bmc-opening.md
source_hash: "d0a761e2"
translator: agent
reviewed_by: ""
---

Các phân phối hữu hạn chiều của chuyển động Brown rất đơn giản: $B_0 = 0$, và các số gia trên các khoảng rời nhau độc lập với các phân phối $N(0, t - s)$ (@prop:brown-increments). Vậy một quỹ đạo trên lưới cần một biến chuẩn cho mỗi bước.

::: algorithm alg:bmc-random-walk (Một quỹ đạo Brown trên lưới) {lean="none: thư viện này chỉ có các hiệp phương sai, chưa có phân phối đồng thời"}
Giá trị tại $k/n$ là tổng của $k$ bước độc lập có phân phối $N(0, 1/n)$. Kết quả có đúng phân phối đồng thời của $(B_0, B_{1/n}, \ldots, B_1)$.

```go file=examples/P4/brownian/brownian.go region=walk
// WalkPath returns a Brownian path at the times k/n for k = 0, ..., n. The
// steps are independent with the law N(0, 1/n).
func WalkPath(rng *rand.Rand, n int) []float64 {
    b := make([]float64, n+1)
    for k := 1; k <= n; k++ {
        b[k] = b[k-1] + rng.NormFloat64()/math.Sqrt(float64(n))
    }
    return b
}
```
:::

Chương trình này không mắc sai số nào tại các thời điểm lưới, nhưng nó không nói gì về các thời điểm ở giữa. Vậy ta hỏi: một quá trình có các phân phối hữu hạn chiều của chuyển động Brown thì có quỹ đạo liên tục không?

@fig:bmc-opening cho ta chút hy vọng. Bước lớn nhất giữa hai điểm kề nhau là $0.723$ trên lưới $16$ bước, $0.153$ với $256$ bước và $0.0179$ với $65\,536$ bước. Một bước trên khoảng thời gian $2^{-n}$ có độ lệch chuẩn $2^{-n/2}$, và bước lớn nhất trong $2^n$ bước lớn hơn nó một thừa số cỡ $\sqrt n$. Gộp cả hai hiệu ứng lại, đại lượng này vẫn dần tới $0$.

Có hai điều ngăn một câu trả lời nhanh. Thứ nhất, quỹ đạo có không đếm được thời điểm, còn một lưới chỉ thấy hữu hạn thời điểm trong số đó. Mục 1.6 đã chỉ ra rằng một biến cố của σ-đại số tích trên $\mathbb{R}^{[0, \infty)}$ được quyết định bởi các giá trị tại đếm được thời điểm (@thm:kext-countable-coordinates). Vậy tập các quỹ đạo liên tục không phải là một biến cố ở đó, và quá trình của Chương 1 thậm chí không cho phép ta hỏi về xác suất của nó (@prop:kext-continuous-not-measurable).

Thứ hai, các phân phối hữu hạn chiều không quyết định được câu hỏi này. Giả sử $U$ có phân phối đều trên $[0, 1]$ và độc lập với một chuyển động Brown $B$. Khi đó $B_t + \mathbf{1}_{\{t = U\}}$ có cùng các phân phối hữu hạn chiều với $B$, và các quỹ đạo của nó có một bước nhảy. Vậy ta không thể hy vọng gì hơn điều sau. Có một quá trình nào đó trên cùng không gian xác suất có quỹ đạo liên tục, và tại mỗi thời điểm cố định, nó bằng quá trình đã cho với xác suất $1$.

P3 đã cho một câu trả lời bằng các trung điểm của Lévy (@thm:brown-levy-construction). Cách dựng đó dùng dạng đặc biệt của các phân phối Gauss. Trong chương này ta tìm một điều kiện trên các số gia dùng được cho mọi quá trình. @fig:bmc-map chỉ ra con đường.

::: figure fig:bmc-map {fig=p4-bmc-map width=1.0}
Sơ đồ của chương. Định lý Kolmogorov-Chentsov nằm ở trung tâm. Chuyển động Brown suy ra từ định lý này trong Mục 10.4, và từ chuỗi Wiener trong Mục 10.6 mà không cần đến nó.
:::

::: check chk:bmc-opening
1. Độ lệch chuẩn của một bước trên khoảng thời gian $2^{-16}$ là bao nhiêu? Hãy so sánh nó với bước lớn nhất trong $65\,536$ bước ở phần trên.
2. Một quỹ đạo được tính tại các thời điểm $k/n$ và nối bằng các đoạn thẳng. Quỹ đạo đã nối có phải là một chuyển động Brown không? Hãy xét các số gia của nó bên trong một bước.
3. Vì sao biến cố $\{B_q = 0 \text{ với mọi số hữu tỉ } q \in [0, 1]\}$ thuộc σ-đại số tích, còn biến cố $\{B_t = 0 \text{ với mọi } t \in [0, 1]\}$ thì không?
:::
