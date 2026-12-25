---
title: Bài tập
source: content/F2-logic/01-propositional-formulas/exercises.md
source_hash: "091b02b2"
translator: agent
reviewed_by: ""
---

::: exercise exr:plf-is-formula {level=1}
Những xâu nào sau đây là công thức? Với mỗi công thức, hãy đưa ra một dãy cấu tạo. Với mỗi xâu không phải là công thức, hãy nói vì sao, bằng @lem:plf-forms hoặc @lem:plf-parenthesis-count.

1. $(p \wedge (q \vee r))$
2. $\neg (p) \to q$
3. $((p \to q))$
4. $(\neg p \leftrightarrow \neg \neg q)$
5. $(p \wedge q \wedge r)$
6. $\bot \bot$
:::

::: exercise exr:plf-trees {level=1}
Hãy vẽ cây cấu tạo của mỗi công thức, và cho biết phép nối chính, độ sâu và số công thức con của nó.

1. $((p \to q) \wedge (q \to p))$
2. $\neg \neg (p \vee \neg q)$
3. $(((p \wedge q) \wedge r) \vee \neg (p \to \bot))$
:::

::: exercise exr:plf-evaluate {level=1}
Cho $v(p) = 1$, $v(q) = 0$ và $v(r) = 1$. Hãy tính $\overline{v}(\varphi)$ với mỗi công thức, từng nút một.

1. $((p \to q) \vee (q \to r))$
2. $\neg (p \leftrightarrow (q \vee \neg r))$
3. $(((p \wedge q) \to r) \leftrightarrow (p \to (q \to r)))$
:::

::: exercise exr:plf-tautologies {level=1}
Hãy quyết định bằng một bảng chân trị những công thức nào là hằng đúng. Với mỗi công thức không phải là hằng đúng, hãy đưa ra một phép gán cho giá trị 0.

1. $p \to (q \to p)$
2. $((p \to q) \to p) \to p$
3. $(p \to q) \vee (q \to p)$
4. $(p \vee q) \to (p \wedge q)$
5. $\bot \to p$
6. $((p \to q) \wedge (q \to r)) \to (p \to r)$
:::

::: exercise exr:plf-smallest-set {level=2}
Gọi một tập xâu $S$ là đóng khi nó chứa mỗi biến và $\bot$, và $\neg \sigma \in S$ và $(\sigma \circ \tau) \in S$ với mọi $\sigma, \tau \in S$ và mỗi phép nối hai ngôi $\circ$.

1. Hãy chứng minh rằng tập các công thức là đóng, và nó là tập con của mỗi tập đóng. Vậy nó là giao của mọi tập đóng.
2. Hãy chứng minh rằng tập các xâu trong đó số dấu ngoặc trái bằng số lần xuất hiện của các phép nối hai ngôi là đóng. Suy ra rằng $(p)$ và $((p \wedge q))$ không phải là công thức.
:::

::: exercise exr:plf-recursion-parts {level=2}
Hãy chứng minh dạng sau của @thm:plf-recursion-formulas, trong đó các quy tắc có thể dùng chính các phần. Cho $a$ như ở đó, và cho $h_\neg$ và $h_\circ$ là các hàm sao cho $h_\neg(\psi, x) \in X$ và $h_\circ(\psi, \chi, x, y) \in X$ với mọi công thức $\psi$, $\chi$ và mọi $x, y \in X$. Khi đó có đúng một $F$ với $F(\alpha) = a(\alpha)$, $F(\neg \psi) = h_\neg(\psi, F(\psi))$ và $F((\psi \circ \chi)) = h_\circ(\psi, \chi, F(\psi), F(\chi))$. (Hãy áp dụng định lý với giá trị trong tập các cặp $(\varphi, x)$.) Hãy kiểm tra rằng $\operatorname{Sub}$ được định nghĩa bằng một phép đệ quy như vậy.
:::

::: exercise exr:plf-consequence-both {level=2}
Cho $\Gamma$ và $\Delta$ là các tập công thức.

1. Hãy chứng minh rằng $\Gamma \models \varphi$ và $\Gamma \models \neg \varphi$ cùng đúng khi và chỉ khi $\Gamma$ không thỏa được.
2. Hãy chứng minh rằng nếu $\Gamma \subseteq \Delta$ và $\Gamma \models \varphi$ thì $\Delta \models \varphi$.
3. Hãy chứng minh rằng nếu $\Gamma \models \varphi$ và $\Gamma \cup \{\varphi\} \models \psi$ thì $\Gamma \models \psi$.
4. Hãy chứng minh rằng $\Gamma \models \varphi \wedge \psi$ khi và chỉ khi $\Gamma \models \varphi$ và $\Gamma \models \psi$. Hãy chỉ ra bằng một ví dụ rằng $\Gamma \models \varphi \vee \psi$ không kéo theo $\Gamma \models \varphi$ hoặc $\Gamma \models \psi$.
:::

