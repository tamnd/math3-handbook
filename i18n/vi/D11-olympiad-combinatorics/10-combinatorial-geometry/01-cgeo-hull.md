---
title: Bao lồi
source: content/D11-olympiad-combinatorics/10-combinatorial-geometry/01-cgeo-hull.md
source_hash: "b06962df"
translator: agent
reviewed_by: ""
---

Một tập điểm trên mặt phẳng là lồi khi nó chứa đoạn thẳng nối hai điểm bất kỳ của nó. Một hình tròn, một tam giác và một nửa mặt phẳng là lồi. Một đa giác là lồi khi phần bên trong của nó, cùng với các cạnh, là một tập lồi. Trong chương này, một tập điểm hữu hạn ở vị trí tổng quát khi không có ba điểm nào của nó nằm trên một đường thẳng. Chương 5 đòi hỏi thêm rằng không có hai điểm nào có cùng tọa độ $x$; ở đây ta không cần điều này.

## Đỉnh của một tập hữu hạn

Cho $S$ là một tập điểm hữu hạn. Một điểm $p$ của $S$ là một đỉnh của $S$ khi có một đường thẳng qua $p$ mà mọi điểm khác của $S$ nằm hẳn về một phía của nó. Điểm của $S$ có tọa độ $x$ nhỏ nhất, và có tọa độ $y$ nhỏ nhất trong số những điểm đó, luôn là một đỉnh. Để thấy điều này, hãy quay đường thẳng đứng qua nó một chút, sao cho các điểm phía trên nó trên đường thẳng đứng chuyển sang phía bên phải.

Các đỉnh của $S$, nối với nhau theo thứ tự vòng quanh tập, tạo thành một đa giác lồi chứa $S$. Đa giác này là bao lồi của $S$, và các đỉnh của nó là các đỉnh của $S$. @fig:cgeo-hull cho thấy một tập và bao lồi của nó. Một sợi dây chun căng quanh các cây đinh đóng tại các điểm của $S$ có hình dạng của bao lồi. Ta dùng các sự kiện này như những sự kiện làm việc; chuỗi đơn điệu dưới đây xây dựng bao lồi và vì thế chứng tỏ nó tồn tại.

::: figure fig:cgeo-hull {fig=d11-cgeo-hull}
Trái: mười hai điểm và bao lồi của chúng. Các đỉnh là các chấm đặc; mỗi chấm rỗng nằm trong một tam giác có ba đỉnh. Phải: chuỗi dưới của chuỗi đơn điệu, được xây dựng từ trái sang phải. Điểm mới $r$ tạo một chỗ rẽ phải với cạnh cuối cùng, nên điểm $q$ rời khỏi chuỗi (các cạnh nét đứt), và chuỗi đi tiếp đến $r$.
:::

Một điểm nằm trong một tam giác tạo bởi các điểm khác của $S$ không phải là một đỉnh. Với các điểm ở vị trí tổng quát, chiều ngược lại cũng đúng, và điều này cho một phép kiểm tra chỉ dùng các tam giác.

::: proposition prop:cgeo-corner (Đỉnh và tam giác)
Cho $S$ là một tập điểm hữu hạn ở vị trí tổng quát, và cho $p$ là một điểm của $S$. Khi đó $p$ là một đỉnh của $S$ khi và chỉ khi $p$ không nằm trong tam giác nào có các đỉnh là ba điểm khác của $S$.
:::

::: proof
Trước hết giả sử $p$ nằm trong tam giác $abc$, trong đó $a$, $b$ và $c$ là các điểm khác của $S$. Cho $\ell$ là một đường thẳng qua $p$. Nếu $a$, $b$ và $c$ nằm hẳn về một phía của $\ell$, thì nửa mặt phẳng mở đó sẽ chứa toàn bộ tam giác, vì nó lồi. Nhưng $p$ nằm trên $\ell$. Vậy không có đường thẳng nào qua $p$ mà mọi điểm khác nằm về một phía, và $p$ không phải là một đỉnh.

Bây giờ giả sử $p$ không phải là một đỉnh, và lấy một điểm khác $a$ của $S$. Không có điểm thứ ba nào của $S$ nằm trên đường thẳng $pa$. Giả sử mọi điểm khác $p$ và $a$ nằm hẳn về một phía của đường thẳng này. Khi đó ta có thể quay đường thẳng một chút quanh $p$, sao cho $a$ chuyển sang cùng phía đó và không có điểm nào khác vượt qua nó. Khi đó $p$ sẽ là một đỉnh. Vậy có các điểm của $S$ ở cả hai phía của đường thẳng $pa$.

