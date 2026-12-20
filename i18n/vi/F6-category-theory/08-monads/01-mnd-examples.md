---
title: Bốn ví dụ
source: content/F6-category-theory/08-monads/01-mnd-examples.md
source_hash: "0d6117f1"
translator: agent
reviewed_by: ""
---

Mục này mô tả bốn hàm tử $T \colon \mathsf{Set} \to \mathsf{Set}$. Mỗi hàm tử đi kèm một ánh xạ $\eta_X \colon X \to T(X)$ và một ánh xạ $\mu_X \colon T(T(X)) \to T(X)$ cho mỗi tập $X$. Với mỗi hàm tử, ta kiểm tra ba đẳng thức trên một tập có hai phần tử. @sec:mnd-definition biến các đẳng thức này thành một định nghĩa.

## Danh sách

Với một tập $X$, gọi $X^\ast$ là tập các danh sách hữu hạn $[x_1, \dots, x_n]$ gồm các phần tử của $X$, với danh sách rỗng $[\,]$ khi $n = 0$. Một ánh xạ $f \colon X \to Y$ cho ánh xạ $f^\ast \colon X^\ast \to Y^\ast$ áp dụng $f$ cho từng phần tử. Đây là một hàm tử, hàm tử danh sách $T(X) = X^\ast$. Ánh xạ $\eta_X$ gửi $x$ tới danh sách $[x]$ có độ dài một. Ánh xạ $\mu_X \colon (X^\ast)^\ast \to X^\ast$ làm phẳng một danh sách các danh sách: nó viết các phần tử của danh sách thứ nhất, rồi các phần tử của danh sách thứ hai, và cứ thế. Phần mở đầu của chương, trong @fig:mnd-list, vẽ $\mu_X$ trên một danh sách các danh sách.

Cho $X = \{a, b\}$ và $w = [a, b]$. Ba đẳng thức sau đúng.

1. $\mu_X(\eta_{X^\ast}(w)) = \mu_X([[a, b]]) = [a, b]$. Bọc cả danh sách rồi làm phẳng thì không thay đổi gì.
2. $\mu_X(\eta_X^\ast(w)) = \mu_X([[a], [b]]) = [a, b]$. Bọc từng phần tử rồi làm phẳng thì không thay đổi gì.
3. Với một danh sách các danh sách các danh sách, làm phẳng tầng trong trước hay tầng ngoài trước đều như nhau. Với $[[[a], [b]], [[a, b]]]$, cách thứ nhất cho $[[a, b], [a, b]]$ và cách thứ hai cho $[[a], [b], [a, b]]$. Cả hai đều làm phẳng thành $[a, b, a, b]$.

Các ánh xạ $\eta$ và $\mu$ là tự nhiên. Đổi tên các phần tử bằng $f$ rồi bọc lại cũng giống như bọc lại rồi đổi tên. Điều tương tự đúng với phép làm phẳng.

## Các giá trị có thể bị thiếu

