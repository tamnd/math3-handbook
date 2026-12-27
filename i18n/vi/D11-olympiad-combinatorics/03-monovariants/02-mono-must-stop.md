---
title: "Những quá trình phải dừng"
source: content/D11-olympiad-combinatorics/03-monovariants/02-mono-must-stop.md
source_hash: "b6797d0b"
translator: agent
reviewed_by: ""
---

Phần lớn các quá trình trong các bài toán Olympic có vô hạn trạng thái. Ngũ giác của @fig:mono-opening có thể chứa năm số nguyên bất kỳ có tổng dương. Khi đó một đơn biến ngặt tự nó không đủ, vì một đại lượng có thể giảm mãi mãi: các số $1, \frac12, \frac14, \frac18, \dots$ giảm ở mọi bước và không bao giờ dừng. Điều ta cần là một đơn biến có các giá trị không thể giảm mãi mãi.

## Số tự nhiên không thể giảm mãi mãi

::: theorem thm:mono-stops (Một đơn biến tự nhiên làm quá trình dừng)
Cho $f$ là một hàm từ các trạng thái của một quá trình vào các số tự nhiên $\{0, 1, 2, \dots\}$, và cho mọi nước đi làm giảm $f$: $f(t) < f(s)$ với mọi nước đi từ $s$ tới $t$. Khi đó mọi dãy nước đi từ một trạng thái $s$ đều hữu hạn, và nó có nhiều nhất $f(s)$ nước đi.
:::

::: proof
Giả sử một dãy nước đi $s = s_0, s_1, s_2, \dots$ nào đó không bao giờ dừng. Tập $\{f(s_0), f(s_1), f(s_2), \dots\}$ là một tập khác rỗng các số tự nhiên, nên theo [[well-ordering-principle|nguyên lý sắp thứ tự tốt]] nó có một [[least-element|phần tử nhỏ nhất]], chẳng hạn $f(s_m)$. Nhưng một nước đi đưa $s_m$ tới $s_{m+1}$, nên $f(s_{m+1}) < f(s_m)$, và $f(s_m)$ không phải là nhỏ nhất. Mâu thuẫn này chỉ ra rằng mọi dãy nước đi đều dừng.

Về cận, một số tự nhiên giảm thì giảm ít nhất 1. Sau $m$ nước đi, $f(s_m) \le f(s) - m$, và $f(s_m) \ge 0$, nên $m \le f(s)$.
:::

::: lean thm:mono-stops
:::

Định lý này là lý do một vòng lặp trong một chương trình kết thúc, như trong D1 Chương 16. Một số tự nhiên nào đó, chẳng hạn độ dài của phần danh sách còn phải đọc, giảm ở mỗi lượt của vòng lặp. @fig:mono-stop vẽ một đơn biến như một cầu thang. Nó phải đi xuống ở mỗi bước, và sàn 0 chặn nó lại.

::: figure fig:mono-stop {fig=d11-mono-stop}
Các giá trị của $f$ dọc theo một lần chạy của quá trình ngũ giác từ $3, 1, -5, 2, 0$. Mỗi bước làm giảm $f$ ít nhất 2, từ 92 lúc đầu xuống 2 sau 21 bước, và $f$ không bao giờ có thể xuống dưới sàn 0.
:::

Chứng minh của @thm:mono-stops chỉ dùng hai sự kiện: các nước đi làm giảm $f$, và các giá trị của $f$ không có dãy giảm vô hạn nào. Vậy định lý đúng trong nhiều trường hợp hơn.

- Nếu $f$ nhận giá trị nguyên và $f \ge c$ với một số nguyên cố định $c$, áp dụng định lý cho $f - c$.
- Nếu $f$ nhận giá trị thực, $f \ge c$, và mọi nước đi làm giảm $f$ ít nhất một lượng cố định $\delta > 0$, thì $(f - c)/\delta$ giảm ít nhất 1 ở mỗi nước đi. Có thể thực hiện nhiều nhất $(f(s) - c)/\delta$ nước đi.
- Nếu $f$ nhận giá trị trong một tập có một thứ tự toàn phần mà trong đó không có dãy giảm vô hạn nào, nửa đầu của chứng minh dùng được mà không cần thay đổi. Mục 4 dùng điều này với các danh sách số.

