---
title: Độc lập đại số
source: content/A5-galois-theory/11-algebraic-closure/04-aclo-independence.md
source_hash: "2ded3bcc"
translator: agent
reviewed_by: ""
---

Số $e$ siêu việt, và $e^2$ cũng vậy. Nhưng hai số này bị ràng buộc bởi phương trình $y = x^2$, nên gộp lại chúng không siêu việt hơn chính $e$. Mục này định nghĩa khái niệm đúng cho “nhiều phần tử siêu việt độc lập”. Nó sao chép khái niệm độc lập tuyến tính từ A1, với các phương trình đa thức thay cho các phương trình tuyến tính.

## Các phần tử độc lập

::: definition def:aclo-independent (Các phần tử độc lập đại số)
Cho $L/K$ là một mở rộng. Các phần tử $t_1, \dots, t_n \in L$ là **độc lập đại số** trên $K$ khi đa thức $f \in K[x_1, \dots, x_n]$ duy nhất với $f(t_1, \dots, t_n) = 0$ là $f = 0$. Nếu không, chúng phụ thuộc đại số. Một tập con $S \subseteq L$ độc lập đại số khi mọi danh sách hữu hạn các phần tử phân biệt của $S$ đều độc lập đại số.
:::

Một cách tương đương, đồng cấu $K[x_1, \dots, x_n] \to L$ với $x_i \mapsto t_i$ là đơn ánh. Khi đó nó là một đẳng cấu lên $K[t_1, \dots, t_n]$, và nó mở rộng thành một đẳng cấu giữa các trường các thương
$$ K(x_1, \dots, x_n) \cong K(t_1, \dots, t_n) . $$
Vậy các phần tử độc lập đại số hành xử đúng như các biến. Với một phần tử, độc lập đại số nghĩa là siêu việt, và đẳng cấu là @prop:fext-transcendental.

::: example ex:aclo-independent (Các phần tử độc lập và phụ thuộc)
1. Trong $K(x_1, \dots, x_n)$, các biến $x_1, \dots, x_n$ độc lập đại số trên $K$, theo định nghĩa của vành đa thức.
2. Trong $\mathbb{Q}(x)$, các phần tử $x$ và $x^2$ phụ thuộc đại số, vì $f = x_1^2 - x_2$ là một đa thức khác không với $f(x, x^2) = 0$. Cũng như vậy, $e$ và $e^2$ phụ thuộc trên $\mathbb{Q}$.
3. Cho $z = \sqrt{x^2 + y^2}$ trong một mở rộng của $\mathbb{Q}(x, y)$. Khi đó $x$, $y$ và $z$ phụ thuộc, vì $z^2 - x^2 - y^2 = 0$. Nhưng $x$ và $z$ độc lập, theo phép thử đi sau @lem:aclo-adjoin.
4. Các phần tử $x + y$ và $xy$ của $\mathbb{Q}(x, y)$ độc lập. Chúng là các hệ số của $(T - x)(T - y)$, và @exr:aclo-symmetric-independent chứng minh tính độc lập của chúng bằng cách so sánh các bậc siêu việt.
5. Trên $\mathbb{Q}$, mọi danh sách chứa một số đại số đều phụ thuộc: nếu $\alpha$ là một nghiệm của $m$ thì $f = m(x_i)$, với $x_i$ là biến ứng với $\alpha$, là một đa thức khác không triệt tiêu. Vậy $\sqrt 2$ và $\pi$ phụ thuộc.
:::

Người ta chưa biết $e$ và $\pi$ có độc lập đại số trên $\mathbb{Q}$ hay không. Người ta thậm chí chưa biết $e + \pi$ có vô tỉ hay không. Năm 1996, Nesterenko chứng minh $\pi$ và $e^\pi$ độc lập, nhưng những kết quả như vậy rất hiếm.

## Ghép thêm một phần tử

Đại số tuyến tính của A1 dựa trên một sự kiện: một danh sách vẫn độc lập khi ta thêm một vectơ nằm ngoài bao tuyến tính của nó. Điều tương tự đúng ở đây, với bao tuyến tính được thay bằng các phần tử đại số trên $K(S)$.

::: lemma lem:aclo-adjoin (Ghép thêm một phần tử siêu việt)
Cho $S \subseteq L$ độc lập đại số trên $K$, và cho $t \in L \setminus S$. Khi đó $S \cup \{t\}$ độc lập đại số trên $K$ đúng khi $t$ siêu việt trên $K(S)$.
:::

::: proof
Giả sử $t$ đại số trên $K(S)$, với $h(t) = 0$ cho một $h \in K(S)[x]$ khác không nào đó. Nhân $h$ với một mẫu số chung của các hệ số của nó. Các hệ số trở thành các phần tử của $K[S]$, là các đa thức theo hữu hạn phần tử $s_1, \dots, s_m \in S$, và $h$ vẫn khác không. Điều này cho một đa thức khác không $f(x_1, \dots, x_m, x)$ với $f(s_1, \dots, s_m, t) = 0$. Vậy $S \cup \{t\}$ phụ thuộc.

