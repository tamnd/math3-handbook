---
title: "Khi bất biến nói lên tất cả"
source: content/D11-olympiad-combinatorics/02-invariants/06-ivt-complete.md
source_hash: "b39c1e99"
translator: agent
reviewed_by: ""
---

Một bất biến chứng minh rằng một số trạng thái không thể đạt tới. Nó không chứng minh rằng các trạng thái còn lại có thể đạt tới. Hai trạng thái có cùng giá trị của bất biến vẫn có thể nằm trong các thành phần khác nhau của đồ thị trạng thái, và khi đó còn một bất biến tinh hơn đang chờ được tìm ra. Ta gọi một bất biến là đầy đủ khi nó nói lên tất cả: hai trạng thái có cùng giá trị luôn nằm trong cùng một thành phần. Để chứng minh một bất biến là đầy đủ, ta phải đưa ra các nước đi.

Trong mục này các nước đi luôn có thể được hoàn tác. Khi đó đồ thị trạng thái tách thành các thành phần, và “nằm trong cùng một thành phần” là một [[equivalence-relation|quan hệ tương đương]]. Một bất biến là hằng trên mỗi thành phần, nên mỗi giá trị của nó là một hợp của các thành phần nguyên vẹn. Bất biến là đầy đủ khi mỗi giá trị đúng là một thành phần.

## Lại những ngọn đèn

Quay lại hàng $n \ge 3$ ngọn đèn của Mục 2, với mọi đèn tắt lúc đầu. Theo @prop:ivt-lamps, không thể đạt tới một trạng thái với $c_0 + c_1$ hoặc $c_1 + c_2$ lẻ. Điều ngược lại cũng đúng.

::: proposition prop:ivt-lamps-complete (Bất biến của hàng đèn là đầy đủ)
Trong một hàng $n \ge 3$ ngọn đèn, lúc đầu đều tắt, với các nước đi của @prop:ivt-lamps, một trạng thái có thể đạt tới khi và chỉ khi $c_0 + c_1$ và $c_1 + c_2$ đều chẵn. Có $2^{n-2}$ trạng thái như vậy.
:::

::: proof
Một nước đi làm hai lần không thay đổi gì, nên mọi nước đi đều có thể được hoàn tác. Chỉ cần lấy một trạng thái $s$ với cả hai tổng đều chẵn và đi từ $s$ tới trạng thái với mọi đèn tắt.

Quét từ trái sang phải. Lần lượt với $k = 1, 2, \dots, n - 2$, nếu đèn $k$ sáng, thực hiện nước đi bật tắt các đèn $k$, $k + 1$, $k + 2$. Điều này tắt đèn $k$ và không bao giờ chạm lại vào các đèn bên trái nó. Sau lần quét, các đèn từ 1 tới $n - 2$ đều tắt, và chỉ các đèn $n - 1$ và $n$ có thể sáng.

Hai tổng vẫn chẵn. Các đèn $n - 1$ và $n$ có số hiệu liên tiếp, nên chúng nằm trong các lớp khác nhau theo môđun 3. Nếu một trong hai đèn sáng, một số đếm bằng 1 và hai số đếm kia bằng 0. Nếu cả hai đều sáng, hai số đếm bằng 1 và số đếm thứ ba bằng 0. Trong mỗi trường hợp, một trong hai tổng là số lẻ. Vậy cả hai đèn đều tắt, và lần quét đã đạt tới trạng thái với mọi đèn tắt.

Về số đếm, lần quét còn cho thấy nhiều hơn. Trạng thái đạt tới từ trạng thái mọi đèn tắt chỉ phụ thuộc vào việc nước đi nào trong $n - 2$ nước đi được thực hiện một số lẻ lần, vì thứ tự các nước đi không quan trọng. Các lựa chọn khác nhau cho các trạng thái khác nhau, vì lần quét từ một trạng thái khôi phục lại lựa chọn: đèn $k$ sáng ở bước $k$ khi và chỉ khi nước đi $k$ đã được chọn. Vậy có $2^{n-2}$ trạng thái đạt tới được.
:::

Bất biến nhận 4 giá trị, nên nó cắt $2^n$ trạng thái thành 4 lớp, mỗi lớp $2^{n-2}$ trạng thái, và mỗi lớp là một thành phần.

## Trò chơi tám ô