::: exercise exr:plf-depth {level=2}
Cho $\varphi$ có độ dài $\ell$ và độ sâu $d$.

1. Hãy chứng minh rằng $\ell \leq 2^{d+2} - 3$.
2. Hãy chứng minh rằng $d \leq \ell - 1$.
3. Với mỗi $d$, hãy tìm một công thức có dấu bằng ở phần 1, và một công thức có dấu bằng ở phần 2.
:::

::: exercise exr:plf-equivalences {level=2}
Hãy chứng minh các phép tương đương 1 đến 3, bằng bảng hoặc bằng một chuỗi phép thay như trong @sec:plf-substitution, và bác bỏ phép tương đương 4.

1. $p \leftrightarrow q \equiv (p \to q) \wedge (q \to p)$
2. $\neg (p \leftrightarrow q) \equiv p \leftrightarrow \neg q$
3. $(p \leftrightarrow q) \leftrightarrow r \equiv p \leftrightarrow (q \leftrightarrow r)$
4. $p \to (q \to r) \equiv (p \to q) \to r$
:::

::: exercise exr:plf-count-neg-and {level=2}
Gọi $N_k$ là số công thức được dựng từ các biến $p$ và $q$ với các phép nối $\neg$ và $\wedge$, với tổng cộng $k$ lần xuất hiện của các phép nối. Hãy chứng minh rằng $N_0 = 2$ và $N_k = N_{k-1} + \sum_{i=0}^{k-1} N_i N_{k-1-i}$ với $k \geq 1$, và tính $N_1, \dots, N_4$.
:::

::: exercise exr:plf-readability-by-count {level=3}
Cho $\varphi = (\psi \circ \chi)$ là một công thức. Với một lần xuất hiện của một phép nối hai ngôi trong $\varphi$, gọi số đếm của nó là $c(\tau)$, trong đó $\tau$ là phần của $\varphi$ đứng trước lần xuất hiện đó.

1. Hãy chứng minh rằng phép nối chính $\circ$ có số đếm 1, và mỗi phép nối hai ngôi khác của $\varphi$ có số đếm ít nhất là 2.
2. Hãy suy ra lại @thm:plf-unique-readability, không dùng @cor:plf-no-prefix.
3. Hãy mô tả một thuật toán tìm phép nối chính của một công thức bằng một lượt duyệt từ trái sang phải.
:::

::: exercise exr:plf-replacement-direct {level=3}
Hãy chứng minh @prop:plf-replacement trực tiếp bằng quy nạp theo $\chi$, không dùng @lem:plf-substitution-values. Rồi chứng minh một dạng mạnh hơn: nếu $\Gamma \models \psi \leftrightarrow \psi'$ thì $\Gamma \models \chi[\psi/p] \leftrightarrow \chi[\psi'/p]$.
:::

::: exercise exr:plf-polish {level=3}
Hãy cho mỗi biến và $\bot$ trọng số 1, cho $\neg$ trọng số 0, và cho mỗi phép nối hai ngôi trọng số $-1$. Trọng số của một xâu là tổng trọng số của các ký hiệu của nó.

1. Hãy chứng minh rằng dạng Ba Lan của mỗi công thức có trọng số 1, và mỗi đoạn đầu thực sự khác rỗng của nó có trọng số nhiều nhất là 0.
2. Hãy chứng minh rằng không đoạn đầu thực sự nào của một dạng Ba Lan là một dạng Ba Lan, và suy ra tính đọc duy nhất cho các dạng Ba Lan.
3. Hãy chứng minh chiều ngược lại của phần 1: mỗi xâu khác rỗng gồm các ký hiệu này, có trọng số 1 và có mỗi đoạn đầu thực sự khác rỗng mang trọng số nhiều nhất là 0, là dạng Ba Lan của một công thức.
:::

::: exercise exr:plf-catalan {level=3}
Cho $T_n$ như trong @prop:plf-catalan. Một công thức được đếm bởi $T_n$ có dạng Ba Lan gồm $n$ ký hiệu $\wedge$ và $n + 1$ ký hiệu $p$, theo một thứ tự nào đó.

1. Hãy dùng @exr:plf-polish để chỉ ra rằng $T_n$ là số xâu gồm $n$ ký hiệu $\wedge$ và $n + 1$ ký hiệu $p$ mà các đoạn đầu thực sự khác rỗng có trọng số nhiều nhất là 0.
2. Lấy một xâu bất kỳ gồm $n$ ký hiệu $\wedge$ và $n + 1$ ký hiệu $p$. Hãy chứng minh rằng đúng một trong $2n + 1$ phép quay của nó (chuyển một phần cuối lên đầu) có tính chất của phần 1.
3. Hãy suy ra rằng $T_n = \frac{1}{2n+1} \binom{2n+1}{n} = \frac{1}{n+1} \binom{2n}{n}$.
:::

