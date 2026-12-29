---
title: "Vòng quẩn Condorcet"
source: content/D9-boolean-functions/04-noise-stability/04-nstb-condorcet.md
source_hash: "b78f4c02"
translator: agent
reviewed_by: ""
---

Bây giờ có ba ứng viên $a$, $b$ và $c$, và mỗi người bỏ phiếu xếp hạng họ. Một thứ tự xếp hạng như $a > b > c$ đặt $a$ thứ nhất và $c$ cuối cùng. Có sáu thứ tự xếp hạng. Năm 1785, Condorcet đề xuất cho các ứng viên gặp nhau theo từng cặp: với mỗi cặp, ứng viên được nhiều người bỏ phiếu xếp cao hơn sẽ thắng. Ông cũng thấy rằng ba kết quả theo cặp có thể quay vòng thành một vòng quẩn.

::: definition def:nstb-election (Cuộc bầu cử có ba ứng viên) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $n \ge 1$. Một *bộ phiếu* gán cho mỗi người trong $n$ người bỏ phiếu một trong sáu thứ tự xếp hạng của $a$, $b$ và $c$. Nó cho ba *phiếu theo cặp* $x, y, z \in \{-1, 1\}^n$:

1. $x_i = -1$ nếu người bỏ phiếu $i$ xếp $a$ trên $b$, và $x_i = 1$ trong trường hợp còn lại;
2. $y_i = -1$ nếu người bỏ phiếu $i$ xếp $b$ trên $c$, và $y_i = 1$ trong trường hợp còn lại;
3. $z_i = -1$ nếu người bỏ phiếu $i$ xếp $c$ trên $a$, và $z_i = 1$ trong trường hợp còn lại.

Ba hàm $f, g, h \colon \{-1, 1\}^n \to \{-1, 1\}$ quyết định các cặp: $f(x) = -1$ nghĩa là xã hội xếp $a$ trên $b$, và theo cùng cách đó $g(y)$ quyết định giữa $b$ và $c$, còn $h(z)$ quyết định giữa $c$ và $a$. Kết quả là *hợp lý* nếu nó là một thứ tự xếp hạng. Nếu $f(x) = g(y) = h(z)$, kết quả là một vòng quẩn, và ta gọi nó là một **nghịch lý Condorcet**.
:::

Vậy $-1$ là “đúng” với các mệnh đề “$a$ thắng $b$”, “$b$ thắng $c$” và “$c$ thắng $a$”. Nếu cả ba đều đúng, ta được vòng quẩn $a > b > c > a$, và nếu cả ba đều sai, ta được vòng quẩn $b > a$, $c > b$, $a > c$. Mỗi bộ ba kết quả khác sắp thứ tự ba ứng viên. Thứ tự xếp hạng của riêng mỗi người bỏ phiếu không phải là một vòng quẩn. Vậy sáu thứ tự xếp hạng là sáu bộ ba $(x_i, y_i, z_i)$ có các phần tử *không đồng thời bằng nhau*, và mỗi bộ ba như vậy đến từ một thứ tự xếp hạng. @fig:nstb-nae vẽ chúng như sáu đỉnh của hình lập phương $\{-1, 1\}^3$.

::: figure fig:nstb-nae {fig=d9-nstb-nae width=0.6}
Hình lập phương $\{-1, 1\}^3$ của các bộ ba $(x_i, y_i, z_i)$. Mỗi đỉnh trong sáu đỉnh có nhãn là một thứ tự xếp hạng của $a$, $b$ và $c$. Hai đỉnh rỗng $(-1, -1, -1)$ và $(1, 1, 1)$ là hai vòng quẩn. Mỗi cạnh đi ra từ một đỉnh rỗng đi tới một thứ tự xếp hạng. Tọa độ $x_i$ tăng sang phải, $y_i$ tăng lên trên và $z_i$ tăng vào trong trang giấy.
:::

