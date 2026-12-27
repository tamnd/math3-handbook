---
title: "Lời giải"
source: content/F13-proof-theory/07-dialectica/solutions.md
source_hash: "13ed4255"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dial-opening

1. Các giá trị là $16, 9, 4, 1, 0, 0, \dots$. Chứng minh thứ hai dừng tại $i = 4$, vì $f(4) = 0 \le f(5) = 0$ và mọi bước trước đó đều đi xuống. Chứng minh thứ nhất có thể cho ta bất kỳ số $i \ge 4$ nào, vì giá trị nhỏ nhất 0 đứng ở tất cả các chỗ này.
2. Tại $i = 0$: ta có $K(0) = 1$ và $f(1) = 6 < 7$, nên đi đến 1. Tại $i = 1$: ta có $K(1) = 3$ và $f(3) = 4 < 6$, nên đi đến 3. Tại $i = 3$: ta có $K(3) = 7$ và $f(7) = 4$ không nhỏ hơn 4. Đường đi dừng tại $i = 3$.
3. Với đầu vào $s$, chương trình này chỉ chạy $e$ trong $s$ bước rồi đưa ra câu trả lời. Nó không bao giờ chờ $e$ dừng.
:::

::: answer chk:dial-heyting

1. Bản dịch là $\neg \forall x \, \neg \forall y \, (f(x) \le f(y))$. Nó nói rằng: không thể xảy ra việc mỗi $x$ đều không phải là chỗ của giá trị nhỏ nhất. Nó không nêu ra chỗ nào như vậy.
2. Đó là quy tắc RAA. Chứng minh xử lý quy tắc này bằng trường hợp của RAA trong @prop:cuho-double-negation: từ một phép suy dẫn của $\bot$ với $\neg A^N$, ta được $\neg \neg A^N$, và @lem:dial-stable cho ta $A^N$.
3. Trong $\mathsf{HA}$, công thức $\neg \neg B$ yếu hơn $B$. Nó nói rằng không thể bác bỏ $B$, và để kết luận $B$ ta sẽ cần RAA. Một lý thuyết có thể chứng minh rằng không có phản ví dụ nào mà vẫn không có bằng chứng.
:::

::: answer chk:dial-realizability

1. Đó là số của một chương trình đưa ra $\langle x \cdot x, 0 \rangle$ với đầu vào $x$. Phần thứ nhất là nhân chứng, và số 0 hiện thực hóa đẳng thức đúng.
2. Mọi số. Theo mệnh đề 1, không có số nào hiện thực hóa $A$, nên điều kiện trong mệnh đề 4 không bao giờ phải kiểm tra.
3. Trong quy tắc loại bỏ $\vee$, nhánh không được chọn có thể không xác định. Trong quy tắc đưa vào $\rightarrow$, chương trình $\Lambda b . \, t_1(b)$ có thể chạy mãi mãi nếu $b$ không hiện thực hóa gì cả. Và hàm $r$ của phép quy nạp chỉ chắc chắn xác định nếu các số $\vec{a}$ là các vật hiện thực hóa.
:::

::: answer chk:dial-friedman

1. Ta được $\bigl( ((x = 0) \vee C) \rightarrow C \bigr) \rightarrow C$. Theo phần 3, với $P = \neg \neg (x = 0)$, công thức này tương đương với $\neg \neg (x = 0) \vee C$, và do đó với $x = 0 \vee C$.
2. Ước lớn nhất của 84 nhỏ hơn 84 là 42, sau đó đến 21 và 7. Số 7 không có ước $e$ nào với $2 \le e < 7$. Vậy lần chạy là $84, 42, 21, 7$.
3. Trong bước từ $\exists z \, (P \vee C)$ đến $\exists z \, P \vee C$. Chính phép dịch đã đòi hỏi một biến $z$ không xuất hiện trong $C$. Nếu $z$ tự do trong $C$ thì ta không thể đưa $C$ ra ngoài lượng từ.
:::

::: answer chk:dial-modified

1. Tiền đề có bằng chứng là một hàm có kiểu $\mathbb{N} \to \mathbb{N}$, và kết luận có bằng chứng là một số. Vậy vật hiện thực hóa là một hạng thức có kiểu $(\mathbb{N} \to \mathbb{N}) \to \mathbb{N}$, có bậc 2.
2. Bậc của $\mathbb{N} \to \mathbb{N}$ là 1, bậc của $(\mathbb{N} \to \mathbb{N}) \to \mathbb{N}$ là 2, và do đó cả kiểu này có bậc 3. Cây đi sang trái ba lần.
3. Vật hiện thực hóa cải biên là một hạng thức của Hệ T, và mỗi hạng thức của Hệ T có một dạng chuẩn (@thm:indt-system-t-sn). Một vật hiện thực hóa của Kleene là một chương trình tùy ý, và định nghĩa chỉ đòi hỏi rằng nó dừng trên các đầu vào là bằng chứng.
:::