Ngược lại, giả sử $f(s_1, \dots, s_m, t) = 0$ với một $f$ khác không và các $s_i \in S$ phân biệt. Viết $f = \sum_j g_j(x_1, \dots, x_m)\,x^j$ với một $g_j \neq 0$ nào đó. Vì $S$ độc lập, $g_j(s_1, \dots, s_m) \neq 0$. Vậy $h = \sum_j g_j(s_1, \dots, s_m)\,x^j$ là một đa thức khác không trong $K(S)[x]$ với $h(t) = 0$. Vậy $t$ đại số trên $K(S)$.
:::

Bổ đề cho một phép thử xét từng phần tử một. Danh sách $x$, $x^2$ không qua được ở bước thứ hai, vì $x^2$ đại số trên $\mathbb{Q}(x)$. Danh sách $x$, $\sqrt{x^2 + y^2}$ của @ex:aclo-independent qua được: $\sqrt{x^2 + y^2}$ siêu việt trên $\mathbb{Q}(x)$, vì nếu không thì $y$ sẽ đại số trên $\mathbb{Q}(x)$.

## Bổ đề trao đổi

Trong A1, phép trao đổi Steinitz (xem phần thảo luận sau @thm:exchange) đổi một vectơ của một danh sách sinh lấy một vectơ mới. Dạng đại số của nó đổi một phần tử của $S$ lấy một phần tử mới $t$.

::: proposition prop:aclo-exchange (Bổ đề trao đổi)
Cho $S \subseteq L$, cho $s \in S$, và đặt $S' = S \setminus \{s\}$. Giả sử $t \in L$ đại số trên $K(S)$ và siêu việt trên $K(S')$. Khi đó $s$ đại số trên $K(S' \cup \{t\})$.
:::

::: proof
Vì $t$ đại số trên $K(S') (s)$, có một đa thức khác không $F(y, x)$ với hệ số trong $K(S')$ sao cho $F(s, t) = 0$. Khử mẫu của các hệ số là hàm hữu tỉ theo $s$, để $F$ là một đa thức theo $y$ và $x$ trên $K(S')$. Viết
$$ F(y, x) = \sum_i h_i(x)\,y^i , \qquad h_i \in K(S')[x] . $$
Nếu $F$ không chứa $y$ thì $F = h_0(x)$ sẽ là một đa thức khác không trên $K(S')$ với $h_0(t) = 0$, và $t$ sẽ đại số trên $K(S')$. Vậy có một $h_i$ với $i \geq 1$ khác không. Khi đó $h_i(t) \neq 0$, vì $t$ siêu việt trên $K(S')$. Vậy $F(y, t)$ là một đa thức khác không theo $y$ trên $K(S' \cup \{t\})$, và nó triệt tiêu tại $y = s$.
:::

@fig:aclo-exchange cho thấy một phép trao đổi thành công và một phép trao đổi thất bại.

::: figure fig:aclo-exchange {fig=a5-aclo-exchange width=0.95}
Bổ đề trao đổi trong $\mathbb{Q}(x, y)$ với $S = \{x, y\}$ và $t = x^2 + y^2$. Phần tử $t$ siêu việt trên $\mathbb{Q}(y)$, nên có thể đổi $x$ lấy $t$: $x$ là một nghiệm của $X^2 - (t - y^2)$ trên $\mathbb{Q}(y, t)$, và $\mathbb{Q}(x, y)$ đại số trên $\mathbb{Q}(t, y)$. Không thể đổi phần tử $y$ lấy $x + 1$, vì $x + 1$ đại số trên $\mathbb{Q}(x)$.
:::

Hai kết quả nói rằng “đại số trên $K(S)$” hành xử giống như “nằm trong bao tuyến tính của $S$”. Viết $\operatorname{cl}(S)$ cho tập các phần tử của $L$ đại số trên $K(S)$. Khi đó các điều sau đúng.

1. $S \subseteq \operatorname{cl}(S)$, và $S \subseteq T$ kéo theo $\operatorname{cl}(S) \subseteq \operatorname{cl}(T)$.
2. $\operatorname{cl}(\operatorname{cl}(S)) = \operatorname{cl}(S)$, theo @thm:fext-algebraic-tower.
3. Nếu $t \in \operatorname{cl}(S)$ thì $t \in \operatorname{cl}(S_0)$ với một $S_0 \subseteq S$ hữu hạn, vì một đa thức có hữu hạn hệ số.
4. Tính chất trao đổi của @prop:aclo-exchange.

Bao tuyến tính trong một không gian vectơ có cùng bốn tính chất này, và các chứng minh ở mục sau chỉ dùng chúng. Vì vậy mục sau có thể đi theo chứng minh rằng mọi cơ sở của một không gian vectơ có cùng số phần tử (@thm:dimension-well-defined) với cùng chiến lược.

::: check chk:aclo-independence
1. Chỉ ra rằng $x^2$ và $y^3$ độc lập đại số trong $\mathbb{Q}(x, y)$, còn $x^2$, $y^3$ và $xy$ thì không.
2. Dùng @lem:aclo-adjoin để chỉ ra rằng $x$, $y$, $x + y$ là một danh sách phụ thuộc trong $\mathbb{Q}(x, y)$, và tìm một đa thức khác không triệt tiêu trên nó.
3. Trong @prop:aclo-exchange, lấy $L = \mathbb{Q}(x, y)$, $S = \{x, y\}$, $s = y$ và $t = xy$. Kiểm tra các giả thiết, và tìm một đa thức trên $\mathbb{Q}(x, t)$ nhận $y$ làm nghiệm.
:::