Đo góc của mỗi tia xuất phát từ $p$ ngược chiều kim đồng hồ tính từ tia hướng về $a$. Các điểm ở bên trái đường thẳng từ $p$ đến $a$ có góc giữa $0°$ và $180°$, và các điểm ở bên phải có góc giữa $180°$ và $360°$. Cho $b$ là điểm ở bên trái có góc lớn nhất $\beta$, và cho $c$ là điểm ở bên phải có góc nhỏ nhất $\gamma$. Mọi điểm đều nằm ở các góc trong $[0°, \beta]$ hoặc trong $[\gamma, 360°)$.

Nếu $\gamma - \beta \ge 180°$, mọi tia từ $p$ nằm trong một góc bằng $360° - (\gamma - \beta) \le 180°$, đi vòng từ $\gamma$ đến $\beta$. Dấu bằng sẽ đặt $b$, $p$ và $c$ trên một đường thẳng, điều mà vị trí tổng quát không cho phép. Vậy mọi tia nằm trong một góc nhỏ hơn $180°$, và một đường thẳng qua $p$ nằm ngoài góc này có mọi điểm khác ở về một phía. Khi đó $p$ là một đỉnh, điều này sai. Do đó $\gamma - \beta < 180°$.

Ba góc giữa các tia hướng về $a$, $b$ và $c$ là $\beta$, $\gamma - \beta$ và $360° - \gamma$, và mỗi góc đều nhỏ hơn $180°$. Ba tia từ $p$ mà cả ba góc giữa chúng đều nhỏ hơn $180°$ thì không nằm trong một nửa mặt phẳng giới hạn bởi một đường thẳng qua $p$, nên $p$ nằm bên trong tam giác $abc$.
:::

Một tập hữu hạn ở vị trí lồi khi mọi điểm của nó đều là một đỉnh. Một đỉnh của $S$ cũng là một đỉnh của mỗi tập con của $S$ chứa nó, vì cùng một đường thẳng vẫn dùng được. Vì vậy @prop:cgeo-corner cho một phép kiểm tra với bốn điểm.

::: corollary cor:cgeo-four (Bốn điểm quyết định)
Một tập hữu hạn ở vị trí tổng quát ở vị trí lồi khi và chỉ khi mỗi bốn điểm của nó đều ở vị trí lồi.
:::

::: proof
Nếu tập ở vị trí lồi, thì mọi tập con của nó cũng vậy. Nếu một điểm $p$ không phải là một đỉnh, @prop:cgeo-corner cho ba điểm khác $a$, $b$, $c$ với $p$ nằm trong tam giác $abc$. Khi đó bốn điểm $a$, $b$, $c$, $p$ không ở vị trí lồi.
:::

Vậy một đa giác lồi có $n$ đỉnh ẩn trong một tập đúng khi có $n$ điểm của tập mà không điểm nào nằm trong một tam giác tạo bởi ba điểm còn lại. Chương 5 đã chứng minh rằng năm điểm ở vị trí tổng quát luôn chứa một tứ giác lồi (@prop:php-klein), và rằng $\binom{2n-4}{n-2} + 1$ điểm chứa một đa giác lồi $n$ cạnh (@cor:php-convex-polygon). Ví dụ tiếp theo dùng một lựa chọn cực hạn theo phong cách của Chương 4.

::: example ex:cgeo-empty-triangle (Một tam giác rỗng)
Mỗi tập gồm $n \ge 3$ điểm ở vị trí tổng quát có ba điểm mà tam giác của chúng không chứa điểm nào khác của tập.

Có hữu hạn tam giác, và mỗi tam giác có diện tích dương, vì không có ba điểm nào thẳng hàng. Lấy một tam giác $abc$ có diện tích nhỏ nhất. Nếu một điểm $d$ của tập nằm bên trong nó, thì tam giác $abd$ sẽ nằm bên trong $abc$ và có diện tích nhỏ hơn. Vậy $abc$ là rỗng.
:::

## Chuỗi đơn điệu

Để tính bao lồi, ta cần một phép kiểm tra hướng rẽ. Với các điểm $o$, $a$, $b$, đặt

