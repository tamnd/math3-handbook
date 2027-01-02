---
title: "Viète: các chữ cái và phương trình bậc ba lượng giác"
source: content/F12-history-of-mathematics/07-fibonacci-and-the-cubic/08-rena-viete.md
source_hash: "d4ad16ff"
translator: agent
reviewed_by: ""
---

François Viète in cuốn In artem analyticen isagoge của ông ở Tours năm 1591. Chương V của cuốn sách cho các quy tắc để tìm một ẩn. Một trong các quy tắc đó đòi rằng các đại lượng đã cho phải được phân biệt với các đại lượng cần tìm bằng một dấu hiệu cố định và dễ thấy. Viète đánh dấu “magnitudines quaesititias elemento A aliaue litera vocali, E, I, O, V, Y” [@viete1591, fol. 7r]. Các đại lượng cần tìm nhận chữ cái A hoặc một nguyên âm khác, E, I, O, V, Y. Các đại lượng đã cho nhận “elementis B, G, D, aliisue consonis”, các chữ cái B, G, D hoặc các phụ âm khác.

Đây là bước mà các mục trước còn thiếu. Cardano viết “cubus & 6 positiones, aequantur 20” với một số ở mỗi chỗ. Quy tắc của ông nói về “số các vật” bằng lời, và ông trình bày nó trên các ví dụ có số. Với một phụ âm cho số đã cho, Viète có thể viết một phát biểu cho mọi phương trình bậc ba cùng một loại. Các chữ cái $p$ và $q$ của chúng ta trong @thm:rena-cardano là các đại lượng đã cho theo nghĩa của ông, và $x$ là một đại lượng cần tìm.

## Phương trình bậc ba bằng các góc

Một quy tắc hiện đại cho ba nghiệm thực dùng côsin của một góc gấp ba, @prop:dha-triple: $\cos 3\varphi = 4\cos^3\varphi - 3\cos\varphi$. Đặt $x = 2m\cos\varphi$ vào $x^3 = px + q$ với $p = 3m^2$. Khi đó
$$ x^3 - px - q = 8m^3\cos^3\varphi - 6m^3\cos\varphi - q = 2m^3\cos 3\varphi - q . $$
Vậy $x$ là một nghiệm khi $\cos 3\varphi = q/(2m^3)$. Một côsin nằm giữa $-1$ và 1, nên phương pháp này cần $|q| \le 2m^3$, tức là $(q/2)^2 \le (p/3)^3$. Đây là trường hợp của @sec:rena-imaginary, trong đó quy tắc Cardano cần căn của một số âm. Các góc tránh được điều đó.

::: proposition prop:rena-trig-cubic (Phương trình bậc ba bằng góc gấp ba) {lean="none: proved here from the triple-angle formula and the bound on the number of roots"}
Cho $p > 0$ và $|q| \le 2(p/3)^{3/2}$. Đặt $m = \sqrt{p/3}$, và cho $0 \le \theta \le \pi$ với $\cos\theta = q/(2m^3)$. Khi đó các nghiệm của $x^3 = px + q$, tính cả bội, là
$$ x_k = 2m\cos\frac{\theta - 2\pi k}{3}, \qquad k = 0, 1, 2 . $$
:::

::: proof
Kế hoạch là kiểm tra rằng mỗi $x_k$ là một nghiệm, rồi đếm.

Cho $\varphi_k = (\theta - 2\pi k)/3$. Khi đó $3\varphi_k = \theta - 2\pi k$, nên $\cos 3\varphi_k = \cos\theta = q/(2m^3)$. Phép tính ở trên cho $x_k^3 - px_k - q = 2m^3\cos 3\varphi_k - q = 0$.

Trước hết cho $0 < \theta < \pi$. Khi đó $\varphi_0$ nằm trong $(0, \pi/3)$, $\varphi_1$ trong $(-2\pi/3, -\pi/3)$ và $\varphi_2$ trong $(-4\pi/3, -\pi)$. Vậy $\cos\varphi_0$ nằm trong $(\frac12, 1)$, $\cos\varphi_1$ trong $(-\frac12, \frac12)$ và $\cos\varphi_2$ trong $(-1, -\frac12)$. Ba nghiệm là phân biệt. Một phương trình bậc ba có nhiều nhất ba nghiệm, nên đây là tất cả các nghiệm, mỗi nghiệm có bội 1.

