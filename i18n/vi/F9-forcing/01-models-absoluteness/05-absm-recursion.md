---
title: "Phép đệ quy là tuyệt đối"
source: content/F9-forcing/01-models-absoluteness/05-absm-recursion.md
source_hash: "e50cfa0b"
translator: agent
reviewed_by: ""
---

Hạng của $x$ được định nghĩa từ hạng của các phần tử của $x$. Cho $M$ bắc cầu và $x \in M$. Phép tính $\operatorname{rank}(x)$ đi xuống các phần tử của $x$, tới các phần tử của chúng, và cứ thế, và nó luôn ở trong $M$. Nếu $M$ cũng có thể viết toàn bộ phép tính thành một tập thì $M$ tìm được giá trị đúng. Với $x = \{\{1\}, 2\}$, tập này là hàm
$$ \{(0, 0), \ (1, 1), \ (\{1\}, 2), \ (2, 2)\} $$
trên $\operatorname{TC}(x)$, và $\operatorname{rank}(x) = \max(2, 2) + 1 = 3$.

## Đệ quy trên một lớp

F3 chứng minh phép đệ quy trên các số thứ tự (@thm:tfr-recursion) và trên một tập với một quan hệ bị chặn dưới tốt (@thm:tfr-recursion-wf). Ta cần nó trên một lớp. Cho $A$ là một lớp và $R$ là một lớp các cặp. Với $x \in A$, đặt $\operatorname{pred}_R(x) = \{y \in A : y \mathrel{R} x\}$. Ta nói rằng $R$ *giống tập* (set-like) trên $A$ nếu mỗi $\operatorname{pred}_R(x)$ là một tập. Ta nói rằng $R$ *bị chặn dưới tốt* trên $A$ nếu mỗi tập khác rỗng $X \subseteq A$ có một phần tử $R$-tối tiểu. Ví dụ, quan hệ $\in$ giống tập và bị chặn dưới tốt trên $\mathbf{V}$, theo tiên đề chính quy.

::: theorem thm:absm-recursion (Phép đệ quy là tuyệt đối)
Cho $R$ là một quan hệ bị chặn dưới tốt và giống tập trên một lớp $A$, và cho $G$ là một hàm lớp hai biến trên mọi cặp tập.

