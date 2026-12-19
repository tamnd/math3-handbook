---
title: Lời giải
source: content/F5-computability/06-halting-problem/solutions.md
source_hash: "63c7a03b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:halt-indices
1. Cả hai mươi chương trình đều dừng trên mọi đầu vào. $P_2$, $P_5$, $P_{14}$ và $P_{18}$ tính hằng $1$, $P_9$ tính hằng $2$, và mười lăm chương trình còn lại tính hằng $0$.
2. $P_{11} = \mathrm{dec}(1, 0)$ rời khỏi chương trình sau một bước, dù $R_1$ chứa gì, nên $W_{11} = \mathbb{N}$. $P_2 = \mathrm{inc}(0)$, và $\operatorname{pad}(2) = 1 + \pi(1, \operatorname{code}(0)) = 1 + \pi(1, 1) = 5$, chương trình $\mathrm{inc}(0), \mathrm{halt}$.
3. Chương trình mới dừng ngay trên mọi đầu vào và tính hằng $0$, mà nói chung không phải là $\varphi_e$.
:::

::: answer chk:halt-universal
1. $G = 2^2 \cdot 3^0 \cdot 5^1 = 20$. $90 = 2 \cdot 3^2 \cdot 5$ mã hóa $R_0 = 1$, $R_1 = 2$, $R_2 = 1$.
2. $24 = 2 \cdot 11 + 2$ và $11 = \pi(3, 1)$, nên $c$ là $\mathrm{dec}(3, 1)$. $R_3$ đi với $p_4 = 7$, số không chia hết $10$, nên $R_3 = 0$ và trình thông dịch nhảy tới $1$ với $G = 10$.
3. $t + 1$: một vòng cho mỗi bước, và một vòng cuối lấy ra một lệnh $\mathrm{halt}$ hoặc thấy nhãn nằm ngoài chương trình.
:::

::: answer chk:halt-smn
1. Add dùng $R_0, \dots, R_3$, nên $z = 4$, và $h = 3$: $\mathrm{dec}(1, 4)$, $\mathrm{inc}(2)$, $\mathrm{dec}(4, 1)$, rồi Add với các bước nhảy được dời đi $3$: $\mathrm{dec}(1, 7)$, $\mathrm{inc}(0)$, $\mathrm{dec}(3, 4)$, $\mathrm{dec}(2, 10)$, $\mathrm{inc}(0)$, $\mathrm{dec}(3, 7)$, $\mathrm{halt}$. Tổng cộng là $3 + 0 + 7 = 10$ lệnh.
2. Khối cho $i$ cộng $R_i$ vào $R_{i + m}$, nên $R_{i + m}$ phải rỗng. Đi từ $i = n$ xuống, $R_{i + m}$ đã được chuyển đi hoặc nằm phía trên các đầu vào. Với thứ tự $1, 2$ khi $m = 1$, $n = 2$ và các đầu vào $y_1, y_2$, khối thứ nhất cộng $y_1$ vào $R_2 = y_2$ và khối thứ hai chuyển $y_1 + y_2$ sang $R_3$. Mọi đầu vào với $y_1 > 0$ đều cho kết quả sai.
3. $y \mapsto 3y$, theo @eq:halt-smn.
:::

::: answer chk:halt-halting
1. $P_0$ là chương trình rỗng và dừng ngay, nên $0 \in K$. $22 \notin K$, vì $P_{22}$ lặp mãi trên mọi đầu vào. $P_{56}$ lặp mãi trên $0$, nên $\pi(56, 0) \notin K_0$.
2. Khi đó $D$ dừng trên mọi đầu vào và $d \in K$. Đầu ra $1 - \chi_K(d) = 0$ của nó không mâu thuẫn với điều gì: chứng minh cần $D$ dừng đúng khi $e \notin K$.
3. $e \mapsto \pi(e, 0)$ tính được, và $P_e$ dừng trên $0$ đúng khi $\pi(e, 0) \in K_0$. Vậy $\chi(e) = \chi_{K_0}(\pi(e, 0))$.
:::

