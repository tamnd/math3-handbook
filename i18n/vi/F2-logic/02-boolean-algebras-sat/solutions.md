---
title: Lời giải
source: content/F2-logic/02-boolean-algebras-sat/solutions.md
source_hash: "dcb9a6b3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bool-normal-forms
1. $p \wedge \neg q$ ở cả hai dạng (mỗi literal một mệnh đề tuyển, hoặc một phép hội). $(p \vee q) \wedge \neg r$ ở dạng CNF. $\neg (p \vee q)$ không ở dạng nào, vì $\neg$ đứng trước một phép tuyển. $(p \wedge q) \vee r$ ở dạng DNF.
2. Các hàng có giá trị 1 cho DNF $(p \wedge q) \vee (\neg p \wedge \neg q)$. Các hàng có giá trị 0 là $p = 1, q = 0$ và $p = 0, q = 1$, và chúng cho CNF $(\neg p \vee q) \wedge (p \vee \neg q)$.
3. $3 \cdot 4 = 12$ mệnh đề tuyển.
:::

::: answer chk:bool-complete-sets
1. $p \to q \equiv \neg p \vee q \equiv \neg (p \wedge \neg q) = p \uparrow (q \uparrow q)$.
2. Không. Bằng quy nạp, mỗi công thức theo $\vee$ và $\bot$ có giá trị 0 khi mọi biến có giá trị 0, nên không có công thức nào như vậy cho $\neg p$.
3. Không: $0 \to 0 = 1$ nhưng $1 \to 0 = 0$, dù $(0, 0) \leq (1, 0)$.
:::

::: answer chk:bool-algebras
1. $\{1, 2\} \cap \{1\} = \{1\}$, và $\{1\} \oplus \{1, 2\} = \{2\}$.
2. $a \wedge (a' \vee b) = (a \wedge a') \vee (a \wedge b) = 0 \vee (a \wedge b) = a \wedge b$.
3. Có, vì $p \wedge q \models p \vee q$. Không, vì phép gán $p = 1$, $q = 0$ thỏa $p$ nhưng không thỏa $q$.
:::

::: answer chk:bool-atoms
1. Chỉ 8 và 16, theo @thm:bool-finite-representation: số phần tử là một lũy thừa của 2.
2. $\{a, c\} = \{a\} \vee \{c\}$.
3. Có. Nó giữ $\cap$, vì $a \in A \cap C$ khi và chỉ khi $a \in A$ và $a \in C$, và nó giữ phần bù, vì $a \in A'$ khi và chỉ khi $a \notin A$.
:::

::: answer chk:bool-ultrafilters
1. Ba siêu lọc: các tập chứa $a$, các tập chứa $b$, và các tập chứa $c$.
2. Đó là lọc chính của $\{a, b\}$, nên nó là một lọc. Nó không phải là siêu lọc: nó không chứa $\{a\}$ cũng không chứa $\{b, c\}$.
3. Các lớp của các công thức mà phép gán đó thỏa. Nó chứa nguyên tử $[p \wedge \neg q]$.
:::

::: answer chk:bool-sat
1. $\neg p \vee q$, $\neg p \vee \neg q$ và $r$ là Horn. $p \vee q$ có hai literal dương.
2. Đánh dấu $p$, rồi $q$. Quy tắc cho $s$ cần $r$, biến này không bao giờ được đánh dấu. Mục tiêu $\neg p \vee \neg q$ có cả hai biến đã được đánh dấu, nên câu trả lời là “không thỏa được”.
3. $\neg x \vee a \vee b$, $x \vee \neg a$ và $x \vee \neg b$.
:::

::: answer chk:bool-dpll
1. $\{r, \ \neg q \vee \neg r\}$.
2. Chỉ có $p$: nó chỉ xuất hiện dương, còn $q$ và $r$ xuất hiện với cả hai dấu.
3. Có 3 mệnh đề tuyển loại thứ nhất, mỗi con chim một mệnh đề tuyển, và 3 cặp chim cho mỗi chuồng trong 2 chuồng, nên có $3 + 6 = 9$ mệnh đề tuyển.
:::

## Bài tập

