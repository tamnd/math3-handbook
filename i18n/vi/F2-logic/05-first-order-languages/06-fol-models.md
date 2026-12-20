---
title: "Mô hình, tính hằng đúng và hệ quả"
source: content/F2-logic/05-first-order-languages/06-fol-models.md
source_hash: "f2425fa7"
translator: agent
reviewed_by: ""
---

Sự thỏa mãn cho biết khi nào một cấu trúc làm một công thức đúng. Mục này biến nó thành các khái niệm mà Chương 1 đã có cho logic mệnh đề: mô hình thay cho các phép gán thỏa mãn, công thức hằng đúng logic thay cho hằng đúng, và hệ quả. Nó cũng chỉ ra cách các tập câu mô tả các lớp cấu trúc, như các thứ tự hay các quan hệ tương đương.

## Mô hình và hệ quả

::: definition def:fol-model (Mô hình)
Cho $\Gamma$ là một tập câu của một ngôn ngữ $\mathcal{L}$. Một $\mathcal{L}$-cấu trúc $\mathfrak{A}$ là một **mô hình** của $\Gamma$, viết là $\mathfrak{A} \models \Gamma$, khi $\mathfrak{A} \models \sigma$ với mỗi $\sigma \in \Gamma$. Tập $\Gamma$ là *thỏa được* khi nó có một mô hình.
:::

::: lean def:fol-model
:::

Các tiên đề được viết thành câu, và các mô hình của chúng là các cấu trúc tuân theo chúng. Với một công thức $\varphi$ có biến tự do, ta cũng viết $\mathfrak{A} \models \varphi$ khi mỗi phép gán thỏa mãn $\varphi$. Nếu $\operatorname{FV}(\varphi) = \{x_1, \dots, x_n\}$, điều này đúng khi $\mathfrak{A} \models \forall x_1 \cdots \forall x_n \, \varphi$, nên các biến tự do của một tiên đề được đọc như có lượng từ với mọi đứng trước, như trong phát biểu thông thường $x + y = y + x$ của một luật đại số.

::: definition def:fol-consequence (Hệ quả và tính hằng đúng logic)
Cho $\Gamma$ là một tập công thức và $\varphi$ là một công thức của $\mathcal{L}$. Khi đó $\varphi$ là một *hệ quả* của $\Gamma$, viết là $\Gamma \models \varphi$, khi với mỗi $\mathcal{L}$-cấu trúc $\mathfrak{A}$ và mỗi phép gán $s$ cho $\mathfrak{A}$: nếu $\mathfrak{A} \models \gamma[s]$ với mỗi $\gamma \in \Gamma$, thì $\mathfrak{A} \models \varphi[s]$. Một công thức $\varphi$ là **hằng đúng logic**, viết là $\models \varphi$, khi $\varnothing \models \varphi$, tức là khi mỗi cấu trúc thỏa mãn $\varphi$ dưới mỗi phép gán. Hai công thức $\varphi$ và $\psi$ là *tương đương logic* khi $\varphi \models \psi$ và $\psi \models \varphi$.
:::

::: lean def:fol-consequence
:::

Với các câu, $\Gamma \models \sigma$ nói rằng: mỗi mô hình của $\Gamma$ là một mô hình của $\sigma$. Ký hiệu $\models$ giờ có ba cách dùng: $\mathfrak{A} \models \varphi[s]$ với một cấu trúc ở bên trái, $\Gamma \models \varphi$ với một tập công thức ở bên trái, và $\models \varphi$ với không gì ở bên trái. Thứ đứng bên trái phân biệt chúng. Các công thức hằng đúng logic đóng vai các hằng đúng, và tương đương logic mở rộng [[logical-equivalence|tương đương logic]] của F1 cho các công thức có lượng từ.

Các chứng minh của @prop:plf-consequence-unsat và @prop:plf-semantic-deduction dùng được nguyên văn, với các cấu trúc và các phép gán thay cho các phép gán chân trị. Vậy $\Gamma \models \varphi$ đúng khi không có cấu trúc và phép gán nào thỏa mãn $\Gamma \cup \{\neg \varphi\}$, và $\Gamma \cup \{\varphi\} \models \psi$ đúng khi $\Gamma \models \varphi \to \psi$. Để chỉ ra $\Gamma \not\models \varphi$, ta cho một *phản mô hình*: một cấu trúc và một phép gán thỏa mãn $\Gamma$ mà không thỏa mãn $\varphi$.

## Tiên đề và mô hình của chúng

Đây là một số tập tiên đề. Ta viết chúng với các biến tự do, được đọc như có lượng từ với mọi đứng trước.

