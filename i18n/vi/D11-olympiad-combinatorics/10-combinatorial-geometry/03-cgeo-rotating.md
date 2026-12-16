---
title: Đường thẳng quay
source: content/D11-olympiad-combinatorics/10-combinatorial-geometry/03-cgeo-rotating.md
source_hash: "79cc5755"
translator: agent
reviewed_by: ""
---

Một đường thẳng có hướng đã chọn có một phía trái và một phía phải. Trong mục này, $S$ là một tập gồm $n \ge 2$ điểm ở vị trí tổng quát, và ta theo dõi các đường thẳng đi qua một hoặc hai điểm của $S$ trong khi chúng quay. Số điểm ở bên trái một đường thẳng như vậy chỉ thay đổi khi đường thẳng đi qua một điểm. Điều này khiến nó là một ứng viên tốt cho một bất biến.

## Đường thẳng với một số đếm cho trước

Một hướng là đặc biệt khi nó song song với một đường thẳng đi qua hai điểm của $S$. Có nhiều nhất $\binom{n}{2}$ hướng đặc biệt, và ta tránh chúng khi chọn một hướng.

::: lemma lem:cgeo-parallel (Một đường thẳng cho mỗi số đếm)
Cho $u$ là một hướng không đặc biệt, và cho $0 \le k \le n - 1$. Có đúng một điểm $p$ của $S$ có tính chất sau: đường thẳng qua $p$ với hướng $u$ có đúng $k$ điểm của $S$ ở bên trái.
:::

::: proof
$n$ đường thẳng có hướng $u$ đi qua các điểm của $S$ song song với nhau, và chúng khác nhau, vì $u$ không đặc biệt. Liệt kê chúng từ trái sang phải, khi nhìn dọc theo $u$. Đường thẳng ở vị trí thứ $j$ có đúng $j - 1$ điểm đứng trước ở bên trái. Vậy số đếm $k$ thuộc về đường thẳng ở vị trí thứ $k + 1$ và không thuộc về đường nào khác.
:::

Bây giờ cố định một điểm $q$ của $S$ và quay một đường thẳng quanh $q$. Các điểm khác lần lượt vượt qua đường thẳng từng điểm một, vì không có hai điểm nào trong số đó nằm trên một đường thẳng cùng với $q$. Mỗi lần vượt qua chuyển một điểm từ phía này sang phía kia, nên số đếm bên trái thay đổi đúng một đơn vị. @fig:cgeo-halving cho thấy cả hai sự kiện.

::: figure fig:cgeo-halving {fig=d11-cgeo-halving}
Trái: bảy điểm, và qua mỗi điểm là đường thẳng có một hướng cố định. Mỗi điểm mang số điểm ở bên trái đường thẳng của nó. Các số là $0, 1, \dots, 6$, và chỉ một đường thẳng có số $3$. Phải: một đường thẳng quay theo chiều kim đồng hồ quanh $Q$. Ở ba vị trí được vẽ, nó có 1, 2 và 3 điểm ở bên trái; số đếm thay đổi một đơn vị tại mỗi điểm mà đường thẳng đi qua.
:::

::: lemma lem:cgeo-turn (Số đếm ở giữa)
Cho $k = \lfloor (n - 1)/2 \rfloor$, và cho $q$ là một điểm của $S$. Có một hướng $u$ không đặc biệt sao cho đường thẳng qua $q$ với hướng $u$ có đúng $k$ điểm của $S$ ở bên trái.
:::

::: proof
Bắt đầu với một hướng $u_0$ không đặc biệt, và cho $j$ là số điểm ở bên trái đường thẳng qua $q$ với hướng $u_0$. Quay hướng một góc $180°$. Khi đó đường thẳng qua $q$ là cùng đường thẳng đó với hướng ngược lại, nên phía trái của nó chứa $n - 1 - j$ điểm trước đây ở bên phải. Trên đường đi, số đếm thay đổi từng đơn vị một, nên nó nhận mọi giá trị giữa $j$ và $n - 1 - j$. Một trong hai số này nhiều nhất là $\frac{n-1}{2}$ và số kia ít nhất là $\frac{n-1}{2}$, nên $k$ nằm giữa chúng. Số đếm $k$ được giữ trên cả một khoảng các hướng, và ta lấy một hướng không đặc biệt trong khoảng đó.
:::

