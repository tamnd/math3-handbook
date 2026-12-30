---
title: "Các cuộc đua và diện tích"
source: content/S20-sequences-and-series/11-infinite-geometric-series/03-igs-pictures.md
source_hash: "446daf41"
translator: agent
reviewed_by: ""
---

Một chuỗi cấp số nhân vô hạn có thể mô tả một cuộc đua hoặc một diện tích. Trong mục này, hình vẽ đi trước, và chuỗi giải thích hình vẽ.

## Achilles và con rùa

Chương 10 đã kể câu chuyện của Zeno về Achilles và con rùa trong @sec:inf-zeno [@huggett2024]. Trong @ex:inf-achilles, các lượt đuổi mất $1 + 0.1 + 0.01 + \dots$ giây. @thm:igs-sum cho thời gian này ngay lập tức: $\frac{1}{1 - 0.1} = \frac{10}{9}$ s. Các bước giống như vậy dùng được cho mọi cuộc đua loại này.

::: example ex:igs-race (Mọi cuộc đua của Achilles)
Achilles chạy $v$ m mỗi giây, con rùa đi $w$ m mỗi giây với $0 < w < v$, và con rùa xuất phát ở phía trước $d$ m. Lượt đuổi thứ nhất mất $\frac{d}{v}$ s. Trong thời gian đó, con rùa đi được $\frac{dw}{v}$ m, nên lượt đuổi thứ hai mất $\frac{d}{v} \cdot \frac{w}{v}$ s. Mỗi lượt đuổi mất $\frac{w}{v}$ thời gian của lượt trước. Vậy các thời gian tạo thành một chuỗi cấp số nhân với $a = \frac{d}{v}$ và $r = \frac{w}{v} < 1$, và tổng thời gian là
$$ \frac{d/v}{1 - w/v} = \frac{d}{v - w} \text{ s}. $$
Đây là khoảng cách lúc xuất phát chia cho hiệu của hai tốc độ. Đại số cho cùng câu trả lời: $vt = d + wt$ khi $t = \frac{d}{v - w}$. Với $v = 10$, $w = 1$ và $d = 10$, thời gian là $\frac{10}{9}$ s, như trong @ex:inf-achilles.
:::

Danh sách không có điểm kết thúc của các lượt đuổi chỉ mất một thời gian hữu hạn, vì các thời gian tạo thành một chuỗi cấp số nhân có công bội nhỏ hơn 1.

## Các diện tích cộng lại

::: example ex:igs-triangle (Một phần ba của một tam giác)
Cắt một tam giác thành bốn tam giác bằng nhau bằng cách nối các trung điểm của các cạnh của nó. Tô đậm tam giác ở góc dưới bên trái, tô xám tam giác ở giữa và để trắng tam giác ở góc dưới bên phải. Cắt tam giác ở trên cùng lại theo cùng cách đó, và cứ tiếp tục mãi mãi (@fig:igs-triangle). Các phần đậm cộng lại được $\frac14 + \frac{1}{16} + \frac{1}{64} + \dots = \frac{1/4}{3/4} = \frac13$. Hình vẽ cho thấy điều này mà không cần công thức. Ở mỗi bước, các tam giác đậm, xám và trắng bằng nhau. Các tam giác ở trên cùng thu nhỏ lại thành một điểm, nên các phần đậm, xám và trắng bằng nhau, và mỗi phần bằng một phần ba của toàn bộ.
:::

::: figure fig:igs-triangle {fig=s20-igs-triangle width=0.55}
Một tam giác được cắt thành bốn phần ở mỗi bước. Ở mỗi mức, một tam giác nhỏ được tô đậm, một tam giác được tô xám, một tam giác để trắng, và tam giác ở trên cùng lại được cắt tiếp. Các phần đậm chiếm $\frac14 + \frac1{16} + \frac1{64} + \dots$ của toàn bộ.
:::

## Diện tích của một parabol

Archimedes đã tìm được diện tích giữa một parabol và một dây cung. Trong cuốn Phép cầu phương parabol, ông lấp đầy diện tích đó bằng các tam giác (@fig:igs-parabola). Ta làm điều tương tự với parabol $y = x^2$.

::: figure fig:igs-parabola {fig=s20-igs-parabola width=0.9}
Parabol $y = x^2$ và dây cung từ $x = -1$ đến $x = 1$. (a) Tam giác thứ nhất có đỉnh thứ ba nằm trên parabol tại $x = 0$, bên dưới trung điểm của dây cung. (b) Hai tam giác mới lấp đầy hai mảnh còn lại, mỗi tam giác có đỉnh thứ ba nằm bên dưới trung điểm của dây cung của nó. Diện tích của chúng là $1$ và $\frac18 + \frac18 = \frac14$.
:::

::: theorem thm:igs-parabola (Hình viên phân parabol)
Cho $p < q$, và cho $T$ là tam giác có các đỉnh nằm trên $y = x^2$ tại $x = p$, $x = \frac{p + q}{2}$ và $x = q$. Khi đó $T$ có diện tích $\frac{(q - p)^3}{8}$, và miền nằm giữa dây cung từ $(p, p^2)$ đến $(q, q^2)$ và parabol có diện tích bằng $\frac43$ diện tích của $T$, tức là $\frac{(q - p)^3}{6}$.
:::

