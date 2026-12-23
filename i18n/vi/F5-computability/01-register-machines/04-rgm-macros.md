---
title: Macro và lưu đồ
source: content/F5-computability/01-register-machines/04-rgm-macros.md
source_hash: "2556645f"
translator: agent
reviewed_by: ""
---

Mult đã cần chín lệnh, và một chương trình kiểm tra số nguyên tố sẽ cần nhiều lệnh hơn nữa. Lập trình viên không viết các chương trình như vậy từng lệnh một. Họ viết những dòng đại diện cho các khối lệnh, và một chương trình, bộ khai triển, biến các dòng đó thành lệnh. Mục này định nghĩa bốn dòng như vậy, goto, clear, copy và call, và chứng minh rằng bộ khai triển giữ nguyên ý nghĩa của chương trình. Từ đó trở đi ta có thể dùng các dòng này một cách tự do.

## Bốn macro

Một *chương trình macro* là một danh sách được đánh số các dòng, trong đó một dòng là một lệnh hoặc một trong các macro sau. Các thanh ghi được nêu tên là $r$, $s$ và $a_1, \dots, a_j$, và $k$ là một số.

1. $\mathrm{goto}\ k$: đi tới dòng $k$.
2. $\mathrm{clear}(r)$: đặt $R_r$ bằng $0$, và đi tiếp tới dòng tiếp theo.
3. $\mathrm{copy}(r, s)$: đặt $R_s$ bằng số trong $R_r$, giữ nguyên $R_r$, và đi tiếp tới dòng tiếp theo.
4. $R_s \leftarrow Q(R_{a_1}, \dots, R_{a_j})$, trong đó $Q$ là một chương trình: chạy $Q$ trên đầu vào $R_{a_1}, \dots, R_{a_j}$ trong các thanh ghi riêng của nó. Nếu lần chạy dừng thì đặt $R_s$ bằng giá trị $\varphi^{(j)}_Q(R_{a_1}, \dots, R_{a_j})$ của nó và đi tiếp tới dòng tiếp theo. Nếu nó không dừng thì chạy mãi.

Như với các lệnh, một bước nhảy của một dòng tới một số không phải là số thứ tự của một dòng làm chương trình macro dừng, và dòng $\mathrm{halt}$ cũng vậy. Chương trình mà một dòng gọi chỉ thấy các thanh ghi riêng của nó, nên nó không thể thay đổi các thanh ghi của chương trình macro ngoại trừ $R_s$. Ta gọi nó là một chương trình con.

Phần khai triển của mỗi macro dùng các thanh ghi mà chương trình macro không nêu tên. Cho $m$ là thanh ghi lớn nhất mà chương trình macro nêu tên, bên ngoài các chương trình mà nó gọi, hoặc là số đầu vào của nó nếu số này lớn hơn. Một thanh ghi đầu vào chứa đầu vào của nó ngay cả khi không dòng nào nêu tên nó, nên nó không thể dùng làm một thanh ghi mới. Phần khai triển lấy $z = m + 1$, thanh ghi mà không lệnh nào làm tăng, để $\mathrm{dec}(z, k)$ là “đi tới $k$”, và $t = m + 2$ làm thanh ghi nháp để sao chép. Mỗi dòng gọi lấy một khối thanh ghi mới riêng $u_0, u_1, \dots, u_q$ sau các thanh ghi này, mỗi thanh ghi cho một thanh ghi của chương trình con và của đầu vào của nó.

- $\mathrm{goto}\ k$ trở thành $\mathrm{dec}(z, k)$.
- $\mathrm{clear}(r)$ trở thành hai lệnh: $\mathrm{dec}(r, \cdot)$ nhảy ra khỏi khối khi $R_r = 0$, và $\mathrm{dec}(z, \cdot)$ quay lại nó.
- $\mathrm{copy}(r, s)$ trở thành chín lệnh, được vẽ trong @fig:rgm-macro: xóa $R_s$; chuyển $R_r$ sang cả $R_s$ và $R_t$; chuyển $R_t$ trở lại $R_r$. Số $R_r$ được giữ lại, qua $R_t$, và $R_t$ kết thúc ở $0$.
- $R_s \leftarrow Q(R_{a_1}, \dots, R_{a_j})$ trở thành bốn phần. Đầu tiên xóa $u_0, \dots, u_q$, và sao chép $R_{a_i}$ vào $u_i$ với $i = 1, \dots, j$. Sau đó là các lệnh của $Q$, với mỗi thanh ghi $r$ được đổi tên thành $u_r$ và mỗi bước nhảy được dời tới vị trí của khối. Một lệnh $\mathrm{halt}$ hoặc một bước nhảy ra ngoài $Q$ đi tới cuối $Q$, và ở đó $u_0$ được sao chép vào $R_s$.

