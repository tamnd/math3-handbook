---
title: Đồ thị ngẫu nhiên G(n, p) và các ngưỡng đầu tiên của chúng
source: content/D4-probabilistic-method/04-random-graphs/index.md
source_hash: "15d5adcf"
translator: agent
reviewed_by: ""
---

Nối mỗi cặp trong 100 đỉnh bằng một cạnh với xác suất $p$, một cách độc lập. Với $p = 0.005$, bạn thấy các đường đi ngắn và nhiều đỉnh không có cạnh nào, còn với $p = 0.06$, đồ thị liên thông. @fig:gnp-opening cho thấy bốn bước ở giữa. Đồ thị ngẫu nhiên trở nên liên thông ở mật độ nào, và điều gì xảy ra trên đường đi tới đó?

::: figure fig:gnp-opening {fig=d4-gnp-opening width=1}
$G(100, p)$ với bốn giá trị của $p$, từ một số ngẫu nhiên đều trên mỗi cặp (hạt giống 1), nên mỗi đồ thị chứa đồ thị đứng trước nó. Thành phần lớn nhất (tô màu nhấn) có 8, 76, 95 và 100 đỉnh.
:::

Với $p = (\ln n + c)/n$, xác suất để $G(n, p)$ liên thông dần tới $e^{-e^{-c}}$, và trở ngại cuối cùng là một đỉnh không có cạnh nào. Sớm hơn, tại $p = c/n$, hình dạng thay đổi: với $c < 1$, mọi thành phần đều nhỏ, và với $c > 1$, một thành phần khổng lồ chứa một tỉ lệ $\beta(c)$ các đỉnh.

Các công cụ là phương pháp mômen bậc nhất, phương sai, phép ghép cặp và quá trình phân nhánh.

## Mục tiêu

Sau chương này, bạn có thể:

- chuyển một tính chất đơn điệu qua lại giữa $G(n, p)$ và $G(n, m)$;
- chứng minh rằng mọi tính chất đơn điệu đều có một hàm ngưỡng;
- tìm ngưỡng của một đồ thị cố định $H$ từ $m(H)$;
- chứng minh ngưỡng sắc $\ln n / n$ của tính liên thông;
- chứng minh rằng $G(n, c/n)$ có các thành phần nhỏ khi $c < 1$ và có một thành phần khổng lồ khi $c > 1$;
- lấy mẫu $G(n, p)$ trong thời gian $O(n + pn^2)$ và đo các thành phần của nó;
- chứng minh rằng đồ thị ngẫu nhiên đếm được là đồ thị Rado.

## Kiến thức cần có

Từ D1 và P1, như đã nhắc lại ở Chương 1: @thm:linearity-expectation-finite và @thm:markov-inequality. Từ P1: @thm:chebyshev-inequality, [[binomial-distribution|phân phối nhị thức]] và [[poisson-distribution|phân phối Poisson]], @thm:poisson-limit và @thm:chernoff-bound. Cũng từ P1: [[coupling|phép ghép cặp]] (@def:coupling), @thm:borel-cantelli-second và [[branching-process|các quá trình phân nhánh]] (@thm:extinction-probability). Từ D1 và D3: [[connected-component|các thành phần liên thông]], [[tree|cây]], @thm:cayley-formula và @thm:bonferroni. Chương 2 đã đếm các chu trình ngắn (@prop:altr-short-cycles).
