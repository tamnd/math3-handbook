---
title: Phép thế và phép thay
source: content/F2-logic/01-propositional-formulas/06-plf-substitution.md
source_hash: "9ca7ff03"
translator: agent
reviewed_by: ""
---

F1 đã chứng minh luật De Morgan $\neg (p \wedge q) \equiv \neg p \vee \neg q$ cho các chữ cái $p$ và $q$ (@prop:de-morgan-logic), rồi dùng nó cho các phát biểu bất kỳ đặt vào chỗ $p$ và $q$. F1 cũng viết lại một phần của một công thức bằng một phần tương đương, và coi kết quả là tương đương với công thức ban đầu. Mục này chứng minh rằng cả hai bước đều đúng. Bước thứ nhất là phép thế, bước thứ hai là phép thay.

## Phép thế

::: definition def:plf-substitution (Phép thế)
Cho $\psi$ là một công thức và $p$ là một biến. Với mỗi công thức $\varphi$, công thức $\varphi[\psi/p]$ được định nghĩa bằng đệ quy theo $\varphi$:
$$ p[\psi/p] = \psi, \qquad q[\psi/p] = q \text{ với mỗi biến } q \neq p, \qquad \bot[\psi/p] = \bot, $$
$$ (\neg \theta)[\psi/p] = \neg \theta[\psi/p], \qquad (\theta \circ \chi)[\psi/p] = (\theta[\psi/p] \circ \chi[\psi/p]) . $$
:::

::: lean def:plf-substitution
:::

Nói bằng lời, $\varphi[\psi/p]$ là $\varphi$ với mỗi lần xuất hiện của $p$ được thay bằng xâu $\psi$. Chẳng hạn, $(p \vee \neg p)[\psi/p]$ là $(\psi \vee \neg \psi)$. Tương tự, $\varphi[\psi_1/p_1, \dots, \psi_n/p_n]$ thay đồng thời mỗi $p_i$ bằng $\psi_i$, với các biến phân biệt $p_1, \dots, p_n$. Điều này không giống với $n$ phép thế lần lượt nối tiếp nhau: $(p \wedge q)[q/p, p/q]$ là $(q \wedge p)$, trong khi $(p \wedge q)[q/p][p/q]$ là $(p \wedge p)$.

Giá trị của $\varphi[\psi/p]$ dưới $v$ là giá trị của $\varphi$ dưới một phép gán cho $p$ giá trị của $\psi$.

::: lemma lem:plf-substitution-values (Giá trị của một phép thế)
Cho $v$ là một phép gán chân trị, và cho $w$ là phép gán với $w(p) = \overline{v}(\psi)$ và $w(q) = v(q)$ với mỗi biến $q \neq p$. Khi đó $\overline{v}(\varphi[\psi/p]) = \overline{w}(\varphi)$ với mỗi công thức $\varphi$.
:::

::: proof
Bằng quy nạp theo $\varphi$. Nếu $\varphi = p$, cả hai vế đều là $\overline{v}(\psi)$. Nếu $\varphi$ là một biến $q \neq p$, cả hai vế đều là $v(q)$. Nếu $\varphi = \bot$, cả hai đều bằng 0. Nếu $\varphi = \neg \theta$ thì $\overline{v}(\neg \theta[\psi/p]) = 1 - \overline{v}(\theta[\psi/p]) = 1 - \overline{w}(\theta) = \overline{w}(\neg \theta)$ theo giả thiết quy nạp cho $\theta$. Trường hợp hai ngôi giống vậy với hai phần.
:::

::: lean lem:plf-substitution-values
:::

::: proposition prop:plf-substitution (Phép thế giữ hệ quả)
Nếu $\Gamma \models \varphi$ thì $\Gamma[\psi/p] \models \varphi[\psi/p]$, trong đó $\Gamma[\psi/p]$ là tập các $\gamma[\psi/p]$ với $\gamma \in \Gamma$. Đặc biệt, nếu $\varphi$ là một hằng đúng thì $\varphi[\psi/p]$ cũng vậy.
:::

::: proof
Cho $v$ thỏa $\Gamma[\psi/p]$, và định nghĩa $w$ như trong @lem:plf-substitution-values. Với mỗi $\gamma \in \Gamma$, bổ đề cho $\overline{w}(\gamma) = \overline{v}(\gamma[\psi/p]) = 1$. Vậy $w$ thỏa $\Gamma$, và $\overline{w}(\varphi) = 1$. Lại theo bổ đề, $\overline{v}(\varphi[\psi/p]) = \overline{w}(\varphi) = 1$. Khẳng định thứ hai là trường hợp $\Gamma = \varnothing$.
:::

::: lean prop:plf-substitution
:::

