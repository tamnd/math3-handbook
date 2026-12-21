---
title: Lời giải
source: content/F5-computability/04-partial-recursive/solutions.md
source_hash: "51162100"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:murec-minimization
1. Các giá trị là $0$ tại $x = 0$, $1$ tại $x = 1$, $3$ tại $x = 5$ và $3$ tại $x = 9$: số $y$ nhỏ nhất với $y^2 \ge x$ là $\lceil \sqrt{x} \rceil$.
2. Không ở đâu cả. Tại $x = 0$ giá trị đầu tiên $f(0, 0)$ không xác định. Với $x \ge 1$ các giá trị $f(x, 0), \dots, f(x, x - 1)$ bằng $1$, và sau đó phép tìm kiếm gặp $f(x, x)$ không xác định.
3. Phép tìm kiếm dừng tại một $y \le x$ nào đó, vì $(x + 1)^2 > x$. Vậy phép cực tiểu hóa bị chặn $\mu y \le x \, [\, (y + 1)^2 > x \,]$ của Chương 3 cho cùng giá trị, và nó là đệ quy nguyên thủy.
:::

::: answer chk:murec-partial
1. $\operatorname{proj}^2_1(x, f(x))$ không xác định ở mọi nơi, vì đối số thứ hai của nó không xác định. Phép đệ quy $h = \operatorname{Rec}(\operatorname{proj}^1_1, f')$ có $h(x, 0) = x$, và $h(x, 1) \simeq f'(x, 0, x) \simeq f(x)$ không xác định, nên $h$ xác định đúng tại các điểm $(x, 0)$.
2. $f(x) = x^2 + 1$ tăng ngặt và đệ quy nguyên thủy. Phép tìm kiếm $g(50) = \mu x \, [\, x^2 + 1 \ge 50 \,]$ dừng tại $7$, và $f(7) = 50$. Vậy $50$ là một giá trị.
3. Một việc tính giá trị chưa kết thúc sau $b$ lời gọi có thể kết thúc sau nhiều lời gọi hơn hoặc không bao giờ kết thúc. Một phép thử phân biệt được hai trường hợp này với mọi hạng thức sẽ quyết định được một phép tính có dừng hay không, và Chương 6 chứng minh rằng không chương trình nào làm được điều đó.
:::

::: answer chk:murec-compile
1. Với $k = 1$, $y = 2$ và $v = 3$: (1) $R_3 \leftarrow P(R_1, R_2)$, trong đó $P$ tính $\operatorname{proj}^2_2$; (2) $\mathrm{dec}(3, 5)$; (3) $\mathrm{inc}(2)$; (4) đi tới 1; (5) $\mathrm{copy}(2, 0)$; (6) $\mathrm{halt}$. Giá trị đầu tiên $\operatorname{proj}^2_2(x, 0) = 0$ đã bằng $0$, nên nó tính hằng $0$, một hàm toàn phần.
2. $R_c = R_{k + 1}$ nằm ngoài các đối số, nên nó chứa $0$ khi lần chạy bắt đầu. Một lời gọi chạy trong các thanh ghi mới riêng của nó và xóa chúng trước, nên điều tương tự đúng khi chương trình được gọi.
3. Lời gọi đặt $R_v$ bằng giá trị của $F$, bất kể trước đó $R_v$ chứa gì.
:::

::: answer chk:murec-from-machines
1. Xây dựng từ bên phải, $\operatorname{code}(0) = 1$, $\operatorname{code}(0, 0) = 3$, $\operatorname{code}(0, 0, 0) = 1 + \pi(0, 3) = 10$, $\operatorname{code}(0, 0, 0, 0) = 1 + \pi(0, 10) = 66$, và $\operatorname{code}(2, 0, 0, 0, 0) = 1 + \pi(2, 66) = 1 + 2\,346 + 66 = 2\,413$, mã thứ hai của hình.
2. Từ $(3; 1, 0, 0, 0)$ tới $(1; 1, 0, 0, 0)$: lệnh $3$ của Add, $\mathrm{dec}(3, 1)$, với $R_3 = 0$, nên nó nhảy tới $1$. Đó là trường hợp cuối của chứng minh, $a$ chẵn và $v = 0$.
3. Hàm trong phép tìm kiếm, $\overline{\operatorname{sg}}(\chi_{T_k}(e, x, s))$, là đệ quy nguyên thủy, nên nó xác định với mọi $s$.
:::

::: answer chk:murec-equivalence
1. $\zeta(-3) = 5$ và $\zeta(3) = 6$. Mã $8$ chẵn, nên nó là số nguyên $4$.
2. Xâu $121$ có độ dài $|z| = 3$. $S(z, 1)$ là mã của chữ cái cuối, $\operatorname{code}(1) = 2$. $S(z, 2) = \operatorname{code}(2, 1) = 13$, và $S(z, 3) = \operatorname{code}(1, 2, 1) = 119$, mã của cả xâu như một dãy các chữ cái.
3. Hai mũi tên. Hàm Ackermann-Péter là đệ quy toàn phần (@sec:murec-minimization), nên nó tính được bằng một chương trình thanh ghi theo @thm:murec-recursive-computable, và tính được bằng máy Turing theo @thm:turm-simulates-regm.
:::

::: answer chk:murec-church-turing
1. Chiều “tính được kéo theo tính được bằng một thuật toán”: một chương trình thanh ghi là một thuật toán. Chiều kia so sánh định nghĩa với khái niệm không hình thức, nên không thể chứng minh được.
2. Hàng trở thành $0\,0\,1\,1\,0\,0\,0$: ô bên trái số $1$ thấy $001$ và trở thành $1$, và số $1$ thấy $010$ và vẫn là $1$. Ô bên phải nó thấy $100$ và vẫn là $0$, và mọi ô khác thấy $000$.
3. Viết chương trình, hoặc một hạng thức, từ mô tả, với các macro, các phép mã hóa và các phép tìm kiếm của Chương 1 tới Chương 4.
:::

::: answer chk:murec-mathlib
1. `Code.id = pair left right` trả về chính `Nat.pair 5 2`, tức là số $5^2 + 5 + 2 = 32$ trong phép ghép cặp của Mathlib.
2. Quy tắc `pair`: $g \circ (f_1, f_2)$ là `comp g (pair f1 f2)`, với $g$ đọc hai đối số của nó như hai nửa của một cặp.
3. Ngân sách của `evaln` cũng chặn các đầu vào của các lời gọi: `evaln (k + 1) c n` là `none` trừ khi `n ≤ k`. Mọi lời gọi của bước đều có đầu vào lớn hơn $19$: lời gọi đầu tiên trên `Nat.pair 3 (Nat.pair 0 3)` = $84$, và lời gọi cuối trên `Nat.pair 3 (Nat.pair 3 6)` = $1\,524$.
:::

## Bài tập

::: solution exr:murec-total
Không. Với $x \le 3$ giá trị là $3 - x$. Với $x > 3$ mọi phép thử $x + y = 3$ đều xác định và sai, nên phép tìm kiếm không bao giờ dừng: trường hợp thứ nhất của @fig:murec-search. Miền xác định là $\{0, 1, 2, 3\}$.
:::

::: solution exr:murec-sqrt-ten
Các phép thử $y^2 \ge 10$ sai tại $y = 0, 1, 2, 3$, với $y^2 = 0, 1, 4, 9$, và đúng tại $y = 4$. Vậy giá trị là $4 = \lceil \sqrt{10} \rceil$, trong khi $\lfloor \sqrt{10} \rfloor = 3$. Hai hàm trùng nhau khi và chỉ khi $x$ là một số chính phương.
:::

::: solution exr:murec-half
$f^{-1}(y) = \mu x \, [\, 2x = y \,]$, xác định trên các số chẵn, với giá trị $y / 2$. Phép tìm kiếm của phần 2 là $g(y) = \mu x \, [\, 2x \ge y \,]$. Với $y = 13$ nó cho $7$ và $2 \cdot 7 = 14 \ne 13$, nên $13$ không thuộc tập giá trị. Với $y = 14$ nó cho $7$ và $2 \cdot 7 = 14$, nên $14$ thuộc tập giá trị.
:::

::: solution exr:murec-isqrt
1. Cho $r = \lfloor \sqrt{x} \rfloor$. Khi đó $(r + 1)^2 > x$, và với $y < r$, $(y + 1)^2 \le r^2 \le x$. Vậy $r$ là số $y$ nhỏ nhất với $(y + 1)^2 > x$. Vì $(x + 1)^2 > x$, số $y$ nhỏ nhất như vậy nhiều nhất bằng $x$.
2. Theo phần 1, $r(x) = \mu y \le x \, [\, (y + 1)^2 > x \,]$, phép cực tiểu hóa bị chặn của @def:prec-bounded-minimization, của một vị từ đệ quy nguyên thủy với cận $x$. Vì phép tìm kiếm dừng tại một $y \le x$ nào đó, phép tìm kiếm bị chặn tìm ra cùng số $y$, và $r$ là đệ quy nguyên thủy theo phần 5 của @thm:prec-closure.
3. $r = \operatorname{Mu}(\operatorname{sq})$ với $\operatorname{sq}(x, y) = (x + 1) \mathbin{\dot -} (y + 1)^2$, hàm bằng $0$ khi và chỉ khi $(y + 1)^2 > x$. Tại $x = 10$ các giá trị của $\operatorname{sq}$ là $10$, $7$, $2$, $0$ với $y = 0, 1, 2, 3$, nên $r(10) = 3$. Bộ tính giá trị cần $604$ lời gọi (@sec:murec-partial).
:::

::: solution exr:murec-finite-domain
1. Với $x \le 2$, $\operatorname{sg}(x \mathbin{\dot -} 2) = 0$, nên phép thử bằng $0$ tại $y = 0$ và $f(x) = 0$. Với $x \ge 3$ nó bằng $1 + y \ne 0$ với mọi $y$, và phép tìm kiếm không bao giờ dừng. Hàm bên trong phép tìm kiếm là đệ quy nguyên thủy, nên $f$ là đệ quy bộ phận.
2. Cho miền xác định là $\{a_1, \dots, a_n\}$, với các giá trị $b_1, \dots, b_n$. Hàm $g(x) = \sum_{i \le n} b_i \cdot \overline{\operatorname{sg}}(|x - a_i|)$ là đệ quy nguyên thủy và bằng $b_i$ tại $a_i$. Vị từ $D(x)$: “$x$ là một trong các số $a_1, \dots, a_n$” là đệ quy nguyên thủy, và $d(x) = \mu y \, [\, \overline{\operatorname{sg}}(\chi_D(x)) + y = 0 \,]$ bằng $0$ trên $D$ và không xác định ở nơi khác. Khi đó $f(x) \simeq g(x) + d(x)$. Với miền xác định rỗng, lấy $\mu y \, [\, x + 1 = 0 \,]$.
:::

::: solution exr:murec-composition-domain
$h$ là $x / 2$ trên các số chẵn và $q$ là $\sqrt{x}$ trên các số chính phương. Theo phần 1 của @prop:murec-composition-partial:

- $h \circ q$ xác định khi $x$ là một số chính phương có căn chẵn, tức là $x = 4m^2$, với giá trị $m$;
- $q \circ h$ xác định khi $x$ chẵn và $x / 2$ là một số chính phương, tức là $x = 2m^2$, với giá trị $m$;
- $\operatorname{zero} \circ h$ bằng $0$ trên các số chẵn và không xác định trên các số lẻ. Vậy nó không phải là hàm $\operatorname{zero}$, hàm toàn phần.
:::

::: solution exr:murec-config-code
Lần chạy là $(1; 0, 0, 1, 0)$, $(4; 0, 0, 1, 0)$, $(5; 0, 0, 0, 0)$, $(6; 1, 0, 0, 0)$, $(4; 1, 0, 0, 0)$, $(7; 1, 0, 0, 0)$, với $5 = 3 \cdot 0 + 3 \cdot 1 + 2$ bước, như @prop:rgm-add nói. Mã đầu tiên là $\operatorname{code}(1, 0, 0, 1, 0) = 32\,639$, và mã của cấu hình dừng là $\operatorname{code}(7, 1, 0, 0, 0) = 3\,648$. $U$ đọc $R_0 = 1$ trong cấu hình cuối cùng. Hai cấu hình cuối, với các mã $3\,399$ và $3\,648$, cũng là hai cấu hình cuối của lần chạy trên $1, 0$.
:::

::: solution exr:murec-goldbach
1. $G(n)$ là $n \ge 2 \wedge \neg \exists p \le 2n \, \exists q \le 2n \, [\, p \text{ nguyên tố} \wedge q \text{ nguyên tố} \wedge p + q = 2n \,]$. Các số nguyên tố là một vị từ đệ quy nguyên thủy (@prop:prec-nth-prime), và các lượng từ bị chặn giữ nguyên lớp này (@thm:prec-closure).
2. $\gamma'$ được định nghĩa bằng một phép tìm kiếm $\mu$ trên một vị từ đệ quy nguyên thủy, nên nó là đệ quy bộ phận. $\gamma'(x)$ xác định khi và chỉ khi tồn tại một phản ví dụ $n \ge x$. Vậy miền xác định là rỗng khi không có phản ví dụ nào, là $\{0, 1, \dots, n_{\max}\}$ khi phản ví dụ lớn nhất là $n_{\max}$, và là toàn bộ $\mathbb{N}$ khi có vô hạn phản ví dụ.
3. Chạy phép tìm kiếm sẽ tìm ra một phản ví dụ nếu có, nhưng không phần hữu hạn nào của lần chạy cho thấy rằng không có phản ví dụ nào: trong khi phép tìm kiếm chạy, không có gì cho biết nó có dừng hay không. Viết $\gamma'$ thành một hạng thức biến câu hỏi thành “miền xác định của hàm này có rỗng không?”, và Chương 7 chứng tỏ, bằng định lý Rice, rằng không chương trình nào trả lời câu hỏi này với mọi hàm đệ quy bộ phận. Vậy định nghĩa không cho một phương pháp nào. (Giả thuyết là một câu hỏi với một câu trả lời cố định, nên một trong hai chương trình in ra “có” và “không” là đúng; cái khó là không ai biết chương trình nào.)
:::

::: solution exr:murec-integers
1. $\zeta(-2) = 3$, $\zeta(3) = 6$ và $\zeta(-6) = 11$. Các mã $3$ và $6$ là các số nguyên $-2$ và $3$, có tích là $-6$, với mã $11$.
2. Cho $a(z) = \operatorname{quot}(z + \operatorname{rem}(z, 2), 2)$ là giá trị tuyệt đối và $n(z) = \operatorname{rem}(z, 2)$ là dấu, bằng $1$ với một số nguyên âm. Tích của các số nguyên có mã $z$ và $w$ có giá trị tuyệt đối $p = a(z) \, a(w)$, và nó âm khi $n(z) \ne n(w)$ và $p > 0$. Vậy mã của nó là $2p \mathbin{\dot -} 1$ trong trường hợp đó và $2p$ trong trường hợp ngược lại, một định nghĩa theo trường hợp từ các hàm đệ quy nguyên thủy.
:::

::: solution exr:murec-rule110
1. Cho $n = \operatorname{lh}(z)$ và $w_i = \operatorname{entry}(z, i)$, bằng $0$ với $i = 0$ và $i = n + 1$, nên hai đầu được xử lý. Giá trị mới của ô $i$ là $\operatorname{new}(z, i) = \rho(w_{i - 1}, w_i, w_{i + 1})$, trong đó $\rho$ là bảng của quy tắc 110, một định nghĩa theo tám trường hợp. Cho $N(z, 0) = 0$ và $N(z, j + 1) = \operatorname{cons}(\operatorname{new}(z, n \mathbin{\dot -} j), N(z, j))$; khi đó $N(z, j)$ mã hóa $j$ ô mới cuối cùng, và bước là $N(z, \operatorname{lh}(z))$, đệ quy nguyên thủy theo @prop:prec-coding.
2. $R(z, 0) = z$ và $R(z, t + 1) = \operatorname{step}(R(z, t))$, một phép đệ quy nguyên thủy.
3. Hàm $\operatorname{step}(e, c)$ của phần 2 của @thm:murec-step-primitive. Việc lặp nó, như ở phần 2 ở đây, là điều mà vị từ $T$ kiểm tra.
:::

::: solution exr:murec-compile-registers
1. Các dòng của chương trình cho $\operatorname{Mu}(f)$ chỉ ghi vào $R_{k + 1}$ và $R_{k + 2}$, bằng lời gọi và bằng $\mathrm{dec}$ và $\mathrm{inc}$, và vào $R_0$ bằng phép sao chép cuối. Một lời gọi chỉ thay đổi đích của nó, và một phép sao chép cũng chỉ thay đổi đích của nó, vì nó khôi phục nguồn. Chương trình cho $\operatorname{Rec}(f, g)$ ghi vào $R_{k + 2}$ bằng các lời gọi, vào $R_k$ bằng $\mathrm{dec}(k, 6)$, vào $R_{k + 1}$ bằng $\mathrm{inc}$, và vào $R_0$.
2. Với các thanh ghi mới sau $R_2$, $z = R_3$ và $t = R_4$, và đối số thứ ba $9$ rơi vào $z$. Khối sao chép của @alg:rgm-expand làm rỗng $R_0$ và chuyển một đơn vị của $R_2$ vào $R_0$ và $t$. Bước nhảy quay lại của nó, $\mathrm{dec}(z, \cdot)$, lẽ ra luôn nhảy, nhưng $R_3 = 9$, nên nó chỉ giảm $R_3$ và đi tiếp xuống dưới. Chương trình dừng sau $8$ bước với $R_0 = 1$ thay vì $7$. Với các thanh ghi mới sau $R_3$, $z = R_4$ rỗng, và chương trình trả về $7$ sau $52$ bước. Phép thử `TestExpandK` của gói `mu` chạy cả hai.
:::

::: solution exr:murec-step-clear
Số $a$ của một lệnh được giải mã theo trường hợp: $\mathrm{halt}$ với $a = 0$, $\mathrm{inc}(\operatorname{quot}(a \mathbin{\dot -} 1, 3))$ với $\operatorname{rem}(a, 3) = 1$, $\mathrm{zero}(\operatorname{quot}(a \mathbin{\dot -} 2, 3))$ với $\operatorname{rem}(a, 3) = 2$, và $\mathrm{dec}$ với $(r, j) = \pi^{-1}(\operatorname{quot}(a \mathbin{\dot -} 3, 3))$ với $\operatorname{rem}(a, 3) = 0$ và $a \ge 3$. Mọi số đều là số của đúng một lệnh, nên các chương trình vẫn được đánh số bằng các mã của danh sách. Thanh ghi và đích là các hàm đệ quy nguyên thủy của $a$, và $\operatorname{init}_k$, $\operatorname{Halt}$ và các trường hợp của $\operatorname{step}$ như trong chứng minh của @thm:murec-step-primitive, với một trường hợp nữa: với $\mathrm{zero}(r)$, $\operatorname{set}(\operatorname{set}(c, r + 2, 0), 1, \ell + 1)$. Chứng minh của @thm:murec-normal-form chỉ dùng @thm:murec-step-primitive, nên nó đúng cho máy mới mà không cần thay đổi.
:::

::: solution exr:murec-graph
1. Theo định nghĩa của $T$, có một $s$ thỏa mãn $T(e, x, s)$ khi và chỉ khi lần chạy của $P_e$ trên $x$ dừng, tức là khi $\varphi_e(x)$ xác định.
2. Nếu $\varphi_e(x) = y$, mã $s$ của lần chạy thỏa mãn $T(e, x, s)$, và $U(s)$ là nội dung của $R_0$ ở cuối, tức là $y$. Nếu $T(e, x, s)$ và $U(s) = y$ thì $s$ mã hóa lần chạy dừng, và $\varphi_e(x) = U(s) = y$.
:::

::: solution exr:murec-pair-search
Cố định $e$ với $f = \varphi^{(k)}_e$, và cho
$$ g(x, z) = \overline{\operatorname{sg}}\bigl(\chi\bigl(T_k(e, x, \pi_2(z)) \wedge U(\pi_2(z)) = \pi_1(z)\bigr)\bigr), $$
một hàm đệ quy nguyên thủy. Nếu lần chạy dừng, với mã $s$, thì đúng một $z$ có $g(x, z) = 0$, cụ thể là $z = \pi(f(x), s)$, vì $s$ là duy nhất và $U(s) = f(x)$. Phép tìm kiếm tìm ra nó, và $\pi_1(z) = f(x)$. Nếu lần chạy không dừng, không $z$ nào vượt qua phép thử, và cả hai vế đều không xác định.
:::

::: solution exr:murec-kleene1936
1. Kleene chứng minh rằng mọi hàm đệ quy tổng quát có thể được viết dưới dạng $\psi(\varepsilon y \, [\, R(x, y) \,])$, với $\psi$ đệ quy nguyên thủy và $R$ là một quan hệ đệ quy nguyên thủy, trong đó $\varepsilon y$ là ký hiệu của ông cho số $y$ nhỏ nhất [@kleene1936]. Quan hệ của ông được xây dựng cho hàm đã cho, từ hệ phương trình của hàm đó. Một vị từ có chỉ số là một đối số, đều theo hàm như $T_k$, xuất hiện trong các công trình về sau của ông, và dạng cuối cùng của nó nằm trong [@kleene1952]. $T_k$ của ta nói về các lần chạy của chương trình thanh ghi, và chỉ số $e$ của nó là số của một chương trình.
2. Một phép suy diễn một phương trình $f(\bar{x}) = \bar{y}$ từ hệ phương trình, bằng các quy tắc thế và thay thế của Herbrand và Gödel [@godel1934], được mã hóa bằng một số Gödel. Việc kiểm tra rằng một số mã hóa một phép suy diễn như vậy là đệ quy nguyên thủy, như việc kiểm tra một lần chạy ở đây, và giá trị được đọc ra từ phương trình cuối cùng, như $U$ đọc $R_0$.
:::

::: solution exr:murec-gandy1980
1. Đại thể, một trạng thái của máy là một cấu trúc hữu hạn được xây dựng từ hữu hạn bộ phận có gắn nhãn, và các bộ phận được lồng nhau tới một độ sâu bị chặn. Một trạng thái được xác định bởi các bộ phận có kích thước bị chặn của nó và cách chúng khớp với nhau. Trạng thái tiếp theo của mỗi vùng có kích thước bị chặn chỉ phụ thuộc vào một lân cận bị chặn của nó trong trạng thái hiện tại [@gandy1980]. Một ôtômat tế bào trên các hàng hữu hạn có các tính chất này. Một trạng thái là một hàng hữu hạn các ô có gắn nhãn, độ sâu một, và nó được xác định bởi các cửa sổ ba ô của nó. Giá trị mới của một ô chỉ phụ thuộc vào ba ô quanh nó.
2. Nó vi phạm nguyên lý nhân quả địa phương, và cùng với đó là cận cho các bộ phận mà một bước có thể phụ thuộc vào. Chứng minh của Gandy tính trạng thái tiếp theo từ hữu hạn phép cập nhật địa phương, mỗi phép được cho bởi một bảng hữu hạn, và vì vậy nó là một ánh xạ tính được trên các mã. Không có cận, một bước của máy có thể phụ thuộc vào toàn bộ một trạng thái không bị chặn cùng một lúc theo một cách mà không bảng hữu hạn nào mô tả được, và chứng minh không cho gì cả. Khi đó định lý không nói máy có tính nhiều hơn một máy Turing hay không.
:::

::: solution exr:murec-compute
1. Phép thử `TestSizes` in ra bảng của @sec:murec-to-machines, và `TestCompile` kiểm tra các chương trình đã dịch với `Eval` cho các đối số nhỏ.
2. Số lời gọi là $21$, $21$ và $604$ cho $\operatorname{mult}$, $\dot -$ và $\lfloor \sqrt{\cdot} \rfloor$. Tỉ số giữa số bước và số lời gọi khoảng $116$, $76$ và $210$, nên nó không cố định. Mỗi lời gọi của chương trình đã dịch xóa và sao chép các thanh ghi ở mọi tầng của hạng thức, và lồng càng sâu thì mỗi lời gọi càng tốn kém.
3. $1\,490$ lời gọi: với $1\,489$ bộ tính giá trị báo “chưa xác định”. Phép thử `TestSizes` tìm ra số này.
:::

::: solution exr:murec-lean
```lean
example : Computable (fun n : ℕ => n * n + 1) :=
  (Primrec.succ.comp (Primrec.nat_mul.comp Primrec.id Primrec.id)).to_comp
```

`Primrec.nat_mul` là `Primrec₂ (· * ·)`, và `comp` của nó với `Primrec.id` hai lần cho `Primrec (fun n => n * n)`. Hợp với `Primrec.succ` cho `n * n + 1`, mà Lean đọc là `Nat.succ (n * n)`, và `Primrec.to_comp` biến một hàm đệ quy nguyên thủy thành một hàm tính được. `Nat.rfind_spec` và `Nat.rfind_min` là hai nửa của @def:murec-minimization: giá trị vượt qua phép thử, và không số nào nhỏ hơn vượt qua nó. `Nat.Partrec.Code.exists_code` nói rằng các hàm đệ quy bộ phận là các hàm được cho bởi một mã, điều này ứng với phát biểu sau @def:murec-partial-recursive rằng một hàm là đệ quy bộ phận khi và chỉ khi có một hạng thức biểu thị nó.
:::
