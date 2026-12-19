---
title: Cây cấu tạo và tính đọc duy nhất
source: content/F2-logic/01-propositional-formulas/02-plf-unique-readability.md
source_hash: "dd2231c2"
translator: agent
reviewed_by: ""
---

Hãy viết $p \wedge q \vee r$ không có dấu ngoặc. Nó có thể có nghĩa là $((p \wedge q) \vee r)$ hoặc $(p \wedge (q \vee r))$, và hai công thức này nhận các giá trị khác nhau khi $p$ là 0 và $r$ là 1: công thức thứ nhất bằng 1 còn công thức thứ hai bằng 0. Một ngôn ngữ mà trong đó một xâu có hai nghĩa thì vô dụng đối với logic. Các dấu ngoặc của @def:plf-formula có mặt để ngăn điều này. Mục này chứng minh rằng chúng làm được điều đó: mỗi công thức có thể được đọc theo đúng một cách.

## Cây cấu tạo

Một cách đọc của một công thức là một cây. Gốc chứa phép nối được áp dụng sau cùng, và các cây con bên dưới nó là các cách đọc của các phần.

::: definition def:plf-formation-tree (Cây cấu tạo)
Một **cây cấu tạo** là một cây có gốc hữu hạn trong đó mỗi nút có một nhãn và các nút con của nó được xếp thứ tự từ trái sang phải, như sau. Một lá được gán nhãn bằng một biến hoặc bằng $\bot$. Một nút có nhãn $\neg$ có một nút con. Một nút có nhãn là một phép nối hai ngôi có hai nút con, một nút bên trái và một nút bên phải. *Xâu của một cây* được định nghĩa từ dưới lên. Một lá cho nhãn của nó. Một nút $\neg$ có nút con mang xâu $\psi$ cho $\neg \psi$, và một nút $\circ$ có các nút con mang các xâu $\psi$ và $\chi$ cho $(\psi \circ \chi)$.
:::

::: lean def:plf-formation-tree
:::

Xâu của một cây cấu tạo là một công thức. Mỗi công thức là xâu của một cây cấu tạo nào đó: đi theo một dãy cấu tạo, và dựng một cây cho mỗi xâu từ các cây của những xâu đứng trước. @fig:plf-opening cho thấy cây của $((p \wedge q) \to \neg r)$. Câu hỏi là một công thức có thể là xâu của hai cây khác nhau hay không. Không có dấu ngoặc, hai cách đọc của $p \wedge q \vee r$ là hai cây như thế. Có dấu ngoặc, điều này không thể xảy ra.

## Đếm dấu ngoặc

Với một xâu $\sigma$, gọi $c(\sigma)$ là số dấu ngoặc trái trong $\sigma$ trừ đi số dấu ngoặc phải. Hãy đọc một công thức từ trái sang phải và theo dõi số đếm này. @fig:plf-parenthesis-count cho thấy số đếm dọc theo một công thức.

::: figure fig:plf-parenthesis-count {fig=f2-plf-parenthesis-count width=0.95}
Số đếm $c$ của dấu ngoặc trái trừ dấu ngoặc phải dọc theo $((p \wedge q) \to \neg (r \vee p))$. Độ cao của đường phía trên mỗi ký hiệu là số đếm của đoạn đầu kết thúc tại ký hiệu đó. Số đếm luôn bằng 1 hoặc lớn hơn cho tới ký hiệu cuối cùng, nơi nó trở thành 0.
:::

::: lemma lem:plf-parenthesis-count (Số đếm dấu ngoặc)
Cho $\varphi$ là một công thức. Khi đó:

1. $c(\varphi) = 0$;
2. mỗi đoạn đầu thực sự khác rỗng $\tau$ của $\varphi$ có $c(\tau) > 0$, hoặc chỉ gồm ký hiệu $\neg$.
:::

