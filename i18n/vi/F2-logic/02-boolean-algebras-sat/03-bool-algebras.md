---
title: Đại số Boole
source: content/F2-logic/02-boolean-algebras-sat/03-bool-algebras.md
source_hash: "bfa40e3c"
translator: agent
reviewed_by: ""
---

Các luật logic ở F1 và các luật tập hợp ở F1 là cùng một danh sách với các ký hiệu khác nhau: $\wedge$ thay cho $\cap$, $\vee$ thay cho $\cup$, $\neg$ thay cho phần bù. G. Boole coi logic là một đại số các lớp vào năm 1854 [@boole1854], và cấu trúc chung của hai danh sách ngày nay được gọi là đại số Boole. Mục này đưa ra các tiên đề, bốn ví dụ, và các luật suy ra từ chúng.

## Các tiên đề

::: definition def:bool-algebra (Đại số Boole)
Một **đại số Boole** là một tập $B$ với các phép toán $\vee$ (hợp), $\wedge$ (giao) và $a \mapsto a'$ (phần bù), và với hai phần tử $0 \neq 1$, sao cho với mọi $a, b, c \in B$:

1. $a \vee b = b \vee a$ và $a \wedge b = b \wedge a$;
2. $a \vee (b \wedge c) = (a \vee b) \wedge (a \vee c)$ và $a \wedge (b \vee c) = (a \wedge b) \vee (a \wedge c)$;
3. $a \vee 0 = a$ và $a \wedge 1 = a$;
4. $a \vee a' = 1$ và $a \wedge a' = 0$.
:::

::: lean def:bool-algebra
:::

Các tiên đề này gần với các định đề mà E. V. Huntington đưa ra vào năm 1904 [@huntington1904]. Tính kết hợp không nằm trong số đó, vì nó suy ra từ các tiên đề khác (@exr:bool-huntington). Mỗi tiên đề đi theo cặp, và nửa thứ hai của mỗi cặp là nửa thứ nhất với $\vee$ và $\wedge$ đổi chỗ cho nhau và $0$ và $1$ đổi chỗ cho nhau. Vậy cùng phép đổi chỗ đó biến mỗi luật suy ra từ các tiên đề thành một luật khác, với chứng minh đã đổi chỗ. Đây là nguyên lý đối ngẫu.

## Ví dụ

1. Tập lũy thừa $\mathcal{P}(X)$ của một tập khác rỗng $X$, với $\cup$, $\cap$, phần bù $A' = X \setminus A$, $0 = \varnothing$ và $1 = X$. Các tiên đề là các luật tập hợp của F1.
2. Tập $\mathbf{2} = \{0, 1\}$ với $a \vee b = \max(a, b)$, $a \wedge b = \min(a, b)$ và $a' = 1 - a$. Đây là $\mathcal{P}(X)$ với một tập $X$ có một phần tử, qua song ánh gửi $\varnothing$ thành 0 và $X$ thành 1.
3. Các tập con $A$ của $\mathbb{N}$ sao cho $A$ hoặc $\mathbb{N} \setminus A$ hữu hạn, với các phép toán của $\mathcal{P}(\mathbb{N})$. Hợp, giao và phần bù của các tập như vậy lại là các tập như vậy (@exr:bool-finite-cofinite).
4. Các công thức sai khác một phép tương đương, mà ta xây dựng ngay sau đây.

Cho $V$ là một tập biến và $F_V$ là tập các công thức có biến thuộc $V$. Tương đương logic là một quan hệ tương đương trên $F_V$; viết $[\varphi]$ cho lớp của $\varphi$ và $\mathcal{L}_V$ cho tập thương (@def:quotient-set).

::: proposition prop:bool-lindenbaum (Đại số Lindenbaum)
Các phép toán $[\varphi] \vee [\psi] = [\varphi \vee \psi]$, $[\varphi] \wedge [\psi] = [\varphi \wedge \psi]$ và $[\varphi]' = [\neg \varphi]$ được định nghĩa tốt trên $\mathcal{L}_V$. Với $0 = [\bot]$ và $1 = [\neg \bot]$ chúng làm $\mathcal{L}_V$ thành một đại số Boole.
:::

::: proof
Nếu $\varphi \equiv \varphi_1$ và $\psi \equiv \psi_1$ thì $\varphi \vee \psi \equiv \varphi_1 \vee \psi_1$, vì giá trị của một phép tuyển chỉ phụ thuộc vào giá trị của các vế; điều tương tự đúng với $\wedge$ và $\neg$. Vậy lớp của kết quả không phụ thuộc vào các phần tử được chọn. Mỗi tiên đề là một tương đương giữa các công thức, chẳng hạn $\varphi \wedge \neg \varphi \equiv \bot$, và mỗi tương đương suy ra từ các bảng chân trị. Cuối cùng $\bot \not\equiv \neg \bot$.
:::

::: lean prop:bool-lindenbaum
:::

Đây là **đại số Lindenbaum** của $V$. Với $V = \{p, q\}$ nó có 16 phần tử, mỗi phần tử ứng với một hàm Boole của hai đối số (@fig:bool-lindenbaum).

::: figure fig:bool-lindenbaum {fig=f2-bool-lindenbaum width=0.8}
16 phần tử của $\mathcal{L}_{\{p, q\}}$, mỗi lớp một công thức, xếp thành năm mức theo số hàng có giá trị 1 của bảng. Một đoạn thẳng nối $[\varphi]$ với $[\psi]$ ở phía trên khi $\varphi \models \psi$ và bảng của $\psi$ có đúng thêm một số 1. Đáy là $[\bot]$ và đỉnh là $[\neg \bot]$.
:::

