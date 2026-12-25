---
title: Mưa mùa đông ở Los Angeles
source: content/P4-stochastic-processes/02-countable-chains/01-cmc-opening.md
source_hash: "ed2f7006"
translator: agent
reviewed_by: ""
---

Los Angeles nhận phần lớn lượng mưa của mình vào mùa đông. Bản ghi của cuốn sách này chứa lượng mưa hằng ngày tại trạm Los Angeles Downtown/USC trong 30 mùa đông, từ tháng 12 năm 1991 đến tháng 2 năm 2021. Tổng cộng có 2708 ngày [@noaaghcnd2026; @menne2012]. Một ngày là ngày mưa khi máy đo ghi được mưa, ít nhất 0.3 mm, và là ngày khô trong trường hợp còn lại. Trong 2708 ngày, có 536 ngày mưa, một tỉ lệ $0.1979$, và @fig:cmc-opening cho thấy các ngày đó. Hai câu hỏi dẫn dắt mục này. Về lâu dài, tỉ lệ ngày mưa là bao nhiêu? Một đợt khô kéo dài bao lâu?

::: figure fig:cmc-opening {fig=p4-cmc-opening width=1.0 panels=2}
(a) 30 mùa đông từ 1991/92 (trên cùng) đến 2020/21 (dưới cùng), mỗi mùa đông một hàng gồm 90 hoặc 91 ngày, bắt đầu từ ngày 1 tháng 12 ở bên trái. Một ô sẫm màu là một ngày mưa. (b) Xích hai trạng thái được khớp với các ngày này, với xác suất $a = 269/2148$ của một bước từ khô sang mưa và $b = 265/530$ của một bước từ mưa sang khô.
:::

Các ngày mưa đến thành từng cụm (@fig:cmc-opening). Một mô hình trong đó mỗi ngày là ngày mưa với xác suất $0.1979$, độc lập với các ngày khác, bỏ lỡ các cụm này. Gabriel và Neumann đề xuất một xích Markov hai trạng thái cho lượng mưa ở Tel Aviv [@gabrielneumann1962]: trạng thái của hôm nay chỉ phụ thuộc vào quá khứ qua trạng thái của hôm qua. Ta khớp mô hình của họ với bản ghi của Los Angeles. Có $2708 - 30 = 2678$ cặp ngày liên tiếp trong cùng một mùa đông, và hàm Go `data.Transitions` đếm chúng.

| | sang một ngày khô | sang một ngày mưa | tổng |
| --- | --- | --- | --- |
| từ một ngày khô | 1879 | 269 | 2148 |
| từ một ngày mưa | 265 | 265 | 530 |