::: proof
Đặt $w = q - p$ và $c = \frac{p + q}{2}$. Dây cung là đường thẳng $y = (p + q)x - pq$, và dây cung trừ parabol là $(x - p)(q - x)$. Tại $x = c$, giá trị này là $\frac{w^2}{4}$. Đoạn thẳng đứng này cắt $T$ thành hai tam giác, có độ rộng cộng lại bằng $w$, nên $T$ có diện tích $\frac12 \cdot \frac{w^2}{4} \cdot w = \frac{w^3}{8}$.

Miền này nằm giữa dây cung và đường thẳng $y = 2cx - c^2$, đường thẳng song song với dây cung và tiếp xúc với parabol tại $x = c$, vì $x^2 - (2cx - c^2) = (x - c)^2 \ge 0$. Vậy miền này nằm trong một hình bình hành có các cạnh thẳng đứng tại $p$ và $q$, với diện tích $w \cdot \frac{w^2}{4} = \frac{w^3}{4}$. Diện tích này gấp đôi diện tích của $T$.

Bây giờ ta lấp đầy miền từng bước một. Bước 1 đặt $T$ vào. Bước 2 đặt một tam giác cùng loại vào mỗi mảnh trong hai mảnh còn lại, với độ rộng $\frac{w}{2}$. Vậy mỗi tam giác có $\frac18$ diện tích của $T$, và hai tam giác có $\frac14$ diện tích đó. Mỗi bước tiếp theo làm tương tự. Sau $n$ bước, các tam giác có diện tích
$$ P_n = T\left(1 + \frac14 + \dots + \frac{1}{4^{n-1}}\right) = \frac43\,T\left(1 - \frac{1}{4^n}\right), $$
trong đó $T$ cũng ký hiệu diện tích của $T$. Còn lại $2^n$ mảnh, mỗi mảnh có độ rộng $\frac{w}{2^n}$, và theo hình bình hành, mỗi mảnh có diện tích không vượt quá $\frac{1}{4}\left(\frac{w}{2^n}\right)^3$. Vậy miền có diện tích $U$ với $P_n \le U \le P_n + \frac{2T}{4^n}$. Cả hai cận đều khác $\frac43 T$ không quá $\frac{4T}{3 \cdot 4^n}$, và $U$ cũng vậy. Điều này đúng với mọi $n$, và các số này trở nên nhỏ hơn mọi số dương. Vậy $U = \frac43 T = \frac{w^3}{6}$.
:::

Trong @fig:igs-parabola, dây cung đi từ $x = -1$ đến $x = 1$, nên $T$ có diện tích 1 và miền có diện tích $\frac43$. Archimedes không cộng một chuỗi không có điểm kết thúc. Mệnh đề 23 của ông là một đẳng thức hữu hạn: nếu mỗi diện tích $A, B, C, \dots, Z$ đều gấp bốn lần diện tích kế tiếp, thì $A + B + C + \dots + Z + \frac13 Z = \frac43 A$. Sau đó, Mệnh đề 24 của ông chỉ ra rằng diện tích không thể lớn hơn và cũng không thể nhỏ hơn $\frac43 A$, bằng hai lập luận phản chứng [@heath1897, pp. 249 to 252]. Số hạng $\frac13 Z$ chính là khoảng cách $\frac{ar^n}{1 - r}$ của @sec:igs-formula, với $r = \frac14$.

## Một đường cong có độ dài vô tận

::: example ex:igs-koch (Bông tuyết Koch)
Bắt đầu với một tam giác đều có cạnh $s$ và diện tích $A_0$. Ở mỗi bước, chia mỗi cạnh thành ba phần bằng nhau và dựng một tam giác đều hướng ra ngoài trên phần ở giữa (@fig:igs-koch). Mỗi cạnh trở thành bốn cạnh, mỗi cạnh dài bằng một phần ba cạnh cũ. Sau $n$ bước, có $3 \cdot 4^n$ cạnh với độ dài $\frac{s}{3^n}$, nên chu vi là $3s\left(\frac43\right)^n$. Theo @thm:gsq-size, chu vi lớn lên không có giới hạn.

Bước $n$ thêm $3 \cdot 4^{n-1}$ tam giác nhỏ, mỗi tam giác có cạnh $\frac{s}{3^n}$ nên có diện tích $\frac{A_0}{9^n}$. Diện tích mới của bước $n$ là $\frac{3 \cdot 4^{n-1}}{9^n} A_0 = \frac{A_0}{3}\left(\frac49\right)^{n-1}$. Tất cả các bước thêm vào
$$ \frac{A_0}{3}\left(1 + \frac49 + \frac{16}{81} + \dots\right) = \frac{A_0}{3} \cdot \frac{9}{5} = \frac35 A_0. $$
Vậy bông tuyết có diện tích $\frac85 A_0$, nhưng đường biên của nó không có độ dài hữu hạn.
:::

::: figure fig:igs-koch {fig=s20-igs-koch width=1}
Bốn hình đầu tiên của bông tuyết: tam giác và các hình sau một, hai và ba bước. Các chu vi là $3s$, $4s$, $\frac{16}{3}s$ và $\frac{64}{9}s$, và các diện tích là $A_0$, $\frac43 A_0$, $\frac{40}{27}A_0$ và $\frac{376}{243}A_0$.
:::

::: check chk:igs-pictures
1. Trong @ex:igs-race, cho $v = 10$, $w = 1$ và $d = 120$. Viết ba quãng đường đuổi đầu tiên. Achilles đuổi kịp con rùa ở đâu và khi nào?
2. Trong @thm:igs-parabola, tìm diện tích giữa $y = x^2$ và dây cung từ $x = 1$ đến $x = 4$.
3. Kiểm tra diện tích $\frac{40}{27}A_0$ của bông tuyết sau hai bước.
:::