::: answer chk:halt-consequences
1. $A_1, \sqcup \mapsto 1, \mathrm{L}, A_2$; $A_2, \sqcup \mapsto 1, \mathrm{L}, B$; $B, \sqcup \mapsto \sqcup, \mathrm{R}, h$. Lần chạy viết $1$ vào các ô $0$ và $-1$, di chuyển tới $-2$, lùi lại về $-1$ và đi vào $h$ sau $3$ bước, với đầu đọc trên chữ số $1$ đầu tiên của $11$.
2. $\psi = \varphi_i$ với một $i$ nào đó. Khi đó $\psi(i) \simeq \varphi_i(i) + 1 = \psi(i) + 1$ đúng khi cả hai vế đều không xác định, và nó chỉ cho thấy $i \notin K$.
3. $f$ có thể nhỏ hoặc không tăng. Với $f = 0$, cận nói rằng $\Sigma(x + 1 + 2C) \ge 0$. $F$ ít nhất là $x^2$ và tăng, điều này làm cho $F(F(x))$ vượt $f$ tại số trạng thái được dùng.
:::

::: answer chk:halt-dovetail
1. Lần chạy trên $6 = 2 \cdot 3$ tốn $10$ bước, nên $6$ được liệt kê ở giai đoạn $16$. Ở giai đoạn $3$, đầu vào $0$ đã được liệt kê, và các ngân sách $2, 1, 0$ của $x = 1, 2, 3$ quá nhỏ: không có gì được liệt kê.
2. $P_{56}$ dừng trên $x \ge 1$ sau $1$ bước và lặp mãi trên $0$. Vậy $1, 2, 3, \dots$ được liệt kê ở các giai đoạn $2, 3, 4, \dots$.
3. Các chương trình chỉ gồm các lệnh $\mathrm{halt}$, $P_1, P_3, P_{10}, \dots$, dừng trên mọi đầu vào, và do đó trên số của chính chúng.
:::

::: answer chk:halt-practice
1. $6, 3, 10, 5, 16, 8, 4, 2, 1$: $8$ bước.
2. Có. Độ đo là $n$, giảm $1$ ở mỗi vòng và vẫn ít nhất là $0$ khi vòng lặp còn chạy.
3. Một định nghĩa $f(n) = f(n) + 1$, được chấp nhận theo lời người dùng, sẽ chứng minh $0 = 1$. Và theo @thm:halt-halting, không bộ kiểm tra nào có thể xác nhận mọi khẳng định đúng về tính dừng.
:::

## Bài tập

::: solution exr:halt-index-short
$\#\mathrm{dec}(1, 3) = 2\pi(1, 3) + 2 = 2 \cdot 13 + 2 = 28$ và $\operatorname{code}(1) = 1 + \pi(1, 0) = 2$, nên số là $1 + \pi(28, 2) = 1 + 465 + 2 = 468$. Trên $x > 0$, chương trình lấy đi một đơn vị và cộng $1$ vào $R_0$; trên $x = 0$, nó nhảy tới $3$ và dừng. Nó tính $1$ với $x > 0$ và $0$ với $x = 0$.

$99 = \pi(5, 8)$, nên lệnh đầu tiên là $5 = \#\mathrm{inc}(2)$ và phần còn lại có số $8$. Khi đó $7 = \pi(2, 1)$ cho $2 = \#\mathrm{dec}(0, 0)$, và $1 = \operatorname{code}(0)$ cho $\mathrm{halt}$. $P_{100} = \mathrm{inc}(2), \mathrm{dec}(0, 0), \mathrm{halt}$ nhảy tới $0$ ở bước thứ hai của nó và tính hằng $0$.
:::

::: solution exr:halt-first-partial
Mỗi $P_e$ với $e < 20$ gồm $\mathrm{halt}$, $\mathrm{inc}$, $\mathrm{dec}(0, 0)$ và $\mathrm{dec}(1, 0)$. Hai lệnh $\mathrm{dec}$ rời khỏi chương trình hoặc đi tiếp tới dòng sau, nên mọi lần chạy đều tiến lên và kết thúc. $P_{20}$ và $P_{21}$ cũng dừng trên mọi đầu vào, còn $P_{22} = \mathrm{dec}(0, 1)$ lặp mãi trên mọi đầu vào. Vậy $22$ là số nhỏ nhất, với $W_{22} = \emptyset$.
:::

