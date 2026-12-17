---
title: Lời giải
source: content/F5-computability/01-register-machines/solutions.md
source_hash: "e5d5def5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rgm-algorithms
1. Các cặp là $(105, 45)$, $(45, 15)$ và $(15, 0)$, nên $\gcd(105, 45) = 15$.
2. Một công thức của logic bậc nhất có vô hạn diễn giải, và phần lớn chúng có miền vô hạn. Vậy quy tắc đó không tác động lên dữ liệu hữu hạn và không có số bước hữu hạn.
3. Phép tìm kiếm tìm ra một phép suy diễn khi công thức là hằng đúng logic. Khi nó không hằng đúng logic, phép tìm kiếm chạy mãi mãi, và không ở bước nào nó biết rằng nó có thể dừng với câu trả lời “không”.
:::

::: answer chk:rgm-machines
1. Vết chạy là $(1; 0, 1, 1)$, $(2; 0, 0, 1)$, $(3; 1, 0, 1)$, $(1; 1, 0, 1)$, $(4; 1, 0, 1)$, $(5; 1, 0, 0)$, $(6; 2, 0, 0)$, $(4; 2, 0, 0)$, $(7; 2, 0, 0)$. Nó mất $8 = 3 + 3 + 2$ bước.
2. Chương trình thứ nhất đi qua $(1; 0, 0)$, $(2; 0, 1)$, $(3; 0, 0)$ và dừng sau $2$ bước với $0$ trong $R_0$. Chương trình thứ hai đi qua $(1; 0, 0)$, $(2; 1, 0)$, $(3; 0, 0)$; số $3$ không là số thứ tự của lệnh nào, nên nó dừng sau $2$ bước với $0$.
3. $c_0 = (1; 0, 5)$ và $c_1 = (1; 0, 5)$, nên $c_0$ quay lại sau một bước.
:::

::: answer chk:rgm-computable
1. Với một biến, nó tính hàm bằng $0$ tại $0$ và không xác định ở mọi chỗ khác: với $x > 0$, lần chạy tới lệnh 2 với $R_2 = 0$, và $\mathrm{dec}(2, 2)$ nhảy tới chính nó. Với hai biến, nó bằng $0$ tại mọi $(0, y)$ và tại mọi $(x, y)$ với $x > 0$ và $y > 0$, và không xác định tại mọi $(x, 0)$ với $x > 0$. Khi $y > 0$, lệnh 2 hạ $R_2$ và đi tiếp tới lệnh 3, lệnh này không tồn tại, nên lần chạy dừng sau $2$ bước với $0$. Khi $y = 0$, lệnh 2 nhảy tới chính nó.
2. Trên $0, y$ nó mất $1$ bước. Trên $x, 0$ nó mất $3x + 1$ bước.
3. $x \mapsto x \mathbin{\dot -} 1$ là toàn phần. $(x, y) \mapsto \lfloor x / y \rfloor$ không xác định tại $(x, 0)$, nên nó không toàn phần trên $\mathbb{N}^2$, và nó toàn phần trên $\mathbb{N} \times \{ 1, 2, 3, \dots \}$.
:::

::: answer chk:rgm-macros
1. Chương trình nhắc tới $R_1$, nên $z = R_2$, và phần khai triển là $1\ \mathrm{dec}(1, 3)$, $2\ \mathrm{dec}(2, 1)$, $3\ \mathrm{inc}(1)$, $4\ \mathrm{halt}$. Nó dùng $R_1$ và $R_2$; không cần thanh ghi nháp $t$.
2. Việc chuyển $R_r$ vào $R_s$ làm rỗng $R_r$, còn copy phải giữ nó. Với $t$, mỗi đơn vị đi tới cả $R_s$ lẫn $R_t$, rồi $R_t$ được chuyển trở lại vào $R_r$. Không có bản sao thứ hai, chương trình không thể khôi phục $R_r$ mà vẫn giữ $R_s$.
3. Một dòng gọi có thể chạy nhiều lần, như dòng 3 của chương trình cho $\pi$ trong @thm:rgm-pairing-computable. Mỗi lần chạy chương trình con để lại các số trong $u_0, \dots, u_q$, còn lần chạy tiếp theo cần $0$ trong mọi thanh ghi trừ đầu vào của nó.
:::

