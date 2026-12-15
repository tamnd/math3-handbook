---
title: Bài tập
source: content/F2-logic/02-boolean-algebras-sat/exercises.md
source_hash: "d8f4463b"
translator: agent
reviewed_by: ""
---

::: exercise exr:bool-normal-forms {level=1}
Tìm một DNF và một CNF cho mỗi công thức, một lần từ bảng và một lần bằng @alg:bool-cnf.

1. $p \to (q \wedge r)$
2. $\neg (p \to q) \vee r$
3. $(p \leftrightarrow q) \wedge \neg r$
:::

::: exercise exr:bool-complete-sets {level=1}
1. Những tập nào sau đây là đầy đủ hàm: $\{\neg, \to\}$, $\{\vee, \to\}$, $\{\wedge, \bot, \neg\}$, $\{\leftrightarrow, \bot\}$? Với tập cuối, dùng @exr:bool-iff-incomplete.
2. Cho $f$ là một hàm Boole đơn điệu không phải hằng. Chứng minh rằng $f$ là hàm của một công thức chỉ theo $\wedge$ và $\vee$, bằng cách xóa các literal âm khỏi công thức của @thm:bool-functional-completeness.
:::

::: exercise exr:bool-small-atoms {level=1}
1. Tìm các nguyên tử của $\mathcal{P}(\{1, 2, 3, 4\})$ và viết $\{1, 3, 4\}$ thành hợp của các nguyên tử.
2. Các ước của 30 với $a \vee b = \operatorname{lcm}(a, b)$, $a \wedge b = \gcd(a, b)$, $a' = 30/a$, $0 = 1$ và $1 = 30$ tạo thành một đại số Boole. Tìm các nguyên tử của nó và đẳng cấu của @thm:bool-finite-representation.
3. Giải thích vì sao các ước của 12, với gcd, lcm và $a' = 12/a$, không tạo thành một đại số Boole.
:::

::: exercise exr:bool-cnf-blowup {level=2}
1. Chứng minh rằng `product` cho đúng $2^n$ mệnh đề tuyển với $\varphi_n$ của @prop:bool-cnf-blowup.
2. Cho $\psi_n = (p_1 \vee q_1) \wedge \dots \wedge (p_n \vee q_n)$. Chứng minh rằng mỗi DNF tương đương với $\psi_n$ có ít nhất $2^n$ phép hội. Dùng chứng minh của @prop:bool-cnf-blowup và nguyên lý đối ngẫu.
:::

::: exercise exr:bool-iff-incomplete {level=2}
Gọi một hàm Boole là afin nếu nó có dạng $f(a) = c_0 + c_1 a_1 + \dots + c_n a_n$ theo modulo 2, với các hằng số $c_i \in \{0, 1\}$.

1. Chứng minh rằng các hàm của $\neg p$, $p \leftrightarrow q$ và $\bot$ là afin.
2. Chứng minh bằng quy nạp rằng mỗi công thức theo $\neg$, $\leftrightarrow$ và $\bot$ có hàm afin.
3. Suy ra $\{\neg, \leftrightarrow, \bot\}$ không đầy đủ hàm, vì $p \wedge q$ không afin.
:::

::: exercise exr:bool-finite-cofinite {level=2}
Cho $B$ là tập các tập con $A$ của $\mathbb{N}$ sao cho $A$ hoặc $\mathbb{N} \setminus A$ hữu hạn.

1. Chứng minh rằng $B$ đóng với phép hợp, phép giao và phần bù, nên nó là một đại số Boole.
2. Chứng minh rằng các nguyên tử của $B$ là các tập $\{n\}$, và mỗi phần tử khác không nằm trên một nguyên tử.
3. Chứng minh rằng $B$ đếm được, nên nó không đẳng cấu với $\mathcal{P}(X)$ với bất kỳ tập $X$ nào.
:::

::: exercise exr:bool-ring {level=2}
Chứng minh @prop:bool-ring. Trước hết chứng minh $a \oplus 0 = a$, $a \oplus a = 0$ và $a \oplus b = (a \vee b) \wedge (a \wedge b)'$. Với tính kết hợp của $\oplus$, để ý rằng các hợp của tám phép giao $a_1 \wedge b_1 \wedge c_1$, với $a_1 \in \{a, a'\}$ và tương tự, tạo thành một đại số Boole hữu hạn chứa $a$, $b$ và $c$. Theo @thm:bool-finite-representation, bạn có thể tính toán trong một tập lũy thừa.
:::

