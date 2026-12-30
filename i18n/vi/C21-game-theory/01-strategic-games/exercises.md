---
title: "Bài tập"
source: content/C21-game-theory/01-strategic-games/exercises.md
source_hash: "8c8bf421"
translator: agent
reviewed_by: ""
---

::: exercise exr:sgam-chicken {level=1}
Trong trò chơi con gà, hai người lái xe lao vào nhau, và mỗi người có thể rẽ tránh, $S$, hoặc đi tiếp, $G$. Các lợi ích là $(6, 6)$ tại $(S, S)$, $(2, 7)$ tại $(S, G)$, $(7, 2)$ tại $(G, S)$ và $(0, 0)$ tại $(G, G)$. Tìm mọi cân bằng và các lợi ích tại mỗi cân bằng.
:::

::: exercise exr:sgam-majority {level=1}
Ba người chơi, mỗi người chọn $0$ hoặc $1$. Một người chơi được $1$ nếu lựa chọn của người đó trùng với lựa chọn của đa số, và được $0$ trong trường hợp ngược lại. Tìm mọi cân bằng thuần trong $8$ bộ chiến lược thuần.
:::

::: exercise exr:sgam-mixed-dominator {level=1}
Người chơi hàng có các hàng $T$, $M$ và $B$ với các lợi ích $(5, 0)$, $(2, 2)$ và $(0, 5)$ đối với các cột $L$ và $R$. Với những $p$ nào thì $p T + (1 - p) B$ trội ngặt $M$?
:::

::: exercise exr:sgam-pd-general {level=1}
Một trò chơi đối xứng có các lợi ích $(\beta, \beta)$ tại $(C, C)$, $(\delta, \alpha)$ tại $(C, D)$, $(\alpha, \delta)$ tại $(D, C)$ và $(\gamma, \gamma)$ tại $(D, D)$, với $\alpha > \beta > \gamma > \delta$. Chứng minh rằng $D$ trội ngặt $C$, rằng $(D, D)$ là cân bằng duy nhất, và rằng cả hai người chơi đều thích $(C, C)$ hơn cân bằng đó.
:::

::: exercise exr:sgam-support-three {level=2}
Cho
$$ A = \begin{pmatrix} 0 & -1 & 2 \\ 2 & 0 & -1 \\ -1 & 2 & 0 \end{pmatrix} . $$
Chứng minh rằng các chiến lược đều $x = y = \frac13 \mathbf 1$ lập thành một cân bằng của trò chơi tổng bằng không $(A, -A)$, và tìm lợi ích của người chơi hàng. Chứng minh rằng trò chơi không có cân bằng thuần.
:::

::: exercise exr:sgam-weak-removes {level=2}
Trong trò chơi có lợi ích $(1, 1)$ tại $(T, L)$ và $(0, 0)$ tại ba ô còn lại, chứng minh rằng $(B, R)$ là một cân bằng, và rằng phép loại bỏ lặp các chiến lược bị trội yếu loại bỏ cân bằng này.
:::

::: exercise exr:sgam-three-player-belief {level=2 source=osborne1994}
Người chơi $1$ và $2$ chọn $U$ hoặc $D$ và $L$ hoặc $R$, và lợi ích của họ là $0$. Người chơi $3$ chọn một trong $M_1$, $M_2$, $M_3$ và $M_4$, với các lợi ích
$$ M_1 = \begin{pmatrix} 8 & 0 \\ 0 & 0 \end{pmatrix} , \quad M_2 = \begin{pmatrix} 4 & 0 \\ 0 & 4 \end{pmatrix} , \quad M_3 = \begin{pmatrix} 0 & 0 \\ 0 & 8 \end{pmatrix} , \quad M_4 = \begin{pmatrix} 3 & 3 \\ 3 & 3 \end{pmatrix} , $$
trong đó các hàng là $U$ và $D$ và các cột là $L$ và $R$. Chứng minh rằng $M_2$ là một phản ứng tốt nhất với niềm tin tương quan $\frac12 (U, L) + \frac12 (D, R)$, nên nó không bị trội ngặt. Chứng minh rằng $M_2$ không là phản ứng tốt nhất với bất kỳ niềm tin nào mà theo đó người chơi $1$ và $2$ chọn một cách độc lập.
:::

::: exercise exr:sgam-potential-decomposition {level=2}
Chứng minh rằng $\Phi$ là một thế năng chính xác của một trò chơi $G$ khi và chỉ khi với mỗi người chơi $i$ có một hàm $d_i : S_{-i} \to \mathbb{R}$ với $u_i(s) = \Phi(s) + d_i(s_{-i})$ với mọi $s$.
:::

::: exercise exr:sgam-braess-six {level=2}
Sáu người lái xe đi từ $s$ đến $t$. Các đường $s \to A$ và $B \to t$ mất $10 k$ phút khi có $k$ người lái xe dùng chúng, và các đường $A \to t$ và $s \to B$ mất $k + 50$ phút. Chứng minh rằng ba người lái xe trên mỗi tuyến là một cân bằng, và tìm thời gian của mỗi người lái xe. Sau đó thêm một đường $A \to B$ mất $k + 10$ phút. Chứng minh rằng hai người lái xe trên mỗi tuyến trong ba tuyến là một cân bằng, và so sánh các thời gian.
:::