::: solution exr:bool-normal-forms
1. Bảng có giá trị 0 khi và chỉ khi $p = 1$ và $q \wedge r = 0$. DNF: $\neg p \vee (q \wedge r)$. CNF bằng phép viết lại: $\neg p \vee (q \wedge r)$ phân phối thành $(\neg p \vee q) \wedge (\neg p \vee r)$.
2. $\neg (p \to q)$ viết lại thành $p \wedge \neg q$, nên một DNF là $(p \wedge \neg q) \vee r$ và một CNF là $(p \vee r) \wedge (\neg q \vee r)$.
3. Một CNF là $(\neg p \vee q) \wedge (p \vee \neg q) \wedge \neg r$, và một DNF là $(p \wedge q \wedge \neg r) \vee (\neg p \wedge \neg q \wedge \neg r)$. Phương pháp bảng cho cùng DNF đó; nó cho CNF có 6 mệnh đề tuyển, mỗi hàng có giá trị 0 một mệnh đề tuyển, và các luật rút gọn chúng thành 3 mệnh đề tuyển này.
:::

::: solution exr:bool-complete-sets
1. $\{\neg, \to\}$ là đầy đủ, vì $\psi \vee \chi \equiv \neg \psi \to \chi$ và $\{\neg, \vee\}$ là đầy đủ. $\{\vee, \to\}$ thì không, theo @prop:bool-monotone-incomplete. $\{\wedge, \bot, \neg\}$ là đầy đủ, vì nó chứa $\{\neg, \wedge\}$. $\{\leftrightarrow, \bot\}$ thì không: các công thức của nó có hàm afin theo @exr:bool-iff-incomplete.
2. Vì $f$ không phải là hằng 1 và đơn điệu nên $f(0, \dots, 0) = 0$. Với mỗi $a$ có $f(a) = 1$, gọi $\nu_a$ là phép hội của các $p_i$ với $a_i = 1$; phép hội này khác rỗng, vì $a \neq (0, \dots, 0)$. Gọi $\delta$ là phép tuyển của các $\nu_a$. Nếu $f(b) = 1$ thì $b$ thỏa $\nu_b$. Nếu $b$ thỏa $\nu_a$ thì $b \geq a$, nên $f(b) \geq f(a) = 1$. Vậy $\delta$ có hàm $f$.
:::

::: solution exr:bool-small-atoms
1. Các nguyên tử là $\{1\}$, $\{2\}$, $\{3\}$, $\{4\}$, và $\{1, 3, 4\} = \{1\} \vee \{3\} \vee \{4\}$.
2. Thứ tự là quan hệ chia hết, nên các nguyên tử là các ước không có ước nào khác ngoài 1 và chính nó: 2, 3 và 5. Đẳng cấu gửi một ước $d$ thành tập các số nguyên tố trong $\{2, 3, 5\}$ chia hết $d$.
3. Phần tử 2 không có phần bù: $\gcd(2, b) = 1$ và $\operatorname{lcm}(2, b) = 12$ sẽ đòi $4 \mid b$ và $b$ lẻ. Ngoài ra 12 có 6 ước, không phải là một lũy thừa của 2.
:::

::: solution exr:bool-cnf-blowup
1. Quy nạp theo $n$. Với $n = 1$, `product` không được dùng, và $p_1 \wedge q_1$ cho 2 mệnh đề tuyển. CNF của $\varphi_n$ là tích của CNF của $\varphi_{n-1}$, có $2^{n-1}$ mệnh đề tuyển, và 2 mệnh đề tuyển $p_n$ và $q_n$, nên nó có $2^n$ mệnh đề tuyển.
2. $\neg \psi_n$ tương đương với $(\neg p_1 \wedge \neg q_1) \vee \dots \vee (\neg p_n \wedge \neg q_n)$, tức là $\varphi_n$ với mỗi biến được thay bằng phủ định của nó. Nếu $\delta$ là một DNF cho $\psi_n$ với $k$ phép hội thì luật De Morgan biến $\neg \delta$ thành một CNF cho $\neg \psi_n$ với $k$ mệnh đề tuyển. Thay $\neg p_i$ vào chỗ $p_i$ và $\neg q_i$ vào chỗ $q_i$ rồi xóa các phủ định kép, ta được một CNF cho $\varphi_n$ với $k$ mệnh đề tuyển (@prop:plf-substitution). Vậy $k \geq 2^n$.
:::

