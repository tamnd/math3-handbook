---
title: Một cận dưới bằng phép đếm
source: content/D1-discrete-mathematics/14-ramsey/04-erdos-lower-bound.md
source_hash: "4e0bc333"
translator: agent
reviewed_by: ""
---

Mục 2 đã cho cận trên $R(k, k) < 4^{k-1}$. Một cận dưới cần một cách tô màu của một đồ thị đầy đủ lớn không có $K_k$ đỏ và không có $K_k$ xanh. Một cách là tự tay xây dựng một cách tô màu như vậy.

::: example ex:ram-blocks (Một cách tô màu theo khối)
Cho $k \ge 2$ và $n = (k - 1)^2$. Chia các đỉnh của $K_n$ thành $k - 1$ khối, mỗi khối $k - 1$ đỉnh. Tô một cạnh màu đỏ nếu hai đầu mút của nó nằm trong cùng một khối, và màu xanh nếu không. Một $K_k$ đỏ sẽ nằm trong một khối, mà khối chỉ có $k - 1$ đỉnh. Một $K_k$ xanh sẽ có $k$ đỉnh nằm trong các khối khác nhau, mà chỉ có $k - 1$ khối. Vậy $R(k, k) > (k - 1)^2$.
:::

Cận này tăng như $k^2$, trong khi cận trên tăng như $4^k$. Trong nhiều thập kỷ, không ai xây dựng được các cách tô màu tốt hơn nhiều. Năm 1947, P. Erdős đã chứng minh rằng các cách tô màu tốt với cỡ mũ tồn tại, bằng một lập luận không xây dựng cách tô màu nào trong số đó [@erdos1947].

## Phần lớn các cách tô màu là tốt

::: theorem thm:erdos-lower-bound (Cận dưới của Erdős)
Với mọi $k \ge 3$, $R(k, k) > 2^{k/2}$.
:::

::: proof
Đặt $n = \lfloor 2^{k/2} \rfloor$. Ta đếm các cách tô màu các cạnh của $K_n$ bằng đỏ và xanh, với các đỉnh $1, \dots, n$. Có $\binom{n}{2}$ cạnh, nên theo quy tắc nhân (@thm:product-rule) có $2^{\binom{n}{2}}$ cách tô màu. Gọi một cách tô màu là xấu nếu nó có một $K_k$ đỏ hoặc một $K_k$ xanh.