::: answer chk:rgm-coding
1. $\pi(4, 0) = T(4) = 10$ và $\pi(0, 4) = T(4) + 4 = 14$. Vì $T(5) = 15 \le 20 < 21 = T(6)$, đường chéo là $5$, $n = 5$ và $m = 0$, nên $20 = \pi(0, 5)$.
2. $3 - 1 = 2 = \pi(0, 1)$ và $1 - 1 = 0$ là mã của dãy rỗng, nên $3$ là mã của $(0, 0)$. $5 - 1 = 4 = \pi(1, 1)$, nên $5$ là mã của $(1, 0)$.
3. Các mã là $1, 2, 3, 4, 5, 6, 7$. Chữ cái cuối cùng của $13$ là $((13 - 1) \bmod 2) + 1 = 1$, và phần còn lại có mã $6$, tức là $22$. Vậy $13$ là mã của $221$, và quả thật $2 \cdot 4 + 2 \cdot 2 + 1 = 13$.
:::

::: answer chk:rgm-decidable
1. Cả hai đều quyết định được. Chương trình rỗng tính hằng $0$, hàm chỉ thị của tập rỗng, và $\mathrm{inc}(0)$ tính hằng $1$, hàm chỉ thị của $\mathbb{N}$.
2. Tập $\{ 1, 2, 3, \dots \}$ là vô hạn, với phần bù hữu hạn $\{ 0 \}$. Các số chẵn tạo thành một tập vô hạn, với phần bù vô hạn là các số lẻ.
3. Không: các giá trị của nó là $5$ và $0$, không phải $1$ và $0$, nên nó không tính $\chi$ của các số nguyên tố. Nhưng các số nguyên tố là quyết định được: chương trình macro $R_1 \leftarrow P(R_1)$ theo sau bởi chương trình $P_{24}$ của @sec:rgm-counting, chương trình biến $5$ thành $1$ và $0$ thành $0$, tính hàm chỉ thị của chúng.
:::

::: answer chk:rgm-counting
1. $3 = 2 \cdot 1 + 1$ là $\mathrm{inc}(1)$. $4 = 2 \cdot 1 + 2$ và $1 = \pi(1, 0)$, nên $4$ là $\mathrm{dec}(1, 0)$. $8 = 2 \cdot 3 + 2$ và $3 = \pi(2, 0)$, nên $8$ là $\mathrm{dec}(2, 0)$.
2. $3 - 1 = 2 = \pi(0, 1)$, nên $P_3$ là $\mathrm{halt}, \mathrm{halt}$. $4 - 1 = 3 = \pi(2, 0)$ và $\#2$ là $\mathrm{dec}(0, 0)$, nên $P_4$ là $\mathrm{dec}(0, 0)$, lệnh nhảy tới $0$ ngay lập tức. Cả hai đều tính hằng $0$.
3. Đặt $f(e) \simeq \varphi_e(e) + 1$. Ở chỗ $\varphi_e(e)$ xác định, $f(e) \neq \varphi_e(e)$. Ở chỗ nó không xác định, $f(e)$ cũng không xác định, nên $f$ và $\varphi_e$ trùng nhau tại $e$, và lập luận không cho ra sự khác nhau nào. Vậy $f$ không xác định đúng tại các $e$ với $\varphi_e(e) \uparrow$. Chương 6 chứng minh rằng $f$ là tính được.
:::

## Bài tập

::: solution exr:rgm-add-trace
Lần chạy mất $20 = 3 \cdot 2 + 3 \cdot 4 + 2$ bước và dừng với $6$ trong $R_0$.

