---
title: Mã hóa
source: content/F5-computability/01-register-machines/05-rgm-coding.md
source_hash: "dd29ec03"
translator: agent
reviewed_by: ""
---

Một thanh ghi chứa một số tự nhiên. Các thuật toán làm việc trên các cặp, các danh sách, các xâu và các công thức. Mục này mã hóa tất cả những thứ đó bằng các số đơn lẻ, sao cho một chương trình có thể dựng mã và đọc các phần của nó. Sau mục này, một hàm trên các danh sách hay các xâu là tính được khi hàm tương ứng trên các mã là tính được, và cuốn sách chỉ làm việc với các số.

## Cặp

F1 đã đếm $\mathbb{N}^2$ bằng phép ghép cặp
$$ \pi(m, n) = T(m + n) + n, \qquad T(d) = \frac{d(d + 1)}{2}, $$ {#eq:rgm-pairing}
và đã chứng minh rằng $\pi \colon \mathbb{N}^2 \to \mathbb{N}$ là một song ánh (@prop:card-pairing). Các cặp với $m + n = d$ tạo thành đường chéo thứ $d$ của lưới. Chúng nhận $d + 1$ số từ $T(d)$ tới $T(d) + d = T(d + 1) - 1$, theo thứ tự $(d, 0), (d - 1, 1), \dots, (0, d)$. Vậy các cặp xếp theo thứ tự các số của chúng tạo thành đường đi của @fig:rgm-pairing: từ $(m, n)$, cặp tiếp theo là
$$ \operatorname{next}(m, n) = \begin{cases} (m - 1, n + 1) & \text{nếu } m > 0, \\ (n + 1, 0) & \text{nếu } m = 0, \end{cases} $$
và $\pi(\operatorname{next}(m, n)) = \pi(m, n) + 1$. Chẳng hạn $\pi(2, 1) = T(3) + 1 = 7$ và $\pi(3, 5) = T(8) + 5 = 41$.

Ánh xạ ngược có hai thành phần, các hàm $\pi_1$ và $\pi_2$ với $z = \pi(\pi_1(z), \pi_2(z))$ với mọi $z$. Để tính chúng, hãy tìm đường chéo $d$ của $z$, số $d$ lớn nhất với $T(d) \le z$. Khi đó $n = z - T(d)$ và $m = d - n$.

::: algorithm alg:rgm-pair (Ghép cặp và tách cặp)
1. ghép cặp: đầu vào $m, n$; trả về $T(m + n) + n$
2. tách cặp: đầu vào $z$; $d \leftarrow 0$; trong khi $T(d + 1) \le z$, $d \leftarrow d + 1$
3. $n \leftarrow z - T(d)$, $m \leftarrow d - n$; trả về $(m, n)$
:::

```go file=examples/F5/regm/code.go region=unpair
d := 0
for T(d+1) <= z {
    d++
}
n = z - T(d)
return d - n, n
```

::: figure fig:rgm-pairing {fig=f5-rgm-pairing width=1.0}
Bên trái: điểm $(m, n)$ mang số $\pi(m, n) = T(m + n) + n$ của nó. Đường đi đi lên mỗi đường chéo $m + n = d$ từ $(d, 0)$ tới $(0, d)$ rồi nhảy tới $(d + 1, 0)$; điểm thứ $z$ của đường đi là cặp có số $z$. Bên phải: chương trình UnpairFst giữ điểm trong $R_0$ và $R_2$ và đi $z$ bước của đường đi, mỗi bước cho một đơn vị của $R_1$.
:::

::: theorem thm:rgm-pairing-computable (Phép ghép cặp là tính được) {lean="none: chứng minh cần các chương trình nhân và chia, mà thư viện này chưa phát biểu"}
Phép ghép cặp $\pi \colon \mathbb{N}^2 \to \mathbb{N}$ và các thành phần $\pi_1, \pi_2 \colon \mathbb{N} \to \mathbb{N}$ của nó là các hàm tính được.
:::

::: proof
Với $\pi$, chương trình macro
$$ \begin{array}{ll} 1 & \mathrm{copy}(2, 0) \\ 2 & R_3 \leftarrow \mathrm{Add}(R_1, R_2) \\ 3 & R_0 \leftarrow \mathrm{Add}(R_0, R_3) \\ 4 & \mathrm{dec}(3, 6) \\ 5 & \mathrm{goto}\ 3 \\ 6 & \mathrm{halt} \end{array} $$
đặt $n$ vào $R_0$ và $d = m + n$ vào $R_3$. Sau đó các dòng 3 đến 5 cộng $d$, $d - 1$, ..., $1$ vào $R_0$ và dừng khi $R_3$ bằng $0$. Vậy $R_0$ kết thúc ở $n + T(d) = \pi(m, n)$. Theo @prop:rgm-macro, $\pi$ là tính được.

Với $\pi_1$, chương trình UnpairFst của @fig:rgm-pairing bắt đầu tại cặp $(R_0, R_2) = (0, 0)$, cặp có số $0$, và đi một bước của đường đi cho mỗi đơn vị của $R_1$:
$$ \begin{array}{llcll} 1 & \mathrm{dec}(1, 9) & \quad & 6 & \mathrm{dec}(2, 1) \\ 2 & \mathrm{dec}(0, 5) & & 7 & \mathrm{inc}(0) \\ 3 & \mathrm{inc}(2) & & 8 & \mathrm{dec}(3, 6) \\ 4 & \mathrm{dec}(3, 1) & & 9 & \mathrm{halt} \\ 5 & \mathrm{inc}(2) & & & \end{array} $$
Nếu $R_0 > 0$ thì các lệnh 2 đến 4 đi từ $(m, n)$ tới $(m - 1, n + 1)$. Nếu $R_0 = 0$ thì lệnh 2 nhảy tới 5, và các lệnh 5 đến 8 cộng $1$ vào $R_2$ rồi chuyển $R_2$ sang $R_0$, tức là đi từ $(0, n)$ tới $(n + 1, 0)$. Sau $z$ bước của đường đi, cặp là cặp có số $z$, theo $\pi(\operatorname{next}(m, n)) = \pi(m, n) + 1$ và quy nạp, và $R_1 = 0$. Vậy lần chạy dừng với $\pi_1(z)$ trong $R_0$ và $\pi_2(z)$ trong $R_2$. Chương trình UnpairSnd kết thúc bằng $\mathrm{clear}(0)$ và một phép chuyển $R_2$ sang $R_0$, nên nó tính $\pi_2$.
:::

Phần khai triển của chương trình macro cho $\pi$ có $96$ lệnh, và trên đầu vào $3, 4$ nó dừng sau $4389$ bước với $\pi(3, 4) = 32$. UnpairFst trên $7$ dừng sau $47$ bước với $2$, và UnpairSnd sau $56$ bước với $1$, vì $7 = \pi(2, 1)$.

Mathlib có một phép ghép cặp khác, `Nat.pair`, với `Nat.pair 3 5 = 28` trong khi $\pi(3, 5) = 41$. Mọi song ánh $\mathbb{N}^2 \to \mathbb{N}$ mà một chương trình tính được, với một ánh xạ ngược mà một chương trình tính được, đều dùng được như nhau. Bài tập Lean của chương này dùng phép ghép cặp của Mathlib.

## Dãy hữu hạn

F2 đã mã hóa dãy $(a_1, \dots, a_k)$ bằng số $p_1^{a_1 + 1} \cdots p_k^{a_k + 1}$, với $p_i$ là số nguyên tố thứ $i$ (@def:inc-godel-number). Mã đó là đơn ánh, nhưng phần lớn các số không là mã của dãy nào: chỉ có $27$ trong các số từ $0$ tới $200$ là mã. Chương này mã hóa các dãy bằng phép ghép cặp, và mọi số trở thành mã của đúng một dãy.

::: theorem thm:rgm-sequence-coding (Mã hóa dãy) {lean="none: chứng minh cần phép ghép cặp tính được, mà thư viện này chưa phát biểu"}
Định nghĩa mã của một dãy hữu hạn các số tự nhiên bởi
$$ \operatorname{code}() = 0, \qquad \operatorname{code}(a_1, a_2, \dots, a_k) = 1 + \pi(a_1, \operatorname{code}(a_2, \dots, a_k)) \quad (k \ge 1). $$

1. Ánh xạ $\operatorname{code}$ là một song ánh từ tập các dãy hữu hạn các số tự nhiên lên $\mathbb{N}$.
2. Với mỗi $k$, hàm $(a_1, \dots, a_k) \mapsto \operatorname{code}(a_1, \dots, a_k)$ là tính được.
3. Độ dài $\operatorname{lh}(z)$ của dãy có mã $z$ là một hàm tính được của $z$, và phần tử thứ $i$ $\operatorname{entry}(z, i)$ của nó cũng vậy, với quy ước nó bằng $0$ khi $i = 0$ hoặc $i > \operatorname{lh}(z)$.
:::

::: proof
1. Ta chỉ ra bằng quy nạp mạnh theo $z$ rằng $z$ là mã của đúng một dãy. Dãy rỗng là dãy duy nhất có mã $0$, vì mọi mã khác đều ít nhất bằng $1$. Cho $z \ge 1$, và cho $(h, w) = (\pi_1(z - 1), \pi_2(z - 1))$, cặp duy nhất với $\pi(h, w) = z - 1$. Một dãy $(a_1, \dots, a_k)$ có mã $z$ đúng khi $k \ge 1$, $a_1 = h$ và $\operatorname{code}(a_2, \dots, a_k) = w$. Vì $w \le \pi(h, w) = z - 1 < z$, giả thiết quy nạp cho đúng một dãy có mã $w$, và do đó đúng một dãy có mã $z$.
2. Với $k$ cố định, mã là $k$ phép ghép cặp lồng nhau, mỗi phép theo sau bởi $\mathrm{inc}$. Một chương trình macro tính nó với các lời gọi tới chương trình cho $\pi$ của @thm:rgm-pairing-computable, và @prop:rgm-macro áp dụng được.
3. Độ dài đếm số lần có thể đi từ $z$ tới $\pi_2(z - 1)$ trước khi tới $0$. Chương trình macro
$$ 1\ \mathrm{dec}(1, 5),\quad 2\ \mathrm{inc}(0),\quad 3\ R_1 \leftarrow \mathrm{UnpairSnd}(R_1),\quad 4\ \mathrm{goto}\ 1,\quad 5\ \mathrm{halt} $$
làm việc này với $R_0$ là bộ đếm, và nó dừng vì $\pi_2(z - 1) < z$. Với phần tử, một chương trình macro với $z$ trong $R_1$ và $i$ trong $R_2$ trừ $1$ khỏi $R_1$. Trong khi $i > 1$, nó thay $R_1$ bởi $\pi_2(R_1)$ và trừ $1$ khỏi nó và khỏi $R_2$. Sau đó nó đặt $\pi_1(R_1)$ vào $R_0$. Khi $R_1$ tới $0$ trước $i$, hoặc $i = 0$, nó dừng với $0$. Chương trình EntryMacro của gói là chương trình này.
:::

@fig:rgm-prime-powers so sánh hai mã của dãy $(1, 0, 2)$. Phép ghép cặp lặp làm việc từ cuối: $1 + \pi(2, 0) = 4$, rồi $1 + \pi(0, 4) = 15$, rồi $1 + \pi(1, 15) = 152$.

::: figure fig:rgm-prime-powers {fig=f5-rgm-prime-powers width=1.0}
Hai mã của dãy $(1, 0, 2)$. Ở trên: mã của F2 bằng lũy thừa của các số nguyên tố, $2^{1 + 1} \cdot 3^{0 + 1} \cdot 5^{2 + 1} = 1500$. Ở dưới: mã của chương này, bằng phép ghép cặp lặp từ cuối, $4$, rồi $15$, rồi $152$. Mọi số là mã của đúng một dãy theo phép ghép cặp, trong khi chỉ có $27$ trong các số từ $0$ tới $200$ là mã theo lũy thừa của các số nguyên tố.
:::

## Xâu

Một xâu trên bảng chữ cái $\{ 1, 2, \dots, b \}$ là một dãy hữu hạn các chữ cái, nên nó có một mã theo @thm:rgm-sequence-coding. Một mã ngắn hơn viết xâu như một biểu diễn trong hệ cơ số $b$, với các chữ số $1, \dots, b$ thay cho $0, \dots, b - 1$. Đây là *hệ cơ số $b$ song ánh*:
$$ \operatorname{str}_b(c_1 c_2 \cdots c_k) = c_1 b^{k - 1} + c_2 b^{k - 2} + \dots + c_k, $$
và xâu rỗng có mã $0$. Chẳng hạn $\operatorname{str}_2(121) = 4 + 4 + 1 = 9$ và $\operatorname{str}_3(31) = 9 + 1 = 10$. Nếu cho phép chữ số $0$, như trong hệ cơ số $b$ thông thường, thì các xâu $1$ và $01$ sẽ có cùng một mã. Không có chữ số đó, mã là một song ánh.

::: proposition prop:rgm-strings (Xâu như các số)
Cho $b \ge 1$.

1. Ánh xạ $\operatorname{str}_b$ là một song ánh từ các xâu trên $\{ 1, \dots, b \}$ lên $\mathbb{N}$.
2. Chữ cái cuối của xâu có mã $z > 0$ là $c = ((z - 1) \bmod b) + 1$, và phần còn lại của xâu có mã $(z - c)/b$. Việc thêm chữ cái $c$ vào cuối biến mã $z$ thành $bz + c$.
3. Các hàm này của $z$, độ dài của xâu, và mã của phép ghép nối hai xâu là các hàm tính được của các mã.
:::

::: proof
1 và 2. Với $z > 0$, chữ cái cuối $c$ của một xâu có mã $z$ thỏa mãn $c \equiv z \pmod b$ và $1 \le c \le b$, và chỉ có $c = ((z - 1) \bmod b) + 1$ thỏa mãn điều đó. Phần còn lại có mã $(z - c)/b < z$. Quy nạp mạnh theo $z$, như trong @thm:rgm-sequence-coding, cho đúng một xâu với mỗi mã. Việc thêm $c$ vào cuối nhân giá trị của các chữ số phía trước với $b$ và cộng thêm $c$.

3. Các hàm của phần 2 dùng $\bmod$, phép chia, phép trừ, phép nhân và phép cộng, các phép này tính được theo @prop:rgm-div và các chương trình trước nó, và @prop:rgm-macro hợp chúng lại. Độ dài đếm số lần có thể bỏ chữ cái cuối trước khi tới $0$. Phép ghép nối của $u$ và $v$ có mã $\operatorname{str}_b(u) \cdot b^{|v|} + \operatorname{str}_b(v)$, một tích, một lũy thừa và một tổng.
:::

::: lean prop:rgm-strings
:::

Vậy, theo định nghĩa, một hàm từ các xâu tới các xâu là tính được khi hàm tương ứng trên các mã là tính được. Theo phần 3, việc chọn mã không quan trọng: việc chuyển giữa hai mã như vậy tự nó là tính được. Với $b = 1$, mã của một xâu là độ dài của nó, và xâu $1^x$ là biểu diễn một ngôi của $x$, đầu vào của các máy Turing ở Chương 2.

::: check chk:rgm-coding
1. Tính $\pi(4, 0)$, $\pi(0, 4)$ và cặp có số $20$.
2. Dãy nào có mã $3$, và dãy nào có mã $5$?
3. Viết $\operatorname{str}_2$ của các xâu $1$, $2$, $11$, $12$, $21$, $22$, $111$. Xâu nào trên $\{ 1, 2 \}$ có mã $13$?
:::
