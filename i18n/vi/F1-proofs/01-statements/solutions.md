---
title: Lời giải
source: content/F1-proofs/01-statements/solutions.md
source_hash: "daa58f35"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stmt-statements
1. (a) Là mệnh đề, sai. (b) Không phải là mệnh đề: tính đúng sai của nó phụ thuộc vào $x$. (c) Không phải là mệnh đề: đó là một câu mệnh lệnh. (d) Là mệnh đề, sai: có vô số số nguyên tố. (e) Là mệnh đề, đúng: 10 là bội của 5.
2. Với $x = 3$: $9 - 15 + 6 = 0$, một mệnh đề đúng. Với $x = 4$: $16 - 20 + 6 = 2$, nên mệnh đề sai.
3. Chẳng hạn: “mỗi số chẵn lớn hơn 2 là tổng của hai số nguyên tố”, hoặc “có vô số số nguyên tố $p$ sao cho $p + 2$ cũng là số nguyên tố”.
:::

::: answer chk:stmt-not-and-or
1. $p$ là F và $q$ là T. Vậy $\neg p$ là T, $p \wedge q$ là F, $p \vee q$ là T, và $\neg p \wedge \neg q$ là F.
2. Có $2^4 = 16$ hàng. Ba hàng đầu là T T T T, T T T F, T T F T, và hàng cuối là F F F F (theo thứ tự $p, q, r, s$).
3. Ở các hàng T T, T F, F T, F F, các giá trị là T, F, T, T.
4. “$1 \le x \le 2$” là $\neg(x < 1) \wedge \neg(x > 2)$. Phủ định của nó là $(x < 1) \vee (x > 2)$, theo luật De Morgan ở @sec:equivalence hoặc theo bảng của $\wedge$.
:::

::: answer chk:stmt-if-then
1. “Nếu $3 < 2$ thì $3 = 5$” đúng, vì giả thiết của nó sai. “$3 < 2$ khi và chỉ khi $3 = 5$” đúng, vì cả hai phần đều sai.
2. “Nếu một tam giác là tam giác đều thì nó là tam giác cân.” Mệnh đề này đúng. Mệnh đề đảo “nếu một tam giác là tam giác cân thì nó là tam giác đều” sai: tam giác có các cạnh 2, 2, 3 là tam giác cân nhưng không đều.
3. $p$ sai và $q$ đúng.
4. Không. Lời hứa là “nếu con được ăn tráng miệng thì con đã ăn hết phần cơm”. Giả thiết của nó, “con được ăn tráng miệng”, sai, nên lời hứa vẫn được giữ.
:::

::: answer chk:stmt-equivalence
1. $x \le 0$ hoặc $y \le 0$.
2. Mệnh đề phản đảo: “nếu một số tự nhiên không chia hết cho 5 thì nó không có chữ số tận cùng là 5”. Mệnh đề này đúng, như phép kéo theo ban đầu. Mệnh đề đảo: “nếu một số tự nhiên chia hết cho 5 thì nó có chữ số tận cùng là 5”. Mệnh đề này sai: 10 chia hết cho 5 và có chữ số tận cùng là 0.
3. $\neg(p \vee \neg q) \equiv \neg p \wedge \neg\neg q \equiv \neg p \wedge q$, theo luật De Morgan và phủ định kép.
4. Không. Ở hàng mà $p$ là F và $q$ là T, $p \Rightarrow q$ là T còn $\neg p \Rightarrow \neg q$ là F.
:::

::: answer chk:stmt-tautologies
1. Là một hằng đúng. Phần thứ nhất $p \Rightarrow q$ chỉ sai khi $p$ là T và $q$ là F, và ở hàng đó phần thứ hai $q \Rightarrow p$ đúng.
2. Hợp lệ. Tiền đề $\neg p$ chỉ đúng khi $p$ là F, và khi đó $p \vee q$ chỉ đúng khi $q$ là T.
3. Modus tollens.
4. Người uống bia (kiểm tra tuổi) và người 16 tuổi (kiểm tra đồ uống). Người uống nước trái cây và người 25 tuổi không thể vi phạm quy định.
:::