::: answer chk:dial-interpretation

1. Ta có $A^D = \exists X \, \forall y \; \bigl( f (X y) = 0 \rightarrow g y = 0 \bigr)$. Nếu $g y \ne 0$, tức là $y$ là một phản ví dụ cho kết luận, thì $X y$ là một phản ví dụ cho tiền đề: $f(X y) \ne 0$.
2. Kiểm tra $A_D(u, x)$ với $x$ thứ nhất. Nếu công thức sai thì $x$ này là thách thức mà ta cần. Nếu công thức đúng thì lấy $x$ thứ hai.
3. Lấy $B = \lambda X . \, \underline{7}$. Số $b$ này đứng vững trước mọi thách thức, nên $B$ không phải nhìn vào $X$.
:::

::: answer chk:dial-soundness

1. Hai, nếu ta gộp hai thách thức cuối trước. Phép thử thứ nhất chọn giữa thách thức thứ nhất và phần còn lại, phép thử thứ hai chọn giữa hai thách thức kia.
2. Hạng thức $V$ đi xuống: nó biến nhân chứng $a$ của $A$ thành nhân chứng $V a$ của $B$. Hạng thức $X$ đi lên: nó biến thách thức $y$ đối với $V a$ thành thách thức $X a y$ đối với $a$.
3. Giá trị $S_i(S x, y)$ dùng $S_i(x, \cdot)$ ở một chỗ khác $y$, đó là $p(x, U(x), y)$. Vậy phép đệ quy phải giữ toàn bộ hàm $\lambda y . \, S_i(x, y)$ chứ không chỉ một trong các giá trị của nó.
:::

::: answer chk:dial-system-t

1. Đó là câu $\forall x \, \exists y \, Q(x, y)$, trong đó $Q(x, y)$ nói rằng $y$ là một dãy bước từ $t \, \underline{x}$ đến một số hạng số. Các công thức là $C_{\mathbb{N}}$, $C_{\mathbb{N} \to \mathbb{N}}$ cho $t$ và $\lambda r . \, S (S r)$, và $C_{\mathbb{N} \to \mathbb{N} \to \mathbb{N}}$ cho hàm bước của phép đệ quy.
2. Ta sẽ cần một công thức $C(a, \sigma)$ cho mọi kiểu $\sigma$ cùng một lúc, nhưng $C_\sigma$ có thêm một lượng từ mới với mỗi mũi tên. Và phép quy nạp theo các phần của $s$ sẽ phải diễn ra bên trong $\mathsf{PA}$ cho một công thức như vậy.
3. Không. Giả sử $V$ là một hạng thức như vậy. Hàm đưa mã $n$ của một hạng thức đóng $t$ có kiểu $\mathbb{N} \to \mathbb{N}$ đến mã của $t \, \underline{n}$ là đệ quy nguyên thủy, nên Hệ T có một hạng thức $d$ cho nó. Khi đó $t = \lambda n . \, S (V (d n))$ là một hạng thức đóng. Nếu $m$ là mã của hạng thức này thì giá trị của $t \, \underline{m}$ là giá trị của $V (d m)$ cộng 1, tức là giá trị của $t \, \underline{m}$ cộng 1.
:::

::: answer chk:dial-computing

1. Phép đệ quy theo $m$ là phép quy nạp. Câu hỏi “có $f(n) \le f(K n)$ không?” là phép thử của @lem:dial-contraction, vì giả thiết $h$ được dùng hai lần trong bước quy nạp. Hạng thức $K = \lambda n . \, S n$ đi vào qua modus ponens. Số bắt đầu $n = 0$ và số $f(0)$ đến từ dòng cuối của chứng minh, một lần dùng quy tắc loại bỏ $\forall$.
2. Đường đi dừng tại $n = 0$: mọi $a_i$ trong cửa sổ từ 0 đến 5 đều bằng 1. Nhưng $n = 0$ không thỏa mãn @eq:dial-cauchy, vì $a_0 - a_{20} = 1$. Cửa sổ này lặng, còn dãy thì chưa ổn định.
3. Nó đòi hỏi một phiếm hàm $Y$ của $g$ sao cho $f(Y(g)) \le f \bigl( g(Y(g)) \bigr)$ với mọi $g$. Đây là @eq:dial-weak-minimum với $g$ ở chỗ của $K$.
:::

## Bài tập

::: solution exr:dial-excluded-middle-negative
Công thức $(P \vee \neg P)^N$ là $\neg (\neg P \wedge \neg \neg P)$. Giả sử có $\neg P \wedge \neg \neg P$. Phần bên phải là $\neg P \rightarrow \bot$, và phần bên trái là tiền đề của nó. Vậy suy ra $\bot$, và ta rút bỏ giả thiết. Phép suy dẫn này chỉ dùng các quy tắc cho $\wedge$ và $\rightarrow$.
:::