Cùng chứng minh đó đúng cho một phép thế đồng thời $n$ công thức. Vậy mỗi luật của F1 về các chữ cái đúng cho mọi công thức. Từ $\models \neg (p \wedge q) \leftrightarrow (\neg p \vee \neg q)$ ta được $\models \neg (\varphi \wedge \psi) \leftrightarrow (\neg \varphi \vee \neg \psi)$ với mọi $\varphi$ và $\psi$, và do đó $\neg (\varphi \wedge \psi) \equiv \neg \varphi \vee \neg \psi$. Một luật viết bằng chữ cái là một lược đồ: một lần kiểm tra bảng chứng minh vô hạn hằng đúng.

Chiều ngược lại sai. Công thức $(p \to q)[p/q]$ là $(p \to p)$, một hằng đúng, trong khi $p \to q$ thì không.

## Phép thay

Phép thay thay đổi một phần của một công thức. Lấy một công thức $\varphi$ và một nút của cây của nó, nút mà cây con cho công thức con $\psi$. Đặt một biến mới $p$, một biến không xuất hiện trong $\varphi$, vào chỗ cây con đó; gọi kết quả là $\chi$. Khi đó $\varphi = \chi[\psi/p]$, vì $p$ xuất hiện một lần trong $\chi$, đúng tại nút đó. Thay lần xuất hiện này của $\psi$ bằng $\psi'$ nghĩa là lập $\chi[\psi'/p]$.

::: proposition prop:plf-replacement (Phép thay)
Cho $\chi$ là một công thức và $p$ là một biến. Nếu $\psi \equiv \psi'$ thì $\chi[\psi/p] \equiv \chi[\psi'/p]$.
:::

::: proof
Cho $v$ là một phép gán. Vì $\psi \equiv \psi'$, ta có $\overline{v}(\psi) = \overline{v}(\psi')$, nên hai phép gán được dựng từ $\psi$ và từ $\psi'$ trong @lem:plf-substitution-values là cùng một phép gán $w$. Theo bổ đề, $\overline{v}(\chi[\psi/p]) = \overline{w}(\chi) = \overline{v}(\chi[\psi'/p])$. Điều này đúng với mỗi $v$.
:::

::: lean prop:plf-replacement
:::

::: example ex:plf-replacement (Thay bằng De Morgan)
Cho $\varphi = \neg (p \wedge q) \to r$. Công thức con $\neg (p \wedge q)$ của nó tương đương với $\neg p \vee \neg q$. Với $\chi = s \to r$ cho một biến mới $s$, ta có $\varphi = \chi[\neg (p \wedge q)/s]$, và @prop:plf-replacement cho $\varphi \equiv (\neg p \vee \neg q) \to r$. @fig:plf-replacement cho thấy hai cây: chúng chỉ khác nhau ở các cây con được tô bóng.
:::

::: figure fig:plf-replacement {fig=f2-plf-replacement width=0.95}
Phép thay trong một cây. Cây con được tô bóng $\psi = \neg (p \wedge q)$ của $\varphi$ được thay bằng cây con tương đương $\psi' = \neg p \vee \neg q$. Phần còn lại của cây không thay đổi, và công thức mới $\varphi'$ tương đương với $\varphi$.
:::

## Tính toán với các phép tương đương

Phép thế và phép thay cùng nhau biện minh cho phép tính đại số trên các công thức mà F1 đã dùng. Mỗi bước của chuỗi dưới đây thay một công thức con bằng một công thức tương đương. Phép tương đương được dùng là một luật của F1 (@prop:implication-as-or, @prop:stmt-laws, @prop:de-morgan-logic) với các công thức được thế vào chỗ các chữ cái:
$$ p \to (q \to r) \ \equiv \ \neg p \vee (\neg q \vee r) \ \equiv \ (\neg p \vee \neg q) \vee r \ \equiv \ \neg (p \wedge q) \vee r \ \equiv \ (p \wedge q) \to r . $$
Vì $\equiv$ là một quan hệ tương đương trên các công thức (F1, Chương 6), công thức đầu tiên và công thức cuối cùng tương đương. Bước đầu tiên dùng @prop:implication-as-or hai lần: một lần cho cả công thức, và một lần bên trong, cho phần $q \to r$. Chương 2 đưa phép tính đại số này đi xa hơn. Nó coi các lớp tương đương của các công thức là các phần tử của một đại số Boole.

::: check chk:plf-substitution
1. Hãy tính $((p \to q) \vee \neg p)[\neg q / p]$ và $((p \to q) \vee \neg p)[q/p, p/q]$.
2. Công thức $(p \to q) \vee (q \to p)$ là một hằng đúng. @prop:plf-substitution cho hằng đúng nào khi đặt $\psi = (r \wedge s)$ vào chỗ $q$?
3. Hãy chỉ ra bằng một chuỗi phép thay rằng $\neg (p \to q) \equiv p \wedge \neg q$.
:::
