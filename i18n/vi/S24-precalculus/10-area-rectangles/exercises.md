---
title: Bài tập
source: content/S24-precalculus/10-area-rectangles/exercises.md
source_hash: "abf60f72"
translator: agent
reviewed_by: ""
---

::: exercise exr:are-four-sums {level=1}
Với $f(x) = x^2 + 1$ trên $[0, 2]$ và $n = 4$ dải, tính $L_4$, $R_4$, $M_4$ và $T_4$. Tổng nào nằm dưới diện tích, và tổng nào nằm trên?
:::

::: exercise exr:are-line {level=1}
Chứng tỏ rằng tổng phải và tổng trái của $f(x) = x$ trên $[0, b]$ với $n$ dải là $R_n = \frac{b^2}{2}\left(1 + \frac1n\right)$ và $L_n = \frac{b^2}{2}\left(1 - \frac1n\right)$, và tìm giới hạn chung của chúng. So sánh nó với diện tích của tam giác dưới đường thẳng.
:::

::: exercise exr:are-how-many {level=1}
Cần bao nhiêu dải để khoảng cách giữa tổng trái và tổng phải không quá $0.001$ với (a) $e^x$ trên $[0, 1]$; (b) $\frac1x$ trên $[1, 10]$; (c) $x^3$ trên $[1, 2]$?
:::

::: exercise exr:are-areas {level=1}
Tìm diện tích chính xác: (a) dưới $x^2$ từ 0 đến 6; (b) dưới $x^3$ từ 0 đến 2; (c) giữa đường thẳng $y = x$ và parabol $y = x^2$; (d) dưới $3x^2 + 2$ từ 0 đến 1. Với (d), hãy so sánh các tổng của $3x^2 + 2$ với các tổng của $x^2$.
:::

::: exercise exr:are-segment {level=1}
Tìm diện tích của hình viên phân được cắt ra từ $y = x^2$ bởi (a) đường thẳng $y = x + 2$; (b) đường thẳng $y = 4$.
:::

::: exercise exr:are-braking {level=2}
Một chiếc ô tô phanh, và tốc độ của nó được đọc cứ mỗi 2 giây: 30, 26, 20, 12 và 0 m/s tại $t = 0, 2, 4, 6, 8$. Cho một cận dưới và một cận trên của quãng đường phanh, và một ước lượng từ tổng hình thang. Vì sao các cận ấy đúng?
:::

::: exercise exr:are-negative {level=2}
Chứng minh rằng diện tích dưới $x^2$ từ $a$ đến $b$ là $\frac{b^3 - a^3}{3}$ khi $a < 0 < b$ và khi $a < b \le 0$. Dùng tính đối xứng của parabol.
:::

::: exercise exr:are-sqrt-exact {level=2}
Chứng tỏ rằng diện tích dưới $\sqrt x$ từ 0 đến 4 là $\frac{16}{3}$. Miền dưới đồ thị và miền giữa đồ thị và trục $y$ gộp lại lấp đầy một hình chữ nhật, và miền thứ hai là miền dưới parabol $x = y^2$ nhìn nghiêng.
:::

::: exercise exr:are-signed-cube {level=2}
Tìm diện tích có dấu giữa đồ thị của $x^3$ và trục $x$ từ $-1$ đến $2$, và tổng diện tích giữa chúng. Kiểm tra rằng diện tích có dấu bằng $\frac{2^4 - (-1)^4}{4}$.
:::

::: exercise exr:are-sketch {level=2}
Cho $A$ là hàm diện tích của $f(t) = 2 - t$ từ 0. Tìm $A(x)$ với $0 \le x \le 4$ từ diện tích các tam giác, và phác họa đồ thị của nó. $A$ tăng ở đâu, giảm ở đâu, và lớn nhất ở đâu? Giải thích điều này từ dấu của $f$.
:::