::: solution exr:halt-universal-loop
$\#\mathrm{dec}(0, 1) = 2\pi(0, 1) + 2 = 6$, và mọi thanh ghi đều bằng $0$, nên $G = 1$. Mỗi vòng lấy ra $\ell = 1$, $c = 6$, thấy rằng $p_1 = 2$ không chia hết $G = 1$, và nhảy tới $1$. Các hàng là $(1, 6, 1)$, $(1, 6, 1)$, $(1, 6, 1)$, và cứ thế. Trạng thái của trình thông dịch quay lại sau mỗi vòng, nên nó không bao giờ dừng.
:::

::: solution exr:halt-zero-input
Theo @thm:halt-universal, $(e, y) \mapsto \Phi(e, e)$ tính được; gọi $q$ là một chỉ số của nó. Đặt $g(e) = s^1_1(q, e)$. Khi đó $\varphi_{g(e)}(y) \simeq \Phi(e, e)$ với mọi $y$, nên $\varphi_{g(e)}(0) \downarrow$ đúng khi $e \in K$. Nếu tập đó quyết định được thì $\chi_K(e)$ sẽ là giá trị của hàm đặc trưng của nó tại $g(e)$, và $K$ sẽ quyết định được.
:::

::: solution exr:halt-total-set
$P_{g(a)}$ chạy $P_a$ trên $a$ và bỏ qua đầu vào của nó, nên $\varphi_{g(a)}$ toàn phần khi $a \in K$ và không xác định ở đâu cả khi $a \notin K$. Như vậy $a \in K$ đúng khi $g(a)$ thuộc tập đó, và $g$ là đệ quy nguyên thủy. Một phép quyết định cho tập đó sẽ quyết định $K$.
:::

::: solution exr:halt-k-range
$K$ vô hạn theo @chk:halt-dovetail. Gọi $f(n)$ là số thứ $(n + 1)$ mà @alg:halt-dovetail liệt kê cho $K$: chạy các giai đoạn cho tới khi $n + 1$ số được liệt kê. Vì $K$ vô hạn, việc này kết thúc với mọi $n$, nên $f$ toàn phần và tính được, và các giá trị của nó chính là các phần tử của $K$, theo chứng minh của @prop:halt-dovetail chạy với $P_x$ trên $x$.
:::

::: solution exr:halt-s-blank
1. Cho một máy với $n$ trạng thái, chạy nó trên băng trống trong $S(n)$ bước. Nếu nó dừng thì nó dừng trong vòng $S(n)$ bước, theo định nghĩa của $S$. Vậy nó dừng đúng khi nó đã dừng tới lúc đó.
2. Cho $g$ như trong @exr:halt-zero-input, sao cho $P_{g(e)}$ dừng trên $0$ đúng khi $e \in K$. Các chứng minh của @thm:turm-equivalence và @thm:halt-busy-beaver biến $P_{g(e)}$, bằng một thuật toán, thành một máy theo dạng của @def:turm-busy-beaver mà lần chạy trên băng trống, tức đầu vào $0$, dừng đúng khi $e \in K$. Một phép quyết định cho băng trống sẽ quyết định $K$.
:::

::: solution exr:halt-two-values
$\psi$ được tính bằng cách tính giá trị $\Phi(e, e)$ rồi trả về $1$ nếu giá trị bằng $0$ và $0$ trong trường hợp ngược lại. Cho $g$ là một mở rộng toàn phần tính được với chỉ số $d$. Khi đó $\varphi_d(d) = g(d)$ xác định, nên $\psi(d)$ xác định. Nếu $g(d) = 0$ thì $\psi(d) = 1 \ne g(d)$. Nếu $g(d) \ne 0$ thì $\psi(d) = 0 \ne g(d)$. Cả hai đều mâu thuẫn với $g(d) = \psi(d)$.
:::

