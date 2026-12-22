---
title: Ngôn ngữ của lý thuyết tập hợp
source: content/F3-set-theory/01-paradoxes-axioms/02-zfc-language.md
source_hash: "4c70a851"
translator: agent
reviewed_by: ""
---

Quy tắc tách trong Mục 1.1 cắt $\{x \in A : P(x)\}$ ra từ một tập $A$. Nó được dùng những tính chất $P$ nào? Tính chất “$x$ là một tập mà một người nào đó trong phòng này mô tả được bằng mười từ” không phải là một tính chất tốt, vì nghĩa của nó không cố định. Zermelo đòi hỏi các tính chất “xác định” và không nói chính xác chúng là gì. Câu trả lời mà lý thuyết tập hợp ngày nay dùng thì chính xác: một tính chất là một công thức của một ngôn ngữ nhỏ. Mục này đưa ra ngôn ngữ đó.

## Công thức

Ngôn ngữ có các biến $x$, $y$, $z$, $a$, $b$, $A$, $B$, và vân vân, đại diện cho các tập. Nó có hai dấu đặt giữa các biến, $\in$ và $=$, và các dấu logic của F1.

::: definition def:zfc-formula (Công thức của lý thuyết tập hợp)
Các *công thức của lý thuyết tập hợp* được dựng theo các quy tắc sau.

1. Với các biến $x$ và $y$, các chuỗi $x \in y$ và $x = y$ là công thức. Chúng là các công thức nguyên tử.
2. Nếu $\varphi$ và $\psi$ là công thức, thì $\neg \varphi$, $(\varphi \wedge \psi)$, $(\varphi \vee \psi)$, $(\varphi \to \psi)$ và $(\varphi \leftrightarrow \psi)$ cũng vậy.
3. Nếu $\varphi$ là một công thức và $x$ là một biến, thì $\forall x \, \varphi$ và $\exists x \, \varphi$ là công thức.
:::

::: lean def:zfc-formula
:::

Một biến là *tự do* trong một công thức khi nó có một lần xuất hiện mà không lượng từ nào ràng buộc, như trong F1, Mục 2.2. Ta viết $\varphi(x)$ cho một công thức trong đó $x$ có thể tự do, và $\varphi(x, p_1, \dots, p_k)$ khi ta muốn gọi tên các biến tự do khác, tức là các *tham số*. F2 nghiên cứu các công thức như vậy như những đối tượng. Ở đây ta dùng chúng như một dạng chính xác của “tính chất”, và ta đọc chúng bằng logic của F1.

Mọi dấu khác của cuốn sách này đều là ký hiệu viết tắt. Mỗi dấu đại diện cho một công thức trong $\in$ và $=$.

::: example ex:zfc-abbreviations (Ký hiệu viết tắt)
1. $x \subseteq y$ đại diện cho $\forall z \, (z \in x \to z \in y)$.
2. $x = \emptyset$ đại diện cho $\forall z \, \neg (z \in x)$, tức là $x$ không có phần tử nào.
3. $z = \{x, y\}$ đại diện cho $\forall w \, (w \in z \leftrightarrow (w = x \vee w = y))$.
4. $z = \bigcup x$ đại diện cho $\forall w \, (w \in z \leftrightarrow \exists y \, (y \in x \wedge w \in y))$.
5. $z = \mathcal{P}(x)$ đại diện cho $\forall w \, (w \in z \leftrightarrow w \subseteq x)$, trong đó $w \subseteq x$ được khai triển theo mục 1.
6. $\forall y \in x \; \varphi$ đại diện cho $\forall y \, (y \in x \to \varphi)$, và $\exists y \in x \; \varphi$ cho $\exists y \, (y \in x \wedge \varphi)$.
:::

Công thức của mục 3 không nói rằng $\{x, y\}$ tồn tại. Nó nói một tập $z$ là $\{x, y\}$ nghĩa là gì. Sau đó tiên đề cặp nói rằng một $z$ như vậy tồn tại. Cũng vậy, mỗi dấu như $\bigcup$ hay $\mathcal{P}$ có nghĩa qua hai bước. Một công thức nói khi nào $z$ là tập đó, và một tiên đề hay một định lý nói rằng có đúng một $z$ như vậy.

Ngôn ngữ thì nhỏ, nhưng nó đủ cho toàn bộ toán học của F1. Phần còn lại của chương này và Chương 2 chỉ ra cách nói “$f$ là một hàm từ $A$ vào $B$” và “$n$ là một số tự nhiên” trong ngôn ngữ đó. Mỗi từ mới là một ký hiệu viết tắt của một công thức, và công thức thì dài, nhưng bạn không bao giờ cần viết nó ra.

## Lớp

