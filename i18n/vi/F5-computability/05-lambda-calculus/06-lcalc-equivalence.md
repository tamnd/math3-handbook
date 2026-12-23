---
title: "Các hàm λ-định nghĩa được"
source: content/F5-computability/05-lambda-calculus/06-lcalc-equivalence.md
source_hash: "b8b40d42"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng các hàm mà λ-hạng thức tính trên các số Church chính là các hàm đệ quy bộ phận. Với một bộ $n = (n_1, \dots, n_k)$, ta viết $F c_n$ thay cho $F c_{n_1} \cdots c_{n_k}$.

::: definition def:lcalc-definable (Hàm λ-định nghĩa được)
Một hàm bộ phận $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ là **λ-định nghĩa được** khi có một hạng thức đóng $F$ sao cho với mọi $n \in \mathbb{N}^k$:

1. nếu $f(n) = m$ thì $F c_n =_\beta c_m$;
2. nếu $f(n)$ không xác định thì $F c_n$ không có dạng chuẩn β.
:::

::: lean def:lcalc-definable
:::

*Redex đầu* của $\lambda x_1 \cdots x_j.\, (\lambda u.\, M) N R_1 \cdots R_l$ là $(\lambda u.\, M) N$. Nó là redex trái nhất ngoài nhất, và một bước trên một redex khác vẫn để nó là redex đầu.

::: lemma lem:lcalc-head (Các bước đầu) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Nếu $P \twoheadrightarrow_\beta \lambda x y.\, y$ thì thứ tự chuẩn đưa $P A B$ tới $B$.
:::

::: proof
Lấy một dãy rút gọn chuẩn tắc từ $P$ tới $\lambda x y.\, y$. Mỗi bước rút gọn redex đầu chừng nào còn redex đầu: nếu không, redex đó sẽ còn lại tới cuối, mà $\lambda x y.\, y$ không có redex nào. Một hạng thức $\lambda x_1 \cdots x_j.\, z R_1 \cdots R_l$ chỉ rút gọn về các hạng thức có cùng hình dạng. Vậy các bước đầu đưa $P$ tới $\lambda x y.\, y$.

Ta chứng minh rằng nếu các bước đầu đưa $P$ tới $\lambda x_1 \cdots x_j.\, x_j$ thì các bước đầu đưa $P A_1 \cdots A_j$ tới $A_j$, bằng quy nạp theo số bước và $j$. Khi không có bước nào, $j$ bước đầu cho $A_j$. Nếu $P$ không là một phép trừu tượng hóa thì redex đầu của nó là redex đầu của $P A_1 \cdots A_j$. Nếu $P = \lambda x_1.\, P_1$ thì $P A_1 \cdots A_j$ bước tới $P_1[A_1/x_1]\, A_2 \cdots A_j$. Theo @prop:lcalc-substitution, mỗi bước đầu của $P_1$ cho một bước đầu của $P_1[A_1/x_1]$, nên có thể áp dụng quy nạp. Thứ tự chuẩn đi theo các bước đầu, và điều này chứng minh bổ đề.
:::

::: proposition prop:lcalc-recursive-definable (Các hàm đệ quy là λ-định nghĩa được) {lean="none: chứng minh cần các phép tính trên số Church và hàm đứng trước, mà thư viện này chưa phát biểu"}
Mọi hàm đệ quy bộ phận đều λ-định nghĩa được.
:::

::: proof
*Bước 1: các hàm đệ quy nguyên thủy.* Ta chứng minh, bằng quy nạp theo @def:prec-primitive-recursive, rằng mỗi hàm đệ quy nguyên thủy $f$ có một hạng thức đóng $F$ với $F c_n =_\beta c_{f(n)}$ với mọi $n$. Hàm không là $\lambda x.\, c_0$, hàm kế tiếp là $\mathsf{succ}$, và $\operatorname{proj}^k_i$ là $\lambda x_1 \cdots x_k.\, x_i$. Với một phép hợp $g \circ (f_1, \dots, f_l)$, lấy $\lambda x.\, G (F_1 x) \cdots (F_l x)$, trong đó $x$ thay cho $x_1, \dots, x_k$. Với $h$ cho bởi $h(x, 0) = f(x)$ và $h(x, y + 1) = g(x, y, h(x, y))$, ta lặp trên các cặp, như với hàm đứng trước:
$$ H = \lambda x y.\, \mathsf{snd}\, \bigl( y\, (\lambda p.\, \mathsf{pair}\, (\mathsf{succ}\, (\mathsf{fst}\, p))\, (G x (\mathsf{fst}\, p) (\mathsf{snd}\, p)))\, (\mathsf{pair}\, c_0 (F x)) \bigr). $$
Bằng quy nạp theo $y$, phép lặp áp dụng $y$ lần thì β-bằng $\mathsf{pair}\, c_y\, c_{h(x, y)}$, nên $H c_x c_y =_\beta c_{h(x, y)}$. Khi không có $x$ và $h(0) = a$, đặt $c_a$ vào chỗ $F x$.