::: example ex:nstb-three-voters (Ba người bỏ phiếu với một vòng quẩn)
Người bỏ phiếu 1 có thứ tự xếp hạng $a > b > c$, người bỏ phiếu 2 có $b > c > a$ và người bỏ phiếu 3 có $c > a > b$. Cho $f = g = h = \mathrm{Maj}_3$. Người bỏ phiếu 1 và 3 xếp $a$ trên $b$, người bỏ phiếu 1 và 2 xếp $b$ trên $c$, và người bỏ phiếu 2 và 3 xếp $c$ trên $a$. Vậy $x = (-1, 1, -1)$, $y = (-1, -1, 1)$, $z = (1, -1, -1)$, và mỗi hàm đa số đều bằng $-1$. Mỗi cặp được quyết định với tỉ số $2 : 1$, và kết quả là vòng quẩn của @fig:nstb-circle.

Một chương trình đếm các bộ phiếu của ba người bỏ phiếu: $12$ trong $6^3 = 216$ bộ phiếu cho một vòng quẩn dưới hàm đa số, tức là tỉ lệ $\frac{1}{18}$. Lấy vòng quẩn $a > b$, $b > c$, $c > a$. Một người bỏ phiếu đồng ý với nhiều nhất hai trong ba kết quả này, và mỗi kết quả cần hai người bỏ phiếu. Vậy mỗi người bỏ phiếu đồng ý với đúng hai kết quả, và có một trong các thứ tự xếp hạng $a > b > c$, $b > c > a$ và $c > a > b$. Mỗi kết quả có đúng hai người bỏ phiếu, nên ba người bỏ phiếu có ba thứ tự xếp hạng khác nhau. Vòng quẩn kia dùng ba hoán vị vòng quanh của $a > c > b$ theo cùng cách đó. Có $3! = 6$ cách gán mỗi bộ ba hoán vị vòng quanh cho ba người bỏ phiếu, nên có $2 \cdot 6 = 12$ bộ phiếu.
:::

::: figure fig:nstb-circle {fig=d9-nstb-circle width=0.85}
Ba thứ tự xếp hạng của @ex:nstb-three-voters, và ba kết quả theo cặp. Mỗi mũi tên đi từ người thắng tới người thua, và mỗi cặp được quyết định với tỉ số $2 : 1$. Các mũi tên quay vòng thành một vòng quẩn, nên không có thứ tự xếp hạng nào đồng ý với cả ba kết quả.
:::

Bây giờ ta cho mỗi người bỏ phiếu chọn một thứ tự xếp hạng một cách ngẫu nhiên. Trong *mô hình văn hóa vô tư*, $n$ thứ tự xếp hạng là độc lập và có phân phối đều trên sáu thứ tự xếp hạng. Năm 2002, Kalai nhận thấy rằng một độ ổn định với nhiễu cho xác suất của một kết quả hợp lý.

