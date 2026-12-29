---
title: "Thuật toán bậc thấp"
source: content/D9-boolean-functions/05-testing-and-learning/06-tlrn-low-degree.md
source_hash: "01c1724a"
translator: agent
reviewed_by: ""
---

Trong mục này, một hàm ẩn $f$ không được cho bởi một bảng. Ta chỉ thấy các ví dụ ngẫu nhiên: các điểm $x$, chọn độc lập và theo phân phối đều, cùng với các giá trị $f(x)$. Mỗi hệ số $\hat{f}(S) = \mathbb{E}[f(x) \chi_S(x)]$ là một trung bình, nên ta có thể ước lượng nó bằng một trung bình trên các ví dụ. Nếu $f$ tập trung trên một họ nhỏ các tập, thì một số ít ước lượng cho một xấp xỉ tốt của $f$.

::: definition def:tlrn-learning (Học dưới phân phối đều) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $\mathcal{C}$ là một tập các hàm $\{-1, 1\}^n \to \{-1, 1\}$, và cho $0 < \varepsilon < 1$ và $0 < \eta < 1$. Một *ví dụ ngẫu nhiên* của $f$ là một cặp $(x, f(x))$ với $x$ có phân phối đều trên $\{-1, 1\}^n$. Một thuật toán *học $\mathcal{C}$ dưới phân phối đều* với sai số $\varepsilon$ và xác suất thất bại $\eta$ nếu, với mọi $f \in \mathcal{C}$, nó nhận các ví dụ ngẫu nhiên độc lập của $f$ và đưa ra một hàm $h$ thỏa

$$ \Pr[\operatorname{dist}(f, h) \le \varepsilon] \ge 1 - \eta . $$

Xác suất này lấy theo các ví dụ và các lựa chọn ngẫu nhiên của thuật toán. Nếu thuật toán còn được hỏi $f(x)$ tại các điểm $x$ do nó chọn, thì nó *học với các câu hỏi*. Hàm $h$ là *giả thuyết*. Thuật toán biết $n$, $\varepsilon$, $\eta$ và các số xác định lớp hàm, như một độ rộng $w$, một kích thước cây $s$ hay một kích thước junta $k$, nhưng không biết gì khác về $f$. Mô hình này là **học dưới phân phối đều**.
:::

Ta đếm chi phí trong một mô hình với chi phí đơn vị. Đọc một ví dụ, đặt một câu hỏi, rút một bit ngẫu nhiên cân đối và làm một phép tính trên các số thực, mỗi việc tốn một bước. Giả thuyết được cho dưới dạng một chương trình mà ta có thể tính giá trị. Ta không đếm riêng kích thước của nó. Trong một cận thời gian như $n^{O(k)} \log(1/\eta)$, ta giả sử $n \ge 2$ và $\eta \le \frac{1}{2}$.

## Một hệ số

::: lemma lem:tlrn-one-coefficient (Ước lượng một hệ số) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$, $S \subseteq [n]$, $\gamma > 0$ và $0 < \eta < 1$. Cho $(x^1, f(x^1)), \dots, (x^m, f(x^m))$ là các ví dụ ngẫu nhiên độc lập, và đặt

$$ a_S = \frac{1}{m} \sum_{j=1}^{m} f(x^j) \chi_S(x^j) . $$

Khi đó $\Pr[\lvert a_S - \hat{f}(S) \rvert \ge \gamma] \le 2 \exp(-m \gamma^2 / 2)$. Vậy $m \ge (2/\gamma^2) \ln(2/\eta)$ cho $\Pr[\lvert a_S - \hat{f}(S) \rvert \ge \gamma] \le \eta$.
:::

::: proof
Các số $f(x^j) \chi_S(x^j)$ là độc lập, mỗi số có giá trị $1$ hoặc $-1$, và mỗi số có trung bình $\mathbb{E}[f \chi_S] = \hat{f}(S)$. Khẳng định thứ nhất suy ra từ cận của Hoeffding [@hoeffding1963] cho các giá trị $\pm 1$ (@thm:hoeffding). Với khẳng định thứ hai, $m \gamma^2 / 2 \ge \ln(2/\eta)$ cho $2 \exp(-m\gamma^2/2) \le \eta$.
:::

Với $\gamma = 0.1$ và $\eta = 0.01$, bổ đề cần $m \ge 200 \ln 200 = 1059.7$, tức là $1060$ ví dụ. Số này không phụ thuộc vào $n$. Đó là số ví dụ cho một tập $S$, cố định trước khi rút các ví dụ.

## Thuật toán