::: answer chk:stmt-lean
1. Tên là `mp_example`. Các giả thiết là `p q : Prop` (hai mệnh đề), `hp : p` và `hpq : p → q`. Mệnh đề là `q`, và chứng minh là `hpq hp`.
2. Với các mệnh đề $p$ và $q$: nếu $p \wedge q$ thì $p$. Bằng ký hiệu, $(p \wedge q) \Rightarrow p$.
3. Lean chấp nhận dòng thứ nhất, vì $3 + 4$ tính ra 7. Nó từ chối dòng thứ hai.
:::

## Bài tập

::: solution exr:stmt-which-statements
1. Là mệnh đề, đúng: $2^{10} = 1024$.
2. Không phải là mệnh đề: đó là một câu hỏi.
3. Là mệnh đề, sai: $91 = 7 \cdot 13$.
4. Là mệnh đề, đúng: $x^2 \ge 0$, nên $x^2 + 1 \ge 1$.
5. Không phải là mệnh đề: đó là một câu chứa biến với chữ $x$.
6. Không phải là mệnh đề: đó là một câu mệnh lệnh.
7. Là mệnh đề. Đó là giả thuyết Goldbach, và không ai biết giá trị chân lý của nó.
:::

::: solution exr:stmt-truth-tables
Ta cho cột cuối theo thứ tự các hàng ở @sec:not-and-or.

1. F, T, F, F. Không thuộc loại nào.
2. T, T, F, T. Không thuộc loại nào.
3. T, T, T, T. Một hằng đúng: khi $p$ là T, phép kéo theo bên trong $q \Rightarrow p$ là T.
4. F, F, F, F. Một hằng sai: phần thứ hai chỉ đúng ở hàng T F, nơi phần thứ nhất sai.
5. Với ba chữ, từ T T T đến F F F: T, F, F, F, T, F, T, T. Không thuộc loại nào.
:::

::: solution exr:stmt-translate
1. $p \wedge q$.
2. $\neg p \vee \neg q$, tương đương với $\neg(p \wedge q)$.
3. $(p \wedge q) \Rightarrow r$.
4. $r \Rightarrow p$.
5. “$A$ trừ khi $B$” nghĩa là “nếu không $B$ thì $A$”. Ở đây $B$ là $\neg r$, nên công thức là $\neg\neg r \Rightarrow p$, tức là $r \Rightarrow p$. Câu này nói cùng một điều với câu 4.
6. $(p \vee q) \wedge \neg(p \wedge q)$.
:::

::: solution exr:stmt-to-english
1. Tàu không đến muộn, và tôi đi xe buýt.
2. Nếu tàu đến muộn thì tôi đi xe buýt.
3. Nếu tôi không đi xe buýt thì tàu không đến muộn.
4. Nếu tôi đi xe buýt thì tàu đến muộn. (Tôi đi xe buýt chỉ khi tàu đến muộn.)
5. Tàu không đến muộn, và tôi không đi xe buýt. (Tàu không đến muộn và tôi cũng không đi xe buýt.)
6. Tôi đi xe buýt khi và chỉ khi tàu đến muộn.

Câu 2 và câu 3 nói cùng một điều: chúng là một phép kéo theo và mệnh đề phản đảo của nó.
:::

::: solution exr:stmt-negate
1. 12 không chia hết cho 3, hoặc 12 không chia hết cho 5. (Mệnh đề này đúng.)
2. $x > 0$ và $x < 1$, tức là $0 < x < 1$.
3. Trời mưa, và trận đấu không bị hủy.
4. Số đó không phải là số nguyên tố, hoặc nó là số chẵn.
5. $n$ là số chẵn, và $n^2$ là số lẻ.
:::

