---
title: "Các cây trò chơi"
source: content/C21-game-theory/05-extensive-games/02-exgm-trees.md
source_hash: "100bdf00"
translator: agent
reviewed_by: ""
---

Một cây trò chơi liệt kê mọi cách mà ván có thể diễn ra. Ta mô tả cây bằng các đường đi của nó: một đường đi từ gốc là một dãy các nước đi, và một nút là đường đi dẫn đến nó. Cách chọn này tránh được việc vẽ, và làm cho các trò chơi có thể kéo dài mãi mãi không khó hơn các trò chơi hữu hạn.

Với một dãy $h = (a_1, \dots, a_k)$ và một nước đi $a$, ta viết $(h, a) = (a_1, \dots, a_k, a)$. Một *tiền tố* của $h$ là một dãy $(a_1, \dots, a_j)$ với $j \le k$, và với một dãy vô hạn, các tiền tố là các đoạn đầu hữu hạn của nó. Dãy rỗng là $\varnothing$.

::: definition def:exgm-extensive-game (Trò chơi dạng mở rộng thông tin hoàn hảo) {lean="none: không dự định nối với Lean"}
Một **trò chơi dạng mở rộng** thông tin hoàn hảo $\Gamma$ gồm các dữ liệu sau.

1. Một tập hữu hạn $N = \{ 1, \dots, n \}$ các người chơi.
2. Một tập $H$ các dãy hữu hạn hoặc vô hạn, gọi là các *lịch sử*, sao cho $\varnothing \in H$, mỗi tiền tố của một lịch sử là một lịch sử, và một dãy vô hạn có mọi tiền tố hữu hạn nằm trong $H$ thì nằm trong $H$. Một lịch sử $h$ là một **lịch sử kết thúc** nếu nó vô hạn, hoặc nếu nó hữu hạn và không có $(h, a)$ nào nằm trong $H$. Ta viết $Z$ cho tập các lịch sử kết thúc, và $A(h) = \{ a : (h, a) \in H \}$ cho tập các *nước đi* tại một lịch sử $h \notin Z$.
3. Một *hàm người chơi* $P \colon H \setminus Z \to N \cup \{ c \}$. Người chơi $P(h)$ đi sau $h$, và $c$ chỉ *may rủi*.
4. Với mỗi $h$ có $P(h) = c$, một tập hữu hạn $A(h)$ và các xác suất $p_c(a \mid h) > 0$ với $a \in A(h)$ có tổng bằng $1$.
5. Với mỗi người chơi $i$, một hàm lợi ích $u_i \colon Z \to \mathbb{R}$.

Trò chơi là *hữu hạn* nếu $H$ hữu hạn. Khi $\Gamma$ có các nước đi may rủi, ta giả sử $\Gamma$ hữu hạn. Một **trò chơi thông tin hoàn hảo** là một trò chơi loại này: người chơi đi sau $h$ biết $h$.
:::

Các lịch sử tạo thành một [[rooted-tree|cây có gốc]] với gốc $\varnothing$, trong đó $(h, a)$ là một con của $h$. Các lá của một cây hữu hạn là các lịch sử kết thúc. Trong một trò chơi hữu hạn, *độ cao* của một lịch sử $h$ là số $m$ lớn nhất sao cho một $(h, a_1, \dots, a_m)$ nào đó nằm trong $H$; các lịch sử kết thúc có độ cao $0$. Trong trò chơi gia nhập, $H = \{ \varnothing, (\mathrm{Out}), (\mathrm{In}), (\mathrm{In}, F), (\mathrm{In}, A) \}$, $P(\varnothing)$ là người gia nhập và $P((\mathrm{In}))$ là người đương nhiệm.

## Các chiến lược và dạng chiến lược

Đặt $H_i = \{ h \in H \setminus Z : P(h) = i \}$ là tập các lịch sử mà sau đó người chơi $i$ đi.

Một *chiến lược thuần* của người chơi $i$ là một hàm $s_i$ trên $H_i$ với $s_i(h) \in A(h)$ với mỗi $h \in H_i$. Ta viết $S_i$ cho tập các chiến lược thuần, $S = S_1 \times \dots \times S_n$, và $s = (s_1, \dots, s_n)$ cho một bộ chiến lược.

Một chiến lược nói người chơi làm gì sau mọi lịch sử mà cô đi, kể cả sau các lịch sử mà chính các nước đi trước đó của cô loại trừ. Điều này nhiều hơn một kế hoạch cho ván thực sự diễn ra, và ta cần nó: để thử xem một nước đi có tốt không, ta phải biết mọi người sẽ làm gì sau đó.

