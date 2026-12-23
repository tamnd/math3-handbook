---
title: Định lý Rice
source: content/F5-computability/07-reductions/03-rice-theorem.md
source_hash: "c32262af"
translator: agent
reviewed_by: ""
---

Các tập của @sec:rice-programs hỏi về hàm mà một chương trình tính, chứ không hỏi về văn bản của nó. Những tập như vậy có một cái tên, và **định lý Rice** nói rằng không tập nào trong số đó quyết định được, trừ hai tập tầm thường.

::: definition def:rice-index-set (Tập chỉ số)
Một tập $A \subseteq \mathbb{N}$ là một **tập chỉ số** nếu với mọi $a$ và $b$, $a \in A$ và $\varphi_a = \varphi_b$ kéo theo $b \in A$. Một cách tương đương, $A = \{ e : \varphi_e \in \mathcal{C} \}$ với một tập $\mathcal{C}$ gồm các hàm bộ phận tính được một đối số. Tập chỉ số là *tầm thường* nếu nó là $\emptyset$ hoặc $\mathbb{N}$.
:::

::: lean def:rice-index-set
:::

$\mathrm{Tot}$, $E$ và $\{ e : \varphi_e(0) \downarrow \}$ là các tập chỉ số. Tập các chương trình có nhiều nhất $10$ lệnh không phải là tập chỉ số: theo bổ đề độn (@prop:halt-padding), một chương trình có $10$ lệnh có cùng hàm với một chương trình có $11$ lệnh.

::: theorem thm:rice-rice (Định lý Rice)
Một tập chỉ số quyết định được chỉ khi nó tầm thường. Chính xác hơn, nếu $A$ là một tập chỉ số với $\emptyset \ne A \ne \mathbb{N}$ thì $K \le_1 A$ hoặc $K \le_1 \mathbb{N} \setminus A$.
:::

::: proof
Cho $u$ là một chỉ số của hàm không xác định ở đâu cả, chẳng hạn chương trình $\mathrm{dec}(0, 1)$, nên $u = 22$. Trước hết giả sử $u \notin A$. Vì $A \neq \emptyset$ nên có một $a \in A$. Cho $P_c$ là chương trình hai đầu vào mà, trên $(x, y)$, chạy $\Phi(x, x)$ rồi trả về $\Phi(a, y)$, và đặt $h(x) = s^1_1(c, x)$. Với mọi $y$,
$$ \varphi_{h(x)}(y) \simeq \begin{cases} \varphi_a(y) & \text{if } x \in K, \\ \text{undefined} & \text{if } x \notin K. \end{cases} $$
Vậy $\varphi_{h(x)} = \varphi_a$ nếu $x \in K$, và $\varphi_{h(x)} = \varphi_u$ nếu $x \notin K$. Vì $A$ là một tập chỉ số với $a \in A$ và $u \notin A$, điều này cho $x \in K \iff h(x) \in A$. Hàm $h$ toàn phần, tính được và là đơn ánh, giống như $g$, nên $K \le_1 A$.

Nếu $u \in A$ thì $u \notin \mathbb{N} \setminus A$. Phần bù cũng là một tập chỉ số, và nó khác rỗng vì $A \neq \mathbb{N}$. Áp dụng trường hợp thứ nhất cho nó ta được $K \le_1 \mathbb{N} \setminus A$.

Trong cả hai trường hợp, @prop:rice-transitive và @prop:rice-down cho thấy $A$ không quyết định được, vì $K$ không quyết định được.
:::

::: lean thm:rice-rice
:::

@fig:rice-rice vẽ hai chương trình. Chứng minh không dùng gì về $A$ ngoài một chỉ số ở bên trong và một chỉ số ở bên ngoài, nên nó giải quyết mọi câu hỏi về hàm cùng một lúc. $\varphi_e$ có toàn phần không, có là hằng không, có miền xác định hữu hạn không, có nhận giá trị $7$ không, có là một đa thức không, hay có bằng một hàm cho trước không: không câu hỏi nào trong số đó quyết định được từ $e$.

::: figure fig:rice-rice {fig=f5-rice-rice width=0.9}
Chương trình $P_{h(x)}$ trong chứng minh định lý Rice, với $u \notin A$ và $a \in A$. Trước hết nó chạy $P_x$ trên $x$. Nếu lần chạy đó dừng, $P_{h(x)}$ tiếp tục tính $\varphi_a$, một phần tử của $A$; nếu không, nó không tính gì cả, giống như $P_u$. Một bộ quyết định cho $A$ sẽ phân biệt được hai trường hợp.
:::

## Điều định lý không nói

Định lý Rice chỉ nói về các tập chỉ số. Các câu hỏi về văn bản của một chương trình hoặc về thời gian chạy của nó thường quyết định được. $P_e$ có nhiều nhất $10$ lệnh không, nó có dùng thanh ghi $R_5$ không, và nó có dừng trên $0$ trong vòng $100$ bước không đều là những câu hỏi quyết định được. Hai câu hỏi đầu đọc chương trình, và câu hỏi thứ ba chạy nó $100$ bước.

Định lý cũng không nói rằng mọi tập chỉ số không tầm thường đều khó đúng bằng $K$ và không khó hơn. $\mathrm{Tot}$ khó hơn, như Chương 8 chỉ ra, và Chương 10 xếp những tập như vậy vào một hệ phân cấp. Định lý cũng không áp dụng cho từng chương trình một: với mỗi $e$ cố định, câu hỏi $e \in A$ hay không có một câu trả lời, và tập $\{ e \}$ quyết định được. Tính không quyết định được là một sự kiện về một họ câu hỏi.

Mathlib chứng minh định lý cho các mã của nó là `ComputablePred.rice`. Dạng `ComputablePred.rice₂` của nó đọc là: một tập mã $C$ quyết định được và tôn trọng sự bằng nhau của các hàm được tính thì hoặc chứa mọi mã hoặc không chứa mã nào. @exr:rice-lean dùng nó trong Lean.

::: check chk:rice-theorem
1. $\{ e : \varphi_e(3) = 3 \}$ có quyết định được không? Còn $\{ e : P_e \text{ halts on } 3 \text{ within } 3 \text{ steps} \}$ thì sao?
2. Trong chứng minh, $P_{h(x)}$ tính gì khi $x \in K$ và $a = 0$?
3. Cho $A = \{ e : W_e \text{ is finite} \}$. Trường hợp nào trong hai trường hợp của chứng minh được áp dụng?
:::