::: theorem thm:tlrn-low-degree (Thuật toán bậc thấp) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $\mathcal{F}$ là một họ gồm $N \ge 1$ tập con của $[n]$, cho $0 < \varepsilon < \frac{1}{2}$ và $0 < \eta < 1$, và đặt

$$ m = \Big\lceil \frac{2N}{\varepsilon} \ln \frac{2N}{\eta} \Big\rceil . $$

**Thuật toán bậc thấp** rút $m$ ví dụ ngẫu nhiên của $f$, tính $a_S$ với mỗi $S \in \mathcal{F}$ như trong @lem:tlrn-one-coefficient, đặt $g = \sum_{S \in \mathcal{F}} a_S \chi_S$, và đưa ra $h = \operatorname{sgn} g$, với $\operatorname{sgn} 0 = 1$. Nếu $f \colon \{-1, 1\}^n \to \{-1, 1\}$ là $\varepsilon$-tập trung trên $\mathcal{F}$, thì với xác suất ít nhất là $1 - \eta$,

$$ \operatorname{dist}(f, h) \le \mathbb{E}[(f - g)^2] < 2\varepsilon . $$

Thuật toán chạy trong $O(m N n)$ bước. Với họ các tập có kích thước nhiều nhất là $d$, ta có $N \le (n + 1)^d$.
:::

::: proof
Kế hoạch: cận hợp làm cho cả $N$ ước lượng đồng thời tốt. Đẳng thức Parseval biến các ước lượng tốt thành một sai số bình phương trung bình nhỏ. Một bất đẳng thức theo từng điểm biến sai số bình phương trung bình thành một cận cho khoảng cách.

*Mọi ước lượng đều tốt.* Đặt $\gamma^2 = \varepsilon / N$. Theo cách chọn $m$, ta có $m \gamma^2 / 2 \ge \ln(2N/\eta)$. Vậy theo @lem:tlrn-one-coefficient, với mỗi $S \in \mathcal{F}$, $\Pr[\lvert a_S - \hat{f}(S) \rvert \ge \gamma] \le 2 \exp(-\ln(2N/\eta)) = \eta / N$. Xác suất của một hợp các biến cố nhiều nhất là tổng các xác suất của chúng. Cận hợp này suy ra từ @thm:probability-properties bằng quy nạp theo số biến cố. Vậy với xác suất ít nhất là $1 - \eta$, mọi $S \in \mathcal{F}$ đều có $\lvert a_S - \hat{f}(S) \rvert < \gamma$.

*Sai số bình phương trung bình.* Trên biến cố này, hàm $f - g$ có hệ số $\hat{f}(S) - a_S$ tại $S \in \mathcal{F}$ và hệ số $\hat{f}(S)$ tại $S \notin \mathcal{F}$. Theo đẳng thức Parseval và sự tập trung,

$$ \mathbb{E}[(f - g)^2] = \sum_{S \in \mathcal{F}} (\hat{f}(S) - a_S)^2 + \sum_{S \notin \mathcal{F}} \hat{f}(S)^2 < N \gamma^2 + \varepsilon = 2\varepsilon . $$

*Khoảng cách.* Cho $x$ là một điểm có $f(x) \ne h(x)$. Nếu $f(x) = 1$, thì $h(x) = -1$, nên $g(x) < 0$ và $f(x) - g(x) > 1$. Nếu $f(x) = -1$, thì $g(x) \ge 0$ và $g(x) - f(x) \ge 1$. Trong cả hai trường hợp, $(f - g)(x)^2 \ge 1$. Vậy $\mathbf{1}[f(x) \ne h(x)] \le (f(x) - g(x))^2$ tại mọi điểm, và lấy trung bình ta được $\operatorname{dist}(f, h) \le \mathbb{E}[(f - g)^2]$.

*Thời gian.* Một giá trị $\chi_S(x)$ là một tích của nhiều nhất $n$ dấu. Vậy mỗi $a_S$ tốn $O(mn)$ bước, và tất cả tốn $O(mNn)$ bước. Cận $N \le (n + 1)^d$ là phép đếm của @sec:tlrn-concentration.
:::

Định lý cần $\varepsilon < \frac{1}{2}$ chỉ vì một cận $2\varepsilon \ge 1$ cho một khoảng cách không nói gì. Để học với sai số $\varepsilon$, hãy chạy thuật toán với $\frac{\varepsilon}{2}$ thay cho $\varepsilon$; khi đó $f$ phải là $\frac{\varepsilon}{2}$-tập trung trên $\mathcal{F}$. Phần chính của chương trình rất ngắn:

```go file=examples/D9/learn/learn.go region=lowdegree
g := map[int]float64{}
for _, s := range SetsUpTo(n, d) {
    g[s] = Estimate(ex, s)
}
```

