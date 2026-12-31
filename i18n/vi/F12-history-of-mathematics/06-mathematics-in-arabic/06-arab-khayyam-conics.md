---
title: Phương trình bậc ba từ các thiết diện cônic
source: content/F12-history-of-mathematics/06-mathematics-in-arabic/06-arab-khayyam-conics.md
source_hash: "e0213343"
translator: agent
reviewed_by: ""
---

Khayyam giải mỗi loại bậc ba của Mục 6.5 bằng hai thiết diện cônic. Các đường thẳng xác định các đường cong đến từ các hệ số, và một tọa độ của một điểm chung là nghiệm. Ông chỉ cần hai cuốn đầu tiên của bộ Conics của Apollonius [@woepcke1851, pp. 7-9], là phần còn lại được bằng tiếng Ả Rập (@sec:arch-transmission).

::: definition def:arab-khayyam-construction (Phép dựng phương trình bậc ba của Khayyam) {lean="none: the name of a method of construction, not a mathematical object"}
**Phép dựng phương trình bậc ba của Khayyam** tìm một nghiệm dương của một loại bậc ba như một độ dài trong một hình vẽ. Nó dựng hai thiết diện cônic từ các đường thẳng được tạo ra từ các hệ số, lấy một điểm tại đó chúng cắt nhau, và hạ các đường vuông góc từ điểm đó. Một đường vuông góc, hoặc đoạn thẳng mà nó cắt ra, là nghiệm.
:::

## Loại thứ nhất: một lập phương và các căn bằng một số

Tam thức thứ nhất trong sáu tam thức mới là $x^3 + bx = c$ [@woepcke1851, p. 32]. Phép dựng của nó như sau [@woepcke1851, pp. 32-33]. Cho $AB$ là cạnh của một hình vuông bằng số căn, nên $AB^2 = b$. Cho $BC$ vuông góc với $AB$, sao cho khối trên đáy $AB^2$ với chiều cao $BC$ bằng số, nên $AB^2 \cdot BC = c$. Kéo dài $AB$ quá $B$ tới $Z$. Vẽ parabol có đỉnh $B$, trục $BZ$ và tham số $AB$, và vẽ một nửa đường tròn trên $BC$. Cho $D$ là điểm tại đó chúng cắt nhau, và hạ các đường vuông góc $DZ$ xuống $BZ$ và $DE$ xuống $BC$. Khi đó $BE$ là nghiệm.

Tham số là [[latus-rectum|latus rectum (cạnh thẳng)]] của Chương 4, tức là $\ell$ của tính chất đặc trưng @eq:arch-symptom. Bản quét sách của Woepcke mà chúng tôi đã mở thiếu tấm hình có hình vẽ này, nên @fig:arab-conics theo văn bản. Nó vẽ ví dụ $x^3 + 6x = 20$, hàng thứ ba của bảng ở đầu tập này.

::: figure fig:arab-conics {fig=f12-arab-conics width=0.5}
Phép dựng của Khayyam cho $x^3 + 6x = 20$. Ở đây $AB = \sqrt6$ và $BC = \frac{10}{3}$. Parabol có đỉnh $B$ và tham số $AB$ cắt nửa đường tròn trên $BC$ tại $D$, và $BE = 2$ là nghiệm. Theo văn bản của [@woepcke1851, pp. 32-34].
:::

Đặt $B$ tại gốc tọa độ, $BC$ trên trục thứ nhất và $BZ$ trên trục thứ hai. Với $p = AB = \sqrt b$ và $q = BC = c/b$, parabol là $x^2 = py$ và đường tròn trên $BC$ là $x^2 + y^2 = qx$.

::: theorem thm:arab-khayyam (Phép dựng thứ nhất của Khayyam) {lean="none: the statement is about two curves in coordinates, and the text reduces it to one cubic in a few lines"}
Cho $b, c > 0$, và đặt $p = \sqrt b$ và $q = c/b$. Parabol $x^2 = py$ và đường tròn $x^2 + y^2 = qx$ cắt nhau tại đúng một điểm $D = (x_0, y_0)$ với $x_0 > 0$. Số $x_0$ là nghiệm dương duy nhất của $x^3 + bx = c$, và $0 < x_0 < q$.
:::