::: exercise exr:bool-dpll-hand {level=2}
Chạy @alg:bool-dpll bằng tay trên các mệnh đề tuyển $p \vee q \vee r$, $\neg p \vee q$, $\neg q \vee r$, $\neg r \vee p$, $\neg p \vee \neg q \vee \neg r$. Tách nhánh theo literal đầu tiên của mệnh đề tuyển thứ nhất. Vẽ cây tìm kiếm, và đưa ra câu trả lời.
:::

::: exercise exr:bool-ultrafilter-char {level=3}
1. Chứng minh rằng điều kiện 2 và 3 của @prop:bool-ultrafilter-char tương đương với một lọc thực sự.
2. Chứng minh rằng mỗi siêu lọc của một đại số Boole hữu hạn là lọc chính của một nguyên tử.
3. Chứng minh rằng một lọc thực sự $F$ là giao của các siêu lọc chứa nó, khi mỗi lọc thực sự nằm trong một siêu lọc.
:::

::: exercise exr:bool-tseitin {level=3}
Chứng minh @prop:bool-tseitin. Chứng minh rằng, với một phép gán $v$ trên các biến của $\varphi$, có đúng một mở rộng $w$ thỏa các mệnh đề tuyển của các nút, cụ thể là $w(x_\psi) = \overline{v}(\psi)$, bằng quy nạp theo các công thức con. Rồi xét mệnh đề tuyển đơn vị $x_\varphi$.
:::

::: exercise exr:bool-atomless {level=3}
Cho $V = \{p_0, p_1, \dots\}$. Chứng minh rằng $\mathcal{L}_V$ không có nguyên tử. Cho $[\varphi] \neq 0$, lấy một biến $p$ không xuất hiện trong $\varphi$, và so sánh $[\varphi \wedge p]$ với $[\varphi]$ và với 0.
:::

::: exercise exr:bool-2sat {level=3}
Một 2-CNF là một CNF có các mệnh đề tuyển có tối đa hai literal. Lập một đồ thị có hướng có các đỉnh là các literal, với các cạnh $\overline{\ell_1} \to \ell_2$ và $\overline{\ell_2} \to \ell_1$ cho mỗi mệnh đề tuyển $\ell_1 \vee \ell_2$. Coi một mệnh đề tuyển $\ell$ là $\ell \vee \ell$.

1. Chứng minh rằng nếu có một đường đi từ $\ell$ đến $m$ thì mỗi phép gán thỏa 2-CNF và làm $\ell$ đúng cũng làm $m$ đúng.
2. Suy ra 2-CNF không thỏa được nếu có một $p$ có một đường đi từ $p$ đến $\neg p$ và một đường đi từ $\neg p$ đến $p$.
3. Chứng minh điều ngược lại. Nếu không có $p$ nào như vậy, hãy gán giá trị cho từng biến một: chọn một literal $\ell$ không có đường đi từ $\ell$ đến $\overline{\ell}$, làm đúng mỗi literal đến được từ $\ell$, và lặp lại. Kiểm tra rằng không mệnh đề tuyển nào trở thành sai.
4. Chạy phương pháp này trên $p \vee q$, $\neg p \vee q$, $p \vee \neg q$, $\neg p \vee \neg q$.
:::

::: exercise exr:bool-huntington {level=4 source=huntington1904}
Hệ định đề thứ nhất của E. V. Huntington cho đại số logic gần với @def:bool-algebra, và nó không chứa tính kết hợp. Bài tập này chứng minh tính kết hợp từ bốn cặp tiên đề của @def:bool-algebra và các luật 1 đến 4 của @prop:bool-laws, mà chứng minh của chúng không dùng tính kết hợp.

1. Chứng minh: nếu $a \wedge x = a \wedge y$ và $a' \wedge x = a' \wedge y$ thì $x = y$.
2. Đặt $x = a \vee (b \vee c)$ và $y = (a \vee b) \vee c$. Chứng minh rằng $a \wedge x = a = a \wedge y$.
3. Chứng minh rằng $a' \wedge x = a' \wedge (b \vee c) = a' \wedge y$. Kết luận $x = y$, và suy ra tính kết hợp của $\wedge$ theo nguyên lý đối ngẫu.
:::

::: exercise exr:bool-stone-ideals {level=4 source=stone1936}
M. H. Stone làm việc với các vành Boole và các iđêan của chúng. Cho $B$ là một đại số Boole được xem như một vành, như trong @prop:bool-ring.

