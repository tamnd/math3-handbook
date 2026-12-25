---
title: "Một cây trong ít không gian"
source: content/D14-computational-complexity/03-space-complexity/08-spcx-tree.md
source_hash: "0f8c599e"
translator: agent
reviewed_by: ""
---

Một biểu thức dài là một cây. Để tìm giá trị của biểu thức, ta tìm giá trị của các phần rồi nối chúng lại. Việc này cần bao nhiêu bộ nhớ?

::: definition def:spcx-tree-evaluation (Bài toán tính giá trị cây) {lean="none: Mathlib chưa có những cây như vậy"}
Cho $b, d \geq 1$ và $h \geq 0$. Ta lấy một cây có gốc, trong đó mỗi đường đi từ gốc có không quá $h$ cạnh, và mỗi đỉnh $u$ có $d_u \leq d$ con $u_1, \dots, u_{d_u}$ theo một thứ tự cố định. Một lá $u$ có một *giá trị* $v_u \in \{0, 1\}^b$. Mỗi đỉnh $u$ khác có một hàm $f_u$ của $d_u$ từ có độ dài $b$, và giá trị của đỉnh này là
$$ v_u = f_u(v_{u_1}, \dots, v_{u_{d_u}}) \in \{0, 1\}^b . $$
[[tree-evaluation-problem|**Bài toán tính giá trị cây**]] yêu cầu tìm giá trị của gốc.
:::

*Tên* của một đỉnh là danh sách số thứ tự của các con trên đường đi từ gốc tới đỉnh đó. Cây có thể được cho theo hai cách. Cây có thể là một phần của đầu vào, với một từ cho mỗi lá và một bảng cho mỗi hàm $f_u$. Khi đó máy đọc các dữ liệu này trên băng đầu vào và không lưu giữ chúng. Hoặc có một máy để tính các dữ liệu này: từ tên của $u$, máy tìm $d_u$ và, nếu $u$ là một lá, giá trị của $u$. Từ tên này cùng các từ $a_1, \dots, a_{d_u}$, máy tìm $f_u(a_1, \dots, a_{d_u})$. Cách thứ nhất là một trường hợp riêng của cách thứ hai.

Phương pháp thông thường đi xuống con thứ nhất, tìm và giữ giá trị của con này, rồi đi tới con thứ hai, và cứ thế tiếp tục. Ở mỗi mức trong $h$ mức có thể có tới $d - 1$ giá trị đang chờ. Vậy phương pháp này cần tới $h (d - 1) b$ bit, và thêm một ít cho tên của đỉnh hiện tại. J. Cook và I. Mertz đã tìm ra một phương pháp trong đó các giá trị của mọi mức dùng chung một bộ nhớ [@cookmertz2024]. Khi đó mỗi mức chỉ tốn $O(\log(db))$ bit.

## Các thanh ghi đang được dùng

Cho $p$ là một số nguyên tố, và cho mỗi thanh ghi chứa một phần tử của $\mathbb{F}_p$, trường các số modulo $p$. Giả sử mọi thanh ghi của ta đều đang được dùng: chúng chứa dữ liệu của người khác. Ta được phép thay đổi chúng trong khi làm việc, nhưng cuối cùng mỗi thanh ghi phải có lại nội dung cũ. Ta gọi một thanh ghi như vậy là một [[catalytic-register|**thanh ghi xúc tác**]] (tiếng Anh: catalytic register), theo tên của chất xúc tác trong hóa học, chất tham gia vào một phản ứng và cuối cùng vẫn còn nguyên [@buhrman2014]. Một thanh ghi như vậy dùng được vào việc gì?

Giả sử hai con của một đỉnh có các giá trị $a$ và $b$, là hai bit. Ta muốn cộng $f(a, b)$ vào một thanh ghi $Z$. Hai thanh ghi khác $X$ và $Y$ chứa các số chưa biết $\tau_1$ và $\tau_2$. Ta cộng $a$ vào $X$ và cộng $b$ vào $Y$. Bây giờ chúng chứa $\tau_1 + a$ và $\tau_2 + b$, và không ai có thể đọc được $a$ và $b$ từ đó nếu không biết $\tau_1$ và $\tau_2$. Bổ đề tiếp theo cho thấy một cách làm. Ta làm việc này $p - 1$ lần, mỗi lần với một bội khác của $\tau_1$ và $\tau_2$, và các phần chưa biết triệt tiêu nhau.

