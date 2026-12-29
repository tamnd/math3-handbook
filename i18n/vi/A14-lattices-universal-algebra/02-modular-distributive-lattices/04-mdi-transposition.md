---
title: "Các đoạn chuyển vị"
source: content/A14-lattices-universal-algebra/02-modular-distributive-lattices/04-mdi-transposition.md
source_hash: "f210fcf1"
translator: agent
reviewed_by: ""
---

Với các nhóm con chuẩn tắc $A$ và $B$ của một nhóm, định lý đẳng cấu thứ hai cho $AB/A \cong B/(A \cap B)$ (@thm:hom-second-isomorphism). Trong dàn, định lý này trở thành một phép tương ứng giữa các nhóm con chuẩn tắc từ $A \cap B$ đến $B$ và các nhóm con chuẩn tắc từ $A$ đến $AB$. Mục này chứng minh phép tương ứng đó trong mỗi dàn môđula, và dùng nó để đo các xích.

Các đoạn $[u, v]$ được định nghĩa như ở @def:ltc-down-set, và mỗi đoạn của một dàn là một dàn con. Hai đoạn $[a \wedge b, b]$ và $[a, a \vee b]$ được gọi là *chuyển vị* của nhau. @fig:mdi-transposition vẽ một cặp như vậy.

::: figure fig:mdi-transposition {fig=a14-mdi-transposition width=0.6}
Hai đoạn chuyển vị $[a \wedge b, b]$ và $[a, a \vee b]$. Ánh xạ $x \mapsto x \vee a$ biến đoạn thứ nhất thành đoạn thứ hai, và $y \mapsto y \wedge b$ biến đoạn thứ hai trở lại thành đoạn thứ nhất.
:::