::: proof
Ta chứng minh cả hai khẳng định cho mọi công thức bằng quy nạp mạnh theo độ dài của $\varphi$ (@thm:strong-induction). Vậy cho $\varphi$ là một công thức, và giả sử cả hai khẳng định đúng cho mọi công thức ngắn hơn. Để ý rằng trong cả hai trường hợp của khẳng định 2, $c(\tau) \geq 0$. Theo @lem:plf-forms, có ba trường hợp.

Nếu $\varphi$ là một biến hoặc $\bot$ thì $c(\varphi) = 0$, và $\varphi$ có độ dài 1, nên nó không có đoạn đầu thực sự khác rỗng nào.

Nếu $\varphi = \neg \psi$ thì $c(\varphi) = c(\psi) = 0$. Một đoạn đầu thực sự khác rỗng của $\varphi$ là $\neg$, hoặc $\neg \tau$ với $\tau$ là một đoạn đầu thực sự khác rỗng của $\psi$. Trong trường hợp thứ hai, theo giả thiết cho $\psi$, $\tau$ có $c(\tau) > 0$ hoặc chỉ gồm $\neg$; nên điều tương tự đúng cho $\neg \tau$.

Nếu $\varphi = (\psi \circ \chi)$ thì $c(\varphi) = 1 + c(\psi) + c(\chi) - 1 = 0$. Một đoạn đầu thực sự khác rỗng của $\varphi$ là một trong các xâu
$$ (, \quad (\tau, \quad (\psi, \quad (\psi \circ, \quad (\psi \circ \tau', \quad (\psi \circ \chi , $$
trong đó $\tau$ và $\tau'$ là các đoạn đầu thực sự khác rỗng của $\psi$ và $\chi$. Số đếm của chúng là $1$, $1 + c(\tau)$, $1$, $1$, $1 + c(\tau')$ và $1$, và mỗi số này ít nhất là 1, vì $c(\tau) \geq 0$ và $c(\tau') \geq 0$.
:::

::: corollary cor:plf-no-prefix (Không công thức nào mở đầu một công thức khác)
Không đoạn đầu thực sự nào của một công thức là một công thức.
:::

::: proof
Xâu rỗng không phải là công thức, vì một dãy cấu tạo không chứa xâu rỗng. Một xâu chỉ gồm $\neg$ không phải là công thức. Theo @lem:plf-forms, nó sẽ là $\neg \psi$ với $\psi$ là một công thức ngắn hơn cùng loại, và theo quy nạp trên độ dài, quá trình này dừng ở xâu rỗng. Bây giờ cho $\tau$ là một đoạn đầu thực sự khác rỗng của một công thức. Theo @lem:plf-parenthesis-count, $c(\tau) > 0$ hoặc $\tau$ chỉ gồm $\neg$. Trong trường hợp thứ nhất, $\tau$ không phải là công thức, vì mỗi công thức có số đếm 0. Trong trường hợp thứ hai, nó cũng không phải là công thức.
:::

::: lean cor:plf-no-prefix
:::

## Tính đọc duy nhất

::: theorem thm:plf-unique-readability (Tính đọc duy nhất)
Mỗi công thức $\varphi$ có đúng một trong bốn dạng của @lem:plf-forms. Hơn nữa:

1. nếu $\varphi = \neg \psi$ thì công thức $\psi$ là duy nhất;
2. nếu $\varphi = (\psi \circ \chi)$ thì các công thức $\psi$ và $\chi$ và phép nối hai ngôi $\circ$ là duy nhất.
:::

::: proof
Ký hiệu đầu tiên của $\varphi$ quyết định dạng. Một công thức có dạng $\neg \psi$ bắt đầu bằng $\neg$; một công thức có dạng $(\psi \circ \chi)$ bắt đầu bằng một dấu ngoặc trái; và một công thức nguyên tử là một biến hoặc $\bot$. Vậy không công thức nào có hai dạng.

Nếu $\varphi = \neg \psi$ thì $\psi$ là $\varphi$ bỏ đi ký hiệu đầu tiên, nên nó là duy nhất.

Cho $\varphi = (\psi \circ \chi) = (\psi' \circ' \chi')$ với các công thức $\psi, \chi, \psi', \chi'$ và các phép nối hai ngôi $\circ, \circ'$. Bỏ ký hiệu đầu tiên. Khi đó các công thức $\psi$ và $\psi'$ đều bắt đầu tại ký hiệu thứ hai của $\varphi$, nên một trong hai là một đoạn đầu của công thức kia. Theo @cor:plf-no-prefix, không công thức nào là một đoạn đầu thực sự của công thức kia, nên $\psi = \psi'$. Ký hiệu tiếp theo cho $\circ = \circ'$. Phần còn lại là $\chi)$ và $\chi')$, nên $\chi = \chi'$.
:::

::: lean thm:plf-unique-readability
:::

Dạng của một công thức không nguyên tử cho ta *phép nối chính* của nó: $\neg$ đối với $\neg \psi$, và $\circ$ đối với $(\psi \circ \chi)$. Định lý nói rằng phép nối chính và các phần được xác định tốt.

::: corollary cor:plf-unique-tree (Mỗi công thức một cây)
Mỗi công thức là xâu của đúng một cây cấu tạo.
:::

::: proof
Bằng quy nạp mạnh theo độ dài của $\varphi$. Nếu $\varphi$ là nguyên tử, cây là một lá có nhãn $\varphi$. Nếu $\varphi = \neg \psi$, gốc của mọi cây cho $\varphi$ có nhãn $\neg$, và cây con của nó là một cây cho $\psi$; theo @thm:plf-unique-readability, $\psi$ là duy nhất, và theo giả thiết quy nạp, nó có một cây. Trường hợp $(\psi \circ \chi)$ giống vậy với hai cây con.
:::

::: lean cor:plf-unique-tree
:::

Vậy ta có thể nói về *cái* cây cấu tạo của một công thức. Từ nay ta chuyển qua lại giữa một công thức và cây của nó mà không bình luận gì thêm. Đây là nghĩa mà theo đó tính chất **tính đọc duy nhất** đúng cho các công thức: mỗi công thức có một cây.

## Đọc một công thức bằng một chương trình

Chứng minh của @thm:plf-unique-readability cũng là một thuật toán. Nó đọc một công thức từ trái sang phải, và ký hiệu tiếp theo luôn quyết định việc cần làm.

::: algorithm alg:plf-parse (Đọc một công thức)
1. đọc một công thức bắt đầu tại ký hiệu tiếp theo, như sau
2. | nếu ký hiệu là một biến hoặc $\bot$: trả về một lá có nhãn đó
3. | nếu ký hiệu là $\neg$: đọc một công thức $\psi$, và trả về cây $\neg$ trên $\psi$
4. | nếu ký hiệu là $($: đọc một công thức $\psi$, một phép nối hai ngôi $\circ$, một công thức $\chi$ và ký hiệu $)$; trả về cây $\circ$ trên $\psi$ và $\chi$
5. | nếu không: dừng và báo rằng xâu không phải là công thức
6. sau lần đọc ngoài cùng, kiểm tra rằng không còn ký hiệu nào
:::

Khi xâu là một công thức, thuật toán trả về cây của nó. Mỗi lần đọc đệ quy trả về một công thức bắt đầu tại vị trí đã cho, và @cor:plf-no-prefix nói rằng không có công thức nào ngắn hơn hay dài hơn bắt đầu ở đó, nên không lựa chọn nào là sai. Mỗi ký hiệu được đọc một lần, nên thời gian chạy tuyến tính theo độ dài của xâu. Một phương pháp quyết định việc cần làm từ ký hiệu tiếp theo, với một lời gọi đệ quy cho mỗi phần của văn phạm, được gọi là phân tích cú pháp đệ quy đi xuống.

Chương trình examples/F2/formula làm theo @alg:plf-parse. Đây là thân của phương thức `formula` của nó, phương thức đọc một công thức; `p.next()` cho ký hiệu tiếp theo.

```go file=examples/F2/formula/formula.go region=parse
t, ok := p.next()
if !ok {
    return nil, fmt.Errorf("formula: the string ends inside a formula")
}
switch {
case isVar(t):
    return V(t), nil
case t == "⊥":
    return Falsum(), nil
case t == "¬":
    a, err := p.formula()
    if err != nil {
        return nil, err
    }
    return Neg(a), nil
case t == "(":
    a, err := p.formula()
    if err != nil {
        return nil, err
    }
    c, _ := p.next()
    k, ok := binary[c]
    if !ok {
        return nil, fmt.Errorf("formula: a binary connective is missing at symbol %d", p.pos)
    }
    b, err := p.formula()
    if err != nil {
        return nil, err
    }
    if r, _ := p.next(); r != ")" {
        return nil, fmt.Errorf("formula: ) is missing at symbol %d", p.pos)
    }
    return Binary(k, a, b), nil
}
return nil, fmt.Errorf("formula: no formula starts with %q", t)
```

Gói này cũng in một cây trở lại thành một xâu, và các phép thử của nó kiểm tra rằng việc đọc rồi in trả lại đúng đầu vào, với mỗi công thức của một tập thử lớn.

## Ký pháp Ba Lan

Các dấu ngoặc là một cách để có tính đọc duy nhất. Jan Łukasiewicz đã tìm ra một cách khác: viết phép nối trước các phần của nó, và bỏ các dấu ngoặc. *Dạng Ba Lan* của một công thức được định nghĩa từ cây của nó. Một công thức nguyên tử là dạng Ba Lan của chính nó. Dạng Ba Lan của $\neg \psi$ là $\neg$ theo sau bởi dạng Ba Lan của $\psi$, và dạng Ba Lan của $(\psi \circ \chi)$ là $\circ$ theo sau bởi dạng Ba Lan của $\psi$ và của $\chi$. Nó liệt kê các nhãn của cây theo thứ tự trước, với mỗi nút đứng trước các nút con của nó và cây con bên trái đứng trước cây con bên phải.

::: example ex:plf-polish (Dạng Ba Lan)
Dạng Ba Lan của $((p \to q) \to (\neg p \vee r))$ là $\to \to p q \vee \neg p r$. @fig:plf-polish cho thấy cây với mỗi nút được đánh số theo thứ tự trước; dạng Ba Lan liệt kê các nhãn theo thứ tự đó. Dạng Ba Lan của hai cách đọc của $p \wedge q \vee r$ là $\vee \wedge p q r$ và $\wedge p \vee q r$, hai xâu khác nhau.
:::

::: figure fig:plf-polish {fig=f2-plf-polish width=0.95}
Cây của $((p \to q) \to (\neg p \vee r))$ với các nút được đánh số theo thứ tự trước. Dạng Ba Lan $\to \to p q \vee \neg p r$ liệt kê các nhãn theo thứ tự này, và không cần dấu ngoặc.
:::

Ký pháp Ba Lan cũng có tính đọc duy nhất (@exr:plf-polish). Để đọc một xâu Ba Lan, hãy cho mỗi biến và $\bot$ trọng số $1$, cho $\neg$ trọng số $0$, và cho mỗi phép nối hai ngôi trọng số $-1$. Một xâu là dạng Ba Lan của một công thức đúng khi tổng trọng số của nó bằng 1 và mỗi đoạn đầu thực sự khác rỗng có trọng số nhiều nhất là 0. Gói Go đọc các xâu Ba Lan bằng cùng phép phân tích đệ quy đi xuống, mà không có dấu ngoặc nào cần kiểm tra ở bước 4.

::: check chk:plf-unique-readability
1. Hãy vẽ cây cấu tạo của $(\neg (p \vee q) \leftrightarrow (\neg p \wedge \neg q))$, và cho biết phép nối chính của nó.
2. Hãy tính $c(\tau)$ với mỗi đoạn đầu $\tau$ của $(\neg (p \to q) \vee p)$.
3. Hãy viết $((p \wedge q) \to \neg r)$ dưới dạng Ba Lan, và đọc $\leftrightarrow \neg p \vee q \neg r$ trở lại dạng thông thường.
:::