1. Chứng minh rằng một tập con $I$ là một iđêan của vành, tức một nhóm con đối với $\oplus$ với $ab \in I$ khi $a \in I$ và $b \in B$, khi và chỉ khi $0 \in I$, $a \vee b \in I$ với $a, b \in I$, và $b \leq a \in I$ kéo theo $b \in I$.
2. Chứng minh rằng $I$ là một iđêan như vậy khi và chỉ khi $\{a' : a \in I\}$ là một lọc, và các iđêan tối đại khác $B$ ứng với các siêu lọc.
3. Phát biểu lại @thm:bool-stone theo các iđêan tối đại.
:::

::: exercise exr:bool-shannon {level=4 source=shannon1938}
C. E. Shannon mô tả các mạch công tắc bằng đại số Boole. Hai công tắc mắc nối tiếp cho dòng điện đi qua khi cả hai cùng đóng, và hai công tắc mắc song song cho dòng điện đi qua khi một trong hai đóng.

1. Chứng minh rằng mắc nối tiếp là $\wedge$ và mắc song song là $\vee$ trên các giá trị đóng $= 1$ và mở $= 0$.
2. Chứng minh khai triển Shannon: với mỗi hàm Boole $f$, $f(x, y) = (x \wedge f(1, y)) \vee (x' \wedge f(0, y))$, trong đó $y$ thay cho các đối số còn lại.
3. Một mạch là $(x \wedge y) \vee (x \wedge y') \vee (x' \wedge y)$. Dùng các luật của @prop:bool-laws để tìm một mạch có hai công tắc làm được cùng việc đó.
:::

::: exercise exr:bool-quine {level=4 source=quine1952}
W. V. Quine nghiên cứu DNF ngắn nhất của một hàm Boole. Một nguyên nhân của $f$ là một phép hội $\mu$ các literal với $\mu \models f$, và nó là nguyên tố nếu không phép hội nào của một tập con thực sự các literal của nó là một nguyên nhân.

1. Chứng minh rằng một DNF ngắn nhất của $f$, với tổng số literal ít nhất, là một phép tuyển các nguyên nhân nguyên tố.
2. Tìm các nguyên nhân nguyên tố của hàm đa số của @fig:bool-dnf-from-table, và một DNF ngắn nhất.
3. Tìm các nguyên nhân nguyên tố của hàm của $(p \wedge q) \vee (\neg p \wedge r)$. Chứng minh rằng $q \wedge r$ là một trong số đó, và một DNF ngắn nhất không cần nó.
:::

::: exercise exr:bool-davis-putnam {level=4 source=davis1960}
Thủ tục của M. Davis và H. Putnam loại bỏ một biến mà không tách nhánh. Với một tập $S$ các mệnh đề tuyển và một biến $p$, gọi $S_p$ là các mệnh đề tuyển chứa $p$, $S_{\neg p}$ là các mệnh đề tuyển chứa $\neg p$, và $R$ là phần còn lại. Hợp giải thức của $C \in S_p$ và $D \in S_{\neg p}$ là $(C \setminus \{p\}) \cup (D \setminus \{\neg p\})$.

1. Chứng minh rằng $S$ thỏa được khi và chỉ khi $R$ cùng với tất cả các hợp giải thức thỏa được.
2. Áp dụng quy tắc này cho sáu mệnh đề tuyển của @fig:bool-opening, loại bỏ $p$ trước.
3. Chứng minh rằng quy tắc này có thể bình phương số mệnh đề tuyển. M. Davis, G. Logemann và D. Loveland đã thay nó bằng phép tách nhánh [@davis1962]; giải thích vì sao phép tách nhánh cần ít bộ nhớ hơn.
:::

::: exercise exr:bool-compute-dpll {level=2 compute=true}
Dùng examples/F2/sat, hoặc tự viết bộ giải của bạn.

1. Kiểm tra rằng DPLL khớp với bảng chân trị trên 1000 công thức ngẫu nhiên có tối đa 12 biến.
2. Đếm số lời gọi DPLL trên $P_n$ với $n \leq 8$, và so sánh với @fig:bool-pigeonhole.
3. Thay đổi cách chọn literal để tách nhánh, và đo ảnh hưởng trên $P_n$ và trên các CNF ngẫu nhiên có 3 literal mỗi mệnh đề tuyển, 50 biến và 213 mệnh đề tuyển.
:::
