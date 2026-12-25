---
title: Các biến thể
source: content/F5-computability/02-turing-machines/04-turm-variants.md
source_hash: "8dee05c8"
translator: agent
reviewed_by: ""
---

Định nghĩa của @sec:turm-machine đã đưa ra các lựa chọn: một băng, vô hạn theo cả hai hướng, một đầu đọc, một bảng chữ cái hữu hạn bất kỳ. Các lựa chọn khác cho các máy khác, và mục này chỉ ra rằng chúng tính cùng các hàm. Một băng có một đầu bên trái, hai ký hiệu, hay nhiều băng chỉ thay đổi số bước, và thay đổi một lượng mà ta chặn được. Cận cho trường hợp nhiều băng là một bình phương, và Chương 14 dùng nó.

## Băng có một đầu

Máy của D12 (@def:npc-turing-machine) có một băng với các ô $0, 1, 2, \dots$, và một bước sang trái tại ô $0$ giữ đầu đọc ở ô $0$. Gọi một máy của @def:turm-machine với một băng như vậy là một *máy một chiều*. Các lần chạy của nó được định nghĩa như trong @def:turm-configuration, với $i - 1$ được thay bằng $\max(i - 1, 0)$ cho một bước sang trái.

::: theorem thm:turm-one-way (Băng một chiều và băng hai chiều) {lean="none: chứng minh dựng một phép mô phỏng máy này bằng máy khác, và chứng minh này dài"}
1. Với mọi máy một chiều $M$, có một máy $M'$ với một băng hai chiều sao cho, trên mọi đầu vào, $M'$ dừng đúng khi $M$ dừng. Khi đó nó có cùng băng trên các ô $0, 1, 2, \dots$, một dấu $\triangleright$ trên ô $-1$, và các ký hiệu trống trên các ô $-2, -3, \dots$. Nếu $M$ dừng sau $t$ bước, thì $M'$ dừng sau nhiều nhất $2t + 2$ bước.
2. Với mọi máy $M$ với một băng hai chiều, có một máy một chiều $M'$ sao cho, trên mọi đầu vào, $M'$ dừng đúng khi $M$ dừng, và sau cùng số bước. Băng của $M'$ chứa băng của $M$ được gấp lại tại ô $0$.
:::

::: proof
1. Trước tiên $M'$ viết một ký hiệu mới $\triangleright$ vào ô $-1$ và quay lại ô $0$, trong $2$ bước. Sau đó nó chạy các hàng của $M$. Khi một bước sang trái rơi vào $\triangleright$, nó lại dịch sang phải, thêm một bước, và điều này đặt đầu đọc lên ô $0$, như bước của $M$. Mỗi bước của $M$ tốn nhiều nhất $2$ bước của $M'$. Dấu đó ở lại trên ô $-1$; một máy phải để lại một băng sạch có thể xóa nó ở cuối, với cái giá là một lần đi tới đó và quay về.

2. Ô $i \ge 0$ của $M'$ chứa một cặp $(\tau(i), \tau(-i - 1))$: rãnh trên chứa các ô $0, 1, 2, \dots$ của $M$ và rãnh dưới chứa các ô $-1, -2, \dots$, được gấp xuống dưới chúng. Một ký hiệu $a$ của đầu vào được đọc thành cặp $(a, \sqcup)$. Các trạng thái của $M'$ là các cặp $(q, s)$, với $s \in \{ \mathrm{up}, \mathrm{down} \}$ là rãnh mà đầu đọc của $M$ đang ở trên đó. Trên rãnh trên, một bước dịch của $M$ là cùng bước dịch đó của $M'$. Trên rãnh dưới, nó là bước dịch ngược lại: một bước sang trái của $M$, từ $-i - 1$ tới $-i - 2$, là một bước sang phải của $M'$. Chỗ gấp ở ô $0$. Một bước sang trái của $M$ từ ô $0$ đi tới ô $-1$, tức là rãnh dưới của cùng ô đó. $M'$ thực hiện nó bằng một bước sang trái tại ô $0$, bước này giữ đầu đọc ở đó, và một lần đổi rãnh trong trạng thái. Một bước sang phải từ $-1$ quay lại theo cùng cách. Để biết rằng nó đang ở ô $0$, $M'$ đánh dấu ô đó trong bước đầu tiên của nó, khi trạng thái bắt đầu cho nó biết nó ở đâu, và đọc dấu đó sau này. Vậy mỗi bước của $M$ là một bước của $M'$.
:::