| $t$ | $\ell$ | $R_0$ | $R_1$ | $R_2$ | $t$ | $\ell$ | $R_0$ | $R_1$ | $R_2$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 0 | 2 | 4 | 11 | 5 | 3 | 0 | 2 |
| 1 | 2 | 0 | 1 | 4 | 12 | 6 | 4 | 0 | 2 |
| 2 | 3 | 1 | 1 | 4 | 13 | 4 | 4 | 0 | 2 |
| 3 | 1 | 1 | 1 | 4 | 14 | 5 | 4 | 0 | 1 |
| 4 | 2 | 1 | 0 | 4 | 15 | 6 | 5 | 0 | 1 |
| 5 | 3 | 2 | 0 | 4 | 16 | 4 | 5 | 0 | 1 |
| 6 | 1 | 2 | 0 | 4 | 17 | 5 | 5 | 0 | 0 |
| 7 | 4 | 2 | 0 | 4 | 18 | 6 | 6 | 0 | 0 |
| 8 | 5 | 2 | 0 | 3 | 19 | 4 | 6 | 0 | 0 |
| 9 | 6 | 3 | 0 | 3 | 20 | 7 | 6 | 0 | 0 |
| 10 | 4 | 3 | 0 | 3 | | | | | |

$R_3$ giữ giá trị $0$ trong suốt lần chạy.
:::

::: solution exr:rgm-double
Chương trình
$$ 1\ \mathrm{dec}(1, 5), \quad 2\ \mathrm{inc}(0), \quad 3\ \mathrm{inc}(0), \quad 4\ \mathrm{dec}(2, 1), \quad 5\ \mathrm{halt} $$
cộng $2$ vào $R_0$ với mỗi đơn vị của $R_1$. Từ $(1; a, b, 0)$ với $b > 0$, bốn bước dẫn tới $(1; a + 2, b - 1, 0)$. Bằng quy nạp theo $j$, sau $4j$ bước cấu hình là $(1; 2j, x - j, 0)$ với $j \le x$. Sau $4x$ bước nó là $(1; 2x, 0, 0)$, và thêm một bước nữa thì nhảy tới $5$. Vậy lần chạy mất $4x + 1$ bước; trên $3$ nó mất $13$ bước.
:::

::: solution exr:rgm-empty-program
Có: @def:rgm-program cho phép $n = 0$. Cấu hình đầu tiên $(1; 0, x)$ có $\ell = 1$, không là một trong các số $1, \dots, n$ của một danh sách rỗng. Vậy nó là cấu hình dừng, và lần chạy dừng sau $0$ bước với $0$ trong $R_0$. Chương trình rỗng tính hàm hằng $0$. Các chương trình $\mathrm{halt}$ và $\mathrm{dec}(0, 0)$, tức là $P_1$ và $P_4$, cũng vậy.
:::