::: solution exr:dial-swap
Theo nghĩa của Kleene, số $\Lambda a . \, \langle (a)_1, (a)_0 \rangle$ hiện thực hóa câu này. Nếu $a$ hiện thực hóa $A \wedge B$ thì $(a)_1$ hiện thực hóa $B$ và $(a)_0$ hiện thực hóa $A$.

Các vật hiện thực hóa cải biên là các danh sách. Gọi $s$ là bằng chứng cho $A$ và $t$ là bằng chứng cho $B$. Các hạng thức là $\lambda s . \lambda t . \, t$ và $\lambda s . \lambda t . \, s$.

Trong phép diễn giải của Gödel, hai hạng thức này là hạng thức $V$. Một thách thức đối với $B \wedge A$ là một cặp $y, x$, với $y$ cho $B$ và $x$ cho $A$. Hạng thức $X$ phải biến nó thành một thách thức đối với $A \wedge B$: $X \, s \, t \, y \, x$ là cặp $x, y$. Khi đó tiền đề $A_D(s, x) \wedge B_D(t, y)$ kéo theo $B_D(t, y) \wedge A_D(s, x)$.
:::

::: solution exr:dial-realizer-types

1. Một hạng thức có kiểu $\mathbb{N} \to \mathbb{N}$, bậc 1.
2. Bằng chứng cho $\exists x \, \forall y \, P$ là một số $x$. Vậy vật hiện thực hóa là một hạng thức có kiểu $\mathbb{N} \to \mathbb{N}$, bậc 1.
3. Tiền đề $\forall x \, \exists y \, P \rightarrow \exists z \, Q$ có bằng chứng với kiểu $(\mathbb{N} \to \mathbb{N}) \to \mathbb{N}$. Vậy vật hiện thực hóa có kiểu $\bigl( (\mathbb{N} \to \mathbb{N}) \to \mathbb{N} \bigr) \to \mathbb{N}$, bậc 3.
:::

::: solution exr:dial-forall-exists
Công thức $\exists y \, P(x, y)$ là phép diễn giải của chính nó, với nhân chứng $y$. Mệnh đề cho $\forall$ cho ta $A^D = \exists Y \, \forall x \, P(x, Y x)$. Theo @eq:dial-double-negation,
$$ (\neg A)^D = \exists X \, \forall Y \; \neg P \bigl( X Y, \, Y (X Y) \bigr) . $$
Một nhân chứng của $\neg A$ là một phiếm hàm $X$. Mỗi khi có người khẳng định rằng một hàm $Y$ tìm được một $y$ cho mỗi $x$ thì $X$ tính từ $Y$ ra một chỗ $x = X Y$ mà tại đó $Y$ sai.
:::

::: solution exr:dial-equality-decidable
*Mỗi số là 0 hoặc là một số kế tiếp.* Cho $A(y)$ là $y = 0 \vee \exists z \, (y = S(z))$. Ta có $A(0)$, vì $0 = 0$. Ta có $A(S(y))$ với $z = y$, và ta không cần giả thiết $A(y)$. Theo quy tắc quy nạp, $\mathsf{HA} \vdash A(y)$.

*Khẳng định.* Cho $B(x)$ là $\forall y \, (x = y \vee \neg \, x = y)$. Ta quy nạp theo $x$. Trong cả hai trường hợp, ta áp dụng quy tắc loại bỏ $\vee$ cho $A(y)$.

Với $B(0)$: nếu $y = 0$ thì $0 = y$. Nếu $y = S(z)$ thì $0 = y$ sẽ cho $S(z) = 0$, và tiên đề thứ nhất bác bỏ đẳng thức này. Vậy $\neg \, 0 = y$.

Với $B(S(x))$, giả sử có $B(x)$. Nếu $y = 0$ thì $S(x) = y$ sẽ cho $S(x) = 0$, nên $\neg \, S(x) = y$. Nếu $y = S(z)$ thì dùng $B(x)$ cho $z$. Nếu $x = z$ thì $S(x) = S(z) = y$ theo các quy tắc cho đẳng thức. Nếu $\neg \, x = z$ thì $S(x) = y$ sẽ cho $S(x) = S(z)$, và theo tiên đề thứ hai, $x = z$. Vậy $\neg \, S(x) = y$.

Tính đối xứng của $=$ suy ra từ hai quy tắc cho đẳng thức. Với $s = t$, đặt hai hạng thức bất kỳ vào chỗ của $x$ và $y$.
:::

::: solution exr:dial-pa-not-ha
Trong $\mathsf{PA}$, công thức $C \vee \neg C$ là một định lý với mỗi $C$. Lấy $C = \neg H(e)$.

