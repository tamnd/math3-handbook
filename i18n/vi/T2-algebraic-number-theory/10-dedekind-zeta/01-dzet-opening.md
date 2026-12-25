---
title: "Leibniz và một số lớp"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/01-dzet-opening.md
source_hash: "6337040b"
translator: agent
reviewed_by: ""
---

Chuỗi của Leibniz là
$$ 1 - \frac13 + \frac15 - \frac17 + \frac19 - \cdots = \frac{\pi}{4} . $$ {#eq:dzet-leibniz}
Trong mục này, ta đếm các iđêan của $\mathbb{Z}[i]$ theo hai cách. Một phép đếm thấy một đĩa, phép đếm kia thấy các số nguyên tố, và cùng nhau chúng chứng minh @eq:dzet-leibniz.

## Phép đếm thứ nhất: một đĩa

Cho $I(X)$ là số các iđêan khác không của $\mathbb{Z}[i]$ có chuẩn nhiều nhất là $X$. Mọi iđêan là iđêan chính, và $(\alpha)$ có bốn phần tử sinh $\alpha, i\alpha, -\alpha, -i\alpha$. Chuẩn của $(x + yi)$ là $x^2 + y^2$. Vậy $4I(X)$ là số các điểm của $\mathbb{Z}^2$ khác $0$ trong đĩa bán kính $\sqrt X$. Đĩa này có diện tích $\pi X$, nên ta chờ đợi rằng $I(X)$ vào khoảng $\frac{\pi}{4}X$. Với $X = 100$, phép đếm cho $79$, và $\frac{\pi}{4} \cdot 100 = 78.5\ldots$. Sai số nhiều nhất là một hằng số nhân $\sqrt X$, vì chỉ các hình vuông đơn vị nằm trên đường tròn làm nhiễu phép đếm. @thm:dzet-lattice-count làm cho điều này chính xác.

## Phép đếm thứ hai: các số nguyên tố

Cho $a_m$ là số các iđêan có chuẩn $m$ trong $\mathbb{Z}[i]$. Sự phân tích duy nhất thành các iđêan nguyên tố cho $a_{mm'} = a_ma_{m'}$ với $m$ và $m'$ nguyên tố cùng nhau. Một số nguyên tố $p \equiv 1 \pmod 4$ có hai iđêan nguyên tố có chuẩn $p$, nên $a_{p^k} = k + 1$. Một số nguyên tố $p \equiv 3 \pmod 4$ có một iđêan nguyên tố có chuẩn $p^2$, nên $a_{p^k}$ là $1$ với $k$ chẵn và $0$ với $k$ lẻ. Với $p = 2$ ta có $a_{2^k} = 1$. Cho $\chi_{-4}$ là $1$, $0$, $-1$, $0$ trên các lớp $1$, $2$, $3$, $4$ modulo $4$. Khi đó ba trường hợp là một công thức:
$$ a_m = \sum_{b \mid m} \chi_{-4}(b) . $$ {#eq:dzet-gauss-coefficients}
Cả hai vế đều có tính nhân, và với $m = p^k$ tổng là $1 + \chi_{-4}(p) + \dots + \chi_{-4}(p)^k$.

Bây giờ ta cộng theo mọi $m \leq X$. Số $b$ chia hết $\lfloor X/b \rfloor$ số trong các số $m \leq X$, nên $I(X) = \sum_{b \leq X} \chi_{-4}(b)\lfloor X/b \rfloor$. Ta tách tổng tại $\sqrt X$.

- Với $b \leq \sqrt X$ ta thay $\lfloor X/b \rfloor$ bằng $X/b$. Điều này làm tổng thay đổi nhiều nhất là $\sqrt X$.
- Với $b > \sqrt X$ ta đếm các cặp $(b, e)$ với $be \leq X$ và cố định $e$ trước. Ở đây $e < \sqrt X$. Tổng của $\chi_{-4}(b)$ trên một khoảng có giá trị tuyệt đối nhiều nhất là $1$. Vậy phần này có giá trị tuyệt đối nhiều nhất là $\sqrt X$.

Do đó $I(X) = X\sum_{b \leq \sqrt X} \chi_{-4}(b)/b + E$ với $\lvert E \rvert \leq 2\sqrt X$. Ta chia cho $X$ và cho $X$ tăng. Phép đếm thứ nhất cho giới hạn $\pi/4$, và phép đếm thứ hai cho $1 - \frac13 + \frac15 - \cdots$. Điều này chứng minh @eq:dzet-leibniz.

## Công thức chứa những gì

Số $\pi/4$ là diện tích của một đĩa chia cho số các phần tử khả nghịch. Trong một trường bậc hai ảo $K$ khác có biệt thức $d$, có thêm ba điều nữa. Dàn $\mathcal{O}_K$ có một ô với diện tích $\sqrt{\lvert d \rvert}/2$ chứ không phải $1$. Có $w$ căn của đơn vị chứ không phải $4$. Và có $h$ lớp iđêan, mỗi lớp có dàn riêng của nó. Điều này gợi ý
$$ \sum_{m=1}^{\infty} \frac{\chi_d(m)}{m} = \frac{2\pi h}{w\sqrt{\lvert d \rvert}} . $$ {#eq:dzet-imaginary}
Với $d = -4$ ta có $h = 1$ và $w = 4$, và vế phải là $\pi/4$. Hàm $\chi_d$ là đặc trưng của Chương 8 (@def:qfld-character), và nó chỉ cần sự phân rã của các số nguyên tố. Nhưng vế phải chứa số lớp.

::: example ex:dzet-two-series (Thêm hai chuỗi)
Với $d = -3$ ta có $h = 1$ và $w = 6$, nên công thức nói
$$ 1 - \frac12 + \frac14 - \frac15 + \frac17 - \frac18 + \cdots = \frac{\pi}{3\sqrt3} = 0.604\ldots . $$
Với $d = -23$ tổng của $1000$ số hạng đầu tiên $\chi_{-23}(m)/m$ là $1.96\ldots$. Vế phải là $h \cdot \pi/\sqrt{23} = 0.655\ldots \cdot h$. Số nguyên $h$ phù hợp là $3$. Vậy một tổng theo các số nguyên tố và sự phân rã của chúng tìm ra số lớp của @ex:fcls-minus-23.
:::

Trong chương này, ta chứng minh một công thức loại này cho mọi trường số, theo bốn bước.

1. Các tổng của các hệ số của một chuỗi Dirichlet xác định cực điểm của nó (@sec:dzet-series).
2. Một vật thể lớn chứa số điểm dàn vào khoảng thể tích của nó chia cho đối thể tích (@sec:dzet-counting).
3. Các iđêan của một lớp là các điểm của một dàn trong một nón (@sec:dzet-ideals).
4. Gộp lại, điều này cho cực điểm của hàm zeta của trường (@sec:dzet-formula).

::: check chk:dzet-opening
1. Tìm $I(10)$ cho $\mathbb{Z}[i]$ từ các điểm của $\mathbb{Z}^2$, và một lần nữa từ @eq:dzet-gauss-coefficients.
2. Giá trị nào được @eq:dzet-imaginary dự đoán cho $d = -8$, với $h = 1$ và $w = 2$? Viết sáu số hạng đầu tiên khác $0$ của chuỗi.
3. Vì sao tổng của $\chi_{-4}(d)$ trên một khoảng bất kỳ các số nguyên bằng $-1$, $0$ hoặc $1$?
:::
