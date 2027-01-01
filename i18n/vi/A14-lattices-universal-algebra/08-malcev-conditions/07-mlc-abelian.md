---
title: "Các đại số abel"
source: content/A14-lattices-universal-algebra/08-malcev-conditions/07-mlc-abelian.md
source_hash: "4f9adcc7"
translator: agent
reviewed_by: ""
---

Một nhóm là giao hoán khi và chỉ khi phép nhân của nó vượt qua một phép thử chỉ nói về các phép toán hạng thức. Phép thử này có nghĩa trong mọi đại số. Trong một đa tạp có tương đẳng môđula, phép thử chọn ra các đại số gần với môđun (xem @thm:mlc-herrmann).

Một đại số $A$ là *abel* khi nó thỏa mãn *điều kiện hạng thức*: với mỗi hạng thức $t(x, y_1, \dots, y_k)$, mọi $a, b \in A$ và mọi $c, d \in A^k$,
$$
t^A(a, c) = t^A(a, d) \quad \text{kéo theo} \quad t^A(b, c) = t^A(b, d).
$$ {#eq:mlc-term-condition}
Burris và Sankappanavar định nghĩa tâm $Z(A)$ của $A$ bằng điều kiện này [@burrissankappanavar1981, Chapter II, Definition 13.1, p. 83]. Định nghĩa của họ đòi hỏi phép kéo theo trong @eq:mlc-term-condition theo cả hai chiều. Vậy $A$ thỏa mãn điều kiện hạng thức khi và chỉ khi $Z(A) = \nabla_A$. Freese và McKenzie cũng phát biểu điều kiện này qua tâm của $A$ [@freesemckenzie1987, Definitions 5.1 and 5.3, p. 35].

*Một nhóm là abel khi và chỉ khi nó giao hoán.* Cho $G$ giao hoán. Bằng quy nạp theo hạng thức, mỗi phép toán hạng thức của $G$ theo các biến $x, y_1, \dots, y_k$ có dạng $x^{e} w(y_1, \dots, y_k)$. Ở đây $e \in \mathbb{Z}$, và $w$ là một tích các lũy thừa của các $y_l$. Nếu $a^e w(c) = a^e w(d)$, thì $w(c) = w(d)$, và do đó $b^e w(c) = b^e w(d)$. Ngược lại, cho $G$ là abel, và cho $t(x, y_1, y_2) = x^{-1} y_1 x y_2^{-1}$. Với $g, b \in G$, ta có $t(1, g, g) = 1 = t(1, 1, 1)$. Điều kiện hạng thức cho $b^{-1} g b g^{-1} = t(b, g, g) = t(b, 1, 1) = 1$. Vậy $gb = bg$.

Vậy mỗi nhóm $\mathbb{Z}/n$ là abel. Nhóm đối xứng $S_3$ thì không. Với $b = (1\,2)$ và $g = (2\,3)$, ta có $bg \neq gb$. Vậy $t(1, g, g) = t(1, 1, 1)$, nhưng $t(b, g, g) = b^{-1} g b g^{-1} \neq 1 = t(b, 1, 1)$.

Nửa dàn $(\{0, 1\}, \min)$ cũng không abel. Lấy $t(x, y_1) = \min(x, y_1)$, $a = 0$, $b = 1$, $c = 0$ và $d = 1$. Khi đó $t(0, 0) = t(0, 1)$, nhưng $t(1, 0) \neq t(1, 1)$. Phép giao của dàn $\mathbf{2}$ là $\min$, nên dàn $\mathbf{2}$ không abel.

Các môđun cho thêm ví dụ. Freese và McKenzie gọi $A$ là *afin* khi có một nhóm abel $(A, +, -, 0)$ trên tập $A$ có hai tính chất [@freesemckenzie1987, Definition 5.4, p. 35]. Thứ nhất, $x - y + z$ là một phép toán hạng thức của $A$. Thứ hai, mỗi phép toán hạng thức $n$ ngôi $f$ thỏa mãn
$$
f(a - b + c) = f(a) - f(b) + f(c) \qquad (a, b, c \in A^n),
$$ {#eq:mlc-affine}
trong đó $+$ và $-$ tác động trên $A^n$ theo từng tọa độ. Chỉ cần kiểm tra @eq:mlc-affine cho các phép toán cơ bản, vì phép hợp thành bảo toàn tính chất này. Vậy mỗi môđun là afin, và đại số $(\mathbb{Z}/3, x - y + z)$ của @chk:mlc-abelian cũng vậy.

Tiếp theo, ta chứng minh rằng mỗi đại số afin $A$ là abel và sinh ra một đa tạp có tương đẳng giao hoán. Khẳng định thứ hai đúng vì $x - y + z$ là một phép toán hạng thức Mal'cev (@thm:mlc-malcev và @prop:mlc-condition-satisfied). Với khẳng định thứ nhất, cho $t$, $a$, $b$, $c$, $d$ như trong @eq:mlc-term-condition, và $f = t^A$. Trong $A^{k+1}$, ta có $(b, c) = (b, d) - (a, d) + (a, c)$. Vậy @eq:mlc-affine cho
$$
f(b, c) = f(b, d) - f(a, d) + f(a, c).
$$
Nếu $f(a, c) = f(a, d)$, thì hai số hạng cuối triệt tiêu nhau, và $f(b, c) = f(b, d)$.

Trong một đa tạp có tương đẳng môđula, chiều ngược lại đúng. Herrmann chứng minh điều này vào năm 1979 [@herrmann1979]. Freese và McKenzie gọi đó là định lý cơ bản về các đại số abel [@freesemckenzie1987, p. 42].

::: theorem thm:mlc-herrmann (Định lý Herrmann) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Cho $\mathcal{V}$ là một đa tạp có tương đẳng môđula. Khi đó mỗi đại số abel trong $\mathcal{V}$ là afin.
:::

Freese và McKenzie chứng minh định lý này bằng hoán tử [@freesemckenzie1987, Corollary 5.9, p. 41]. Họ ghi công cho Herrmann [@herrmann1979], và ghi công trường hợp có tương đẳng giao hoán cho Gumm và cho McKenzie [@freesemckenzie1987, p. 42]. Họ nói thêm rằng mỗi đại số abel trong một đa tạp như thế tương đương đa thức với một môđun [@freesemckenzie1987, p. 41]. Hai đại số trên cùng một tập là *tương đương đa thức* khi chúng có cùng các phép toán đa thức [@burrissankappanavar1981, Chapter II, Definition 13.3, pp. 84-85]. Một phép toán đa thức nhận được từ một phép toán hạng thức khi ta đặt các hằng vào một số vị trí của nó. Kearnes và Kiss phát biểu định lý dưới cùng dạng như ta [@kearneskiss2013, p. 9].

Burris và Sankappanavar chứng minh trường hợp có tương đẳng giao hoán dưới một dạng khác [@burrissankappanavar1981, Chapter II, Theorem 13.4, p. 85]. Cho $\mathsf{V}(A)$ có tương đẳng giao hoán. Khi đó $A$ tương đương đa thức với một môđun khi và chỉ khi $Z(A) = \nabla_A$. Sách này chỉ phát biểu các kết quả này, không chứng minh.

::: check chk:mlc-abelian

1. Hãy chứng minh rằng mỗi đại số con của một đại số abel là abel.
2. $x + y$ có phải là một phép toán hạng thức của $(\mathbb{Z}/3, x - y + z)$ không?
:::