::: solution exr:bool-iff-incomplete
1. $\neg a = 1 + a$, $(a \leftrightarrow b) = 1 + a + b$ và $\bot = 0$, theo modulo 2.
2. Các biến là afin. Nếu $\psi$ và $\chi$ có các hàm afin $g$ và $h$ thì $\neg \psi$ có hàm $1 + g$ và $\psi \leftrightarrow \chi$ có hàm $1 + g + h$, cả hai đều afin.
3. Nếu $ab = c_0 + c_1 a + c_2 b$ theo modulo 2 với mọi $a, b$ thì $a = b = 0$ cho $c_0 = 0$, rồi $a = 1, b = 0$ cho $c_1 = 0$, và $a = 0, b = 1$ cho $c_2 = 0$; nhưng $a = b = 1$ cho $1 = 0$.
:::

::: solution exr:bool-finite-cofinite
1. Nếu $A$ và $C$ hữu hạn thì $A \cup C$ hữu hạn. Nếu $A$ đối hữu hạn thì $A \cup C \supseteq A$ đối hữu hạn. Phần bù hoán đổi hữu hạn và đối hữu hạn. Phép giao suy ra theo luật De Morgan.
2. Một tập $\{n\}$ chỉ có $\varnothing$ và chính nó nằm dưới. Một $A$ khác không chứa một $n$ nào đó, và khi đó $\{n\} \leq A$; vậy mỗi phần tử khác không nằm trên một nguyên tử, và một tập có hai phần tử không phải là nguyên tử.
3. Các tập con hữu hạn của $\mathbb{N}$ tạo thành một tập đếm được (Chương 10 của F1), và phần bù của chúng cũng vậy. $B$ vô hạn. Nếu $X$ hữu hạn thì $\mathcal{P}(X)$ hữu hạn. Nếu $X$ vô hạn thì nó chứa một tập con vô hạn đếm được $N$, và $\mathcal{P}(X) \supseteq \mathcal{P}(N)$ không đếm được theo @thm:cantor-power-set.
:::

