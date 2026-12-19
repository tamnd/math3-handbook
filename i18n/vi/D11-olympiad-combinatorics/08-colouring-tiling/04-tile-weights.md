---
title: "Trọng số và cách tô màu bằng số phức"
source: content/D11-olympiad-combinatorics/08-colouring-tiling/04-tile-weights.md
source_hash: "c9fc959a"
translator: agent
reviewed_by: ""
---

Một cách tô màu với $k$ màu đếm các ô của mỗi màu, và một mảnh lát cộng thêm một vào một số trong các số đếm này. Một trọng số làm cùng việc đó bằng một số duy nhất. Cho mỗi ô $c$ một số $w(c)$, và gọi trọng số của một tập ô là tổng các số của các ô trong nó.

::: proposition prop:tile-weights (Trọng số)
Cho $w$ là một trọng số trên các ô sao cho mọi mảnh lát của các hình được phép, tại mọi vị trí, có trọng số 0. Khi đó mọi bảng lát được bằng các hình này có trọng số 0.
:::

::: proof
Các mảnh lát của một cách lát rời nhau và phủ bảng, nên trọng số của bảng là tổng các trọng số của các mảnh lát của nó, và mỗi trọng số đó bằng 0.
:::

::: lean prop:tile-weights
:::

Cách tô màu bàn cờ vua là trọng số $w(x, y) = (-1)^{x + y}$, bằng $+1$ trên các ô tối và $-1$ trên các ô sáng. Một quân domino có trọng số $1 - 1 = 0$, và @prop:tile-balance là @prop:tile-weights cho trọng số này. Trọng số có thể nhận giá trị bất kỳ, kể cả giá trị phức, và một lựa chọn đúng có thể làm chứng minh ngắn lại.

## Một cách tô màu bằng số phức cho thanh

Cho $k \ge 2$, và đặt $\omega = \cos(2\pi/k) + i \sin(2\pi/k)$, một căn của đơn vị với $\omega^k = 1$ và $\omega^j \ne 1$ với $0 < j < k$. Cho ô $(x, y)$ trọng số $\omega^{x + y}$. Đây là cách tô màu $(x + y) \bmod k$ của @sec:tile-more-colours, với màu $j$ được thay bằng số $\omega^j$.

