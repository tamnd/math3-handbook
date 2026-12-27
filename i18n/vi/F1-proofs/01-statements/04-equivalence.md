---
title: Tương đương logic
source: content/F1-proofs/01-statements/04-equivalence.md
source_hash: "100e4de0"
translator: agent
reviewed_by: ""
---

Hãy so sánh hai câu về một ngày: “trời không vừa lạnh vừa mưa” và “trời không lạnh hoặc trời không mưa”. Với $p$ là “trời lạnh” và $q$ là “trời mưa”, hai câu đó là $\neg(p \wedge q)$ và $\neg p \vee \neg q$. Sau đây là bảng chân trị của chúng đặt cạnh nhau:

| $p$ | $q$ | $p \wedge q$ | $\neg(p \wedge q)$ | $\neg p$ | $\neg q$ | $\neg p \vee \neg q$ |
| --- | --- | --- | --- | --- | --- | --- |
| T | T | T | F | F | F | F |
| T | F | F | T | F | T | T |
| F | T | F | T | T | F | T |
| F | F | F | T | T | T | T |

Cột thứ tư và cột cuối trùng nhau ở mọi hàng. Vậy dù $p$ và $q$ nói gì, và dù giá trị chân lý của chúng là gì, hai công thức luôn cho cùng một giá trị chân lý. Chúng là hai cách viết của cùng một mệnh đề.

::: definition def:logical-equivalence (Tương đương logic)
Hai công thức $A$ và $B$ là **tương đương logic** khi chúng có cùng giá trị chân lý ở mỗi hàng của bảng chân trị theo mọi chữ có mặt trong chúng. Khi đó ta viết $A \equiv B$.
:::

::: lean def:logical-equivalence
:::

Dấu $\equiv$ không phải là một phép nối. $A \Leftrightarrow B$ là một công thức, có thể đúng ở một số hàng và sai ở các hàng khác; còn $A \equiv B$ là một khẳng định về hai công thức, nói rằng $A \Leftrightarrow B$ đúng ở mọi hàng. Một tương đương logic là phiên bản logic của một hằng đẳng thức trong đại số như $(a + b)^2 = a^2 + 2ab + b^2$, đúng với mọi số $a$ và $b$.

::: proposition prop:de-morgan-logic (Luật De Morgan)
Cho $p$ và $q$ là các mệnh đề. Khi đó
$$ \neg(p \wedge q) \equiv \neg p \vee \neg q \qquad\text{và}\qquad \neg(p \vee q) \equiv \neg p \wedge \neg q . $$
:::

::: proof
Bảng ở đầu mục này chứng minh luật thứ nhất. Với luật thứ hai:

| $p$ | $q$ | $p \vee q$ | $\neg(p \vee q)$ | $\neg p$ | $\neg q$ | $\neg p \wedge \neg q$ |
| --- | --- | --- | --- | --- | --- | --- |
| T | T | T | F | F | F | F |
| T | F | T | F | F | T | F |
| F | T | T | F | T | F | F |
| F | F | F | T | T | T | T |

Cột thứ tư và cột cuối trùng nhau ở mọi hàng.
:::

::: lean prop:de-morgan-logic
:::

Nói bằng lời: để phủ định một mệnh đề “và”, ta phủ định cả hai phần và đổi “và” thành “hoặc”; để phủ định một mệnh đề “hoặc”, ta phủ định cả hai phần và đổi “hoặc” thành “và”. Phủ định của “$x \ge 1$ và $x \le 2$” là “$x < 1$ hoặc $x > 2$”. Phủ định của “số đó là số chẵn hoặc số nguyên tố” là “số đó là số lẻ và không phải là số nguyên tố”.

## Các luật logic

Luật De Morgan là hai trong một danh sách ngắn các tương đương mà ta dùng thường xuyên. Mỗi luật đều kiểm tra được bằng một bảng, theo cùng cách đó.

