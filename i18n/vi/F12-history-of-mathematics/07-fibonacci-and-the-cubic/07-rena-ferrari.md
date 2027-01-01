---
title: Ferrari và phương trình bậc bốn
source: content/F12-history-of-mathematics/07-fibonacci-and-the-cubic/07-rena-ferrari.md
source_hash: "4830cca1"
translator: agent
reviewed_by: ""
---

Chương XXXIX của Ars Magna chuyển sang phương trình bậc bốn. Quy tắc thứ hai của chương có tiêu đề như sau: “Alia est regula nobilior praecedente, & est Ludouici de Ferrarijs, qui eam me rogante inuenit” [@cardano1545, fol. 72v]. Có một quy tắc khác, cao quý hơn quy tắc trước, và nó là của Lodovico Ferrari, người đã tìm ra nó theo yêu cầu của tôi.

## Bài toán của Colla

Quy tắc đi kèm một bài toán: “Fac ex 10 tres partes proportionales, ex quarum ductu primae in secundam, producantur 6” [@cardano1545, fol. 73v]. Hãy chia 10 thành ba phần lập thành tỉ lệ liên tục, sao cho phần thứ nhất nhân với phần thứ hai thành 6. Cardano nói thêm “Hanc proponebat Ioannes Colla, & dicebat solui non posse”. Ioannes Colla đã đề ra bài toán này và nói rằng nó không thể giải được. Cardano viết tiếp: “ego uero dicebam, eam posse solui, modum tamen ignorabam, donec Ferrarius eum inuenit”. Nhưng tôi nói rằng nó có thể giải được, dù tôi không biết cách giải cho tới khi Ferrari tìm ra cách đó.

