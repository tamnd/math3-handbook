---
title: Công thức như những đối tượng
source: content/F2-logic/01-propositional-formulas/01-plf-formulas.md
source_hash: "be3a7627"
translator: agent
reviewed_by: ""
---

Một công thức của F1 như $(p \wedge q) \Rightarrow \neg r$ là một khuôn mẫu cho các phát biểu: đặt các phát biểu vào chỗ $p$, $q$ và $r$, và bạn được một phát biểu. Trong cuốn sách này, một công thức là một xâu hữu hạn các ký hiệu, một thứ mà ta có thể đếm, cắt và so sánh, như ta làm với các số. Mục này cố định các ký hiệu và nói những xâu nào là công thức.

## Các ký hiệu

::: definition def:plf-propositional-variable (Biến mệnh đề và ký hiệu)
Các **biến mệnh đề** là các ký hiệu $p_0, p_1, p_2, \dots$, mỗi ký hiệu ứng với một số tự nhiên. Các ký hiệu khác là hằng $\bot$, các phép nối $\neg$, $\wedge$, $\vee$, $\to$ và $\leftrightarrow$, và hai dấu ngoặc $($ và $)$. Một *xâu* là một dãy hữu hạn các ký hiệu.
:::

::: lean def:plf-propositional-variable
:::

Ta cũng viết $p$, $q$ và $r$ cho các biến mệnh đề. Mỗi biến là một ký hiệu: $p_{12}$ là một ký hiệu chứ không phải ba. Hằng $\bot$, đọc là “falsum”, đại diện cho một phát biểu sai cố định. Phép nối $\to$ là “nếu ... thì” của F1, mà F1 viết là $\Rightarrow$; lý do cho mũi tên mới được nói ở dưới. Một xâu có một độ dài, là số ký hiệu của nó, và hai xâu bằng nhau khi chúng có cùng độ dài và cùng ký hiệu ở mỗi vị trí. Xâu $\sigma\tau$ là $\sigma$ theo sau bởi $\tau$, và $\sigma$ là một *đoạn đầu* của $\sigma\tau$; nó là một đoạn đầu thực sự khi $\tau$ khác rỗng.

Tập các biến là đếm được (F1, Mục 10.3). Một số chương sau cần nhiều biến hơn, và mọi kết quả của chương này đúng cho một tập biến bất kỳ, với cùng các chứng minh.

## Công thức

Một công thức là một xâu mà ta có thể dựng từ các biến và $\bot$ bằng các phép nối, mỗi lần một bước. Một danh sách các bước là một chứng chỉ rằng xâu đó là một công thức.

::: definition def:plf-formula (Công thức)
Một *dãy cấu tạo* là một dãy hữu hạn các xâu $\sigma_1, \dots, \sigma_n$ trong đó mỗi $\sigma_k$ có một trong các dạng sau:

1. một biến mệnh đề, hoặc $\bot$;
2. $\neg \sigma_i$ với một $i < k$ nào đó;
3. $(\sigma_i \wedge \sigma_j)$, $(\sigma_i \vee \sigma_j)$, $(\sigma_i \to \sigma_j)$ hoặc $(\sigma_i \leftrightarrow \sigma_j)$ với các $i, j < k$ nào đó.

Một xâu là một **công thức mệnh đề**, hay một công thức, khi nó là xâu cuối cùng của một dãy cấu tạo nào đó. Các công thức có dạng 1 là các công thức *nguyên tử*.
:::

::: lean def:plf-formula
:::

Các phép nối hai ngôi đi kèm một cặp dấu ngoặc, còn $\neg$ không đi kèm dấu ngoặc nào. Ta viết $\circ$ cho một phép nối bất kỳ trong bốn phép nối hai ngôi, nên dạng 3 là $(\sigma_i \circ \sigma_j)$.

::: example ex:plf-construction (Một dãy cấu tạo)
Xâu $((p \wedge q) \to \neg r)$ của @fig:plf-opening là một công thức, nhờ dãy cấu tạo
$$ p, \quad q, \quad (p \wedge q), \quad r, \quad \neg r, \quad ((p \wedge q) \to \neg r) . $$
Mỗi xâu là một biến, hoặc được làm từ các xâu đứng trước nó trong danh sách. Dãy này không duy nhất: $r, \neg r, p, q, (p \wedge q), ((p \wedge q) \to \neg r)$ cũng được, và mọi dãy có thêm các xâu thừa cũng vậy.
:::

Mỗi xâu trong một dãy cấu tạo là một công thức, vì phần của dãy cho tới xâu đó lại là một dãy cấu tạo. Điều này cho sự kiện đầu tiên về hình dạng của một công thức.

::: lemma lem:plf-forms (Bốn dạng)
Mỗi công thức $\varphi$ là một biến, hoặc $\bot$, hoặc $\neg \psi$ với một công thức $\psi$, hoặc $(\psi \circ \chi)$ với các công thức $\psi$ và $\chi$ và một phép nối hai ngôi $\circ$. Trong hai trường hợp sau, $\psi$ và $\chi$ ngắn hơn $\varphi$.
:::

::: proof
Lấy một dãy cấu tạo kết thúc bằng $\varphi$. Xâu cuối cùng có dạng 1, 2 hoặc 3 của @def:plf-formula. Trong trường hợp 2, nó là $\neg \sigma_i$, và $\sigma_i$ là một công thức vì $\sigma_1, \dots, \sigma_i$ là một dãy cấu tạo. Trường hợp 3 giống vậy với hai xâu. Xâu $\neg \psi$ có nhiều hơn $\psi$ một ký hiệu, và $(\psi \circ \chi)$ có nhiều hơn $\psi$ và $\chi$ gộp lại ba ký hiệu.
:::

