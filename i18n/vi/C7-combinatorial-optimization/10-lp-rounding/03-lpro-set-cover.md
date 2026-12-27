---
title: "Thuật toán tham lam và bài toán đối ngẫu của nó"
source: content/C7-combinatorial-optimization/10-lp-rounding/03-lpro-set-cover.md
source_hash: "5e49fcc9"
translator: agent
reviewed_by: ""
---

Các trạm cứu hỏa là một trường hợp của một bài toán tổng quát. Các khu phố là các phần tử, và mỗi địa điểm là một tập phần tử có một cái giá.

::: definition def:lpro-set-cover (Phủ tập hợp) {lean="none: Mathlib không có bài toán phủ tập hợp"}
Cho một tập hữu hạn $E$ có $n \ge 1$ phần tử, các tập con $S_1, \dots, S_m$ của $E$ có hợp là $E$, và các chi phí $c_1, \dots, c_m \ge 0$. **Bài toán phủ tập hợp** yêu cầu tìm một tập chỉ số $I$ sao cho các $S_i$ với $i \in I$ có hợp là $E$ và $c(I) = \sum_{i \in I} c_i$ nhỏ nhất.
:::

Nếu hợp của mọi tập không phải là $E$, thì không có nghiệm nào, và một lượt đi qua các tập cho thấy điều này. Bài toán quy hoạch và bài toán đối ngẫu của nó là
$$ \min \sum_{i=1}^{m} c_i x_i \quad \text{với điều kiện} \quad \sum_{i \, : \, e \in S_i} x_i \ge 1 \ \text{ với mỗi } e \in E, \qquad x \ge 0 ; $$ {#eq:lpro-set-program}
$$ \max \sum_{e \in E} y_e \quad \text{với điều kiện} \quad \sum_{e \in S_i} y_e \le c_i \ \text{ với } i = 1, \dots, m, \qquad y \ge 0 . $$ {#eq:lpro-set-dual}
Trong bài toán đối ngẫu, mỗi phần tử đề nghị trả số tiền $y_e$, và không tập nào được nhận nhiều hơn chi phí của nó. Gọi $L$ là giá trị chung của hai bài toán quy hoạch này.

Hai con số mô tả một thể hiện khó đến mức nào. Gọi $f$ là số tập nhiều nhất cùng chứa một phần tử, và $k$ là số phần tử nhiều nhất của một tập. Với thị trấn, $f = 3$ và $k = 3$. Với một phủ đỉnh, các phần tử là các cạnh, và các tập là các đỉnh, nên $f = 2$ với một đồ thị có cạnh. Phép làm tròn của Mục 10.1 dùng được trong trường hợp tổng quát: lấy mọi tập có $x_i \ge \frac1f$. Đây là một phủ có chi phí nhiều nhất $f \cdot L$, theo cùng một lập luận với các chi phí làm hệ số. Bạn viết chứng minh trong @exr:lpro-set-round.

Nếu các phần tử nằm trong nhiều tập, thì $f$ là một cận tồi. Có một cận thứ hai, phụ thuộc vào $k$.

## Thuật toán tham lam trả bao nhiêu

Thuật toán tham lam lặp đi lặp lại việc chọn một tập có chi phí nhỏ nhất cho mỗi phần tử *mới*, cho đến khi mọi phần tử được phủ. Mục 7.6 của D12 có quy tắc này cho các chi phí bằng nhau (@sec:grd-failures). Mục đó phát biểu rằng thuật toán tham lam dùng nhiều nhất $H_n$ lần số tập nhỏ nhất, trong đó $H_n = 1 + \frac12 + \dots + \frac1n$, và không đưa ra chứng minh. Đây là chứng minh, cho mọi chi phí, với kích thước của tập lớn nhất thay cho $n$, và so sánh với $L$ thay cho giá trị tối ưu.

Trước hết hãy làm một ví dụ. Có năm phần tử $1, \dots, 5$. Tập $\{i\}$ có chi phí $\frac{60}{i}$, nên năm tập một phần tử có các chi phí 60, 30, 20, 15 và 12. Tập $\{1, 2, 3, 4, 5\}$ có chi phí 61. Thuật toán tham lam chọn gì? Tập lớn tốn $\frac{61}{5} = 12.2$ cho mỗi phần tử, và tập $\{5\}$ tốn 12. Vậy nó lấy $\{5\}$. Bây giờ tập lớn có bốn phần tử mới, và nó tốn $15.25$ cho mỗi phần tử. Tập $\{4\}$ tốn 15, và lại thắng. Cứ như thế tiếp tục, và @fig:lpro-greedy cho thấy mọi bước. Cuối cùng thuật toán tham lam đã mua năm tập một phần tử với giá $60 + 30 + 20 + 15 + 12 = 137$. Chỉ cần tập lớn là đủ, và nó có chi phí 61.

::: figure fig:lpro-greedy {fig=c7-lpro-greedy width=0.95}
Năm phần tử, năm tập một phần tử và một tập lớn có chi phí 61. Ở mỗi bước, thuật toán tham lam so sánh chi phí của tập lớn cho mỗi phần tử mới với chi phí của tập một phần tử tốt nhất.
:::

Thương là $\frac{137}{61} \approx 2.246$. Cùng họ này với $k$ phần tử và các chi phí $\frac1i$ và $1 + \varepsilon$ cho $H_k / (1 + \varepsilon)$. Vậy kết quả có thể kém giá trị tối ưu một thừa số lôgarit. Nó không thể kém hơn thế.

Đây là phần chính của chương trình. Nó cũng ghi lại một *giá* cho mỗi phần tử: chi phí của tập đầu tiên phủ nó, chia cho số phần tử mới của tập này.

```go file=examples/C7/approx/setcover.go region=greedy
for left := s.N; left > 0; {
    best, pay := -1, new(big.Rat)
    for i, S := range s.Sets {
        fresh := 0
        for _, e := range S {
            if price[e] == nil {
                fresh++
            }
        }
        if fresh == 0 {
            continue
        }
        if p := big.NewRat(int64(s.Cost[i]), int64(fresh)); best < 0 || p.Cmp(pay) < 0 {
            best, pay = i, p
        }
    }
    chosen = append(chosen, best)
    for _, e := range s.Sets[best] {
        if price[e] == nil {
            price[e] = pay
            left--
        }
    }
}
```

Tổng của mọi giá là chi phí của nghiệm tham lam, vì mỗi tập chia chi phí của nó cho các phần tử mới của nó.

## Các giá gần như là một nghiệm đối ngẫu

Có thể dùng các giá làm số tiền đề nghị không? Trong ví dụ, các phần tử $1, \dots, 5$ trả 60, 30, 20, 15 và 12. Tập lớn nhận $137$ và chỉ có chi phí $61$, nên các giá quá cao đối với @eq:lpro-set-dual. Chia cho $\frac{137}{61}$ thì chúng chấp nhận được. Chứng minh sau đây cho thấy rằng chia cho $H_k$ luôn là đủ.

::: theorem thm:lpro-greedy-set-cover (Thuật toán tham lam cho phủ tập hợp) {lean="none: phát biểu nói về một thuật toán và một bài toán quy hoạch tuyến tính; được các phép thử Go kiểm tra"}
Cho các tập $S_1, \dots, S_m$ có hợp là $E$ và các chi phí $c_i \ge 0$. Gọi $k$ là số phần tử nhiều nhất của một tập, và $L$ là giá trị của @eq:lpro-set-program. Thuật toán tham lam trả về một phủ $I$ với
$$ c(I) \le H_k \cdot L . $$
Nó thực hiện nhiều nhất $\min \{m, n\}$ vòng, và một vòng cần $O(m + \sum_i \lvert S_i \rvert)$ phép toán trên các số.
:::

::: proof
*Thuật toán.* Chừng nào còn một phần tử chưa được phủ, thì còn một tập có phần tử mới, vì hợp của mọi tập là $E$. Vậy mỗi vòng phủ ít nhất một phần tử mới và lấy một tập mới. Thuật toán dừng với một phủ sau nhiều nhất $\min\{m, n\}$ vòng. Trong một vòng, nó đi qua mọi tập một lần và đếm các phần tử mới của chúng.

*Các giá.* Gọi $p_e$ là giá của $e$. Khi đó $\sum_e p_e = c(I)$. Ta khẳng định rằng với mỗi tập $S$ trong họ đã cho, có chi phí $c_S$ và có $j$ phần tử,
$$ \sum_{e \in S} p_e \le H_j \, c_S . $$ {#eq:lpro-price-bound}
Gọi $e_1, \dots, e_j$ là các phần tử của $S$ theo thứ tự mà thuật toán phủ chúng. Với các phần tử được phủ trong cùng một vòng, hãy chọn một thứ tự bất kỳ. Xét vòng mà $e_i$ được phủ. Khi vòng này bắt đầu, $e_i, \dots, e_j$ đều còn mới. Vậy $S$ có ít nhất $j - i + 1$ phần tử mới, và chi phí của nó cho mỗi phần tử mới nhiều nhất là $c_S / (j - i + 1)$. Thuật toán chọn một tập có số này nhỏ nhất, nên $p_{e_i} \le c_S / (j - i + 1)$. Điều này cũng đúng nếu thuật toán chọn chính $S$. Tổng theo $i$ là
$$ \sum_{i=1}^{j} \frac{c_S}{j - i + 1} = c_S \Bigl( \frac1j + \dots + \frac12 + 1 \Bigr) = H_j \, c_S . $$

*Nghiệm đối ngẫu.* Đặt $y_e = p_e / H_k$. Khi đó $y \ge 0$, và theo @eq:lpro-price-bound, mỗi tập $S$ nhận nhiều nhất $H_j c_S / H_k \le c_S$. Vậy $y$ là một nghiệm chấp nhận được của @eq:lpro-set-dual, và giá trị của nó nhiều nhất là $L$ (@prop:pldy-duality). Do đó $c(I) = \sum_e p_e = H_k \sum_e y_e \le H_k L$.
:::

Ta đã chạy một thuật toán không biết gì về bài toán đối ngẫu. Sau đó ta chia các giá của nó cho một số để chúng khớp với bài toán đối ngẫu, và số này là tỉ số. Cách chứng minh này được gọi là **phép khớp đối ngẫu** (dual fitting).

Theo @prop:harmonic-log, ta có $H_k \le 1 + \ln k$. Các tập có 1000 phần tử cho một tỉ số nhiều nhất $7.5$. Với các tập nhỏ, cận này tốt: các tập có ba phần tử cho $\frac{11}{6}$. Các thương bằng nhau khi chọn không gây hại gì, vì chứng minh không nói tập nào được lấy. Các tập có chi phí 0 được lấy trước, và các phần tử của chúng trả 0.

::: example ex:lpro-town-greedy (Con số cho một lần chạy)
Trong thị trấn của Mục 10.1, thuật toán tham lam lấy địa điểm 1 với ba khu phố mới, rồi địa điểm 5 với hai khu phố mới, rồi các địa điểm 2 và 6 với một khu phố mới mỗi nơi. Đó là bốn trạm, và như thế là tối ưu. Các giá là $\frac13$ cho a, b, c, rồi $\frac12$ cho e và f, và 1 cho d và g. Định lý nói rằng $4 \le \frac{11}{6} L$. Nhưng với lần chạy này, ta làm được tốt hơn. Các địa điểm 6 và 7 nhận tổng lớn nhất, $\frac12 + 1 = \frac32$. Vậy các giá chia cho $\frac32$ thì chấp nhận được, và tổng của chúng là $\frac83$. Điều này chứng minh rằng phương án nào cũng cần ít nhất ba trạm, và ta không hề giải một bài toán quy hoạch tuyến tính nào.
:::

Một lần chạy của thuật toán tham lam luôn cho một cận như vậy cho chính thể hiện của nó. Hãy tính thương lớn nhất $\frac{1}{c_S} \sum_{e \in S} p_e$ trên các tập có chi phí dương, và chia chi phí của nghiệm tham lam cho nó.

::: check chk:lpro-set-cover
1. Cho một đồ thị có trọng số ở các đỉnh. Các phần tử, các tập, $f$ và $k$ là gì? Với một đồ thị mà mỗi đỉnh có bậc 3, tỉ số nào trong hai tỉ số tốt hơn?
2. Trong ví dụ có năm phần tử, giả sử tập lớn có chi phí 59 thay vì 61. Bây giờ thuật toán tham lam làm gì?
3. Mọi tập có nhiều nhất hai phần tử. Định lý cho tỉ số nào? Bạn có biết một thuật toán chính xác cho trường hợp mọi chi phí bằng 1 không?
:::