::: exercise exr:sgam-cournot-costs {level=2}
Trong cạnh tranh Cournot, cho hãng $i$ có chi phí đơn vị $c_i$. Giả sử cân bằng có mọi $q_i > 0$. Chứng minh rằng
$$ q_i = \frac{a - (n + 1) c_i + \sum_j c_j}{(n + 1) b} . $$
:::

::: exercise exr:sgam-lp-elimination {level=2 compute=true}
Dùng `Eliminate` cho các trò chơi hai ma trận ngẫu nhiên cỡ $10 \times 10$ với các phần tử từ $0$ đến $9$, một lần bắt đầu với các hàng và một lần bắt đầu với các cột. Kiểm tra rằng hai thứ tự để lại cùng các chiến lược, và rằng mỗi cân bằng thuần mà `PureEquilibria` tìm được đều còn lại. Những kết quả nào của chương dự đoán điều này?
:::

::: exercise exr:sgam-lean-potential {level=2 lean=true}
Trong Lean với Mathlib, cho `ι` là một kiểu hữu hạn các người chơi và `S i` là một kiểu hữu hạn khác rỗng các chiến lược với mỗi `i`. Cho `u : ι → (∀ i, S i) → ℝ` và `Φ : (∀ i, S i) → ℝ` thỏa @eq:sgam-potential, với `Function.update s i t` thay cho $(t, s_{-i})$. Chứng minh rằng có một bộ chiến lược là cân bằng thuần, bằng `Finset.exists_max_image`.
:::

::: exercise exr:sgam-bertrand-costs {level=3}
Hai hãng có các chi phí đơn vị $c_1 = 2$ và $c_2 = 4$, và cầu ở giá $p$ là $10 - p$ với $0 \le p \le 10$. Hãng có giá thấp hơn bán toàn bộ cầu, và khi hai giá bằng nhau thì hai hãng chia nhau cầu. Trước hết cho các giá là các số nguyên từ $0$ đến $10$; tìm mọi cân bằng thuần. Sau đó cho các giá là các số thực trong $[0, 10]$; chứng minh rằng không có cân bằng thuần.
:::

::: exercise exr:sgam-infinite-elimination {level=3}
Một trò chơi có một người chơi với các chiến lược $1, 2, 3, \dots$ và thêm một chiến lược $\omega$, với $u(k) = 1 - 1/k$ và $u(\omega) = 0$.

1. Chứng minh rằng mọi chiến lược đều bị trội ngặt, và rằng trò chơi không có cân bằng.
2. Chứng minh rằng một bước có thể loại bỏ cùng lúc mọi chiến lược $1, 2, 3, \dots$, và rằng bước đó để lại $\{ \omega \}$, nơi không có chiến lược nào bị trội.
3. Chứng minh rằng một dãy các bước loại bỏ $\omega$ trước rồi ở mỗi bước loại bỏ hữu hạn chiến lược thì không bao giờ đến được một tập không có chiến lược bị trội.

Giả thiết nào của @thm:sgam-iterated-elimination không thỏa?
:::

::: exercise exr:sgam-improvement-cycles {level=3 source=monderershapley1996}
Cho $G_1$ là trò chơi hai ma trận với $A = \begin{pmatrix} 1 & 2 \\ 2 & 0 \end{pmatrix}$ và $B = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$. Chứng minh rằng mọi đường cải thiện của $G_1$ đều hữu hạn, nhưng $G_1$ không có thế năng chính xác. Chứng minh thêm rằng không có $P : S \to \mathbb{R}$ nào có tính chất là $u_i(t, s_{-i}) - u_i(s)$ và $P(t, s_{-i}) - P(s)$ luôn cùng dấu.
:::

::: exercise exr:sgam-full-support-belief {level=4 source=osborne1994}
Trong một trò chơi hữu hạn hai người, cho $s_1$ là một chiến lược của người chơi $1$ mà không chiến lược hỗn hợp nào trội yếu. Chứng minh rằng $s_1$ là một phản ứng tốt nhất với một niềm tin $\mu \in \Delta(S_2)$ có $\mu(c) > 0$ với mọi $c \in S_2$.
:::

## Cùng trao đổi

- Thế lưỡng nan của người tù và mạng của Braess đều có một cân bằng duy nhất mà mọi người đều thấy tồi hơn một bộ chiến lược khác. Các người chơi cần gì để đạt đến bộ chiến lược tốt hơn đó?
- @thm:sgam-iterated-elimination nói rằng thứ tự loại bỏ không quan trọng. Hãy bàn xem điều này có nghĩa gì với một người chơi không biết những người khác suy nghĩ sâu đến đâu.
- Cách hiểu nào trong bốn cách hiểu một cân bằng ở @sec:sgam-interpretations phù hợp nhất với mô hình Cournot, và cách hiểu nào phù hợp nhất với mạng của Braess?