::: solution exr:bool-ring
$a \oplus 0 = (a \wedge 1) \vee (a' \wedge 0) = a$, và $a \oplus a = (a \wedge a') \vee (a' \wedge a) = 0$. Ngoài ra $(a \vee b) \wedge (a \wedge b)' = (a \vee b) \wedge (a' \vee b') = (a \wedge b') \vee (b \wedge a')$ sau khi phân phối và xóa $a \wedge a'$ và $b \wedge b'$. Phép cộng giao hoán theo dạng của nó, $\cdot$ giao hoán và kết hợp, $1 \cdot a = a$, và $aa = a$ là @prop:bool-laws. Với tính kết hợp của $\oplus$ và luật phân phối $a(b \oplus c) = ab \oplus ac$, hãy tính trong một tập lũy thừa. Một phần tử thuộc $A \oplus (C \oplus D)$ khi và chỉ khi nó thuộc một số lẻ trong ba tập, và điều tương tự đúng với $(A \oplus C) \oplus D$. Ngoài ra $A \cap (C \oplus D)$ và $(A \cap C) \oplus (A \cap D)$ đều chứa các phần tử của $A$ thuộc đúng một trong hai tập $C$ và $D$. Phần tử đối của $a$ là chính $a$.

Ngược lại, trong một vành với $aa = a$, $1 + 1 = (1 + 1)^2 = 1 + 1 + 1 + 1$ cho $1 + 1 = 0$, và $(a + b)^2 = a + b$ cho $ab + ba = 0$, nên $ab = ba$. Khi đó mỗi tiên đề là một phép tính; ví dụ $a \vee a' = a + (1 + a) + a(1 + a) = 1 + a + a = 1$, và $a \wedge a' = a(1 + a) = a + a = 0$.
:::

::: solution exr:bool-dpll-hand
Không mệnh đề tuyển nào là đơn vị và không literal nào thuần. Tách nhánh theo $p$. Với $p$ đúng: các mệnh đề tuyển trở thành $q$, $\neg q \vee r$ và $\neg q \vee \neg r$; lan truyền đơn vị đặt $q$, khi đó $r$ và $\neg r$ là đơn vị, và nhánh đóng lại. Với $p$ sai: các mệnh đề tuyển trở thành $q \vee r$, $\neg q \vee r$ và $\neg r$; lan truyền đơn vị đặt $r$ sai, khi đó $q$ và $\neg q$ là đơn vị, và nhánh đóng lại. Cây có một gốc và hai lá, cả hai đều đóng, nên các mệnh đề tuyển không thỏa được. Lý do: các quy tắc $p \to q \to r \to p$ làm ba giá trị bằng nhau, mệnh đề tuyển thứ nhất loại trừ trường hợp tất cả bằng 0 và mệnh đề tuyển cuối loại trừ trường hợp tất cả bằng 1.
:::

::: solution exr:bool-ultrafilter-char
1. Giả sử có 2, và cho $a \vee b \in U$ với $a \notin U$. Khi đó $a' \in U$, nên $a' \wedge (a \vee b) = a' \wedge b \in U$, và $b \geq a' \wedge b$ thuộc $U$. Giả sử có 3. Vì $a \vee a' = 1 \in U$ nên $a \in U$ hoặc $a' \in U$.
2. Cho $U$ là một siêu lọc của một $B$ hữu hạn và $u$ là giao của mọi phần tử của $U$. Khi đó $u \in U$, nên $u \neq 0$, và $U$ là lọc chính của $u$. Nếu $0 \neq b < u$ thì $b \notin U$, nên $b' \in U$ và $u \leq b'$, do đó $b \leq u \wedge b' = 0$. Vậy $u$ là một nguyên tử.
3. Mỗi siêu lọc chứa $F$ đều chứa $F$, nên $F$ nằm trong giao. Nếu $b \notin F$ thì lọc sinh bởi $F$ và $b'$ là thực sự: nếu không thì $u \wedge b' = 0$ với một $u \in F$ nào đó, nên $u \leq b$ và $b \in F$. Lọc đó nằm trong một siêu lọc $U$, và $b \notin U$ vì $b' \in U$.
:::

::: solution exr:bool-tseitin
Mỗi nút cho tối đa 4 mệnh đề tuyển, mỗi mệnh đề tuyển có tối đa 3 literal, và gốc thêm một mệnh đề tuyển, nên có tối đa $4m + 1$ mệnh đề tuyển. Cho $v$ là một phép gán trên $\operatorname{var}(\varphi)$. Các mệnh đề tuyển của một nút $\psi$ nói rằng $x_\psi \leftrightarrow \psi$ với các phần được thay bằng các biến của chúng. Vậy một $w$ mở rộng $v$ thỏa chúng khi và chỉ khi $w(x_\psi)$ là hàm chân trị của phép nối áp dụng cho giá trị của các phần. Bằng quy nạp theo các công thức con, từ các lá lên, $w$ thỏa mọi mệnh đề tuyển của các nút khi và chỉ khi $w(x_\psi) = \overline{v}(\psi)$ với mọi $\psi$. Vậy có đúng một $w$ như vậy, và nó thỏa mệnh đề tuyển đơn vị $x_\varphi$ khi và chỉ khi $\overline{v}(\varphi) = 1$. Do đó một $v$ thỏa $\varphi$ mở rộng theo một cách thành một phép gán thỏa $T(\varphi)$, và một phép gán như vậy thu hẹp thành một $v$ với $\overline{v}(\varphi) = w(x_\varphi) = 1$.
:::

::: solution exr:bool-atomless
Cho $[\varphi] \neq 0$, tức có một $v$ thỏa $\varphi$, và cho $p$ là một biến không thuộc $\varphi$. Đổi $v$ tại $p$ để được $v_1$ với $v_1(p) = 1$ và $v_0$ với $v_0(p) = 0$; cả hai đều thỏa $\varphi$ theo @prop:plf-coincidence. Khi đó $[\varphi \wedge p] \leq [\varphi]$, nó khác 0 vì $v_1$ thỏa $\varphi \wedge p$, và nó khác $[\varphi]$ vì $v_0$ thỏa $\varphi$ nhưng không thỏa $\varphi \wedge p$. Vậy $[\varphi]$ không phải là một nguyên tử.
:::

::: solution exr:bool-2sat
1. Một cạnh $\overline{\ell_1} \to \ell_2$ đến từ mệnh đề tuyển $\ell_1 \vee \ell_2$: một phép gán thỏa mệnh đề tuyển này và làm $\overline{\ell_1}$ đúng thì làm $\ell_2$ đúng. Đi theo đường đi từng cạnh một.
2. Một phép gán thỏa 2-CNF làm $p$ hoặc $\neg p$ đúng, và theo phần 1 khi đó cũng làm literal kia đúng, điều này không thể.
3. Đồ thị có một tính đối xứng: một cạnh $\ell \to m$ đi kèm với cạnh $\overline{m} \to \overline{\ell}$, nên một đường đi từ $\ell$ đến $m$ cho một đường đi từ $\overline{m}$ đến $\overline{\ell}$. Nếu với mỗi $p$ ít nhất một trong hai đường đi $p \leadsto \neg p$ và $\neg p \leadsto p$ không tồn tại, hãy chọn một literal $\ell$ không có đường đi đến $\overline{\ell}$. Tập $R$ các literal đến được từ $\ell$ không chứa cặp $m, \overline{m}$ nào: các đường đi $\ell \leadsto m$ và $\ell \leadsto \overline{m}$ cho $m \leadsto \overline{\ell}$ theo tính đối xứng, nên $\ell \leadsto \overline{\ell}$. Làm đúng các literal của $R$. Một mệnh đề tuyển $m_1 \vee m_2$ với $m_1$ bị làm sai có $\overline{m_1} \in R$ và cạnh $\overline{m_1} \to m_2$, nên $m_2 \in R$ đúng. Xóa các mệnh đề tuyển đã được thỏa và các biến đã gán; đồ thị còn lại là một đồ thị con có cùng tính chất, và ta lặp lại.
4. Các cạnh gồm $\neg p \to q$, $q \to p$ (từ $p \vee \neg q$), $p \to \neg q$ (từ $\neg p \vee \neg q$) và $\neg q \to \neg p$ (từ $\neg p \vee q$). Vậy $p \to \neg q \to \neg p$ và $\neg p \to q \to p$: không thỏa được.
:::

::: solution exr:bool-huntington
1. $x = x \wedge (a \vee a') = (x \wedge a) \vee (x \wedge a') = (y \wedge a) \vee (y \wedge a') = y$.
2. $a \wedge x = a \wedge (a \vee (b \vee c)) = a$ theo luật hấp thụ 3 của @prop:bool-laws. Và $a \wedge y = (a \wedge (a \vee b)) \vee (a \wedge c) = a \vee (a \wedge c) = a$.
3. $a' \wedge x = (a' \wedge a) \vee (a' \wedge (b \vee c)) = a' \wedge (b \vee c)$. Và $a' \wedge (a \vee b) = (a' \wedge a) \vee (a' \wedge b) = a' \wedge b$, nên $a' \wedge y = (a' \wedge b) \vee (a' \wedge c) = a' \wedge (b \vee c)$. Theo phần 1, $x = y$. Chứng minh đối ngẫu cho $a \wedge (b \wedge c) = (a \wedge b) \wedge c$.
:::

::: solution exr:bool-stone-ideals
1. Trong một vành với $aa = a$, $a \vee b = a \oplus b \oplus ab$, và $b \leq a$ nghĩa là $b = ab$. Vậy một iđêan chứa $a \vee b$ với $a, b \in I$, và chứa $b = ba$ với $b \leq a \in I$. Ngược lại, một tập có ba tính chất đó chứa $ab \leq a$, và $a \oplus b \leq a \vee b$, và $-a = a$.
2. Phần bù đảo ngược $\leq$ và hoán đổi $\vee$ với $\wedge$ (@prop:bool-laws), nên ba tính chất của $I$ trở thành ba tính chất của một lọc đối với $\{a' : a \in I\}$, và $I \neq B$ khi và chỉ khi lọc đó là thực sự. Ánh xạ này giữ $\subseteq$, nên các iđêan thực sự tối đại ứng với các lọc thực sự tối đại.
3. Ánh xạ $a \mapsto$ tập các iđêan tối đại không chứa $a$ là một đồng cấu đơn ánh vào tập lũy thừa của tập các iđêan tối đại.
:::

::: solution exr:bool-shannon
1. Mạch nối tiếp cho dòng đi qua khi cả hai công tắc đều đóng: bằng $1$ khi và chỉ khi cả hai bằng 1, đó là bảng của $\wedge$. Mạch song song cho dòng đi qua khi một trong hai công tắc đóng: đó là bảng của $\vee$.
2. Với $x = 1$ vế phải là $f(1, y) \vee 0 = f(1, y)$, và với $x = 0$ nó là $0 \vee f(0, y)$.
3. $(x \wedge y) \vee (x \wedge y') = x \wedge (y \vee y') = x$, và $x \vee (x' \wedge y) = (x \vee x') \wedge (x \vee y) = x \vee y$: hai công tắc mắc song song.
:::

::: solution exr:bool-quine
1. Nếu một phép hội $\mu$ trong một DNF ngắn nhất không nguyên tố, hãy thay nó bằng một nguyên nhân ngắn hơn $\nu$ gồm một số literal của nó. Phép tuyển mới vẫn kéo theo $f$, và nó được kéo theo bởi phép tuyển cũ vì $\mu \models \nu$, nên nó là một DNF của $f$ có ít literal hơn, mâu thuẫn.
2. Các nguyên nhân nguyên tố là $p \wedge q$, $p \wedge r$ và $q \wedge r$: mỗi nguyên nhân ép hai số 1, và không literal đơn lẻ nào kéo theo hàm đa số. Một DNF ngắn nhất là $(p \wedge q) \vee (p \wedge r) \vee (q \wedge r)$, và không bỏ được nguyên nhân nào trong ba nguyên nhân đó.
3. Các nguyên nhân nguyên tố là $p \wedge q$, $\neg p \wedge r$ và $q \wedge r$. Nguyên nhân cuối kéo theo hàm đó, vì $q = r = 1$ cho $q$ khi $p = 1$ và cho $r$ khi $p = 0$, và riêng $q$ hay riêng $r$ thì không. Nó không cần thiết: $(p \wedge q) \vee (\neg p \wedge r)$ đã là một DNF của hàm đó.
:::

::: solution exr:bool-davis-putnam
1. Nếu $w$ thỏa $S$ thì nó thỏa $R$, và với một hợp giải thức của $C$ và $D$, hoặc $w(p) = 1$ và $w$ thỏa $D \setminus \{\neg p\}$, hoặc $w(p) = 0$ và $w$ thỏa $C \setminus \{p\}$. Ngược lại, cho $w$ thỏa $R$ và các hợp giải thức. Nếu $w$ thỏa $C \setminus \{p\}$ với mọi $C \in S_p$, đặt $p$ sai; khi đó mỗi $D \in S_{\neg p}$ đều được thỏa. Ngược lại, có một $C \setminus \{p\}$ sai, và mỗi hợp giải thức với nó ép $D \setminus \{\neg p\}$ đúng với mọi $D \in S_{\neg p}$; đặt $p$ đúng.
2. $S_p = \{p \vee q\}$ và $S_{\neg p} = \{\neg p \vee r, \ \neg p \vee \neg r\}$. Các hợp giải thức là $q \vee r$ và $q \vee \neg r$, và cùng với $R$ ta được năm mệnh đề tuyển theo $q, r, s$. Tiếp tục với $q$, và cứ thế; tập này vẫn thỏa được.
3. Với $k$ mệnh đề tuyển trong $S_p$ và $k$ mệnh đề tuyển trong $S_{\neg p}$, quy tắc tạo ra $k^2$ hợp giải thức từ $2k$ mệnh đề tuyển. Phép tách nhánh chỉ giữ nhánh hiện tại: mỗi $S|_\ell$ không lớn hơn $S$, và độ sâu của đệ quy không vượt quá số biến.
:::

::: solution exr:bool-compute-dpll
1. Bài kiểm thử `TestDPLLAgreesWithTable` của examples/F2/sat làm việc này; nó chạy qua.
2. Các số đếm là 1, 3, 11, 47, 239, 1439, 10079 và 80639, như trong @fig:bool-pigeonhole.
3. Trên $P_n$, mọi thứ tự tách nhánh đều cho thời gian mũ, theo kết quả của Haken nêu ở @sec:bool-dpll. Trên các CNF ngẫu nhiên có 213 mệnh đề tuyển với 50 biến, cách chọn literal làm thay đổi số lời gọi. Một quy tắc thông dụng chọn một literal xuất hiện nhiều nhất trong các mệnh đề tuyển ngắn nhất. Các con số phụ thuộc vào các đầu vào ngẫu nhiên.
:::