Một thanh gồm $k$ ô trên một hàng, bắt đầu tại ô $(x, y)$, có trọng số
$$ \omega^{x + y} \left( 1 + \omega + \omega^2 + \dots + \omega^{k-1} \right) = \omega^{x + y} \, \frac{\omega^k - 1}{\omega - 1} = 0, $$
và một thanh trên một cột có cùng trọng số. Bảng $a \times b$ có trọng số
$$ \sum_{y=0}^{a-1} \sum_{x=0}^{b-1} \omega^{x} \omega^{y} = \left( \sum_{x=0}^{b-1} \omega^x \right) \left( \sum_{y=0}^{a-1} \omega^y \right) = \frac{(\omega^b - 1)(\omega^a - 1)}{(\omega - 1)^2}. $$ {#eq:tile-board-weight}
Giá trị này bằng 0 khi và chỉ khi $\omega^a = 1$ hoặc $\omega^b = 1$, tức là khi $k$ chia hết $a$ hoặc $b$. Cùng với @prop:tile-weights, điều này chứng minh lại nửa khó của @thm:tile-bars, trong ba dòng. Trọng số của bảng là tích của một tổng theo các hàng và một tổng theo các cột, nên toàn bộ phép tính là hai tổng cấp số nhân. Chứng minh bằng cách đếm màu phải tìm hai màu có số ô khác nhau, còn trọng số phức tránh được việc tìm kiếm đó.

## Hình chữ nhật có một cạnh nguyên

Định lý tiếp theo rời khỏi lưới ô. Các mảnh lát bây giờ là các hình chữ nhật trong mặt phẳng có các cạnh song song với các trục, với kích thước thực bất kỳ. Một cạnh có độ dài nguyên khi độ dài của nó là một số tự nhiên.

::: theorem thm:tile-integer-side (Định lý cạnh nguyên)
Nếu một hình chữ nhật được cắt thành hữu hạn hình chữ nhật, mỗi hình có ít nhất một cạnh có độ dài nguyên, thì hình chữ nhật đó có một cạnh có độ dài nguyên.
:::

S. Wagon đã thu thập mười bốn chứng minh của định lý này năm 1987 [@wagon1987]. Chứng minh dưới đây thay lưới của bàn cờ vua bằng một lưới nửa đơn vị.

::: proof
Tô màu mặt phẳng bằng các hình vuông cạnh $\tfrac12$, như ở bên trái của @fig:tile-integer-side: hình vuông $[\tfrac i2, \tfrac{i+1}{2}] \times [\tfrac j2, \tfrac{j+1}{2}]$ có màu tối khi $i + j$ chẵn và màu sáng khi $i + j$ lẻ. Với một hình chữ nhật $R$ có các cạnh song song với các trục, gọi $D(R)$ là diện tích phần tối của nó trừ diện tích phần sáng của nó.

Đặt $g(x) = 1$ khi $\lfloor 2x \rfloor$ chẵn và $g(x) = -1$ khi nó lẻ. Vậy $g$ bằng $+1$ trên nửa đầu của mỗi khoảng đơn vị $[j, j + 1)$ và $-1$ trên nửa sau. Một điểm $(x, y)$ có màu tối khi và chỉ khi $g(x) g(y) = 1$. Với một khoảng $I$, gọi $G(I)$ là độ dài phần của $I$ nơi $g = 1$ trừ độ dài phần nơi $g = -1$. Các đường thẳng $x = \tfrac i2$ và $y = \tfrac j2$ cắt hình chữ nhật $R = I \times J$ thành các hình chữ nhật nhỏ $I_s \times J_t$, mỗi hình nằm trong một hình vuông của cách tô màu. Mỗi hình có dấu $g(I_s) g(J_t)$, với $g$ được tính tại một điểm bất kỳ bên trong, và diện tích $\lvert I_s \rvert \lvert J_t \rvert$. Vậy
$$ D(I \times J) = \sum_{s, t} g(I_s) \lvert I_s \rvert \, g(J_t) \lvert J_t \rvert = G(I) \, G(J). $$

Một khoảng có độ dài nguyên là hợp của các khoảng độ dài 1, có thể bị cắt tại một điểm. Hàm $g$ có chu kỳ 1. Khi $u$ không nguyên, cắt khoảng $[u, u + 1)$ tại số nguyên nằm bên trong nó, và dời mảnh bên trái đi 1. Hai mảnh khi đó tạo thành một khoảng độ dài 1 bắt đầu tại một số nguyên. Vậy $G([u, u + 1)) = \tfrac12 - \tfrac12 = 0$. Do đó $G(I) = 0$ khi $I$ có độ dài nguyên, và khi đó $D(R) = 0$ với mọi hình chữ nhật $R$ có một cạnh nguyên. Các mảnh lát phủ hình chữ nhật lớn và chỉ chồng lên nhau dọc theo các cạnh, vốn không có diện tích. Vậy $D$ của hình chữ nhật lớn là tổng các giá trị $D$ trên các mảnh lát, và tổng đó bằng 0.

Dời hình chữ nhật lớn sao cho góc dưới bên trái của nó là gốc tọa độ: $R = [0, A] \times [0, B]$. Phép dời biến mỗi mảnh lát thành một mảnh lát cùng kích thước, nên hình chữ nhật đã dời cũng có $D(R) = 0$. Viết $A = m + \alpha$ với $m$ nguyên và $0 \le \alpha < 1$. Khi đó $G([0, A]) = G([0, m]) + G([m, m + \alpha]) = h(\alpha)$, trong đó $h(\alpha) = \alpha$ với $\alpha \le \tfrac12$ và $h(\alpha) = 1 - \alpha$ với $\alpha \ge \tfrac12$. Giá trị $h(\alpha)$ dương với $0 < \alpha < 1$. Với $B = n + \beta$ theo cùng cách, $0 = D(R) = h(\alpha) h(\beta)$. Vậy $\alpha = 0$ hoặc $\beta = 0$, và $A$ hoặc $B$ là số nguyên.
:::

::: figure fig:tile-integer-side {fig=d11-tile-integer-side}
Bàn cờ nửa đơn vị. Trái: một hình chữ nhật $3.5 \times 3$ cắt thành sáu hình chữ nhật, mỗi hình có một cạnh có độ dài nguyên, nên mỗi hình phủ diện tích tối bằng diện tích sáng. Phải: hình chữ nhật $[0, 1.75] \times [0, 1.25]$. Dải có chiều rộng 1 và dải có chiều cao 1 cân bằng, và góc $0.75 \times 0.25$ có $\tfrac18$ diện tích tối và $\tfrac1{16}$ diện tích sáng, nên $D = h(0.75) h(0.25) = \tfrac1{16}$.
:::

Chứng minh này là một lập luận tô màu trong đó các màu được đo bằng diện tích thay vì bằng số ô. Việc chọn gốc tọa độ là quan trọng. Một hình chữ nhật không có cạnh nguyên vẫn có thể có $D = 0$ ở một vị trí khác, nên chứng minh trước hết dời hình chữ nhật lớn đến một góc của cách tô màu. Tích phân của $e^{2\pi i (x + y)}$ trên một hình chữ nhật cho một chứng minh thứ hai, phiên bản liên tục của trọng số phức ở trên (@exr:tile-integer-side-complex).

::: check chk:tile-weights
1. Tính trọng số @eq:tile-board-weight với $k = 4$, $a = 6$ và $b = 6$. Nó có bằng 0 không?
2. Tìm $D([0, 0.3] \times [0, 0.8])$ và $D([0.25, 1.25] \times [0, 0.4])$.
3. Chứng minh của @thm:tile-integer-side dời toàn bộ cách lát sao cho hình chữ nhật lớn có góc tại gốc tọa độ. Vì sao $D$ của mỗi mảnh lát đã dời vẫn bằng 0?
:::