::: solution exr:rgm-monus-max-even
1. Chương trình Monus là
$$ 1\ \mathrm{dec}(2, 4), \quad 2\ \mathrm{dec}(1, 7), \quad 3\ \mathrm{dec}(3, 1), \quad 4\ \mathrm{dec}(1, 7), \quad 5\ \mathrm{inc}(0), \quad 6\ \mathrm{dec}(3, 4), \quad 7\ \mathrm{halt}. $$
Các lệnh 1 đến 3 lấy một đơn vị khỏi $R_1$ với mỗi đơn vị của $R_2$, và dừng với $0$ khi $R_1$ hết trước, tức là khi $x \le y$. Sau đó các lệnh 4 đến 6 chuyển phần còn lại $x - y$ của $R_1$ vào $R_0$.
2. Chương trình Max là
$$ \begin{array}{llcllcll} 1 & \mathrm{dec}(1, 5) & \quad & 5 & \mathrm{dec}(2, 11) & \quad & 9 & \mathrm{inc}(0) \\ 2 & \mathrm{inc}(0) & & 6 & \mathrm{inc}(0) & & 10 & \mathrm{dec}(3, 8) \\ 3 & \mathrm{dec}(2, 8) & & 7 & \mathrm{dec}(3, 5) & & 11 & \mathrm{halt} \\ 4 & \mathrm{dec}(3, 1) & & & & & & \end{array} $$
Các lệnh 1 đến 4 lấy một đơn vị khỏi mỗi thanh ghi $R_1$ và $R_2$ và cộng một vào $R_0$, chừng nào cả hai còn đơn vị. Nếu $R_1$ hết trước, các lệnh 5 đến 7 chuyển phần còn lại của $R_2$ vào $R_0$, thanh ghi kết thúc ở $y$. Nếu $R_2$ hết trước, ở lệnh 3, thì đơn vị đã lấy khỏi $R_1$ đã được đếm, và các lệnh 8 đến 10 chuyển phần còn lại của $R_1$ vào $R_0$, thanh ghi kết thúc ở $x$. Trên $2, 5$ nó dừng sau $19$ bước với $5$.
3. Chương trình IsEven là
$$ 1\ \mathrm{inc}(0), \quad 2\ \mathrm{dec}(1, 7), \quad 3\ \mathrm{dec}(0, 5), \quad 4\ \mathrm{dec}(2, 2), \quad 5\ \mathrm{inc}(0), \quad 6\ \mathrm{dec}(2, 2), \quad 7\ \mathrm{halt}. $$
$R_0$ bắt đầu ở $1$. Với mỗi đơn vị của $R_1$, lệnh 3 hạ $R_0$ từ $1$ xuống $0$, hoặc thấy $0$ và nhảy tới 5, lệnh nâng nó lên $1$. Vậy $R_0$ kết thúc ở $1$ khi $x$ chẵn và ở $0$ khi $x$ lẻ.
:::

::: solution exr:rgm-codes
1. Theo lũy thừa của các số nguyên tố, $2^{2} \cdot 3^{1} \cdot 5^{3} = 1500$. Theo phép ghép cặp, $\operatorname{code}(2) = 1 + \pi(2, 0) = 4$, $\operatorname{code}(0, 2) = 1 + \pi(0, 4) = 15$ và $\operatorname{code}(1, 0, 2) = 1 + \pi(1, 15) = 1 + T(16) + 15 = 152$.
2. $3$ là mã của $(0, 0)$ và $5$ là mã của $(1, 0)$, như trong @chk:rgm-coding. Với $20$: $19 = T(5) + 4 = \pi(1, 4)$, và $4$ là mã của $(2)$, nên $20$ là mã của $(1, 2)$.
3. Mã của một dãy có độ dài $k$ chia hết cho $p_1, \dots, p_k$ và không chia hết cho số nguyên tố nào khác. Số $10 = 2 \cdot 5$ chia hết cho $p_3 = 5$ nhưng không chia hết cho $p_2 = 3$.
:::

::: solution exr:rgm-squares
Số $x$ là một số chính phương đúng khi $y \cdot y = x$ với một $y \le x$ nào đó, vì $y \le y^2$ với mọi $y$. Một chương trình macro đặt $y = 0$ vào một thanh ghi và lặp lại: tính $w = y \cdot y$ bằng một lời gọi Mult; nếu $w = x$, dừng với $1$; nếu $y = x$, dừng với $0$; trong trường hợp ngược lại, cộng $1$ vào $y$. Phép thử $w = x$ đúng khi và chỉ khi $(w \mathbin{\dot -} x) + (x \mathbin{\dot -} w) = 0$, được tính bằng các lời gọi Monus và Add và được thử bằng $\mathrm{dec}$. Vòng lặp chạy nhiều nhất $x + 1$ lần, và mỗi lời gọi đều dừng vì Mult, Monus và Add là toàn phần, nên chương trình dừng trên mọi đầu vào với $\chi(x)$, trong đó $\chi$ là hàm chỉ thị của các số chính phương.
:::