Một công thức $\varphi(x)$ với một biến tự do chọn ra các tập $x$ mà nó đúng. Đôi khi các tập này tạo thành một tập, và đôi khi thì không.

::: definition def:zfc-class (Lớp)
Một **lớp** là một tập hợp có dạng $\{x : \varphi(x, p_1, \dots, p_k)\}$, trong đó $\varphi$ là một công thức và $p_1, \dots, p_k$ là các tập cố định. Phát biểu $a \in \{x : \varphi(x)\}$ là ký hiệu viết tắt của $\varphi(a)$. Một lớp $C$ *là một tập* khi có một tập $c$ với $\forall x \, (x \in c \leftrightarrow x \in C)$. Một lớp không phải là tập là một **lớp thực sự**.
:::

::: lean def:zfc-class
:::

Lớp là một cách nói. Khi ta nói “$a$ thuộc lớp $C$”, ta muốn nói rằng $a$ thỏa công thức của $C$. Lớp không phải là đối tượng của lý thuyết, và không biến nào chạy trên chúng. Mỗi tập $c$ là một lớp, cho bởi công thức $x \in c$.

::: example ex:zfc-classes (Lớp)
1. Lớp $\mathbf{V} = \{x : x = x\}$ của mọi tập.
2. Lớp Russell $\{x : x \notin x\}$.
3. Lớp $\{x : x = \{y, z\}$ với một $y$ và một $z\}$ của mọi tập có nhiều nhất hai phần tử.
4. Với một tập $A$, lớp $\{x : x \in A \wedge x \notin x\}$. Nó là một tập, theo tiên đề tách của Mục 1.3.
:::

Hai lớp đầu tiên là lớp thực sự. Với lớp Russell, đây là nghịch lý Russell. Với $\mathbf{V}$, đây là @thm:zfc-no-universal-set ở dưới. Lớp thứ ba cũng là lớp thực sự (@exr:zfc-singletons-proper). Vậy một lớp là một tập chỉ khi các tiên đề cho một tập có cùng các phần tử.

Ta viết lớp bằng chữ đậm, như $\mathbf{V}$. Các phép toán của F1 mở rộng cho lớp. Với các lớp $C$ và $D$, $C \subseteq D$ nghĩa là mỗi tập trong $C$ thuộc $D$, và $C \cap D$ là lớp cho bởi công thức “$\varphi_C(x) \wedge \varphi_D(x)$”. Một hàm trên một lớp, như $x \mapsto \{x\}$ trên $\mathbf{V}$, là một *hàm lớp*. Nó được cho bởi một công thức $\psi(x, y)$ sao cho với mỗi $x$ trong lớp có đúng một $y$ với $\psi(x, y)$. Tiên đề thay thế trong Mục 1.5 dùng các hàm lớp.

::: pitfall
Đừng lượng từ hóa trên các lớp. “Với mỗi lớp $C$” không phải là một phát biểu của ngôn ngữ, vì một biến chỉ đại diện cho một tập. Khi một định lý nói về mọi lớp, nó là một danh sách các định lý, mỗi định lý cho một công thức, gọi là một *sơ đồ*. Các tiên đề tách và thay thế là các sơ đồ theo nghĩa này.
:::

## Các tiên đề

Lý thuyết ZFC là một danh sách các phát biểu trong ngôn ngữ này. Mỗi phát biểu được gọi là một tiên đề, và các định lý của lý thuyết tập hợp là các phát biểu suy ra từ các tiên đề bằng logic của F1. Bốn mục tiếp theo đưa ra các tiên đề theo thứ tự sau:

1. ngoại diên và tách (Mục 1.3);
2. cặp, hợp và tập lũy thừa (Mục 1.4);
3. vô hạn và thay thế (Mục 1.5);
4. chính quy và chọn (Mục 1.6).

Các đối tượng của lý thuyết là các tập và không gì khác. Không có số, điểm hay hàm nào không phải là tập. Chương 2 dựng tất cả chúng dưới dạng tập. Điều này làm cho lý thuyết nhỏ gọn, và nó làm cho mỗi đối tượng của F1 là một tập mà các phần tử là các tập, mà các phần tử của chúng là các tập, và cứ thế xuống tới $\emptyset$.

::: check chk:zfc-language
1. Hãy viết $x \cap y = \emptyset$ dưới dạng một công thức trong $\in$ và $=$.
2. Hãy viết “$x$ có đúng một phần tử” dưới dạng một công thức.
3. $\{x : x \in x\}$ có phải là một lớp không? Nó có phải là một tập không? Hãy nêu lý do cho mỗi câu trả lời, với tiên đề chính quy của Mục 1.6 cho câu thứ hai.
:::
