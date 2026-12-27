---
title: "Định lý không điểm"
source: content/F8-model-theory/05-algebraically-closed-fields/04-acfm-nullstellensatz.md
source_hash: "81543610"
translator: agent
reviewed_by: ""
---

Định lý không điểm Hilbert nói rằng một hệ phương trình đa thức trên một trường đóng đại số luôn có nghiệm, trừ khi đại số ngăn cản điều đó. A7 chứng minh định lý này bằng đại số giao hoán (@thm:nlst-weak và @thm:nlst-strong). Ở đây ta đưa ra một chứng minh thứ hai bằng tính đầy đủ theo mô hình. Phần đại số mà chứng minh cần đến là định lý cơ sở Hilbert, sự tồn tại của các iđêan tối đại và sự tồn tại của các bao đóng đại số.

Với một iđêan $I$ của $K[x] = K[x_1, \dots, x_n]$, đặt $Z(I) = \{ a \in K^n : f(a) = 0 \text{ với mọi } f \in I \}$, đây là tập không điểm của $I$.

::: theorem thm:acfm-nullstellensatz (Định lý không điểm)
Cho $K$ là một trường đóng đại số, và cho $I$ là một iđêan của $K[x_1, \dots, x_n]$.

1. Nếu $I \neq K[x]$, thì $Z(I)$ không rỗng.
2. Nếu $f \in K[x]$ bằng $0$ tại mỗi điểm của $Z(I)$, thì $f^m \in I$ với một số $m \geq 1$ nào đó.
:::

Ý tưởng của phần 1 nằm trong @fig:acfm-nullstellensatz. Thương theo một iđêan tối đại là một trường, và trong trường ấy các lớp của các biến lập thành một không điểm. Trường ấy nằm trong một trường đóng đại số $L$, và tính đầy đủ theo mô hình đưa không điểm này xuống $K$.

::: figure fig:acfm-nullstellensatz {fig=f8-acfm-nullstellensatz width=0.95}
Chứng minh của phần 1. Trường $K$ nằm trong $K[x] / \mathfrak{m}$, và trường này nằm trong một bao đóng đại số $L$. Điểm $\xi$ gồm các lớp của các biến là một không điểm của $I$ trong $L^n$. Câu “tồn tại một không điểm chung” có tham số trong $K$, và đi từ $L$ xuống $K$. Hình vẽ bỏ qua cỡ của $L$, vì ở giai đoạn này của chứng minh $L$ có thể lớn hơn $K$.
:::

::: proof
1. Theo @prop:rquo-maximal-exists, $I$ nằm trong một iđêan tối đại $\mathfrak{m}$. Theo @thm:rquo-prime-maximal, $L_0 = K[x] / \mathfrak{m}$ là một trường. Ánh xạ $a \mapsto a + \mathfrak{m}$ từ $K$ vào $L_0$ là một đồng cấu vành, và hạt nhân của ánh xạ này là một iđêan của trường $K$ không chứa $1$, nên hạt nhân bằng $0$. Ta đồng nhất $K$ với ảnh của nó. Gọi $L$ là một bao đóng đại số của $L_0$ (@thm:aclo-existence). Khi đó $K \subseteq L$ là hai trường đóng đại số, nên $K \preccurlyeq L$ theo @cor:acfm-complete.

Theo @cor:noeth-polynomials, $I = (f_1, \dots, f_r)$ với các đa thức $f_i$ nào đó. Đặt $\xi = (x_1 + \mathfrak{m}, \dots, x_n + \mathfrak{m}) \in L^n$. Ánh xạ $K[x] \to L_0$ là một đồng cấu vành giữ cố định $K$, nên $f_i(\xi) = f_i + \mathfrak{m} = 0$, vì $f_i \in \mathfrak{m}$. Vậy $L$ thỏa mãn
$$ \exists x_1 \cdots \exists x_n \, (f_1(x) = 0 \wedge \dots \wedge f_r(x) = 0) , $$
một công thức có tham số trong $K$ là các hệ số của các $f_i$. Vì $K \preccurlyeq L$, công thức này đúng trong $K$. Một không điểm chung $a \in K^n$ của các $f_i$ là một không điểm của mỗi phần tử $\sum_i h_i f_i$ của $I$.