::: proposition prop:stmt-laws (Các luật logic)
Cho $p$, $q$ và $r$ là các mệnh đề.

1. Phủ định kép: $\neg\neg p \equiv p$.
2. Luật giao hoán: $p \wedge q \equiv q \wedge p$ và $p \vee q \equiv q \vee p$.
3. Luật kết hợp: $(p \wedge q) \wedge r \equiv p \wedge (q \wedge r)$ và $(p \vee q) \vee r \equiv p \vee (q \vee r)$.
4. Luật phân phối: $p \wedge (q \vee r) \equiv (p \wedge q) \vee (p \wedge r)$ và $p \vee (q \wedge r) \equiv (p \vee q) \wedge (p \vee r)$.
5. Luật lũy đẳng: $p \wedge p \equiv p$ và $p \vee p \equiv p$.
:::

::: proof
1. Khi $p$ là T, $\neg p$ là F và $\neg\neg p$ là T. Khi $p$ là F, $\neg p$ là T và $\neg\neg p$ là F. Ở cả hai hàng, $\neg\neg p$ có giá trị của $p$.
2. Định nghĩa của $\wedge$ và $\vee$ đối xử với hai phần của chúng như nhau: “cả hai đều đúng” và “ít nhất một phần đúng” không phụ thuộc vào thứ tự.
3. Mỗi vế của luật thứ nhất đúng khi và chỉ khi cả ba mệnh đề $p$, $q$, $r$ đều đúng. Mỗi vế của luật thứ hai sai khi và chỉ khi cả ba đều sai.

Với luật lũy đẳng (phần 5), $p \wedge p$ đúng khi cả hai phần đều đúng, nghĩa là khi $p$ đúng. $p \vee p$ đúng khi ít nhất một phần đúng, nghĩa là khi $p$ đúng.

Với luật phân phối (phần 4), luật thứ nhất có bảng sau, gồm tám hàng cho ba chữ:

| $p$ | $q$ | $r$ | $q \vee r$ | $p \wedge (q \vee r)$ | $p \wedge q$ | $p \wedge r$ | $(p \wedge q) \vee (p \wedge r)$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T | T | T | T | T | T | T | T |
| T | T | F | T | T | T | F | T |
| T | F | T | T | T | F | T | T |
| T | F | F | F | F | F | F | F |
| F | T | T | T | F | F | F | F |
| F | T | F | T | F | F | F | F |
| F | F | T | T | F | F | F | F |
| F | F | F | F | F | F | F | F |

Cột thứ năm và cột cuối trùng nhau. Luật thứ hai có một bảng cùng cỡ, và @exr:stmt-second-distributive yêu cầu bạn viết bảng đó.
:::

::: lean prop:stmt-laws
:::

Luật phân phối trông giống luật $a(b + c) = ab + ac$ của các số, với $\wedge$ đóng vai phép nhân và $\vee$ đóng vai phép cộng. Nhưng logic có hai luật phân phối, còn các số chỉ có một: $a + bc = (a + b)(a + c)$ sai với hầu hết các số.

Hai quy tắc cho phép ta dùng các luật bên trong những công thức lớn hơn. Cả hai đều đúng vì một luật đúng ở mọi hàng, dù giá trị chân lý của các chữ của nó là gì.

::: remark rem:stmt-substitution (Dùng một luật bên trong một công thức)
1. Trong một tương đương logic, ta có thể thay một chữ bằng một công thức bất kỳ, với cùng một công thức ở mọi chỗ chữ đó xuất hiện. Chẳng hạn, luật De Morgan thứ nhất với $\neg r$ thay cho $q$ cho $\neg(p \wedge \neg r) \equiv \neg p \vee \neg\neg r$.
2. Nếu $A \equiv B$, và $A$ là một phần của một công thức lớn hơn, thì ta có thể thay phần đó bằng $B$, và công thức mới tương đương với công thức cũ. Chẳng hạn, $\neg\neg r \equiv r$, nên $\neg p \vee \neg\neg r \equiv \neg p \vee r$.
3. Nếu $A \equiv B$ và $B \equiv C$, thì $A \equiv C$. Vậy ta có thể viết một chuỗi $A \equiv B \equiv C \equiv \dots$ và đọc ra công thức đầu và công thức cuối.
:::