Ước lượng của xác suất một bước từ khô sang mưa là tỉ lệ các ngày khô được theo sau bởi một ngày mưa. Vậy $a = 269/2148 \approx 0.1252$ và $b = 265/530 = 0.5$, với ma trận chuyển
$$ P = \begin{pmatrix} 1 - a & a \\ b & 1 - b \end{pmatrix} , \qquad \text{các trạng thái } 0 = \text{khô}, \ 1 = \text{mưa} . $$ {#eq:cmc-rain-chain}
Xích này tối giản và không tuần hoàn trên một tập hữu hạn. Theo @thm:stationary-exists-unique nó có một phân phối dừng duy nhất, $\pi = (b, a) / (a + b)$, và theo @thm:markov-ergodic tỉ lệ ngày mưa tiến đến
$$ \pi(1) = \frac{a}{a + b} = \frac{269}{1343} \approx 0.2003 . $$ {#eq:cmc-rain-wet}
Bản ghi có tỉ lệ $0.1979$. Sự khớp này không phải là một phép kiểm định mô hình, vì $a$ và $b$ được tính từ chính các ngày đó. Câu hỏi thứ hai có câu trả lời trực tiếp. Sau một ngày khô, mỗi ngày tiếp theo vẫn khô với xác suất $1 - a$, độc lập với các bước trước đó. Vậy một đợt khô có độ dài phân phối hình học với kỳ vọng $1/a = 2148/269 \approx 7.985$ ngày, và một đợt mưa có kỳ vọng $1/b = 2$ ngày.

::: example ex:cmc-rain-spells (Các đợt trong bản ghi)
Hãy cắt mỗi mùa đông thành các chuỗi ngày khô liên tiếp và các chuỗi ngày mưa liên tiếp. Một chuỗi ở đầu hoặc ở cuối một mùa đông bị mép của mùa đông cắt ngang, nên ta chỉ giữ các chuỗi có một ngày loại kia ở cả hai bên. Trong 30 mùa đông có 263 đợt mưa như vậy, với độ dài trung bình $1.97$ ngày, so với $2$ của xích. Có 241 đợt khô như vậy, với độ dài trung bình $7.17$ ngày và đợt dài nhất là 44 ngày, so với $7.985$ của xích. Một đợt dài dễ chạm mép của mùa đông hơn, nên các đợt được giữ lại thiên về các đợt ngắn. Một mô phỏng của xích trong $10^6$ ngày, với hạt giống $1$, cho tỉ lệ ngày mưa $0.1998$ và độ dài trung bình của đợt khô $7.996$, gần với hai dự đoán.
:::

Các câu trả lời này đến từ lý thuyết của P1 trên một tập hữu hạn. Phần còn lại của chương cần một tập trạng thái đếm được. Xích đầu tiên trên một tập vô hạn là bước ngẫu nhiên phản xạ trên $\mathbb{N} = \{0, 1, 2, \ldots\}$, với
$$ P(k, k + 1) = p , \qquad P(k, k - 1) = 1 - p \ (k \ge 1) , \qquad P(0, 0) = 1 - p , $$ {#eq:cmc-reflected-walk}
với một $p$ trong $(0, 1)$. Nó là độ dài của một hàng đợi tăng một hoặc giảm một ở mỗi bước. Xích này tối giản, và nó không tuần hoàn vì $P(0, 0) > 0$. Đoạn mã tiếp theo mô phỏng một xích bất kỳ trên các số nguyên từ một quy tắc rút trạng thái kế tiếp.

::: algorithm alg:cmc-simulate (Mô phỏng một xích trên một tập đếm được)
```go file=examples/P4/chains/chains.go region=simulate
// Simulate runs the chain with the step rule step from x0 for n steps. The result holds X_0, ..., X_n.
func Simulate(rng *rand.Rand, step Step, x0, n int) []int {
    x := make([]int, n+1)
    x[0] = x0
    for k := 0; k < n; k++ {
        x[k+1] = step(rng, x[k])
    }
    return x
}
```
:::

::: lean alg:cmc-simulate
:::

@fig:cmc-reflected-walk cho thấy các quỹ đạo với ba giá trị của $p$. Với $p = 0.6$, độ trôi hướng lên, và quỹ đạo rời $0$ mãi mãi. Với $p = 0.4$, độ trôi hướng xuống, và quỹ đạo ở gần $0$. Với $p = \frac12$, quỹ đạo quay lại $0$, nhưng các lần thăm ngày càng thưa. Trên một tập hữu hạn, mỗi xích tối giản thăm mỗi trạng thái trong một tỉ lệ thời gian dương. Trên $\mathbb{N}$ có ba trường hợp, và chương này chứng minh rằng chỉ có ba trường hợp đó. Với $p = 0.4$ phân phối dừng là $\pi(k) = \frac13 (\frac23)^k$, và một quỹ đạo mô phỏng gồm $10^6$ bước có trung bình theo thời gian $1.980$, gần với kỳ vọng $2$ của phân phối này.

::: figure fig:cmc-reflected-walk {fig=p4-cmc-reflected-walk width=1.0}
Các quỹ đạo của bước ngẫu nhiên phản xạ trên $\mathbb{N}$ trong $1000$ bước từ $0$, với các xác suất bước lên $p = 0.6$, $0.5$ và $0.4$, từ hạt giống numpy $7$. Quỹ đạo với $p = 0.6$ trôi lên với tốc độ $2p - 1 = 0.2$. Quỹ đạo với $p = 0.4$ ở gần $0$.
:::

::: check chk:cmc-opening
1. Từ bảng, hãy tìm tỉ lệ các ngày mưa được theo sau bởi một ngày mưa, và so sánh nó với tỉ lệ $0.1979$ của các ngày mưa trong tất cả các ngày.
2. Hãy tìm $\mathbb{P}(\text{một đợt khô kéo dài hơn } 14 \text{ ngày})$ cho xích @eq:cmc-rain-chain.
3. Với bước ngẫu nhiên phản xạ với $p = 0.4$, hãy kiểm tra rằng $\pi(k) = \frac13 (\frac23)^k$ thỏa mãn $\pi P = \pi$ tại $k = 0$ và tại $k = 1$.
:::
