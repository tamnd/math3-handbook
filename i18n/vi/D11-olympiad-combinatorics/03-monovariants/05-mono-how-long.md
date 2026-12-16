---
title: "Mất bao lâu"
source: content/D11-olympiad-combinatorics/03-monovariants/05-mono-how-long.md
source_hash: "a078c4a2"
translator: agent
reviewed_by: ""
---

Một đơn biến chứng minh một quá trình dừng thường cho ta biết thêm: quá trình có thể đi bao nhiêu bước. Nếu $f$ nhận giá trị nguyên, nằm giữa $m$ và $M$, và giảm ít nhất 1 ở mỗi bước, thì không lần chạy nào có quá $M - m$ bước. Trò chơi ngũ giác dừng trong vòng $f/(2S)$ bước (@prop:mono-pentagon), và quá trình đổi dấu dừng trong vòng $(A - T_0)/2$ nước đi (@prop:mono-signs). Các cận này thường cách xa thực tế, nhưng một số đơn biến đếm chính xác số bước.

## Sắp xếp bằng các phép đổi chỗ

Đặt các số $1, \dots, n$ thành một hàng theo một thứ tự $p$ nào đó. Một nước đi chọn hai số cạnh nhau đang sai thứ tự, số lớn hơn ở bên trái, và đổi chỗ chúng. Quá trình dừng khi hàng đã được sắp xếp.

Nhắc lại từ Chương 2 các nghịch thế của $p$: các cặp vị trí $i < j$ với $p_i > p_j$, được đếm bởi $\operatorname{inv}(p)$. Một phép đổi chỗ hai số cạnh nhau đang sai thứ tự xóa đi nghịch thế mà hai số này tạo thành, và nó không thay đổi thứ tự của cặp nào khác. Vậy mọi nước đi làm giảm $\operatorname{inv}$ đúng 1. Hàng được sắp xếp khi $\operatorname{inv} = 0$, nên mọi lần chạy đi đúng $\operatorname{inv}(p)$ nước, bất kể ta chọn nước đi nào. Nhiều nhất là $\binom{n}{2}$, với hàng $n, n - 1, \dots, 1$, nơi mọi cặp đều là một nghịch thế.

Ở đây đơn biến giảm đúng 1 và quá trình dừng đúng tại 0, nên đơn biến chính là số bước. Nói chung ta không may mắn như vậy, và số bước cần một lập luận riêng.

## Những đồng xu của IMO 2019

::: example ex:mono-bath (IMO 2019, Bài 5)
Harry có $n$ đồng xu xếp thành một hàng từ trái sang phải, mỗi đồng xu ngửa H hoặc sấp T. Nếu đúng $k > 0$ đồng xu ngửa H, anh lật đồng xu thứ $k$ tính từ trái. Nếu mọi đồng xu đều sấp T, anh dừng. Ví dụ, với $n = 3$, trạng thái đầu THT cho THT, HHT, HTT, TTT, tức là ba bước. Gọi $L(C)$ là số bước từ trạng thái đầu $C$. Chứng minh rằng $L(C)$ hữu hạn với mọi $C$, và tìm trung bình của $L(C)$ trên tất cả $2^n$ trạng thái đầu.
:::

Đây là Bài 5 tại kỳ thi Olympic tổ chức ở Bath [@imo2019], nơi nó được gọi là Ngân hàng Bath. Số mặt ngửa không phải là đơn biến: một bước lật một đồng xu, và số mặt ngửa tăng hoặc giảm 1. @fig:mono-bath-graph vẽ cả tám trạng thái đầu với $n = 3$. Lần chạy dài nhất, từ THH, đi 6 bước.

::: figure fig:mono-bath-graph {fig=d11-mono-bath-graph}
Đồ thị trạng thái của các đồng xu với $n = 3$. Mỗi cấu hình có một mũi tên, tới cấu hình tiếp theo, và các mũi tên kết thúc tại TTT. Các cấu hình đứng thành cột theo số bước $L$ của chúng, từ 0 tới 6.
:::