::: exercise exr:are-simpson {level=3}
Với một dải trên $[0, b]$, công thức Simpson $\frac{2M_1 + T_1}{3}$ là $\frac{b}{6}\left(f(0) + 4f\left(\frac b2\right) + f(b)\right)$. Chứng tỏ rằng nó cho diện tích chính xác với $f = 1$, $x$, $x^2$ và $x^3$. Suy ra rằng nó chính xác với mọi đa thức bậc ba $px^3 + qx^2 + rx + s$ dương trên $[0, b]$.
:::

::: exercise exr:are-fourth {level=3}
Dùng công thức $\sum_{k=1}^{n} k^4 = \frac{n(n + 1)(2n + 1)(3n^2 + 3n - 1)}{30}$ để chứng minh rằng diện tích dưới $x^4$ từ 0 đến $b$ là $\frac{b^5}{5}$. So sánh với @ex:are-fourth-power.
:::

::: exercise exr:are-log3 {level=3}
Tính $M_4$ và $T_4$ của $\frac1x$ trên $[1, 3]$, và chứng tỏ rằng $\ln 3$ nằm giữa chúng. Sau đó dùng @prop:are-stretch để chứng tỏ rằng diện tích dưới $\frac1x$ từ 1 đến 9 gấp đôi diện tích từ 1 đến 3.
:::

::: exercise exr:are-harmonic {level=3}
So sánh tổng $H_n = 1 + \frac12 + \dots + \frac1n$ với các hình chữ nhật có độ rộng 1 nằm dưới và nằm trên $\frac1x$, và chứng minh rằng
$$ \ln(n + 1) < H_n \le 1 + \ln n. $$
Suy ra rằng $H_n \to \infty$, và ước lượng $H_{1000}$.
:::

::: exercise exr:are-circle {level=4}
Phần tư hình tròn đơn vị trong góc phần tư thứ nhất là miền dưới $y = \sqrt{1 - x^2}$ từ 0 đến 1, có diện tích $\frac{\pi}{4}$. Tính $L_4$ và $R_4$ và suy ra các cận của $\pi$. @prop:are-gap cần bao nhiêu dải để có $\pi$ với sai số trong $0.01$? Giải thích vì sao tổng điểm giữa làm tốt hơn.
:::

::: exercise exr:are-exp {level=4}
Chứng tỏ rằng tổng phải của $e^t$ trên $[0, 1]$ với $n$ dải là
$$ R_n = (e - 1) \cdot \frac{h\,e^h}{e^h - 1}, \qquad h = \frac{1}{n}, $$
bằng cách dùng tổng của cấp số nhân @thm:gsm-sum. Dùng @prop:enum-chord để chứng minh rằng $R_n \to e - 1$. Cũng các bước ấy chỉ ra rằng diện tích dưới $e^t$ từ 0 đến $x$ là $e^x - 1$. Hệ số góc của hàm diện tích này tại $x$ là bao nhiêu?
:::

## Cùng thảo luận

1. Một người bạn nói: “Diện tích dưới một đường cong là tổng của vô số hình chữ nhật có độ rộng bằng không.” Điều gì đúng trong câu đó, và điều gì sai? Chương này nói điều đó thế nào mà không cần đến những độ rộng nhỏ vô cùng?
2. Đồng hồ đo quãng đường của một chiếc ô tô chỉ quãng đường đã đi. Nó có thể chỉ độ thay đổi vị trí thay vào đó không? Nó sẽ chỉ gì sau một chuyến đi khứ hồi?
3. Khi nào bạn chọn tổng hình thang, và khi nào chọn tổng điểm giữa? Hãy nghĩ đến một hàm số cho bởi một bảng số đo.

Dự án: Chọn một hình cong trên một bản đồ hay một bức ảnh, chẳng hạn một cái hồ hay một chiếc lá, và vẽ nó lên giấy kẻ ô vuông. Ước lượng diện tích của nó theo bốn cách: bằng cách đếm ô vuông, bằng tổng trái và tổng phải theo một phương, bằng tổng hình thang, và bằng tổng điểm giữa. Gấp đôi số dải và làm lại. Lập một bảng các ước lượng, và giải thích phương pháp nào ổn định nhanh nhất và vì sao.