::: solution exr:halt-smn-length
Chương trình của $s^m_n(e, a)$ có $3n$ lệnh chuyển, rồi $a_j$ bản sao của $\mathrm{inc}(j)$ với $j = 1, \dots, m$, rồi $P_e$ đã được dời. Các $a$ khác nhau cho các chương trình khác nhau, hoặc có độ dài khác nhau, hoặc có chỗ khác nhau đầu tiên nằm trong khối của $j$ đầu tiên với $a_j \ne a'_j$, và do đó có các số khác nhau (@prop:rgm-numbering). Khi các độ dài bằng nhau và $a_j < a'_j$ thì $\sum_{i > j} a_i > 0$, nên tại chỗ đó chương trình thứ nhất có $\mathrm{inc}(j')$ với $j' > j$ còn chương trình thứ hai có $\mathrm{inc}(j)$.

Việc dời các đích nhảy không làm giảm bất kỳ $\#\mathrm{dec}(r, k)$ nào, vì $\pi$ tăng theo từng đối số, và mỗi lệnh đặt phía trước đều làm tăng số, vì $1 + \pi(b, c) > c$. Vậy $s^m_n(e, a) > e$. Nếu $f$ có chỉ số $e$ và $e'$ là một chỉ số của $(a, y) \mapsto f(y)$ thì các số $s^1_1(e', a)$ là các chỉ số phân biệt của $f$.
:::

::: solution exr:halt-turing1937
Các máy của Turing tính các số thực bằng cách in các chữ số mãi mãi, nên các máy hữu ích là các máy không vòng (circle-free); một máy dừng là một máy đã thất bại. Ông giả sử có một máy $\mathcal{D}$ quyết định tính không vòng và xây dựng $\mathcal{H}$, máy chạy qua $N = 1, 2, \dots$ và in chữ số thứ $R(N)$ của máy không vòng thứ $R(N)$. Tại số của chính nó, $\mathcal{H}$ sẽ phải tính chữ số của chính nó trước khi in chữ số đó, và nó không bao giờ tìm ra. Giống như $D$, $\mathcal{H}$ hỏi máy quyết định về chính nó, với việc dừng và việc chạy mãi mãi đổi chỗ cho nhau.
:::

::: solution exr:halt-rado1962
Giả sử $\Sigma$ tính được. Khi đó $g(x) = \Sigma(2x) + 1$ cũng vậy. Như trong chứng minh của @thm:halt-busy-beaver, có một máy với $C$ trạng thái tính $g$, và $\mathrm{Wr}_x$ theo sau bởi máy đó là một máy với $x + 1 + C$ trạng thái để lại $\Sigma(2x) + 1$ chữ số một. Lấy $x = C + 1$. Khi đó $x + 1 + C = 2x$, và $\Sigma(2x) \ge \Sigma(2x) + 1$, điều này sai.
:::

::: solution exr:halt-compute
1. Trong mỗi trường hợp, đầu ra là $x y$. Số vòng nhiều hơn một so với số bước của lần chạy trực tiếp, $3x + 1 + 7xy$: với $x = y = 3$, có $73$ bước và $74$ vòng.
2. Các đầu vào $1, 2, \dots, 19$, mỗi đầu vào sau $1$ bước, ở các giai đoạn $2, 3, \dots, 20$. Đầu vào $0$ không bao giờ được liệt kê.
3. Các giá trị là $0, 3, 6, \dots, 30$.
:::

::: solution exr:halt-lean
```lean
example : ¬ComputablePred fun c => (Nat.Partrec.Code.eval c 0).Dom :=
  ComputablePred.halting_problem 0
```

`ComputablePred.halting_problem_re n` nói rằng cùng vị từ đó là liệt kê được bằng máy tính. Đó là điều mà phép chạy đan xen cho thấy: chạy mã $c$ trên $n$ thay cho $P$ trên $x$, và chứng minh của @prop:halt-dovetail liệt kê các mã dừng trên $n$. `Nat.Partrec.Code.eval_part` nói rằng việc tính giá trị của một mã tại một đầu vào là một hàm bộ phận tính được theo cả hai. Đó là @thm:halt-universal.
:::