Trò chơi tám ô là trò chơi mười lăm ô trên một bàn ba nhân ba, với các quân từ 1 tới 8 và một chỗ trống. Chứng minh của @thm:ivt-fifteen dùng được trên bàn này mà không cần thay đổi. Đọc bàn thành một danh sách 9 phần tử với chỗ trống là 9, và cho $d$ là khoảng cách từ chỗ trống tới góc dưới bên phải. Khi đó tính chẵn lẻ của $\operatorname{inv} + d$ là một bất biến. Nó chia $9! = 362880$ cách sắp xếp thành hai nửa, mỗi nửa 181440.

Bất biến có đầy đủ không? Đồ thị trạng thái đủ nhỏ để tìm kiếm bằng máy tính. Một phép [[breadth-first-search|tìm kiếm theo chiều rộng]] từ vị trí đã giải xong tìm ra mọi vị trí mà nó có thể đạt tới, và số nước đi ít nhất tới mỗi vị trí.

::: algorithm alg:ivt-bfs-states (Tìm kiếm theo chiều rộng trên một đồ thị trạng thái)
1. ghi lại trạng thái đầu với khoảng cách 0, và đưa nó vào một hàng đợi
2. trong khi hàng đợi chưa rỗng, lấy trạng thái $p$ ở đầu hàng đợi
3. với mỗi trạng thái $q$ cách $p$ một nước đi mà chưa được ghi lại, ghi lại $q$ với khoảng cách của $p$ cộng 1, và đưa $q$ vào cuối hàng đợi
4. trả về các trạng thái đã ghi lại cùng khoảng cách của chúng
:::

Chương trình examples/D11/puzzle làm điều này cho trò chơi tám ô, với một vị trí được lưu thành một mảng 9 số nguyên nhỏ và 0 cho chỗ trống.

```go file=examples/D11/puzzle/puzzle.go region=bfs
dist := map[Position]int{start: 0}
queue := []Position{start}
for len(queue) > 0 {
    p := queue[0]
    queue = queue[1:]
    for _, q := range Moves(p) {
        if _, seen := dist[q]; !seen {
            dist[q] = dist[p] + 1 // q is new: one move further than p
            queue = append(queue, q)
        }
    }
}
return dist
```

Phép tìm kiếm ghi lại 181440 vị trí, và các bài kiểm thử của nó kiểm tra rằng phép thử chẵn lẻ khớp với phép tìm kiếm trên cả $9!$ cách sắp xếp. Vậy các vị trí giải được đúng là các vị trí với $\operatorname{inv} + d$ chẵn, và bất biến là đầy đủ. Nửa kia cũng là một thành phần: đổi tên hai quân 1 và 2 biến các nước đi của nửa này thành các nước đi của nửa kia. @fig:ivt-eight-puzzle cho thấy hai nửa và các khoảng cách bên trong nửa giải được.

::: figure fig:ivt-eight-puzzle {fig=d11-ivt-eight-puzzle}
Trò chơi tám ô. Bên trái: $9!$ cách sắp xếp tách thành hai lớp, mỗi lớp 181440, và chỉ một lớp đạt tới bàn đã giải xong. Bên phải: số vị trí giải được ở mỗi khoảng cách từ bàn đã giải xong. Khoảng cách lớn nhất là 31 nước đi, và có hai vị trí cần chừng đó nước đi.
:::

Một phép tìm kiếm trên máy tính chứng minh tính đầy đủ cho một bàn. Với bàn bốn nhân bốn, đồ thị trạng thái có $16!/2$, khoảng $10^{13}$, vị trí trong mỗi lớp, và một chứng minh cần những nước đi dùng được trong trường hợp tổng quát. Johnson và Story đã đưa ra những nước đi như vậy năm 1879, và @exr:ivt-fifteen-solvable đòi hỏi tìm chúng.

## Những viên đá trên một lưới

Ví dụ cuối cùng là Bài 4 của Olympic Toán học Hoa Kỳ năm 2015 [@usamo2015]. Nó hỏi số thành phần của một đồ thị trạng thái, nên nó cần cả một bất biến và chứng minh rằng bất biến đó là đầy đủ.