## Thứ tự và các luật

::: proposition prop:bool-laws (Các luật của đại số Boole)
Trong mỗi đại số Boole, với mọi $a, b, c$:

1. $a \vee a = a$ và $a \wedge a = a$;
2. $a \vee 1 = 1$ và $a \wedge 0 = 0$;
3. $a \vee (a \wedge b) = a$ và $a \wedge (a \vee b) = a$;
4. nếu $a \vee b = 1$ và $a \wedge b = 0$ thì $b = a'$; do đó $a'' = a$, $0' = 1$ và $1' = 0$;
5. $(a \vee b) \vee c = a \vee (b \vee c)$ và $(a \wedge b) \wedge c = a \wedge (b \wedge c)$;
6. $(a \vee b)' = a' \wedge b'$ và $(a \wedge b)' = a' \vee b'$.
:::

::: proof
Theo nguyên lý đối ngẫu, ta chứng minh nửa thứ nhất của mỗi mục. (1) $a = a \vee 0 = a \vee (a \wedge a') = (a \vee a) \wedge (a \vee a') = (a \vee a) \wedge 1 = a \vee a$. (2) $a \vee 1 = (a \vee 1) \wedge (a \vee a') = a \vee (1 \wedge a') = a \vee a' = 1$. (3) $a \vee (a \wedge b) = (a \wedge 1) \vee (a \wedge b) = a \wedge (1 \vee b) = a \wedge 1 = a$, theo (2). (4) Ta có
$$ b = b \wedge (a \vee a') = (b \wedge a) \vee (b \wedge a') = (a \wedge a') \vee (b \wedge a') = (a \vee b) \wedge a' = 1 \wedge a' = a'. $$
Các phần tử $a'$ và $a$ thỏa mãn $a' \vee a = 1$ và $a' \wedge a = 0$, nên $a = a''$. Và $0 \vee 1 = 1$, $0 \wedge 1 = 0$ cho $1 = 0'$. (5) là @exr:bool-huntington. (6) Theo (4), chỉ cần chứng minh $(a \vee b) \vee (a' \wedge b') = 1$ và $(a \vee b) \wedge (a' \wedge b') = 0$. Theo (2), (5) và tính phân phối, đẳng thức thứ nhất là $(a \vee b \vee a') \wedge (a \vee b \vee b') = 1 \wedge 1$, và đẳng thức thứ hai là $(a \wedge a' \wedge b') \vee (b \wedge a' \wedge b') = 0 \vee 0$.
:::

::: lean prop:bool-laws
:::

Định nghĩa $a \leq b$ khi $a \wedge b = a$. Theo (3), điều này đúng khi và chỉ khi $a \vee b = b$. Đây là một thứ tự bộ phận: $a \leq a$ theo (1), còn tính phản đối xứng và tính bắc cầu suy ra từ tính giao hoán và (5). Trong thứ tự này, $a \vee b$ là cận trên nhỏ nhất của $a$ và $b$, $a \wedge b$ là cận dưới lớn nhất, $0$ là phần tử nhỏ nhất và $1$ là phần tử lớn nhất. Trong $\mathcal{P}(X)$ thứ tự này là $\subseteq$. Trong $\mathcal{L}_V$ ta có $[\varphi] \leq [\psi]$ khi và chỉ khi $\varphi \models \psi$, vì cả hai đều nói rằng $\varphi \wedge \psi \equiv \varphi$. Vậy thứ tự của đại số Lindenbaum là quan hệ hệ quả ngữ nghĩa.

## Vành Boole

Một đại số Boole cũng là một vành trong đó mỗi phần tử bằng bình phương của chính nó. Phép cộng là tương tự của hiệu đối xứng của các tập, và của phép nối $\oplus$, “hoặc loại trừ”, của F1.

::: proposition prop:bool-ring (Đại số Boole là vành)
Trong một đại số Boole $B$, đặt $a \oplus b = (a \wedge b') \vee (a' \wedge b)$ và $ab = a \wedge b$. Khi đó $(B, \oplus, \cdot, 0, 1)$ là một vành giao hoán với $aa = a$ và $a \oplus a = 0$ với mọi $a$. Ngược lại, trong một vành $R$ với $aa = a$ với mọi $a$, các phép toán $a \vee b = a + b + ab$, $a \wedge b = ab$ và $a' = 1 + a$ làm $R$ thành một đại số Boole khi $0 \neq 1$.
:::

::: lean prop:bool-ring
:::

Chứng minh là một danh sách các phép tính (@exr:bool-ring). Trong $\mathcal{P}(X)$ phép cộng là hiệu đối xứng $(A \setminus C) \cup (C \setminus A)$, và trong $\mathbf{2}$ nó là phép cộng theo modulo 2.

::: check chk:bool-algebras
1. Trong $\mathcal{P}(\{1, 2, 3\})$, tính $\{1, 2\} \wedge \{2, 3\}'$ và $\{1\} \oplus \{1, 2\}$.
2. Chứng minh $a \wedge (a' \vee b) = a \wedge b$ trong mọi đại số Boole.
3. Trong $\mathcal{L}_{\{p, q\}}$, có $[p \wedge q] \leq [p \vee q]$ không? Có $[p] \leq [q]$ không?
:::
