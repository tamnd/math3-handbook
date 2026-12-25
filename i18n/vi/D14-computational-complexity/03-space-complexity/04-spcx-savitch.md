---
title: "Định lý Savitch"
source: content/D14-computational-complexity/03-space-complexity/04-spcx-savitch.md
source_hash: "785754d5"
translator: agent
reviewed_by: ""
---

Đối với thời gian, cách tốt nhất đã biết để thay các phép đoán bằng một máy tất định phải trả giá bằng một thừa số hàm mũ. Đối với không gian, phương pháp cho mê cung cho kết quả tốt hơn nhiều.

::: theorem thm:spcx-savitch (Savitch) {lean="none: Mathlib chưa có các lớp không gian"}
Cho $S$ là một hàm dựng được theo không gian với $S(n) \geq \log n$. Khi đó
$$ \mathrm{NSPACE}(S) \subseteq \mathrm{SPACE}(S^2) . $$
Đây là [[savitch-theorem|**định lý Savitch**]].
:::

Chứng minh chạy phương pháp mê cung trên đồ thị cấu hình. Đồ thị này quá lớn so với bộ nhớ, nhưng các cạnh của nó tính được.

::: algorithm alg:spcx-savitch (Tìm đường đi bằng cách chia đôi)
Reach($C$, $D$, $i$) cho biết có một đường đi với không quá $2^i$ cạnh từ $C$ tới $D$ hay không, trong một đồ thị có các đỉnh là các từ có độ dài $m$.

1. nếu $i = 0$: trả về “có” nếu $C = D$ hoặc nếu có một cạnh từ $C$ tới $D$, và trả về “không” trong trường hợp còn lại
2. với mỗi từ $E$ có độ dài $m$:
3. $\quad$ nếu Reach($C$, $E$, $i - 1$) và Reach($E$, $D$, $i - 1$): trả về “có”
4. trả về “không”
:::

::: proof
Giả sử $N$ quyết định $A$ trong không gian $c \, S(n)$. Như trong chứng minh của @thm:spcx-space-time, ta viết một cấu hình của $N$ thành một từ có cùng một độ dài $m = O(S(n))$, với $m$ ít nhất bằng $1$. Đồ thị $G_x$ có các đỉnh là $2^m$ từ có độ dài $m$, và các cạnh là các bước của $N$ trên $x$. Những từ không phải là cấu hình thì không có cạnh nào. Như trong chứng minh của @thm:spcx-path-nl-complete, $N$ có đúng một cấu hình chấp nhận $C_{\mathrm{acc}}$.

*Thuật toán đúng.* Một đường đi với không quá $2^i$ cạnh, $i \geq 1$, có một đỉnh $E$ cắt đường đi này thành hai phần, mỗi phần có không quá $2^{i-1}$ cạnh. Ngược lại, hai phần như vậy tạo thành một đường đi với không quá $2^i$ cạnh. Bằng quy nạp theo $i$, Reach cho câu trả lời đúng. Nếu $N$ chấp nhận $x$ thì có một đường đi từ cấu hình đầu $C_0$ tới $C_{\mathrm{acc}}$ không lặp lại đỉnh nào. Đường đi này có ít hơn $2^m$ cạnh. Vậy $N$ chấp nhận $x$ khi và chỉ khi Reach($C_0$, $C_{\mathrm{acc}}$, $m$) trả lời “có”.

*Các băng.* Một máy tất định trước hết đánh dấu $m$ ô. Sau đó máy giữ một ngăn xếp trên một băng. Với mỗi câu hỏi đang để ngỏ lúc này, ngăn xếp có một bản ghi: các từ $C$, $D$ và $E$, cùng một dấu hiệu cho biết nửa thứ nhất hay nửa thứ hai đang được hỏi. Mức $i$ được suy ra từ số bản ghi. Để đặt một câu hỏi mới, máy thêm một bản ghi. Khi có câu trả lời, máy xóa bản ghi đó và tiếp tục với dấu hiệu hoặc với từ $E$ tiếp theo trong bản ghi bên dưới.