::: lemma lem:spcx-dirty-sum (Phần chưa biết triệt tiêu) {lean="none: Mathlib có tổng các lũy thừa trên trường hữu hạn, nhưng chưa có dạng này cho các đa thức"}
Cho $p$ là một số nguyên tố, và cho $P$ là một đa thức $m$ biến trên $\mathbb{F}_p$ có bậc toàn phần nhỏ hơn $p - 1$. Khi đó với mọi $\tau, v \in \mathbb{F}_p^m$
$$ \sum_{\lambda = 1}^{p - 1} P(\lambda \tau + v) = -P(v) . $$
:::

::: proof
Với $\tau$ và $v$ cố định, giá trị $P(\lambda \tau + v)$ là một đa thức theo $\lambda$ có bậc không vượt quá $p - 2$. Ta viết đa thức này thành $\sum_{i=0}^{p-2} c_i \lambda^i$. Với $\lambda = 0$, ta thấy $c_0 = P(v)$. Vậy tổng cần tính là $\sum_i c_i S_i$ với $S_i = \sum_{\lambda=1}^{p-1} \lambda^i$.

Ta có $S_0 = p - 1 = -1$. Cho $1 \leq i \leq p - 2$. Đa thức $X^i - 1$ có không quá $i$ nghiệm trong trường $\mathbb{F}_p$, và có $p - 1 > i$ phần tử khác $0$. Vậy $g^i \neq 1$ với một $g \neq 0$ nào đó. Khi $\lambda$ chạy qua mọi phần tử khác $0$ thì $g \lambda$ cũng vậy. Vậy $S_i = g^i S_i$, và từ đó $S_i = 0$. Chỉ còn lại số hạng $c_0 S_0 = -P(v)$.
:::

Đối với các bit, luôn có một đa thức trùng với $f$ trên bốn cặp bit, với bậc không vượt quá $1$ theo mỗi biến:
$$ f(0,0)(1 - x)(1 - y) + f(0,1)(1 - x)y + f(1,0)x(1 - y) + f(1,1)xy . $$
Bậc toàn phần của đa thức này không vượt quá $2$, nên số nguyên tố $p = 5$ là đủ lớn.

::: example ex:spcx-registers (Ba thanh ghi)
Cho $p = 5$. Hai con có các bit $1$ và $0$, và $f(x, y) = x + y - 2xy$, bằng $1$ nếu hai bit khác nhau. Các thanh ghi chứa $X = 3$, $Y = 1$ và $Z = 2$. Với mỗi $\lambda = 1, 2, 3, 4$, ta nhân $X$ và $Y$ với $\lambda$, cộng các bit, trừ $f(X, Y)$ khỏi $Z$, rồi quay lại. Các giá trị $f(X, Y)$ là $2, 1, 3, 3$ với tổng $9 = -1$. Vậy $Z$ lần lượt là $2, 0, 4, 1, 3$, và cuối cùng $Z$ chứa $2 + 1 = 3$. Các thanh ghi $X$ và $Y$ lại chứa $3$ và $1$ (@fig:spcx-registers).
:::

::: figure fig:spcx-registers {fig=d14-spcx-registers width=0.95}
Ba thanh ghi trong @ex:spcx-registers, modulo $5$. Mỗi cột là một thời điểm, và thời gian đi từ trái sang phải. Trong mỗi vòng, $X$ và $Y$ thay đổi rồi trở về các giá trị cũ. Chỉ có $Z$ thay đổi từ vòng này sang vòng khác. Trong mỗi cột, các ô được tô màu là những ô mà bước vừa xong đã ghi vào.
:::

Đối với một cây lớn hơn, ta không có các giá trị của các con. Nhưng ta có thể *cộng* chúng vào $X$ và $Y$ bằng cùng phương pháp này, ở mức thấp hơn một bậc. Khi đó $X$ là đích, còn hai thanh ghi kia $Y$ và $Z$ đang được dùng và trở về không thay đổi. Trong Go:

```go file=examples/D14/space/space.go region=add
// Add adds s times the value of t to the register z, modulo P. The other two
// registers x and y are in use. At the end they have their old values.
func (m *Registers) Add(t *Tree, s, x, y, z int) {
    m.Calls++
    if t.Left == nil {
        m.R[z] = m.mod(m.R[z] + s*t.Bit)
        return
    }
    for l := 1; l < m.P; l++ {
        m.R[x], m.R[y] = m.mod(l*m.R[x]), m.mod(l*m.R[y])
        m.Add(t.Left, 1, y, z, x)
        m.Add(t.Right, 1, x, z, y)
        m.R[z] = m.mod(m.R[z] - s*t.poly(m.R[x], m.R[y]))
        m.Add(t.Right, -1, x, z, y)
        m.Add(t.Left, -1, y, z, x)
        m.R[x], m.R[y] = m.mod(m.inverse(l)*m.R[x]), m.mod(m.inverse(l)*m.R[y])
    }
}
```