*Bước 2: một lần tìm kiếm.* Cho $f$ là hàm đệ quy bộ phận. Theo @prop:murec-one-mu có các hàm đệ quy nguyên thủy $g$ và $u$ với $f(x) \simeq u(\mu s \, [\, g(x, s) = 0 \,])$. Gọi $G$ và $U$ là các hạng thức cho chúng từ bước 1, và đặt
$$ Q_x = \lambda h s.\, \mathsf{if}\, (\mathsf{iszero}\, (G x s))\, (U s)\, (h\, (\mathsf{succ}\, s)), \qquad F = \lambda x.\, \Theta\, Q_x\, c_0, $$ {#eq:lcalc-search}
với $\Theta$ của @prop:lcalc-y-combinator. Theo @prop:lcalc-y-combinator, $\Theta Q_x S =_\beta \mathsf{if}\, (\mathsf{iszero}\, (G x S))\, (U S)\, (\Theta Q_x (\mathsf{succ}\, S))$. Nếu $s_0$ là $s$ nhỏ nhất với $g(x, s) = 0$ thì bằng quy nạp theo $s \le s_0$, $F c_x =_\beta \Theta Q_x c_s$, và do đó $F c_x =_\beta U c_{s_0} =_\beta c_{f(x)}$.

Nếu không có $s$ như vậy, hãy theo thứ tự chuẩn từ $\Theta Q_x S$, với $S =_\beta c_s$. Các bước đầu của nó khai triển $\Theta$, $Q_x$, $\mathsf{if}$ và $\mathsf{iszero}$, và tới $P\, (U S)\, (\Theta Q_x (\mathsf{succ}\, S))$ với $P = G x S\, (\lambda z.\, \mathsf{false})\, \mathsf{true}$. Vì $g(x, s) \ne 0$, $P \twoheadrightarrow_\beta \mathsf{false}$ theo phần 3 của @thm:lcalc-unique-normal-form, nên theo @lem:lcalc-head thứ tự chuẩn đi tiếp tới $\Theta Q_x (\mathsf{succ}\, S)$. Quá trình này không bao giờ kết thúc, nên theo @thm:lcalc-standardization, $F c_x$ không có dạng chuẩn.
:::

::: theorem thm:lcalc-equivalence (λ-định nghĩa được bằng đệ quy bộ phận) {lean="none: chứng minh cần kết quả rằng các hàm đệ quy là định nghĩa được bằng lambda, cùng một cách mã hóa các số hạng, mà thư viện này chưa phát biểu"}
Một hàm bộ phận $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ là λ-định nghĩa được khi và chỉ khi nó là hàm đệ quy bộ phận. Vậy các hàm λ-định nghĩa được là các hàm tính được của Chương 1.
:::

::: proof
Một chiều là @prop:lcalc-recursive-definable. Với chiều kia, cho $F$ định nghĩa $f$. Mã hóa các hạng thức de Bruijn bằng mã của dãy trong @prop:prec-coding: một chỉ số $i$ bằng $\operatorname{code}(0, i)$, $\lambda M$ bằng $\operatorname{code}(1, \ulcorner M \urcorner)$ và $M N$ bằng $\operatorname{code}(2, \ulcorner M \urcorner, \ulcorner N \urcorner)$. Các phần có mã nhỏ hơn, nên bước theo thứ tự chuẩn, phép thử dạng chuẩn và $n \mapsto \ulcorner c_n \urcorner$ là đệ quy nguyên thủy theo đệ quy theo toàn bộ giá trị trước (@prop:prec-course-of-values). Bên dưới một chỗ ràng buộc, phép thế làm tăng độ sâu $k$ của chỉ số mà nó thay thế. Vì vậy nó tính danh sách các kết quả với mọi $k \le \ulcorner M \urcorner$ cùng lúc, với $N$ là tham số cố định. Ta bỏ qua các chi tiết.

Gọi $r(n, s)$ là mã của hạng thức tới được từ $F c_n$ sau $s$ bước theo thứ tự chuẩn, hoặc mã của dạng chuẩn nếu dạng chuẩn tới sớm hơn. Hàm này là đệ quy nguyên thủy, bằng đệ quy nguyên thủy theo $s$. Gọi $\operatorname{val}(z)$ là số $m$ khi $z = \ulcorner c_m \urcorner$, tìm được bằng một lần tìm kiếm bị chặn, và là $0$ trong trường hợp ngược lại. Khi đó
$$ f(n) \simeq \operatorname{val}\bigl( r(n, \mu s \, [\, r(n, s) \text{ is in normal form} \,]) \bigr). $$
Nếu $f(n) = m$ thì thứ tự chuẩn tới $c_m$, và việc tìm kiếm dừng ở đó. Nếu $f(n)$ không xác định thì $F c_n$ không có dạng chuẩn, và việc tìm kiếm không bao giờ dừng. Theo @thm:murec-equivalence, các hàm này là các hàm tính được.
:::

Định lý này hoàn tất @fig:lcalc-opening.

::: check chk:lcalc-equivalence
1. Hãy cho một hạng thức đóng λ-định nghĩa hàm rỗng một đối số.
2. Hãy viết hạng thức $H$ của bước 1 cho $h(x, 0) = x$ và $h(x, y + 1) = h(x, y) + 1$, và cho biết nó định nghĩa hàm nào.
:::