1. Các tiên đề của một thứ tự chặt, trong ngôn ngữ $\{<\}$: tính phi phản xạ $\neg (x < x)$ và tính bắc cầu $(x < y \wedge y < z) \to x < z$. Một *thứ tự toàn phần chặt* còn có tính tam phân, $(x < y \vee x = y) \vee y < x$, và một *thứ tự trù mật* còn có $x < y \to \exists z \, (x < z \wedge z < y)$.
2. Các tiên đề của một quan hệ tương đương, trong ngôn ngữ $\{E\}$: $E(x, x)$, $E(x, y) \to E(y, x)$ và $(E(x, y) \wedge E(y, z)) \to E(x, z)$.
3. Các tiên đề của một nhóm, trong ngôn ngữ $\{e, \cdot\}$: $(x \cdot y) \cdot z = x \cdot (y \cdot z)$, $x \cdot e = x \wedge e \cdot x = x$, và $\exists y \, (x \cdot y = e \wedge y \cdot x = e)$.

Các mô hình của tập thứ nhất đúng là các thứ tự chặt. Các mô hình của tập thứ hai đúng là các tập có một quan hệ tương đương, theo nghĩa của @def:equivalence-relation. Các mô hình của tập thứ ba đúng là các nhóm. Một định lý về các thứ tự chặt chỉ dùng các tiên đề là một hệ quả của các tiên đề. Chẳng hạn, các tiên đề của một thứ tự chặt có hệ quả $x < y \to \neg (y < x)$: nếu $a < b$ và $b < a$ trong một mô hình, thì $a < a$ theo tính bắc cầu, điều mà tính phi phản xạ cấm.

Các tiên đề của một thứ tự chặt không có tính tam phân làm hệ quả. Một phản mô hình là miền $\{0, 1\}$ với quan hệ rỗng: nó phi phản xạ và bắc cầu, và $0$ và $1$ không so sánh được. Đây là cách tổng quát để chỉ ra rằng một tiên đề không suy ra từ các tiên đề khác: cho một mô hình của các tiên đề khác mà trong đó nó sai.

## Công thức hằng đúng logic

::: proposition prop:fol-valid-examples (Một số công thức hằng đúng logic)
Với mọi công thức $\varphi$ và $\psi$, mỗi biến $x$ và $y$, và mỗi hạng thức $t$, các công thức sau là hằng đúng logic:

1. mỗi công thức nhận được từ một hằng đúng $\theta(p_1, \dots, p_n)$ bằng cách thay mỗi $p_i$ bởi một công thức $\varphi_i$;
2. $\forall x \, \varphi \to \exists x \, \varphi$;
3. $\neg \forall x \, \varphi \leftrightarrow \exists x \, \neg \varphi$ và $\neg \exists x \, \varphi \leftrightarrow \forall x \, \neg \varphi$;
4. $\exists x \, \forall y \, \varphi \to \forall y \, \exists x \, \varphi$;
5. $\forall x \, (\varphi \to \psi) \to (\forall x \, \varphi \to \forall x \, \psi)$;
6. $\varphi \to \forall x \, \varphi$, khi $x \notin \operatorname{FV}(\varphi)$;
7. $t = t$.
:::

::: proof
Cố định một cấu trúc $\mathfrak{A}$ và một phép gán $s$.

1. Định nghĩa một phép gán chân trị $v$ bởi $v(p_i) = 1$ khi $\mathfrak{A} \models \varphi_i[s]$, và $v(p_i) = 0$ trong trường hợp ngược lại. Quy nạp theo $\theta$, như trong @lem:plf-substitution-values, chỉ ra rằng $\mathfrak{A}$ thỏa mãn công thức sau khi thay dưới $s$ đúng khi $\overline{v}(\theta) = 1$. Vì $\theta$ là một hằng đúng, $\overline{v}(\theta) = 1$.
2. Nếu $\mathfrak{A} \models \varphi[s(x \mid a)]$ với mỗi $a \in A$, thì điều đó đúng với một $a$ nào đó, vì $A$ không rỗng.
3. Các mệnh đề 4, 6 và 7 của @def:fol-satisfaction biến công thức thứ nhất thành “không phải với mỗi $a$, $\varphi$ đúng dưới $s(x \mid a)$”, và công thức thứ hai thành “với một $a$ nào đó, $\varphi$ sai dưới $s(x \mid a)$”. Hai điều này như nhau theo luật phủ định của F1 (@prop:negate-forall). Công thức thứ hai giống vậy với @prop:negate-exists.
4. Đây là @prop:exists-forall-implies-forall-exists của F1, áp dụng cho vị từ “$\mathfrak{A} \models \varphi[s(x \mid a)(y \mid b)]$” của $a$ và $b$.
5. Giả sử $\mathfrak{A}$ thỏa mãn $\forall x \, (\varphi \to \psi)$ và $\forall x \, \varphi$ dưới $s$. Với mỗi $a$, cả $\varphi \to \psi$ và $\varphi$ đều đúng dưới $s(x \mid a)$, nên $\psi$ đúng dưới $s(x \mid a)$.
6. Nếu $\mathfrak{A} \models \varphi[s]$, thì $\mathfrak{A} \models \varphi[s(x \mid a)]$ với mỗi $a$ theo @thm:fol-coincidence, vì $s$ và $s(x \mid a)$ trùng nhau trên $\operatorname{FV}(\varphi)$.
7. $t^{\mathfrak{A}}[s] = t^{\mathfrak{A}}[s]$.
:::