::: figure fig:rgm-macro {fig=f5-rgm-macro width=1.0}
Macro $\mathrm{copy}(1, 2)$ và chín lệnh mà nó đại diện, trong một chương trình nêu tên $R_0$, $R_1$ và $R_2$. Phần khai triển lấy các thanh ghi mới $z = R_3$, không bao giờ được tăng, và $t = R_4$. Các lệnh 1 và 2 làm rỗng $R_2$, các lệnh 3 đến 6 chuyển $R_1$ sang $R_2$ và $R_4$, và các lệnh 7 đến 9 chuyển $R_4$ trở lại $R_1$; “đi tới” là $\mathrm{dec}(3, \cdot)$.
:::

Khối của một macro tốn nhiều hơn một bước. Nếu $R_r$ chứa $x$ và $R_s$ chứa $y$ thì $\mathrm{clear}(s)$ mất $2y + 1$ bước, và $\mathrm{copy}(r, s)$ mất $(2y + 1) + (4x + 1) + (3x + 1) = 2y + 7x + 3$ bước; với $x = 3$ và $y = 2$, đó là $28$ bước. Một lời gọi tốn các bước xóa và sao chép, các bước của lần chạy của $Q$, và các bước sao chép giá trị.

## Bộ khai triển

Bản thân việc khai triển là một thuật toán, một thuật toán mà đầu ra là một chương trình. Nó thay mỗi dòng bởi khối của dòng đó, rồi tính vị trí bắt đầu của mỗi khối, rồi gửi mỗi bước nhảy tới một dòng tới vị trí bắt đầu của khối của dòng đó.

::: algorithm alg:rgm-expand (Khai triển một chương trình macro)
1. đầu vào: một chương trình macro $L_1, \dots, L_n$; cho $m$ là thanh ghi lớn nhất mà nó nêu tên, hoặc là số đầu vào của nó nếu số này lớn hơn
2. $z \leftarrow m + 1$, $t \leftarrow m + 2$, và cho các thanh ghi mới của các lời gọi bắt đầu tại $m + 3$
3. với $j = 1, \dots, n$: cho $B_j$ là khối của $L_j$, với các bước nhảy tới các dòng của chương trình macro được đánh dấu như vậy và các bước nhảy bên trong khối được đánh dấu bởi vị trí của chúng trong khối
4. $a_1 \leftarrow 1$, và $a_{j + 1} \leftarrow a_j + |B_j|$ với $j = 1, \dots, n$, để $B_j$ bắt đầu tại lệnh $a_j$
5. trong mỗi khối, thay một bước nhảy tới dòng $k$ bởi một bước nhảy tới $a_k$ khi $1 \le k \le n$ và bởi một bước nhảy tới $a_{n + 1}$ trong trường hợp ngược lại
6. trong mỗi khối $B_j$, thay một bước nhảy tới vị trí $i$ của $B_j$ bởi một bước nhảy tới $a_j + i$
7. trả về chương trình $B_1 B_2 \dots B_n$
:::

Hàm `ExpandK` của gói thực hiện thuật toán này khi số đầu vào được cho trước, với `clearBlock`, `copyBlock` và `callBlock` cho các khối của bước 3. `Expand` là trường hợp không có đầu vào nào ngoài các thanh ghi được nêu tên.

::: proposition prop:rgm-macro (Macro) {lean="none: thư viện này chưa có chương trình với macro"}
1. Với mọi chương trình macro $M$, chương trình $\operatorname{Expand}(M)$ của @alg:rgm-expand có cùng các lần chạy trên các thanh ghi của $M$. Trên mọi đầu vào, nó dừng đúng khi $M$ dừng, và khi đó các thanh ghi mà $M$ nêu tên chứa cùng các số trong cả hai.
2. Vậy mọi hàm bộ phận được tính bởi một chương trình macro là tính được. Nói riêng, nếu $f \colon \mathbb{N}^j \rightharpoonup \mathbb{N}$ và $g_1, \dots, g_j \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ tính được thì hàm hợp $x \mapsto f(g_1(x), \dots, g_j(x))$ cũng vậy, hàm này xác định tại $x$ khi mọi $g_i(x)$ đều xác định và $f$ xác định tại bộ các giá trị của chúng.
:::