Cả cây dùng ba thanh ghi, dù chiều cao của cây là bao nhiêu. Mỗi mức đang mở chỉ cần số $\lambda$ và vị trí trong vòng lặp. Nhưng mỗi lần gọi ở một đỉnh trong tạo ra $4 \cdot 4 = 16$ lần gọi cho các con của đỉnh đó. Vậy một cây đầy đủ có chiều cao $2$ cần $1 + 16 + 16^2 = 273$ lần gọi, và chiều cao $3$ cần $4369$ lần gọi.

## Một số nguyên tố nhỏ

Với $b$ và $d$ lớn hơn, bậc tăng lên, nên ta cần những số nguyên tố lớn hơn.

::: lemma lem:spcx-primes (Nhiều số nguyên tố nhỏ) {lean="none: Mathlib có cận cho hệ số nhị thức, nhưng chưa có phép đếm này"}
Với mỗi số nguyên $m \geq 1$, có ít nhất $\frac{m}{\log(2m)}$ số nguyên tố không vượt quá $2m$.
:::

::: proof
Xét hệ số nhị thức $\binom{2m}{m} = \prod_{i=1}^{m} \frac{m+i}{i}$. Mỗi thừa số ít nhất bằng $2$, nên $\binom{2m}{m} \geq 2^m$.

Cho $q$ là một số nguyên tố và gọi $q^e$ là lũy thừa lớn nhất của $q$ chia hết $\binom{2m}{m} = \frac{(2m)!}{m! \, m!}$. Trong các số $1, \dots, N$ có $\lfloor N / q^i \rfloor$ bội của $q^i$. Vậy $q$ chia hết $N!$ đúng $\sum_{i \geq 1} \lfloor N/q^i \rfloor$ lần, và
$$ e = \sum_{i \geq 1} \Bigl( \Bigl\lfloor \frac{2m}{q^i} \Bigr\rfloor - 2 \Bigl\lfloor \frac{m}{q^i} \Bigr\rfloor \Bigr) . $$
Mỗi số hạng là $0$ hoặc $1$, và số hạng là $0$ nếu $q^i > 2m$. Vậy $e$ không vượt quá số các $i \geq 1$ thỏa mãn $q^i \leq 2m$, và từ đó $q^e \leq 2m$. Với $q > 2m$, ta có $e = 0$.

Gọi $\pi$ là số các số nguyên tố không vượt quá $2m$. Khi đó $2^m \leq \binom{2m}{m} \leq (2m)^{\pi}$. Lấy lôgarit, ta được $m \leq \pi \log(2m)$.
:::

Với $m = 1000$, bổ đề bảo đảm có ít nhất $92$ số nguyên tố không vượt quá $2000$, vì $1000 / \log 2000 \approx 91.2$. Thực ra có $303$ số. Trong các Chương 5 và 10, bổ đề này cho nhiều số nguyên tố cùng một lúc: với mỗi $k \geq 1$ và mọi $n$ đủ lớn, có ít nhất $n$ số nguyên tố nằm giữa $n^k$ và $n^{k+2}$. Với $m = \lfloor \frac12 n^{k+2} \rfloor$, bổ đề đếm được nhiều hơn $n^k + n$ số nguyên tố.

## Định lý

Phương pháp này dùng được cho mọi cây.

::: theorem thm:spcx-cook-mertz (Cook và Mertz) {lean="none: Mathlib chưa có các lớp không gian"}
Giả sử một máy $F$ tính các dữ liệu của một cây từ một đầu vào $x$ trong không gian $\sigma$. Máy này cho các số $b$, $h$ và $d \geq 2$ như trong @def:spcx-tree-evaluation. Từ tên của một đỉnh $u$, máy cho số $d_u$ và, nếu $u$ là một lá, giá trị của $u$. Từ tên này và $a_1, \dots, a_{d_u} \in \{0, 1\}^b$, máy cho từ $f_u(a_1, \dots, a_{d_u})$. Khi đó một máy tất định tính giá trị của gốc trong không gian
$$ O(db + h \log(db) + \sigma) . $$
Nếu cây được cho dưới dạng một đầu vào có độ dài $N$, với một bảng cho mỗi $f_u$, thì không gian là $O(db + h \log(db) + \log N)$.
:::

Chứng minh viết mọi giá trị thành các vectơ trên $\mathbb{F}_p$ và viết các hàm thành các đa thức. Sau đó một thủ tục cộng giá trị của một đỉnh vào một trong hai khối thanh ghi và trả lại khối kia như cũ.

