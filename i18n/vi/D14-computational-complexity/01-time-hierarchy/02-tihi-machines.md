---
title: "Máy có nhiều băng"
source: content/D14-computational-complexity/01-time-hierarchy/02-tihi-machines.md
source_hash: "b1528c05"
translator: agent
reviewed_by: ""
---

## Máy của cuốn sách này

Các máy của F5 viết lên chính băng chứa đầu vào. Ở đây đầu vào có một băng riêng mà máy chỉ được đọc. Nhờ vậy ta có thể nói về bộ nhớ của một máy mà không tính đầu vào của nó.

::: definition def:tihi-machine (Máy) {lean="none: máy hữu hạn của Mathlib có các ngăn xếp và không có băng đầu vào chỉ đọc"}
Một *máy* $M$ có một băng đầu vào chỉ đọc và $k \geq 1$ băng làm việc. Các ô của mỗi băng được đánh số bằng các số nguyên, và mỗi băng có một đầu đọc.

1. Đầu vào là một từ $x \in \{0, 1\}^*$ có độ dài $n$. Từ này nằm trong các ô $1, \dots, n$ của băng đầu vào, và mọi ô khác của băng này đều trống. Đầu đọc của băng đầu vào bắt đầu ở ô $1$. Nó không bao giờ rời các ô $0, \dots, n + 1$: một bước dịch ra ngoài khoảng này không có tác dụng gì.
2. Các băng làm việc lúc đầu đều trống. Mỗi ô chứa được một ký hiệu của một bảng chữ cái hữu hạn $\Gamma$, trong đó có $0$, $1$ và ký hiệu trống.
3. Máy $M$ có một tập hữu hạn các trạng thái với một trạng thái bắt đầu, một trạng thái chấp nhận $q_{\mathrm{acc}}$ và một trạng thái bác bỏ $q_{\mathrm{rej}}$. Ở hai trạng thái sau cùng này máy dừng.
4. Ở mọi trạng thái khác, một hàm chuyển $\delta$ xét trạng thái và $k + 1$ ký hiệu dưới các đầu đọc. Hàm này cho trạng thái mới, $k$ ký hiệu mới trên các băng làm việc, và một bước dịch cho mỗi đầu đọc: sang trái một ô, sang phải một ô, hoặc đứng yên.

Máy $M$ *chấp nhận* $x$ nếu nó dừng ở $q_{\mathrm{acc}}$. Máy này *quyết định* một tập $A \subseteq \{0, 1\}^*$ nếu nó dừng trên mọi $x$ và chấp nhận đúng các từ $x \in A$. Một máy *tính* một hàm có thêm một băng nữa, băng đầu ra. Máy viết giá trị của hàm lên băng này từ trái sang phải và không bao giờ đọc lại.
:::

Các phần sau mỗi lần thay đổi một điểm. Trong @sec:tihi-ntime và trong Chương 5 có hai hàm chuyển, để đoán và để tung đồng xu. Chương 3 đếm các ô của băng làm việc mà máy đi tới. Trong Chương 4, thêm một băng nữa chứa các câu hỏi gửi tới một lời sấm.

::: definition def:tihi-dtime (Thời gian tất định) {lean="none: Mathlib chỉ có khái niệm tính được trong thời gian đa thức, và chỉ cho các hàm"}
Cho $T \colon \mathbb{N} \to \mathbb{N}$ là một hàm với $T(n) \geq n + 1$. Một máy chạy *trong thời gian* $T$ nếu trên mỗi đầu vào có độ dài $n$ bất kỳ, máy dừng sau không quá $T(n)$ bước. [[multitape-time-class|**Lớp DTIME**]]$(T)$ là lớp mọi tập $A$ sao cho có một hằng số $c$ và một máy quyết định $A$ trong thời gian $c \, T$.
:::

Số băng làm việc và bảng chữ cái được phép phụ thuộc vào tập, nhưng không được phụ thuộc vào đầu vào. Điều kiện $T(n) \geq n + 1$ cho máy đủ thời gian để đọc đầu vào và ô trống đứng sau. Khi một công thức nhỏ hơn $n + 1$, ta hiểu đó là $n + 1$. Vậy $\mathrm{DTIME}(n)$ có nghĩa là $\mathrm{DTIME}(n + 1)$. Trong một cận, $\log m$ được hiểu là ít nhất bằng $1$.

Hữu hạn ngoại lệ không tốn gì cả. Máy có thể giữ một bảng hữu hạn các từ trong các trạng thái của nó và tra bảng này trong khi đọc đầu vào. Vì vậy chỉ cần chứng minh một cận với mọi $n$ đủ lớn.