Giả sử $\mathsf{HA}$ chứng minh câu này. Theo @thm:dial-realizability, có một số $d$ hiện thực hóa nó. Đặt $c = \varphi_d(e)$. Nếu $(c)_0 = 0$ thì $\neg H(\bar{e})$ hiện thực hóa được, nên $H(\bar{e})$ không hiện thực hóa được. Như trong chứng minh của @cor:dial-no-excluded-middle, $e$ không dừng trên $e$. Nếu $(c)_0 \ne 0$ thì $\neg \neg H(\bar{e})$ hiện thực hóa được. Vậy $\neg H(\bar{e})$ không hiện thực hóa được, và điều này có nghĩa là có một số hiện thực hóa $H(\bar{e})$. Khi đó $e$ dừng trên $e$. Vậy $e \mapsto (\varphi_d(e))_0$ quyết định bài toán dừng, và @thm:halt-halting loại trừ điều này.
:::

::: solution exr:dial-exists-to-exists
Không vế nào có thách thức. Vậy $A^D = \exists Y \, \forall x \; \bigl( P(x) \rightarrow Q(Y x) \bigr)$. Công thức $Y \mathrel{\mathbf{mr}} A$ là $\forall x \, (P(x) \rightarrow Q(Y x))$. Ở đây hai cách đọc trùng nhau. Chúng chỉ khác nhau khi một tiền đề có thách thức.

Với ví dụ đã cho, lấy $Y = \lambda x . \, x$. Nếu $x \cdot x = n$ thì $x \cdot x \cdot x \cdot x = n \cdot n$.
:::

::: solution exr:dial-both-arguments

1. Cho $A$ là $\exists u \, \forall x \, (x \le u)$. Công thức này sai, nên $\neg A$ đúng. Một nhân chứng của $\neg A$ là một $X$ sao cho $\neg (X u \le u)$ với mọi $u$. Hạng thức $X = \lambda u . \, S u$ là một nhân chứng. Nếu $X u = c$ với mọi $u$ thì khẳng định sai với $u = c$.
2. Phép diễn giải đòi hỏi một $X$ với $f(X f y) = 0 \rightarrow f y = 0$, và $X = \lambda f . \lambda y . \, y$ là một nhân chứng. Giả sử một hạng thức đóng $X$ thỏa mãn $f(X f) = 0 \rightarrow f y = 0$ với mọi $f$ và $y$. Với một chương trình $e$, cho $f_e(s)$ là hạng thức đặc trưng của $\mathrm{Run}(e, e, s)$. Vậy $f_e$ bằng 0 ở mọi chỗ khi và chỉ khi $e$ không dừng trên $e$. Số $c = X f_e$ tính được từ $e$ bằng các bước của hạng thức. Nếu $f_e(c) \ne 0$ thì $e$ dừng trên $e$. Nếu $f_e(c) = 0$ thì $f_e$ bằng 0 ở mọi chỗ, và $e$ không dừng trên $e$. Vậy ta sẽ quyết định được bài toán dừng, trái với @thm:halt-halting.
:::

::: solution exr:dial-induction-realizer
Bằng chứng cho tiền đề là một cặp: $a$ có kiểu $\sigma$ cho $A(0)$, và $g$ có kiểu $\mathbb{N} \to \sigma \to \sigma$ cho bước quy nạp. Kết luận cần một hàm có kiểu $\mathbb{N} \to \sigma$. Lấy
$$ r = \lambda a . \lambda g . \lambda x . \, R_\sigma \, a \, g \, x . $$
Ta phải chỉ ra trong $\mathsf{HA}^\omega$: nếu $a \mathrel{\mathbf{mr}} A(0)$ và $\forall x \, \forall v \, \bigl( v \mathrel{\mathbf{mr}} A(x) \rightarrow g x v \mathrel{\mathbf{mr}} A(S x) \bigr)$ thì $r a g x \mathrel{\mathbf{mr}} A(x)$ với mọi $x$. Ta quy nạp theo $x$. Hạng thức $r a g 0$ chuyển đổi được thành $a$. Còn $r a g (S x)$ chuyển đổi được thành $g x (r a g x)$. Theo giả thiết quy nạp, $r a g x \mathrel{\mathbf{mr}} A(x)$, và do đó $g x (r a g x) \mathrel{\mathbf{mr}} A(S x)$.
:::

::: solution exr:dial-choice-numbers