## Hai ký hiệu

Một máy có thể dùng một bảng chữ cái hữu hạn bất kỳ, và một bảng chữ cái lớn tiết kiệm bước và trạng thái. Nhưng hai ký hiệu là đủ. Cố định $\ell \ge 1$ với $2^\ell \ge |\Gamma|$ và một mã $c \colon \Gamma \to \{ \sqcup, 1 \}^\ell$ là đơn ánh và có $c(\sqcup) = \sqcup^\ell$. Mã của một băng thay mỗi ô bằng khối $\ell$ ô chứa mã của ký hiệu của nó.

::: proposition prop:turm-two-symbols (Hai ký hiệu là đủ) {lean="none: chứng minh dựng một phép mô phỏng máy này bằng máy khác, và chứng minh này dài"}
Với mọi máy Turing $M$ với bảng chữ cái băng $\Gamma$, có một máy $M_2$ với bảng chữ cái băng $\{ \sqcup, 1 \}$ có tính chất sau. Trên mã của mọi từ $w$, $M_2$ dừng đúng khi $M$ dừng trên $w$, và khi đó dừng với mã của băng cuối cùng của $M$. Nếu $M$ dừng sau $t$ bước, $M_2$ dừng sau nhiều nhất $(3\ell + 2)t + \ell$ bước.
:::

::: proof
$M_2$ giữ đầu đọc của nó trên ô đầu tiên của khối ứng với ô của $M$ đang ở dưới đầu đọc. Để thực hiện một bước, nó đọc khối trong $\ell$ bước sang phải, viết lại những gì nó đọc và giữ các bit trong trạng thái của nó. Bây giờ nó biết ký hiệu $a$ dưới đầu đọc của $M$. Nếu $\delta(q, a)$ không xác định, nó dừng. Nếu $\delta(q, a) = (b, D, p)$, nó lùi lại sang trái và viết $c(b)$ từ phải sang trái, trong $\ell + 1$ bước, và kết thúc trên ô cuối cùng của khối đứng trước. Sau đó nó dịch tới ô đầu tiên của khối đứng trước, trong $\ell - 1$ bước, hoặc của khối đứng sau, trong $\ell + 1$ bước, và nó chuyển sang trạng thái đại diện cho $p$. Một bước của $M$ tốn nhiều nhất $3\ell + 2$ bước, và việc dừng tốn $\ell$ bước. Các trạng thái của $M_2$ là các bộ ba: một trạng thái của $M$, các bit đã đọc tới lúc đó, và pha của bước. Có hữu hạn bộ ba như vậy.
:::

Các đầu vào và đầu ra đơn phân chỉ dùng $1$ và $\sqcup$, nên với các hàm trên $\mathbb{N}$ của @def:turm-computable, mã chỉ cần đến bên trong lần chạy. Viết lại đầu vào thành các mã với hai ký hiệu đòi hỏi một chút cẩn thận, vì một ký hiệu trống không đánh dấu được gì. @exr:turm-two-symbols-proof đi một con đường ngắn hơn, qua máy thanh ghi, tới cùng kết luận: mọi hàm tính được bằng máy Turing được tính bởi một máy với bảng chữ cái băng $\{ \sqcup, 1 \}$.

## Nhiều băng

::: definition def:turm-multitape (Máy có nhiều băng)
Một **máy Turing nhiều băng** với $k \ge 1$ băng có $k$ băng, mỗi băng có đầu đọc riêng, và một hàm chuyển
$$ \delta \colon Q \times \Gamma^k \rightharpoonup \Gamma^k \times \{ \mathrm{L}, \mathrm{R}, \mathrm{S} \}^k \times Q . $$
Trong một bước, nó đọc $k$ ký hiệu dưới các đầu đọc, viết một ký hiệu dưới mỗi đầu đọc, dịch mỗi đầu đọc sang trái, sang phải hoặc không dịch ($\mathrm{S}$, đứng yên), và đổi trạng thái. Đầu vào nằm trên băng $1$ với các băng khác trống, đầu ra được đọc trên băng $1$ như trong @def:turm-computable, và các băng khác có thể chứa bất cứ gì khi dừng.
:::

::: lean def:turm-multitape
:::