::: proof
1. Gọi một cấu hình của $\operatorname{Expand}(M)$ là *sạch* khi lệnh tiếp theo của nó là vị trí bắt đầu $a_j$ của một khối, hoặc là $a_{n + 1}$, và $R_z = R_t = 0$. Thanh ghi $z$ không bao giờ được tăng, nên nó luôn chứa $0$. Mỗi khối dùng $t$ để lại nó ở $0$. Ta kiểm tra từng dòng rằng một khối bắt đầu từ một cấu hình sạch làm với các thanh ghi $R_0, \dots, R_m$ đúng những gì dòng của nó làm. Khi đó nó kết thúc ở một cấu hình sạch tại vị trí bắt đầu của khối của dòng mà $M$ đi tới tiếp theo. Với một lệnh và với goto, đây là định nghĩa. Với clear và copy, đó là phép đếm các vòng lặp ở trên. Với một lời gọi, trước hết khối xóa $u_0, \dots, u_q$. Vậy bản sao đã đổi tên của $Q$ bắt đầu với đầu vào của nó trong $u_1, \dots, u_j$ và $0$ trong các thanh ghi khác của nó, như một lần chạy của $Q$. Khi đó các bước của nó là các bước của lần chạy của $Q$, đã đổi tên, nên khối tiếp tục mãi khi lần chạy đó tiếp tục mãi. Khi lần chạy dừng, khối sao chép giá trị vào $R_s$. Bằng quy nạp theo số dòng đã thực hiện, lần chạy của $\operatorname{Expand}(M)$ đi qua các cấu hình sạch tương ứng với lần chạy của $M$ từng dòng một. Khi $M$ đi tới một dòng ngoài $1, \dots, n$ hoặc gặp $\mathrm{halt}$, $\operatorname{Expand}(M)$ cũng nhảy tới $a_{n + 1}$ hoặc gặp $\mathrm{halt}$, và dừng.
2. Phần đầu suy ra từ phần 1, vì giá trị nằm trong $R_0$ trong cả hai lần chạy. Với hàm hợp, cho $G_1, \dots, G_j$ và $F$ là các chương trình tính $g_1, \dots, g_j$ và $f$. Chương trình macro
$$ R_{k + 1} \leftarrow G_1(R_1, \dots, R_k),\ \dots,\ R_{k + j} \leftarrow G_j(R_1, \dots, R_k),\ R_0 \leftarrow F(R_{k + 1}, \dots, R_{k + j}),\ \mathrm{halt} $$
chạy mãi khi một $g_i(x)$ nào đó không xác định, và trong trường hợp ngược lại thì dừng với $f(g_1(x), \dots, g_j(x))$ trong $R_0$ khi giá trị đó xác định, và chạy mãi khi nó không xác định.
:::

Phép thử `TestExpand` của gói chạy nhiều chương trình macro theo cả hai cách, bằng `RunMacro`, hàm thực hiện mỗi dòng theo ý nghĩa của nó, và bằng `Run` trên phần khai triển, rồi so sánh các thanh ghi lúc kết thúc.

## Lưu đồ

Một lưu đồ vẽ một chương trình thành các hộp nối với nhau bằng các mũi tên. Nó có một hộp kiểm tra cho mỗi lệnh $\mathrm{dec}$, với hai lối ra, và một hộp cho mỗi dãy lệnh $\mathrm{inc}$ liên tiếp và cho mỗi macro. Một mũi tên đại diện cho mỗi lần “đi tiếp” và mỗi bước nhảy. @fig:rgm-flowchart là lưu đồ của Mult. Một vòng lặp của chương trình là một chu trình các mũi tên, và chứng minh của @prop:rgm-mult đếm các bước của mỗi chu trình một lần rồi nhân với số vòng. Lưu đồ là cách viết chương trình đầu tiên cho các máy tính của thập niên 1940, và chúng vẫn là cách nhanh nhất để đọc các vòng lặp của một chương trình ngắn.

Chẳng hạn, hàm bình phương $x \mapsto x^2$ là tính được, bởi chương trình macro $R_0 \leftarrow \mathrm{Mult}(R_1, R_1)$, $\mathrm{halt}$. Lưu đồ của nó là hai hộp, và phần khai triển của nó là một chương trình vài chục lệnh mà không ai cần viết ra.

::: check chk:rgm-macros
1. Khai triển chương trình macro $\mathrm{clear}(1), \mathrm{inc}(1), \mathrm{halt}$ thành các lệnh thường. Nó dùng những thanh ghi nào?
2. Vì sao phần khai triển của $\mathrm{copy}(r, s)$ cần thanh ghi nháp $t$? Điều gì sai với “chuyển $R_r$ sang $R_s$”?
3. Vì sao khối gọi xóa $u_0, \dots, u_q$ mỗi lần nó bắt đầu, chứ không chỉ một lần lúc bắt đầu lần chạy?
:::
