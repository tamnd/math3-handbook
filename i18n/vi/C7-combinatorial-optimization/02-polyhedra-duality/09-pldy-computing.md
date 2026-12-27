---
title: "Tính toán"
source: content/C7-combinatorial-optimization/02-polyhedra-duality/09-pldy-computing.md
source_hash: "bddab2fe"
translator: agent
reviewed_by: ""
---

Phương pháp ellipsoid là một công cụ cho các chứng minh. Trong thực tế, ta đưa từng bất đẳng thức một vào phương pháp đơn hình. Các chương trình tính bằng phân số chính xác.

## Một hàng mới

Hãy cực đại hóa $2x_1 + 3x_2$ trên đa diện lồi của @fig:pldy-integer-hull. Các biến bù của hai hàng là $s_1 = 3 + x_1 - 2x_2$ và $s_2 = 7 - 2x_1 - x_2$. Phương pháp đơn hình kết thúc với $s_1$ và $s_2$ là các ẩn không cơ sở:
$$ x_1 = \tfrac{11}{5} + \tfrac{1}{5} s_1 - \tfrac{2}{5} s_2, \qquad x_2 = \tfrac{13}{5} - \tfrac{2}{5} s_1 - \tfrac{1}{5} s_2, \qquad 2x_1 + 3x_2 = \tfrac{61}{5} - \tfrac{4}{5} s_1 - \tfrac{7}{5} s_2 . $$
Các hệ số của phương trình cuối nhiều nhất bằng 0, nên $s_1 = s_2 = 0$ là tối ưu, với giá trị $61/5$ tại $(11/5, 13/5)$. Điểm này vi phạm $x_1 + x_2 \le 4$, một mặt tối đa của bao nguyên. Cho hàng mới biến bù $s_3$ và thay các phương trình của $x_1$ và $x_2$ vào:
$$ s_3 = 4 - x_1 - x_2 = -\tfrac{4}{5} + \tfrac{1}{5} s_1 + \tfrac{3}{5} s_2 . $$
Giá trị $-4/5$ là số âm, nên điểm này không còn chấp nhận được nữa. Nhưng các hệ số của hàm mục tiêu không thay đổi, và chúng vẫn nhiều nhất bằng 0. Nghiệm này là *chấp nhận được đối ngẫu*. Đây là tình huống của phương pháp đơn hình đối ngẫu trong @sec:lpsx-duality. Phương pháp cho ẩn $s_3$ có giá trị âm ra khỏi cơ sở. Ẩn vào cơ sở là $s_1$ hoặc $s_2$. So sánh $\frac{4}{5} : \frac{1}{5} = 4$ với $\frac{7}{5} : \frac{3}{5} = \frac{7}{3}$. Thương nhỏ hơn giữ cho mọi hệ số nhiều nhất bằng 0, nên $s_2$ vào cơ sở. Một phép đổi cơ sở cho giá trị tối ưu mới $31/3$ tại $(5/3, 7/3)$. Ta không phải bắt đầu lại.

## Vòng lặp

::: algorithm alg:pldy-cutting-loop (Vòng lặp với các bất đẳng thức bị vi phạm) {lean="none: được các phép thử Go kiểm tra"}
Đầu vào: một hàng $c$, một họ hữu hạn $\mathcal{A}$ các bất đẳng thức cùng một thủ tục tách, và một hệ $Bx \le d$ gồm các hàng đúng với mọi điểm mà ta cần, sao cho $\max \{cx : Bx \le d\}$ hữu hạn.
1. Giải bài toán $\max \{cx : Bx \le d\}$ bằng phương pháp đơn hình. Gọi $x$ là nghiệm tối ưu.
2. Hỏi thủ tục để có một bất đẳng thức của $\mathcal{A}$ mà $x$ vi phạm. Nếu không có, trả về $x$.
3. Thêm bất đẳng thức bị vi phạm vào hệ.
4. Giải bài toán mới bằng phương pháp đơn hình đối ngẫu, bắt đầu từ cơ sở cũ. Nếu bài toán không có nghiệm chấp nhận được, dừng lại và trả lời rằng không điểm nào thỏa mãn các hàng ban đầu và $\mathcal{A}$. Ta thấy điều này khi một hàng nói rằng một tổng của các số hạng không âm là số âm. Nếu không, gọi $x$ là nghiệm tối ưu mới, và quay lại bước 2.
:::

::: proposition prop:pldy-loop-correct (Vòng lặp là đúng) {lean="none: được các phép thử Go kiểm tra"}
Gọi $P$ là tập các điểm thỏa mãn hệ $Bx \le d$ ban đầu và mọi bất đẳng thức của $\mathcal{A}$. @alg:pldy-cutting-loop dừng sau nhiều nhất $|\mathcal{A}|$ lần thêm. Nó trả về một điểm với $cx = \max \{cx : x \in P\}$, hoặc nó trả lời đúng rằng $P$ rỗng.
:::

::: proof
Nghiệm $x$ của một vòng thỏa mãn mọi hàng của bài toán trong vòng đó. Vậy bất đẳng thức bị vi phạm không nằm trong số các hàng này, và mỗi vòng thêm một phần tử mới của $\mathcal{A}$. Do đó có nhiều nhất $|\mathcal{A}|$ lần thêm. Phương pháp đơn hình và phương pháp đơn hình đối ngẫu với quy tắc Bland đều dừng (@thm:lpsx-bland; phương pháp đối ngẫu là phương pháp gốc trên bài toán đối ngẫu).

