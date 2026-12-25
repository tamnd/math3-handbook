---
title: "Đặc trưng ngẫu nhiên"
source: content/C5-data-analysis/11-kernel-methods/07-krn-random-features.md
source_hash: "f552fe18"
translator: agent
reviewed_by: ""
---

Một phương pháp hạch chính xác lưu ma trận Gram cỡ $n \times n$, với $10^{10}$ phần tử khi $n = 10^5$. Một phương pháp tuyến tính trên $D$ đặc trưng tốn khoảng $n D^2$ phép toán và $n D$ số. Mục này xây dựng các đặc trưng ngẫu nhiên $z(x) \in \mathbb{R}^D$ với $\langle z(x), z(y) \rangle \approx k(x, y)$ cho hạch Gauss, và chặn sai số.

## Định lý Bochner

Một hạch trên $\mathbb{R}^p$ là bất biến với phép tịnh tiến nếu $k(x, y) = \kappa(x - y)$ với một hàm $\kappa$ nào đó, như hạch Gauss. Các hạch như vậy là trung bình của các hàm cosin.

::: proposition prop:krn-bochner (Bochner) {lean="none: Mathlib có hàm đặc trưng của các độ đo, nhưng không có định lý Bochner rằng mọi hàm xác định dương liên tục đều là một hàm như vậy"}
Cho $\kappa \colon \mathbb{R}^p \to \mathbb{R}$ liên tục và chẵn, với $\kappa(0) = 1$. Khi đó $k(x, y) = \kappa(x - y)$ là một hạch xác định dương khi và chỉ khi có một phân phối xác suất $P$ trên $\mathbb{R}^p$ với $\kappa(\delta) = \mathbb{E} \cos \langle w, \delta \rangle$ cho $w \sim P$.
:::