## Phép kéo theo dưới các dạng khác

Phép kéo theo có hai dạng không dùng mũi tên. Cả hai là gốc của nhiều chứng minh ở Chương 3.

::: proposition prop:implication-as-or (Phép kéo theo viết thành phép tuyển)
Cho $p$ và $q$ là các mệnh đề. Khi đó $p \Rightarrow q \equiv \neg p \vee q$.
:::

::: proof
| $p$ | $q$ | $p \Rightarrow q$ | $\neg p$ | $\neg p \vee q$ |
| --- | --- | --- | --- | --- |
| T | T | T | F | T |
| T | F | F | F | F |
| F | T | T | T | T |
| F | F | T | T | T |

Cột thứ ba và cột cuối trùng nhau ở mọi hàng.
:::

::: lean prop:implication-as-or
:::

Mệnh đề này nói đúng điều mà lời hứa ở @sec:if-then khẳng định: “trời không mưa, hoặc mình mang ô”. Từ nó và các luật, ta có phủ định của một phép kéo theo. Ta viết các bước thành một chuỗi, với lý do của mỗi bước ở bên phải. Bước đầu dùng @prop:implication-as-or.

::: example ex:stmt-negate-implication (Phủ định của một phép kéo theo)
$$ \begin{aligned} \neg(p \Rightarrow q) &\equiv \neg(\neg p \vee q) && \text{kéo theo thành tuyển} \\ &\equiv \neg\neg p \wedge \neg q && \text{luật De Morgan} \\ &\equiv p \wedge \neg q && \text{phủ định kép.} \end{aligned} $$
Vậy phủ định của “nếu trời mưa, mình sẽ mang ô” là “trời mưa và mình không mang ô”, trường hợp duy nhất ở @fig:stmt-promise-cases làm thất hứa. Phủ định của một phép kéo theo không phải là một phép kéo theo.
:::

Bây giờ hãy đổi chỗ hai phần của $p \Rightarrow q$ và phủ định cả hai. Kết quả là **mệnh đề phản đảo** $\neg q \Rightarrow \neg p$ của phép kéo theo $p \Rightarrow q$. Mệnh đề phản đảo của “nếu trời mưa, mình sẽ mang ô” là “nếu mình không mang ô thì trời không mưa”. Nó nói cùng một điều bằng lời khác: mỗi khi chiếc ô nằm ở nhà thì trời đã không mưa, vì trời mưa mà không mang ô thì không thể xảy ra.

::: proposition prop:contrapositive (Một phép kéo theo và mệnh đề phản đảo của nó)
Cho $p$ và $q$ là các mệnh đề. Khi đó $p \Rightarrow q \equiv \neg q \Rightarrow \neg p$.
:::

::: proof
Ta chứng minh bằng một chuỗi các luật, được vẽ ở @fig:stmt-equivalence-chain. Ở đây “kéo theo thành tuyển” là tên của @prop:implication-as-or:
$$ \begin{aligned} p \Rightarrow q &\equiv \neg p \vee q && \text{kéo theo thành tuyển} \\ &\equiv q \vee \neg p && \text{luật giao hoán} \\ &\equiv \neg\neg q \vee \neg p && \text{phủ định kép} \\ &\equiv \neg q \Rightarrow \neg p && \text{kéo theo thành tuyển.} \end{aligned} $$
Bước cuối dùng @prop:implication-as-or theo chiều từ phải sang trái, với $\neg q$ thay cho $p$ và $\neg p$ thay cho $q$ (@rem:stmt-substitution).
:::