::: proposition prop:tihi-one-tape (Một băng và nhiều băng) {lean="none: Mathlib chưa có các lớp thời gian"}
Cho $T(n) \geq n + 1$. Với lớp $\mathrm{TIME}$ của @def:pnp-time-class dành cho máy một băng, ta có $\mathrm{TIME}(T) \subseteq \mathrm{DTIME}(T) \subseteq \mathrm{TIME}(T^2)$. Nói riêng, $\mathrm{P} = \bigcup_{k \geq 1} \mathrm{DTIME}(n^k)$ với số băng tùy ý.
:::

::: proof
Giả sử một máy một băng của F5 quyết định $A$ trong không quá $c \, T(n)$ bước. Một máy của @def:tihi-machine chép đầu vào sang một băng làm việc, đi ngược lại, rồi làm trên băng làm việc những gì máy thứ nhất làm. Việc này mất không quá $(c + 2) T(n) + 1$ bước.

Ngược lại, giả sử một máy có $k$ băng làm việc quyết định $A$ trong không quá $c \, T(n)$ bước. Một máy của F5 có $k + 1$ băng đọc đầu vào một lần, để nó mất ít nhất $n$ bước, rồi làm như máy đã cho, với băng thứ nhất làm băng đầu vào. Theo @thm:pnp-multitape, một máy một băng quyết định $A$ trong $O(T(n)^2)$ bước. Khẳng định về $\mathrm{P}$ được suy ra từ đây, vì bình phương của một đa thức là một đa thức.
:::

## Mã cho mỗi máy

Một lập luận đường chéo cần một danh sách mọi máy. Ta viết bảng của một máy $M$ thành một từ $u \in \{0, 1\}^*$, theo một cách cố định, và gọi $u$ là *mô tả* của $M$. Mô tả liệt kê số băng làm việc, kích thước của bảng chữ cái, các trạng thái, và mọi giá trị của $\delta$. Một *mã* của $M$ là mỗi từ $u10^j$ với $j \geq 0$. Mỗi từ không có dạng này là một mã của máy bác bỏ ngay ở bước đầu tiên. Ta viết $M_\alpha$ cho máy có mã $\alpha$. Vậy ta có hai sự kiện.

- Mỗi từ là mã của đúng một máy.
- Mỗi máy có một mã với mọi độ dài từ $|u| + 1$ trở đi.

F5 có một sự kiện tương tự cho các chương trình (@prop:halt-padding), nhưng không nói về độ dài.

Từ thứ $i$, với $i \geq 1$, là cách viết nhị phân của $i$ bỏ đi chữ số $1$ đầu tiên. Vậy $\varepsilon, 0, 1, 00, 01$ có các số thứ tự $1, 2, 3, 4, 5$. Nếu $\alpha$ là từ thứ $i$, ta cũng viết $M_i$ thay cho $M_\alpha$. Trong danh sách $M_1, M_2, \dots$ mỗi máy xuất hiện vô hạn lần.

*Cặp* $\langle x, y \rangle$ của hai từ là $x$ với mỗi chữ cái được viết hai lần, rồi $01$, rồi $y$. Chẳng hạn $\langle 10, 111 \rangle = 1100\,01\,111$. Độ dài của cặp là $2|x| + 2 + |y|$, và một lượt đọc tìm ra cả hai phần.

## Các hệ số hằng số không quan trọng

Định nghĩa của $\mathrm{DTIME}(T)$ có một hệ số $c$. Nếu $T(n)$ tăng nhanh hơn $n$, hệ số này không thay đổi gì: với một bảng chữ cái lớn hơn, máy làm được nhiều việc hơn trong mỗi bước.

