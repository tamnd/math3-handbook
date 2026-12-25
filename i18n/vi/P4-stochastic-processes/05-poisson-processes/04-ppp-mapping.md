---
title: Phép thu hẹp, phép chồng chất, phép ánh xạ và phép tỉa
source: content/P4-stochastic-processes/05-poisson-processes/04-ppp-mapping.md
source_hash: "130c0cf8"
translator: agent
reviewed_by: ""
---

Trong P3 ta đã gộp hai quá trình Poisson trên đường thẳng và tách một quá trình bằng các đồng xu có độ lệch cố định. Cả hai phép toán đều dùng được trên mọi không gian Ba Lan, và một phép toán thứ ba di chuyển các điểm bằng một ánh xạ.

::: proposition prop:ppp-restriction (Phép thu hẹp và phép chồng chất) {lean="none: thư viện này chưa phát biểu tính độc lập của các hạn chế"}
1. Cho $N$ là một quá trình điểm Poisson với cường độ $\Lambda$, và cho $B_1, B_2, \ldots$ là các tập Borel rời nhau. Các phép thu hẹp $N(\cdot \cap B_1), N(\cdot \cap B_2), \ldots$ là các quá trình điểm Poisson độc lập với các cường độ $\Lambda(\cdot \cap B_j)$.
2. Cho $N_1, N_2, \ldots$ là các quá trình điểm Poisson độc lập trên $S$ với các cường độ $\Lambda_1, \Lambda_2, \ldots$, và giả sử $\Lambda = \sum_j \Lambda_j$ là σ-hữu hạn. Khi đó $\sum_j N_j$ là một quá trình điểm Poisson với cường độ $\Lambda$.
:::

::: proof
1. Mỗi phép thu hẹp thỏa mãn @def:ppp-poisson. Để có tính độc lập, chỉ cần xét hữu hạn phép thu hẹp và hữu hạn số đếm của mỗi phép, vì các số đếm này cho các π-hệ sinh ra các σ-đại số (@thm:indep-pi-system). Các tập dùng bên trong $B_j$ cắt $B_j$ thành hữu hạn mảnh rời nhau. Các số đếm của các mảnh, cho mọi $j$ cùng lúc, là độc lập. Vậy các nhóm số đếm ứng với các $j$ khác nhau là độc lập theo @thm:indep-grouping.

2. Đặt $N = \sum_j N_j$. Theo @lem:ppp-poisson-sum, $N(A) \sim \operatorname{Poisson}(\Lambda(A))$. Với các tập rời nhau $A_1, \ldots, A_k$, mọi biến $N_j(A_i)$ đều độc lập, nên các tổng theo $j$ là độc lập. Nếu $S_n$ tăng tới $S$ với $\Lambda(S_n) < \infty$ thì $N(S_n) < \infty$ hầu chắc chắn, và như ở Bước 2 của @thm:ppp-existence, các điểm của mọi $N_j$ tạo thành một danh sách. Vậy $N$ là một quá trình điểm.
:::

Phần 2 mở rộng @prop:mkv-superposition cho đếm được quá trình trên một không gian Ba Lan bất kỳ.

## Phép ánh xạ

Cho $f \colon S \to S'$ là một ánh xạ đo được vào một không gian Ba Lan khác. Ta chuyển mỗi điểm $X_i$ tới $f(X_i)$. Số điểm mới trong $A$ bằng số điểm cũ trong $f^{-1}(A)$.

::: theorem thm:ppp-mapping (Định lý ánh xạ cho quá trình Poisson)
Cho $N$ là một quá trình điểm Poisson trên $S$ với các điểm $X_i$ và cường độ $\Lambda$, và cho $f \colon S \to S'$ là đo được Borel. Giả sử độ đo ảnh $\Lambda' = \Lambda \circ f^{-1}$ là σ-hữu hạn. Khi đó các điểm $f(X_i)$ tạo thành một quá trình điểm Poisson trên $S'$ với cường độ $\Lambda'$. Nếu $\Lambda'(\{y\}) = 0$ với mỗi $y \in S'$ thì hầu chắc chắn các điểm $f(X_i)$ phân biệt.
:::

