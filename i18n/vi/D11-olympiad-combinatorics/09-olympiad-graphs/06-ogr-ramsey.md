---
title: "Bài toán Ramsey trong các kỳ thi Olympic"
source: content/D11-olympiad-combinatorics/09-olympiad-graphs/06-ogr-ramsey.md
source_hash: "7c82a611"
translator: agent
reviewed_by: ""
---

D1 đã chứng minh bài toán bữa tiệc: mỗi cách tô màu các cạnh của $K_6$ bằng hai màu có một tam giác [[monochromatic|đơn sắc]] (@thm:r33). Nó cũng chứng minh rằng mỗi cách tô màu các cạnh của $K_{17}$ bằng ba màu có một tam giác như vậy (@prop:ram-r333). Đây là các khẳng định về [[ramsey-number|số Ramsey]], $R(3, 3) = 6$ và $R(3, 3, 3) \le 17$. Các bài toán Olympic khoác cho chúng vẻ ngoài của những lá thư, những tình bạn hay những đoạn thẳng được tô màu, rồi hỏi thêm một chút. Mục này giải ba bài toán như vậy.

## Mười bảy nhà khoa học

::: proposition prop:ogr-scientists (IMO 1964, Bài 4)
Mười bảy người viết thư cho nhau, mỗi người viết cho tất cả những người khác. Các lá thư chỉ bàn về ba chủ đề, và hai người bất kỳ chỉ viết cho nhau về một chủ đề. Khi đó có ba người viết cho nhau về cùng một chủ đề.
:::

::: proof
Lấy mọi người làm các đỉnh của $K_{17}$, và tô mỗi cạnh bằng chủ đề của hai người đó. Chọn một người $v$. 16 cạnh tại $v$ có ba màu, và $16 = 3 \cdot 5 + 1$, nên theo [[pigeonhole-principle|nguyên lý chuồng bồ câu]] có ít nhất 6 cạnh cùng một màu, chẳng hạn chủ đề thứ nhất. Gọi $A$ là một tập sáu người mà $v$ viết thư cho họ về chủ đề thứ nhất. Nếu hai người của $A$ cũng dùng chủ đề thứ nhất, họ tạo với $v$ một tam giác của chủ đề đó. Nếu không, các cạnh bên trong $A$ chỉ dùng hai chủ đề còn lại, và theo @thm:r33 sáu người của $A$ chứa một tam giác của một chủ đề.
:::

@fig:ogr-scientists cho thấy hai bước. Chứng minh là chứng minh của @prop:ram-r333, kể lại bằng lời của bài toán. Mười bảy là số nhỏ nhất thỏa mãn: Greenwood và Gleason [@greenwood1955] đã tô các cạnh của $K_{16}$ bằng ba màu mà không có tam giác đơn sắc nào.

::: figure fig:ogr-scientists {fig=d11-ogr-scientists}
Trái: một người $v$ và 16 người khác. Các màu cạnh là các chủ đề, với 6, 5 và 5 cạnh, và sáu cạnh của chủ đề thứ nhất kết thúc tại những người được khoanh tròn. Phải: sáu người được khoanh tròn. Các cạnh giữa họ dùng hai chủ đề còn lại, và một tam giác của một chủ đề xuất hiện (nét đậm).
:::

## Có bao nhiêu tam giác cùng một màu

Bài toán bữa tiệc hứa hẹn một tam giác đơn sắc trong $K_6$, và thực ra luôn có hai (@exr:ram-goodman). Cùng ý tưởng đó đếm chúng với mỗi $n$.

Tô các cạnh của $K_n$ bằng hai màu. Tại một đỉnh $v$, hai cạnh khác màu tạo thành một góc pha. Một tam giác cùng một màu không có góc pha nào. Một tam giác có hai màu có đúng hai góc pha: các cạnh của nó có các màu $x, x, y$, và hai góc nơi cạnh màu $y$ gặp một cạnh màu $x$ là góc pha.