## Cối xay gió

::: example ex:cgeo-imo2011 (IMO 2011, Bài 2)
Cho $S$ là một tập hữu hạn gồm ít nhất hai điểm trên mặt phẳng. Giả sử không có ba điểm nào của $S$ thẳng hàng. Một cối xay gió là một quá trình bắt đầu với một đường thẳng $\ell$ đi qua đúng một điểm $P \in S$. Đường thẳng quay theo chiều kim đồng hồ quanh tâm quay $P$ cho đến lần đầu tiên đường thẳng gặp một điểm khác thuộc $S$. Điểm này, $Q$, trở thành tâm quay mới, và đường thẳng lúc này quay theo chiều kim đồng hồ quanh $Q$, cho đến khi nó gặp tiếp một điểm của $S$. Quá trình này tiếp diễn mãi mãi. Chứng minh rằng ta có thể chọn một điểm $P$ trong $S$ và một đường thẳng $\ell$ đi qua $P$ sao cho cối xay gió tạo thành dùng mỗi điểm của $S$ làm tâm quay vô hạn lần.

Đây là Bài 2 của kỳ thi Olympic tổ chức tại Amsterdam [@imo2011]. Lời giải của nó không cần công thức nào, chỉ cần đếm cẩn thận.
:::

Cho đường thẳng của cối xay gió một hướng lúc bắt đầu, và cho hướng quay cùng với đường thẳng. Trong khi đường thẳng quay quanh một tâm quay, không có điểm nào vượt qua nó, vì một điểm chạm tới đường thẳng sẽ dừng phép quay. Câu hỏi là điều gì xảy ra khi đổi tâm quay.

::: lemma lem:cgeo-swap (Số đếm được giữ khi đổi tâm quay)
Ngay trước và ngay sau một lần đổi tâm quay, đường thẳng của một cối xay gió có cùng số điểm ở bên trái.
:::

::: proof
Cho đường thẳng quay quanh $P$ và gặp $Q$. Chọn tọa độ với $P = (0, 0)$, đường thẳng nằm dọc theo trục $x$ và hướng của nó là $(1, 0)$. Trước hết giả sử $Q = (t, 0)$ với $t > 0$. Ngay trước khi đổi, đường thẳng đi qua $P$ với hướng $(1, \varepsilon)$ với một $\varepsilon > 0$ nhỏ, vì nó quay theo chiều kim đồng hồ về phía trục $x$. Tại $x = t$, đường thẳng này có độ cao $\varepsilon t > 0$, nên $Q$ nằm phía dưới nó, ở bên phải của nó. Ngay sau khi đổi, đường thẳng đi qua $Q$ với hướng $(1, -\varepsilon)$. Tại $x = 0$ nó có độ cao $\varepsilon t > 0$, nên $P$ nằm phía dưới nó, cũng ở bên phải của nó.

Nếu $Q = (t, 0)$ với $t < 0$, cùng phép tính đó cho độ cao $\varepsilon t < 0$ ở cả hai chỗ, và cả $Q$ trước khi đổi lẫn $P$ sau khi đổi đều nằm ở bên trái. Trong cả hai trường hợp, $P$ kết thúc ở phía mà $Q$ đã ở. Các điểm khác không chuyển giữa hai phía, vì không điểm nào trong số đó nằm trên đường thẳng $PQ$. Vậy số đếm bên trái trước và sau là như nhau.
:::

::: proposition prop:cgeo-windmill (Cối xay gió)
Cho $k = \lfloor (n - 1)/2 \rfloor$. Bắt đầu một cối xay gió với một đường thẳng đi qua đúng một điểm của $S$, có hướng không đặc biệt và có đúng $k$ điểm của $S$ ở bên trái. Khi đó mọi điểm của $S$ đều là tâm quay vô hạn lần.
:::