::: solution exr:rgm-halts-even
Chương trình HaltsIfEven của @sec:rgm-decidable lấy $2$ khỏi $R_1$ trong mỗi vòng, dừng khi $R_1$ bằng $0$ ở lệnh 1, và nhảy tới vòng lặp $5\ \mathrm{dec}(2, 5)$ khi $R_1$ hết ở lệnh 2. Với các bội của $3$:
$$ 1\ \mathrm{dec}(1, 5), \quad 2\ \mathrm{dec}(1, 6), \quad 3\ \mathrm{dec}(1, 6), \quad 4\ \mathrm{dec}(2, 1), \quad 5\ \mathrm{halt}, \quad 6\ \mathrm{dec}(2, 6). $$
Mỗi vòng lấy $3$ khỏi $R_1$. Lần chạy dừng khi $R_1$ bằng $0$ ở đầu một vòng, và lặp ở 6 khi $R_1$ hết giữa một vòng, tức là khi $x$ không là một bội của $3$.
:::

::: solution exr:rgm-bounded
1. Một cấu hình không dừng của lần chạy có $\ell \in \{ 1, \dots, n \}$ và các thanh ghi trong $\{ 0, \dots, B \}$, nên có nhiều nhất $N = n(B + 1)^{m + 1}$ cấu hình như vậy. Nếu không cấu hình nào trong $c_0, \dots, c_N$ là cấu hình dừng, thì $N + 1$ cấu hình này nhận nhiều nhất $N$ giá trị, và có hai cấu hình bằng nhau.
2. Không có $\mathrm{inc}$, không thanh ghi nào vượt quá giá trị của nó lúc bắt đầu, nên phần 1 áp dụng được với $B$ là đầu vào lớn nhất.
3. Chương trình $1\ \mathrm{inc}(0)$, $2\ \mathrm{dec}(1, 1)$ trên đầu vào $0$: lệnh 2 luôn nhảy tới 1, và $R_0$ tăng $1$ sau mỗi hai bước. Vậy lần chạy không bao giờ dừng, và không có hai cấu hình nào bằng nhau. Div trên $x, 0$ là một ví dụ khác.
:::

::: solution exr:rgm-padding
Cho $P = P_e$ có $n$ lệnh. Đổi mỗi lệnh nhảy $\mathrm{dec}(r, k)$ với $k \notin \{ 1, \dots, n \}$ thành $\mathrm{dec}(r, n + 1)$, và thêm $j + 1$ lệnh $\mathrm{halt}$ vào cuối, với $j = 0, 1, 2, \dots$. Mỗi chương trình mới có cùng các lần chạy như $P$ trên các thanh ghi, từng bước một, với một thay đổi. Ở chỗ $P$ dừng do một bước nhảy ra ngoài phạm vi hoặc do chạy quá lệnh $n$, chương trình mới tới lệnh $n + 1$, là $\mathrm{halt}$. Vậy nó tính $\varphi_e$. Các chương trình với các $j$ khác nhau có độ dài khác nhau, nên theo @prop:rgm-numbering chúng có các số khác nhau.
:::

::: solution exr:rgm-pairing-proof
Với chương trình cho $\pi$: các dòng 1 và 2 cho $R_0 = n$ và $R_3 = d = m + n$. Khẳng định: mỗi lần lần chạy tới dòng 3 với $R_3 = j$, nó có $R_0 = n + T(d) - T(j)$. Điều này đúng với $j = d$. Dòng 3 cộng thêm $j$, cho $n + T(d) - T(j - 1)$ khi $j \ge 1$. Nếu $j \ge 1$, dòng 4 hạ $R_3$ xuống $j - 1$ và dòng 5 quay về dòng 3, và khẳng định đúng với $j - 1$. Nếu $j = 0$, dòng 3 cộng thêm $0$ và dòng 4 nhảy tới dòng 6. Khi đó $R_0 = n + T(d) - T(0) = \pi(m, n)$. Lần chạy tới $j = 0$ sau $d$ vòng, nên nó dừng.