Các công thức của phần 1 là *hằng đúng mệnh đề*: tính hằng đúng logic của chúng đến từ logic mệnh đề và không cần sự kiện nào về lượng từ. Chẳng hạn, $\forall x \, R(x) \vee \neg \forall x \, R(x)$ là hằng đúng mệnh đề, một thể hiện của $p \vee \neg p$ với $\forall x \, R(x)$ thay cho $p$. Công thức $\forall x \, R(x) \to R(c)$ là hằng đúng logic, theo @cor:fol-instance, nhưng không phải hằng đúng mệnh đề: thể hiện $p \to q$ của dạng mệnh đề của nó không phải là hằng đúng.

Chiều ngược của phần 4 không hằng đúng logic. Trong ngôn ngữ rỗng, $\forall y \, \exists x \, (x = y)$ đúng trong mỗi cấu trúc, với nhân chứng $x = y$, còn $\exists x \, \forall y \, (x = y)$ chỉ đúng trong các cấu trúc có một phần tử. Vậy một cấu trúc có hai phần tử là một phản mô hình cho $\forall y \, \exists x \, (x = y) \to \exists x \, \forall y \, (x = y)$. Phần 6 cần điều kiện kèm theo của nó: $x = c \to \forall x \, (x = c)$ sai trong một cấu trúc có hai phần tử, dưới một phép gán với $s(x) = c^{\mathfrak{A}}$.

## Đếm phần tử

Ngôn ngữ rỗng vẫn có thể nói về số phần tử. Với $n \geq 1$ đặt
$$
\lambda_n = \exists x_1 \, \exists x_2 \cdots \exists x_n \bigwedge_{1 \leq i < j \leq n} \neg (x_i = x_j) ,
$$
trong đó hội lớn là hội của $\binom{n}{2}$ công thức $\neg (x_i = x_j)$, được nhóm về bên trái, và $\lambda_1 = \exists x_1 \, \neg \bot$.

::: proposition prop:fol-at-least-n (Đếm bằng câu)
Với mỗi cấu trúc $\mathfrak{A}$ và mỗi $n \geq 1$:

1. $\mathfrak{A} \models \lambda_n$ khi và chỉ khi $A$ có ít nhất $n$ phần tử;
2. $\mathfrak{A} \models \lambda_n \wedge \neg \lambda_{n + 1}$ khi và chỉ khi $A$ có đúng $n$ phần tử;
3. $\mathfrak{A}$ là một mô hình của $\{\lambda_n : n \geq 1\}$ khi và chỉ khi $A$ vô hạn.
:::

::: proof
Theo mệnh đề 7 của @def:fol-satisfaction, áp dụng $n$ lần, $\mathfrak{A} \models \lambda_n$ khi có $a_1, \dots, a_n \in A$ thỏa mãn mỗi $\neg (x_i = x_j)$, tức là $a_i \neq a_j$ với $i < j$. Các phần tử như vậy tồn tại đúng khi $A$ có ít nhất $n$ phần tử. Các phần 2 và 3 suy ra từ phần 1.
:::

::: lean prop:fol-at-least-n
:::

Vậy “miền có đúng $n$ phần tử” và “miền là vô hạn” nói được trong logic bậc nhất, điều thứ nhất bằng một câu và điều thứ hai bằng một tập vô hạn các câu. Chương 8 chỉ ra rằng “miền là hữu hạn” không nói được bằng tập câu nào.

Các câu có một ký hiệu quan hệ cắt ra các lớp mịn hơn. Trên miền $\{0, 1, \dots, n - 1\}$, các mô hình của các tiên đề của một thứ tự toàn phần chặt là $n!$ thứ tự toàn phần chặt, mỗi thứ tự ứng với một danh sách các phần tử từ nhỏ nhất tới lớn nhất. Hàm `CountModels` của examples/F2/fol chạy @alg:fol-eval trên mỗi quan hệ trên $n$ phần tử, và đếm được $1$, $2$, $6$, $24$ và $120$ mô hình với $n = 1, \dots, 5$. Với $n = 5$ nó bỏ qua các quan hệ có một cặp $(a, a)$, vì chúng vi phạm tính phi phản xạ. @exr:fol-count-models đếm các mô hình của các tiên đề khác theo cùng cách.

::: check chk:fol-models
1. Hãy cho một phản mô hình cho $\forall x \, \exists y \, R(x, y) \to \exists y \, \forall x \, R(x, y)$.
2. $\exists x \, (R(x) \to \forall y \, R(y))$ có hằng đúng logic không? (Hãy thử các trường hợp: có một phần tử không thỏa $R$, hoặc không có phần tử nào như vậy.)
3. Hãy viết một câu của ngôn ngữ rỗng đúng chính xác trong các cấu trúc có nhiều nhất hai phần tử.
:::
