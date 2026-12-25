---
title: "Trò chơi"
source: content/D14-computational-complexity/03-space-complexity/07-spcx-games.md
source_hash: "68add64d"
translator: agent
reviewed_by: ""
---

Một công thức có lượng từ là một trò chơi. Hai người chơi E và A gán giá trị cho các biến, theo thứ tự $x_1, x_2, \dots, x_n$. Người chơi E chọn giá trị của mỗi biến đi với $\exists$, và A chọn giá trị của mỗi biến đi với $\forall$. Cuối cùng, E thắng nếu $\varphi$ đúng, và A thắng nếu $\varphi$ sai.

Một người chơi *có chiến lược thắng* nếu người đó có thể thắng với mọi nước đi của người kia. Người chơi E có chiến lược thắng khi và chỉ khi công thức đúng. Với $n = 0$, đây chính là luật chơi. Với $\exists x_1$, người chơi E có thể thắng khi và chỉ khi có một giá trị của $x_1$ để lại một trò chơi mà E có thể thắng. Với $\forall x_1$, cả hai giá trị đều phải để lại một trò chơi như vậy. Vậy khẳng định được suy ra bằng quy nạp theo $n$. Trong mọi trường hợp còn lại, A có chiến lược thắng.

Trong $\forall x \, \exists y \, (x \neq y)$, người chơi A đi trước, rồi E đáp lại bằng giá trị kia và thắng. Trong $\exists y \, \forall x \, (x \neq y)$, người chơi E phải đi trước, và khi đó A thắng với $x = y$.

Vậy câu hỏi ai có thể thắng trong một trò chơi như thế là PSPACE-đầy đủ, theo @thm:spcx-tqbf.

## Trò chơi địa danh

Trong một trò chơi của trẻ em, một người chơi nói tên của một địa danh. Tên tiếp theo phải bắt đầu bằng chữ cái cuối cùng của tên trước đó: Hà Nội, Istanbul, London, Nairobi. Không tên nào được dùng hai lần. Người chơi đầu tiên không tìm được tên nào sẽ thua.

::: definition def:spcx-geography (Trò chơi địa danh tổng quát) {lean="none: Mathlib chưa có trò chơi như vậy"}
Cho $G$ là một đồ thị có hướng hữu hạn và $s$ là một đỉnh. Một quân cờ đứng ở $s$, và $s$ là một đỉnh *đã tới*. Hai người chơi, I và II, lần lượt đi, và I đi trước. Một nước đi đưa quân cờ theo một cạnh tới một đỉnh chưa tới, và sau đó đỉnh này là một đỉnh đã tới. Người chơi không đi được sẽ thua. [[generalized-geography|**Trò chơi địa danh tổng quát**]] là tập mọi $\langle G, s \rangle$ mà I có chiến lược thắng.
:::

::: theorem thm:spcx-geography (Trò chơi địa danh là PSPACE-đầy đủ) {lean="none: Mathlib chưa có các lớp không gian"}
Trò chơi địa danh tổng quát là PSPACE-đầy đủ.
:::

Chứng minh biến một công thức thành một đồ thị, như trong @fig:spcx-geography. Với mỗi biến có một hình thoi, và việc chọn một bên là việc chọn một giá trị.

::: figure fig:spcx-geography {fig=d14-spcx-geography width=1}
Đồ thị của $\exists z \, \forall x \, \exists y \, (x \vee y) \wedge (\neg x \vee \neg y)$. Trong mỗi hình thoi, đường phía trên cho giá trị $1$ và đường phía dưới cho giá trị $0$. Ở một đỉnh trắng, I đi, và ở một đỉnh xám, II đi. Từ mỗi literal có một cạnh dẫn ngược về đỉnh ứng với việc literal đó đúng. Các cạnh đậm là một ván mà II lấy $x = 1$ và I đáp lại bằng $y = 0$.
:::

::: proof
*Bài toán thuộc $\mathrm{PSPACE}$.* Một máy dùng đệ quy để tìm xem người chơi đang tới lượt có chiến lược thắng hay không. Máy thử mỗi đỉnh mà quân cờ có thể đi tới. Với mỗi đỉnh như vậy, máy đặt cùng câu hỏi đó cho người chơi kia. Câu trả lời là “có” nếu có một nước đi mà sau đó người chơi kia không có chiến lược thắng. Một ván có số nước đi không vượt quá số đỉnh của $G$. Vậy máy giữ danh sách các đỉnh của ván hiện tại, và danh sách này không dài hơn đầu vào, sai khác một thừa số hằng.

*Đồ thị của một công thức.* Theo @cor:spcx-tqbf-cnf, ta xuất phát từ $\exists x_1 \, \forall x_2 \dots \exists x_n \, \varphi$ với $n$ lẻ và với các mệnh đề tuyển $K_1, \dots, K_r$ có từ một đến ba literal. Đồ thị có các đỉnh và các cạnh sau đây.

- Với mỗi biến $x_i$ có một *hình thoi*: các đỉnh $a_i, t_i, f_i, b_i$ và các cạnh $a_i \to t_i$, $a_i \to f_i$, $t_i \to b_i$, $f_i \to b_i$. Với $i < n$ có một cạnh $b_i \to a_{i+1}$.
- Có một đỉnh $c$ với cạnh $b_n \to c$, và với mỗi mệnh đề tuyển $K_j$ có một đỉnh $c_j$ với cạnh $c \to c_j$.
- Với mỗi literal trong mỗi mệnh đề tuyển $K_j$ có một đỉnh riêng $\ell$, với cạnh $c_j \to \ell$. Nếu literal đó là $x_i$ thì có một cạnh $\ell \to t_i$. Nếu literal đó là $\neg x_i$ thì có một cạnh $\ell \to f_i$.