Bây giờ cho $\theta = 0$, nên $q = 2m^3$. Khi đó $x_0 = 2m$ và $x_1 = x_2 = 2m\cos\frac{2\pi}{3} = -m$. Và $(x - 2m)(x + m)^2 = x^3 - 3m^2x - 2m^3 = x^3 - px - q$. Cuối cùng cho $\theta = \pi$, nên $q = -2m^3$. Khi đó $x_0 = x_1 = 2m\cos\frac{\pi}{3} = m$ và $x_2 = 2m\cos(-\pi) = -2m$. Và $(x - m)^2(x + 2m) = x^3 - 3m^2x + 2m^3 = x^3 - px - q$. Trong cả hai trường hợp ở đầu mút, danh sách cho các nghiệm cùng với bội của chúng.
:::

@fig:rena-viete cho thấy phương pháp này dưới dạng một hình vẽ. Ba góc $\varphi_k$ hơn kém nhau $2\pi/3$. Các điểm tương ứng của chúng trên đường tròn bán kính $2m$ là các đỉnh của một tam giác đều, và các nghiệm là tọa độ thứ nhất của các đỉnh.

::: figure fig:rena-viete {fig=f12-rena-viete width=0.7}
Đường tròn bán kính $2m = 2\sqrt 5$ cho $x^3 = 15x + 4$. Ba điểm tại các góc $\varphi_0$, $\varphi_1$ và $\varphi_2$ tạo thành một tam giác đều. Tọa độ thứ nhất của chúng là các nghiệm $4$, $-2 + \sqrt 3$ và $-2 - \sqrt 3$, được đánh dấu trên trục.
:::

## Phương trình bậc ba của Bombelli bằng các góc

Lại lấy $x^3 = 15x + 4$. Ở đây $m = \sqrt 5 = 2.2360679775$, $\cos\theta = 4/(2 \cdot 5\sqrt 5) = 0.1788854382$ và $\theta = 1.3909428270$. Ba nghiệm là $2\sqrt 5\cos(\theta/3) = 4$, $2\sqrt 5\cos((\theta - 2\pi)/3) = -0.2679491924$ và $2\sqrt 5\cos((\theta - 4\pi)/3) = -3.7320508076$. Đó là $4$, $-2 + \sqrt 3$ và $-2 - \sqrt 3$. Nghiệm đầu tiên là chính xác: $\cos(\theta/3) = 2/\sqrt 5$, vì $4(2/\sqrt 5)^3 - 3(2/\sqrt 5) = 2/(5\sqrt 5)$. Không có số phức nào xuất hiện. Chương trình đi theo mệnh đề.

```go file=examples/F12/cubic/cubic.go region=viete
m := math.Sqrt(p / 3)                   // the half side: x = 2m cos(phi)
theta := math.Acos(q / (2 * m * m * m)) // cos(3 phi) = q/(2 m^3)
var r [3]float64
for k := 0; k < 3; k++ {
    r[k] = 2 * m * math.Cos((theta-2*math.Pi*float64(k))/3)
}
return r
```

Các góc không cho các nghiệm bằng căn thức. Chúng cho các nghiệm qua côsin của một phần ba một góc, và một bảng sin hoặc một chương trình tính giá trị đó. Theo @thm:rena-holder, với một phương trình bậc ba bất khả quy có ba nghiệm thực, không có dạng nào bằng căn thức thực, nên không thể tránh sự đánh đổi này.

## Những gì chúng tôi chưa mở

Những trang của Isagoge mà chúng tôi đã đọc không chứa phương pháp này, và không có nguồn đã mở nào khác của chương này có nó. Chúng tôi chưa mở lời thách đố mà Adriaan van Roomen đưa ra năm 1593, cũng chưa mở lời đáp năm 1595 của Viète. Vậy chương này không nói gì về nội dung của chúng, và nó không xác nhận rằng phương pháp góc là của Viète.

*Phát biểu lại mất đi những gì.* Viète gán các chữ cái của ông cho các đại lượng, và chương mà chúng tôi đã mở nói về các đại lượng, không nói về các số. Các chữ $p$ và $q$ của chúng ta là các số. Mệnh đề cũng cần côsin của một số thực, và một bảng hoặc một chương trình để tính nó.

::: check chk:rena-viete

1. Với $x^3 = 3x + 2$, tìm $m$ và $\theta$, và đọc ra các nghiệm cùng với bội của chúng.
2. Vì sao phương pháp này không dùng được cho $x^3 = 6x + 20$?
3. Trong các chữ cái của Viète, chữ nào trong $A$, $B$ và $E$ đại diện cho các đại lượng đã cho?
:::
