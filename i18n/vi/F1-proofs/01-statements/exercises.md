---
title: Bài tập
source: content/F1-proofs/01-statements/exercises.md
source_hash: "d95eb174"
translator: agent
reviewed_by: ""
---

::: exercise exr:stmt-which-statements {level=1}
Những câu nào sau đây là mệnh đề? Hãy cho biết giá trị chân lý của mỗi mệnh đề.

1. $2^{10} > 1000$.
2. 91 có phải là số nguyên tố không?
3. 91 là một số nguyên tố.
4. $x^2 + 1 > 0$ với mỗi số thực $x$.
5. $x^2 + 1 = 0$.
6. Hãy cộng 5 vào cả hai vế.
7. Mỗi số chẵn lớn hơn 2 là tổng của hai số nguyên tố.
:::

::: exercise exr:stmt-truth-tables {level=1}
Hãy viết bảng chân trị của mỗi công thức. Cho biết công thức nào là hằng đúng và công thức nào là hằng sai.

1. $p \wedge \neg q$.
2. $\neg(p \vee q) \vee p$.
3. $p \Rightarrow (q \Rightarrow p)$.
4. $(p \Rightarrow q) \wedge (p \wedge \neg q)$.
5. $(p \Rightarrow q) \wedge (q \Rightarrow r)$.
:::

::: exercise exr:stmt-translate {level=1}
Với các số thực $x$ và $y$, gọi $p$ là “$x > 0$”, $q$ là “$y > 0$” và $r$ là “$xy > 0$”. Hãy viết mỗi câu thành một công thức.

1. $x$ và $y$ đều dương.
2. Ít nhất một trong hai số $x$ và $y$ không dương.
3. Nếu $x$ và $y$ dương thì $xy$ dương.
4. $xy$ dương chỉ khi $x$ dương.
5. $x$ dương trừ khi $xy$ không dương.
6. $x$ dương hoặc $y$ dương, nhưng không phải cả hai.
:::

::: exercise exr:stmt-to-english {level=1}
Gọi $p$ là “tàu đến muộn” và $q$ là “tôi đi xe buýt”. Hãy viết mỗi công thức thành một câu tiếng Việt thông thường.

1. $\neg p \wedge q$.
2. $p \Rightarrow q$.
3. $\neg q \Rightarrow \neg p$.
4. $q \Rightarrow p$.
5. $\neg(p \vee q)$.
6. $p \Leftrightarrow q$.

Những công thức nào trong số này nói cùng một điều?
:::

::: exercise exr:stmt-negate {level=1}
Hãy viết phủ định của mỗi mệnh đề mà không dùng cụm “không đúng rằng”. Hãy dùng luật De Morgan và @ex:stmt-negate-implication.

1. 12 chia hết cho 3 và cho 5.
2. $x \le 0$ hoặc $x \ge 1$.
3. Nếu trời mưa thì trận đấu bị hủy.
4. Số đó là số nguyên tố và là số lẻ.
5. Nếu $n$ là số chẵn thì $n^2$ là số chẵn.
:::

::: exercise exr:stmt-converse-contrapositive {level=1}
Với mỗi phép kéo theo về một số nguyên $n$ dưới đây, hãy viết mệnh đề đảo và mệnh đề phản đảo. Hãy xác định mệnh đề nào trong ba mệnh đề đúng với mọi số nguyên $n$, và với mỗi mệnh đề sai, hãy cho một giá trị của $n$ chứng tỏ điều đó.

1. Nếu $n > 5$ thì $n > 3$.
2. Nếu $n$ chia hết cho 10 thì $n$ chia hết cho 5.
3. Nếu $n^2 = 4$ thì $n = 2$.
:::

::: exercise exr:stmt-lean-read {level=1 lean=true}
Sau đây là bốn dòng Lean.