1. Lý thuyết ZF không có tiên đề tập lũy thừa chứng minh: có đúng một hàm lớp $F$ với tập xác định $A$ sao cho
$$ F(x) = G(x, F \restriction \operatorname{pred}_R(x)) \quad \text{với mỗi } x \in A . $$ {#eq:absm-recursion}
2. Cho $M$ là một lớp bắc cầu trong đó mọi tiên đề của ZF, trừ tiên đề tập lũy thừa, đều đúng. Giả sử $A$, $R$ và $G$ được cho bởi các công thức có tham số trong $M$ và tuyệt đối cho $M$, và giả sử $\operatorname{pred}_R(x) \in M$ với mỗi $x \in A \cap M$. Khi đó $F$ tuyệt đối cho $M$: với mỗi $x \in A \cap M$ ta có $F(x) \in M$ và $F^M(x) = F(x)$.
:::

Hàm $F^M$ trong phần 2 là hàm mà $M$ nhận được khi tự nó đọc phần 1. Việc $G$ tuyệt đối cũng có nghĩa là $G(x, s) \in M$ với $x, s \in M$, theo @def:absm-absolute. Các tham số phải thuộc $M$, vì $M$ dùng các công thức này trong các trường hợp của tiên đề thay thế của chính nó. Ở lần đọc đầu, hãy bỏ qua chứng minh của phần 1 và đọc phần 2.

::: proof
*Phần 1.* Ta nói rằng một tập $d \subseteq A$ là *đóng* nếu $\operatorname{pred}_R(y) \subseteq d$ với mỗi $y \in d$. Một *xấp xỉ* là một hàm $s$ có tập xác định $d$ là một tập đóng và thỏa $s(y) = G(y, s \restriction \operatorname{pred}_R(y))$ với mỗi $y \in d$.

*Hai xấp xỉ $s$ và $s'$ trùng nhau ở nơi cả hai xác định.* Nếu không, đặt $X$ là tập các $y \in \operatorname{dom} s \cap \operatorname{dom} s'$ với $s(y) \ne s'(y)$, và cho $y$ là một phần tử $R$-tối tiểu của $X$. Khi đó $\operatorname{pred}_R(y)$ là một tập con của cả hai tập xác định, và $s$ và $s'$ trùng nhau trên đó. Vậy $s(y) = G(y, s \restriction \operatorname{pred}_R(y)) = G(y, s' \restriction \operatorname{pred}_R(y)) = s'(y)$, trái với cách chọn $y$.

*Mỗi $x \in A$ thuộc một tập đóng.* Đặt $d_0 = \{x\}$ và $d_{n+1} = \bigcup \{\operatorname{pred}_R(y) : y \in d_n\}$. Các tập này tồn tại theo tiên đề thay thế, tiên đề hợp và phép đệ quy trên $\omega$, và $\operatorname{cl}(x) = \bigcup_{n} d_n$ là đóng. Đó là tập đóng nhỏ nhất chứa $x$.

*Mỗi $x \in A$ thuộc tập xác định của một xấp xỉ.* Giả sử điều này sai với $x$. Đặt $X$ là tập các $y \in \operatorname{cl}(x)$ không thuộc tập xác định của xấp xỉ nào. Tập này chứa $x$, nên nó có một phần tử $R$-tối tiểu $y$. Mỗi $z \in \operatorname{pred}_R(y)$ thuộc $\operatorname{cl}(x)$ và không thuộc $X$, nên có một xấp xỉ có $z$ trong tập xác định. Thu hẹp $s_z$ của xấp xỉ này về $\operatorname{cl}(z)$ cũng là một xấp xỉ, và đó là xấp xỉ duy nhất có tập xác định $\operatorname{cl}(z)$. Theo tiên đề thay thế và tiên đề hợp, $s = \bigcup \{s_z : z \in \operatorname{pred}_R(y)\}$ là một tập. Các hàm $s_z$ trùng nhau ở nơi hai hàm trong số chúng xác định, nên $s$ là một xấp xỉ, và $\operatorname{pred}_R(y) \subseteq \operatorname{dom} s$. Ta có $y \notin \operatorname{dom} s$, vì $y$ không thuộc tập xác định của xấp xỉ nào. Vậy $s \cup \{(y, G(y, s \restriction \operatorname{pred}_R(y)))\}$ là một hàm. Đó là một xấp xỉ có $y$ trong tập xác định, và đây là một mâu thuẫn.

Vậy ta có thể định nghĩa $F(x) = v$ bằng công thức
$$ \exists s\ (s \text{ là một xấp xỉ} \wedge x \in \operatorname{dom} s \wedge s(x) = v) . $$ {#eq:absm-recursion-formula}
Hàm $F$ này là một hàm lớp trên $A$, và nó trùng với mỗi xấp xỉ trên tập xác định của xấp xỉ đó. Vậy nó thỏa @eq:absm-recursion. Nếu $F'$ cũng thỏa phương trình này thì thu hẹp của $F'$ về $\operatorname{cl}(x)$ là một xấp xỉ, nên $F'(x) = F(x)$.

*Phần 2.* Trước hết ta kiểm tra rằng phần 1 áp dụng được bên trong $M$. Cho $x \in A \cap M$. Tập các phần tử đứng trước $x$ theo nghĩa của $M$ là $\{y \in M : y \in A \wedge y \mathrel{R} x\}$, vì $A$ và $R$ tuyệt đối. Đây là $\operatorname{pred}_R(x)$, vì $\operatorname{pred}_R(x) \in M$ và $M$ bắc cầu. Vậy $M$ nói rằng $R$ giống tập. Lớp $M$ cũng nói rằng $R$ bị chặn dưới tốt: một $X \in M$ khác rỗng với $X \subseteq A$ có một phần tử $R$-tối tiểu $y$ trong $\mathbf{V}$, và $y \in X \subseteq M$ là $R$-tối tiểu trong $M$. Vậy phần 1 đúng trong $M$, và nó cho một hàm lớp $F^M$ trên $A \cap M$ với các giá trị trong $M$.

Tiếp theo, “$s$ là một xấp xỉ” tuyệt đối cho $M$. Cho $s \in M$ là một hàm có tập xác định $d$. Các câu “$d \subseteq A$” và “$d$ là đóng” có cùng nghĩa trong $M$, vì $\operatorname{pred}_R(y)$ có cùng nghĩa. Với $y \in d$, tập $s \restriction \operatorname{pred}_R(y)$ thuộc $M$ theo tiên đề tách trong $M$, và nó có cùng nghĩa. Vì $G$ tuyệt đối, phương trình $s(y) = G(y, s \restriction \operatorname{pred}_R(y))$ đúng trong $M$ khi và chỉ khi nó đúng.

Bây giờ cho $x \in A \cap M$ và $v = F^M(x)$. Theo @eq:absm-recursion-formula trong $M$, có một $s \in M$ là một xấp xỉ trong $M$ với $s(x) = v$. Khi đó $s$ là một xấp xỉ, và do đó $F(x) = s(x) = v$. Vậy $F(x) = F^M(x) \in M$.
:::

::: remark rem:absm-finite-list (Hữu hạn tiên đề là đủ)
Với các công thức đã cho của $A$, $R$ và $G$, chứng minh của phần 1 dùng hữu hạn trường hợp của tiên đề tách và tiên đề thay thế. Vậy phần 2 đúng với mỗi lớp bắc cầu $M$ trong đó các tiên đề của một danh sách hữu hạn $\Lambda$ nào đó đúng. Danh sách này phụ thuộc vào $A$, $R$ và $G$. Mục 1.7 cần điều này, vì ở đó $M$ chỉ thỏa một danh sách hữu hạn các tiên đề.
:::

## Các hệ quả

::: proposition prop:absm-recursive-notions (Các khái niệm được định nghĩa bằng đệ quy)
Cho $M$ là một lớp bắc cầu trong đó mọi tiên đề của ZF, trừ tiên đề tập lũy thừa, đều đúng. Khi đó $\omega \in M$ và $V_\omega \in M$, và các hàm sau tuyệt đối cho $M$.

1. Các hàm $x \mapsto \operatorname{TC}(x)$ và $x \mapsto \operatorname{rank}(x)$.
2. Tổng $\alpha + \beta$, tích $\alpha \cdot \beta$ và lũy thừa $\alpha^\beta$ của các số thứ tự, với $\alpha \ge 1$ cho lũy thừa.
3. Hàm $d$ của Ackermann trên $\omega$, gửi một mã tới tập hữu hạn di truyền của nó, và hàm $n \mapsto V_n$ với $n \in \omega$.
4. Tập các mã của các công thức, và quan hệ $(A, \in) \models \varphi[a]$ giữa một tập $A \in M$, một mã $\varphi$ và một phép gán $a$ với các giá trị trong $A$.
:::

::: proof
Với mỗi hàm, ta cho $A$, $R$ và $G$. Trong mỗi trường hợp, $A$ và $R$ tuyệt đối, các phần tử đứng trước một điểm của $M$ tạo thành một tập trong $M$, và $G$ được tạo từ các hàm tuyệt đối theo @prop:absm-basic-notions.

*Phần 1.* Đặt $A = \mathbf{V}$ và lấy $R$ là $\in$, nên $\operatorname{pred}_R(x) = x$. Với bao đóng, lấy $G(x, s) = x \cup \bigcup \operatorname{ran} s$, vì $\operatorname{TC}(x) = x \cup \bigcup_{y \in x} \operatorname{TC}(y)$. Với hạng, lấy $G(x, s) = \bigcup \{\beta \cup \{\beta\} : \beta \in \operatorname{ran} s\}$, vì cận trên nhỏ nhất của một tập các số thứ tự là hợp của nó (@prop:cum-rank-properties).

*Phần 2.* Đặt $A = \mathbf{Ord}$ với quan hệ $\in$, và cố định $\alpha \in M$. Các phép đệ quy là
$$ \alpha + \beta = \alpha \cup \{\alpha + \gamma : \gamma < \beta\}, \qquad \alpha \cdot \beta = \bigcup_{\gamma < \beta} (\alpha \cdot \gamma + \alpha) , $$
và $\alpha^\beta = 1 \cup \bigcup_{\gamma < \beta} (\alpha^\gamma \cdot \alpha)$. Tổng là tuyệt đối theo phép đệ quy thứ nhất. Khi đó ta được dùng tổng trong hàm $G$ của tích, và dùng tích trong hàm tương ứng của lũy thừa.

*Phần 3.* Tập $\omega$ thuộc $M$ theo phần 7 của @prop:absm-axiom-tests. Đặt $A = \omega$, và đặt $m \mathrel{R} n$ nếu bit $m$ của số nhị phân $n$ bằng 1. Quan hệ này tuyệt đối, vì các lũy thừa $2^m$ tuyệt đối, theo phần 2. Theo @thm:zfc-ackermann, hàm $d$ được cho bởi $d(n) = \{d(m) : m \mathrel{R} n\}$, nên $G(n, s) = \operatorname{ran} s$. Theo tiên đề thay thế trong $M$, tập giá trị $V_\omega$ của $d$ thuộc $M$. Khi đó $V_n = \{x \in V_\omega : \operatorname{rank}(x) < n\}$.

*Phần 4.* Ta mã hóa $x_i \in x_j$, $x_i = x_j$, $\neg \varphi$, $\varphi \wedge \psi$ và $\exists x_i\, \varphi$ bằng các bộ $(0, i, j)$, $(1, i, j)$, $(2, \varphi)$, $(3, \varphi, \psi)$ và $(4, i, \varphi)$. Ở đây $i, j \in \omega$, và các phần của một bộ thuộc bao đóng bắc cầu của nó. Các dấu khác là cách viết tắt. Mọi mã đều thuộc $V_\omega$. Khái niệm “$x$ là một mã” là một phép đệ quy trên $V_\omega$ với quan hệ $y \in \operatorname{TC}(x)$. Tập $x$ là một mã nếu nó là một trong các bộ này và các phần của nó là các mã, hoặc là các số cho $i$ và $j$.

Với tính đúng, cố định $A \in M$. Một phép gán là một hàm $a$ từ một tập con hữu hạn của $\omega$ vào $A$. Tập mọi phép gán thuộc $M$, vì nó là hợp của các tập gồm các phép gán có $n$ phần tử. Các tập này có được từ một phép đệ quy theo $n$, mỗi lần thêm một cặp. Đặt $\operatorname{Sat}(\varphi)$ là tập các phép gán $a$ xác định trên mọi biến tự do của $\varphi$ và thỏa $(A, \in) \models \varphi[a]$. Ví dụ, $a \in \operatorname{Sat}(\exists x_i\, \varphi)$ nếu $a$ xác định trên các biến tự do của $\exists x_i\, \varphi$ và có $b \in A$ với $a[i \mapsto b] \in \operatorname{Sat}(\varphi)$. Ở đây $a[i \mapsto b]$ là phép gán $a$ với giá trị tại $i$ được đổi thành $b$. Các mục cho các mã khác thuộc cùng loại. Vậy $\operatorname{Sat}$ là một phép đệ quy trên các mã. Mọi lượng từ trong hàm $G$ của nó bị chặn bởi $A$, bởi $\omega$ hoặc bởi tập các phép gán, và các tập này thuộc $M$.
:::

Phần 4 nói rằng một mô hình bắc cầu không thể sai về tính đúng trong một tập. Nếu $A \in M$ và $M$ nói rằng $(A, \in)$ là một mô hình của ZFC thì đó đúng là một mô hình của ZFC.

Hàm $\alpha \mapsto V_\alpha$ không có trong danh sách. Với $\alpha > \omega$, tập $V_\alpha$ được tính từ các tập lũy thừa. Nếu tiên đề tập lũy thừa đúng trong $M$ thì trong $M$ hàm này cho $V_\alpha^M = V_\alpha \cap M$, vì hạng tuyệt đối.

## Các quan hệ bị chặn dưới tốt

::: proposition prop:absm-well-founded (Tính bị chặn dưới tốt là tuyệt đối)
Cho $M$ là một lớp bắc cầu trong đó mọi tiên đề của ZF, trừ tiên đề tập lũy thừa, đều đúng. Cho $A \in M$, và cho $R \in M$ là một quan hệ trên $A$. Khi đó $R$ bị chặn dưới tốt trên $A$ khi và chỉ khi “$R$ bị chặn dưới tốt trên $A$” đúng trong $M$.
:::

::: proof
Giả sử $R$ bị chặn dưới tốt trên $A$. Phát biểu này là $\Pi_1$, nên nó đi xuống $M$ theo @cor:absm-sigma-one.

Bây giờ giả sử phát biểu này đúng trong $M$. Ta dùng phần 1 của @thm:absm-recursion trong $M$, cho tập $A$, quan hệ $R$ và hàm $G(x, s) = \bigcup \{\beta \cup \{\beta\} : \beta \in \operatorname{ran} s\}$. Định lý cho một hàm $\rho \in M$ từ $A$ vào các số thứ tự của $M$ sao cho $\rho(y) < \rho(x)$ mỗi khi $y \mathrel{R} x$. Hàm này là một tập trong $M$ theo tiên đề thay thế. Các khái niệm “hàm”, “số thứ tự” và “$<$” tuyệt đối, nên $\rho$ có cùng các tính chất đó trong $\mathbf{V}$. Cho $X \subseteq A$ là một tập khác rỗng, thuộc $M$ hay không. Trong các số thứ tự $\rho(x)$ với $x \in X$ có một số nhỏ nhất, $\rho(m)$. Khi đó không $y \in X$ nào có $y \mathrel{R} m$, nên $m$ là $R$-tối tiểu trong $X$.
:::

Hàm $\rho$ là một nhân chứng cho một phát biểu về mọi tập con của $A$, kể cả những tập con mà $M$ không có. Vậy “$R$ bị chặn dưới tốt” là $\Delta_1$ trong ZF: nó tương đương với “có một hàm tăng dọc theo $R$, đi từ $A$ vào một số thứ tự”.

::: example ex:absm-false-well-founded (Một mô hình quá nhỏ)
Đặt $R = \{(2n + 2, 2n) : n \in \omega\}$ trên $\omega$. Tập các số chẵn không có phần tử $R$-tối tiểu nào, nên $R$ không bị chặn dưới tốt.

Cho $M$ là tập bắc cầu nhỏ nhất chứa $\omega$ và $R$. Tập con vô hạn duy nhất của $\omega$ trong $M$ là chính $\omega$, và $1$ là $R$-tối tiểu trong đó. Trong một tập hữu hạn khác rỗng, phần tử lớn nhất là $R$-tối tiểu. Vậy “$R$ bị chặn dưới tốt trên $\omega$” đúng trong $M$. Mô hình $M$ không có tập các số chẵn. Tiên đề tách sai trong $M$, và phép đệ quy đáng lẽ cho $\rho$ cũng không thực hiện được trong đó.
:::

::: check chk:absm-recursion
1. Với phép đệ quy của hạng, hãy viết xấp xỉ có tập xác định nhỏ nhất chứa $x = \{1, \{\{1\}\}\}$.
2. Cho $M$ là một mô hình bắc cầu của ZF không có tiên đề tập lũy thừa, và cho $\alpha, \beta \in M$ là các số thứ tự. Vì sao $\alpha + \beta \in M$? Có đúng là $\omega + \omega \in M$ không?
3. Trong @ex:absm-false-well-founded, điều gì xảy ra trong chứng minh của @prop:absm-well-founded? Bước nào không thực hiện được trong $M$?
:::
