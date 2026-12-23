---
title: "Liệu một hàm có thể đi lên khi đạo hàm bằng không?"
source: content/G9-differential-topology/01-sard-theorem/01-msrd-opening.md
source_hash: "856ffbc9"
translator: agent
reviewed_by: ""
---

Cho $f \colon M \to N$ là một ánh xạ thuộc lớp $C^1$ giữa các đa tạp trơn. Như trong G4, một điểm $p \in M$ là điểm tới hạn nếu vi phân $df_p$ không là toàn ánh, và ảnh của một điểm tới hạn là một [[critical-value-smooth-map|giá trị tới hạn]] (@def:sie-critical-point, @def:sie-regular-value). Đối với một hàm thực, điểm tới hạn là điểm có $df_p = 0$.

## Một biến

::: example ex:msrd-circle (Một đường tròn gồm các điểm tới hạn)
Đặt $f(x, y) = (x^2 + y^2 - 1)^2$. Khi đó $df = 4(x^2 + y^2 - 1)(x \, dx + y \, dy)$. Các điểm tới hạn là gốc tọa độ và mọi điểm của đường tròn đơn vị. Chỉ có hai giá trị tới hạn: $f = 1$ tại gốc tọa độ và $f = 0$ trên đường tròn.
:::

Vì vậy ta phải đếm các giá trị chứ không đếm các điểm. Lấy một hàm $f \colon [a, b] \to \mathbb{R}$ thuộc lớp $C^1$, và cho $\varepsilon > 0$. Đạo hàm liên tục đều. Do đó có một $\delta > 0$ sao cho $|f'| \leq \varepsilon$ trên mỗi khoảng có độ dài không vượt quá $\delta$ và chứa một điểm tới hạn. Cắt $[a, b]$ thành $s$ khoảng có độ dài $(b - a)/s \leq \delta$. Một khoảng chứa điểm tới hạn có ảnh với độ dài không vượt quá $\varepsilon(b - a)/s$. Vậy tổng độ dài của các ảnh này không vượt quá
$$ s \cdot \varepsilon \, \frac{b - a}{s} = \varepsilon(b - a) . $$ {#eq:msrd-line}
Vậy các giá trị tới hạn có độ đo không. Chúng không nhất thiết đếm được.

::: example ex:msrd-uncountable (Một tập không đếm được các giá trị tới hạn)
Cho $K$ là tập Cantor một phần ba giữa. Theo @prop:pou-zero-set có một hàm trơn $w \colon \mathbb{R} \to [0, 1]$ bằng $0$ đúng trên $K$. Đặt $W(x) = \int_0^x w(t) \, dt$. Các điểm tới hạn của hàm trơn $W$ là các điểm của $K$. Nếu $x < y$ thì khoảng $(x, y)$ chứa một điểm nằm ngoài $K$, vì $K$ không chứa khoảng nào. Do đó $w$ dương trên một khoảng con nào đó, và $W(x) < W(y)$. Vậy $W$ là đơn ánh, và tập các giá trị tới hạn của nó không đếm được (@thm:cpt-cantor-set).
:::

## Hai biến

Hãy thử cách đếm đó cho một hàm thuộc lớp $C^1$ trên hình vuông đơn vị, với $s^2$ hình vuông cạnh $1/s$. Nếu $s$ lớn, ảnh của một hình vuông chứa điểm tới hạn có độ dài không vượt quá $\varepsilon\sqrt{2}/s$. Tổng trên mọi hình vuông là $\varepsilon\sqrt{2} \, s$, và $s$ tiến tới vô cực.

Với hai đạo hàm, phép đếm cho kết quả tốt hơn. Cho $f$ thuộc lớp $C^2$ và $df_p = 0$. Theo công thức Taylor (@thm:taylor-higher-order-rn) có một hằng số $c$ sao cho $|f(q) - f(p)| \leq c|q - p|^2$ ở gần $p$. Do đó một hình vuông chứa điểm tới hạn có ảnh với độ dài không vượt quá $4c/s^2$, và tổng không vượt quá $4c$. Tổng này vẫn chưa bằng không. Nhưng ta chỉ cần các giá trị tại các điểm tới hạn. Giả sử $q = p + v$ cũng là điểm tới hạn. Các đạo hàm cấp một của $f$ bằng $0$ tại $p$ và tại $q$. Với ma trận $D^2f(p)$ của các đạo hàm cấp hai, công thức Taylor cho $\nabla f$ và cho $f$ kéo theo
$$ 0 = \nabla f(q) = D^2f(p)v + o(|v|) , \qquad f(q) - f(p) = \tfrac12 v \cdot D^2f(p)v + o(|v|^2) = o(|v|^2) . $$
Các số hạng sai số là đều trên hình vuông đơn vị, vì các đạo hàm cấp hai liên tục đều. Vậy nếu $s$ lớn, các điểm tới hạn trong một hình vuông nhỏ có giá trị nằm trong một khoảng độ dài $\varepsilon/s^2$. Tổng không vượt quá $\varepsilon$, và các giá trị tới hạn của một hàm thuộc lớp $C^2$ trên mặt phẳng có độ đo không.

## Ba biến

Khó khăn bắt đầu từ cấp ba. Trong không gian có $s^3$ khối lập phương, và ta muốn có
$$ |f(q) - f(p)| \leq \varepsilon |q - p|^3 \qquad \text{với các điểm tới hạn } p \text{ và } q \text{ gần nhau.} $$ {#eq:msrd-wish}
Nhưng ba đạo hàm không cho ước lượng này.

::: example ex:msrd-third-order (Các cặp điểm tới hạn)
Đặt $b(y) = y^8\bigl(2 + \sin\frac1y\bigr)$ và $b(0) = 0$. Hàm này thuộc lớp $C^3$, và hàm $f(x, y, z) = x^3 - 3b(y)x$ cũng vậy. Ta có $b'(y) = y^6\bigl(8y(2 + \sin\frac1y) - \cos\frac1y\bigr)$. Biểu thức trong ngoặc đổi dấu vô số lần khi $y \to 0$, nên có các điểm $y_n \to 0$ với $y_n > 0$ và $b'(y_n) = 0$. Đặt $a_n = \sqrt{b(y_n)}$. Khi đó các điểm $(a_n, y_n, 0)$ và $(-a_n, y_n, 0)$ là các điểm tới hạn, và giá trị của chúng là $-2a_n^3$ và $2a_n^3$. Khoảng cách giữa hai điểm là $2a_n$, còn hai giá trị chênh nhau $4a_n^3 = \frac12(2a_n)^3$. Vậy @eq:msrd-wish sai ở gần gốc tọa độ khi $\varepsilon < \frac12$.
:::

Vậy khi có ba biến trở lên, ta không thể xử lý các điểm tới hạn như một tập duy nhất. @sec:msrd-flat cắt một tập như vậy thành đếm được các mảnh, và dọc theo mỗi mảnh ta có ước lượng cần thiết.

Trong trường hợp tổng quát, một ánh xạ từ $\mathbb{R}^m$ vào $\mathbb{R}^n$ có $s^m$ khối lập phương cạnh $1/s$. Nếu ảnh của các khối xấu có đường kính cỡ $s^{-k}$, thì thể tích của chúng có cỡ $s^{-kn}$. Tổng bị chặn nếu $kn \geq m$. Đối với một hàm, $n = 1$, ta dự đoán rằng cần $m$ đạo hàm.

## Chương này thêm gì vào G4

Định lý Sard (@thm:pou-sard) nói rằng các giá trị tới hạn của một ánh xạ trơn có độ đo không. Chứng minh của nó trong G4 dùng hết một đạo hàm ở mỗi lần đổi tọa độ, nên cần nhiều đạo hàm hơn bản thân định lý. Trong chương này $k \geq m - n + 1$ đạo hàm là đủ nếu $m \geq n$, và một đạo hàm là đủ nếu $m < n$ (@thm:msrd-morse-sard). @sec:msrd-sharp cho thấy bớt đi một đạo hàm thì không đủ.

::: check chk:msrd-opening
1. Hãy tìm các điểm tới hạn và các giá trị tới hạn của $f(x, y) = x^2(y - 1)$.
2. Hàm Cantor (N3, Chương 12) không đổi trên mỗi khoảng hở của $K$ và ánh xạ $K$ lên $[0, 1]$. Vì sao điều này không mâu thuẫn với phép đếm @eq:msrd-line?
3. Cho $f \colon \mathbb{R}^2 \to \mathbb{R}$ thuộc lớp $C^1$ và có hữu hạn giá trị tới hạn. Các điểm tới hạn của nó có thể tạo thành một tập mở khác rỗng hay không?
:::