*Phép đếm.* Có không quá $m$ bản ghi có điểm giữa $E$, cho các mức $m, \dots, 1$, và một bản ghi ngắn cho mức $0$. Với mức $0$, máy so sánh $C$ với $D$ rồi tra trong bảng của $N$ và nhìn một chữ cái của $x$. Một bản ghi có không quá $3m + 1$ chữ cái, nên không gian là $O(m^2) = O(S(n)^2)$. Máy dừng, vì mỗi vòng lặp có $2^m$ lượt và độ sâu không vượt quá $m$.
:::

::: example ex:spcx-savitch-path (Một đường đi có tám đỉnh)
Cho đồ thị là đường đi $1 \to 2 \to \dots \to 8$, và hỏi Reach($1$, $8$, $3$). Điểm giữa $E$ lần lượt nhận các giá trị $1, 2, \dots, 8$ theo thứ tự này. Mỗi nửa được có không quá $4$ cạnh, nên điểm giữa đầu tiên thành công là $E = 4$. Với $E = 1$, $2$ và $3$, nửa thứ hai thất bại. Ở mức dưới, Reach($1$, $4$, $2$) tìm được điểm giữa $2$, và Reach($4$, $8$, $2$) tìm được điểm giữa $6$. @fig:spcx-savitch cho thấy cây của các điểm giữa.

Ba câu hỏi đang để ngỏ chứa mỗi câu ba số, mỗi số $3$ bit, nên có không quá $3 \cdot 3 \cdot 3 = 27$ bit tại mọi thời điểm. Hàm `Reach` trong `examples/D14/space` đếm được tổng cộng $443$ lần gọi.
:::

::: figure fig:spcx-savitch {fig=d14-spcx-savitch width=0.95}
Câu hỏi Reach($1$, $8$, $3$) trên một đường đi có tám đỉnh, với các điểm giữa thành công. Các hộp sẫm là những câu hỏi nằm trong bộ nhớ tại một thời điểm, khi máy đang xét cạnh từ $5$ tới $6$. Các hộp nhạt đã bị xóa hoặc chưa được viết.
:::

## Hệ quả

::: corollary cor:spcx-npspace (Phép đoán trong không gian đa thức) {lean="none: Mathlib chưa có các lớp không gian"}
Ta có $\mathrm{NPSPACE} = \mathrm{PSPACE}$. Ngoài ra $\mathrm{NL} \subseteq \mathrm{SPACE}(\log^2 n)$, và $\mathrm{NL} \subsetneq \mathrm{PSPACE}$.
:::

::: proof
Bình phương của $n^k$ là $n^{2k}$. Từ đó có khẳng định thứ nhất. Khẳng định thứ hai là trường hợp $S(n) = \ell(n)$. Vì $\log^2 n = o(n)$, @thm:spcx-hierarchy cho $\mathrm{SPACE}(\log^2 n) \subsetneq \mathrm{SPACE}(n) \subseteq \mathrm{PSPACE}$.
:::

@fig:spcx-classes cho thấy những gì ta biết về các lớp trong @eq:spcx-chain.

::: figure fig:spcx-classes {fig=d14-spcx-classes width=0.95}
Các lớp từ $\mathrm{L}$ đến $\mathrm{EXP}$. Các lớp ở bên trái một lớp đều nằm trong lớp đó. Hai cung nối những lớp đã biết là khác nhau, nên mọi cặp lớp bao quanh chúng cũng khác nhau. Với mọi cặp khác, câu hỏi vẫn để ngỏ vào ngày 24 tháng 12 năm 2026.
:::

Đối với $\mathrm{PATH}$, máy của Savitch cần $n^{O(\log n)}$ bước. Phép tìm kiếm theo chiều rộng cần thời gian đa thức, nhưng cần khoảng $n$ bit bộ nhớ. Vào ngày 24 tháng 12 năm 2026, người ta vẫn chưa biết phương pháp nào giải $\mathrm{PATH}$ đồng thời trong thời gian đa thức và trong không gian $O(\log^2 n)$.

::: check chk:spcx-savitch
1. Một máy không tất định dùng $5 n$ ô. @thm:spcx-savitch nói gì về một máy tất định?
2. Vì sao dấu hiệu trong một bản ghi chỉ cần một bit, mặc dù Reach đặt nhiều câu hỏi?
3. Ở mỗi mức, hãy cắt đường đi thành bốn phần thay vì hai phần. Không gian thay đổi như thế nào?
:::
