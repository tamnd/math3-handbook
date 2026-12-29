---
title: "Độ ảnh hưởng và bất đẳng thức Poincaré"
source: content/D9-boolean-functions/02-influences/index.md
source_hash: "12e9911c"
translator: agent
reviewed_by: ""
---

Một cuộc bỏ phiếu của $n$ người là một hàm Boole của $n$ bit. Chương này đo xem một bit quyết định giá trị của hàm thường xuyên đến mức nào. Con số đó, độ ảnh hưởng của bit, là một tổng bình phương các hệ số Fourier, và tổng của nó theo mọi bit chặn trên phương sai.

::: figure fig:infl-edges {fig=d9-infl-edges width=0.5}
Đa số của ba phiếu trên hình lập phương $\{-1, 1\}^3$. Một đỉnh tô kín có giá trị $-1$. Sáu cạnh đậm nối các đỉnh có giá trị khác nhau, hai cạnh theo mỗi hướng. Vậy mỗi người bỏ phiếu có độ ảnh hưởng $\frac{2}{4} = \frac{1}{2}$, và tổng độ ảnh hưởng là $\frac{3}{2}$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính độ ảnh hưởng của một tọa độ và tổng độ ảnh hưởng bằng cách đếm cạnh và từ các hệ số Fourier, và dùng đạo hàm $D_i f$;
- chứng minh bất đẳng thức Poincaré $\operatorname{Var}(f) \le \mathbf{I}[f]$ theo hai cách, và nói khi nào có dấu bằng;
- chứng minh rằng hàm đa số có tổng độ ảnh hưởng lớn nhất trong các hàm Boole tăng, và ước lượng tổng đó bằng $\sqrt{2n/\pi}$;
- chứng minh bất đẳng thức đẳng chu theo cạnh của hình lập phương bằng quy nạp, và so sánh nó với bất đẳng thức Poincaré khi tập nhỏ;
- chọn các tham số của hàm bộ lạc (tribes function) để nó gần cân bằng và mọi độ ảnh hưởng đều xấp xỉ $\ln n / n$;
- định nghĩa độ ảnh hưởng cho các hàm của những biến ngẫu nhiên độc lập, và chứng minh $\operatorname{Var}(f) \le \sum_i \operatorname{Inf}_i[f]$ trong trường hợp đó.

## Kiến thức cần có

Bạn cần Chương 1: khai triển trong @thm:wcub-expansion, đẳng thức Plancherel và đẳng thức Parseval (@thm:wcub-parseval, @prop:wcub-mean-variance), các trung bình theo một số tọa độ (@prop:wcub-averaging) và các hệ số của hàm đa số (@prop:wcub-majority). Bạn cần [[hypercube-graph|đồ thị siêu lập phương]] $Q_n$ (@def:graph-hypercube), [[up-set|tập trên]] (@def:corr-up-set), và [[variance|phương sai]] (@def:variance) cùng bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz-expectation). @sec:infl-majority dùng công thức Stirling (@thm:stirling). @sec:infl-product dùng [[product-measure|độ đo tích]] và định lý Fubini (@thm:fub-fubini).