Trường hợp thứ hai đòi hỏi một bước cố định $\delta$. Một đơn biến thực giảm những lượng ngày càng nhỏ, như $1, \frac12, \frac14, \dots$, không chứng minh được gì.

## Ngũ giác của IMO 1986

::: example ex:mono-pentagon (IMO 1986, Bài 3)
Mỗi đỉnh của một ngũ giác đều được gán một số nguyên, và tổng của năm số nguyên là dương. Nếu ba đỉnh liên tiếp mang các số $x$, $y$, $z$ theo thứ tự này và $y < 0$, một bước thay chúng bằng $x + y$, $-y$ và $z + y$. Các bước được thực hiện chừng nào còn ít nhất một trong năm số là âm. Quá trình có nhất thiết phải dừng sau hữu hạn bước không?
:::

Bài toán đến từ kỳ thi Olympic tổ chức tại Warsaw [@imo1986]. Câu trả lời là có. Đánh số các đỉnh $0, 1, 2, 3, 4$ quanh ngũ giác và đọc các số theo môđun 5, sao cho đỉnh 4 kề với đỉnh 0. Viết $x_i$ cho số tại đỉnh $i$ và $S$ cho tổng của cả năm số.

Một nhận xét đầu tiên: một bước cộng $y$ hai lần và đổi $y$ thành $-y$, nên tổng thay đổi một lượng $2y - 2y = 0$. Tổng $S$ là một bất biến, và nó luôn dương. Tổng các số âm không phải là một đơn biến, tổng các giá trị tuyệt đối cũng không. Từ $-1, 0, 0, 2, 0$, một bước tại đỉnh 0 cho $1, -1, 0, 2, -1$, và tổng các giá trị tuyệt đối tăng từ 3 lên 5.

Đơn biến dùng được so sánh hai đỉnh kề của mỗi đỉnh. Cho
$$ f = \sum_{i=0}^{4} (x_{i+1} - x_{i-1})^2 . $$
Nó là một tổng bình phương của các số nguyên, nên nó là một số tự nhiên.

::: proposition prop:mono-pentagon (Ngũ giác phải dừng)
Một bước tại một đỉnh có số $y < 0$ thay đổi $f$ đúng một lượng $2yS$. Vì $S \ge 1$ và $y \le -1$, mọi bước làm giảm $f$ ít nhất 2, và quá trình dừng sau nhiều nhất $f/2$ bước, trong đó $f$ là giá trị của nó lúc đầu.
:::

::: proof
Gọi các số quanh ngũ giác là $v, x, y, z, w$, sao cho bước tác động tại $y$, và $w$ kề với $v$. Các đỉnh và các cặp đỉnh kề là

| đỉnh | hai đỉnh kề của nó | số hạng của $f$ trước | số hạng của $f$ sau |
| --- | --- | --- | --- |
| $v$ | $w$, $x$ | $(x - w)^2$ | $(x + y - w)^2$ |
| $x$ | $v$, $y$ | $(y - v)^2$ | $(-y - v)^2$ |
| $y$ | $x$, $z$ | $(z - x)^2$ | $(z + y - x - y)^2$ |
| $z$ | $y$, $w$ | $(w - y)^2$ | $(w + y)^2$ |
| $w$ | $z$, $v$ | $(v - z)^2$ | $(v - z - y)^2$ |

Số hạng tại $y$ không thay đổi. Bốn số hạng còn lại thay đổi một lượng
$$ 2y(x - w) + y^2 , \quad 4yv , \quad 4yw , \quad -2y(v - z) + y^2 , $$
và các lượng này cộng lại bằng $2y^2 + 2y(x + v + w + z) = 2y(v + x + y + z + w) = 2yS$. Vì $y \le -1$ và $S \ge 1$, lượng thay đổi $2yS$ không quá $-2$. Theo @thm:mono-stops áp dụng cho $f/2$, quá trình dừng sau nhiều nhất $f/2$ bước.
:::

