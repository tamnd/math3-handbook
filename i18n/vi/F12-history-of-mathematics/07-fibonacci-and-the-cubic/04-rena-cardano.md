---
title: Quy tắc Cardano và chứng minh của nó
source: content/F12-history-of-mathematics/07-fibonacci-and-the-cubic/04-rena-cardano.md
source_hash: "b24a4bc4"
translator: agent
reviewed_by: ""
---

Chương XI của Ars Magna phát biểu quy tắc bằng lời. Nó bắt đầu: “Deducito tertiam partem numeri rerum ad cubum, cui addes quadratum dimidij numeri aequationis, & totius accipe radicem” [@cardano1545, fol. 30r]. Hãy nâng một phần ba số các vật lên lập phương, cộng thêm bình phương của một nửa số của phương trình, và lấy căn của toàn bộ. Sau đó quy tắc cộng một nửa số đó vào căn này và trừ nó đi, và điều này cho một “Binomium cum sua Apotome”, một nhị thức và apotome của nó. Lấy căn bậc ba của nhị thức trừ đi căn bậc ba của apotome, ta được vật. Trong ví dụ, nhị thức là $\sqrt{108} + 10$ và apotome là $\sqrt{108} - 10$. Cả hai tên gọi đều đến từ Quyển X của Euclid.

