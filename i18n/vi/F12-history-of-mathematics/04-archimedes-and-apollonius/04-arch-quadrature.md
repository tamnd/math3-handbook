---
title: Phép cầu phương parabol
source: content/F12-history-of-mathematics/04-archimedes-and-apollonius/04-arch-quadrature.md
source_hash: "de578155"
translator: agent
reviewed_by: ""
---

Quadrature of the Parabola là một bức thư gửi Dositheus. Lời tựa của nó nêu tên giả thiết duy nhất ngoài Euclid mà chứng minh cần. Archimedes phát biểu nó như một bổ đề [@heath1897, p. 234]:

> “rằng phần vượt mà diện tích lớn hơn trong (hai) diện tích không bằng nhau vượt diện tích nhỏ hơn, khi được cộng vào chính nó, có thể được làm cho vượt quá mọi diện tích hữu hạn cho trước.”

Archimedes nói thêm rằng các nhà hình học trước ông đã dùng bổ đề này để chứng minh rằng các hình tròn tỉ lệ với các hình vuông dựng trên đường kính của chúng, và rằng một hình chóp bằng một phần ba hình lăng trụ của nó. Theo cách nói hiện đại, đó là [[archimedes-axiom|tiên đề Archimedes]] (@def:hax-archimedes), tiên đề mà @lem:eucl-x1 đã dùng trong Chương 3.

Archimedes đưa ra kết quả hai lần. Mệnh đề 17 tìm ra nó bằng cơ học: “diện tích của mọi mảnh parabol bằng bốn phần ba tam giác có cùng đáy với mảnh và có chiều cao bằng nó” (p. 246). Mệnh đề 24 chứng minh lại nó bằng hình học (pp. 251-252). Mục này theo chứng minh bằng hình học. @sec:arch-method trình bày một lập luận cơ học, lập luận của Method.

## Một tổng hữu hạn

Mệnh đề 23 lấy các diện tích $A, B, C, \ldots, Z$, mỗi diện tích bằng bốn lần diện tích tiếp theo. Nó nói rằng tổng của chúng cộng với một phần ba diện tích cuối cùng bằng bốn phần ba diện tích đầu tiên (p. 249). Theo ký hiệu hiện đại:

::: proposition prop:arch-finite-sum (Quadrature of the Parabola, Mệnh đề 23) {lean="none: an identity of finite sums of rational numbers, which the text proves by induction"}
Với mọi số thực $a$ và mọi $n \ge 0$,
$$ \sum_{k=0}^{n} \frac{a}{4^k} + \frac13 \cdot \frac{a}{4^n} = \frac43\, a. $$ {#eq:arch-finite-sum}
:::

::: proof
Với $n = 0$, vế trái bằng $a + a/3 = 4a/3$. Đặt $t = a/4^n$. Bước từ $n$ sang $n + 1$ thay số hạng $t/3$ bằng $t/4 + t/12$, và hai số này bằng nhau. Vậy vế trái không đổi theo $n$.
:::

Archimedes lập luận theo cùng một tinh thần (p. 250). Ông đặt $b = B/3$, $c = C/3$, và cứ thế. Khi đó $B + b = A/3$, $C + c = B/3$, và cứ thế, vì mỗi diện tích bằng bốn lần diện tích tiếp theo. Ông cộng các đẳng thức này và giản ước các số hạng chung.

## Mảnh parabol

@fig:arch-parabola-segment cho thấy phép dựng. Nội tiếp tam giác $QPq$ của @sec:arch-opening trong mảnh parabol. Hai phần còn lại của mảnh lại là các mảnh, trên các dây cung $QP$ và $Pq$. Nội tiếp một tam giác trong mỗi mảnh đó, và tiếp tục. Chứng minh cần ba sự kiện. Ta chứng minh chúng cho $y = x^2$, rồi chuyển sang mọi parabol.

1. Tam giác trên dây cung ứng với $[a, b]$ có diện tích $T = (b - a)^3/8$. Đây là phép tính của @sec:arch-opening.
2. Hai tam giác của bước tiếp theo có tổng diện tích $T/4$. Mỗi tam giác có một dây cung với bề rộng $(b - a)/2$, nên theo sự kiện 1, mỗi tam giác có diện tích $T/8$.
3. Tam giác lớn hơn một nửa mảnh của nó. Parabol nằm phía trên tiếp tuyến của nó tại $P$, vì $x^2 - (2mx - m^2) = (x - m)^2$. Vậy mảnh nằm bên trong hình bình hành giữa dây cung và tiếp tuyến này, ứng với $[a, b]$. Cạnh thẳng đứng của hình bình hành bằng $(b - a)^2/4$, nên diện tích của nó bằng $(b - a)^3/4 = 2T$. Parabol chỉ chạm tiếp tuyến tại $P$, nên mảnh có diện tích nhỏ hơn $2T$.

::: theorem thm:arch-parabola (Quadrature of the Parabola, Mệnh đề 24) {lean="none: the theorem compares an area with an area by two contradictions, and its modern form is an integral"}
Gọi $S$ là diện tích của một mảnh parabol, và gọi $T$ là diện tích của tam giác có cùng đáy và cùng chiều cao. Khi đó $S = \frac43 T$.
:::

::: proof
Trước hết cho parabol là $y = x^2$. Sau $k$ vòng của phép dựng, đa giác nội tiếp có diện tích
$$ \Pi_k = T\Big(1 + \frac14 + \cdots + \frac{1}{4^k}\Big) = \frac43 T - \frac13 \cdot \frac{T}{4^k}, $$
theo sự kiện 2 và @prop:arch-finite-sum. Đặt $K = \frac43 T$; khi đó $\Pi_k < K$ với mọi $k$. Gọi $R_k = S - \Pi_k$ là tổng các mảnh nhỏ còn lại sau vòng $k$. Vòng $k + 1$ lấy đi từ mỗi mảnh đó tam giác của nó, và theo sự kiện 3, tam giác này lớn hơn một nửa mảnh. Vậy $2R_{k+1} < R_k$.

Giả sử $S > K$. Theo @lem:eucl-x1, có một $k$ với $R_k < S - K$. Khi đó $\Pi_k > K$, điều này không thể xảy ra.

Giả sử $S < K$. Các số $a_k = T/(3 \cdot 4^k)$ thỏa mãn $2a_{k+1} < a_k$, nên @lem:eucl-x1 cho một $k$ với $a_k < K - S$. Khi đó $\Pi_k > S$. Nhưng đa giác nằm bên trong mảnh, nên $\Pi_k < S$. Điều này cũng không thể xảy ra, nên $S = K$.

Bây giờ cho parabol là một parabol bất kỳ. Một phép quay và một phép tịnh tiến đưa nó về $y = cx^2$ với $c > 0$. Ánh xạ $(x, y) \mapsto (x, y/c)$ đưa parabol này về $y = x^2$ và nhân mọi diện tích với $1/c$. Các ánh xạ này đưa dây cung thành dây cung và tiếp tuyến thành tiếp tuyến, và chúng giữ các đường thẳng song song là song song. Vậy chúng đưa đỉnh của mảnh, nơi tiếp tuyến song song với dây cung, thành đỉnh của mảnh ảnh, và đưa tam giác thành tam giác. Tỉ số $S/T$ không đổi, nên $S = \frac43 T$ với mọi parabol.
:::

::: example ex:arch-segment-unit (Mảnh nằm dưới $y = 1$)
Với $y = x^2$ và dây cung trên $y = 1$, ta có $T = 1$ và $K = 4/3$. Các đa giác có diện tích $\Pi_0 = 1$, $\Pi_1 = 1.25$ và $\Pi_2 = 1.3125$. Phần còn lại là $1/3$, $1/12$ và $1/48$, và mỗi phần còn lại bằng một phần tư phần trước nó. Chương trình trong examples/F12/archimedes tính các đa giác bằng các tổng hữu hạn và so sánh chúng với tích phân.
:::

## Phát biểu lại làm mất gì

Một người đọc hiện đại viết chuỗi $\sum_{k \ge 0} T/4^k$ và tính tổng của nó bằng [[geometric-series|chuỗi hình học]] với công bội $1/4$ (@prop:ser-geometric): $T/(1 - 1/4) = \frac43 T$. Archimedes không viết tổng vô hạn nào. Mệnh đề 23 là một đẳng thức hữu hạn, với phần dư $\frac13 Z$ được viết ra. Chứng minh không cần giới hạn, và không cần một số thực $S$ được định nghĩa như một giới hạn. Nó chỉ cần rằng đa giác nhỏ hơn $K$ một lượng đã biết, và cần tiên đề của lời tựa.

Chuỗi cũng thêm vào một điều. Nó phát biểu rằng các đa giác tiến tới mảnh, và nó cho giá trị ngay lập tức. Nhưng nó che đi hai trường hợp mà Archimedes chứng minh, và nó giả thiết rằng diện tích của mảnh là một số thực. Với Archimedes, mảnh là một đại lượng, được cho cùng với hình vẽ, và câu hỏi chỉ là nó bằng đại lượng nào khác.

::: check chk:arch-quadrature

1. Kiểm tra @eq:arch-finite-sum với $a = 48$ và $n = 2$.
2. Trong chứng minh của @thm:arch-parabola, sự kiện 3 được dùng ở đâu, và sự kiện 2 được dùng ở đâu?
3. Vì sao trường hợp thứ hai cần đa giác nằm bên trong mảnh?
:::