Máy Pal2 với hai băng quyết định các xâu đối xứng trong một số tuyến tính các bước. Nó sao chép đầu vào sang băng $2$, đưa đầu đọc của băng $1$ về đầu, rồi đọc băng $1$ theo chiều xuôi trong khi đọc băng $2$ theo chiều ngược, xóa băng $1$ trong lúc đi. Trên một xâu đối xứng độ dài $n$, nó mất $3n + 4$ bước. Với một băng, Pal mất $\frac{(n + 1)(n + 2)}{2} + 1$ bước, và nửa bên trái của @fig:turm-slowdown so sánh hai máy.

Một băng thứ hai không làm máy mạnh hơn, chỉ làm nó nhanh hơn. Một máy một băng có thể giữ $k$ băng như các rãnh của một băng, như trong @fig:turm-multitape. Mỗi ô của băng của nó là một cột với $2k$ rãnh, ký hiệu của mỗi băng trong $k$ băng tại chỗ đó và một dấu cho mỗi đầu đọc ở đó. Bảng chữ cái các cột là $(\Gamma \times \{ 0, 1 \})^k$, hữu hạn. Các dấu đầu mút đóng khung các cột mà một đầu đọc đã ghé qua.

::: figure fig:turm-multitape {fig=f5-turm-multitape width=0.9}
Ba băng thành một băng. Ở trên, một máy với ba băng, các đầu đọc của nó ở trên các ô $2$, $0$ và $3$. Ở dưới, một băng có các ô là các cột gồm sáu rãnh: với mỗi băng, các ký hiệu, và dưới chúng một dấu chấm ở chỗ đầu đọc của băng đó. Các dấu $\triangleright$ và $\triangleleft$ đóng khung các cột.
:::

::: algorithm alg:turm-multitape (Mô phỏng $k$ băng trên một băng)
1. đầu vào: một máy $M$ với $k$ băng và một từ $w$ độ dài $n$
2. viết $\triangleright$ bên trái $w$. Quét sang phải, biến mỗi ký hiệu $a$ của $w$ thành cột với $a$ trên rãnh $1$, các ký hiệu trống trên các rãnh khác, và mọi dấu đầu đọc trong cột đầu tiên. Viết $\triangleleft$ sau cột cuối cùng, cách $\triangleright$ ít nhất một cột, rồi đi ngược lại tới $\triangleright$
3. quét sang phải tới $\triangleleft$, giữ trong trạng thái ký hiệu dưới mỗi dấu đầu đọc; cho $a_1, \dots, a_k$ là các ký hiệu đã đọc
4. nếu $\delta(q, a_1, \dots, a_k)$ không xác định thì dừng; ngược lại cho nó là $(b_1, \dots, b_k, D_1, \dots, D_k, p)$
5. quét sang trái tới $\triangleright$; tại dấu của đầu đọc $i$, viết $b_i$ trên rãnh $i$ và dịch dấu một cột theo $D_i$. Nếu dấu dịch lên $\triangleleft$ hoặc $\triangleright$, trước tiên dịch dấu đầu mút đó ra ngoài một ô, việc này thêm một cột trống
6. đặt $q \leftarrow p$ và đi tới bước 3
:::

