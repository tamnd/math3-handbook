---
title: Lời giải
source: content/F2-logic/01-propositional-formulas/solutions.md
source_hash: "217cdf0b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:plf-formulas
1. $p$, $q$, $(p \vee q)$, $\neg (p \vee q)$, $\neg p$, $\neg q$, $(\neg p \wedge \neg q)$, $(\neg (p \vee q) \leftrightarrow (\neg p \wedge \neg q))$.
2. $\neg \neg p$ và $(p \to (q \to p))$ là công thức. $(\neg p)$ bắt đầu bằng một dấu ngoặc nhưng không có phép nối hai ngôi nào. $((p \vee q)$ có hai dấu ngoặc trái và một dấu ngoặc phải, còn mỗi công thức có số dấu ngoặc mỗi loại bằng nhau (@lem:plf-parenthesis-count).
3. Đó là một phát biểu của siêu ngôn ngữ về xâu $(p \to q)$. Phát biểu đó đúng.
:::

::: answer chk:plf-unique-readability
1. Gốc là $\leftrightarrow$, phép nối chính. Nút con bên trái của nó là $\neg$, trên $\vee$, trên các lá $p$ và $q$. Nút con bên phải của nó là $\wedge$, trên $\neg$ trên $p$ và $\neg$ trên $q$.
2. Dọc theo $(\neg (p \to q) \vee p)$, các số đếm sau mỗi ký hiệu là $1, 1, 2, 2, 2, 2, 1, 1, 1, 0$.
3. $\to \wedge p q \neg r$. Xâu $\leftrightarrow \neg p \vee q \neg r$ được đọc thành $\neg p \leftrightarrow (q \vee \neg r)$.
:::

::: answer chk:plf-induction
1. Các công thức con là $((p \to q) \to (\neg p \vee r))$, $(p \to q)$, $(\neg p \vee r)$, $\neg p$, $p$, $q$ và $r$, tổng cộng bảy công thức. Độ sâu là 3 và độ dài là 14.
2. Có $b = 3$ phép nối hai ngôi và $m = 3$ phép phủ định, nên độ dài là $4 \cdot 3 + 3 + 1 = 16$, và có 4 lần xuất hiện của các biến. Đếm các ký hiệu cho cùng kết quả.
3. $n(\alpha) = 0$ với $\alpha$ nguyên tử, $n(\neg \psi) = n(\psi) + 1$, và $n((\psi \circ \chi)) = n(\psi) + n(\chi)$.
:::

::: answer chk:plf-valuations
1. $p \to q$ nhận 0, $\neg p$ nhận 0, $\neg p \vee r$ nhận 0, và gốc nhận $0 \to 0 = 1$.
2. Các biến là $p_1$, $p_2$ và $p_3$, nên bảng có 8 dòng.
3. $\varphi = p$ có $\overline{v}(\varphi) = 1 \neq 0 = \overline{w}(\varphi)$. Công thức $p \vee q$ chứa $p$ và nhận 1 dưới cả hai phép gán.
:::

::: answer chk:plf-consequence
1. Không tập nào thỏa được. Trong tập thứ nhất, $\neg p$ và $\neg q$ buộc $p = q = 0$, và khi đó $p \vee q$ bằng 0. Trong tập thứ hai, $\neg r$ buộc $r = 0$, rồi $p \to r$ và $q \to r$ buộc $p = q = 0$, và $p \vee q$ bằng 0.
2. $p \vee q, \neg p \models q$ đúng: nếu $p \vee q$ bằng 1 và $p$ bằng 0 thì $q$ bằng 1. $p \to q \models q \to p$ sai: $p = 0$, $q = 1$ thỏa $p \to q$ và cho $q \to p$ giá trị 0.
3. Mỗi $v$ cho $p \vee \neg p$ giá trị 1, nên cho $\neg (p \vee \neg p)$ giá trị 0. Vậy $\{\neg (p \vee \neg p)\}$ không thỏa được, và @prop:plf-consequence-unsat với $\Gamma = \varnothing$ cho $\models p \vee \neg p$.
:::

::: answer chk:plf-substitution
1. $((\neg q \to q) \vee \neg \neg q)$, và $((q \to p) \vee \neg q)$.
2. $(p \to (r \wedge s)) \vee ((r \wedge s) \to p)$.
3. $\neg (p \to q) \equiv \neg (\neg p \vee q) \equiv \neg \neg p \wedge \neg q \equiv p \wedge \neg q$, theo @prop:implication-as-or, luật De Morgan (@prop:de-morgan-logic) và luật phủ định kép (@prop:stmt-laws), mỗi lần đều cùng với @prop:plf-replacement.
:::

::: answer chk:plf-counting
1. $2^{2^3} = 256$. Một hàm có giá trị 1 ở đúng một dòng được xác định bởi dòng đó, nên có 8 hàm.
2. $T_4 = T_0 T_3 + T_1 T_2 + T_2 T_1 + T_3 T_0 = 5 + 2 + 2 + 5 = 14$. Năm công thức của $T_3$ là $(((p \wedge p) \wedge p) \wedge p)$, $((p \wedge (p \wedge p)) \wedge p)$, $((p \wedge p) \wedge (p \wedge p))$, $(p \wedge ((p \wedge p) \wedge p))$ và $(p \wedge (p \wedge (p \wedge p)))$.
3. $2^{20} = 1\,048\,576$ dòng, mỗi dòng một micro giây: khoảng một giây.
:::

## Bài tập

::: solution exr:plf-is-formula
1. Là công thức: $p, q, r, (q \vee r), (p \wedge (q \vee r))$.
2. Không phải là công thức. Nó bắt đầu bằng $\neg$, nên nó sẽ là $\neg \psi$ với $\psi = (p) \to q$. Xâu đó bắt đầu bằng một dấu ngoặc, nên nó sẽ là $(\theta \circ \chi)$ và kết thúc bằng một dấu ngoặc phải; nhưng nó kết thúc bằng $q$.
3. Không phải là công thức. Nếu nó là $(\psi \circ \chi)$ thì $\psi$ và $(p \to q)$ sẽ đều là các công thức bắt đầu tại ký hiệu thứ hai, nên $\psi = (p \to q)$ theo @cor:plf-no-prefix. Khi đó ký hiệu tiếp theo là một dấu ngoặc phải, chứ không phải một phép nối hai ngôi.
4. Là công thức: $p, \neg p, q, \neg q, \neg \neg q, (\neg p \leftrightarrow \neg \neg q)$.
5. Không phải là công thức. Nếu nó là $(\psi \circ \chi)$ thì $\psi$ sẽ bắt đầu bằng biến $p$, nên $\psi = p$ theo @lem:plf-forms; khi đó $\circ = \wedge$, và $\chi = q \wedge r$, một xâu bắt đầu bằng một biến và có nhiều hơn một ký hiệu.
6. Không phải là công thức: nó bắt đầu bằng $\bot$, nên nó sẽ là nguyên tử, nhưng nó có hai ký hiệu.
:::

::: solution exr:plf-trees
1. Phép nối chính $\wedge$, trên các cây của $p \to q$ và $q \to p$. Độ sâu 2. Các công thức con: chính công thức, $(p \to q)$, $(q \to p)$, $p$, $q$; năm công thức.
2. Phép nối chính $\neg$; rồi $\neg$, $\vee$, và các lá $p$ và $\neg$ trên $q$. Độ sâu 4. Các công thức con: $\neg \neg (p \vee \neg q)$, $\neg (p \vee \neg q)$, $(p \vee \neg q)$, $p$, $\neg q$, $q$; sáu công thức.
3. Phép nối chính $\vee$. Phần bên trái $((p \wedge q) \wedge r)$ và phần bên phải $\neg (p \to \bot)$ có độ sâu 2, nên độ sâu là 3. Các công thức con: chính công thức, $((p \wedge q) \wedge r)$, $(p \wedge q)$, $\neg (p \to \bot)$, $(p \to \bot)$, $p$, $q$, $r$, $\bot$; chín công thức.
:::

::: solution exr:plf-evaluate
1. $p \to q$ bằng 0, $q \to r$ bằng 1, nên giá trị là 1.
2. $\neg r$ bằng 0, $q \vee \neg r$ bằng 0, $p \leftrightarrow 0$ bằng 0, và giá trị là 1.
3. $p \wedge q$ bằng 0, nên $(p \wedge q) \to r$ bằng 1. $q \to r$ bằng 1, nên $p \to (q \to r)$ bằng 1. Giá trị là $1 \leftrightarrow 1 = 1$. Thực ra công thức này là một hằng đúng.
:::

::: solution exr:plf-tautologies
1, 2, 3, 5 và 6 là hằng đúng. Với 2, giá trị 0 đòi hỏi $p = 0$ và $(p \to q) \to p$ bằng 1; nhưng $p \to q$ bằng 1 khi $p = 0$, nên $(p \to q) \to p$ là $1 \to 0 = 0$. Công thức 4 không phải là hằng đúng: $p = 1$, $q = 0$ cho $1 \to 0 = 0$.
:::

::: solution exr:plf-smallest-set
1. Tập các công thức chứa các công thức nguyên tử, và nếu $\psi$ và $\chi$ là công thức thì $\neg \psi$ và $(\psi \circ \chi)$ cũng vậy: nối các dãy cấu tạo và thêm xâu mới. Bây giờ cho $S$ là đóng. Bằng quy nạp theo công thức, mỗi công thức thuộc $S$: các công thức nguyên tử thuộc tập đó, và các quy tắc giữ $S$. Vậy tập các công thức là đóng và nằm trong mỗi tập đóng, và nó là giao của mọi tập đóng.
2. Gọi $L(\sigma)$ là số dấu ngoặc trái và $B(\sigma)$ là số phép nối hai ngôi. Các công thức nguyên tử có $L = B = 0$. Xâu $\neg \sigma$ có $L$ và $B$ của $\sigma$. Xâu $(\sigma \circ \tau)$ có $L = L(\sigma) + L(\tau) + 1$ và $B = B(\sigma) + B(\tau) + 1$. Vậy tập mà trên đó $L = B$ là đóng, và theo phần 1, nó chứa mỗi công thức. Xâu $(p)$ có $L = 1$ và $B = 0$, và $((p \wedge q))$ có $L = 2$ và $B = 1$.
:::

::: solution exr:plf-recursion-parts
Cho $Y$ là tập các cặp $(\varphi, x)$ với $\varphi$ là một công thức và $x \in X$. Áp dụng @thm:plf-recursion-formulas với giá trị trong $Y$: $a'(\alpha) = (\alpha, a(\alpha))$, $g'_\neg((\psi, x)) = (\neg \psi, h_\neg(\psi, x))$ và $g'_\circ((\psi, x), (\chi, y)) = ((\psi \circ \chi), h_\circ(\psi, \chi, x, y))$. Gọi $G$ là hàm mà định lý cho. Bằng quy nạp theo $\varphi$, thành phần thứ nhất của $G(\varphi)$ là $\varphi$. Vậy nếu $F(\varphi)$ là thành phần thứ hai của $G(\varphi)$ thì $F(\neg \psi) = h_\neg(\psi, F(\psi))$, và tương tự với $\circ$. Tính duy nhất là một phép quy nạp theo công thức, như trong định lý. Với $\operatorname{Sub}$, lấy $h_\neg(\psi, A) = \{\neg \psi\} \cup A$ và $h_\circ(\psi, \chi, A, B) = \{(\psi \circ \chi)\} \cup A \cup B$.
:::

::: solution exr:plf-consequence-both
1. Nếu $\Gamma$ không thỏa được, cả hai khẳng định đều đúng vì không có phép gán nào cần kiểm tra. Nếu $v$ thỏa $\Gamma$, hai khẳng định cho $\overline{v}(\varphi) = 1$ và $\overline{v}(\neg \varphi) = 1$, hai điều không thể cùng đúng.
2. Một phép gán thỏa $\Delta$ thì thỏa $\Gamma$, nên nó thỏa $\varphi$.
3. Cho $v$ thỏa $\Gamma$. Khi đó $\overline{v}(\varphi) = 1$, nên $v$ thỏa $\Gamma \cup \{\varphi\}$, và $\overline{v}(\psi) = 1$.
4. $\overline{v}(\varphi \wedge \psi) = \min(\overline{v}(\varphi), \overline{v}(\psi))$ bằng 1 đúng khi cả hai giá trị bằng 1. Để có ví dụ, lấy $\Gamma = \varnothing$, $\varphi = p$ và $\psi = \neg p$: $\models p \vee \neg p$, nhưng cả $p$ lẫn $\neg p$ đều không phải là hằng đúng.
:::

::: solution exr:plf-depth
1. Bằng quy nạp theo $\varphi$. Với $\varphi$ nguyên tử, $\ell = 1 = 2^{2} - 3$. Với $\neg \psi$, $d(\psi) = d - 1$, nên $\ell = 1 + \ell(\psi) \leq 1 + 2^{d+1} - 3 \leq 2^{d+2} - 3$. Với $(\psi \circ \chi)$, cả hai phần có độ sâu nhiều nhất là $d - 1$, và cận tăng theo độ sâu, nên $\ell \leq 3 + 2(2^{d+1} - 3) = 2^{d+2} - 3$.
2. Với $\varphi$ nguyên tử, $0 \leq 0$. Với $\neg \psi$, $d = d(\psi) + 1 \leq \ell(\psi) = \ell - 1$. Với $(\psi \circ \chi)$, $d = \max(d(\psi), d(\chi)) + 1 \leq \max(\ell(\psi), \ell(\chi)) \leq \ell - 1$, vì $\ell = \ell(\psi) + \ell(\chi) + 3$.
3. Dấu bằng ở phần 1: $\varphi_0 = p$ và $\varphi_{d+1} = (\varphi_d \wedge \varphi_d)$, với độ dài $2^{d+2} - 3$ theo cùng phép tính. Dấu bằng ở phần 2: $p$ với $d$ ký hiệu $\neg$ đứng trước.
:::

::: solution exr:plf-equivalences
1. Cả hai vế bằng 1 đúng khi $p$ và $q$ có cùng giá trị.
2. Cả hai vế bằng 1 đúng khi $p$ và $q$ có các giá trị khác nhau.
3. Theo modulo 2, $a \leftrightarrow b = 1 + a + b$. Vậy cả hai vế đều là $p + q + r \pmod 2$.
4. Tại $p = 0$, $r = 0$, vế trái bằng 1, còn vế phải là $(0 \to q) \to 0 = 1 \to 0 = 0$.
:::

::: solution exr:plf-count-neg-and
Một công thức không có phép nối nào là $p$ hoặc $q$. Theo @thm:plf-unique-readability, một công thức có $k \geq 1$ phép nối hoặc là $\neg \psi$ với $\psi$ có $k - 1$ phép nối, hoặc là $(\psi \wedge \chi)$ với $i$ và $k - 1 - i$ phép nối cho một $i$ nào đó, và các trường hợp này không chồng lên nhau. Điều này cho công thức truy hồi, và $N_1 = 6$, $N_2 = 30$, $N_3 = 186$, $N_4 = 1290$. Phép thử Go của gói kiểm tra các số này bằng cách liệt kê các công thức.
:::

::: solution exr:plf-readability-by-count
1. Phần đứng trước $\circ$ là $(\psi$, với số đếm $1 + c(\psi) = 1$. Một phép nối hai ngôi bên trong $\psi$ đứng sau $(\tau$, trong đó $\tau$ là một đoạn đầu thực sự khác rỗng của $\psi$. Trong một công thức, $\neg$ không bao giờ có một phép nối hai ngôi đứng ngay sau, nên $\tau$ không chỉ gồm $\neg$. Vậy $c(\tau) \geq 1$ theo @lem:plf-parenthesis-count, và số đếm ít nhất là 2. Một phép nối hai ngôi bên trong $\chi$ đứng sau $(\psi \circ \tau'$, với số đếm $1 + c(\tau') \geq 2$ theo cùng cách.
2. Cho $(\psi \circ \chi) = (\psi' \circ' \chi')$. Theo phần 1 cho cách đọc thứ nhất, phép nối chính của nó là phép nối hai ngôi duy nhất có số đếm 1. Theo phần 1 cho cách đọc thứ hai, $\circ'$ có số đếm 1. Vậy $\circ'$ là cùng một lần xuất hiện với $\circ$, và khi đó $\psi = \psi'$ và $\chi = \chi'$.
3. Đọc công thức từ trái sang và theo dõi số đếm. Nếu ký hiệu đầu tiên là $\neg$, phép nối chính là $\neg$ đó. Nếu không, phép nối chính là phép nối hai ngôi đầu tiên gặp được khi số đếm bằng 1.
:::

::: solution exr:plf-replacement-direct
Cố định $v$ với $\overline{v}(\psi) = \overline{v}(\psi')$, và chứng minh $\overline{v}(\chi[\psi/p]) = \overline{v}(\chi[\psi'/p])$ bằng quy nạp theo $\chi$. Với $\chi = p$, đây là giả thiết. Với một $\chi$ nguyên tử khác, cả hai vế đều là $\overline{v}(\chi)$. Các bước suy ra từ phép đệ quy cho $\overline{v}$. Nếu $\psi \equiv \psi'$, mỗi $v$ có $\overline{v}(\psi) = \overline{v}(\psi')$, điều này cho @prop:plf-replacement. Nếu $\Gamma \models \psi \leftrightarrow \psi'$, mỗi $v$ thỏa $\Gamma$ có $\overline{v}(\psi) = \overline{v}(\psi')$, nên nó thỏa $\chi[\psi/p] \leftrightarrow \chi[\psi'/p]$.
:::

::: solution exr:plf-polish
1. Bằng quy nạp theo công thức. Một công thức nguyên tử có trọng số 1 và không có đoạn đầu thực sự khác rỗng nào. Với $\neg \psi$, trọng số là $0 + 1$, và một đoạn đầu thực sự khác rỗng là $\neg$, có trọng số 0, hoặc $\neg \tau$ với $w(\tau) \leq 0$. Với $\circ \psi \chi$, trọng số là $-1 + 1 + 1 = 1$, và các đoạn đầu thực sự khác rỗng là $\circ$ (trọng số $-1$), $\circ \tau$ (trọng số nhiều nhất là $-1$), $\circ \psi$ (trọng số 0) và $\circ \psi \tau'$ (trọng số nhiều nhất là 0).
2. Một đoạn đầu thực sự của một dạng Ba Lan có trọng số nhiều nhất là 0, nên nó không phải là một dạng Ba Lan, vốn có trọng số 1. Khi đó chứng minh của @thm:plf-unique-readability vẫn đi qua: ký hiệu đầu tiên quyết định dạng, và trong $\circ \psi \chi = \circ \psi' \chi'$, một trong $\psi$, $\psi'$ là một đoạn đầu của xâu kia, nên $\psi = \psi'$ và $\chi = \chi'$.
3. Bằng quy nạp mạnh theo độ dài của $\sigma$. Một xâu gồm một ký hiệu có trọng số 1 là một biến hoặc $\bot$. Nếu không, ký hiệu đầu tiên $s$ có trọng số nhiều nhất là 0. Nếu $s = \neg$, phần còn lại có trọng số 1 và cùng tính chất, nên nó là một dạng Ba Lan theo giả thiết quy nạp. Nếu $s$ là một phép nối hai ngôi, trọng số của các đoạn đầu của phần còn lại bắt đầu từ 0, tăng nhiều nhất 1 tại mỗi ký hiệu và kết thúc ở 2. Hãy viết phần còn lại thành $\tau \rho$, trong đó $\tau$ là đoạn đầu ngắn nhất có trọng số 1. Khi đó $\tau$ và $\rho$ đều có trọng số 1 và có tính chất đó, nên chúng là các dạng Ba Lan, và $s \tau \rho$ cũng vậy.
:::

::: solution exr:plf-catalan
1. Theo @exr:plf-polish, các xâu có tính chất này là các dạng Ba Lan, và theo tính đọc duy nhất, mỗi xâu đến từ đúng một công thức. Theo @ex:plf-length, một công thức theo $p$ và $\wedge$ với $n$ phép nối có $n + 1$ lần xuất hiện của $p$.
2. Hãy đảo ngược các xâu: một xâu có trọng số 1 là tốt đúng khi xâu đảo ngược của nó có mọi đoạn đầu khác rỗng mang trọng số dương. Vậy chỉ cần chỉ ra rằng một dãy $y_1, \dots, y_N$ các số $\pm 1$ có tổng bằng 1 có đúng một phép quay mà mọi tổng riêng đều dương. Đặt $P_k = y_1 + \dots + y_k$, với các $y_k$ được lặp lại theo chu kỳ $N$, để $P_{k+N} = P_k + 1$. Phép quay bắt đầu sau vị trí $i$, với $0 \leq i < N$, có các tổng riêng $P_k - P_i$ với $i < k \leq i + N$. Chúng đều dương đúng khi $P_i < P_k$ với $i < k < N$ và $P_i \leq P_j$ với $0 \leq j \leq i$. Vậy $i$ phải là chỉ số cuối cùng trong $\{0, \dots, N - 1\}$ mà tại đó $P$ đạt giá trị nhỏ nhất, và có đúng một chỉ số như vậy.
3. Vì $n$ và $n + 1$ không có ước chung, một xâu gồm $n$ ký hiệu $\wedge$ và $n + 1$ ký hiệu $p$ có $2n + 1$ phép quay khác nhau. Vậy $\binom{2n+1}{n}$ xâu chia thành các nhóm $2n + 1$ xâu, mỗi nhóm có một xâu tốt, và $T_n = \frac{1}{2n+1} \binom{2n+1}{n} = \frac{(2n)!}{n! \, (n+1)!} = \frac{1}{n+1} \binom{2n}{n}$.
:::

::: solution exr:plf-iff-parity
1. Theo modulo 2, $1 - a \equiv 1 + a$ và $(a \leftrightarrow b) \equiv 1 + a + b$. Với một biến, công thức đúng với $c = 0$. Với $\neg \psi$ và $(\psi \leftrightarrow \chi)$, hằng số tăng thêm 1 và các số đếm $n_p$ cộng lại, nên công thức được truyền sang.
2. Khi không có $\bot$, @ex:plf-length cho thấy $\leftrightarrow$ xuất hiện $\sum_p n_p - 1$ lần. Nếu mỗi $n_p$ là chẵn, giá trị là $c$ với mỗi $v$, và $c \equiv 1 + (\text{số lần xuất hiện của } \neg)$, bằng 1 đúng khi $\neg$ xuất hiện một số chẵn lần. Ngược lại, cho $\varphi$ là một hằng đúng. Phép gán với mọi giá trị bằng 0 cho $c \equiv 1$, và đổi giá trị của một biến $p$ làm giá trị thay đổi $n_p$, nên mỗi $n_p$ là chẵn. Khi đó $\neg$ xuất hiện một số chẵn lần, như trước.
3. Công thức thứ nhất là một hằng đúng: mỗi biến $p$ và $q$ xuất hiện hai lần, và $\neg$ không xuất hiện. Công thức thứ hai thì không, vì $q$ xuất hiện một lần.
:::

::: solution exr:plf-post
1. $(p \vee p) \to p$ là $\neg (p \vee p) \vee p$, bằng 1 với $p = 1$ và với $p = 0$. Các tiên đề thứ hai, thứ ba và thứ tư đúng vì một phép tuyển bằng 1 khi một trong các phần của nó bằng 1, theo thứ tự bất kỳ. Với tiên đề thứ năm, giá trị 0 đòi hỏi $q \to r = 1$, $p \vee q = 1$ và $p \vee r = 0$. Khi đó $p = r = 0$, nên $q = 1$, và $q \to r = 0$, mâu thuẫn.
2. Theo @prop:plf-substitution, phép thế giữ hằng đúng. Nếu $\varphi$ và $\varphi \to \psi$ là hằng đúng thì mỗi $v$ có $\overline{v}(\varphi) = 1$ và $\overline{v}(\varphi \to \psi) = 1$, nên $\overline{v}(\psi) = 1$. Bằng quy nạp theo độ dài của một phép suy dẫn, mỗi định lý là một hằng đúng.
3. Nếu $\varphi$ và $\neg \varphi$ đều là định lý thì cả hai sẽ là hằng đúng, nhưng $\overline{v}(\neg \varphi) = 1 - \overline{v}(\varphi)$. Công thức $p$ không phải là hằng đúng, nên nó không phải là định lý.
:::

::: solution exr:plf-frege
1. Với $a \to (b \to a)$, giá trị 0 đòi hỏi $a = 1$ và $b \to a = 0$, nên $a = 0$. Với tiên đề thứ hai, giá trị 0 đòi hỏi $c = 1$ và $a = 0$ từ $c \to a = 0$; khi đó $c \to b = 1$ cho $b = 1$, nên $c \to (b \to a) = 1 \to 0 = 0$, trái với tiền đề thứ nhất. Với tiên đề thứ ba, giá trị 0 đòi hỏi $b = 1$, $d = 1$ và $a = 0$, và khi đó $d \to (b \to a)$ bằng 0. Tiên đề thứ tư là luật phản đảo (@prop:contrapositive), và hai tiên đề cuối là luật phủ định kép.
2. Mỗi phép kéo theo đặt hệ quả và tiền đề của nó trên hai đường được nối bằng một nét, nên hình vẽ chính là cây cấu tạo, và vị trí trên trang làm công việc của các dấu ngoặc.
3. $\varphi \wedge \psi \equiv \neg (\varphi \to \neg \psi)$, $\varphi \vee \psi \equiv \neg \varphi \to \psi$, $\varphi \leftrightarrow \psi \equiv \neg ((\varphi \to \psi) \to \neg (\psi \to \varphi))$, và $\bot \equiv \neg (p \to p)$. Bằng quy nạp theo công thức, với @prop:plf-replacement ở mỗi bước, mỗi công thức tương đương với một công thức theo $\neg$ và $\to$.
:::

::: solution exr:plf-compute-table
1. Các bảng khớp với @exr:plf-tautologies.
2. Số đếm là $2^{n-1}$ với mỗi $n$. Theo @exr:plf-iff-parity, $\overline{v}(\varphi_n) \equiv (n - 1) + v(p_1) + \dots + v(p_n) \pmod 2$, và đúng một nửa trong $2^n$ phép gán cho mỗi tính chẵn lẻ.
3. Thời gian tăng như $n 2^n$: mỗi bước tăng 2 của $n$ nhân nó lên khoảng 4 lần. Từ $n = 20$ tới $n = 40$, hệ số là khoảng $2 \cdot 2^{20}$, tức hai triệu. Một bảng mất một giây ở $n = 20$ sẽ mất khoảng 24 ngày ở $n = 40$.
:::