Bochner chứng minh định lý này năm 1932 [@bochner1932]. Với hạch Gauss có độ rộng $\sigma$, $P$ là phân phối chuẩn với trung bình 0 và hiệp phương sai $\sigma^{-2} I$. Ta chứng minh trực tiếp trường hợp này. Nếu $w$ có phân phối này, thì $\langle w, \delta \rangle$ có phân phối chuẩn với trung bình 0 và phương sai $s^2 = \lVert \delta \rVert^2 / \sigma^2$, nên nó có cùng phân phối với $s Z$, trong đó $Z$ có phân phối chuẩn tắc. Các mômen bậc chẵn là $\mathbb{E} Z^{2m} = (2m)! / (2^m m!)$, và chuỗi của hàm cosin cho
$$ \mathbb{E} \cos(s Z) = \sum_{m \ge 0} \frac{(-1)^m s^{2m} \, \mathbb{E} Z^{2m}}{(2m)!} = \sum_{m \ge 0} \frac{(-s^2 / 2)^m}{m!} = e^{-s^2/2} = \exp\Big( -\frac{\lVert \delta \rVert^2}{2 \sigma^2} \Big) . $$ {#eq:krn-cos-normal}
Có thể đổi thứ tự của tổng và kỳ vọng, vì tổng các giá trị tuyệt đối của các số hạng là $\cosh(s Z)$, một biến có trung bình hữu hạn.

## Đặc trưng Fourier ngẫu nhiên

::: definition def:krn-random-features (Đặc trưng Fourier ngẫu nhiên)
Cho $\sigma > 0$ và $D \ge 1$. Rút $w_1, \dots, w_D$ độc lập từ phân phối chuẩn với trung bình 0 và hiệp phương sai $\sigma^{-2} I$ trên $\mathbb{R}^p$, và rút $b_1, \dots, b_D$ độc lập, có phân phối đều trên $[0, 2\pi)$, độc lập với các $w_j$. Các **đặc trưng Fourier ngẫu nhiên** của $x \in \mathbb{R}^p$ là
$$ z(x) = \sqrt{2 / D} \, \big( \cos(\langle w_1, x \rangle + b_1), \dots, \cos(\langle w_D, x \rangle + b_D) \big) . $$
:::

::: lean def:krn-random-features
:::

::: theorem thm:krn-random-features (Đặc trưng ngẫu nhiên cho một cặp cố định) {lean="none: thư viện này chỉ có trung bình theo pha, chưa có trung bình theo tần số và cận cho xác suất đuôi"}
Cho $k$ là hạch Gauss có độ rộng $\sigma$, và cố định $x, y \in \mathbb{R}^p$. Khi đó $\mathbb{E} \langle z(x), z(y) \rangle = k(x, y)$, và với mỗi $\varepsilon > 0$
$$ \mathbb{P}\big( |\langle z(x), z(y) \rangle - k(x, y)| \ge \varepsilon \big) \le 2 \exp(-D \varepsilon^2 / 8) . $$
:::

::: proof
Viết $\langle z(x), z(y) \rangle = \frac1D \sum_j X_j$ với $X_j = 2 \cos(\langle w_j, x \rangle + b_j) \cos(\langle w_j, y \rangle + b_j)$. Theo quy tắc $2 \cos u \cos v = \cos(u - v) + \cos(u + v)$,
$$ X_j = \cos \langle w_j, x - y \rangle + \cos\big(\langle w_j, x + y \rangle + 2 b_j\big) . $$
Với mỗi $c$ cố định, trung bình của $\cos(c + 2 b)$ theo $b$ có phân phối đều trên $[0, 2\pi)$ bằng 0, vì tích phân phủ hai chu kỳ trọn vẹn. Vậy số hạng thứ hai có trung bình 0, và theo @eq:krn-cos-normal với $\delta = x - y$, số hạng thứ nhất có trung bình $k(x, y)$. Các $X_j$ độc lập, có trung bình $k(x, y)$ và nhận giá trị trong $[-2, 2]$. Bất đẳng thức Hoeffding (@thm:hoeffding) với $b - a = 4$ cho cận $2 \exp(-2 D \varepsilon^2 / 16)$.
:::

Cận cho một cặp đòi hỏi $D \ge 8 \ln(2/\delta) / \varepsilon^2$ để đạt sai số $\varepsilon$ với xác suất ít nhất $1 - \delta$. Cận hợp trên tất cả $n^2$ cặp của dữ liệu đòi hỏi $D \ge 8 \ln(2 n^2 / \delta) / \varepsilon^2$, số này chỉ tăng theo $\ln n$. Rahimi và Recht chứng minh một cận cho mọi cặp của một tập cùng một lúc [@rahimi2007]. Với một tập compact $M \subset \mathbb{R}^p$ có đường kính $\operatorname{diam} M$, và $\sigma_p^2 = \mathbb{E} \lVert w \rVert^2 = p / \sigma^2$,
$$ \mathbb{P}\Big( \sup_{x, y \in M} |\langle z(x), z(y) \rangle - k(x, y)| \ge \varepsilon \Big) \le 2^8 \Big( \frac{\sigma_p \operatorname{diam} M}{\varepsilon} \Big)^2 \exp\Big( -\frac{D \varepsilon^2}{4 (p + 2)} \Big) . $$
Ta phát biểu cận này mà không chứng minh.

::: algorithm alg:krn-rff (Đặc trưng Fourier ngẫu nhiên)
Đầu vào: độ rộng $\sigma$, số đặc trưng $D$, một hạt giống, các điểm $x_1, \dots, x_n$.
1. với $j = 1, \dots, D$: rút $w_j$ có các tọa độ chuẩn độc lập với độ lệch chuẩn $1/\sigma$, rồi rút $b_j$ có phân phối đều trên $[0, 2\pi)$
2. với mỗi điểm: $z(x_i) \leftarrow \sqrt{2/D} \, (\cos(\langle w_j, x_i \rangle + b_j))_{j = 1, \dots, D}$
3. chạy một phương pháp tuyến tính trên các hàng $z(x_i)$
:::

```go file=examples/C5/kernel/rff.go region=krn-rff
for i, x := range X {
    Z[i] = make([]float64, D)
    for j, w := range f.W {
        Z[i][j] = c * math.Cos(Linear(w, x)+f.B[j])
    }
}
```

@fig:krn-features vẽ ước lượng của $k(x, 0)$ dọc theo một đường thẳng qua gốc tọa độ, với độ rộng 1 và ba số lượng đặc trưng (hạt giống 20261225). Trên 300 điểm của các vành, sai số lớn nhất trên tất cả $300^2$ cặp là 0.916 với $D = 10$, 0.327 với $D = 100$, 0.095 với $D = 1000$ và 0.034 với $D = 10\,000$. Mỗi lần $D$ tăng gấp mười, sai số giảm đi khoảng $\sqrt{10}$ lần, như cận dự đoán.

::: figure fig:krn-features {fig=c5-krn-features width=0.95}
Hạch Gauss $k(x, 0) = e^{-t^2/2}$ có độ rộng 1 tại $x = (t, 0)$, $0 \le t \le 4$, và các ước lượng $\langle z(x), z(0) \rangle$ của nó (hạt giống 20261225). Với 10 đặc trưng, ước lượng xuống tới khoảng $-0.85$. Với 100 đặc trưng, nó nằm phía trên đường cong một khoảng từ 0.07 đến 0.13, và với 1000 đặc trưng, nó nằm cách đường cong không quá 0.05.
:::

@exr:krn-tumour-cv so sánh các đặc trưng ngẫu nhiên với hạch chính xác trên dữ liệu khối u. Chương 10 của tập này nghiên cứu các phép chiếu ngẫu nhiên $x \mapsto G x$ bởi một ma trận Gauss $G$ (@def:jll-random-projection). Các đặc trưng ở trên là một phép chiếu như vậy, theo sau là một phép tịnh tiến và một hàm cosin. Cả hai chương đều chặn sai số cho một cặp bằng một đuôi mũ rồi lấy cận hợp trên các cặp, như trong @thm:jll-lemma, nên số chiều tăng theo $\ln n$.

::: check chk:krn-random-features
1. Vì sao các pha $b_j$ phải ngẫu nhiên? Hãy tìm $\mathbb{E} \langle z(x), z(y) \rangle$ khi mọi $b_j = 0$.
2. Cận cho một cặp đòi hỏi bao nhiêu đặc trưng với $\varepsilon = 0.05$ và $\delta = 0.01$?
3. Trung bình của $\langle z(x), z(x) \rangle$ là bao nhiêu, và nó có thể khác 1 không?
:::
