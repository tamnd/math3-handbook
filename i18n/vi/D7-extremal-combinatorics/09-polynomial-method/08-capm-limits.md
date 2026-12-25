---
title: "Phương pháp này không làm được gì"
source: content/D7-extremal-combinatorics/09-polynomial-method/08-capm-limits.md
source_hash: "5955a56d"
translator: agent
reviewed_by: ""
---

## Ba tập khác nhau

Cận trên $2.7552$ và cận dưới $2.2202$ của giới hạn $\gamma$ cách nhau rất xa. Dùng hạng lát cẩn thận hơn, ta có thể hạ cận trên xuống không? Có một lý do để nghi ngờ điều đó. Chứng minh không dùng việc ba điểm của một đường thẳng thuộc cùng một tập.

::: definition def:capm-three-colors (Tập không chứa tổng ba màu)
Cho $n \ge 1$. Một [tập không chứa tổng ba màu]{.idx} (tri-colored sum-free set) trong $\mathbb{F}_3^n$ có $N$ phần tử là một danh sách gồm $N$ bộ ba $(x_i, y_i, z_i)$ các điểm của $\mathbb{F}_3^n$ sao cho với mọi $i, j, k \in \{1, \dots, N\}$
$$ x_i + y_j + z_k = 0 \iff i = j = k . $$
:::

Theo @eq:capm-all-equal, một tập mũ $A$ cho một danh sách như vậy với các bộ ba $(a, a, a)$ với $a \in A$. Vậy số phần tử lớn nhất của một danh sách như vậy ít nhất là $c(n)$. Cận trên thì vẫn như cũ.

::: proposition prop:capm-three-colors (Cùng một cận với ba màu)
Một tập không chứa tổng ba màu trong $\mathbb{F}_3^n$ có số phần tử không vượt quá $3 M(n) \le 3 \cdot 2.7552^n$.
:::

::: proof
Với $T$ trong @eq:capm-line-polynomial, đặt $S(i, j, k) = T(x_i, y_j, z_k)$ trên $\{1, \dots, N\}^3$. Hàm này bằng 1 với $i = j = k$ và bằng 0 nếu không. Theo @lem:capm-diagonal, hạng lát của hàm này là $N$. Theo @lem:capm-low-degree, đa thức $T$ trên $\mathbb{F}_3^n \times \mathbb{F}_3^n \times \mathbb{F}_3^n$ là tổng của không quá $3M(n)$ lát. Ta thay $x_i$, $y_j$ và $z_k$ vào, và mỗi lát trở thành một lát theo $i, j, k$. Vậy $N \le 3 M(n)$.
:::

::: remark rem:capm-sharp (Với ba màu, cơ số này là đúng)
R. Kleinberg, W. Sawin và D. Speyer nghiên cứu các danh sách như vậy có thể lớn đến đâu [@kleinberg2018]. Cùng với một kết quả của L. Pebody [@pebody2018], công trình của họ cho thấy rằng không thể cải thiện cơ số. Gọi $\theta = 2.75510\ldots$ là giá trị nhỏ nhất của $u^{-2/3}(1 + u + u^2)$ với $0 < u \le 1$. Với mỗi $\delta > 0$ và mọi $n$ đủ lớn, có một tập không chứa tổng ba màu trong $\mathbb{F}_3^n$ với ít nhất $(\theta - \delta)^n$ phần tử. Ta phát biểu kết quả này mà không chứng minh.
:::

Vậy một chứng minh cho một cơ số nhỏ hơn với các tập mũ phải dùng việc ba tập bằng nhau. Hạng lát của hàm $T$ trên một tập mũ đúng bằng $\lvert A \rvert$, nhưng cách chặn trên hạng lát này chỉ nhìn thấy đa thức.

## Bốn điểm lập thành cấp số cộng

Phương pháp này cũng thất bại với các mẫu dài hơn. Cho $p \ge 5$ là một số nguyên tố. Bốn điểm $x, y, z, w \in \mathbb{F}_p^n$ lập thành cấp số cộng thỏa mãn hai phương trình $x - 2y + z = 0$ và $y - 2z + w = 0$. Một tích như trong @eq:capm-line-polynomial phải kiểm tra cả hai phương trình tại mỗi tọa độ. Thừa số cho một tọa độ là
$$ \big( 1 - (x_i - 2y_i + z_i)^{p-1} \big) \big( 1 - (y_i - 2z_i + w_i)^{p-1} \big) , $$
nên bậc toàn phần là $2(p-1)n$. Khi chia thành bốn nhóm biến, ta có một nhóm với bậc không vượt quá $\frac{(p-1)n}{2}$. Nhưng đây là bậc trung bình của các đơn thức có số mũ không vượt quá $p - 1$. Do phép đối xứng $\alpha_i \mapsto p - 1 - \alpha_i$, ít nhất một nửa trong tất cả $p^n$ đơn thức có bậc không vượt quá số này. Khi đó cận ít nhất là $4 \cdot \frac{p^n}{2}$, lớn hơn số tất cả các điểm. Đây cũng là khó khăn đã gặp với hoa hướng dương bốn cánh trong @sec:capm-sunflowers.