2. Nếu $f = 0$, ta lấy $m = 1$. Giả sử $f \neq 0$. Trong $K[x, t]$ gọi $J$ là iđêan sinh bởi $f_1, \dots, f_r$ và $1 - t f$. Iđêan này không có không điểm nào trong $K^{n + 1}$: tại một điểm $(a, s)$ mà mọi $f_i(a) = 0$, ta có $f(a) = 0$, nên $1 - s f(a) = 1$. Theo phần 1 với $n + 1$ biến, $J = K[x, t]$, nên
$$ 1 = g_1 f_1 + \dots + g_r f_r + g_0 \, (1 - t f) \quad \text{với } g_i \in K[x, t] . $$
Thay $t = 1 / f$ trong trường các hàm hữu tỉ $K(x)$. Phép thay này là một đồng cấu vành $K[x, t] \to K(x)$ giữ cố định $K[x]$, và đưa $1 - tf$ đến $0$. Lấy $m \geq 1$ lớn hơn hoặc bằng bậc theo $t$ của mỗi $g_i$. Khi đó $f^m g_i(x, 1/f)$ là một đa thức $h_i \in K[x]$, và $f^m = h_1 f_1 + \dots + h_r f_r$. Đẳng thức này đúng trong $K(x)$, nên đúng trong vành con $K[x]$, và $f^m \in I$.
:::

Bước dùng biến mới $t$ là thủ thuật Rabinowitsch. A7 phát biểu thủ thuật này cho một trường bất kỳ trong @lem:nlst-rabinowitsch.

Chứng minh của phần 1 không chỉ ra rằng $L_0$ đại số trên $K$. Khẳng định ấy là bổ đề Zariski, và A7 cần đến bổ đề này. Ở đây ta không cần biết không điểm $\xi$ nằm ở đâu, vì tính đầy đủ theo mô hình chuyển câu chứ không chuyển điểm. Cái giá phải trả là công việc của Mục 5.2. Khi định lý đã được chứng minh, ta suy ra $L_0 = K$. Nếu $a \in K^n$ là một không điểm của $\mathfrak{m}$, thì $\mathfrak{m}$ nằm trong iđêan thực sự gồm các đa thức bằng $0$ tại $a$. Vậy hai iđêan này bằng nhau, và mỗi lớp $x_i + \mathfrak{m}$ là $a_i + \mathfrak{m}$.

::: example ex:acfm-nullstellensatz (Hai giả thiết mà định lý cần)
1. Trong $\mathbb{R}[x]$ iđêan $(x^2 + 1)$ là tối đại và không có không điểm nào trong $\mathbb{R}$. Trường $L_0$ là một bản sao của $\mathbb{C}$, trong đó lớp của $x$ là một không điểm. Bước không thực hiện được là $\mathbb{R} \preccurlyeq \mathbb{C}$: câu $\exists x \, (x^2 + 1 = 0)$ phân biệt hai trường này.
2. Trong $K[x]$ cho $I = (x^2)$ và $f = x$. Khi đó $Z(I) = \{0\}$, và $f$ bằng $0$ tại điểm ấy. Nhưng $f \notin I$, còn $f^2 \in I$. Vậy lũy thừa trong phần 2 là cần thiết.
:::

Các tập $Z(I)$ là các tập đóng của tôpô Zariski trong A7, và các iđêan thỏa mãn $f^m \in I \Rightarrow f \in I$ là các iđêan căn. Theo cách nói này, phần 2 nói rằng $I \mapsto Z(I)$ là một song ánh từ tập các iđêan căn lên tập các tập đóng. Ta không dùng lại cách nói này, nhưng Mục 5.9 dùng chính phần 2.

::: check chk:acfm-nullstellensatz
1. Chứng minh của phần 1 dùng giả thiết $K$ đóng đại số ở chỗ nào? Chứng minh ấy dùng tính chất $L$ đóng đại số ở chỗ nào?
2. Cho $I = (x^2, y^2)$ trong $K[x, y]$ và $f = x + y$. Tìm $m$ nhỏ nhất sao cho $f^m \in I$. Câu trả lời có phụ thuộc vào đặc số của $K$ không?
3. Dùng phần 1 để chỉ ra rằng mỗi iđêan tối đại của $\mathbb{C}[x, y]$ là iđêan gồm các đa thức bằng $0$ tại một điểm $(a, b)$.
:::