1. Bằng chứng cho tiền đề là một danh sách $Y, T$ sao cho $\forall x \, \bigl( T x \mathrel{\mathbf{mr}} A(x, Y x) \bigr)$. Bằng chứng cho kết luận là một hàm $Y'$ cùng với bằng chứng $T'$ cho $\forall x \, A(x, Y' x)$, và điều này có nghĩa là $\forall x \, \bigl( T' x \mathrel{\mathbf{mr}} A(x, Y' x) \bigr)$. Vậy $Y' = Y$ và $T' = T$ là đúng.
2. Cho $a$ là một số hiện thực hóa $\forall x \, \exists y \, A(x, y)$. Khi đó $\varphi_a(x)$ xác định với mỗi $x$, phần thứ nhất $y$ của nó là một số, và phần thứ hai hiện thực hóa $A(\bar{x}, \bar{y})$. Đặt $e = \Lambda x . \, (\varphi_a(x))_0$. Số này tính được từ $a$. Chương trình $e$ dừng với mỗi $x$. Vậy một phép tìm kiếm tìm ra mã $s(x)$ của lần chạy ấy, và $U(s(x)) = (\varphi_a(x))_0$. Số 0 hiện thực hóa đẳng thức đúng $\mathrm{Run}(e, x, s(x))$. Vậy số
$$ \bigl\langle e , \ \Lambda x . \, \langle s(x), \langle 0, (\varphi_a(x))_1 \rangle \rangle \bigr\rangle $$
hiện thực hóa kết luận, và số này tính được từ $a$. Với một trường hợp riêng có tham số, đặt thêm $\Lambda$ cho các tham số ở phía trước.

3. Nếu $\mathsf{HA}$ cùng với hữu hạn câu của lược đồ chứng minh $\bot$ thì từ các vật hiện thực hóa của những câu ấy, @thm:dial-realizability sẽ cho một vật hiện thực hóa của $\bot$. Trong $\mathsf{PA}$, cho $A(x, y)$ là công thức “$y = 0$ và $x$ dừng trên $x$, hoặc $y = 1$ và $x$ không dừng trên $x$”. Lý thuyết $\mathsf{PA}$ chứng minh $\forall x \, \exists y \, A(x, y)$. Với luận đề Church, sẽ có một chương trình quyết định bài toán dừng. Chứng minh của @thm:halt-halting bác bỏ điều này, và chứng minh ấy viết ra được trong $\mathsf{PA}$.
:::

::: solution exr:dial-markov-modified
Bằng chứng cho $\exists s \, \mathrm{Run}(e, e, s)$ là một số $s$ với $\mathrm{Run}(e, e, s)$. Bằng chứng cho phủ định kép là danh sách rỗng, và điều được khẳng định là không phải mọi $s$ đều thất bại. Vậy một vật hiện thực hóa cải biên là một hạng thức đóng $t$ có kiểu $\mathbb{N} \to \mathbb{N}$ với
$$ \forall e \; \bigl( \neg \forall s \, \neg \mathrm{Run}(e, e, s) \rightarrow \mathrm{Run}(e, e, t e) \bigr) . $$
Giả sử $\mathsf{HA}^\omega$ chứng minh điều này cho một hạng thức $t$. Khi đó câu ấy đúng trong mô hình chuẩn. Vậy chương trình $e$ dừng trên $e$ khi và chỉ khi $\mathrm{Run}(e, e, t e)$ đúng. Giá trị $t e$ tính được từ hạng thức bằng các bước, và $\mathrm{Run}$ quyết định được. Điều này sẽ quyết định bài toán dừng, trái với @thm:halt-halting.

Nếu $\mathsf{HA}^\omega$ với hai nguyên lý chứng minh câu này thì @thm:dial-modified sẽ cho một hạng thức như vậy. Và mỗi định lý của $\mathsf{HA}$ là một định lý của $\mathsf{HA}^\omega$.
:::

::: solution exr:dial-closed-or
Theo @thm:dial-realizability, có một số $e$ hiện thực hóa $A \vee B$, và chứng minh tính $e$ từ phép suy dẫn. Nếu $(e)_0 = 0$ thì $(e)_1$ hiện thực hóa $A$. Nếu $(e)_0 \ne 0$ thì $(e)_1$ hiện thực hóa $B$. Chương trình tính $e$ rồi nhìn vào $(e)_0$. Điều này không nói rằng $\mathsf{HA}$ chứng minh câu mà chương trình chọn. Về việc này, hãy xem @exr:dial-disjunction-property.
:::

::: solution exr:dial-disjunction-property

1. Ta quy nạp theo $A$. Một đẳng thức đúng là một định lý, vì $\mathsf{HA}$ tính được cả hai vế. Không có số $e$ nào với $e \Vdash \bot$. Với $\wedge$, $\vee$ và $\exists$, dùng giả thiết quy nạp và một quy tắc đưa vào. Với $\rightarrow$ và $\forall$, điều cần chứng minh là một phần của định nghĩa.
2. Các hàm vẫn như trước. Giả sử $a_i \Vdash A_i(\bar{\vec{n}})$. Theo phần 1, $\mathsf{HA} \vdash A_i(\bar{\vec{n}})$. Vậy mỗi khi một phép suy dẫn có các giả thiết mở này, kết luận của nó cho các số $\vec{n}$ là một định lý của $\mathsf{HA}$. Đây là điều ta phải kiểm tra ở ba chỗ. Trong quy tắc đưa vào $\rightarrow$, ta cần $\mathsf{HA} \vdash (A \rightarrow B)(\bar{\vec{n}})$. Trong quy tắc đưa vào $\forall$, ta cần $\mathsf{HA} \vdash \forall x \, A(x)$ với các giá trị $\vec{n}$. Với các tiên đề có $\rightarrow$, ta cần biết rằng chúng là các định lý. Nhận xét về các hạng thức vẫn đúng, vì $\mathsf{HA} \vdash t = \bar{n}$ nếu $n$ là giá trị của $t$. Trong quy tắc cho $\bot$, cũng không có các số $\vec{a}$ thuộc loại cần thiết. Trong mọi trường hợp khác, lập luận vẫn như cũ, với $\Vdash$ ở chỗ của $\mathbf{r}$.
3. Giả sử $\mathsf{HA} \vdash A \vee B$. Theo phần 2, có một số $e$ với $e \Vdash A \vee B$. Nếu $(e)_0 = 0$ thì $(e)_1 \Vdash A$, và theo phần 1, $\mathsf{HA} \vdash A$. Nếu $(e)_0 \ne 0$ thì $\mathsf{HA} \vdash B$. *Tính chất tồn tại* như sau: nếu $\mathsf{HA} \vdash \exists x \, A(x)$ với một câu thì $\mathsf{HA} \vdash A(\bar{n})$ với một $n$ nào đó. Lấy $n = (e)_0$.
4. Lấy một câu $G$ sao cho $\mathsf{PA}$ không chứng minh $G$ và cũng không chứng minh $\neg G$ (@cor:inc-rosser). Nhưng $\mathsf{PA} \vdash G \vee \neg G$.
:::

::: solution exr:dial-fast-terms

1. Lấy $G = \lambda g . \lambda n . \, R_{\mathbb{N}} \, n \, (\lambda k . \lambda r . \, g r) \, (S n)$. Bằng quy nạp theo $j$, hạng thức $R_{\mathbb{N}} \, n \, (\lambda k . \lambda r . \, g r) \, \underline{j}$ có giá trị $g^j(n)$. Vậy $G g n = g^{n + 1}(n)$. Với $F_0 = \lambda n . \, S n$, hạng thức cho $F_2$ là $G (G F_0)$. Ta có $F_1(n) = 2n + 1$, và $F_2(3) = F_1^4(3)$ đi qua các số $3, 7, 15, 31, 63$. Vậy $F_2(3) = 63$.
2. Lấy hạng thức $\lambda k . \, R_{\mathbb{N} \to \mathbb{N}} \, F_0 \, (\lambda j . \, G) \, k$. Phép đệ quy chạy trên các hàm, nên nó dùng hàm đệ quy nguyên thủy $R_\sigma$ cho kiểu $\mathbb{N} \to \mathbb{N}$. Hàm đã cho không đệ quy nguyên thủy, vì với mỗi hàm đệ quy nguyên thủy $p$ có một $k$ sao cho $F_k(n) > p(n)$ với mọi $n$ đủ lớn (Chương 5).
3. Đặt $H = \lambda g . \lambda n . \, R_{\mathbb{N}} \, (g \, \underline{1}) \, (\lambda k . \lambda r . \, g r) \, n$ và $\operatorname{ack} = \lambda m . \, R_{\mathbb{N} \to \mathbb{N}} \, (\lambda n . \, S n) \, (\lambda k . \, H) \, m$. Hạng thức $\operatorname{ack} \, 0 \, n$ đi đến $S n$. Hạng thức $\operatorname{ack} (S m)$ đi đến $H (\operatorname{ack} \, m)$. Vậy $\operatorname{ack} (S m) \, 0$ đi đến $\operatorname{ack} \, m \, \underline{1}$, và $\operatorname{ack} (S m) (S n)$ đi đến $\operatorname{ack} \, m \, \bigl( \operatorname{ack} (S m) \, n \bigr)$. Đây là ba đẳng thức đã cho, và chúng xác định hàm này bằng quy nạp theo $m$ rồi theo $n$. Một phép kiểm thử trong gói `extract` kiểm tra các giá trị $\operatorname{ack}(2, 3) = 9$ và $\operatorname{ack}(3, 3) = 61$ cùng với bốn giá trị đầu của $F_2$.
:::

::: solution exr:dial-friedman-limit

1. Giả sử có $\neg B(e)$. Nếu $\mathrm{Run}(e, e, s)$ đúng với một $s$ nào đó thì $y = s$ sẽ thỏa mãn $\forall z \, P$, và sẽ suy ra $B(e)$. Vậy $\neg \mathrm{Run}(e, e, s)$ với mỗi $s$. Nhưng khi đó $P$ đúng với $y = 0$ và mỗi $z$, vì tiền đề của $P$ sai. Vậy ta lại có $B(e)$, một mâu thuẫn.
2. Theo @lem:dial-friedman, $\mathsf{HA}$ chứng minh $(\neg \neg B)^C$, và công thức này là $(B^C \rightarrow C) \rightarrow C$. Ta sẽ cần phép kéo theo $B^C \rightarrow C$. Theo phần 3 của bổ đề, $B^C$ tương đương với $\exists y \, \forall z \, (P \vee C)$, sai khác tên của các biến bị ràng buộc. Vậy phép kéo theo cần có là $\exists y \, \forall z \, (P \vee C) \rightarrow C$.
3. Nếu $\mathsf{HA}$ chứng minh phép kéo theo này thì nó sẽ chứng minh $C = B(e)$, và sau đó chứng minh $\forall e \, B(e)$. Theo @cor:dial-church-rule, sẽ có một hàm tính được $f$ sao cho $\forall z \, (\mathrm{Run}(\bar{e}, \bar{e}, z) \rightarrow \mathrm{Run}(\bar{e}, \bar{e}, \overline{f(e)}))$ hiện thực hóa được với mỗi $e$. Với mỗi $z$, công thức dưới $\forall z$ không có lượng từ và hiện thực hóa được, nên nó đúng. Khi đó $e$ dừng trên $e$ khi và chỉ khi $\mathrm{Run}(e, e, f(e))$, và ta quyết định được bài toán dừng.

Với một lượng từ, ta đã đi từ $\exists y \, (P \vee C)$ đến $\exists y \, P \vee C$. Bước này đúng trong logic trực giác. Bây giờ ta sẽ phải đi từ $\forall z \, (P \vee C)$ đến $\forall z \, P \vee C$. Một chứng minh của công thức thứ nhất có thể chọn $P$ với một số giá trị $z$ và chọn $C$ với các giá trị khác, và nó không biết trước liệu có lúc nào $C$ được chọn hay không. Trong logic cổ điển, ta đặt câu hỏi “có một $z$ nào với $\neg P$ không?”, và câu hỏi này không có câu trả lời tính được.
:::

::: solution exr:dial-rising

1. Dãy tăng, nên $c \ge a_{m_r} - a_{n_1} \ge \sum_i (a_{m_i} - a_{n_i}) \ge r / k$. Các khoảng nằm giữa những bước tăng chỉ có thể cộng thêm vào. Với $a_n = \min(n / k, c)$, các cặp $n, n + 1$ với $n < ck$ là $ck$ bước tăng.
2. Giả sử mọi cặp $h^j(0), h^{j + 1}(0)$ với $0 \le j \le ck$ đều là bước tăng. Khi đó ta có một danh sách gồm $ck + 1$ bước tăng, hết bước này đến bước khác, trái với phần 1. Nếu $g(n) = 0$ thì cặp $n, n$ không phải là một bước tăng, vì hiệu bằng 0.
3. Lấy $\Phi = \lambda c . \lambda k . \lambda g . \, R_{\mathbb{N}} \, 0 \, (\lambda i . \lambda n . \, n + g n) \, (c \cdot k)$, với các hạng thức cho $+$ và $\cdot$.
4. Đặt $h^*(n) = n + g^*(n)$. Hàm này không giảm, và $h(n) \le h^*(n)$. Bằng quy nạp theo $j$, ta được $h^j(0) \le (h^*)^j(0)$: nếu điều này đúng với $j$ thì $h(h^j(0)) \le h^*(h^j(0)) \le h^*((h^*)^j(0))$. Vậy số tốt có được từ phần 2 nhiều nhất bằng $\Phi \, c \, k \, g^*$.
5. Đặt $a_n = 0$ với $n \le N$ và $a_n = 1$ với $n > N$, và đặt $g(n) = N + 1$. Với $n \le N$, cửa sổ từ $n$ đến $n + N + 1$ chứa chỗ mà dãy nhảy lên, và $a_{n + g(n)} - a_n = 1 \ge 1/2$. Vậy hàm $g$ phải là một đối số của cận.
:::

::: solution exr:dial-division
*Chứng minh.* Với $x = 0$, lấy $q = 0$ và $r = 0$. Giả sử $x = q (b + 1) + r$ và $r \le b$. Nếu $r = b$ thì $x + 1 = (q + 1)(b + 1) + 0$. Nếu $r \ne b$ thì $x + 1 = q (b + 1) + (r + 1)$ và $r + 1 \le b$.

*Các hàm.* Phép quy nạp trở thành một phép đệ quy cho cặp số, và việc quyết định $r = b$ trở thành một phép phân biệt trường hợp:
$$ q(0) = r(0) = 0 , \qquad \bigl( q(x + 1), \, r(x + 1) \bigr) = \begin{cases} \bigl( q(x) + 1, \, 0 \bigr) & \text{nếu } r(x) = b , \\ \bigl( q(x), \, r(x) + 1 \bigr) & \text{nếu không.} \end{cases} $$
Với $x = 23$ và $b = 4$, cặp số là $(4, 3)$, vì $23 = 4 \cdot 5 + 3$.

*Phép suy dẫn.* Đây là chứng minh trong gói `extract`.

```go file=examples/F13/extract/proofs.go region=division
// Division proves: for all x there are q and r with x = q(b + 1) + r and
// r <= b. In the step, r = b starts a new multiple of b + 1.
func Division(b *Term) *Deriv {
    x, q, r, t := newVar("x", Nat), newVar("q", Nat), newVar("r", Nat), newVar("t", Nat)
    body := func(x, q, r *Term) *Formula {
        return Conj(Equal(x, Add(Mul(q, S(b)), r)), LessEq(r, b))
    }
    inner := func(x, q *Term) *Formula { return Exists(r, body(x, q, r)) }
    claim := func(x *Term) *Formula { return Exists(q, inner(x, q)) }
    pair := func(x, q, r *Term, d *Deriv) *Deriv {
        return Witness(claim(x), q, Witness(inner(x, q), r, d))
    }
    zero := pair(O, O, O, ByFact(body(O, O, O)))
    full := Equal(r, b)
    c := Assume("c", body(x, q, r))
    next := pair(S(x), S(q), O,
        Use(ByFact(Then(body(x, q, r), Then(full, body(S(x), S(q), O)))), c, Assume("y", full)))
    same := pair(S(x), q, S(r),
        Use(ByFact(Then(body(x, q, r), Then(Not(full), body(S(x), q, S(r))))), c, Assume("n", Not(full))))
    step := Take(Assume("ih", claim(x)), q, "i", Take(Assume("i", inner(x, q)), r, "c",
        Either(ByCases(full), "y", next, "n", same)))
    return Gen(t, Induct(claim(x), x, zero, "ih", step, t))
}
```

Chương trình trả về hai hạng thức có biến tự do $b$. Một phép kiểm thử tính giá trị của chúng với mọi $x < 40$ và mọi $b < 9$, rồi so sánh chúng với thương và số dư mà Go tính ra. Các lá của phép suy dẫn là ba khẳng định trong chứng minh và phép quyết định $r = b$. Chương trình kiểm thử chúng, và ta đã chứng minh chúng ở trên.
:::

::: solution exr:dial-lean-implication
Tệp dưới đây đã được kiểm tra bằng Lean 4 và Mathlib. Tệp không có `sorry` và chỉ dùng các tiên đề chuẩn của Lean.

```lean
import Mathlib

theorem dialectica_implication {U X V Y : Type*} [Nonempty X] [Nonempty V]
    (A : U → X → Prop) (B : V → Y → Prop) :
    ((∃ u, ∀ x, A u x) → ∃ v, ∀ y, B v y) ↔
      ∃ (F : U → V) (G : U → Y → X), ∀ u y, A u (G u y) → B (F u) y := by
  classical
  constructor
  · intro h
    have step : ∀ u, ∃ v, ∀ y, ∃ x, A u x → B v y := by
      intro u
      by_cases hu : ∀ x, A u x
      · obtain ⟨v, hv⟩ := h ⟨u, hu⟩
        exact ⟨v, fun y => ⟨Classical.arbitrary X, fun _ => hv y⟩⟩
      · obtain ⟨x, hx⟩ := not_forall.mp hu
        exact ⟨Classical.arbitrary V, fun _ => ⟨x, fun hA => absurd hA hx⟩⟩
    choose F G hFG using step
    exact ⟨F, G, hFG⟩
  · rintro ⟨F, G, h⟩ ⟨u, hu⟩
    exact ⟨F u, fun y => h u y (hu (G u y))⟩
```

Chiều từ phải sang trái không dùng logic cổ điển. Nếu `u` là một nhân chứng của tiền đề thì `F u` là một nhân chứng của kết luận, và `G u y` là chỗ duy nhất mà tại đó tiền đề được dùng. Chiều kia đặt câu hỏi `∀ x, A u x` có đúng không. Trong trường hợp thứ nhất, `h` cho ta `v` (tính độc lập của tiền đề), và trong trường hợp thứ hai, ta được một `x` với `¬ A u x` (nguyên lý Markov). Chiến thuật `choose` là tiên đề chọn. Đây là ba nguyên lý của @eq:dial-principles.
:::