::: proposition prop:ogr-goodman (Goodman)
Mỗi cách tô màu các cạnh của $K_n$ bằng hai màu có ít nhất
$$ \binom{n}{3} - \frac{n}{2} \left\lfloor \frac{(n - 1)^2}{4} \right\rfloor $$ {#eq:ogr-goodman}
tam giác đơn sắc.
:::

::: proof
Gọi $T$ là số tam giác có hai màu. Đếm các góc pha theo hai cách. Theo tam giác, có đúng $2T$ góc pha. Theo đỉnh, một đỉnh có $r$ cạnh màu thứ nhất và $b = n - 1 - r$ cạnh màu thứ hai có $r b$ góc pha. Với các số nguyên thỏa $r + b = n - 1$, tích $r b$ lớn nhất khi $r$ và $b$ chênh nhau nhiều nhất 1, nên $r b \le \lfloor (n - 1)^2/4 \rfloor$. Vậy
$$ 2T \le n \left\lfloor \frac{(n - 1)^2}{4} \right\rfloor , $$
và số tam giác đơn sắc là $\binom{n}{3} - T$, không nhỏ hơn cận trong @eq:ogr-goodman.
:::

Với $n = 6$, cận là $20 - 3 \cdot 6 = 2$, chính là @exr:ram-goodman. Cách tô màu ở bên phải của @fig:ogr-scientists có đúng hai tam giác đơn sắc, nên cận đạt được. Với $n = 3, 4, \dots, 9$, cận, làm tròn lên thành số nguyên, là $0, 0, 0, 2, 4, 8, 12$. Một phép tìm kiếm trên mọi cách tô màu xác nhận rằng đây là các giá trị nhỏ nhất thực sự. Goodman [@goodman1959] chứng minh rằng cận đã làm tròn là giá trị nhỏ nhất chính xác với mọi $n$. Cận xấp xỉ $\binom{n}{3}/4$, nên khoảng một phần tư số tam giác có cùng một màu, dù tô màu thế nào. @exr:ogr-goodman-sharp dựng các cách tô màu đạt cận với $n$ chẵn.

## Chín điểm trong không gian

::: proposition prop:ogr-imo1992 (IMO 1992, Bài 3)
Cho chín điểm trong không gian, không có bốn điểm nào cùng nằm trên một mặt phẳng. Mỗi cặp điểm được nối bằng một đoạn thẳng, và mỗi đoạn thẳng được tô màu đỏ hoặc xanh hoặc để không tô. Số $n$ nhỏ nhất sao cho mọi cách tô màu đúng $n$ đoạn thẳng đều có một tam giác có mọi cạnh cùng một màu là $n = 33$.
:::

Điều kiện về mặt phẳng chỉ đảm bảo rằng 36 đoạn thẳng là khác nhau, và bài toán thực chất là về $K_9$. Có hai phần: 33 đoạn thẳng được tô màu luôn cho một tam giác như vậy, và 32 đoạn thẳng được tô màu thì không nhất thiết.

::: proof
Giả sử đúng 33 đoạn thẳng được tô màu, nên đúng 3 đoạn không được tô. Với mỗi đoạn không được tô, bỏ một trong hai đầu mút của nó. Có nhiều nhất 3 điểm bị bỏ, nên còn lại ít nhất 6 điểm, và mọi đoạn thẳng giữa chúng đều được tô màu. Theo @thm:r33, chúng chứa một tam giác cùng một màu.

Với 32 đoạn thẳng, bắt đầu từ cách tô màu $K_5$ trong đó các cạnh của một ngũ giác đều có màu đỏ và các đường chéo có màu xanh. Nó không có tam giác đơn sắc nào, như D1 đã chỉ ra: mỗi lớp màu là một chu trình độ dài 5. Bây giờ chia chín điểm thành năm nhóm, $\{1, 2\}$, $\{3, 4\}$, $\{5, 6\}$, $\{7, 8\}$ và $\{9\}$, và đặt các nhóm tại năm đỉnh của ngũ giác, theo thứ tự này quanh nó. Để không tô 4 đoạn thẳng bên trong một nhóm, và cho mỗi đoạn thẳng khác màu của cạnh ngũ giác giữa hai nhóm. Cách này tô màu $36 - 4 = 32$ đoạn thẳng. Một tam giác có cả ba cạnh được tô màu có các đỉnh thuộc ba nhóm khác nhau, nên nó có các màu của một tam giác của ngũ giác, và các màu đó không giống hệt nhau.
:::

@fig:ogr-nine-points cho thấy ví dụ này.

::: figure fig:ogr-nine-points {fig=d11-ogr-nine-points}
Trái: một ngũ giác đều có các cạnh mang một màu và các đường chéo mang màu kia. Nó không có tam giác nào cùng một màu. Phải: chín điểm chia thành năm nhóm tại các đỉnh của ngũ giác. Các đoạn thẳng xám chấm chấm bên trong các nhóm không được tô, và mọi đoạn thẳng khác nhận màu của cạnh ngũ giác giữa hai nhóm của nó. Trong 36 đoạn thẳng, 32 đoạn được tô màu, và không có tam giác nào cùng một màu.
:::

Mẹo của ví dụ này thường gặp: thổi phồng mỗi đỉnh của một cách tô màu tốt thành một nhóm, và để tự do các cạnh bên trong các nhóm. Cùng mẹo đó, từ chính ngũ giác, cho thấy số 6 trong @thm:r33 không thể hạ xuống.

::: check chk:ogr-ramsey
1. Trong @prop:ogr-scientists, vì sao lấy 16 người không được? (Dùng kết quả của Greenwood và Gleason.)
2. Tính @eq:ogr-goodman với $n = 7$, và làm tròn lên.
3. Trong @prop:ogr-imo1992, vì sao 34 đoạn thẳng được tô màu cũng cho một tam giác cùng một màu?
4. Trong ví dụ với 32 đoạn thẳng, các điểm 1, 3 và 5 nằm trong ba nhóm. Tam giác 1, 3, 5 có những màu nào?
:::