::: example ex:ivt-stones (USAMO 2015, Bài 4)
Steve xếp $m \ge 1$ viên đá, tất cả giống nhau, lên các ô của một lưới $n \times n$, và một ô có thể chứa bao nhiêu viên đá cũng được. Một nước đi đá chọn bốn ô ở các góc của một hình chữ nhật, tại các vị trí $(i, k)$, $(i, l)$, $(j, k)$, $(j, l)$ với $i < j$ và $k < l$. Nó lấy một viên đá từ mỗi góc trong hai góc đối diện và đặt một viên đá lên mỗi góc trong hai góc còn lại. Hai cách xếp là tương đương nếu một dãy nước đi đá dẫn từ cách này tới cách kia. Có bao nhiêu cách xếp đôi một không tương đương với nhau?
:::

Một nước đi đá lấy một viên đá từ hàng $i$ và đặt một viên vào hàng $i$, và điều tương tự đúng với hàng $j$ và với các cột $k$ và $l$. Vậy số viên đá trong mỗi hàng và trong mỗi cột là một bất biến. Viết $r_1, \dots, r_n$ cho các tổng hàng và $s_1, \dots, s_n$ cho các tổng cột.

Các tổng hàng là $n$ số, mỗi số ít nhất là 0, có tổng $m$. Theo phương pháp sao và vạch, @thm:stars-and-bars, có $\binom{m + n - 1}{n - 1}$ danh sách như vậy, và điều tương tự đúng với các tổng cột. Mọi cặp danh sách đều xảy ra. Viết hàng của mỗi viên đá thành một danh sách: hàng 1 lặp lại $r_1$ lần, rồi hàng 2 lặp lại $r_2$ lần, và cứ thế. Viết các cột theo cùng cách. Đặt viên đá thứ $t$ lên ô cho bởi phần tử thứ $t$ của mỗi danh sách. Vậy bất biến nhận $\binom{m + n - 1}{n - 1}^2$ giá trị.

Còn phải chỉ ra rằng bất biến là đầy đủ. Cho $P$ và $Q$ là các cách xếp có cùng các tổng hàng và tổng cột. Viết $P(i, k)$ cho số viên đá trên ô $(i, k)$, và cho $D = P - Q$, theo từng ô. Mọi hàng và mọi cột của $D$ đều có tổng bằng 0.

Nếu $D$ không phải toàn 0, có một ô $(i, k)$ với $D(i, k) > 0$. Hàng $i$ của $D$ có tổng 0, nên nó có một ô $(i, l)$ với $D(i, l) < 0$. Cột $l$ có tổng 0, nên nó có một ô $(j, l)$ với $D(j, l) > 0$. Khi đó $j \ne i$ và $l \ne k$, và bốn ô $(i, k)$, $(i, l)$, $(j, k)$, $(j, l)$ là các góc của một hình chữ nhật. Vì $P \ge D$ trên mỗi ô, $P$ có một viên đá trên $(i, k)$ và trên $(j, l)$. Chuyển một viên đá từ mỗi ô đó sang $(i, l)$ và $(j, k)$.

Nước đi này giảm $D(i, k)$ và $D(j, l)$ đi 1, và cả hai đều dương. Nó tăng $D(i, l)$ thêm 1, và giá trị này âm. Vậy tổng của $\lvert D \rvert$ trên mọi ô giảm 3 trên các ô này và tăng nhiều nhất 1 trên $(j, k)$: nó giảm ít nhất 2. Lặp lại. Tổng không thể giảm mãi mãi, nên sau hữu hạn nước đi $D$ toàn 0 và $P$ đã trở thành $Q$.

Vậy đáp số là $\binom{m + n - 1}{n - 1}^2$. Chứng minh tính đầy đủ đã dùng một đại lượng giảm ở mỗi bước, tổng của $\lvert D \rvert$. Một đại lượng như vậy là một đơn biến, và Chương 3 nói về chúng.

::: check chk:ivt-complete
1. Trong một hàng 6 ngọn đèn, lúc đầu đều tắt, bạn có thể đạt tới trạng thái với các đèn 2 và 3 sáng không? Trạng thái với các đèn 1, 2, 4 và 5 sáng thì sao? Đưa ra các nước đi khi có thể.
2. Lấy $m = n = 2$ trong bài toán viên đá. Liệt kê 9 lớp theo các tổng hàng và tổng cột của chúng.
3. Một trò chơi tám ô hiện bàn đã giải xong với hai quân 7 và 8 đổi chỗ. Nó có thể giải được không?
:::