::: proof
Cho $(x, y)$ là một điểm chung với $x \ne 0$. Parabol cho $y = x^2/p$, nên đường tròn cho $x^2 + x^4/p^2 = qx$. Nhân với $p^2/x$, và dùng $p^2 = b$ và $p^2 q = c$:
$$ x^3 + bx = c . $$ {#eq:arab-khayyam}
Ngược lại, cho $x_0 > 0$ thỏa mãn @eq:arab-khayyam và đặt $y_0 = x_0^2/p$. Khi đó $D$ nằm trên parabol, và $x_0^2 + y_0^2 = x_0 (bx_0 + x_0^3)/b = x_0 c/b = qx_0$. Vậy $D$ cũng nằm trên đường tròn.

Còn phải chỉ ra rằng @eq:arab-khayyam có đúng một nghiệm dương. Đặt $f(x) = x^3 + bx - c$. Nếu $0 < u < v$, thì $u^3 < v^3$ và $bu < bv$, nên $f(u) < f(v)$. Vậy $f$ có nhiều nhất một nghiệm. Vì $f(0) = -c < 0$ và $f(q) = q^3 > 0$, định lý giá trị trung gian (@thm:intermediate-value) cho một nghiệm trong $(0, q)$.
:::

Chứng minh của Khayyam dùng tỉ lệ thức thay cho tọa độ [@woepcke1851, pp. 33-34]. Vì $D$ nằm trên parabol, $DZ^2 = AB \cdot BZ$, và $DZ = BE$ và $BZ = ED$. Vậy $AB : BE = BE : ED$. Vì $D$ nằm trên đường tròn trên $BC$, $ED^2 = BE \cdot EC$, và đây là phương tích của $E$ trong @prop:rax-power. Vậy $BE : ED = ED : EC$. Khi đó bốn đường thẳng $AB$, $BE$, $ED$ và $EC$ lập thành tỉ lệ liên tiếp, và
$$ BE^3 = AB^2 \cdot EC . $$
Cộng khối $AB^2 \cdot EB$ vào cả hai vế. Vì $EC + EB = BC$, điều này cho $BE^3 + AB^2 \cdot BE = AB^2 \cdot BC$, tức là $BE^3 + b \cdot BE = c$. Khayyam kết thúc: “Cette espèce ne présente ni variété de cas, ni problèmes impossibles” [@woepcke1851, p. 34]. Loại này không có nhiều trường hợp khác nhau và không có bài toán không thể giải, như định lý nói.

Với $x^3 + 6x = 20$ ta có $p = \sqrt 6$ và $q = \frac{10}{3}$. Điểm đó là $D = (2, 4/\sqrt6) \approx (2, 1.633)$, và $8 + 12 = 20$. Chương trình trong examples/F12/arabic tìm $D$ bằng cách chia đôi khoảng $(0, q)$ của chứng minh. Nó trả về $x = 2$ với sai số dưới $10^{-12}$.

```go file=examples/F12/arabic/arabic.go region=khayyam
f := func(t float64) float64 { return t*t*t + p*p*t - p*p*q }
lo, hi := 0.0, q // f(0) < 0 < f(q)
for i := 0; i < 200 && hi-lo > 1e-16*q; i++ {
    mid := (lo + hi) / 2
    if f(mid) < 0 {
        lo = mid
    } else {
        hi = mid
    }
}
x = (lo + hi) / 2
return x, x * x / p // D lies on the parabola x^2 = py
```

Phép dựng cho một độ dài, không cho một số. Để có các chữ số của một nghiệm, người ta vẫn phải đo hình vẽ hoặc tính như chương trình làm.

## Loại thứ hai: một lập phương và một số bằng các căn

Tam thức thứ hai là $x^3 + c = bx$ [@woepcke1851, p. 34]. Lại có $AB^2 = b$ và $AB^2 \cdot BC = c$. [[parabola|Parabol]] có đỉnh $B$ và tham số $AB$. Đường cong thứ hai là một [[hyperbola|đường hypebol]] có đỉnh $C$ và trục nằm dọc theo $BC$, có tham số và trục thực đều bằng $BC$ [@woepcke1851, p. 35]. Về đường này, Khayyam dẫn cuốn thứ nhất của bộ Conics theo số hiệu của mệnh đề.

Trong các tọa độ ở trên, đường hypebol là $y^2 = x(x - q)$. Đo từ đỉnh $C$ của nó, với $x = q + X$, phương trình này là $y^2 = qX + X^2$. Đây là tính chất đặc trưng @eq:arch-symptom với $\ell = q$ và hệ số của $X^2$ bằng 1.

::: proposition prop:arab-khayyam-second (Phép dựng thứ hai của Khayyam) {lean="none: two curves in coordinates, and the text reduces the statement to one cubic in three lines"}
Cho $b, c > 0$, và đặt $p = \sqrt b$ và $q = c/b$. Các nghiệm dương của $x^3 + c = bx$ là các số $x$ với $x > 0$ sao cho $(x, x^2/p)$ nằm trên đường hypebol $y^2 = x(x - q)$.
:::

::: proof
Với $x > 0$ và $y = x^2/p$, phương trình $y^2 = x(x - q)$ trở thành $x^4/b = x^2 - qx$. Nhân với $b/x$ để được $x^3 = bx - c$, tức là $x^3 + c = bx$.
:::

Ở đây hai đường cong không nhất thiết cắt nhau. Khayyam nói: “Si elles ne se rencontrent pas, le problème est impossible” [@woepcke1851, p. 35]. Nếu chúng không gặp nhau, bài toán là không thể giải. Nếu chúng gặp nhau, chúng tiếp xúc tại một điểm hoặc cắt nhau tại hai điểm. Ông kết luận [@woepcke1851, p. 36]:

> Il est évident que cette espèce comprend différents cas, et que certains, parmi les problèmes qui dépendent de cette espèce, sont impossibles.

Nghĩa là: loại này có nhiều trường hợp khác nhau, và một vài bài toán của nó là không thể giải. Woepcke đánh giá rằng Khayyam đếm đúng các nghiệm dương của mỗi loại, trừ hai lỗi [@woepcke1851, p. xvi]. Nhưng ông không biến sự tiếp xúc của các đường cong thành một điều kiện trên các hệ số. Đôi khi ông tách các trường hợp. Về điều kiện chính xác, Woepcke nói: “C'est ce qu'il ne fait réellement pas” [@woepcke1851, p. xvii]. Mục 6.7 đưa ra điều kiện đó.

::: check chk:arab-khayyam-conics

1. Tìm $p$, $q$ và điểm $D$ của @thm:arab-khayyam cho $x^3 + 3x = 14$.
2. Với $x^3 + 11 = 12x$, kiểm tra rằng nghiệm $x = 1$ cho một điểm của đường hypebol của @prop:arab-khayyam-second.
3. Vì sao nửa đường tròn trên $BC$ không chứa điểm nào với $x > q$?
:::