Viết bằng các chữ cái của chúng ta, quy tắc nói: với $x^3 + px = q$, đặt
$$ D = \left(\frac q2\right)^2 + \left(\frac p3\right)^3, \qquad x = \sqrt[3]{\sqrt D + \frac q2} - \sqrt[3]{\sqrt D - \frac q2} . $$ {#eq:rena-rule}
Với @eq:rena-six-twenty, ta được $p/3 = 2$, $q/2 = 10$ và $D = 8 + 100 = 108$, và đó là đáp số mà Cardano in. Chương trình làm cùng bốn bước đó bằng số dấu phẩy động.

```go file=examples/F12/cubic/cubic.go region=cardano
d := math.Sqrt(q*q/4 + p*p*p/27) // square root of (q/2)^2 + (p/3)^3
u := math.Cbrt(d + q/2)          // cube root of the binomium
v := math.Cbrt(d - q/2)          // cube root of the apotome
return u - v                     // u^3 - v^3 = q and uv = p/3
```

Với $p = 6$ và $q = 20$, chương trình trả về 2 tới mười lăm chữ số thập phân.

## Định lý

Các chú thích của đoạn mã nêu tên hai sự kiện làm cho quy tắc đúng. Chúng ta phát biểu chúng cùng với tính duy nhất của nghiệm, điều mà quy tắc coi là hiển nhiên.

::: theorem thm:rena-cardano (Quy tắc Cardano) {lean="none: proved here by hand, and the plan found no Mathlib statement of the rule"}
Cho $p > 0$ và $q > 0$, và cho $D = (q/2)^2 + (p/3)^3$.

1. Phương trình $x^3 + px = q$ có đúng một nghiệm thực, và nghiệm này dương.
2. Nếu $u > 0$ và $v > 0$ thỏa mãn $u^3 - v^3 = q$ và $uv = p/3$, thì $u - v$ là nghiệm này.
3. Có đúng một cặp số dương $u, v$ thỏa mãn $u^3 - v^3 = q$ và $uv = p/3$. Cặp đó cho bởi $u^3 = \sqrt D + q/2$ và $v^3 = \sqrt D - q/2$.
:::

::: proof
Kế hoạch có ba bước. Ánh xạ $x \mapsto x^3 + px$ tăng, nên nó nhận giá trị $q$ một lần. Một đồng nhất thức chỉ ra rằng $u - v$ là một nghiệm. Cuối cùng, $u^3$ và $-v^3$ là các nghiệm của một phương trình bậc hai.

Với phần 1, cho $g(x) = x^3 + px$. Với $x < y$,
$$ g(y) - g(x) = (y - x)\left(y^2 + xy + x^2 + p\right), \qquad y^2 + xy + x^2 = \left(y + \frac x2\right)^2 + \frac{3x^2}{4} \ge 0 . $$
Vì $p > 0$, thừa số thứ hai dương, nên $g(y) > g(x)$. Do đó $g$ tăng ngặt và nhận giá trị $q$ nhiều nhất một lần. Cho $s = \sqrt[3]{q}$. Khi đó $g(0) = 0 < q$ và $g(s) = q + ps > q$. Theo @thm:intermediate-value, có một nghiệm nằm giữa 0 và $s$. Với $x \le 0$ ta có $g(x) \le g(0) = 0 < q$, nên nghiệm dương.

Với phần 2, khai triển lập phương:
$$ (u - v)^3 + 3uv(u - v) = u^3 - 3u^2v + 3uv^2 - v^3 + 3u^2v - 3uv^2 = u^3 - v^3 . $$ {#eq:rena-identity}
Với $x = u - v$, $uv = p/3$ và $u^3 - v^3 = q$, đẳng thức này thành $x^3 + px = q$. Theo phần 1, $u - v$ là nghiệm duy nhất.

Với phần 3, cho $U = \sqrt D + q/2$ và $V = \sqrt D - q/2$. Vì $D > (q/2)^2$, ta có $\sqrt D > q/2$, nên $U > V > 0$. Bây giờ $U - V = q$, và $UV = D - (q/2)^2 = (p/3)^3$. Cho $u$ và $v$ là các căn bậc ba thực dương của $U$ và $V$. Khi đó $u^3 - v^3 = q$ và $(uv)^3 = (p/3)^3$. Hai số dương có cùng lập phương thì bằng nhau, nên $uv = p/3$. Điều này cho một cặp. Về tính duy nhất, cho $u, v > 0$ là một cặp bất kỳ. Các số $u^3$ và $-v^3$ có tổng $q$ và tích $-(p/3)^3$. Vậy chúng là các nghiệm của $T^2 - qT - (p/3)^3 = 0$, và các nghiệm này là $q/2 \pm \sqrt D$. Nghiệm $u^3$ dương và $-v^3$ âm, nên $u^3 = \sqrt D + q/2$ và $-v^3 = q/2 - \sqrt D$.
:::

Chứng minh không dùng độ lớn của $D$ theo cách nào khác. Vậy quy tắc luôn đúng cho lập phương và các vật bằng một số, và căn bậc hai luôn được lấy từ một số dương. Trường hợp của @sec:rena-imaginary, trong đó $D < 0$, cần một loại phương trình bậc ba khác.

## Phép cắt hình lập phương

Cardano chứng minh quy tắc ở các tờ 29v và 30r cho $x^3 + 6x = 20$. Ông lấy hai hình lập phương trên các cạnh $AC$ và $CK$ có hiệu bằng 20. Tích của $AC$ và $CK$ là 2, một phần ba số các vật. Ông cắt từ $AC$ một đoạn $CB$ bằng $CK$ và khẳng định rằng phần còn lại $AB$ là vật. Hình vẽ của ông là một hình vuông bị các đường thẳng cắt. Lời của ông hoàn chỉnh “corpora D A, D C, D E D F”, các khối dựng trên các phần của nó, theo chương VI [@cardano1545, fol. 29v]. Viết bằng các chữ cái của chúng ta, $AC = u$, $CB = v$ và $AB = x$. Chúng ta đưa ra cùng lập luận đó với một hình lập phương đặc. Bombelli cắt một hình lập phương theo cùng cách đó cho lập phương bằng các vật và một số. Ông cắt hình lập phương a.b.c.e “in otto pezzi, de i quali due saranno cubi”, thành tám mảnh, trong đó hai mảnh sẽ là hình lập phương [@bombelli1572, p. 295].

Lấy một hình lập phương cạnh $u$ và một đỉnh $O$ của nó. Trên mỗi cạnh trong ba cạnh tại $O$, đánh dấu điểm cách $O$ một khoảng $x = u - v$. Ba mặt phẳng đi qua các điểm này, mỗi mặt phẳng song song với một mặt của hình lập phương, cắt hình lập phương thành tám hình hộp. @fig:rena-cube cho thấy chúng. Mỗi cạnh của một hình hộp là $x$ hoặc $v$, nên các hình hộp thuộc bốn loại:

1. một hình lập phương cạnh $x$, ở đỉnh $O$;
2. một hình lập phương cạnh $v$, ở đỉnh đối diện;
3. ba hình hộp có các cạnh $x$, $x$ và $v$;
4. ba hình hộp có các cạnh $x$, $v$ và $v$.

::: figure fig:rena-cube {fig=f12-rena-cube width=0.7}
Hình lập phương cạnh $u = x + v$ được cắt thành tám hình hộp, với $x = 2$ và $v = \sqrt 3 - 1$, các số của @eq:rena-six-twenty. Hình lập phương sẫm màu có cạnh $x$, và hình lập phương nhỏ ở đỉnh xa có cạnh $v$. Ba hình hộp có các cạnh $x, x, v$ và ba hình hộp có các cạnh $x, v, v$. Hình do chúng tôi tự vẽ.
:::

Các thể tích cộng lại thành toàn bộ hình lập phương: $u^3 = x^3 + 3x^2v + 3xv^2 + v^3$. Bỏ hình lập phương nhỏ đi. Sáu hình hộp còn lại có thể tích $3xv(x + v) = 3uv\,x$, nên $u^3 - v^3 = x^3 + 3uv\,x$. Đây là @eq:rena-identity đọc như các thể tích. Nếu hai hình lập phương có hiệu bằng $q$ và tích $uv$ bằng $p/3$, thì cạnh $x$ thỏa mãn $x^3 + px = q$. @fig:rena-cube-flat trải tám hình hộp ra thành hai lớp, để bạn có thể đọc từng thể tích.

::: figure fig:rena-cube-flat {fig=f12-rena-cube-flat width=0.95}
Hình lập phương của @fig:rena-cube thành hai lớp. Lớp trước có độ sâu $x$, và lớp sau có độ sâu $v$. Mỗi lớp là một hình vuông cạnh $u$, được cắt tại $x$ và $v$. Số trong mỗi ô là thể tích của hình hộp tương ứng với $x = 2$ và $v = \sqrt 3 - 1$.
:::

Với @eq:rena-six-twenty, các số là $x^3 = 8$, $x^2v = 2.9282032303$, $xv^2 = 1.0717967697$ và $v^3 = 0.3923048454$. Sáu hình hộp có thể tích $12 = 6x$, và toàn bộ hình lập phương có thể tích $20.3923048454 = 10 + \sqrt{108}$.

## Phương trình bậc ba tổng quát

Một phương trình bậc ba $x^3 + ax^2 + bx + c = 0$ mất số hạng bình phương dưới phép tịnh tiến $x = y - a/3$ (@prop:rrt-depress). Mục 7.2 đã làm điều này cho Flos. Sau đó S17 chứng minh quy tắc cho $t^3 + pt + q = 0$ với mọi $p, q$ thực và $D \ge 0$ (@thm:rrt-cardano), và nó giải ví dụ của chúng ta trong @ex:rrt-cardano-example. Số $q$ của nó đứng ở vế trái của phương trình, nên nó là $-q$ của chúng ta. A5 cho cả ba nghiệm trên $\mathbb{C}$ với mọi $p$ và $q$ (@prop:kumm-cardano), bằng các căn bậc ba của đơn vị, và biến chúng thành các bước (@alg:kumm-cardano).

*Phát biểu lại mất đi những gì.* Với Cardano, một hệ số đếm các vật hoặc các bình phương, và một số đếm thì dương. Vậy $x^3 + px = q$ và $x^3 = px + q$ là hai bài toán khác nhau, và mỗi bài toán có chương riêng của nó. Bảng mục lục của Ars Magna liệt kê mười ba chương cho các phương trình bậc ba có một lập phương, một số và ít nhất một số hạng nữa [@cardano1545, fol. 2r and 2v]. Bảng dưới đây cho loại của mỗi chương theo thứ tự của Cardano, cùng với tờ ghi trong bảng mục lục.

| Chương | Loại | Tờ |
| --- | --- | --- |
| XI | lập phương và các vật bằng một số | 29 |
| XII | lập phương bằng các vật và một số | 31 |
| XIII | lập phương và một số bằng các vật | 31 |
| XIIII | lập phương bằng các bình phương và một số | 33 |
| XV | lập phương và các bình phương bằng một số | 33 |
| XVI | lập phương và một số bằng các bình phương | 35 |
| XVII | lập phương, các bình phương và các vật bằng một số | 35 |
| XVIII | lập phương và các vật bằng các bình phương và một số | 37 |
| XIX | lập phương và các bình phương bằng các vật và một số | 41 |
| XX | lập phương bằng các bình phương, các vật và một số | 41 |
| XXI | lập phương và một số bằng các bình phương và các vật | 42 |
| XXII | lập phương, các vật và một số bằng các bình phương | 43 |
| XXIII | lập phương, các bình phương và một số bằng các vật | 44 |

Con số này không phải là ngẫu nhiên. Đặt lập phương ở vế trái. Số phải có mặt, nếu không thì có thể chia cho $x$, và các bình phương hoặc các vật phải có mặt, nếu không thì một căn bậc ba giải được phương trình. Các bình phương và các vật, mỗi loại hoặc vắng mặt, hoặc ở vế trái, hoặc ở vế phải. Khi số ở vế phải, điều này cho $3 \cdot 3 - 1 = 8$ loại. Khi số ở vế trái, các bình phương hoặc các vật phải đứng ở vế phải, và điều này cho $9 - 4 = 5$ loại. Hàm CompoundTypes trong examples/F12/cubic lập ra cùng danh sách mười ba loại đó.

Công thức hiện đại là một dòng cho tất cả các loại, sau phép tịnh tiến. Nó che giấu ba điều mà các chương của Cardano cho thấy. Các chứng minh của ông nói về độ dài, diện tích và khối, nên chúng chỉ đúng cho các số dương. Mỗi loại cần hình vẽ riêng của nó. Và phần 1 không đúng cho một số loại. Chương XIII có $x^3 + q = px$, và $x^3 + 3 = 4x$ có hai nghiệm dương $1$ và $(\sqrt{13} - 1)/2$.

::: check chk:rena-cardano

1. Áp dụng quy tắc cho $x^3 + 3x = 4$. Chỉ ra rằng $u = (1 + \sqrt 5)/2$, và rằng quy tắc cho $x = 1$.
2. Vì sao phần 3 của @thm:rena-cardano không đúng khi $p < 0$?
3. Chương nào của Ars Magna có phương trình bậc ba $x^3 = 15x + 4$?
:::