::: theorem thm:nstb-kalai (Công thức Kalai) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ quyết định cả ba cặp, tức là $g = h = f$. Trong mô hình văn hóa vô tư, kết quả là hợp lý với xác suất
$$ \Pr[\text{hợp lý}] = \frac{3}{4} - \frac{3}{4} \operatorname{Stab}_{-1/3}[f] . $$ {#eq:nstb-kalai}
:::

::: proof
Với $a, b, c \in \{-1, 1\}$, hàm $\mathrm{NAE}(a, b, c) = \frac{3}{4} - \frac{1}{4}(a b + b c + c a)$ bằng $0$ nếu $a = b = c$, vì khi đó tổng bằng $3$. Trong trường hợp còn lại, hai trong ba số bằng nhau và số thứ ba khác chúng, nên tổng bằng $1 - 1 - 1 = -1$ và $\mathrm{NAE} = 1$. Vậy
$$ \begin{aligned} \Pr[\text{hợp lý}] &= \mathbb{E}[\mathrm{NAE}(f(x), f(y), f(z))] \\ &= \frac{3}{4} - \frac{1}{4} \big( \mathbb{E}[f(x) f(y)] + \mathbb{E}[f(y) f(z)] + \mathbb{E}[f(z) f(x)] \big) . \end{aligned} $$
Bây giờ ta tìm phân phối của cặp $(x, y)$. Các bộ ba $(x_i, y_i, z_i)$ của những người bỏ phiếu khác nhau là độc lập, và mỗi bộ ba có phân phối đều trên sáu bộ ba có các phần tử không đồng thời bằng nhau. Nếu $x_i = y_i = a$, thì $z_i = -a$, nên đúng một trong sáu bộ ba có các giá trị này và $\Pr[x_i = y_i = a] = \frac{1}{6}$. Nếu $x_i = a$ và $y_i = -a$, cả hai giá trị của $z_i$ đều cho một bộ ba có các phần tử không đồng thời bằng nhau, nên $\Pr[x_i = a, y_i = -a] = \frac{2}{6}$. Đây là các số $\frac{1 + \rho a b}{4}$ của @eq:nstb-correlated với $\rho = -\frac{1}{3}$. Vậy $(x, y)$ là một cặp đầu vào tương quan với hệ số $-\frac{1}{3}$, và $\mathbb{E}[f(x) f(y)] = \operatorname{Stab}_{-1/3}[f]$. Sáu bộ ba không thay đổi dưới phép hoán vị vòng quanh $(x_i, y_i, z_i) \mapsto (y_i, z_i, x_i)$, nên các cặp $(y, z)$ và $(z, x)$ có cùng phân phối đó. Ba trung bình bằng nhau, và ta được @eq:nstb-kalai.
:::

Với một hàm độc tài $f = x_1$, @eq:nstb-kalai cho $\frac{3}{4} + \frac{3}{4} \cdot \frac{1}{3} = 1$: xã hội chép lại thứ tự xếp hạng của người bỏ phiếu 1, và thứ tự này không bao giờ là một vòng quẩn. Với $\mathrm{Maj}_3$, @ex:nstb-majority-three cho $\operatorname{Stab}_{-1/3} = \frac{3}{4} (-\frac{1}{3}) + \frac{1}{4} (-\frac{1}{27}) = -\frac{7}{27}$, nên xác suất là $\frac{3}{4} + \frac{7}{36} = \frac{17}{18}$. Kết quả này khớp với phép đếm của @ex:nstb-three-voters.

::: corollary cor:nstb-guilbaud (Số Guilbaud) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $f = g = h = \mathrm{Maj}_n$ với $n$ lẻ. Trong mô hình văn hóa vô tư, khi $n \to \infty$,
$$ \Pr[\text{hợp lý}] \to \frac{3}{4} + \frac{3}{2\pi} \arcsin \frac{1}{3} = 0.91226 \ldots $$ {#eq:nstb-guilbaud}
:::

::: proof
Theo @eq:nstb-kalai và phần 1 của @thm:nstb-majority tại $\rho = -\frac{1}{3}$, xác suất này dần tới $\frac{3}{4} - \frac{3}{4} \cdot \frac{2}{\pi} \arcsin(-\frac{1}{3})$. Hàm $\arcsin$ là hàm lẻ, nên ta được @eq:nstb-guilbaud.
:::

Một chương trình tính @eq:nstb-kalai từ các trọng lượng của hàm đa số. Với $n = 1$, $3$ và $5$, nó còn đếm tất cả $6^n$ bộ phiếu, và hai phương pháp cho cùng kết quả.

| $n$ | $\Pr[\text{hợp lý}]$ | Số thập phân |
| --- | --- | --- |
| $3$ | $\frac{17}{18}$ | $0.94444$ |
| $5$ | $\frac{67}{72}$ | $0.93056$ |
| $7$ | $\frac{10789}{11664}$ | $0.92498$ |
| $9$ | $\frac{774323}{839808}$ | $0.92202$ |
| giới hạn | $\frac{3}{4} + \frac{3}{2\pi} \arcsin \frac{1}{3}$ | $0.91226$ |

Vậy với nhiều người bỏ phiếu và hàm đa số, một vòng quẩn xuất hiện trong gần 9 phần trăm số cuộc bầu cử. Đây là một mô hình, và thứ tự xếp hạng của những người bỏ phiếu thật không có phân phối đều. Trong @exr:nstb-culture, bạn tìm một phân phối của các thứ tự xếp hạng mà dưới nó mọi quy tắc lẻ đều không cho vòng quẩn nào.

::: check chk:nstb-condorcet

1. Thứ tự xếp hạng nào cho bộ ba $(1, -1, 1)$?
2. Tìm $\Pr[\text{hợp lý}]$ khi $f = g = h$ là hàm chẵn lẻ $\chi_{[3]}$.
3. Vì sao $\mathbb{E}[x_i y_i] = -\frac{1}{3}$ là số âm? Hãy nêu một lý do bằng lời.
:::
