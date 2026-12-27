---
title: Nhóm bện
source: content/F14-monoidal-categories/05-braided-categories/03-brcr-braid-group.md
source_hash: "d1eeb603"
translator: agent
reviewed_by: ""
---

Một hình có $n$ sợi và các chỗ giao cắt là một danh sách các chỗ giao cắt, đọc từ trên xuống dưới. Khi nào hai danh sách cho cùng một bện? Ta lấy phương trình Yang-Baxter làm một quy tắc, thêm một quy tắc cho các chỗ giao cắt không có sợi chung, và hỏi xem nhóm thu được trông như thế nào.

## Phần tử sinh và quan hệ

::: definition def:brcr-braid-group (Nhóm bện)
Cho $n \ge 1$. **Nhóm bện** $B_n$ là nhóm có các phần tử sinh $s_1, \dots, s_{n - 1}$ và các quan hệ
$$ s_i s_{i + 1} s_i = s_{i + 1} s_i s_{i + 1} \quad (1 \le i \le n - 2) , \qquad s_i s_j = s_j s_i \quad (\lvert i - j \rvert \ge 2) . $$ {#eq:brcr-braid-relations}
Các phần tử của nó được gọi là các *bện* có $n$ sợi. Ta đặt $B_0 = B_1 = 1$.
:::

Trong một hình, $s_i$ là một chỗ giao cắt: sợi ở vị trí $i$ đi tới vị trí $i + 1$ và nằm trên sợi đi từ vị trí $i + 1$ tới vị trí $i$. Nghịch đảo $s_i^{-1}$ là chỗ giao cắt trong đó sợi đi từ vị trí $i$ nằm dưới. Như với mọi cấu xạ trong tập sách này, tích $ab$ có nghĩa là $b$ trước rồi đến $a$. Vậy $b$ đứng phía trên $a$, và chữ cuối cùng của một từ là chỗ giao cắt cao nhất. @fig:brcr-generators cho thấy các quan hệ.

::: figure fig:brcr-generators {fig=f14-brcr-generators width=0.95}
Các quan hệ của $B_4$. Bên trái: $s_1 s_2 s_1 = s_2 s_1 s_2$, phương trình Yang-Baxter, ở bên cạnh một sợi thẳng. Ở giữa: $s_2 s_3 s_2 = s_3 s_2 s_3$. Bên phải: $s_1 s_3 = s_3 s_1$, hai chỗ giao cắt không có sợi chung có thể làm theo thứ tự nào cũng được.
:::

*Bện trong không gian.* Ta cũng có thể bắt đầu với $n$ đường cong trong không gian, đi xuống từ $n$ điểm tới $n$ điểm bên dưới chúng mà không gặp nhau. Hai hệ như thế là như nhau nếu có thể dời hệ này thành hệ kia trong khi các đầu mút được giữ cố định và các sợi không gặp nhau. Năm 1925, Artin tìm ra rằng các lớp này lập thành nhóm $B_n$ [@artin1925]. Một chứng minh có trong Chương 1 của [@kasselturaev2008]. G5 gặp cùng nhóm ấy dưới dạng một nhóm cơ bản (@prop:covr-braids). Các chứng minh của ta chỉ dùng các quan hệ.

## Các ánh xạ đi ra từ nhóm bện

Theo định lý Von Dyck (@thm:pres-dyck), ta được một đồng cấu đi ra từ $B_n$ nếu ta chọn cho các phần tử sinh những ảnh thỏa @eq:brcr-braid-relations. Ta làm điều này ba lần.

::: proposition prop:brcr-first-maps (Ba đồng cấu)
1. Có một đồng cấu toàn ánh $\pi \colon B_n \to S_n$ với $\pi(s_i) = (i \ \ i + 1)$. Sợi của một bện $b$ bắt đầu ở vị trí $i$ trên đỉnh thì kết thúc ở vị trí $\pi(b)(i)$ dưới đáy.
2. Có một đồng cấu $e \colon B_n \to \mathbb{Z}$ sao cho $e(s_i) = 1$ với mọi $i$, gọi là *tổng số mũ*. Với $n = 2$, nó là một đẳng cấu.
3. Có một đồng cấu $B_3 \to \operatorname{SL}_2(\mathbb{Z})$ với
$$ s_1 \mapsto P = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} , \qquad s_2 \mapsto Q = \begin{pmatrix} 1 & 0 \\ -1 & 1 \end{pmatrix} . $$ {#eq:brcr-sl2}

Vậy $B_n$ không phải là nhóm abel khi $n \ge 3$, và $s_i$ có cấp vô hạn.
:::

::: proof
1. Các hoán vị được hợp thành như các hàm. Các tích $(1\ 2)(2\ 3)(1\ 2)$ và $(2\ 3)(1\ 2)(2\ 3)$ đều là $(1\ 3)$, và điều tương tự đúng cho $i$, $i + 1$, $i + 2$. Các phép đổi chỗ của những cặp rời nhau thì giao hoán. Vậy $\pi$ tồn tại, và nó là toàn ánh theo @prop:alt-transpositions-generate. Khẳng định về các sợi đúng cho $s_i$ và $s_i^{-1}$. Trong tích $ab$, một sợi đi qua $b$ trước, từ $i$ tới $\pi(b)(i)$, rồi đi qua $a$, tới $\pi(a)(\pi(b)(i)) = \pi(ab)(i)$.

2. Trong mỗi quan hệ, hai vế có cùng số chữ. Vậy $e$ tồn tại. Nhóm $B_2$ được sinh bởi $s_1$ mà không có quan hệ nào, và $e(s_1^k) = k$.

3. Ta tính
$$ P Q = \begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix} , \qquad P Q P = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} = Q P Q . $$ {#eq:brcr-pqp}

Với $n \ge 3$, ảnh $S_n$ của $\pi$ không phải là nhóm abel. Cấp của $s_i$ là vô hạn vì $e(s_i^k) = k$.
:::

::: example ex:brcr-sl2 (Một bện được gửi tới trừ một)
Ma trận $PQP$ có bình phương $-1$. Từ @eq:brcr-pqp ta cũng được $(PQ)^3 = PQP \cdot QPQ = (PQP)^2 = -1$. Vậy $(s_1 s_2)^3$ được gửi tới $-1$ và $(s_1 s_2)^6$ được gửi tới 1. Nhưng $(s_1 s_2)^6$ không phải là bện tầm thường, vì tổng số mũ của nó là 12.
:::

::: example ex:brcr-reverse (Đảo ngược ba nhân tử)
Hai vế của @eq:brcr-yang-baxter có các hình $s_1 s_2 s_1$ và $s_2 s_1 s_2$, và đó là cùng một bện. Bây giờ hãy để $C$ đi qua phía trước $A$: ở cả hai vế, ta thay $\sigma_{A, C}$ bằng $\sigma_{C, A}^{-1}$. Khi đó các bện là $s_1 s_2^{-1} s_1$ và $s_2 s_1^{-1} s_2$. Cả hai có tổng số mũ 1 và hoán vị $(1\ 3)$. Các ma trận của chúng là
$$ P Q^{-1} P = \begin{pmatrix} 2 & 3 \\ 1 & 2 \end{pmatrix} \qquad \text{và} \qquad Q P^{-1} Q = \begin{pmatrix} 2 & -1 \\ -3 & 2 \end{pmatrix} . $$
Vậy hai bện khác nhau. Trong cả hai hình, $A$ nằm trên $B$, $B$ nằm trên $C$ và $C$ nằm trên $A$, theo một vòng tròn.
:::

## Vòng xoắn đầy đủ

Hãy cầm các đầu dưới của $n$ sợi trong một bàn tay và xoay bàn tay đúng một vòng. Mỗi sợi trở về vị trí của nó (@fig:brcr-full-twist). Bện này giao hoán với mọi bện khác.

::: proposition prop:brcr-full-twist (Vòng xoắn đầy đủ)
Cho $n \ge 2$ và $c = s_1 s_2 \cdots s_{n - 1}$. *Vòng xoắn đầy đủ* $c^n$ giao hoán với mỗi phần tử của $B_n$. Tổng số mũ của nó là $n(n - 1)$, nên nó có cấp vô hạn.
:::

::: proof
*Quy tắc thứ nhất: $c s_j = s_{j + 1} c$ với $j \le n - 2$.* Chữ $s_j$ giao hoán với $s_{j + 2}, \dots, s_{n - 1}$, và nó có thể dời sang trái cho đến khi gặp $s_{j + 1}$. Khi đó $s_j s_{j + 1} s_j = s_{j + 1} s_j s_{j + 1}$, và chữ đầu tiên mới $s_{j + 1}$ giao hoán với $s_1, \dots, s_{j - 1}$ và dời lên đầu.

*Quy tắc thứ hai: $c^2 s_{n - 1} = s_1 c^2$.* Đặt $c' = s_1 \cdots s_{n - 2}$ và $d = s_2 \cdots s_{n - 1}$. Vậy $c = c' s_{n - 1} = s_1 d$. Áp dụng quy tắc thứ nhất cho mỗi chữ của $c'$, ta được $c c' = d c$. Do đó $c^2 = c c' s_{n - 1} = d c s_{n - 1}$, và $s_1 c^2 = s_1 d \, c s_{n - 1} = c^2 s_{n - 1}$.

*Kết hợp lại.* Ta dời $s_j$ từ phải sang trái qua $c^n = c^{j - 1} \cdot c^2 \cdot c^{n - 1 - j}$. Nó trở thành $s_{n - 1}$, rồi $s_1$, rồi lại $s_j$. Vậy $c^n s_j = s_j c^n$ với mỗi $j$. Tổng số mũ là $n$ nhân với $n - 1$, và nó khác 0.
:::

::: figure fig:brcr-full-twist {fig=f14-brcr-full-twist width=0.85}
Vòng xoắn đầy đủ trên ba sợi, $(s_1 s_2)^3$. Mỗi $s_1 s_2$ đưa sợi ở bên phải đi phía sau hai sợi kia sang bên trái. Có sáu chỗ giao cắt, hai chỗ cho mỗi cặp sợi.
:::

Trong @fig:brcr-full-twist, tổng số mũ là $6$, và ảnh trong $\operatorname{SL}_2(\mathbb{Z})$ là $-1$. Với $n = 2$, vòng xoắn đầy đủ là $s_1^2$, chỗ giao cắt làm hai lần của @fig:brcr-double-swap.

## Tác động của Artin lên một nhóm tự do

Các ma trận không phân biệt được mọi bện. Có đồng cấu nào phân biệt được không? Artin đã tìm ra một đồng cấu như thế, với một nhóm tự do thay cho mặt phẳng.

::: proposition prop:brcr-artin-action (Tác động của Artin)
Cho $F_n$ là nhóm tự do trên $x_1, \dots, x_n$. Có đúng một tác động của $B_n$ lên $F_n$ bằng các tự đẳng cấu sao cho
$$ s_i \cdot x_i = x_{i + 1} , \qquad s_i \cdot x_{i + 1} = x_{i + 1}^{-1} x_i x_{i + 1} , \qquad s_i \cdot x_j = x_j \quad (j \neq i, \ i + 1) . $$ {#eq:brcr-artin}

1. Mỗi bện $b$ giữ yên $X = x_1 x_2 \cdots x_n$, và $b \cdot x_i$ là một phần tử liên hợp của $x_{\pi(b)(i)}$.
2. Vòng xoắn đầy đủ tác động bằng $c^n \cdot x = X^{-1} x X$.
:::

::: proof
Các công thức @eq:brcr-artin xác định một đồng cấu $F_n \to F_n$. Đồng cấu với $x_i \mapsto x_i x_{i + 1} x_i^{-1}$ và $x_{i + 1} \mapsto x_i$ là nghịch đảo của nó. Vậy $s_i$ tác động bằng một tự đẳng cấu. Nó giữ yên $X$, vì $s_i \cdot (x_i x_{i + 1}) = x_{i + 1} x_{i + 1}^{-1} x_i x_{i + 1} = x_i x_{i + 1}$.

Ta kiểm tra các quan hệ. Nếu $\lvert i - j \rvert \ge 2$ thì $s_i$ và $s_j$ làm thay đổi những phần tử sinh khác nhau và chúng giao hoán. Với quan hệ còn lại, ta lấy $i = 1$ và $n = 3$, vì các phần tử sinh khác được giữ yên. Ta áp dụng chữ cuối cùng trước:
$$ \begin{aligned} s_1 s_2 s_1 &\colon & x_1 &\mapsto x_2 \mapsto x_3 \mapsto x_3 , & x_2 &\mapsto x_2^{-1} x_1 x_2 \mapsto x_3^{-1} x_1 x_3 \mapsto x_3^{-1} x_2 x_3 , \\ s_2 s_1 s_2 &\colon & x_1 &\mapsto x_1 \mapsto x_2 \mapsto x_3 , & x_2 &\mapsto x_3 \mapsto x_3 \mapsto x_3^{-1} x_2 x_3 . \end{aligned} $$
Hai vế khớp nhau trên $x_1$ và $x_2$, và chúng giữ yên $x_1 x_2 x_3$. Vậy chúng cũng khớp nhau trên $x_3$. Theo @thm:pres-dyck, ta có một đồng cấu từ $B_n$ tới nhóm các tự đẳng cấu của $F_n$.

1. Cả hai khẳng định đúng cho $s_i$ và $s_i^{-1}$, và chúng truyền sang các tích, vì $\pi(ab) = \pi(a) \circ \pi(b)$.

2. Với $j < n$, các chữ $s_{n - 1}, \dots, s_{j + 1}$ giữ yên $x_j$, sau đó $s_j$ gửi nó tới $x_{j + 1}$, và các chữ $s_{j - 1}, \dots, s_1$ giữ yên $x_{j + 1}$. Vậy $c \cdot x_j = x_{j + 1}$. Vì $x_n = (x_1 \cdots x_{n - 1})^{-1} X$ và $c$ giữ yên $X$, ta được $c \cdot x_n = (x_2 \cdots x_n)^{-1} X = X^{-1} x_1 X$. Bây giờ ta áp dụng $c$ cho $x_j$ nhiều lần liên tiếp. Sau $n - j$ bước ta có $x_n$, sau một bước nữa ta có $X^{-1} x_1 X$, và sau $j - 1$ bước nữa ta có $X^{-1} x_j X$.
:::

Các công thức này đến từ một hình. Hãy nhìn từ trên xuống mặt phẳng, và xem các sợi là những điểm chuyển động. Cho $x_i$ là một vòng dây đi quanh điểm $i$. Khi hai điểm đổi chỗ, chúng đẩy các vòng dây đi theo, như trong @fig:brcr-artin-action.

::: figure fig:brcr-artin-action {fig=f14-brcr-artin-action width=0.95}
Tác động của $s_1$ lên ba vòng dây, nhìn từ trên xuống. Bên trái: các vòng $x_1$, $x_2$, $x_3$ quanh ba điểm, bắt đầu ở một điểm gốc phía dưới. Các mũi tên cho thấy phép đổi chỗ các điểm 1 và 2. Điểm đến từ bên trái đi qua phía trước, ở phía của điểm gốc. Bên phải: các vòng sau khi đổi chỗ. Vòng $x_1$ bây giờ đi quanh vị trí thứ hai. Vòng $x_2$ đi quanh vị trí thứ nhất, nhưng trước đó nó đi vòng phía sau vị trí thứ hai, nên theo các vòng cũ nó là $x_2^{-1} x_1 x_2$.
:::

Artin chứng minh rằng tác động này là trung thành: nếu $b \cdot x = x$ với mọi $x \in F_n$ thì $b = 1$ [@artin1925], với một chứng minh chặt chẽ trong [@artin1947]. Một chứng minh khác có trong Chương 1 của [@kasselturaev2008]. Ta phát biểu kết quả này mà không chứng minh và không dùng nó về sau. Nó cho một phương pháp so sánh hai bện: áp dụng cả hai cho $x_1, \dots, x_n$ và so sánh các từ rút gọn, vốn là duy nhất (@thm:pres-reduced-unique). Gói Go `examples/F14/braids` làm việc này.

::: check chk:brcr-braid-group
1. Tìm $\pi(s_1 s_2)$. Sợi nào của $s_1 s_2$ không nằm phía trước sợi nào khác?
2. Tính $s_1^2 \cdot x_1$ và $s_1^2 \cdot x_2$.
3. Những bện $b \in B_2$ nào thỏa $b \cdot x_1 = x_1$?
:::