::: theorem thm:mdi-transposition (Các đoạn chuyển vị) {lean="none: Mathlib has the order isomorphism infIccOrderIsoIccSup' of part 1 at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Cho $L$ là một dàn. Với $a, b \in L$, định nghĩa $\varphi(x) = x \vee a$ trên $[a \wedge b, b]$ và $\psi(y) = y \wedge b$ trên $[a, a \vee b]$.

1. Nếu $L$ môđula, thì $\varphi$ và $\psi$ là hai đẳng cấu dàn ngược nhau giữa $[a \wedge b, b]$ và $[a, a \vee b]$.
2. Nếu $\psi(\varphi(x)) = x$ với mọi $a, b$ và mọi $x \in [a \wedge b, b]$, thì $L$ môđula.
:::

::: proof
Với phần 1, $\varphi$ ánh xạ vào $[a, a \vee b]$, vì $a \le x \vee a \le b \vee a$, và tương tự $\psi$ ánh xạ vào $[a \wedge b, b]$. Cả hai ánh xạ đều bảo toàn thứ tự. Cho $x \in [a \wedge b, b]$. Vì $x \le b$, luật môđula cho $\psi(\varphi(x)) = (x \vee a) \wedge b = x \vee (a \wedge b) = x$. Cho $y \in [a, a \vee b]$. Vì $a \le y$, luật môđula cho $\varphi(\psi(y)) = a \vee (b \wedge y) = (a \vee b) \wedge y = y$. Vậy $\varphi$ và $\psi$ là hai song ánh ngược nhau bảo toàn thứ tự, và theo @prop:ltc-order-iso chúng là các đẳng cấu dàn.

Với phần 2, cho $x \le z$ và $y$. Đặt $a = y$, $b = z$ và $u = x \vee (y \wedge z)$. Khi đó $y \wedge z \le u \le z$, nên $u \in [a \wedge b, b]$, và $\psi(\varphi(u)) = u$ nói rằng $(u \vee y) \wedge z = u$. Vì $u \vee y = x \vee y$, đây chính là luật môđula $(x \vee y) \wedge z = x \vee (y \wedge z)$.
:::

## Các xích có cùng độ dài

Một phần tử $v$ *phủ* $u$ khi $u < v$ và không có phần tử nào nằm thực sự giữa chúng. Một xích có $k + 1$ phần tử có *độ dài* $k$. Một dàn có *độ dài hữu hạn* khi độ dài các xích của nó bị chặn. Khi đó dàn có một phần tử nhỏ nhất $0$. Thật vậy, cho $m$ là phần tử nhỏ nhất của một xích dài nhất. Nếu $x \wedge m < m$ với ít nhất một $x$, thì xích đó, khi thêm $x \wedge m$, sẽ dài hơn; vậy $m \le x$ với mọi $x$. Trong một dàn như vậy, một xích tối đại từ $u$ đến $v$ là một dãy hữu hạn $u = x_0, x_1, \dots, x_n = v$ trong đó mỗi $x_k$ phủ $x_{k-1}$. Với mọi $u \le v$, một xích như vậy tồn tại: một xích dài nhất từ $u$ đến $v$ là tối đại. Bây giờ cho $L$ môđula. Nếu $b$ phủ $a \wedge b$, thì $a \vee b$ phủ $a$, vì theo @thm:mdi-transposition hai đoạn đó đẳng cấu.

::: proposition prop:mdi-jordan-dedekind (Điều kiện xích Jordan-Dedekind) {lean="none: Mathlib at commit fc4f59e577f has no statement in this form; planned for Math3/A14/Ch02ModularDistributive.lean"}
Cho $L$ là một dàn môđula có độ dài hữu hạn, và cho $u \le v$. Khi đó mọi xích tối đại từ $u$ đến $v$ có cùng độ dài. Cho $h(a)$ là độ dài của các xích tối đại từ $0$ đến $a$. Khi đó với mọi $a, b \in L$
$$ h(a) + h(b) = h(a \vee b) + h(a \wedge b) . $$ {#eq:mdi-height}
:::

::: proof
Ta chứng minh một khẳng định bằng quy nạp theo $n$. Khẳng định nói rằng với mọi $u \le v$, nếu một xích tối đại từ $u$ đến $v$ có độ dài $n$, thì mỗi xích tối đại như vậy đều có độ dài $n$. Giả thiết quy nạp là khẳng định cho mọi $u' \le v'$ có một xích tối đại độ dài nhỏ hơn $n$. Với $n = 0$ ta có $u = v$, và mỗi xích từ $u$ đến $u$ có độ dài $0$. Cho $n \ge 1$, và cho $u = x_0, \dots, x_n = v$ và $u = y_0, \dots, y_m = v$ là các xích tối đại; khi đó $m \ge 1$. Nếu $x_1 = y_1$, giả thiết cho $[x_1, v]$ cho $m - 1 = n - 1$. Trong trường hợp còn lại, $x_1 \wedge y_1 = u$. Thật vậy, $u \le x_1 \wedge y_1 \le x_1$, và $x_1$ phủ $u$. Nếu $x_1 \wedge y_1 = x_1$, thì $u < x_1 \le y_1$, và $x_1 = y_1$, vì $y_1$ phủ $u$. Đặt $w = x_1 \vee y_1$. Theo nhận xét ở trên, $w$ phủ $x_1$ và $y_1$. Vì $L$ có độ dài hữu hạn, có một xích tối đại từ $w$ đến $v$; gọi $k$ là độ dài của nó. Khi đó $x_1, w, \dots, v$ là một xích tối đại từ $x_1$ đến $v$ có độ dài $k + 1$. Đoạn $[x_1, v]$ cũng có xích tối đại $x_1, \dots, x_n$ độ dài $n - 1$, nên giả thiết cho $k + 1 = n - 1$. Khi đó $y_1, w, \dots, v$ là một xích tối đại từ $y_1$ đến $v$ có độ dài $n - 1$. Theo giả thiết cho $[y_1, v]$, mỗi xích tối đại từ $y_1$ đến $v$ có độ dài $n - 1$. Vậy $m - 1 = n - 1$.

Bây giờ ta chứng minh @eq:mdi-height. Nối một xích tối đại từ $a$ đến $a \vee b$ vào sau một xích tối đại từ $0$ đến $a$. Kết quả là một xích tối đại từ $0$ đến $a \vee b$. Vậy các xích tối đại của $[a, a \vee b]$ có độ dài $h(a \vee b) - h(a)$. Tương tự, các xích tối đại của $[a \wedge b, b]$ có độ dài $h(b) - h(a \wedge b)$. Theo @thm:mdi-transposition hai đoạn này đẳng cấu, nên hai số đó bằng nhau.
:::

::: example ex:mdi-subspaces (Các không gian con của một không gian ba chiều)
Theo @prop:mdi-modular-examples, các không gian con của $\mathbb{F}_2^3$ lập thành một dàn môđula. Có $16$ không gian con: $1$ không gian chiều $0$, $7$ đường thẳng, $7$ mặt phẳng và chính không gian đó. Một xích tối đại tăng số chiều lên một ở mỗi bước, nên $h(U) = \dim U$, và @eq:mdi-height là công thức $\dim U + \dim W = \dim(U + W) + \dim(U \cap W)$. Ba đường thẳng trong một mặt phẳng, cùng với $0$ và mặt phẳng đó, lập thành một bản sao của $M_3$, nên dàn này không phân phối. Gói đếm các không gian con, và kiểm tra rằng dàn là môđula và không phân phối. Phép thử của gói cũng tìm độ cao của mỗi không gian con từ thứ tự của dàn. Nó kiểm tra rằng độ cao bằng số chiều và rằng @eq:mdi-height đúng, và nó tìm được một bản sao của $M_3$.
:::

Trong $N_5$, các xích $0 < a < b < 1$ và $0 < c < 1$ là tối đại và có độ dài $3$ và $2$. Vậy mệnh đề cần đến luật môđula. Với một nhóm hữu hạn, các nhóm con chuẩn tắc lập thành một dàn môđula có độ dài hữu hạn. Vậy mọi xích tối đại gồm các nhóm con chuẩn tắc đều có cùng độ dài. Định lý Jordan-Hölder (@thm:jh-jordan-holder) nói nhiều hơn về các dãy hợp thành của nhóm: các nhóm thương của chúng trùng nhau, nếu không kể thứ tự và sai khác một đẳng cấu. Định lý đó cũng nói về một họ khác, vì một dãy hợp thành dùng các nhóm con không nhất thiết chuẩn tắc trong cả nhóm.

::: check chk:mdi-transposition

1. Trong các ước của $60$, chứng minh rằng $h(n)$ là số thừa số nguyên tố của $n$, tính cả bội. Kiểm tra @eq:mdi-height với $a = 12$ và $b = 10$.
2. Trong $M_3$, viết ra các ánh xạ $\varphi$ và $\psi$ cho hai nguyên tử $a$ và $b$.
:::
