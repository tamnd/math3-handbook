---
title: "Mã hóa bằng phép chia"
source: content/D5-coding-theory/06-cyclic-codes/03-cycc-encoding.md
source_hash: "acad764c"
translator: agent
reviewed_by: ""
---

Tích $m(x) g(x)$ mã hóa một thông điệp $m$ nhưng che mất nó. Còn phép chia thì cho ra một từ mã chứa chính thông điệp.

## Thông điệp ở cuối từ

::: proposition prop:cycc-encoding (Mã hóa bằng phép chia)
Cho $C$ là một mã cyclic độ dài $n$ và số chiều $k \ge 1$ với đa thức sinh $g$ bậc $r = n - k$. Cho $m = m_0 + \dots + m_{k-1} x^{k-1}$ là một thông điệp. Khi đó
$$ c(x) = x^r m(x) - \bigl( x^r m(x) \bmod g(x) \bigr) $$
là từ mã duy nhất có $k$ chữ cái cuối là $m_0, \dots, m_{k-1}$.
:::

::: proof
Đặt $\rho = x^r m \bmod g$ (@thm:pring-division). Khi đó $g$ chia hết $x^r m - \rho$, một đa thức có bậc nhỏ hơn $n$, nên $c$ là một từ mã. Đa thức $\rho$ bằng 0 hoặc có bậc nhỏ hơn $r$. Vậy các vị trí $r, \dots, n - 1$ chứa thông điệp. Hiệu của hai từ mã có cùng $k$ chữ cái cuối có bậc nhỏ hơn $r$ hoặc bằng 0. Vì $g$ chia hết hiệu đó, nó bằng 0.
:::

::: lean prop:cycc-encoding
:::

::: example ex:cycc-encode (Một thông điệp bốn bit)
Cho $g = 1 + x + x^3$ và thông điệp $1011$, tức là $m = 1 + x^2 + x^3$. Modulo $g$, ta có $x^3 = 1 + x$, $x^5 = 1 + x + x^2$ và $x^6 = 1 + x^2$. Vậy $x^3 m = x^3 + x^5 + x^6$ có số dư 1, và từ mã là $1001011$.
:::

## Thanh ghi

Một [[linear-feedback-shift-register|thanh ghi dịch phản hồi tuyến tính]] đồng thời đọc thông điệp sẽ tính được số dư. Trạng thái của nó là một đa thức $s$ bậc nhỏ hơn $r$.

::: algorithm alg:cycc-encode (Mã hóa bằng thanh ghi dịch)
1. đầu vào: một đa thức monic $g$ bậc $r \ge 1$ chia hết $x^n - 1$, và thông điệp $m_0, \dots, m_{k-1}$ với $k = n - r$
2. $s_j \leftarrow 0$ với $j = 0, \dots, r - 1$
3. với $i = k - 1, \dots, 0$:
4. | $t \leftarrow m_i + s_{r-1}$
5. | $s_j \leftarrow s_{j-1} - t g_j$ với $j = r - 1, \dots, 1$, và $s_0 \leftarrow - t g_0$
6. trả về từ mã $(-s_0, \dots, -s_{r-1}, m_0, \dots, m_{k-1})$
:::

Sau bước $i$, trạng thái là số dư của $x^r (m_i + m_{i+1} x + \dots + m_{k-1} x^{k-1-i})$ modulo $g$. Bước tiếp theo thay tổng $P$ bằng $xP + m_i$. Modulo $g$, với $x^r P \equiv s$, ta có
$$ x^r (xP + m_i) \equiv x s + m_i x^r = s_0 x + \dots + s_{r-2} x^{r-1} + (s_{r-1} + m_i) x^r , $$
và $x^r \equiv - (g_0 + \dots + g_{r-1} x^{r-1})$. Đây là quy tắc của các dòng 4 và 5, nên thuật toán đúng.

Hàm `Encode` trong `examples/D5/cyclic` làm đúng việc này. Với $q = 2$, mạch có $r$ ô nhớ và nhiều nhất $r$ cổng XOR, và nó cần một bước cho mỗi bit của thông điệp (@fig:cycc-encoder). Với đầu vào 0, nó là thanh ghi của A5 (@def:ffld-lfsr).

::: figure fig:cycc-encoder {fig=d5-cycc-encoder width=0.95}
Thanh ghi cho $g = 1 + x + x^3$ (trái), và các trạng thái của nó với thông điệp $1011$ trong @ex:cycc-encode (phải). Các bit đi vào từ $m_3$ xuống $m_0$. Trạng thái cuối $100$ cho các bit kiểm tra.
:::

## Hội chứng là một số dư

Cho $1 \le r = \deg g$. Các từ $y$ có $y \bmod g = 0$ là các từ mã, theo @thm:cycc-generator. Ánh xạ $y \mapsto y \bmod g$ là tuyến tính và toàn ánh lên các đa thức bậc nhỏ hơn $r$. Trong tọa độ, nó là $y \mapsto H y^{\mathsf T}$, trong đó cột $i$ của $H$ chứa các hệ số của $x^i \bmod g$. Các $r$ cột đầu tiên tạo thành ma trận đơn vị, nên $H$ là một ma trận kiểm tra chẵn lẻ, và $y \bmod g$ là [[syndrome|hội chứng]] của $y$ (@def:lcod-syndrome).

Vậy bên nhận cũng tìm hội chứng bằng một phép chia. Với $g = 1 + x + x^3$, ma trận $H$ chính là ma trận của @eq:cycc-seven-h.

## Cụm lỗi

Một vết xước trên đĩa làm thay đổi các chữ cái nằm gần nhau.