Với UnpairFst, khẳng định: sau $i \le z$ vòng của các lệnh 1 đến 8, lần chạy ở lệnh 1 với $R_1 = z - i$, $(R_0, R_2) = (\pi_1(i), \pi_2(i))$ và $R_3 = 0$. Điều này đúng với $i = 0$, vì $\pi(0, 0) = 0$. Trong vòng $i + 1$, lệnh 1 hạ $R_1$. Nếu $R_0 = m > 0$, các lệnh 2 đến 4 cho $(m - 1, n + 1)$. Nếu $R_0 = 0$, lệnh 2 nhảy tới 5, lệnh cho $R_2 = n + 1$, và các lệnh 6 đến 8 chuyển $R_2$ vào $R_0$ và nhảy tới 1 khi $R_2 = 0$, cho $(n + 1, 0)$. Trong cả hai trường hợp, cặp mới là $\operatorname{next}(\pi_1(i), \pi_2(i))$, là cặp có số $i + 1$. Sau $z$ vòng, lệnh 1 thấy $R_1 = 0$ và nhảy tới 9.
:::

::: solution exr:rgm-sequence-proof
Các phần 1 và 2 đã được chứng minh trong bài. Với phần 3, chương trình cho $\operatorname{entry}$, với $z$ trong $R_1$ và $i$ trong $R_2$, là
$$ \begin{array}{llcll} 1 & \mathrm{dec}(1, 8) & \quad & 5 & R_1 \leftarrow \mathrm{UnpairSnd}(R_1) \\ 2 & \mathrm{dec}(2, 8) & & 6 & \mathrm{goto}\ 1 \\ 3 & \mathrm{dec}(2, 7) & & 7 & R_0 \leftarrow \mathrm{UnpairFst}(R_1) \\ 4 & \mathrm{inc}(2) & & 8 & \mathrm{halt} \end{array} $$
Khẳng định: mỗi lần lần chạy tới dòng 1, với một $j \ge 1$ nào đó, thanh ghi $R_1$ chứa mã của $(a_j, \dots, a_k)$, $R_2 = i - j + 1$ và $R_0 = 0$. Nếu $R_1 = 0$, dãy đã hết trước phần tử thứ $i$, và dòng 1 dừng với $0$. Trong trường hợp ngược lại, dòng 1 để lại $\pi(a_j, \operatorname{code}(a_{j + 1}, \dots))$ trong $R_1$. Nếu $R_2 = 0$, điều chỉ xảy ra khi $i = 0$, dòng 2 dừng với $0$. Nếu $R_2 = 1$, tức là $j = i$, dòng 3 nhảy tới 7, dòng đặt $a_j = a_i$ vào $R_0$. Nếu $R_2 \ge 2$, các dòng 2 tới 4 hạ $R_2$ đi một, và dòng 5 thay $R_1$ bằng mã của $(a_{j + 1}, \dots, a_k)$, nên khẳng định đúng với $j + 1$. Mỗi vòng hạ $R_1$, vì $\pi_2(z - 1) < z$, nên lần chạy dừng.
:::

::: solution exr:rgm-closure-proof
Với phần bù, chương trình macro
$$ 1\ R_{k + 1} \leftarrow P_A(R_1, \dots, R_k), \quad 2\ \mathrm{dec}(k + 1, 4), \quad 3\ \mathrm{halt}, \quad 4\ \mathrm{inc}(0), \quad 5\ \mathrm{halt} $$
dừng với $0$ khi $\chi_A(x) = 1$ và với $1$ khi $\chi_A(x) = 0$. Với phép giao, gọi $P_A$ và nhảy tới một lệnh $\mathrm{halt}$ cuối cùng với $R_0 = 0$ khi giá trị là $0$; sau đó làm tương tự với $P_B$; rồi $\mathrm{inc}(0)$ và dừng. Với phép hợp, dừng với $1$ ngay khi một trong hai lời gọi cho $1$, và với $0$ khi không lời gọi nào như vậy.