```lean
theorem t1 (p q : Prop) (hp : p) (hq : q) : p ∧ q := ⟨hp, hq⟩
theorem t2 (p q r : Prop) (h : p ∧ q ∧ r) : r := h.2.2
example : 10 - 3 = 7 := rfl
example (p q : Prop) (hq : q) (hpq : p → q) : p := hpq hq
```

1. Với `t1` và `t2`, hãy chỉ ra các giả thiết và viết mệnh đề bằng các ký hiệu của cuốn sách này.
2. Lean đọc `p ∧ q ∧ r` thành `p ∧ (q ∧ r)`. Hãy giải thích vì sao `h.2.2` là một chứng minh của `r`.
3. Lean từ chối một trong bốn dòng. Đó là dòng nào, và vì sao? Dòng đó mắc lỗi nào trong các lỗi ở @sec:tautologies?
:::

::: exercise exr:stmt-laws-proof {level=2}
Hãy chứng minh mỗi tương đương hai lần: một lần bằng bảng chân trị, và một lần bằng một chuỗi các luật ở @sec:equivalence.

1. $p \vee (p \wedge q) \equiv p$. (Với chuỗi các luật, trước hết hãy chỉ ra $p \equiv p \wedge (q \vee \neg q)$.)
2. $\neg(p \Rightarrow q) \vee q \equiv p \vee q$.
3. $(p \Rightarrow r) \wedge (q \Rightarrow r) \equiv (p \vee q) \Rightarrow r$.
4. $p \Leftrightarrow q \equiv \neg p \Leftrightarrow \neg q$.
:::

::: exercise exr:stmt-second-distributive {level=2}
1. Hãy viết bảng chân trị tám hàng chứng minh luật phân phối thứ hai $p \vee (q \wedge r) \equiv (p \vee q) \wedge (p \vee r)$.
2. Hãy suy ra luật thứ hai từ luật thứ nhất bằng luật De Morgan: phủ định cả hai vế, và thay mỗi chữ bằng phủ định của nó.
3. Hãy tìm các số thực $a$, $b$, $c$ với $a + bc \ne (a + b)(a + c)$, và tìm điều kiện của $a$, $b$, $c$ để có đẳng thức.
:::

::: exercise exr:stmt-xor {level=2}
Viết $p \oplus q$ cho phép tuyển loại trừ ở @ex:stmt-xor-table, mệnh đề đúng khi đúng một trong hai mệnh đề $p$ và $q$ đúng.

1. Hãy chứng minh rằng $p \oplus q \equiv \neg(p \Leftrightarrow q)$.
2. Hãy chứng minh rằng $(p \oplus q) \oplus r \equiv p \oplus (q \oplus r)$. Khi nào công thức này đúng?
3. Hãy chỉ ra rằng $p \oplus p$ là một hằng sai và $(p \oplus q) \oplus q \equiv p$.
4. Hãy chỉ ra rằng $\wedge$ phân phối đối với $\oplus$: $p \wedge (q \oplus r) \equiv (p \wedge q) \oplus (p \wedge r)$. Phép $\vee$ có phân phối đối với $\oplus$ không?
:::

::: exercise exr:stmt-implication-brackets {level=2}
1. Hãy chỉ ra rằng $(p \Rightarrow q) \Rightarrow r$ và $p \Rightarrow (q \Rightarrow r)$ không tương đương logic. Vậy dấu ngoặc trong một chuỗi mũi tên là quan trọng.
2. Hãy chứng minh rằng $p \Rightarrow (q \Rightarrow r) \equiv (p \wedge q) \Rightarrow r$.
3. Hãy chứng minh rằng $p \Rightarrow (q \wedge r) \equiv (p \Rightarrow q) \wedge (p \Rightarrow r)$.
4. $(p \vee q) \Rightarrow r$ có tương đương với $(p \Rightarrow r) \vee (q \Rightarrow r)$ không?
:::

::: exercise exr:stmt-valid-or-not {level=2}
Hãy xác định mỗi suy luận sau có hợp lệ hay không. Với một suy luận hợp lệ, hãy gọi tên một dạng ở @prop:stmt-argument-forms mà nó dùng hoặc đưa ra một bảng. Với một suy luận không hợp lệ, hãy chỉ ra một hàng của bảng chứng tỏ điều đó.