Cố định một tập $S$ gồm $k$ đỉnh. Các cách tô màu làm $S$ đơn sắc cho $\binom{k}{2}$ cạnh bên trong $S$ một màu chung, đỏ hoặc xanh, và cho các cạnh khác màu tùy ý. Vậy có $2 \cdot 2^{\binom{n}{2} - \binom{k}{2}}$ cách tô màu như thế. Mỗi cách tô màu xấu làm ít nhất một trong $\binom{n}{k}$ tập $S$ trở thành đơn sắc. Vậy số cách tô màu xấu nhiều nhất là
$$ \binom{n}{k} \cdot 2 \cdot 2^{\binom{n}{2} - \binom{k}{2}} = 2^{\binom{n}{2}} \cdot \binom{n}{k} \, 2^{1 - \binom{k}{2}} . $$
Ta chỉ ra rằng thừa số $\binom{n}{k} 2^{1 - \binom{k}{2}}$ nhỏ hơn 1. Vì $\binom{n}{k} \le n^k / k!$ và $n \le 2^{k/2}$,
$$ \binom{n}{k} \, 2^{1 - \binom{k}{2}} \le \frac{2^{k^2/2}}{k!} \cdot 2^{1 - k^2/2 + k/2} = \frac{2^{1 + k/2}}{k!} . $$ {#eq:ram-erdos-factor}
Với $k = 3$, vế phải là $2^{2.5}/6 < 5.7/6 < 1$. Khi $k$ tăng thêm 1, tử số tăng theo thừa số $\sqrt{2}$ và mẫu số theo thừa số $k + 1 \ge 4$. Vậy vế phải nhỏ hơn 1 với mọi $k \ge 3$.

Vậy có ít hơn $2^{\binom{n}{2}}$ cách tô màu xấu, và có một cách tô màu nào đó của $K_n$ là tốt. Khi đó $R(k, k) > n$. Vì $R(k, k)$ là một số nguyên và $n = \lfloor 2^{k/2} \rfloor$, điều này cho $R(k, k) \ge n + 1 > 2^{k/2}$.
:::

::: lean thm:erdos-lower-bound
:::

Kết hợp với @eq:ram-four-k,
$$ \sqrt{2}^{\,k} < R(k, k) < 4^{k} \quad \text{với } k \ge 3 . $$ {#eq:ram-diagonal}
Cả hai cận đều là hàm mũ theo $k$, nhưng với các cơ số khác nhau. Với $k = 10$ chúng cho $32 < R(10, 10) < 4^9 = 262\,144$. Thu hẹp khoảng cách này là một trong những bài toán mở chính của tổ hợp. Năm 2023, M. Campos, S. Griffiths, R. Morris và J. Sahasrabudhe đã hạ cơ số 4 của cận trên xuống $4 - \varepsilon$ với một $\varepsilon > 0$ nhỏ cố định [@campos2026]. Từ năm 1947 đến nay, chưa ai nâng được cơ số $\sqrt{2}$ của cận dưới.

## Góc nhìn xác suất

Chứng minh cho thấy nhiều hơn sự tồn tại. Với $k = 20$ và $n = 1024$, thừa số của @eq:ram-erdos-factor nhiều nhất là $2^{11}/20! < 10^{-15}$. Vậy ít hơn một cách tô màu trong $10^{15}$ phép là xấu: hầu hết mọi cách tô màu của $K_{1024}$ đều không có $K_{20}$ đơn sắc. Thế nhưng không ai biết cách viết ra một cách tô màu như thế. Mỗi cách xây dựng tường minh được biết ngày nay đều yếu hơn rất nhiều.

::: remark rem:ram-random (Phép đếm như xác suất)
Chọn màu của mỗi cạnh bằng một đồng xu cân đối, một cách độc lập. Khi đó mỗi cách tô màu có xác suất $2^{-\binom{n}{2}}$, và chứng minh nói rằng một cách tô màu ngẫu nhiên là xấu với xác suất nhỏ hơn 1. Đây là khởi đầu của phương pháp xác suất, mà Chương 15 phát triển: @prop:dp-random-graph đưa ra cùng chứng minh đó bằng ngôn ngữ kỳ vọng.
:::

Chứng minh cho một cận mũ vì nó không bao giờ hỏi một cách tô màu tốt trông như thế nào. Nó so sánh hai con số. Các cách tô màu tốt nhiều hơn các cách tô màu xấu, nên có một cách tô màu tốt.

::: pitfall pit:ram-not-a-construction (Một chứng minh tồn tại không phải là một thuật toán)
Chứng minh bằng phép đếm không cho bạn biết cách tìm một cách tô màu tốt. Bạn có thể chọn một cách tô màu ngẫu nhiên, và nó tốt với xác suất cao. Nhưng để kiểm tra rằng nó tốt, bạn phải thử tất cả $\binom{n}{k}$ tập gồm $k$ đỉnh. Với $n = 1024$ và $k = 20$, số đó có hơn 40 chữ số.
:::

::: check chk:ram-erdos
1. Tính cận của @ex:ram-blocks và cận của @thm:erdos-lower-bound với $k = 4, 10, 20$. Từ $k$ nào trở đi thì cận bằng phép đếm lớn hơn?
2. Trong chứng minh với $k = 4$, $n = 4$: $K_4$ có bao nhiêu cách tô màu, và bao nhiêu cách tô màu làm tập gồm cả bốn đỉnh trở thành đơn sắc?
3. Vì sao chứng minh cần $n \le 2^{k/2}$ mà không phải $n \le 2^{k}$?
:::