::: lean prop:contrapositive
:::

::: figure fig:stmt-equivalence-chain {fig=f1-equivalence-chain width=1}
Chứng minh của @prop:contrapositive dưới dạng một chuỗi. Mỗi mũi tên là một luật, và mỗi công thức tương đương với công thức đứng trước nó, nên công thức đầu tương đương với công thức cuối.
:::

Một chứng minh bằng chuỗi các luật không cần bảng, và nó cho thấy vì sao hai công thức trùng nhau. Một bảng kiểm tra mọi hàng và không cần ý tưởng nào. Cả hai đều là chứng minh đầy đủ. Với một công thức có nhiều chữ, chuỗi ngắn hơn: một bảng với năm chữ có 32 hàng.

::: proposition prop:stmt-iff-two-implications (Phép tương đương là hai phép kéo theo)
Cho $p$ và $q$ là các mệnh đề. Khi đó $p \Leftrightarrow q \equiv (p \Rightarrow q) \wedge (q \Rightarrow p)$.
:::

::: proof
| $p$ | $q$ | $p \Rightarrow q$ | $q \Rightarrow p$ | $(p \Rightarrow q) \wedge (q \Rightarrow p)$ | $p \Leftrightarrow q$ |
| --- | --- | --- | --- | --- | --- |
| T | T | T | T | T | T |
| T | F | F | T | F | F |
| F | T | T | F | F | F |
| F | F | T | T | T | T |

Hai cột cuối trùng nhau ở mọi hàng.
:::

::: lean prop:stmt-iff-two-implications
:::

Đây là cách ta chứng minh một mệnh đề “$p$ khi và chỉ khi $q$” ở Chương 3: ta chứng minh $p \Rightarrow q$, rồi chứng minh $q \Rightarrow p$.

::: pitfall pit:stmt-four-implications
Một phép kéo theo $p \Rightarrow q$ có ba mệnh đề họ hàng: mệnh đề đảo $q \Rightarrow p$, mệnh đề phản đảo $\neg q \Rightarrow \neg p$, và mệnh đề phản $\neg p \Rightarrow \neg q$. Chỉ có mệnh đề phản đảo tương đương với phép kéo theo. Mệnh đề phản là mệnh đề phản đảo của mệnh đề đảo, nên nó tương đương với mệnh đề đảo. Với các số nguyên: “nếu $n$ chia hết cho 4 thì $n$ là số chẵn” đúng, và mệnh đề phản đảo của nó, “nếu $n$ là số lẻ thì $n$ không chia hết cho 4”, cũng đúng. Mệnh đề đảo “nếu $n$ là số chẵn thì $n$ chia hết cho 4” và mệnh đề phản “nếu $n$ không chia hết cho 4 thì $n$ là số lẻ” đều sai với $n = 6$.
:::

::: pitfall pit:stmt-negate-and-carelessly
Phủ định của “$p$ và $q$” không phải là “không $p$ và không $q$”. Phủ định của “số đó là số chẵn và lớn hơn 10” là “số đó là số lẻ hoặc không lớn hơn 10”. Số 4 làm mệnh đề ban đầu sai, nhưng nó không phải là số lẻ.
:::

::: check chk:stmt-equivalence
1. Hãy phủ định “$x > 0$ và $y > 0$” với các số thực $x$ và $y$, mà không dùng chữ “không”.
2. Hãy viết mệnh đề phản đảo và mệnh đề đảo của “nếu một số tự nhiên có chữ số tận cùng là 5 thì nó chia hết cho 5”. Mệnh đề nào trong hai mệnh đề đó đúng?
3. Hãy chứng minh bằng một chuỗi các luật rằng $\neg(p \vee \neg q) \equiv \neg p \wedge q$.
4. $p \Rightarrow q$ có tương đương với $\neg p \Rightarrow \neg q$ không? Hãy chỉ ra một hàng của bảng chân trị cho phép quyết định.
:::