::: definition def:cycc-burst (Cụm lỗi)
Cho $e \ne 0$ là một từ độ dài $n$, với các vị trí xếp trên một đường tròn. Độ dài của $e$ xem như một **cụm lỗi** là số $b$ nhỏ nhất sao cho có $b$ vị trí liên tiếp $i, i + 1, \dots, i + b - 1$, đọc theo modulo $n$, chứa mọi chữ cái khác không của $e$.
:::

::: lean def:cycc-burst
:::

Khi các vị trí đi qua chỗ từ $n - 1$ sang 0, ta còn gọi nó là một cụm lỗi cyclic (@fig:cycc-burst).

::: figure fig:cycc-burst {fig=d5-cycc-burst width=0.6}
Một từ độ dài 15 có các chữ cái khác không tại các vị trí 13, 14 và 2. Nó là một cụm lỗi độ dài 5, trên các vị trí 13, 14, 0, 1, 2. Mã nhị phân với $g = 1 + x + x^4$ phát hiện mọi cụm lỗi có độ dài nhiều nhất là 4.
:::

::: proposition prop:cycc-burst (Mã cyclic phát hiện cụm lỗi) {lean="none: chứng minh cần các phép dịch vòng đưa một cụm lỗi lên đầu, cùng với bậc của đa thức sinh; chứng minh dài"}
Cho $C$ là một mã cyclic $[n, k]_q$. Không có từ mã khác không nào là một cụm lỗi độ dài nhiều nhất $n - k$. Vậy $C$ phát hiện mọi cụm lỗi có độ dài nhiều nhất là $n - k$. Nếu $1 \le k < n$ thì có một từ mã là cụm lỗi độ dài $n - k + 1$.
:::

::: proof
Cho $e$ là một cụm lỗi độ dài $b \le n - k$ bắt đầu tại vị trí $i$. Trong $R_n$, ta có $e = x^i f(x)$ với một đa thức $f \ne 0$ bậc nhiều nhất $b - 1$. Lớp của $x$ là phần tử khả nghịch, vì $x \cdot x^{n-1} = 1$. Nếu $e \in C$ thì $f = x^{-i} e \in C$, và $g$ chia hết $f$ theo @thm:cycc-generator. Nhưng $\deg f \le n - k - 1 < \deg g$, và $f \ne 0$. Điều này mâu thuẫn. Vậy $e \notin C$.

Khi đó, nếu $c \in C$ được gửi đi thì từ nhận được $c + e$ không thuộc $C$, và bên nhận thấy có lỗi.

Với $1 \le k < n$, mọi chữ cái khác không của từ $g$ nằm tại các vị trí $0, \dots, n - k$. Vậy độ dài của nó xem như một cụm lỗi nhiều nhất là $n - k + 1$, và theo phần đầu, độ dài đó đúng bằng giá trị này.
:::

Một cụm lỗi dài hơn bị bỏ sót thường xuyên đến mức nào? Cho $r = n - k \ge 1$ và $k \ge 1$. Cố định $r + 1$ vị trí liên tiếp, và xét các từ chỉ có chữ cái khác không ở đó, với chữ cái khác không ở cả hai đầu. Có $(q - 1)^2 q^{r-1}$ từ như vậy. Các từ mã trong số đó là $q - 1$ bội của một phép dịch vòng của $g$. Vậy tỉ lệ bị bỏ sót là $1/((q - 1) q^{r-1})$. Với $q = 2$ và $r = 32$, tỉ lệ này là $2^{-31}$.

## Kiểm tra dư vòng

Các mạng, đĩa và định dạng tệp nối thêm $r$ bit kiểm tra vào một khối, tính bằng số dư của phép chia cho một đa thức $g$ cố định bậc $r$. Đây là phép kiểm tra dư thừa vòng, hay CRC. Nếu $x$ có cấp $n$ modulo $g$ thì các khối đúng gồm $L \le n$ chữ cái tạo thành một mã cyclic độ dài $n$, được rút ngắn tại $n - L$ vị trí (@def:hgol-shortened). Với $g(0) \ne 0$ và mọi $L$, đa thức $g$ không chia hết $x^i f$ với $f \ne 0$ và $\deg f < r$. Vậy mọi cụm lỗi độ dài nhiều nhất $r$ không vượt qua cuối khối đều được phát hiện.

::: example ex:cycc-crc (Một phép kiểm tra 32 bit)
Giao thức iSCSI cho đĩa trên mạng dùng một đa thức $g$ bậc 32 với các hệ số $\texttt{11EDC6F41}$ trong cơ số 16, lũy thừa cao nhất đứng đầu. Phép thử `TestCRC` cho thấy $x + 1$ chia hết $g$ và $x$ có cấp $2^{31} - 1$ modulo $g$. Vậy mọi số lẻ lỗi đều được phát hiện. Trong một khối có nhiều nhất $2^{31} - 1$ bit, hai lỗi được phát hiện, vì $g$ không chia hết $x^i + x^j$.
:::

Trong thực tế, thanh ghi thường bắt đầu từ một giá trị khác 0, và các bit kiểm tra bị đảo. Với một độ dài cố định, điều này cộng một từ cố định vào mọi từ mã, nên các lỗi được phát hiện vẫn như cũ.

::: check chk:cycc-encoding
1. Mã hóa thông điệp $0001$ với $g = 1 + x + x^3$.
2. Từ $1111011$ được nhận, và $g = 1 + x + x^3$. Tìm hội chứng của nó và lỗi đơn giải thích hội chứng đó.
3. Từ $e$ độ dài 7 có các chữ cái khác không đúng tại 0 và 3. Độ dài của nó xem như một cụm lỗi là bao nhiêu?
:::