::: solution exr:stmt-converse-contrapositive
1. Mệnh đề đảo: nếu $n > 3$ thì $n > 5$. Mệnh đề phản đảo: nếu $n \le 3$ thì $n \le 5$. Phép kéo theo và mệnh đề phản đảo đúng. Mệnh đề đảo sai với $n = 4$.
2. Mệnh đề đảo: nếu $n$ chia hết cho 5 thì $n$ chia hết cho 10. Mệnh đề phản đảo: nếu $n$ không chia hết cho 5 thì $n$ không chia hết cho 10. Phép kéo theo và mệnh đề phản đảo đúng. Mệnh đề đảo sai với $n = 5$.
3. Mệnh đề đảo: nếu $n = 2$ thì $n^2 = 4$. Mệnh đề phản đảo: nếu $n \ne 2$ thì $n^2 \ne 4$. Mệnh đề đảo đúng. Phép kéo theo và mệnh đề phản đảo đều sai với $n = -2$, đúng như @prop:contrapositive dự báo.
:::

::: solution exr:stmt-lean-read
1. Với `t1`, các giả thiết là các mệnh đề `p` và `q` cùng các chứng minh `hp : p` và `hq : q`. Mệnh đề là $p \wedge q$: từ $p$ và $q$ ta có $p \wedge q$. Với `t2`, các giả thiết là các mệnh đề `p`, `q`, `r` và `h : p ∧ q ∧ r`. Mệnh đề là $r$: bằng ký hiệu, $(p \wedge (q \wedge r)) \Rightarrow r$.
2. `h` chứng minh `p ∧ (q ∧ r)`, nên `h.2` chứng minh phần thứ hai `q ∧ r`, và `h.2.2` chứng minh phần thứ hai của nó, tức là `r`.
3. Lean từ chối dòng cuối. Cái máy `hpq` biến một chứng minh của `p` thành một chứng minh của `q`, nhưng ở đây nó nhận một chứng minh của `q`, và dòng này khẳng định `p`. Suy luận “$p \Rightarrow q$ và $q$, vậy $p$” là lỗi ở @pit:stmt-affirm-consequent, và nó không hợp lệ, nên không chứng minh nào dùng được. Dòng `10 - 3 = 7` được chấp nhận, vì $10 - 3$ tính ra 7.
:::

::: solution exr:stmt-laws-proof
1. Bảng của $p \vee (p \wedge q)$ là T, T, F, F, giống cột của $p$. Với chuỗi các luật, $q \vee \neg q$ là T ở mỗi hàng, nên $p \wedge (q \vee \neg q)$ có giá trị của $p$ ở mỗi hàng, và $p \equiv p \wedge (q \vee \neg q)$. Khi đó
$$ \begin{aligned} p \vee (p \wedge q) &\equiv (p \wedge (q \vee \neg q)) \vee (p \wedge q) \\ &\equiv ((p \wedge q) \vee (p \wedge \neg q)) \vee (p \wedge q) && \text{luật phân phối thứ nhất} \\ &\equiv (p \wedge q) \vee (p \wedge \neg q) && \text{luật giao hoán, kết hợp, lũy đẳng} \\ &\equiv p \wedge (q \vee \neg q) \equiv p && \text{luật phân phối thứ nhất.} \end{aligned} $$
2. Cả hai vế có bảng T, T, T, F. Theo @ex:stmt-negate-implication và luật phân phối thứ hai, $\neg(p \Rightarrow q) \vee q \equiv (p \wedge \neg q) \vee q \equiv (p \vee q) \wedge (\neg q \vee q)$. Như ở câu 1, $\neg q \vee q$ là T ở mỗi hàng, nên công thức này tương đương với $p \vee q$.
3. Cả hai vế sai ở đúng ba hàng T T F, T F F và F T F, nơi $r$ sai và $p$ hoặc $q$ đúng. Chuỗi các luật: $(p \Rightarrow r) \wedge (q \Rightarrow r) \equiv (\neg p \vee r) \wedge (\neg q \vee r) \equiv (\neg p \wedge \neg q) \vee r \equiv \neg(p \vee q) \vee r \equiv (p \vee q) \Rightarrow r$, theo @prop:implication-as-or, luật phân phối thứ hai cùng luật giao hoán, luật De Morgan, và lại @prop:implication-as-or.
4. Cả hai vế đúng ở đúng hai hàng T T và F F. Chuỗi các luật: $\neg p \Leftrightarrow \neg q \equiv (\neg p \Rightarrow \neg q) \wedge (\neg q \Rightarrow \neg p) \equiv (q \Rightarrow p) \wedge (p \Rightarrow q) \equiv p \Leftrightarrow q$, theo @prop:stmt-iff-two-implications, hai lần @prop:contrapositive, và luật giao hoán.
:::