Một bộ chiến lược $s$ cùng với các nước đi may rủi cho mỗi lịch sử kết thúc một xác suất. Một lịch sử $z \in Z$ *phù hợp* với $s$ nếu $s_i(h)$ là nước đi tiếp theo của $z$ sau mỗi tiền tố $h \in H_i$ của $z$, với mọi $i$. Đặt $p_c(z)$ là tích của các số $p_c(a \mid h)$ trên các nước đi may rủi $a$ dọc theo $z$, với $p_c(z) = 1$ nếu không có nước đi nào như vậy. Khi đó $z$ có xác suất
$$ \mathbb{P}_s(z) = p_c(z) \ \text{nếu $z$ phù hợp với $s$}, \qquad \mathbb{P}_s(z) = 0 \ \text{trong các trường hợp khác}. $$
Các số này có tổng bằng $1$. Khi không có nước đi may rủi, có đúng một $z$ phù hợp với $s$: bắt đầu tại $\varnothing$ và đi theo các nước đi mà $s$ cho. Khi có các nước đi may rủi, đi theo $s$ tại các nước đi của các người chơi và rẽ nhánh tại các nước đi của may rủi. Lợi ích kỳ vọng của người chơi $i$ là
$$ U_i(s) = \sum_{z \in Z} \mathbb{P}_s(z) \, u_i(z) . $$ {#eq:exgm-expected-payoff}

*Dạng chiến lược* của $\Gamma$ là trò chơi $G(\Gamma)$ với các người chơi $N$, các tập chiến lược $S_i$ và các lợi ích $U_i$, như trong @def:sgam-strategic-game. Một *cân bằng Nash* của $\Gamma$ là một cân bằng Nash của $G(\Gamma)$ (@def:sgam-nash-equilibrium). Nếu $\Gamma$ hữu hạn thì $G(\Gamma)$ cũng vậy, và các chiến lược hỗn hợp của $\Gamma$ là các chiến lược hỗn hợp của $G(\Gamma)$ (@def:sgam-mixed-extension).

::: proposition prop:exgm-strategic-form (Cỡ của dạng chiến lược) {lean="none: không dự định nối với Lean"}
Cho $\Gamma$ là một trò chơi thông tin hoàn hảo hữu hạn. Khi đó với mỗi người chơi $i$
$$ |S_i| = \prod_{h \in H_i} |A(h)| . $$
:::

::: proof
Một chiến lược thuần chọn một phần tử của $A(h)$ với mỗi $h \in H_i$, một cách độc lập, nên $S_i$ là tích của các tập $A(h)$ trên $h \in H_i$. Một tích các tập hữu hạn có cỡ là tích các cỡ của chúng.
:::

Vậy dạng chiến lược tăng nhanh. Một người chơi đi tại $k$ lịch sử, mỗi lịch sử có hai nước đi, có $2^k$ chiến lược thuần, dù cô chỉ có $2 k$ cạnh trên cây. Hơn nữa, nhiều chiến lược trong số này là bản sao của nhau: hai chiến lược chỉ khác nhau sau các lịch sử mà chính các nước đi của người chơi loại trừ thì cho cùng $\mathbb{P}_s$ trước mọi bộ chiến lược của những người khác.

::: example ex:exgm-depth-three (Một trò chơi ba nước đi)
Trong @fig:exgm-backward, người chơi 1 chọn $L$ hoặc $R$. Sau $L$, người chơi 2 chọn $a$, với các lợi ích $(2, 1)$, hoặc $b$, với $(0, 0)$. Sau $R$, người chơi 2 chọn $c$, với $(1, 3)$, hoặc $d$. Sau $(R, d)$, người chơi 1 chọn $x$, với $(3, 1)$, hoặc $y$, với $(0, 2)$.

Người chơi 1 đi tại $\varnothing$ và tại $(R, d)$, nên theo @prop:exgm-strategic-form cô có $2 \cdot 2 = 4$ chiến lược thuần, mà ta viết là $L x$, $L y$, $R x$ và $R y$. Người chơi 2 đi tại $(L)$ và tại $(R)$, và bốn chiến lược $a c$, $a d$, $b c$ và $b d$ của anh cho nước đi sau $L$ trước. Các chiến lược $L x$ và $L y$ chỉ khác nhau tại $(R, d)$, lịch sử mà $L$ loại trừ, nên chúng cho cùng kết cục trước mỗi chiến lược của người chơi 2.

Bộ chiến lược $(R x, b c)$ dẫn đến $(R, c)$ với các lợi ích $(1, 3)$. Nó là một cân bằng Nash của dạng chiến lược. Trước $b c$, các chiến lược của người chơi 1 cho $0$, $0$, $1$ và $1$, nên $R x$ là một phản ứng tốt nhất. Trước $R x$, các chiến lược của người chơi 2 cho $3$, $1$, $3$ và $1$, nên $b c$ là một phản ứng tốt nhất. Nhưng nước đi $b$ lại là một lời đe dọa mà người chơi 2 sẽ không thực hiện: sau $L$, anh nhận $1$ với $a$ và $0$ với $b$.
:::

::: figure fig:exgm-backward {fig=c21-exgm-backward width=0.65}
Trò chơi của @ex:exgm-depth-three. Mỗi nút cho thấy giá trị quy nạp lùi của nó. Các cạnh đậm cho các chiến lược $L x$ và $a c$, và ván đi theo $L$ và $a$ đến các lợi ích $(2, 1)$.
:::

## Các trò chơi vô hạn

Trong một trò chơi vô hạn, các chiến lược là các hàm trên các tập vô hạn, và các lịch sử kết thúc có thể vô hạn. Trong trò chơi mặc cả của @sec:exgm-bargaining, các người chơi lần lượt đưa ra các đề nghị, lịch sử là danh sách các đề nghị và các câu trả lời cho đến lúc đó, và một lịch sử vô hạn có nghĩa là họ không bao giờ đồng ý. Mỗi lịch sử mà sau đó một người chơi đưa ra một đề nghị có vô hạn con, mỗi con ứng với một đề nghị trong $[0, 1]$. Không có gì trong các định nghĩa trên cần tính hữu hạn, trừ các tổng trên các nước đi may rủi. Các trò chơi vô hạn trong phần chính của chương không có nước đi may rủi; @exr:exgm-breakdown nói cách xử lý một trò chơi vô hạn có các nước đi may rủi.

::: check chk:exgm-trees
1. Trong trò chơi gia nhập, liệt kê $Z$ và các tập $H_i$, và đếm các chiến lược thuần bằng @prop:exgm-strategic-form.
2. Một trò chơi có ba vòng. Trong mỗi vòng, người chơi 1 nói "trái" hoặc "phải", rồi người chơi 2, người đã nghe mọi lời trước đó, nói "trái" hoặc "phải". Mỗi người chơi có bao nhiêu chiến lược thuần?
:::