Với một tập $X$, đặt $X + 1 = X \sqcup \{\ast\}$, tức là tập $X$ thêm một điểm mới. Một ánh xạ $f \colon X \to Y$ cho ánh xạ $f + 1$ trùng với $f$ trên $X$ và gửi $\ast$ tới $\ast$. Ta gọi $T(X) = X + 1$ là hàm tử maybe, vì một phần tử của $T(X)$ hoặc là một phần tử của $X$ hoặc là không có gì. Ánh xạ $\eta_X \colon X \to X + 1$ là phép bao hàm. Tập $T(T(X)) = X \sqcup \{\ast\} \sqcup \{\ast'\}$ có hai điểm mới, điểm trong $\ast$ và điểm ngoài $\ast'$. Ánh xạ $\mu_X$ giữ các điểm của $X$ và gửi cả $\ast$ lẫn $\ast'$ tới $\ast$.

Với $X = \{a, b\}$, tập $T(X) = \{a, b, \ast\}$ có $3$ phần tử và $T(T(X))$ có $4$ phần tử. Ánh xạ $\mu_X \circ \eta_{T(X)}$ gửi $a$, $b$ và $\ast$ tới chính chúng, và $\mu_X \circ T(\eta_X)$ cũng vậy. Trên $T(T(T(X)))$, tập có $5$ phần tử, cả $\mu_X \circ T(\mu_X)$ và $\mu_X \circ \mu_{T(X)}$ đều giữ $a$ và $b$ và gửi $3$ điểm mới tới $\ast$.

## Tập con

[[power-set|Tập lũy thừa]] $\mathcal{P}(X)$ là tập tất cả các tập con của $X$. Một ánh xạ $f$ cho ánh xạ ảnh $\mathcal{P}(f)(A) = f(A)$. Ánh xạ $\eta_X$ gửi $x$ tới $\{x\}$. Một phần tử của $\mathcal{P}(\mathcal{P}(X))$ là một tập $\mathcal{A}$ gồm các tập con, và $\mu_X(\mathcal{A}) = \bigcup \mathcal{A}$ là hợp của chúng. Với $X = \{a, b\}$, tập $\mathcal{P}(X)$ có $4$ phần tử và $\mathcal{P}(\mathcal{P}(X))$ có $16$ phần tử. @fig:mnd-power-set vẽ ánh xạ hợp trên $16$ tập này.

::: figure fig:mnd-power-set {fig=f6-mnd-power-set width=0.95}
Phép nhân của đơn tử tập lũy thừa trên $X = \{a, b\}$ là ánh xạ hợp từ $\mathcal{P}(\mathcal{P}(X))$ đến $\mathcal{P}(X)$. Mỗi tập trong $16$ tập các tập con của $X$ đứng phía trên hợp của nó. Các thớ trên $\varnothing$, $\{a\}$, $\{b\}$ và $X$ có $2$, $2$, $2$ và $10$ phần tử. Một tập các tập con có hợp là $X$ khi nó chứa $X$, cho $8$ tập, hoặc khi nó chứa $\{a\}$ và $\{b\}$ nhưng không chứa $X$, cho thêm $2$ tập. Chương trình lấy hợp của mỗi tập trong $16$ tập các tập con và đếm các thớ.
:::

Ba đẳng thức đều đúng. Hợp của $\{A\}$ là $A$, hợp của các tập một phần tử $\{x\}$ với $x \in A$ là $A$, và hợp của các hợp là hợp của tất cả các tập có mặt.

## Tác động của một nhóm

Cho $G$ là một nhóm với phần tử đơn vị $e$. Đặt $T(X) = G \times X$, với $T(f)(g, x) = (g, f(x))$. Đặt $\eta_X(x) = (e, x)$ và $\mu_X(h, (g, x)) = (hg, x)$. Với $G = \mathbb{Z}/2 = \{0, 1\}$ và $X = \{a, b\}$, tập $T(X)$ có $4$ phần tử và $T(T(X))$ có $8$ phần tử. Chẳng hạn $\mu_X(1, (1, a)) = (0, a)$. Các đẳng thức đơn vị nói rằng $(e g, x) = (g, x) = (g e, x)$. Đẳng thức thứ ba nói rằng $((kh)g, x) = (k(hg), x)$, tức là luật kết hợp của $G$.

## Điểm chung của các ví dụ

Trong mỗi ví dụ, $T$ là một hàm tử, và $\eta$ và $\mu$ là các phép biến đổi tự nhiên. Ba đẳng thức là
$$ \mu_X \circ \eta_{T(X)} = 1_{T(X)} , \qquad \mu_X \circ T(\eta_X) = 1_{T(X)} , \qquad \mu_X \circ T(\mu_X) = \mu_X \circ \mu_{T(X)} . $$
Chúng trông giống các luật của một vị nhóm, với $\mu$ là phép nhân và $\eta$ là đơn vị. Với đơn tử tác động, chúng là các luật của nhóm $G$. Mục tiếp theo biến chúng thành một định nghĩa.

::: check chk:mnd-examples
1. Tính $\mu_X$ của $[[b], [\,], [a, b], [a]]$ cho đơn tử danh sách, và tính $\eta_X^\ast([b, a])$.
2. Trong đơn tử tập lũy thừa trên $\{a, b\}$, liệt kê hai tập các tập con có hợp là $\{a\}$.
3. Với đơn tử tác động với $G = \mathbb{Z}/3$, tính $\mu_X(2, (2, x))$ và $\mu_X(\eta_{T(X)}(1, x))$.
:::