::: proof
*Bước 1, các vectơ.* Đặt $a = \lceil \log(db) \rceil$ và $M = \lceil db / a \rceil$. Vì $db \geq 2$, ta có $a \geq 1$, $M \leq db$ và $2^a \leq 2db$. Ta cắt một từ gồm $db$ bit thành $M$ mảnh, mỗi mảnh $a$ bit, mảnh cuối cùng được điền thêm các chữ số không. Ta đọc mỗi mảnh như một số trong $H = \{0, 1, \dots, 2^a - 1\}$. Vậy một từ trở thành một vectơ trong $H^M$, và ta xem đó là một vectơ trong $\mathbb{F}_p^M$. Với $y \in \{0, 1\}^b$ và $1 \leq j \leq d$, gọi $e_j(y) \in H^M$ là vectơ của từ có $y$ ở phần thứ $j$ gồm $b$ bit và có các chữ số không ở mọi chỗ khác. Khi đó vectơ của từ $a_1 a_2 \dots a_d$ là tổng $e_1(a_1) + \dots + e_d(a_d)$, vì không có hai số hạng nào có chữ số $1$ ở cùng một chỗ.

*Bước 2, các đa thức.* Cho $u$ là một đỉnh có con, và cho $1 \leq j \leq d$ và $1 \leq r \leq M$. Với $z \in H^M$, lấy các từ $a_1, \dots, a_{d_u}$ từ $d_u$ phần đầu tiên của từ ứng với $z$. Gọi $F_{u,j,r}(z)$ là thành phần thứ $r$ của $e_j(f_u(a_1, \dots, a_{d_u}))$. Nếu $u$ có ít hơn $d$ con thì các phần còn lại của $z$ không có ảnh hưởng. Đa thức
$$ P_{u,j,r}(Z_1, \dots, Z_M) = \sum_{z \in H^M} F_{u,j,r}(z) \prod_{i=1}^{M} \; \prod_{c \in H, \, c \neq z_i} \frac{Z_i - c}{z_i - c} $$
trùng với $F_{u,j,r}$ trên $H^M$, vì với $Z \in H^M$, tích này là $1$ nếu $z = Z$ và là $0$ trong trường hợp còn lại. Đa thức này có bậc không vượt quá $2^a - 1$ theo mỗi biến. Vậy bậc toàn phần của đa thức không vượt quá $M (2^a - 1) < 2 (db)^2$.

Ta cần một số nguyên tố $p$ với $p - 1 \geq 2(db)^2$. Đặt $K = 2(db)^2 + 1 \geq 9$. Theo @lem:spcx-primes với $m = K^2$, có ít nhất $\frac{K^2}{1 + 2 \log K}$ số nguyên tố không vượt quá $2K^2$. Số này lớn hơn $K$, vì $1 + 2 \log K < K$ với $K \geq 9$. Vậy có một số nguyên tố $p$ với $K < p \leq 2K^2$. Ta lấy số nhỏ nhất trong các số nguyên tố này, và tìm số đó bằng phép chia thử với các số có $O(\log(db))$ bit. Ngoài ra $p > 2^a$, nên các số khác nhau trong $H$ là khác nhau trong $\mathbb{F}_p$, và các phân số trên có nghĩa.

*Bước 3, thủ tục.* Máy có hai khối $V$ và $W$, mỗi khối gồm $M$ thanh ghi. Thủ tục $\operatorname{Add}(u, j, s, V, W)$ với $s = 1$ hoặc $s = -1$ có tác dụng như sau: thủ tục cộng $s \, e_j(v_u)$ vào $W$, và cuối cùng $V$ có lại nội dung cũ. Nếu $u$ là một lá, thủ tục cộng $s \, e_j(v_u)$ vào $W$ và không dùng $V$. Nếu $u$ có các con $u_1, \dots, u_{d_u}$, thủ tục làm những việc sau đây với mỗi $\lambda = 1, \dots, p - 1$:

- (a) thay $V$ bằng $\lambda V$;
- (b) với $i = 1, \dots, d_u$, gọi $\operatorname{Add}(u_i, i, 1, W, V)$;
- (c) với $r = 1, \dots, M$, trừ $s \, P_{u,j,r}(V)$ khỏi thanh ghi $W_r$;
- (d) với $i = 1, \dots, d_u$, gọi $\operatorname{Add}(u_i, i, -1, W, V)$;
- (e) thay $V$ bằng $\lambda^{-1} V$.