Gọi phần ở giữa là $x$. Phần thứ nhất là $6/x$, và tỉ lệ $\frac6x : x = x : c$ cho phần thứ ba $c = x^3/6$. Tổng là 10:
$$ \frac 6x + x + \frac{x^3}{6} = 10, \qquad x^4 + 6x^2 + 36 = 60x . $$ {#eq:rena-colla}
Cardano viết dạng thứ hai là “60 positiones, aequales 1 qd'qdrato p: 6 quadratis p: 36” [@cardano1545, fol. 73v]: sáu mươi vật bằng một bình phương của bình phương cộng sáu bình phương cộng 36. @fig:rena-ferrari cho thấy đồ thị của hiệu hai vế.

::: figure fig:rena-ferrari {fig=f12-rena-ferrari width=0.85}
Đồ thị của $x^4 + 6x^2 + 36 - 60x$. Nó cắt trục tại $x = 0.6443988642$ và tại $x = 3.0998744240$, hai nghiệm thực của @eq:rena-colla. Hai nghiệm còn lại của nó không thực.
:::

## Bình phương của Ferrari

Ý tưởng của Ferrari là làm cho cả hai vế thành bình phương. Cộng $6x^2$ vào cả hai vế của @eq:rena-colla. Vế trái trở thành $(x^2 + 6)^2$, nên $(x^2 + 6)^2 = 6x^2 + 60x$. Vế phải không phải là một bình phương. Thêm một ẩn mới $y$ vào bên trong bình phương ở vế trái. Vì $(x^2 + 6 + y)^2 = (x^2 + 6)^2 + 2y(x^2 + 6) + y^2$, phương trình trở thành
$$ (x^2 + 6 + y)^2 = (2y + 6)x^2 + 60x + y^2 + 12y . $$ {#eq:rena-ferrari-square}
Vế trái là một bình phương với mọi $y$. Bây giờ hãy chọn $y$ sao cho vế phải cũng là một bình phương.

::: proposition prop:rena-ferrari-resolvent (Phương trình bậc ba của Ferrari cho bài toán của Colla) {lean="none: a computation with one quartic, proved here by comparing coefficients"}
Cho $R_y(x) = (2y + 6)x^2 + 60x + y^2 + 12y$.

1. $R_y$ là bình phương của một đa thức theo $x$ với hệ số phức khi và chỉ khi $y^3 + 15y^2 + 36y = 450$.
2. Phương trình bậc ba này có đúng một nghiệm thực $y_0$, và $4 < y_0 < 5$.
3. Với $\lambda = \sqrt{2y_0 + 6}$ và $\mu = 30/\lambda$, cả hai đều thực,
$$ x^4 + 6x^2 + 36 - 60x = (x^2 - \lambda x + 6 + y_0 - \mu)(x^2 + \lambda x + 6 + y_0 + \mu) . $$
:::

::: proof
Với phần 1, bình phương của một đa thức có bậc nhiều nhất là 1 có dạng $(ax + b)^2 = a^2x^2 + 2abx + b^2$. Các hệ số của nó thỏa mãn $(2ab)^2 = 4a^2b^2$. Vậy nếu $R_y$ là một bình phương như vậy, thì $3600 = 4(2y + 6)(y^2 + 12y)$, tức là $900 = 2y^3 + 30y^2 + 72y$, và chia cho 2 ta được phương trình bậc ba. Ngược lại, cho $y$ thỏa mãn phương trình bậc ba. Khi đó $y \ne -3$, vì $-27 + 135 - 108 = 0 \ne 450$. Lấy một số phức $a$ với $a^2 = 2y + 6 \ne 0$, và đặt $b = 30/a$. Khi đó $2ab = 60$, và $b^2 = 900/(2y + 6) = y^2 + 12y$ theo phương trình bậc ba. Vậy $R_y = (ax + b)^2$.

Với phần 2, cho $g(y) = y^3 + 15y^2 + 36y - 450$. Khi đó $g(4) = -2$ và $g(5) = 230$, nên có một nghiệm nằm giữa 4 và 5 (@thm:intermediate-value). Đạo hàm $g^{\prime}(y) = 3y^2 + 30y + 36$ bằng 0 tại $y = -5 \pm \sqrt{13}$. Vậy $g$ tăng cho tới $-5 - \sqrt{13}$, giảm tới $-5 + \sqrt{13}$, và tăng sau điểm đó. Tại điểm cực đại địa phương của nó, $g(-5 - \sqrt{13}) = 26\sqrt{13} - 380 < 0$. Vậy $g < 0$ với mọi $y \le -5 + \sqrt{13}$, và $g$ có một không điểm sau điểm đó.

Với phần 3, $y_0 > 0$ cho $2y_0 + 6 > 0$, nên $\lambda$ và $\mu$ là thực, và phần 1 cho $R_{y_0} = (\lambda x + \mu)^2$. Theo @eq:rena-ferrari-square, đa thức bậc bốn $x^4 + 6x^2 + 36 - 60x$ bằng $(x^2 + 6 + y_0)^2 - (\lambda x + \mu)^2$. Hiệu của hai bình phương phân tích thành nhân tử như đã phát biểu.
:::

Phương trình bậc ba này là phương trình mà Cardano in. Ông viết “2 cu. p: 30 quadratis p: 72 positionibus aequantur 900, quare 1 cubus p: 15 quadratis p: 36 positionibus aequantur 450” [@cardano1545, fol. 74r]. Hai lập phương và 30 bình phương và 72 vật bằng 900, vậy một lập phương và 15 bình phương và 36 vật bằng 450. Đây là phương trình $900 = 2y^3 + 30y^2 + 72y$ trong chứng minh của phần 1, và một nửa của nó.

## Giải phương trình bậc ba

Phương trình bậc ba có một số hạng bình phương, nên hãy tịnh tiến nó. Với $y = z - 5$, các số hạng chứa $z^2$ triệt tiêu nhau, và $z^3 = 39z + 380$. Đây là chương XII của @sec:rena-cardano, lập phương bằng các vật và một số. Ở đây $(q/2)^2 - (p/3)^3 = 190^2 - 13^3 = 33903 > 0$, nên quy tắc chỉ cần các căn thực, và
$$ y_0 = \sqrt[3]{190 + \sqrt{33903}} + \sqrt[3]{190 - \sqrt{33903}} - 5 = 4.009791228535 . $$ {#eq:rena-resolvent-root}
Hai căn bậc ba là $7.2056518964$ và $1.8041393321$. Khi đó $\lambda = 3.7442732882$ và $\mu = 8.0122356705$. Nhân tử thứ nhất của phần 3 có biệt thức $\lambda^2 - 4(6 + y_0 - \mu) = 6.0293602247 > 0$, và các nghiệm của nó là $x = 3.0998744240$ và $x = 0.6443988642$. Nhân tử thứ hai có biệt thức $-58.0685251389$, nên các nghiệm của nó không thực. Cả hai nghiệm thực đều giải bài toán của Colla. Với $x = 3.0998744240$, các phần $6/x$, $x$ và $x^3/6$ là $1.9355622775$, $3.0998744240$ và $4.9645632985$. Với $x = 0.6443988642$, chúng là $9.3110033755$, $0.6443988642$ và $0.0445977602$. Mỗi bộ ba có tổng bằng 10, và trong mỗi bộ, hai phần đầu có tích bằng 6.

## Giá trị in ở tờ 74r

Sau đó Ars Magna cho giá trị của ẩn của phương trình bậc ba. Ở tờ 74r chúng tôi đọc được “R v: cubica 287½ p: R 80449¼, p: R v: cubica 287½, m: R 80449¼ m: 5” [@cardano1545, fol. 74r]. Bằng các ký hiệu của chúng ta, đó là
$$ \sqrt[3]{287\tfrac12 + \sqrt{80449\tfrac14}} + \sqrt[3]{287\tfrac12 - \sqrt{80449\tfrac14}} - 5 = 4.866081554 . $$
Giá trị này không thỏa mãn phương trình bậc ba: nó cho $y^3 + 15y^2 + 36y = 645.58$ thay cho 450. Các số bên trong biểu thức cũng không khớp với nhau, vì $287\frac12^2 - 13^3 = 80459\frac14$ chứ không phải $80449\frac14$. Chúng tôi đọc được cùng những chữ đó trong một bản quét thứ hai của ấn bản năm 1545, bản của Biblioteca Nazionale Centrale ở Rome, trên cùng tờ đó. Danh sách đính chính ở tờ 2v chỉ nêu các tờ 5, 8 và 9. Trang sau, tờ 74v, nhắc lại các giá trị đã nhân đôi. Chúng tôi chưa mở bản dịch tiếng Anh năm 1968 của Witmer, nên chúng tôi không biết bản dịch đó xử lý chỗ này thế nào. Chúng tôi không đoán nguyên nhân của sự khác biệt.

## Phương trình bậc bốn tổng quát

Cùng bước đi đó đúng cho mọi phương trình bậc bốn $x^4 + px^2 + qx + r = 0$ với $q \ne 0$. Viết nó dưới dạng $(x^2 + y)^2 = (2y - p)x^2 - qx + y^2 - r$. Vế phải là một bình phương có dạng $(mx - k)^2$ khi $q^2 = 4(2y - p)(y^2 - r)$, một phương trình bậc ba theo $y$. Với bài toán của Colla, $p = 6$, $q = -60$ và $r = 36$, và $y$ này là $y + 6$ của chúng ta. Chương trình lấy một nghiệm $y$ với $2y > p$ và giải hai phương trình bậc hai.

```go file=examples/F12/cubic/cubic.go region=ferrari
m := math.Sqrt(2*y - p) // (x^2 + y)^2 = (m x - q/(2m))^2
k := q / (2 * m)
for _, s := range []float64{1, -1} { // x^2 + y = s (m x - k)
    b, c := -s*m, y+s*k // x^2 + bx + c = 0
    if d := b*b - 4*c; d >= 0 {
        roots = append(roots, (-b+math.Sqrt(d))/2, (-b-math.Sqrt(d))/2)
    }
}
```

Với bài toán của Colla, chương trình trả về $y = 10.009791228535$ và hai nghiệm thực ở trên. A5 phát biểu phương pháp này trong @alg:kumm-ferrari, chứng minh nó bằng phương trình bậc ba của @thm:kumm-quartic, và giải một phương trình bậc bốn trong @ex:kumm-ferrari. Bài tập @exr:kumm-ars-magna của nó là bài toán của Colla.

*Phát biểu lại mất đi những gì.* Ferrari làm việc với một bài toán, với các số hạng dương ở mỗi vế của phương trình. Dạng hiện đại xử lý mọi phương trình bậc bốn cùng một lúc bằng một phương trình bậc ba mà các nghiệm có thể là số phức. Nó cũng che giấu một bước mà Cardano nêu tên: ông giải phương trình bậc ba “per 17m capitulum”, bằng quy tắc của chương XVII, và chỉ in giá trị của nghiệm [@cardano1545, fol. 74r].

::: check chk:rena-ferrari

1. Kiểm tra rằng $\frac6x + x + \frac{x^3}{6} = 10$ cho @eq:rena-colla.
2. Khai triển $(x^2 + 6 + y)^2 - (x^4 + 6x^2 + 36 - 60x)$ và so sánh với @eq:rena-ferrari-square.
3. Đặt $y = z - 5$ trong $y^3 + 15y^2 + 36y = 450$, và kiểm tra rằng bạn được $z^3 = 39z + 380$.
:::