::: theorem thm:tihi-speedup (Tăng tốc tuyến tính) {lean="none: Mathlib không đếm số bước của các máy như thế này"}
Cho $T(n) \geq n + 1$, và giả sử $M$ quyết định một tập $A$ trong thời gian $T$. Với mỗi số thực $\varepsilon > 0$ có một hằng số $c$ và một máy $M'$ quyết định $A$ trong không quá
$$ (1 + \varepsilon) \, n + \varepsilon \, T(n) + c $$ {#eq:tihi-speedup}
bước. Đây là [[linear-speedup-theorem|**định lý tăng tốc tuyến tính**]].
:::

Ý tưởng nằm trong @fig:tihi-speedup. Một ô của $M'$ chứa một khối gồm $m$ ô của $M$. Trong $m$ bước, một đầu đọc của $M$ chỉ tới khối của chính nó và một trong hai khối kề bên. Vậy $M'$ đọc ba khối, tra trong bảng của nó xem $M$ làm gì trong $m$ bước tiếp theo, rồi viết kết quả.

::: figure fig:tihi-speedup {fig=d14-tihi-speedup width=0.9}
Sáu ô của $M$ trong một ô của $M'$. Phía trên là một băng của $M$ với đầu đọc ở khối giữa. Mũi tên cho thấy đầu đọc có thể đi xa tới đâu trong sáu bước. Phía dưới là cùng băng đó của $M'$. Trạng thái của $M'$ giữ vị trí của đầu đọc của $M$ trong khối, ở đây là $4$.
:::

::: proof
Cố định một số nguyên $m \geq \frac 6\varepsilon$. Máy $M'$ có $k$ băng làm việc của $M$ và thêm một băng nữa để giữ đầu vào. Trên mỗi băng làm việc, một ô của $M'$ chứa một khối gồm $m$ ô của $M$ dưới dạng một ký hiệu.

*Đầu vào.* Máy $M'$ đọc $x$ một lần, mỗi lần gom $m$ chữ cái vào trạng thái của nó, và viết chúng lên băng thêm dưới dạng một ký hiệu. Nó cũng đánh dấu các ô trống trước và sau $x$, để về sau nó biết đầu đọc trên băng đầu vào của $M$ phải dừng ở đâu. Việc này mất $n + 1$ bước, và không quá $\frac nm + 2$ bước nữa đưa đầu đọc của băng thêm trở về. Từ đây băng thêm đóng vai trò của băng đầu vào.

*Một giai đoạn.* Khi một giai đoạn bắt đầu, mỗi đầu đọc của $M'$ ở trên khối chứa đầu đọc tương ứng của $M$. Trạng thái của $M'$ giữ trạng thái của $M$ và $k + 1$ vị trí của các đầu đọc bên trong khối của chúng. Mọi đầu đọc của $M'$ dịch sang trái, phải, phải, trái, trong bốn bước. Lúc này trạng thái biết ba khối của mỗi băng, và các đầu đọc của $M$ ở lại trong ba khối này suốt $m$ bước tiếp theo. Vì vậy bảng của $M'$ cho các khối mới, các vị trí mới và trạng thái mới sau $m$ bước đó.

Một đường đi từ khối kề bên này sang khối kề bên kia có ít nhất $m + 1$ bước dịch, nên trong $m$ bước một đầu đọc của $M$ tới nhiều nhất một trong hai khối ấy. Máy $M'$ viết khối giữa và dịch sang khối kề bên này, nếu có. Sau đó nó viết khối kề bên và dịch tới khối mà đầu đọc của $M$ đang ở. Đó là hai bước. Còn nếu $M$ dừng trong $m$ bước này thì $M'$ dừng với cùng câu trả lời.

*Phép đếm.* Một giai đoạn có không quá $6$ bước, và có không quá $\frac{T(n)}m + 1$ giai đoạn. Vậy tổng số bước không vượt quá
$$ n + \frac nm + \frac{6 \, T(n)}m + c $$
với một hằng số $c$. Theo cách chọn $m$, số này không vượt quá @eq:tihi-speedup.
:::

Với $\varepsilon = \frac1{10}$ ta cần $m = 60$. Ngay cả khi $M$ chỉ có các ký hiệu $0$, $1$ và ký hiệu trống, bảng chữ cái của $M'$ có nhiều hơn $3^{60} > 10^{28}$ ký hiệu. Vậy định lý không nói gì về các máy tính thật, mà chỉ nói rằng một hệ số hằng số trong một cận thời gian không có ý nghĩa trong mô hình này. Số hạng $n$ trong @eq:tihi-speedup vẫn còn, vì mỗi ô của đầu vào chỉ có một chữ cái. Với máy một băng có thêm một số hạng nữa (@exr:tihi-one-tape-speedup).

::: check chk:tihi-machines
1. Viết cặp $\langle 011, 0 \rangle$. Từ $001101\,01$ cho hai từ nào? Từ $011$ có số thứ tự nào?
2. Một máy chạy trong thời gian $40 n^2$. Chứng minh của @thm:tihi-speedup lấy $m$ nào để có ít hơn $n^2$ bước với mọi $n$ đủ lớn?
3. Chứng minh dùng ở chỗ nào việc đầu đọc của $M$ bắt đầu một giai đoạn ở khối giữa?
:::