::: proof
Một điểm bắt đầu như vậy tồn tại theo @lem:cgeo-parallel. Theo @lem:cgeo-swap, mỗi khi đường thẳng đi qua đúng một điểm, nó có đúng $k$ điểm ở bên trái.

Đường thẳng luôn quay theo chiều kim đồng hồ. Tại mỗi lần đổi tâm quay, hướng của nó là đặc biệt, và hai lần đổi liên tiếp xảy ra tại hai hướng đặc biệt khác nhau, vì không có ba điểm nào nằm trên một đường thẳng. Vậy giữa hai lần đổi, đường thẳng quay ít nhất một góc bằng góc nhỏ nhất giữa hai hướng đặc biệt. Do đó tổng góc quay tăng không giới hạn, và hướng đi qua mọi góc một lần trong mỗi vòng quay trọn.

Lấy một điểm $q$ của $S$. Theo @lem:cgeo-turn có một hướng $u_q$ không đặc biệt sao cho đường thẳng qua $q$ với hướng $u_q$ có đúng $k$ điểm ở bên trái. Xét một thời điểm mà hướng của cối xay gió là $u_q$. Vì $u_q$ không đặc biệt, đường thẳng chỉ đi qua tâm quay của nó. Nó có hướng $u_q$ và $k$ điểm ở bên trái, nên theo tính duy nhất trong @lem:cgeo-parallel, nó là đường thẳng qua $q$. Do đó $q$ là tâm quay tại thời điểm này. Điều này xảy ra một lần trong mỗi vòng quay trọn, nên $q$ là tâm quay vô hạn lần.
:::

Chứng minh không bao giờ theo dõi cối xay gió từng bước một. Nó dùng hai bất biến, số đếm bên trái và sự kiện rằng hướng luôn tiếp tục quay, cùng một khẳng định tồn tại cho mỗi điểm. Một điểm bắt đầu với số đếm khác có thể thất bại: một đường thẳng không có điểm nào ở bên trái chạy vòng quanh bao lồi, và các tâm quay của nó chỉ là các đỉnh (@exr:cgeo-windmill-hull).

Chương trình examples/D11/hull chạy cối xay gió. Ở mỗi bước, nó tìm điểm mà đường thẳng gặp đầu tiên. Với mỗi điểm khác $a$, nó đo góc mà đường thẳng phải quay theo chiều kim đồng hồ quanh tâm quay để tới $a$, theo modulo $180°$, và lấy góc nhỏ nhất.

```go file=examples/D11/hull/hull.go region=step
next, best := -1, math.Inf(1)
for i, a := range pts {
    if i == p {
        continue
    }
    phi := math.Atan2(float64(a.Y-pts[p].Y), float64(a.X-pts[p].X))
    d := math.Mod(theta-phi, math.Pi)
    if d < 0 {
        d += math.Pi
    }
    if d < 1e-12 {
        d += math.Pi
    }
    if d < best {
        next, best = i, d
    }
}
```

Các kiểm thử chạy cối xay gió trên các tập ngẫu nhiên có tới 15 điểm. Từ một điểm bắt đầu với $k$ điểm ở bên trái, mọi điểm đều là tâm quay trong vòng một vòng quay trọn, và số đếm bên trái không bao giờ thay đổi.

## Một đường thẳng qua một điểm đỏ và một điểm xanh

::: proposition prop:cgeo-red-blue (Một đường thẳng chia đôi cả hai màu)
Cho $S$ gồm $n$ điểm đỏ và $n$ điểm xanh ở vị trí tổng quát, $n \ge 1$. Có một đường thẳng đi qua một điểm đỏ và một điểm xanh của $S$ mà ở mỗi phía của nó số điểm đỏ bằng số điểm xanh.
:::