::: solution exr:stmt-second-distributive
1. Ở các hàng từ T T T đến F F F, $q \wedge r$ là T, F, F, F, T, F, F, F. Vậy $p \vee (q \wedge r)$ là T, T, T, T, T, F, F, F. Các cột $p \vee q$ và $p \vee r$ là T, T, T, T, T, T, F, F và T, T, T, T, T, F, T, F, và hội của chúng là T, T, T, T, T, F, F, F. Hai cột trùng nhau.
2. Theo luật De Morgan, $\neg(p \vee (q \wedge r)) \equiv \neg p \wedge (\neg q \vee \neg r)$ và $\neg((p \vee q) \wedge (p \vee r)) \equiv (\neg p \wedge \neg q) \vee (\neg p \wedge \neg r)$. Hai công thức này tương đương theo luật phân phối thứ nhất với $\neg p$, $\neg q$, $\neg r$ thay cho $p$, $q$, $r$. Hai công thức có các phủ định trùng nhau ở mọi hàng thì trùng nhau ở mọi hàng, nên luật thứ hai đúng.
3. Với $a = b = c = 1$: $a + bc = 2$ và $(a + b)(a + c) = 4$. Tổng quát, $(a + b)(a + c) = a^2 + ab + ac + bc$, nên đẳng thức xảy ra khi và chỉ khi $a^2 + ab + ac = a$, tức là $a(a + b + c - 1) = 0$: khi $a = 0$ hoặc $a + b + c = 1$.
:::

::: solution exr:stmt-xor
1. $p \oplus q$ là F, T, T, F và $p \Leftrightarrow q$ là T, F, F, T. Mỗi giá trị của cột này là phủ định của giá trị tương ứng ở cột kia.
2. Công thức $p \oplus q$ là T khi và chỉ khi đúng một trong hai chữ $p$, $q$ là T, và $\oplus\, r$ đổi giá trị khi và chỉ khi $r$ là T. Vậy $(p \oplus q) \oplus r$ là T khi và chỉ khi có một số lẻ chữ trong ba chữ là T. Lập luận tương tự đúng cho $p \oplus (q \oplus r)$. Cả hai cột đều là T, F, F, T, F, T, T, F ở các hàng từ T T T đến F F F.
3. $p \oplus p$ so sánh $p$ với chính nó, nên nó là F ở cả hai hàng. Tiếp theo, $p \oplus$ F có giá trị của $p$, và $p \oplus$ T có giá trị của $\neg p$. Nếu $q$ là F, $(p \oplus q) \oplus q$ là $p$. Nếu $q$ là T, nó là $\neg\neg p$, tức là $p$.
4. Nếu $p$ là F, cả hai vế đều là F. Nếu $p$ là T, cả hai vế có giá trị của $q \oplus r$. Vậy $\wedge$ phân phối đối với $\oplus$. Phép $\vee$ thì không: ở hàng T T T, $p \vee (q \oplus r)$ là T còn $(p \vee q) \oplus (p \vee r)$ là T $\oplus$ T, tức là F.
:::

::: solution exr:stmt-implication-brackets
1. Ở hàng F T F, $(p \Rightarrow q) \Rightarrow r$ là T $\Rightarrow$ F, tức là F, trong khi $p \Rightarrow (q \Rightarrow r)$ là T, vì $p$ là F.
2. $p \Rightarrow (q \Rightarrow r) \equiv \neg p \vee (\neg q \vee r) \equiv (\neg p \vee \neg q) \vee r \equiv \neg(p \wedge q) \vee r \equiv (p \wedge q) \Rightarrow r$, theo hai lần @prop:implication-as-or, luật kết hợp, luật De Morgan, và @prop:implication-as-or.
3. $p \Rightarrow (q \wedge r) \equiv \neg p \vee (q \wedge r) \equiv (\neg p \vee q) \wedge (\neg p \vee r) \equiv (p \Rightarrow q) \wedge (p \Rightarrow r)$, theo luật phân phối thứ hai.
4. Không. Ở hàng T F F, $(p \vee q) \Rightarrow r$ là F, trong khi $(p \Rightarrow r) \vee (q \Rightarrow r)$ là F $\vee$ T, tức là T. Thật ra $(p \Rightarrow r) \vee (q \Rightarrow r) \equiv \neg p \vee \neg q \vee r \equiv (p \wedge q) \Rightarrow r$.
:::

