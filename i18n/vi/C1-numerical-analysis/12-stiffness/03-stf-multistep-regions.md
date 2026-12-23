---
title: "Miền ổn định của các phương pháp đa bước"
source: content/C1-numerical-analysis/12-stiffness/03-stf-multistep-regions.md
source_hash: "18900f76"
translator: agent
reviewed_by: ""
---

Một phương pháp đa bước tuyến tính @eq:lmm-method áp dụng cho phương trình thử @eq:stf-test trở thành một phương trình sai phân tuyến tính. Với $f_{n + j} = \lambda y_{n + j}$ và $z = h \lambda$,
$$ \sum_{j = 0}^{k} (\alpha_j - z \beta_j) \, y_{n + j} = 0 , $$ {#eq:stf-lmm-test}
có đa thức đặc trưng là đa thức ổn định $\rho(\zeta) - z \sigma(\zeta)$. Theo @thm:lmm-difference-equation, mọi nghiệm của nó bị chặn khi và chỉ khi đa thức này thỏa điều kiện nghiệm, và đó là định nghĩa của $\mathcal{S}$ trong @def:stf-region. Với $z = 0$, đó là điều kiện nghiệm cho $\rho$, nên $0 \in \mathcal{S}$ đúng khi phương pháp ổn định không. Trong suốt chương này, ta giả sử $\rho$ và $\sigma$ không có nghiệm chung; một nhân tử chung chỉ thêm vào một nghiệm không phụ thuộc $z$.

Với $z$ nhỏ, một nghiệm của đa thức ổn định bám theo nghiệm chính xác. Nếu phương pháp có bậc $p$ thì $\rho(e^{z}) - z \sigma(e^{z}) = O(z^{p + 1})$ theo @thm:lmm-order-conditions với $h = z$ và $y = e^{t}$. Vì nghiệm 1 của $\rho$ là nghiệm đơn với một phương pháp nhất quán ổn định không, định lý hàm ẩn cho một nghiệm $\zeta_1(z) = e^{z} + O(z^{p + 1})$, gọi là nghiệm chính. $k - 1$ nghiệm còn lại xuất phát từ các nghiệm khác của $\rho$, và chúng là các nghiệm ký sinh. Một phương pháp đa bước thất bại trên các bài toán cứng khi một nghiệm ký sinh ra khỏi hình tròn đơn vị, hoặc khi nghiệm chính ra khỏi nó.

## Quỹ tích biên

Nếu $z$ nằm trên biên của $\mathcal{S}$ thì một nghiệm nào đó của $\rho - z \sigma$ nằm trên đường tròn đơn vị, chẳng hạn $\zeta = e^{i \theta}$. Khi đó $\rho(e^{i \theta}) = z \sigma(e^{i \theta})$, và $\sigma(e^{i \theta}) \ne 0$, vì nếu không thì $\rho$ và $\sigma$ có nghiệm chung $e^{i \theta}$. Vậy $z$ nằm trên đường cong đóng
$$ \Gamma = \Big\{ \frac{\rho(e^{i \theta})}{\sigma(e^{i \theta})} : 0 \le \theta \le 2 \pi \Big\} , $$ {#eq:stf-locus}
gọi là **quỹ tích biên** của phương pháp. Đường cong cắt mặt phẳng thành các mảnh liên thông, và trên mỗi mảnh, số nghiệm nằm trong hình tròn không thay đổi.

::: proposition prop:stf-boundary-locus (Quỹ tích biên) {lean="none: chứng minh cần các thành phần liên thông của phần bù của một đường cong và một phép đếm các nghiệm của một đa thức trên mỗi thành phần, và nó dài"}
Cho $G$ là một thành phần liên thông của $\mathbb{C} \setminus \Gamma$, và cho $z_\infty = \alpha_k/\beta_k$ khi $\beta_k \ne 0$. Khi đó hoặc mọi điểm của $G$ khác $z_\infty$ đều nằm trong $\mathcal{S}$, hoặc không điểm nào của $G$ nằm trong đó. Vậy biên của $\mathcal{S}$ nằm trong $\Gamma$.
:::

::: proof
Với $z \in G$, đa thức $\pi_z(\zeta) = \rho(\zeta) - z \sigma(\zeta)$ không có nghiệm trên đường tròn $\lvert \zeta \rvert = 1$, vì một nghiệm như vậy sẽ đặt $z$ lên $\Gamma$. Theo nguyên lý acgumen, số nghiệm của $\pi_z$ trong hình tròn mở, tính cả bội, là
$$ N(z) = \frac{1}{2 \pi i} \oint_{\lvert \zeta \rvert = 1} \frac{\rho'(\zeta) - z \sigma'(\zeta)}{\rho(\zeta) - z \sigma(\zeta)} \, d\zeta . $$
Hàm dưới dấu tích phân liên tục theo $z$ và $\zeta$ trên tích của $G$ với đường tròn, nên $N$ liên tục trên $G$. Nó nhận giá trị nguyên, nên nó là hằng trên tập liên thông $G$. Với $z \ne z_\infty$, đa thức $\pi_z$ có bậc $k$, và vì không nghiệm nào nằm trên đường tròn, $z \in \mathcal{S}$ khi và chỉ khi cả $k$ nghiệm nằm trong hình tròn mở, tức là $N(z) = k$. Điều này đúng với mọi $z \in G$ như vậy hoặc không đúng với $z$ nào.
:::

Vậy miền được tìm trong hai bước: vẽ $\Gamma$, rồi kiểm tra một điểm trong mỗi mảnh. Chương trình tính các điểm của quỹ tích.

```go file=examples/C1/stiff/stiff.go region=boundary-locus
zs := make([]complex128, n+1)
for m := range zs {
    zeta := cmplx.Exp(complex(0, 2*math.Pi*float64(m)/float64(n)))
    rho, sigma, pw := complex(0, 0), complex(0, 0), complex(1, 0)
    for j := range alpha {
        rho += complex(alpha[j], 0) * pw
        sigma += complex(beta[j], 0) * pw
        pw *= zeta
    }
    zs[m] = rho / sigma
}
return zs
```

@fig:stf-boundary-locus cho thấy các bước này với phương pháp Adams-Bashforth bậc 2, có $\rho(\zeta) = \zeta^{2} - \zeta$ và $\sigma(\zeta) = \frac{1}{2} (3 \zeta - 1)$. Điểm $\zeta = 1$ đi đến $z = 0$ và $\zeta = -1$ đi đến $z = 2/(-2) = -1$. Quỹ tích là một đường cong đóng đi qua hai điểm này. Tại $z = -\frac{1}{2}$, bên trong đường cong, $\pi_z(\zeta) = \zeta^{2} - \frac{1}{4} \zeta - \frac{1}{4}$ có các nghiệm $0.640$ và $-0.390$, cả hai nằm trong hình tròn. Vậy $\mathcal{S}$ là phần bên trong đường cong, và trên trục thực, nó là $[-1, 0]$.

::: figure fig:stf-boundary-locus {fig=c1-stf-boundary-locus width=0.95}
Quỹ tích biên của AB2. (a) Đường tròn đơn vị với các điểm $\zeta = e^{i \theta}$ cho $\theta = k \pi/3$. (b) Ảnh của chúng $z = \rho(\zeta)/\sigma(\zeta)$, với cùng các nhãn; đường cong đi qua 0 và $-1$, và phần bên trong được tô bóng là $\mathcal{S}$.
:::

## Các phương pháp Adams và BDF

@fig:stf-adams-regions cho thấy các miền của các phương pháp Adams ở Chương 11. Các phương pháp hiện có miền nhỏ, và miền co lại khi bậc tăng: trên trục thực, chúng kết thúc tại $-2$, $-1$, $-\frac{6}{11}$ và $-0.3$ với AB1 đến AB4. Miền của AB3 thậm chí vươn vào nửa mặt phẳng phải, đến $\operatorname{Re} z = 0.1$. Các phương pháp ẩn có miền lớn hơn, kết thúc tại $-6$, $-3$ và $-1.84$ với AM3 đến AM5, nhưng các miền này cũng bị chặn. AM1 là phương pháp Euler ẩn và AM2 là phương pháp hình thang, có miền chứa toàn bộ nửa mặt phẳng trái, như @sec:stf-a-stability chứng minh. Vậy các phương pháp Adams bậc 3 trở lên không tốt hơn các phương pháp Runge-Kutta hiện có cùng chi phí trên các bài toán cứng.

::: figure fig:stf-adams-regions {fig=c1-stf-adams-regions width=0.95}
(a) Các miền của các phương pháp Adams-Bashforth AB1 đến AB4, kết thúc tại $-2$, $-1$, $-\frac{6}{11}$ và $-0.3$ trên trục thực. (b) Các miền của các phương pháp Adams-Moulton AM3 đến AM5, kết thúc tại $-6$, $-3$ và $-1.84$ và vươn lên đến $3.19$, $1.90$ và $1.51$. Hai hình có thang khác nhau.
:::

Các công thức vi phân lùi có dáng điệu ngược lại. Miền của chúng là phần bên ngoài của một tập bị chặn, như @fig:stf-bdf-regions cho thấy. Với BDF1, chính là phương pháp Euler ẩn, tập không ổn định là hình tròn $\lvert z - 1 \rvert < 1$. Với các bậc cao hơn, tập không ổn định lớn lên. Trên trục thực dương, nó đến 2, 4, $6.67$, $10.67$, $17.07$ và $27.73$ với BDF1 đến BDF6, ở đó nghiệm chính xác tăng và dù sao ta cũng không cần tính ổn định. Toàn bộ trục thực âm nằm trong $\mathcal{S}$ với cả sáu phương pháp. Với BDF3 đến BDF6, tập không ổn định lấn sang nửa mặt phẳng trái gần trục ảo, nên miền chứa một hình quạt quanh trục thực âm nhưng không chứa toàn bộ nửa mặt phẳng. @sec:stf-a-stability đo các hình quạt này.

::: figure fig:stf-bdf-regions {fig=c1-stf-bdf-regions width=0.95}
Các miền của BDF1 đến BDF6 (tô bóng), mỗi miền là phần bên ngoài của tập không ổn định màu trắng, tập này đến 2, 4, $6.67$, $10.67$, $17.07$ và $27.73$ trên trục thực dương. Các tia nét đứt giới hạn hình quạt lớn nhất $\lvert \arg(-z) \rvert \le \alpha$ nằm trong miền, với $\alpha = 90°$, $90°$, $86.03°$, $73.35°$, $51.84°$ và $17.84°$. Các hình có thang khác nhau.
:::

::: check chk:stf-multistep-regions
1. Viết đa thức ổn định của phương pháp hình thang như một phương pháp đa bước và tìm nghiệm của nó.
2. Tính điểm của quỹ tích biên của AB2 với $\theta = \pi/2$.
3. Vì sao $z = 3$ không nằm trong miền của BDF2, còn $z = 5$ thì nằm trong đó?
:::