1. $p \vee q$ và $\neg q$, vậy $p$.
2. $p \Rightarrow q$, $q \Rightarrow r$ và $\neg r$, vậy $\neg p$.
3. $p \Rightarrow q$ và $\neg p \Rightarrow q$, vậy $q$.
4. $p \Rightarrow q$ và $p \Rightarrow r$, vậy $q \Rightarrow r$.
5. Nếu số đó chia hết cho 9 thì nó chia hết cho 3. Số đó không chia hết cho 9. Vậy nó không chia hết cho 3.
:::

::: exercise exr:stmt-count-tables {level=2}
1. Cột cuối của một bảng chân trị với các chữ $p$ và $q$ là một danh sách gồm bốn giá trị T hoặc F. Có bao nhiêu cột cuối khác nhau?
2. Với mỗi cột cuối có thể có, hãy cho một công thức có bảng đó. (Nhiều công thức như vậy có trong chương này.)
3. Một bảng chân trị với $n$ chữ có bao nhiêu cột cuối khác nhau? Hãy tính số đó với $n = 3$ và $n = 5$.
:::

::: exercise exr:stmt-go-laws {level=2 compute=true}
Hãy dùng gói Go `truthtable` ở @sec:not-and-or. Hàm `Equivalent` của gói kiểm tra xem hai công thức, viết bằng `~ & | -> <->`, có tương đương logic hay không.

1. Hãy dùng nó để kiểm tra các luật ở @prop:stmt-laws và @exr:stmt-laws-proof.
2. Cho $c_1$ và $c_2$ là các phép nối trong số $\wedge$, $\vee$, $\Rightarrow$. Hãy viết một chương trình kiểm tra, với mỗi cặp trong chín cặp, xem $p \mathbin{c_1} (q \mathbin{c_2} r) \equiv (p \mathbin{c_1} q) \mathbin{c_2} r$ hay không. Hãy giải thích mỗi cặp vượt qua phép kiểm tra bằng các luật của chương này.
:::

::: exercise exr:stmt-lean-change {level=2 lean=true}
Hãy viết một dòng Lean cho mỗi mệnh đề, theo cách viết ở @sec:lean. Hãy dùng `h.1`, `h.2`, dấu ngoặc nhọn, và các cái máy nhận một chứng minh làm dữ liệu vào.

1. Với các mệnh đề $p$ và $q$: nếu $p \wedge q$ thì $p$.
2. Quy tắc bắc cầu: từ `hpq : p → q`, `hqr : q → r` và `hp : p`, một chứng minh của `r`.
3. Từ `hpq : p → q` và `hpr : p → r`, một chứng minh của `p → q ∧ r`. (Hãy dùng `fun hp => ...`.)
4. Hãy giải thích bằng lời vì sao mỗi dòng của bạn là một chứng minh đúng.
:::

::: exercise exr:stmt-dnf {level=3}
Một công thức ở dạng chuẩn tuyển khi nó là một phép “hoặc” của các hạng tử, và mỗi hạng tử là một phép “và” của các chữ và phủ định của các chữ, chẳng hạn $(p \wedge \neg q) \vee (\neg p \wedge q \wedge r)$.

1. Hãy viết $p \Leftrightarrow q$ và $p \oplus q$ ở dạng chuẩn tuyển.
2. Hãy tìm một công thức ở dạng chuẩn tuyển cho bảng với ba chữ nhận giá trị T đúng ở các hàng có ít nhất hai chữ là T.
3. Hãy chứng minh rằng mỗi bảng chân trị, với số chữ bất kỳ, là bảng của một công thức ở dạng chuẩn tuyển. Bạn làm gì với một bảng không có T nào ở cột cuối?
:::

::: exercise exr:stmt-complete-sets {level=3}
Một tập các phép nối là đầy đủ khi mỗi bảng chân trị là bảng của một công thức chỉ dùng các phép nối đó.