::: solution exr:stmt-valid-or-not
1. Hợp lệ. Tiền đề $\neg q$ chỉ đúng khi $q$ là F, và khi đó $p \vee q$ chỉ đúng khi $p$ là T.
2. Hợp lệ. Quy tắc bắc cầu cho $p \Rightarrow r$ từ hai tiền đề đầu, và modus tollens với $\neg r$ cho $\neg p$.
3. Hợp lệ. Giả sử có một hàng làm $q$ sai. Khi đó $p \Rightarrow q$ chỉ đúng nếu $p$ là F, và $\neg p \Rightarrow q$ chỉ đúng nếu $\neg p$ là F, tức là $p$ là T. Hai điều này không thể cùng xảy ra, nên ở mỗi hàng mà cả hai tiền đề đều đúng, $q$ đúng.
4. Không hợp lệ. Ở hàng mà $p$ là F, $q$ là T và $r$ là F, cả hai tiền đề đều đúng, vì $p$ sai, còn $q \Rightarrow r$ sai.
5. Không hợp lệ. Suy luận này phủ định giả thiết (@pit:stmt-deny-antecedent). Số 3 không chia hết cho 9, nhưng nó chia hết cho 3.
:::

::: solution exr:stmt-count-tables
1. Mỗi hàng trong bốn hàng nhận T hoặc F, nên có $2^4 = 16$ cột cuối.
2. Bảng sau danh sách này cho một công thức ứng với mỗi cột cuối. Cột liệt kê các giá trị ở các hàng T T, T F, F T, F F.
3. Một bảng với $n$ chữ có $2^n$ hàng, và mỗi hàng nhận T hoặc F, nên có $2^{2^n}$ cột cuối. Với $n = 3$ có $2^8 = 256$ cột, và với $n = 5$ có $2^{32} = 4\,294\,967\,296$ cột.

| Cột | Công thức | Cột | Công thức |
| --- | --- | --- | --- |
| T T T T | $p \vee \neg p$ | F T T T | $\neg(p \wedge q)$ |
| T T T F | $p \vee q$ | F T T F | $p \oplus q$ |
| T T F T | $q \Rightarrow p$ | F T F T | $\neg q$ |
| T T F F | $p$ | F T F F | $p \wedge \neg q$ |
| T F T T | $p \Rightarrow q$ | F F T T | $\neg p$ |
| T F T F | $q$ | F F T F | $\neg p \wedge q$ |
| T F F T | $p \Leftrightarrow q$ | F F F T | $\neg p \wedge \neg q$ |
| T F F F | $p \wedge q$ | F F F F | $p \wedge \neg p$ |
:::

::: solution exr:stmt-go-laws
1. Mỗi lời gọi như `Equivalent("~(p & q)", "~p | ~q")` trả về `true`. Các bài kiểm thử của gói làm điều tương tự cho các luật ở @prop:stmt-laws.
2. Một vòng lặp qua chín cặp dựng hai xâu, chẳng hạn `"p -> (q | r)"` và `"(p -> q) | r"`, rồi gọi `Equivalent`. Có ba cặp vượt qua: $(\wedge, \wedge)$ và $(\vee, \vee)$, chính là các luật kết hợp, và $(\Rightarrow, \vee)$. Cặp cuối vượt qua vì $p \Rightarrow (q \vee r) \equiv \neg p \vee (q \vee r) \equiv (\neg p \vee q) \vee r \equiv (p \Rightarrow q) \vee r$.
:::