Với phép tìm kiếm bị chặn, với $x$ trong $R_1$, đặt $y = 0$ vào $R_2$ và lặp lại như sau. Gọi $P_A$ trên $R_1, R_2$. Nếu giá trị là $1$, dừng với $1$; nếu $R_2 = R_1$, dừng với $0$; trong trường hợp ngược lại, cộng $1$ vào $R_2$. Phép thử $R_2 = R_1$ được làm như trong @exr:rgm-squares. Vòng lặp chạy nhiều nhất $x + 1$ lần, và mỗi lời gọi đều dừng.
:::

::: solution exr:rgm-nth-prime
Chương trình macro NthPrime của gói là
$$ 1\ \mathrm{dec}(1, 6), \quad 2\ \mathrm{inc}(2), \quad 3\ R_3 \leftarrow \mathrm{IsPrime}(R_2), \quad 4\ \mathrm{dec}(3, 2), \quad 5\ \mathrm{goto}\ 1, \quad 6\ \mathrm{copy}(2, 0), \quad 7\ \mathrm{halt}. $$
$R_2$ chạy qua các ứng viên $1, 2, 3, \dots$, và $R_1$ đếm ngược các số nguyên tố còn phải tìm. Các dòng 2 đến 4 chuyển sang ứng viên tiếp theo cho tới khi gặp một số nguyên tố; khi đó dòng 5 quay về dòng 1, dòng đếm nó. Khi $R_1$ bằng $0$, số nguyên tố tìm được cuối cùng nằm trong $R_2$, và dòng 6 sao chép nó vào $R_0$. Với $n = 0$, dòng 1 nhảy ngay tới 6 và cho $0$. Phép tìm kiếm giữa hai số nguyên tố kết thúc, vì có vô hạn số nguyên tố (định lý Euclid), nên lần chạy dừng trên mọi đầu vào. Phần khai triển có $131$ lệnh, và trên $5$ nó dừng với $11$ sau $6283$ bước.
:::

::: solution exr:rgm-search
Cho $F$ tính $f$. Chương trình macro
$$ 1\ R_3 \leftarrow F(R_1, R_2), \quad 2\ \mathrm{dec}(3, 5), \quad 3\ \mathrm{inc}(2), \quad 4\ \mathrm{goto}\ 1, \quad 5\ \mathrm{copy}(2, 0), \quad 6\ \mathrm{halt} $$
thử $y = 0, 1, 2, \dots$ trong $R_2$. Mỗi lời gọi đều dừng, vì $f$ là toàn phần. Nếu $f(x, y) = 0$ với một $y$ nào đó, lần chạy dừng tại $y$ nhỏ nhất như vậy với $y$ trong $R_0$. Nếu không có giá trị nào như vậy, nó chạy mãi mãi, và $g(x)$ không xác định. Vậy chương trình tính $g$.

Với $f(x, y) = 1$, $g$ là hàm rỗng. Với $f(x, y) = (x + 1) \mathbin{\dot -} (y + 1)^2$, một hàm tính được, ta có $f(x, y) = 0$ đúng khi $(y + 1)^2 > x$, và $y$ nhỏ nhất như vậy là $\lfloor \sqrt{x} \rfloor$.
:::

::: solution exr:rgm-lambek
1. Bàn tính của Lambek có các vị trí chứa các con tính, không có giới hạn. Hai phép toán của nó là thêm một con tính vào một vị trí, và lấy một con tính khỏi một vị trí, với một lối ra thứ hai khi vị trí rỗng. Đó là $\mathrm{inc}$ và $\mathrm{dec}$; lối ra của sơ đồ đóng vai trò của $\mathrm{halt}$.
2. Sơ đồ của Mult là @fig:rgm-flowchart, với một nút cho mỗi $\mathrm{inc}$ và $\mathrm{dec}$ và không có nút nào cho “đi tới”: trong một sơ đồ, một mũi tên có thể đi tới bất cứ đâu, nên không cần thanh ghi $z$.
3. Lambek dựng các sơ đồ cho các hàm hợp bằng cách nối các sơ đồ với các vị trí mới, và sao chép các đối số trước, như lời gọi của @prop:rgm-macro làm. Phép đệ quy và phép tìm kiếm là các vòng lặp trong sơ đồ, như trong @exr:rgm-nth-prime và @exr:rgm-search.
:::