::: pitfall pit:capm-method-and-truth (Giới hạn của một phương pháp không phải là một cận dưới)
@rem:capm-sharp không nói rằng có các tập mũ với $2.75^n$ điểm. Nhận xét ấy nói rằng một loại chứng minh không thể cho một cơ số nhỏ hơn. Các tập mũ đã biết nhỏ hơn nhiều, và giới hạn đúng $\gamma$ có thể gần $2.23$, gần $2.7551$ hoặc nằm giữa hai số đó.
:::

## Tình trạng hiện nay của câu hỏi

@fig:capm-rates cho thấy các cận của $\gamma$ qua các năm. Trong một thời gian dài, các cận trên đến từ giải tích Fourier. R. Meshulam chứng minh năm 1995 rằng $c(n) \le \frac{C \cdot 3^n}{n}$ với một hằng số tuyệt đối $C$ [@meshulam1995]. M. Bateman và N. Katz cải thiện cận này năm 2012 thành $\frac{C \cdot 3^n}{n^{1 + \varepsilon}}$ với một $\varepsilon > 0$ cố định nào đó [@batemankatz2012]. Cả hai cận đều có tốc độ 3 khi qua giới hạn, nên chúng không cho thấy $\gamma < 3$.

::: figure fig:capm-rates {fig=d7-capm-rates width=1}
Các cận của giới hạn $\gamma$ của các tốc độ, theo năm của bài báo trên tạp chí. (a) Cận trên giảm từ $3$ xuống $2.7552$ vào năm 2017. Miền xám nằm giữa hai cận. (b) Các cận dưới $2.2173$ năm 2004, $2.2180$ năm 2023 và $2.2202$ năm 2024 trên một thang chi tiết hơn. Điểm rỗng là tuyên bố $2.2203$ của một bản thảo năm 2025. Tuyên bố $2.2304$ năm 2026 nằm phía trên thang của (b).
:::

Vào thời điểm viết chương này, cận dưới tốt nhất trong một bài báo đã được bình duyệt là $2.2202$ [@romeraparedes2024]. Một bản thảo ngày 11 tháng 8 năm 2025 của Y. Zhai và các đồng tác giả tuyên bố $2.2203$ [@zhai2025], cũng nhờ một phép tìm kiếm với một mô hình ngôn ngữ. Một bản thảo ngày 10 tháng 6 năm 2026 của P. Hametner và F. Tyrrell tuyên bố rằng tốc độ của một tập mũ riêng lẻ không bao giờ bằng $\gamma$ [@hametnertyrrell2026]. Lý do là luôn có một tập mũ trong không gian có số chiều lớn hơn với tốc độ tốt hơn. Một bản thảo ngày 23 tháng 11 năm 2026 của Z. Lu tuyên bố nhiều hơn, và phiên bản thứ hai của nó, ngày 16 tháng 12 năm 2026, cho $\gamma > 2.230431461$ [@lu2026]. Ba bản thảo này chưa được bình duyệt vào thời điểm viết chương này, và ta không dùng bản thảo nào trong số đó. Giá trị đúng của $\gamma$ giữa $2.2202$ và $2.7552$ chưa được biết.

Với các tập con của $\{1, \dots, N\}$ không có cấp số cộng ba số hạng, tình hình lại khác. Trong trường hợp ấy, điều tương tự với một cận $N^{1 - \delta}$ là sai, vì có các tập của Behrend (@eq:rmvl-behrend). D8 Tổ hợp cộng tính xét câu hỏi này. Trong D23, các đa thức bậc thấp lại xuất hiện, cho các điểm và các đường thẳng trong mặt phẳng và trong không gian.

::: check chk:capm-limits
1. Viết điều kiện của @def:capm-three-colors với $N = 2$ thành một danh sách gồm 8 khẳng định. Tìm một danh sách như vậy gồm 2 bộ ba với $n = 1$.
2. Tại sao chứng minh của @thm:capm-ellenberg-gijswijt không thể cho cận $2.7^n$ với mọi $n$ đủ lớn, nếu ta chỉ thay đổi cách chia nhóm các đơn thức?
3. Từ $c(n) \le \frac{C \cdot 3^n}{n}$ suy ra cận nào của $c(n)^{1/n}$?
:::