::: proof
Cho $p$ là điểm thấp nhất của $S$, và là điểm ở bên trái nhất trong các điểm thấp nhất nếu có hai điểm như vậy. Giả sử $p$ màu đỏ; trường hợp kia tương tự khi đổi vai trò hai màu. Mọi điểm khác nằm phía trên đường thẳng nằm ngang qua $p$ hoặc nằm trên nó về bên phải. Liệt kê chúng theo góc của tia từ $p$, từ $0°$ đến $180°$. Các góc khác nhau, vì không có hai điểm khác nào nằm trên một đường thẳng cùng với $p$.

Đi dọc theo danh sách. Bắt đầu ở độ cao 0, đi lên một bậc tại một điểm đỏ và đi xuống một bậc tại một điểm xanh. Danh sách có $n - 1$ điểm đỏ và $n$ điểm xanh, nên bước đi kết thúc ở độ cao $-1$. Cho $q$ là điểm đầu tiên mà bước đi đạt tới $-1$. Bước tới $q$ đi xuống, nên $q$ màu xanh, và bước đi ở độ cao 0 ngay trước $q$. Vậy các điểm đứng trước $q$ trong danh sách có số điểm đỏ bằng số điểm xanh. @fig:cgeo-red-blue cho thấy bước đi.

Các điểm đứng trước $q$ nằm ở một phía của đường thẳng $pq$, và các điểm đứng sau $q$ nằm ở phía kia. Nhóm thứ nhất cân bằng. Toàn bộ tập trừ $p$ và $q$ cũng cân bằng, nên nhóm thứ hai cũng cân bằng.
:::

::: figure fig:cgeo-red-blue {fig=d11-cgeo-red-blue}
Điểm đỏ là các chấm đặc và điểm xanh là các chấm rỗng. Trái: điểm thấp nhất $p$, và bảy điểm còn lại được đánh số theo góc của tia từ $p$. Đường thẳng từ $p$ qua điểm xanh 5 có hai điểm mỗi màu ở bên phải và một điểm mỗi màu ở bên trái. Phải: bước đi lên tại các điểm đỏ và xuống tại các điểm xanh. Nó đạt tới $-1$ lần đầu tại điểm 5.
:::

Mệnh đề cho một chứng minh thứ hai về cặp ghép của Putnam 1979, Bài A4, mà Chương 4 đã chứng minh bằng tổng độ dài ngắn nhất (@ex:xtr-putnam).

::: corollary cor:cgeo-matching (Cặp ghép không cắt nhau)
Cho $S$ gồm $n$ điểm đỏ và $n$ điểm xanh ở vị trí tổng quát. Các điểm có thể được nối thành $n$ cặp đỏ và xanh bằng các đoạn thẳng, không có hai đoạn nào gặp nhau.
:::

::: proof
Ta dùng quy nạp theo $n$. Với $n = 0$ không có gì phải làm. Với $n \ge 1$, lấy đường thẳng $pq$ của @prop:cgeo-red-blue và nối $p$ với $q$. Mỗi phía của đường thẳng chứa một tập cân bằng có ít điểm hơn, mà theo giả thiết quy nạp có một cặp ghép không cắt nhau. Các đoạn thẳng của một phía nằm trong một nửa mặt phẳng mở, nên chúng không gặp các đoạn thẳng của phía kia cũng như đoạn thẳng $pq$.
:::

::: check chk:cgeo-rotating
1. Một tập có 6 điểm ở vị trí tổng quát. $k$ trong @prop:cgeo-windmill bằng bao nhiêu, và có bao nhiêu điểm nằm ở bên phải đường thẳng?
2. Trong chứng minh của @lem:cgeo-swap, hãy làm phép tính với $Q = (t, 0)$ khi $t < 0$.
3. Trong chứng minh của @prop:cgeo-red-blue, vì sao bước đi lại đạt tới $-1$?
4. Vì sao hướng của cối xay gió phải không đặc biệt tại thời điểm được dùng trong chứng minh của @prop:cgeo-windmill?
:::