1. Hãy dùng @exr:stmt-dnf và luật De Morgan để chứng minh rằng $\{\neg, \wedge\}$ đầy đủ, và $\{\neg, \vee\}$ đầy đủ.
2. Hãy chứng minh rằng $\{\neg, \Rightarrow\}$ đầy đủ.
3. Hãy chứng minh rằng $\{\wedge, \vee\}$ không đầy đủ. Hãy chỉ ra rằng mỗi công thức chỉ dùng $\wedge$ và $\vee$ đều đúng ở hàng mà mọi chữ đều là T.
4. $\{\wedge, \vee, \Rightarrow\}$ có đầy đủ không?
:::

::: exercise exr:stmt-nand {level=3}
Viết $p \uparrow q$ cho $\neg(p \wedge q)$, “không phải cả hai”, và $p \downarrow q$ cho $\neg(p \vee q)$, “không ... cũng không”.

1. Hãy biểu diễn $\neg p$, $p \wedge q$ và $p \vee q$ chỉ bằng $\uparrow$.
2. Hãy suy ra từ @exr:stmt-complete-sets rằng $\{\uparrow\}$ đầy đủ. Hãy chứng minh điều tương tự cho $\{\downarrow\}$.
3. Hãy chỉ ra rằng không có phép nối hai chữ nào khác tự nó là đầy đủ. (Hãy xét hàng mà mọi chữ đều là T và hàng mà mọi chữ đều là F.)
:::

::: exercise exr:stmt-knights-knaves {level=4 source=smullyan1978}
Trên một hòn đảo, mỗi người hoặc là một hiệp sĩ, người luôn nói thật, hoặc là một kẻ bịp, người luôn nói dối. Gọi $a$ là mệnh đề “A là một hiệp sĩ”. Một câu $S$ do A nói cho ta phép tương đương $a \Leftrightarrow S$, và phép tương đương này phải đúng.

1. A nói: “Trong hai chúng tôi, có ít nhất một người là kẻ bịp.” A và B là ai?
2. A nói: “Cả hai chúng tôi đều là kẻ bịp.” A và B là ai?
3. A nói: “Tôi là kẻ bịp hoặc B là hiệp sĩ.” A và B là ai?
4. Bạn đứng ở một ngã ba đường cùng với một người dân trên đảo, và bạn không biết người đó là hiệp sĩ hay kẻ bịp. Một trong hai con đường dẫn tới làng. Hãy tìm một câu hỏi có câu trả lời là có hoặc không, cho bạn biết con đường đó. Hãy chứng minh bằng một bảng chân trị rằng câu hỏi của bạn có tác dụng.

Smullyan dựng cả một cuốn sách câu đố từ hòn đảo này [@smullyan1978, Chapter 3].
:::

## Cùng thảo luận

- Hãy giải thích cho một người bạn vì sao “nếu lợn biết bay thì $1 = 2$” là một mệnh đề đúng. Hãy dùng lời hứa ở @fig:stmt-promise-cases.
- Hãy tìm ba câu trong một tờ báo, một văn bản luật hay một quảng cáo có dùng “nếu”, “chỉ khi” hoặc “trừ khi”. Hãy viết mỗi câu thành một công thức, và thảo luận xem người viết có muốn nói cả mệnh đề đảo hay không.
- Hãy thảo luận với một người bạn về sự khác nhau giữa “tương đương logic” và “bằng nhau”. $p \wedge q$ có phải là cùng một công thức với $q \wedge p$ không?
- Hãy đố câu đố bốn tấm thẻ ở phần mở đầu với một người bạn chưa đọc chương này, rồi đố phiên bản về tuổi được uống bia. Phiên bản nào dễ hơn với họ, và vì sao?
- Hãy gõ các dòng ở @sec:lean vào trình soạn thảo Lean trên web, thay đổi một ký hiệu trong mỗi dòng, và xem các thông báo mà Lean đưa ra.