$$\operatorname{cross}(o, a, b) = (a_x - o_x)(b_y - o_y) - (a_y - o_y)(b_x - o_x).$$ {#eq:cgeo-cross}

Đây là hai lần diện tích có dấu của tam giác $oab$. Nó dương khi đường đi $o \to a \to b$ rẽ trái, tức là ngược chiều kim đồng hồ, âm khi đường đi rẽ phải, và bằng không khi ba điểm nằm trên một đường thẳng. Phép kiểm tra chỉ dùng tích và hiệu, nên nó chính xác với tọa độ nguyên.

Chuỗi đơn điệu của A. M. Andrew sắp xếp các điểm từ trái sang phải và xây dựng phần dưới của bao lồi rồi đến phần trên [@andrew1979].

::: algorithm alg:cgeo-hull (Chuỗi đơn điệu)
1. sắp xếp các điểm theo $x$, và theo $y$ khi các tọa độ $x$ bằng nhau
2. chuỗi dưới: lấy các điểm theo thứ tự này. Trước khi thêm một điểm $r$, bỏ điểm cuối cùng của chuỗi chừng nào chuỗi còn có hai điểm $q'$, $q$ ở cuối và $\operatorname{cross}(q', q, r) \le 0$. Sau đó thêm $r$
3. chuỗi trên: lấy các điểm theo thứ tự ngược lại và tiếp tục cùng chuỗi đó với cùng quy tắc, nhưng không bao giờ bỏ một điểm của chuỗi dưới
4. điểm cuối cùng của chuỗi lại là điểm đầu tiên; bỏ nó đi. Chuỗi liệt kê các đỉnh theo ngược chiều kim đồng hồ
:::

Trong chuỗi dưới, một điểm $q$ rời đi khi $q'$, $q$, $r$ rẽ phải hoặc đi thẳng. Khi đó $q$ nằm trên hoặc phía trên đoạn thẳng $q'r$, giữa $q'$ và $r$ tính từ trái sang phải. Mỗi đường thẳng qua $q$ không thẳng đứng có $q'$ hoặc $r$ nằm trên nó hoặc phía dưới nó. Vậy không có đường thẳng nào như vậy mà mọi điểm đã đọc đều nằm hẳn phía trên nó, và $q$ không phải là một đỉnh của phần dưới. Các điểm còn lại chỉ tạo các chỗ rẽ trái, và chuỗi là biên dưới của bao lồi của các điểm đã đọc. @exr:cgeo-chain-proof yêu cầu các chi tiết, và @fig:cgeo-hull cho thấy một lần bỏ điểm. Chương trình examples/D11/hull làm theo thuật toán.

```go file=examples/D11/hull/hull.go region=chain
var h []Point
for _, a := range p {
    for len(h) >= 2 && Cross(h[len(h)-2], h[len(h)-1], a) <= 0 {
        h = h[:len(h)-1]
    }
    h = append(h, a)
}
lower := len(h) + 1
for i := len(p) - 2; i >= 0; i-- {
    a := p[i]
    for len(h) >= lower && Cross(h[len(h)-2], h[len(h)-1], a) <= 0 {
        h = h[:len(h)-1]
    }
    h = append(h, a)
}
```

Mỗi điểm vào chuỗi nhiều nhất hai lần, mỗi lần trong một phần, và mỗi lần bỏ điểm hoàn tác một lần vào. Vậy khối lượng công việc sau phép sắp xếp là tuyến tính theo $n$, và phép sắp xếp mất $O(n \log n)$ bước. Các kiểm thử của chương trình so sánh các đỉnh với phép kiểm tra tam giác của @prop:cgeo-corner trên các tập ngẫu nhiên ở vị trí tổng quát.

::: check chk:cgeo-hull
1. Cho $S$ là tập các điểm $(0, 0)$, $(4, 0)$, $(4, 4)$, $(0, 4)$, $(1, 2)$, $(3, 2)$. Những điểm nào là đỉnh? Với mỗi điểm còn lại, hãy chỉ ra một tam giác gồm ba điểm của $S$ chứa nó.
2. Chạy chuỗi dưới của @alg:cgeo-hull trên $(0, 0)$, $(1, 2)$, $(2, 1)$, $(3, 3)$, $(4, 0)$. Nó bỏ những điểm nào, và vào lúc nào?
3. Năm điểm ở vị trí tổng quát. Có thể nào đúng ba điểm trong số đó là đỉnh không? Đúng hai điểm thì sao?
4. Vì sao chứng minh của @ex:cgeo-empty-triangle cần vị trí tổng quát?
:::