::: exercise exr:plf-iff-parity {level=3}
Cho $\varphi$ là một công thức trong đó chỉ có các biến, $\neg$ và $\leftrightarrow$ xuất hiện.

1. Hãy chứng minh bằng quy nạp theo $\varphi$ rằng với mỗi phép gán $v$, $\overline{v}(\varphi) \equiv c + \sum_p n_p v(p) \pmod 2$, trong đó $n_p$ là số lần xuất hiện của biến $p$ trong $\varphi$, và $c$ là số lần xuất hiện của $\neg$ và $\leftrightarrow$.
2. Hãy suy ra rằng $\varphi$ là một hằng đúng khi và chỉ khi mỗi biến xuất hiện một số chẵn lần trong $\varphi$ và $\neg$ xuất hiện một số chẵn lần.
3. $((p \leftrightarrow q) \leftrightarrow (q \leftrightarrow p))$ có phải là một hằng đúng không? Còn $(p \leftrightarrow (\neg p \leftrightarrow q))$ thì sao?
:::

::: exercise exr:plf-post {level=4 source=post1921}
Emil Post đã nghiên cứu phần mệnh đề của *Principia Mathematica*. Các công thức của nó dùng $\neg$ và $\vee$, với $\varphi \to \psi$ là viết tắt của $\neg \varphi \vee \psi$. Các định lý là các công thức được suy dẫn từ năm tiên đề bằng hai quy tắc. Các tiên đề là
$$ \begin{gathered} (p \vee p) \to p, \quad q \to (p \vee q), \quad (p \vee q) \to (q \vee p), \\ (p \vee (q \vee r)) \to (q \vee (p \vee r)), \quad (q \to r) \to ((p \vee q) \to (p \vee r)) . \end{gathered} $$
Các quy tắc là phép thế (từ $\varphi$ suy dẫn ra $\varphi[\psi/p]$) và modus ponens (từ $\varphi$ và $\varphi \to \psi$ suy dẫn ra $\psi$).

1. Hãy chứng minh rằng mỗi tiên đề là một hằng đúng.
2. Hãy chứng minh rằng mỗi định lý là một hằng đúng, bằng quy nạp theo độ dài của một phép suy dẫn.
3. Hãy suy ra rằng hệ là phi mâu thuẫn: không công thức $\varphi$ nào có cả $\varphi$ và $\neg \varphi$ nằm trong số các định lý. Hãy chỉ ra thêm rằng $p$ không phải là một định lý.
:::

::: exercise exr:plf-frege {level=4 source=frege1879}
*Begriffsschrift* của Gottlob Frege viết các công thức theo hai chiều. “Nếu $B$ thì $A$” được vẽ với $A$ trên một đường nằm ngang và $B$ trên một đường thấp hơn nối với nó bằng một nét thẳng đứng. Một nét thẳng đứng nhỏ dưới một đường phủ định điều theo sau nó. Các tiên đề mệnh đề của cuốn sách, theo ký hiệu của ta, là $a \to (b \to a)$; $(c \to (b \to a)) \to ((c \to b) \to (c \to a))$; $(d \to (b \to a)) \to (b \to (d \to a))$; $(b \to a) \to (\neg a \to \neg b)$; $\neg \neg a \to a$; và $a \to \neg \neg a$.

1. Hãy chứng minh rằng sáu tiên đề là các hằng đúng.
2. Hình vẽ một công thức của Frege là một cây được vẽ nằm nghiêng. Hãy giải thích vì sao ký pháp của ông không cần dấu ngoặc.
3. Hãy chỉ ra rằng mọi công thức theo $\neg$, $\wedge$, $\vee$, $\to$ và $\leftrightarrow$ tương đương với một công thức theo $\neg$ và $\to$, để hai phép nối của Frege không mất gì.
:::

::: exercise exr:plf-compute-table {level=2 compute=true}
Hãy dùng gói examples/F2/formula, hoặc tự viết một bộ đọc, để in bảng chân trị của một công thức được cho dưới dạng xâu.

1. Hãy in các bảng của các công thức của @exr:plf-tautologies, và kiểm tra các câu trả lời của bạn.
2. Cho $\varphi_n = ((\dots((p_1 \leftrightarrow p_2) \leftrightarrow p_3) \dots) \leftrightarrow p_n)$. Hãy đếm các dòng có giá trị 1 với $n = 1, \dots, 12$, và giải thích các số đếm bằng @exr:plf-iff-parity.
3. Hãy đo thời gian lập bảng của $\varphi_n$ với $n = 16, 18, 20, 22$, và ước lượng thời gian với $n = 40$.
:::