::: solution exr:stmt-lean-change
```lean
example (p q : Prop) (h : p ∧ q) : p := h.1

example (p q r : Prop) (hpq : p → q) (hqr : q → r) (hp : p) : r := hqr (hpq hp)

example (p q r : Prop) (hpq : p → q) (hpr : p → r) : p → q ∧ r :=
  fun hp => ⟨hpq hp, hpr hp⟩
```

Ở dòng thứ nhất, `h.1` là phần thứ nhất của cặp `h`, một chứng minh của `p`. Ở dòng thứ hai, `hpq hp` là một chứng minh của `q`, và cái máy `hqr` biến nó thành một chứng minh của `r`. Ở dòng thứ ba, mệnh đề là một phép kéo theo, nên chứng minh là một cái máy. Nhận một chứng minh `hp` của `p`, nó trả về cặp gồm `hpq hp`, một chứng minh của `q`, và `hpr hp`, một chứng minh của `r`.
:::

::: hint exr:stmt-dnf
Với mỗi hàng của bảng có giá trị T, hãy lập phép “và” của các chữ là T ở hàng đó và phủ định của các chữ là F. Hạng tử này chỉ đúng ở đúng hàng đó. Phép “hoặc” của các hạng tử này có bảng đã cho. Với một bảng không có T nào, hãy dùng $p \wedge \neg p$. Ở phần 2, công thức $(p \wedge q) \vee (p \wedge r) \vee (q \wedge r)$ ngắn hơn công thức mà phương pháp này cho.
:::

::: hint exr:stmt-complete-sets
Hãy thay mỗi $\vee$ trong một dạng chuẩn tuyển bằng $A \vee B \equiv \neg(\neg A \wedge \neg B)$, và mỗi $\wedge$ bằng $A \wedge B \equiv \neg(\neg A \vee \neg B)$. Với $\{\neg, \Rightarrow\}$, hãy dùng $A \vee B \equiv \neg A \Rightarrow B$. Ở phần 3, hãy dựng các công thức từng bước: một chữ là T ở hàng mà mọi chữ đều là T, và $\wedge$ cũng như $\vee$ của hai phần là T đều cho T. Vậy không công thức nào chỉ dùng $\wedge$ và $\vee$ có bảng của $\neg p$. Cùng lập luận đó giải quyết phần 4, vì T $\Rightarrow$ T là T.
:::

::: hint exr:stmt-nand
$\neg p \equiv p \uparrow p$, $p \wedge q \equiv (p \uparrow q) \uparrow (p \uparrow q)$ và $p \vee q \equiv (p \uparrow p) \uparrow (q \uparrow q)$. Ở phần 3, một phép nối đầy đủ $c$ phải cho F ở hàng T T, vì nếu không thì, như ở @exr:stmt-complete-sets, mọi công thức đều là T ở hàng mà mọi chữ đều là T. Tương tự, nó phải cho T ở hàng F F. Còn lại bốn bảng: hai bảng là $\uparrow$ và $\downarrow$, và hai bảng kia là $\neg p$ và $\neg q$, chỉ dựng được các công thức theo một chữ.
:::

::: hint exr:stmt-knights-knaves
Trong mỗi câu đố, hãy thử $a$ đúng và $a$ sai, và tìm giá trị của $b$ làm $a \Leftrightarrow S$ đúng. Các đáp số là: (1) A là hiệp sĩ và B là kẻ bịp; (2) A là kẻ bịp và B là hiệp sĩ; (3) cả hai đều là hiệp sĩ. Ở phần 4, gọi $k$ là “bạn là hiệp sĩ” và $\ell$ là “con đường bên trái dẫn tới làng”, và hãy hỏi “$k \Leftrightarrow \ell$ có đúng không?”. Một hiệp sĩ trả lời có khi câu hỏi đúng, và một kẻ bịp trả lời có khi câu hỏi sai. Vậy câu trả lời là có khi và chỉ khi $k \Leftrightarrow (k \Leftrightarrow \ell)$ đúng, và công thức này tương đương với $\ell$.
:::