::: lean prop:mono-pentagon
:::

Chứng minh không quan tâm ta chọn số âm nào ở mỗi bước. Mọi lựa chọn đều làm giảm $f$, nên mọi lần chạy đều dừng. Thật ra cận là $f/(2S)$, vì mỗi bước làm giảm $f$ một lượng $2 \lvert y \rvert S \ge 2S$. Trong @fig:mono-opening, $S = 3$ và $f$ giảm từ 42 một lượng $2 \cdot 3 \cdot 3 = 18$ ở bước đầu tiên và 6 ở mỗi bước trong ba bước còn lại.

Làm sao người ta có thể tìm ra $f$? Đây là một con đường. Một bước thay đổi ba số, và $y$ chỉ đổi dấu, nên $y^2$ không đổi trước và sau. Bình phương của các số đơn lẻ không dùng được, nên ta thử bình phương của các hiệu. Hiệu $z - x$ của hai đỉnh kề với $y$ giữ nguyên giá trị, và các hiệu khác dịch chuyển $\pm y$. Khi đó một tổng các bình phương của chúng thay đổi bởi các số hạng có dạng $2y(\dots) + y^2$, và nếu may mắn, các số hạng trong ngoặc cộng lại bằng tổng $S$, mà ta biết là dương. Ở đây chúng đúng là như vậy. Việc tìm một đơn biến thường là kiểu tìm kiếm này: viết ra lượng thay đổi của một dự đoán tự nhiên, và điều chỉnh dự đoán cho tới khi dấu của lượng thay đổi trở nên rõ ràng.

## Quá trình dưới dạng một chương trình

::: algorithm alg:mono-pentagon (Quá trình ngũ giác)
1. nếu không số nào âm, dừng
2. nếu không, cho $i$ là đỉnh đầu tiên với $x_i < 0$, và cho $y = x_i$
3. cộng $y$ vào $x_{i-1}$ và vào $x_{i+1}$, và thay $x_i$ bằng $-y$
4. quay lại bước 1
:::

Chương trình examples/D11/process chạy quá trình này. Một giới hạn trên số bước ngăn một chương trình sai chạy mãi mãi; theo @prop:mono-pentagon, giới hạn $f/2$ luôn là đủ.

```go file=examples/D11/process/process.go region=pentagon
states := [][5]int{x}
for step := 0; step < limit; step++ {
    i := 0
    for i < 5 && x[i] >= 0 {
        i++
    }
    if i == 5 {
        return states, true // no negative number: the process stops
    }
    y := x[i]
    x[(i+4)%5] += y
    x[i] = -y
    x[(i+1)%5] += y
    states = append(states, x)
}
return states, false
```

Các bài kiểm thử chạy mọi điểm xuất phát có các phần tử nằm giữa $-4$ và $4$ và có tổng dương. Với mỗi điểm xuất phát, chúng kiểm tra rằng quá trình dừng, rằng $f$ giảm ít nhất $2S$ ở mọi bước, và rằng số bước không quá $f/(2S)$. Lần chạy của @fig:mono-stop từ $3, 1, -5, 2, 0$ có $S = 1$, và nó thực hiện 21 bước trong khi $f$ giảm từ 92 xuống 2.

::: check chk:mono-must-stop
1. Chạy quá trình ngũ giác từ $1, 1, 1, 1, -3$, luôn tại số âm đầu tiên. Nó thực hiện bao nhiêu bước? Tính $f$ lúc đầu và lúc cuối.
2. Tìm một quá trình có các trạng thái là số thực, với một đơn biến ngặt, mà không bao giờ dừng.
3. Một đống $n$ viên đá được chia thành các đống. Một nước đi lấy một đống có ít nhất 2 viên đá và chia nó thành hai đống nhỏ hơn. Chứng minh rằng quá trình dừng, và tìm số nước đi.
:::