Mỗi bài toán của vòng lặp có tập chấp nhận được chứa $P$. Vậy nếu một bài toán không có nghiệm chấp nhận được, thì $P$ rỗng. Nếu không, giá trị lớn nhất của nó nhiều nhất bằng giá trị đầu tiên, nên vẫn hữu hạn. Nếu $x$ cuối cùng không vi phạm gì, thì $x \in P$. Giá trị của nó là giá trị lớn nhất trên một tập chứa $P$, nên cũng là giá trị lớn nhất trên $P$.
:::

Mỗi vòng gọi thủ tục một lần và giải một bài toán quy hoạch tuyến tính. Mệnh đề chỉ chặn số vòng bằng $|\mathcal{A}|$, và số này có thể lớn theo hàm mũ. Phương pháp ellipsoid có một cận đa thức. Trong thực tế, vòng lặp cần ít vòng hơn cận rất nhiều. Giá trị của mỗi vòng là một cận trên của giá trị lớn nhất thật sự, nên ta có thể dừng sớm với một cận đúng.

```go file=examples/C7/polyhedra/cutting.go region=cutting-loop
t, err := Solve(c, start)
var rounds []Round
for err == nil {
    x := t.X()
    rounds = append(rounds, Round{X: x, Value: Dot(c, x), Rows: t.M, Pivots: t.Pivots})
    cut, found := violated(x)
    if !found {
        return rounds, t, nil // x satisfies the whole family
    }
    rounds[len(rounds)-1].Cut = &cut
    t.Add(cut)
    err = t.Dual() // the old tableau still has C ≤ 0
}
return rounds, t, err
```

Trong @fig:pldy-cutting, họ $\mathcal{A}$ gồm bốn mặt tối đa của bao nguyên là các cạnh nghiêng, cạnh trên và cạnh phải, và vòng lặp dùng hai trong số đó.

::: figure fig:pldy-cutting {fig=c7-pldy-cutting width=0.95}
Vòng lặp cho $2x_1 + 3x_2$ trên đa diện lồi của @fig:pldy-integer-hull. Đường nét đứt có hệ số góc của hàm mục tiêu và đi qua góc tối ưu. Đường chấm thuộc về hàng bị vi phạm. Bên trái: giá trị là $61/5$, và $x_1 + x_2 \le 4$ bị vi phạm. Ở giữa: giá trị là $31/3$, và $x_2 \le 2$ bị vi phạm. Bên phải: giá trị là 10 tại điểm nguyên $(2, 2)$. Hai mặt tối đa còn lại của bao nguyên không bao giờ cần đến.
:::

## Một họ có một triệu phần tử

Bây giờ lấy họ của Mục 2.8 với $n = 20$ tọa độ, và các hệ số nguyên ngẫu nhiên từ 1 đến 50 trong $c$. Hệ ban đầu là $0 \le x_j \le n$. Thủ tục sắp xếp các tọa độ, như trong Mục 2.8.

| $n$ | số bất đẳng thức | số vòng | số hàng lúc cuối | số phép đổi cơ sở | số phép đổi cơ sở nếu mỗi vòng bắt đầu lại |
| --- | --- | --- | --- | --- | --- |
| 4 | 15 | 4 | 7 | 8 | 25 |
| 8 | 255 | 10 | 17 | 21 | 117 |
| 12 | 4095 | 22 | 33 | 51 | 376 |
| 16 | 65535 | 35 | 50 | 77 | 1331 |
| 20 | 1048575 | 55 | 74 | 173 | 2183 |

Với $n = 20$, vòng lặp thêm 54 trong số 1048575 bất đẳng thức. Cột cuối cho thấy phương pháp đơn hình đối ngẫu tiết kiệm được bao nhiêu. Có thể kiểm tra câu trả lời bằng tay. Nó ghép hệ số lớn nhất với 20, hệ số lớn thứ hai với 19, và cứ thế tiếp tục. Chương 9 chứng minh rằng quy tắc tham lam này là tối ưu với các họ như thế, bằng một nghiệm đối ngẫu giống như trong @ex:pldy-nested.

## Các số chính xác

Các ẩn của một nghiệm cơ sở là thương của các định thức, theo quy tắc Cramer (@cor:cramer). Vậy với dữ liệu là các số nguyên nhỏ, các phân số vẫn có kích thước vừa phải. Phân số chính xác thì chậm và an toàn. Một chương trình với số dấu phẩy động thì nhanh, nhưng nó phải quyết định xem $x_1 + x_2 \le 1$ có bị vi phạm không tại một điểm có tổng $1 + 10^{-12}$.

Các phép thử của gói chương trình giải 400 bài toán ngẫu nhiên nhỏ, và lần nào cũng so sánh giá trị gốc với giá trị đối ngẫu. Chúng cũng kiểm tra các số trong các bảng của chương này.

::: check chk:pldy-computing
1. Hãy hoàn thành ví dụ: viết $x_1$, $x_2$ và hàm mục tiêu sau phép đổi cơ sở đầu tiên theo $s_1$ và $s_3$.
2. Vì sao bài toán đầu tiên của vòng lặp phải có giá trị lớn nhất hữu hạn? Nếu không thì chương trình có thể trả về gì?
3. Trong ví dụ ở mặt phẳng, hai hệ số nhân đối ngẫu nào chứng minh giá trị 10 lúc cuối?
:::