Đỉnh xuất phát là $s = a_1$. Không có hai cạnh nào có cùng đỉnh đầu và cùng đỉnh cuối, vì mỗi literal trong mỗi mệnh đề tuyển có đỉnh riêng.

*Tới lượt ai?* Từ $a_i$ tới $a_{i+1}$ có ba cạnh. Vậy I đi ở $a_1$, II đi ở $a_2$, I đi ở $a_3$, và cứ thế tiếp tục: I đi ở $a_i$ nếu $x_i$ có lượng từ $\exists$, và II đi ở $a_i$ nếu $x_i$ có lượng từ $\forall$. Ở $t_i$ và $f_i$ là lượt của người chơi kia, và người này chỉ có một nước đi, tới $b_i$. Ở $b_i$ lại tới lượt của người chơi đã đi ở $a_i$, và lại chỉ có một nước đi. Vì $n$ lẻ nên I đi ở $a_n$ và $b_n$, và II đi ở $c$. Sau đó I đi ở mỗi $c_j$, và II đi ở mỗi literal $\ell$.

*Kết thúc của ván chơi.* Phần đầu của ván xác định các giá trị: đặt $x_i = 1$ nếu quân cờ đi qua $t_i$, và $x_i = 0$ nếu quân cờ đi qua $f_i$. Mọi đỉnh cho đến $c$ trong phần này đều là đỉnh mới, nên không ai thua trong phần này. Sau đó II chọn một mệnh đề tuyển $K_j$, và I chọn một literal $\ell$ của $K_j$. Giả sử $\ell$ là $x_i$. Trường hợp $\neg x_i$ cũng như vậy, với $f_i$ thay cho $t_i$.

- Nếu $\ell$ đúng thì $x_i = 1$, và $t_i$ là một đỉnh đã tới. Đây là đỉnh duy nhất mà một cạnh từ $\ell$ dẫn tới. Vậy II không đi được, và I thắng.
- Nếu $\ell$ sai thì $t_i$ là một đỉnh chưa tới, và II đi tới đỉnh này. Cạnh duy nhất từ $t_i$ dẫn tới $b_i$, một đỉnh đã tới. Vậy I không đi được, và II thắng.

Vậy sau khi các giá trị đã được xác định, I có thể thắng khi và chỉ khi mỗi mệnh đề tuyển có một literal đúng, nghĩa là $\varphi$ đúng. Theo phần đầu của mục này, I có chiến lược thắng khi và chỉ khi công thức đúng.

Đồ thị có không quá $4n + 1 + 4r$ đỉnh, và một máy viết đồ thị này trong thời gian đa thức.
:::

::: example ex:spcx-geography (Công thức với hai biến)
Để đưa $\forall x \, \exists y \, (x \neq y)$ về đúng dạng, ta đặt $\exists z$ lên trước, với một biến $z$ không xuất hiện trong mệnh đề tuyển nào. Hai mệnh đề tuyển là $x \vee y$ và $\neg x \vee \neg y$. Vậy đồ thị ở @fig:spcx-geography có $3$ hình thoi với $12$ đỉnh, rồi đỉnh $c$, hai mệnh đề tuyển và bốn literal, tổng cộng $19$ đỉnh. Đồ thị có $25$ cạnh.

Giả sử II chọn $x = 1$. Khi đó I chọn $y = 0$. Ở $c$, II có thể lấy mệnh đề tuyển $x \vee y$. Người chơi I lấy literal $x$, cạnh từ literal này dẫn tới đỉnh $t$ của $x$, một đỉnh đã tới, và II thua. Nếu II lấy $\neg x \vee \neg y$ thì I lấy $\neg y$. Một chương trình tìm kiếm qua mọi ván xác nhận rằng I có chiến lược thắng.
:::

Đối với các trò chơi trên bàn cờ, người ta xét các bàn cờ có $n \times n$ ô và hỏi ai có thể thắng từ một thế cờ cho trước. D. Lichtenstein và M. Sipser đã chứng minh rằng bài toán này là PSPACE-khó đối với cờ vây [@lichtensteinsipser1980]. Đối với cờ vua trên bàn cờ lớn, một ván có thể dài tới cỡ hàm mũ. A. S. Fraenkel và D. Lichtenstein đã chứng minh rằng bài toán là EXP-đầy đủ [@fraenkellichtenstein1981]. Vậy theo @cor:tihi-p-exp, không có thuật toán nào giải bài toán đó trong thời gian đa thức. Chúng tôi không chứng minh hai kết quả này.

::: check chk:spcx-games
1. Một đồ thị chỉ có các cạnh $s \to u$, $u \to v$ và $s \to v$. Ai thắng?
2. Trong chứng minh, điều gì bị hỏng nếu một literal $x_i$ trong $K_j$ cho một cạnh đi thẳng từ $c_j$ tới $t_i$?
3. Vì sao trong chứng minh, ở $c$ phải tới lượt đúng người chơi, và phần nào của dạng chuẩn bảo đảm điều đó?
:::