::: proof
Số đếm là $N'(A) = \sum_{i \le \kappa} \mathbf{1}_A(f(X_i)) = N(f^{-1}(A))$, với phân phối $\operatorname{Poisson}(\Lambda(f^{-1}(A))) = \operatorname{Poisson}(\Lambda'(A))$. Nếu $A_1, \ldots, A_k$ rời nhau thì $f^{-1}(A_1), \ldots, f^{-1}(A_k)$ cũng rời nhau, và các số đếm là độc lập. Vì $\Lambda'$ là σ-hữu hạn, có các tập $S_n' \uparrow S'$ với $\Lambda'(S_n') < \infty$, nên $N'(S_n') < \infty$ hầu chắc chắn. Điều này chứng minh khẳng định thứ nhất, và khẳng định thứ hai là phần 3 của @thm:ppp-existence.
:::

::: lean thm:ppp-mapping
:::

Đây là **định lý ánh xạ cho quá trình Poisson**. Cả hai điều kiện đều cần thiết. Phép chiếu $(x, y) \mapsto x$ đưa quá trình thuần nhất trên mặt phẳng thành một tập có vô hạn điểm trong mỗi khoảng, và $\Lambda'$ vô hạn trên mỗi khoảng. Nếu $f$ là hằng trên một tập có khối lượng dương thì $\Lambda'$ có một nguyên tử, và nhiều điểm có thể rơi vào cùng một chỗ. Các số đếm tính cả bội vẫn có phân phối Poisson.

::: example ex:ppp-distances (Khoảng cách tới gốc tọa độ)
Cho $N$ là quá trình thuần nhất cường độ $\lambda$ trên $\mathbb{R}^2$, và đặt $f(x) = \lvert x \rvert$. Khi đó $\Lambda'([0, r])$ bằng $\lambda$ nhân với diện tích một hình tròn, nên $\Lambda'([0, r]) = \lambda \pi r^2 = \int_0^r 2 \pi \lambda s \, ds$. Các khoảng cách tạo thành một quá trình Poisson trên $[0, \infty)$ có mật độ $2 \pi \lambda r$ tăng theo $r$ (@fig:ppp-mapping). Ta ánh xạ thêm một lần nữa bằng $r \mapsto \lambda \pi r^2$. Cường độ mới gán cho $[0, t]$ khối lượng $t$, nên nó là độ đo Lebesgue. Vậy các diện tích $\lambda \pi R_1^2 < \lambda \pi R_2^2 < \cdots$, ứng với các khoảng cách đã sắp thứ tự $R_k$, là các thời điểm đến của một quá trình Poisson cường độ $1$. Nói riêng, $\lambda \pi R_1^2 \sim \operatorname{Exp}(1)$ như trong @ex:ppp-nearest, và $\lambda \pi R_k^2$ có phân phối $\operatorname{Gamma}(k, 1)$.
:::

::: figure fig:ppp-mapping {fig=p4-ppp-mapping width=1.0 panels=2}
Ánh xạ $x \mapsto \lvert x \rvert$ trên một quá trình mô phỏng cường độ $40$ trong hình tròn đơn vị, từ hạt giống numpy $2$. (a) Các điểm, cùng các đường tròn bán kính $0.25$, $0.5$, $0.75$ và $1$. (b) Các khoảng cách vẽ thành vạch, các số đếm trong bốn vành khuyên vẽ thành cột, và các trung bình $40 \pi (r_2^2 - r_1^2)$ của chúng vẽ thành chấm.
:::

## Phép tỉa

Ta giữ lại mỗi điểm với một xác suất phụ thuộc vào vị trí của nó.

::: proposition prop:ppp-thinning (Phép tỉa theo vị trí) {lean="none: chứng minh dựa vào định lý đánh dấu, mà Lean chưa có"}
Cho $N$ là một quá trình điểm Poisson với các điểm $X_i$ và cường độ $\Lambda$, và cho $p \colon S \to [0, 1]$ là đo được. Khi đã biết các điểm, ta tung các đồng xu độc lập và giữ lại $X_i$ với xác suất $p(X_i)$. Các điểm được giữ lại và các điểm còn lại tạo thành hai quá trình điểm Poisson độc lập, với các cường độ $\Lambda_1(A) = \int_A p \, d\Lambda$ và $\Lambda_0(A) = \int_A (1 - p) \, d\Lambda$.
:::

::: proof
Gọi $\varepsilon_i \in \{0, 1\}$ là đồng xu của $X_i$. Đây là trường hợp các dấu $\varepsilon_i$ trong @thm:ppp-marking của mục sau, mà chứng minh của nó không dùng mệnh đề này. Theo định lý đó, các cặp $(X_i, \varepsilon_i)$ tạo thành một quá trình điểm Poisson trên $S \times \{0, 1\}$. Cường độ của nó là $\Lambda_1$ trên $S \times \{1\}$ và $\Lambda_0$ trên $S \times \{0\}$. Hai phần này rời nhau, và phần 1 của @prop:ppp-restriction cho khẳng định cần chứng minh.
:::

Với $p$ hằng trên đường thẳng, đây là @thm:mkv-thinning. @exr:ppp-thinning chứng minh mệnh đề này từ các số đếm.

Phép tỉa cũng cho một cách lấy mẫu với cường độ không phải hằng số. Nếu $\lambda(x) \le c$ trên $[a, b]$, ta lấy mẫu một quá trình cường độ $c$ và giữ lại $x$ với xác suất $\lambda(x)/c$, như hàm `SampleRate` làm.

::: algorithm alg:ppp-thin (Phép tỉa)
```go file=examples/P4/pointproc/pointproc.go region=thin
// Thin splits a list of points by independent coins: the point x goes to
// kept with the probability p(x), and to rest otherwise.
func Thin[P any](rng *rand.Rand, pts []P, p func(P) float64) (kept, rest []P) {
    for _, x := range pts {
        if rng.Float64() < p(x) {
            kept = append(kept, x)
        } else {
            rest = append(rest, x)
        }
    }
    return kept, rest
}
```
:::

::: lean alg:ppp-thin
:::

Phép thử Go tỉa quá trình cường độ $50$ trên hình vuông đơn vị với $p(x, y) = x$, trong $10^5$ lần chạy với hạt giống $2$. Cả hai cường độ đều có tổng khối lượng $50 \int_0^1 x \, dx = 25$. Các điểm được giữ lại có số đếm trung bình $25.004$ và phương sai $24.93$, các điểm còn lại có $25.011$ và $24.85$. Hiệp phương sai của hai số đếm là $-0.110$, với sai số chuẩn khoảng $25 / \sqrt{10^5} \approx 0.08$. @fig:ppp-thinning cho thấy một lần chạy.

::: figure fig:ppp-thinning {fig=p4-ppp-thinning width=1.0 panels=2}
Phép tỉa một quá trình Poisson mô phỏng cường độ $200$ trên hình vuông đơn vị với $p(x, y) = x$, từ hạt giống numpy $3$. (a) Các điểm được giữ lại vẽ thành chấm đặc, các điểm còn lại vẽ thành vòng tròn rỗng. (b) Số điểm được giữ lại trong mười dải thẳng đứng, cùng các trung bình $20x$ tại điểm giữa $x$ của mỗi dải.
:::

::: check chk:ppp-mapping
1. Các ngôi sao tạo thành một quá trình Poisson thuần nhất cường độ $\lambda$ trong $\mathbb{R}^3$. Hãy tìm mật độ của cường độ của các khoảng cách từ chúng tới gốc tọa độ.
2. Cho $N$ là quá trình thuần nhất cường độ $1$ trên $[0, \infty)$, và giữ lại điểm $x$ với xác suất $e^{-x}$. Tổng số điểm được giữ lại có phân phối gì?
3. Các điểm của một quá trình thuần nhất trên $\mathbb{R}$ được làm tròn xuống thành số nguyên. Kết quả có phải là một quá trình điểm Poisson trên $\mathbb{R}$ không? Các điểm của nó có phân biệt không?
:::