::: solution exr:rgm-shepherdson
1. Các lệnh gần với lệnh của ta nhất là cộng $1$ vào một thanh ghi, trừ $1$ khỏi một thanh ghi, và nhảy khi một thanh ghi rỗng. Các lệnh của ta là macro trên các lệnh của họ và các lệnh của họ là macro trên các lệnh của ta. Một bước nhảy khi thanh ghi rỗng mà không thay đổi gì là $\mathrm{dec}(r, k)$ theo sau bởi $\mathrm{inc}(r)$ trên nhánh đã trừ. Còn $\mathrm{dec}(r, k)$ là một phép thử theo sau bởi một phép trừ.
2. Các tập lớn hơn của họ có các lệnh để xóa và sao chép, và họ chứng minh rằng mỗi lệnh như vậy là một khối của tập nhỏ, như @alg:rgm-expand làm với clear và copy. Các chương trình con của họ là các lời gọi của @prop:rgm-macro.
3. Họ chứng minh rằng các máy của họ tính đúng các hàm đệ quy bộ phận: mọi hàm đệ quy bộ phận, bằng cách dựng các chương trình cho phép hợp, phép đệ quy và phép tìm kiếm, và chỉ các hàm đó, bằng cách mã hóa các lần chạy. Chương 4 chứng minh cả hai chiều cho máy thanh ghi.
:::

::: solution exr:rgm-compute
1. Phép thử `TestStatedRuns` kiểm tra mỗi số bước và mỗi giá trị mà bài nêu. Trong số đó có Add trên $3, 2$ trong $17$ bước, Mult trên $3, 4$ trong $94$, Monus trên $5, 2$ trong $17$, Div trên $17, 5$ trong $124$, Rem trên $17, 5$ trong $138$, và các trường hợp khác.
2. Phép thử `TestPrograms` kiểm tra $x(7y + 3) + 1$ với $x, y \le 12$; với cận $20$ thay cho $12$, phép kiểm tra cũng qua.
3. Đó là $P_2 = \mathrm{inc}(0)$, $P_5 = \mathrm{inc}(0), \mathrm{halt}$, $P_{14} = \mathrm{inc}(0), \mathrm{halt}, \mathrm{halt}$ và $P_{18} = \mathrm{inc}(1), \mathrm{inc}(0)$.
:::

::: solution exr:rgm-lean
Phép ghép cặp của Mathlib là của Szudzik: $\mathtt{pair}(a, b) = b^2 + a$ khi $a < b$, và $a^2 + a + b$ trong trường hợp ngược lại, nên `Nat.pair 3 5 = 25 + 3 = 28`, và `decide` tính được nó. `Nat.unpair_pair` nói rằng phép tách cặp đảo ngược phép ghép cặp, điều cho ta tính đơn ánh, và `Nat.pair_unpair` nói rằng mọi số đều là một cặp, điều cho ta tính toàn ánh. Tệp đã được kiểm tra với Mathlib.

```lean
import Mathlib

example : Nat.pair 3 5 = 28 := by decide

example : Nat.unpair (Nat.pair 3 5) = (3, 5) := Nat.unpair_pair 3 5

theorem pair_bijective : Function.Bijective (fun p : ℕ × ℕ => Nat.pair p.1 p.2) := by
  constructor
  · rintro ⟨a, b⟩ ⟨c, d⟩ h
    have := congrArg Nat.unpair h
    simpa [Nat.unpair_pair] using this
  · intro z
    exact ⟨Nat.unpair z, Nat.pair_unpair z⟩
```
:::