::: lean lem:plf-forms
:::

Chiều ngược lại cũng đúng: một biến và $\bot$ là công thức, và nếu $\psi$ và $\chi$ là công thức thì $\neg \psi$ và $(\psi \circ \chi)$ cũng vậy. Nối một dãy cấu tạo cho $\psi$ với một dãy cấu tạo cho $\chi$, và thêm xâu mới vào cuối. Vậy các công thức là những xâu mà ba quy tắc sinh ra. Nói cách khác, tập các công thức là tập xâu nhỏ nhất chứa các công thức nguyên tử và đóng đối với các quy tắc (@exr:plf-smallest-set).

Bổ đề cũng cho thấy một xâu không phải là công thức. Xâu $(p)$ bắt đầu bằng một dấu ngoặc, nên nó sẽ phải là $(\psi \circ \chi)$, nhưng nó không có phép nối hai ngôi nào. Xâu $p \wedge q$ có nhiều hơn một ký hiệu và bắt đầu bằng một biến, nên nó không có dạng nào trong bốn dạng.

::: example ex:plf-not-formulas (Các xâu không phải là công thức)
Không xâu nào trong các xâu sau là công thức: $\neg$, $p q$, $(p \wedge q$, $(p \wedge q \vee r)$, $(\neg p)$, $)p($. Với $(p \wedge q \vee r)$: nếu nó là $(\psi \circ \chi)$ thì phép nối $\circ$ sẽ là $\wedge$ hoặc $\vee$. Với $\circ = \wedge$ ta được $\chi = q \vee r$, và với $\circ = \vee$ ta được $\psi = p \wedge q$. Theo lập luận ở trên, không xâu nào trong hai xâu này là công thức.
:::

Các dấu ngoặc làm các xâu trở nên dài. Khi viết về các công thức, ta bỏ cặp ngoặc ngoài cùng, và ta viết $p \wedge q$ thay cho $(p \wedge q)$ và $(p \wedge q) \to \neg r$ thay cho $((p \wedge q) \to \neg r)$. Ta không bỏ dấu ngoặc nào khác. Đây là một quy ước về cách ta viết, còn bản thân các công thức vẫn giữ tất cả dấu ngoặc của chúng. Khi số ký hiệu có ý nghĩa, ta viết công thức đầy đủ.

## Ngôn ngữ đối tượng và siêu ngôn ngữ

Cuốn sách này dùng hai ngôn ngữ cùng lúc, và sẽ có ích nếu ta giữ chúng tách biệt. Các công thức là các xâu của *ngôn ngữ đối tượng*, tức ngôn ngữ mà ta nghiên cứu. Các phát biểu mà ta chứng minh về các công thức thuộc *siêu ngôn ngữ*, là tiếng Việt cùng với toán học của F1. “$(p \to q)$ là một công thức” là một phát biểu của siêu ngôn ngữ về một xâu của ngôn ngữ đối tượng. @fig:plf-object-meta cho thấy hai tầng này.

::: figure fig:plf-object-meta {fig=f2-plf-object-meta width=0.95}
Hai tầng. Bên dưới: các công thức, là các xâu của ngôn ngữ đối tượng. Bên trên: các phát biểu về công thức, trong siêu ngôn ngữ. Mũi tên kép $\Rightarrow$ của F1 chỉ đứng ở tầng trên, giữa các phát biểu; bên trong một công thức, mũi tên là $\to$.
:::

Đây là lý do có hai mũi tên. Bên trong một công thức, ta viết $\to$, một ký hiệu của ngôn ngữ đối tượng. Giữa các phát biểu của siêu ngôn ngữ, ta viết $\Rightarrow$ và $\Leftrightarrow$, như trong F1, và ta lập luận với chúng theo các quy tắc của F1. Vậy “$\varphi$ là một hằng đúng $\Rightarrow$ $\neg \varphi$ không thỏa được” là một phát biểu về các công thức, còn $(p \to \neg \neg p)$ là một công thức.

Các chữ cái Hy Lạp $\varphi$, $\psi$ và $\chi$ là các tên trong siêu ngôn ngữ cho các công thức, và $\Gamma$ và $\Delta$ là các tên cho các tập công thức. Chúng không phải là ký hiệu của ngôn ngữ đối tượng. Khi ta viết $(\varphi \wedge \psi)$, ta muốn nói xâu gồm một dấu ngoặc trái, xâu $\varphi$, ký hiệu $\wedge$, xâu $\psi$ và một dấu ngoặc phải. Một chữ cái như $p$ trong một công thức được trình bày riêng là một biến của ngôn ngữ đối tượng.

Sự phân chia này không phải là chuyện sở thích. Trong Chương 11, một công thức của số học nói một điều gì đó về các công thức, thông qua một cách mã hóa các xâu bằng các số. Nếu không có một ranh giới rõ ràng giữa điều mà một công thức nói và điều mà ta nói về nó, thì lập luận của Gödel thậm chí không phát biểu được.

Trong Lean, và trong F4, các công thức tạo thành một kiểu quy nạp, nên ngay từ đầu một công thức đã là một cây. Ta làm việc với các xâu vì cả một chương trình kiểm tra chứng minh lẫn một người đọc đều đọc văn bản, và bước đi từ văn bản tới cây là nơi có công việc thực sự.

::: check chk:plf-formulas
1. Hãy viết một dãy cấu tạo cho $(\neg (p \vee q) \leftrightarrow (\neg p \wedge \neg q))$.
2. Những xâu nào sau đây là công thức: $\neg \neg p$, $(\neg p)$, $(p \to (q \to p))$, $((p \vee q)$?
3. “$(p \to q)$ là một công thức” là một công thức, hay một phát biểu của siêu ngôn ngữ?
:::