Với $n = 10$ và $d = 2$, $N = 1 + 10 + 45 = 56$, và với $n = 100$ và $d = 2$, $N = 5051$. Khi $d$ cố định, số ví dụ và thời gian là đa thức theo $n$, $1/\varepsilon$ và $\log(1/\eta)$.

## Một ví dụ

::: example ex:tlrn-low-degree (Một nửa không gian trên mười bit)
Cho $f = \operatorname{sgn}(2x_1 + x_2 + \dots + x_{10})$, hàm tăng của @sec:tlrn-opening. Tổng này là số lẻ, nên nó không bao giờ bằng $0$. Các hệ số chính xác của nó là $\hat{f}(\emptyset) = 0$, $\hat{f}(\{1\}) = \frac{63}{128}$ và $\hat{f}(\{i\}) = \frac{7}{32}$ với $i \ge 2$, nên $W^1[f] = \frac{11025}{16384} \approx 0.6729$. Ta rút $200$ ví dụ với hạt giống $(2026, 5)$ và chạy thuật toán với $\mathcal{F}$ là $11$ tập có kích thước nhiều nhất là $1$. Các ước lượng là $0.070$ tại $\emptyset$, $0.460$ tại $\{1\}$, và

$$ 0.120, \ 0.190, \ 0.210, \ 0.150, \ 0.180, \ 0.190, \ 0.270, \ 0.320, \ 0.310 $$

tại $\{2\}, \dots, \{10\}$. Giả thuyết $\operatorname{sgn} g$ sai tại $68$ trong $1024$ điểm, tức là khoảng cách $0.0664$. Sai số bình phương trung bình là $\mathbb{E}[(f - g)^2] = 0.3719$.
:::

@fig:tlrn-examples vẽ các ước lượng cạnh các giá trị thật. Có ba điểm về ví dụ này đáng chú ý.

- Khoảng cách nhỏ hơn nhiều so với sai số bình phương trung bình. Hàm $f$ chỉ là $0.3271$-tập trung đến bậc $1$. Vậy trong trường hợp tốt nhất, định lý chỉ bảo đảm một khoảng cách nhỏ hơn $0.6542$, tệ hơn việc tung một đồng xu, và nó cần nhiều hơn $200$ ví dụ. Nhưng phần có bậc nhiều nhất là $1$ với các hệ số chính xác, $\sum_{\lvert S \rvert \le 1} \hat{f}(S) \chi_S$, có cùng dấu với $f$ tại mọi điểm, với sai số bình phương trung bình $0.3271$. Hàm dấu có thể bỏ qua một sai số lớn theo trung bình bình phương.
- Thuật toán cần sự tập trung. Với một bảng ngẫu nhiên trên $12$ bit, trọng lượng đến bậc $5$ chỉ là $0.39$ (@fig:tlrn-tail). Vậy dù các ước lượng là gì, $g$ vẫn bỏ sót trọng lượng ở các bậc lớn hơn $5$, và $\mathbb{E}[(f - g)^2] \ge 0.6069$. Khi đó định lý không cho cận nào.
- Một ước lượng từ $200$ ví dụ có sai số dưới $\sqrt{(2/200) \ln 40} = 0.1921$ với xác suất ít nhất là $0.95$, theo @lem:tlrn-one-coefficient. Với cả $11$ ước lượng cùng một lúc và xác suất thất bại tổng cộng $0.05$, cận hợp chỉ cho $\sqrt{(2/200) \ln 440} = 0.2467$.

::: figure fig:tlrn-examples {fig=d9-tlrn-examples width=0.7}
$11$ ước lượng của @ex:tlrn-low-degree từ $200$ ví dụ, vẽ thành các chấm với các vạch có nửa độ dài $0.1921$, cạnh các hệ số chính xác vẽ thành các đoạn ngắn. Tập $\{1\}$ có giá trị chính xác $\frac{63}{128}$, các tập $\{2\}, \dots, \{10\}$ có $\frac{7}{32}$, và $\emptyset$ có $0$.
:::

::: check chk:tlrn-low-degree

1. @lem:tlrn-one-coefficient cần bao nhiêu ví dụ với $\gamma = 0.05$ và $\eta = 0.01$?
2. Vì sao chứng minh của @thm:tlrn-low-degree dùng $\gamma^2 = \varepsilon / N$, chứ không dùng $\gamma = \varepsilon$?
3. Cho $g(x) = 0$ tại một điểm mà $f(x) = -1$. Có đúng là $(f - g)(x)^2 \ge 1$ không?
:::