Đồ thị trạng thái là một cây với mọi mũi tên hướng về TTT. Điều này chứng minh rằng quá trình dừng với $n = 3$. Với $n$ tổng quát, ta nhìn vào đồng xu cuối cùng.

## Đồng xu cuối cùng

Viết một trạng thái đầu gồm $n$ đồng xu dưới dạng $C'X$, trong đó $C'$ là $n - 1$ đồng xu đầu và $X$ là đồng xu cuối. Với một hàng $C'$, gọi $\overline{C'}$ là hàng đọc từ phải sang trái với mọi đồng xu bị lật. Ví dụ, nếu $C' = \mathrm{HHT}$, thì $\overline{C'} = \mathrm{HTT}$.

::: proposition prop:mono-bath (Những đồng xu của Ngân hàng Bath)
Với mọi hàng $C'$ gồm $n - 1$ đồng xu,
$$ L(C'\mathrm{T}) = L(C') , \qquad L(C'\mathrm{H}) = L(\overline{C'}) + n , $$
trong đó $L(C')$ và $L(\overline{C'})$ là số bước cho các hàng gồm $n - 1$ đồng xu. Vậy $L(C)$ hữu hạn với mọi trạng thái đầu $C$, và trung bình của $L(C)$ trên $2^n$ trạng thái đầu là $n(n + 1)/4$.
:::

::: proof
Trước hết cho đồng xu cuối sấp T. Chừng nào nó còn sấp, nhiều nhất $n - 1$ đồng xu ngửa H, nên Harry không bao giờ lật đồng xu thứ $n$. Khi đó $n - 1$ đồng xu đầu đi theo quá trình cho $n - 1$ đồng xu, và đồng xu cuối vẫn là T. Vậy $L(C'\mathrm{T}) = L(C')$.

Bây giờ cho đồng xu cuối ngửa H, và gọi $h$ là số mặt ngửa trong $C'$. Harry lật đồng xu thứ $h + 1$, tính từ trái. Trong $\overline{C'}$ có $(n - 1) - h$ mặt ngửa, nên quá trình của nó lật đồng xu thứ $(n - 1) - h$ tính từ trái. Đọc ngược lại, đây là đồng xu thứ $h + 1$ của $C'$. Vậy bước trên $C'\mathrm{H}$ và bước trên $\overline{C'}$ lật cùng một đồng xu, đọc theo hai chiều. Sau bước đó, đồng xu cuối vẫn ngửa H, và $n - 1$ đồng xu đầu lại là hàng $\overline{D}$, trong đó $D$ là hàng mà quá trình tạo ra từ $\overline{C'}$ trong một bước. Điều này tiếp diễn từng bước chừng nào $h + 1 \le n - 1$, tức là chừng nào $C'$ chưa toàn H, hay $\overline{C'}$ chưa toàn T.

Vậy sau $L(\overline{C'})$ bước, $\overline{C'}$ toàn T, và Harry có hàng $\mathrm{H}^n$ gồm $n$ mặt ngửa. Bước tiếp theo lật đồng xu $n$ và cho $\mathrm{H}^{n-1}\mathrm{T}$. Theo phần đầu, hàng này hành xử như $\mathrm{H}^{n-1}$, và từ $\mathrm{H}^m$ quá trình lần lượt lật các đồng xu $m, m - 1, \dots, 1$ và đi $m$ bước. Tổng cộng, $L(C'\mathrm{H}) = L(\overline{C'}) + 1 + (n - 1)$.

Tính hữu hạn suy ra bằng [[proof-by-induction|quy nạp]] theo $n$: với $n = 1$, $L(\mathrm{T}) = 0$ và $L(\mathrm{H}) = 1$, và hai công thức cho $L$ với $n$ đồng xu từ $L$ với $n - 1$ đồng xu.