Trong các lần gọi này, hai khối đổi vai trò cho nhau: các con cộng vào $V$, và $W$ là khối đang được dùng.

Ta chứng minh tác dụng này bằng quy nạp theo chiều cao của cây bên dưới $u$. Gọi $\tau$ là nội dung của $V$ lúc đầu, và gọi $v = \sum_i e_i(v_{u_i})$ là vectơ của các giá trị của các con. Sau (a) và (b), khối $V$ chứa $\lambda \tau + v$, và $W$ có cùng nội dung như trước (b). Trong (c), khối $V$ không thay đổi. Sau (d), khối $V$ chứa $\lambda \tau$, và sau (e), khối này lại chứa $\tau$. Vậy qua tất cả các vòng, thanh ghi $W_r$ được cộng thêm
$$ -s \sum_{\lambda=1}^{p-1} P_{u,j,r}(\lambda \tau + v) = s \, P_{u,j,r}(v) , $$
theo @lem:spcx-dirty-sum, vì bậc nhỏ hơn $p - 1$. Vì $v \in H^M$, số này bằng $s$ lần thành phần thứ $r$ của $e_j(v_u)$, đúng như ta muốn.

Máy bắt đầu với các số không trong cả hai khối và gọi $\operatorname{Add}(\text{gốc}, 1, 1, V, W)$. Khi đó $W$ chứa $e_1(v_{\text{gốc}})$, và các bit của vectơ này là câu trả lời.

*Bước 4, phép đếm.* Hai khối có $2M$ thanh ghi, mỗi thanh ghi có $O(\log p) = O(\log(db))$ bit. Vì $M \leq \frac{db}{a} + 1$ và $a \geq \log(db)$, tổng cộng là $O(db)$ bit. Với mỗi lần gọi đang mở, một ngăn xếp chứa số $\lambda$, số thứ tự $i$ của con, và một dấu hiệu cho (b) hoặc (d). Như vậy cần $O(\log p + \log d) = O(\log(db))$ bit, với không quá $h + 1$ lần gọi đang mở. Mọi dữ liệu khác được suy ra từ ngăn xếp. Các số $i$ tạo thành tên của đỉnh hiện tại, số $j$ và dấu $s$ nằm ở mức cao hơn một bậc, và mức cho biết khối nào là đích.

Trong (c), máy đi qua mọi $z \in H^M$, với $Ma = O(db)$ bit cho $z$. Với mỗi $z$, máy gọi $F$ với tên của $u$ và các phần của $z$, trong không gian $\sigma$. Các tích, các tổng, các nghịch đảo modulo $p$ và các bộ đếm cần $O(\log(db))$ bit. Tổng cộng là $O(db + h \log(db) + \sigma)$. Máy dừng, vì mỗi vòng lặp đều hữu hạn và độ sâu không vượt quá $h$.

Nếu cây được cho dưới dạng một đầu vào có độ dài $N$ thì máy lần theo tên của $u$ từ gốc trở đi, với một con trỏ tới đầu vào. Máy tra một bit hoặc một phần tử của một bảng. Việc này cần $\sigma = O(\log N)$ ô cho các con trỏ, ngoài tên của đỉnh và các từ $a_1, \dots, a_{d_u}$ đã được tính ở trên.
:::

Đối với một cây có $d$ con ở mỗi đỉnh trong, một bảng có $2^{db}$ phần tử, nên $db \leq \log N$. Nếu mọi lá đều có độ sâu $h$ thì cũng có $h \leq \log N$. Vậy một cây như thế có kích thước $N$ cần không gian $O(\log N \cdot \log \log N)$, thay vì $O(\log^2 N)$ của phương pháp thông thường. S. Cook và các đồng tác giả đã đề xuất bài toán này như một ứng viên cho một tập thuộc $\mathrm{P}$ mà không thuộc $\mathrm{L}$ [@cook2012]. Vào ngày 24 tháng 12 năm 2026, người ta vẫn chưa biết bài toán này có thuộc $\mathrm{L}$ hay không.

::: check chk:spcx-tree
1. Lấy $p = 5$ và $P(x) = x^3$. Kiểm tra @lem:spcx-dirty-sum với $\tau = 1$ và $v = 1$. Vì sao bổ đề không đúng cho $P(x) = x^4$ với $\tau = 1$ và $v = 0$?
2. Một cây có $d = 2$ và $b = 8$. Tìm $a$, $M$ và cận $2(db)^2$ của bậc.
3. Vì sao thủ tục cần một lần gọi với $s = -1$ trong (d)? Thủ tục có thể giữ một bản sao của $V$ hay không?
:::