::: theorem thm:turm-multitape (Một băng mô phỏng nhiều băng) {lean="none: chứng minh dựng một phép mô phỏng máy này bằng máy khác, và chứng minh này dài"}
Với mọi máy Turing nhiều băng $M$ với $k$ băng, có một máy Turing $M'$ với một băng tính cùng hàm bộ phận. Nếu $M$ dừng sau $t$ bước trên một đầu vào độ dài $n$, thì $M'$ mô phỏng $t$ bước đó và dừng trong nhiều nhất
$$ (t + 1)(2n + 2t + 2k + 5) + 2n + 3 $$ {#eq:turm-square-bound}
bước, với $n$ được đọc là $1$ khi đầu vào rỗng. Sau đó nó cần thêm $O(n + t)$ bước để viết đầu ra. Vậy $M'$ mất $O((n + t)^2)$ bước, tức là $O(t^2)$ khi $t \ge n$.
:::

::: proof
$M'$ thực hiện @alg:turm-multitape. Các trạng thái của nó giữ trạng thái của $M$, các ký hiệu đã đọc tới lúc đó trong lần quét, hành động đã chọn, và pha của bước, tất cả có hữu hạn. Các cột giữa các dấu đầu mút chứa $k$ băng của $M$ trên các ô mà các đầu đọc đã ghé qua. Mọi ô khác của $k$ băng đều trống, nên các rãnh chứa toàn bộ mỗi băng. Bước 3 tìm các ký hiệu dưới các đầu đọc, và bước 5 viết và dịch như $M$ làm. Bằng quy nạp theo các bước của $M$, các rãnh sau $i$ vòng chứa cấu hình của $M$ sau $i$ bước. Vậy $M'$ dừng đúng khi $M$ dừng, và khi đó nó biến rãnh $1$ thành một băng thường, xóa phần còn lại, và dịch đầu đọc của nó tới dấu của đầu đọc $1$. Đó là một lần quét và một lần đi ngược lại, $O(n + t)$ bước.

Ta đếm các bước của phép mô phỏng. Cho $w_i$ là khoảng cách từ $\triangleright$ tới $\triangleleft$ sau $i$ vòng. Lúc bắt đầu $w_0 = n + 1$. Một đầu đọc dịch nhiều nhất một ô trong một bước, nên mỗi dấu đầu mút dịch ra ngoài nhiều nhất một ô trong một vòng, và $w_i \le n + 1 + 2i$. Bước 2 mất $1 + 2(n + 1) = 2n + 3$ bước. Vòng $i$ quét sang phải và sang trái, $2w_i$ bước. Một dấu dịch sang phải tốn thêm $2$ bước, ra rồi vào, và một dấu đầu mút dịch ra ngoài tốn thêm nhiều nhất $3$ bước cho cả hai dấu đầu mút cộng lại. Vậy vòng đó tốn nhiều nhất $2w_i + 2k + 3$ bước. Có $t$ vòng và một lần quét nữa không tìm thấy phép chuyển nào, nên tổng nhiều nhất là
$$ 2n + 3 + \sum_{i = 0}^{t} \bigl( 2(n + 1 + 2i) + 2k + 3 \bigr) = 2n + 3 + (t + 1)(2n + 2t + 2k + 5) . $$
:::

Hàm Go `SimulateOneTape` thực hiện @alg:turm-multitape với một đầu đọc dịch mỗi lần một ô, và đếm mọi bước dịch. Trên $0^{40}$, nó mô phỏng $124$ bước của Pal2 trong $10\,795$ bước, dưới $124^2 = 15\,376$ và thấp hơn nhiều so với cận @eq:turm-square-bound, $42\,208$. Nửa bên phải của @fig:turm-slowdown vẽ số đếm này so với $t^2$. Bình phương là cái giá của các lần quét: mỗi bước của $M$ tốn một lần đi qua mọi chỗ mà $M$ đã ghé qua. Cận dưới của Hennie cho các xâu đối xứng cho thấy rằng nói chung không phép mô phỏng một băng nào tránh được một sự mất mát cỡ này.

::: figure fig:turm-slowdown {fig=f5-turm-slowdown width=1.0}
Những gì một băng thứ hai tiết kiệm được, và những gì phép mô phỏng tốn, trên các đầu vào $0^n$ với $n \le 40$. Bên trái, số bước của Pal với một băng, $\frac{(n + 1)(n + 2)}{2} + 1$, và của Pal2 với hai băng, $3n + 4$. Bên phải, số bước của phép mô phỏng một băng của Pal2 (nét liền) so với $t^2$ với $t = 3n + 4$ bước của Pal2 (nét đứt). Từ $n = 4$ trở đi, phép mô phỏng ở dưới $t^2$.
:::

Một máy với nhiều đầu đọc trên một băng được mô phỏng theo cùng cách, với một rãnh các dấu cho mỗi đầu đọc. Các máy với một băng hai chiều cũng vậy, theo lập luận viết các hàng nối tiếp nhau của @sec:turm-analysis. Mỗi biến thể tính cùng các hàm bộ phận như máy của @def:turm-machine, với một chi phí về số bước bị chặn bởi một đa thức.

::: check chk:turm-variants
1. Trong phần 2 của @thm:turm-one-way, ô nào của $M'$ và rãnh nào chứa ô $-3$ của $M$? Một bước sang trái của $M$ từ ô $-3$ đưa đầu đọc của $M'$ tới đâu?
2. Một máy có $5$ ký hiệu. @prop:turm-two-symbols dùng $\ell$ nào, và có thể cần bao nhiêu bước của $M_2$ cho một bước của $M$?
3. Tính cận @eq:turm-square-bound với $k = 2$, $n = 8$ và $t = 28$, lần chạy của Pal2 trên $0^8$, và so sánh nó với $651$ bước mà gói đếm được.
:::