Về trung bình, gọi $E_n$ là trung bình của $L$ trên $2^n$ hàng gồm $n$ đồng xu. Một nửa số hàng kết thúc bằng T và một nửa bằng H. Khi $C'$ chạy qua mọi hàng gồm $n - 1$ đồng xu, $\overline{C'}$ cũng vậy, vì phép đảo ngược và lật được hoàn tác bằng cách làm lại nó. Vậy các hàng kết thúc bằng T có trung bình $E_{n-1}$, và các hàng kết thúc bằng H có trung bình $E_{n-1} + n$. Khi đó
$$ E_n = \tfrac12 E_{n-1} + \tfrac12 (E_{n-1} + n) = E_{n-1} + \frac{n}{2} . $$
Với $E_0 = 0$, điều này cho $E_n = \frac12 (1 + 2 + \dots + n) = n(n + 1)/4$.
:::

Với $n = 3$ trung bình là 3, và các giá trị trong @fig:mono-bath-graph, $0, 1, 2, 3, 3, 4, 5, 6$, có tổng bằng 24. Với $n = 4$ trung bình là 5, và @fig:mono-bath-steps vẽ cả mười sáu giá trị. Các hàng kết thúc bằng H có giá trị của các hàng ba đồng xu, cộng thêm 4.

::: figure fig:mono-bath-steps {fig=d11-mono-bath-steps}
Số bước $L(C)$ cho mỗi trạng thái đầu trong 16 trạng thái đầu với $n = 4$ đồng xu, với các chữ cái của mỗi trạng thái đầu viết dưới cột của nó. Các cột sẫm hơn thuộc về các trạng thái đầu kết thúc bằng H. Các giá trị có tổng bằng 80, và đường nét đứt đánh dấu trung bình 5. Lần chạy dài nhất bắt đầu tại TTHH và đi 10 bước.
:::

Đơn biến nằm ở đâu? Gọi $r$ là số đồng xu sấp T ở đầu bên phải của hàng, sau mặt H cuối cùng. Chừng nào $r$ đồng xu này còn sấp, nhiều nhất $n - r$ đồng xu ngửa H, nên Harry không bao giờ lật chúng. Vậy $r$ không bao giờ giảm, và nó là một đơn biến. Nó không tăng ở mọi bước, và chứng minh ở trên là thứ chặn thời gian giữa hai lần tăng: phép quy nạp là một lập luận đơn biến với một khoảng chờ được đo ở mỗi tầng.

Chương trình examples/D11/process kiểm tra trung bình với mọi $n$ tới 12. Nó giữ số mặt ngửa $k$ trong lúc chạy, nên mỗi bước chỉ tốn một lần lật đồng xu.

```go file=examples/D11/process/process.go region=coins
c = append([]bool(nil), c...)
k := 0 // the number of heads
for _, h := range c {
    if h {
        k++
    }
}
steps := 0
for k > 0 {
    c[k-1] = !c[k-1] // turn over the k-th coin
    if c[k-1] {
        k++
    } else {
        k--
    }
    steps++
}
return steps
```

Cùng phép đệ quy đó cho lần chạy dài nhất. Giá trị lớn nhất của $L$ với $n$ đồng xu là $n(n + 1)/2$, và có một trạng thái đầu đạt tới nó, như @exr:mono-bath-max yêu cầu bạn chứng minh. Với $n = 4$ đó là TTHH, với 10 bước.

::: check chk:mono-how-long
1. Chạy quá trình đồng xu từ THH và từ HTHT, và đếm số bước. Kiểm tra đáp số thứ nhất bằng công thức $L(C'\mathrm{H}) = L(\overline{C'}) + n$.
2. Chứng minh rằng mọi hàng của quá trình sắp xếp với $n = 4$ và $\operatorname{inv}(p) = 6$ đều là hàng $4, 3, 2, 1$.
3. Dùng các công thức của @prop:mono-bath để tìm trung bình của $L$ với $n = 2$, và kiểm tra nó với bốn trạng thái đầu.
:::
