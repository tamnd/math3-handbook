---
title: "Từ ước lượng tới nghiệm"
source: content/N11-elliptic-equations/06-schauder-estimates/07-esc-continuity.md
source_hash: "c1eb5fe9"
translator: agent
reviewed_by: ""
---

## Đi từ toán tử này sang toán tử khác

@thm:esc-global nói về một nghiệm mà ai đó đưa cho ta. Một cận như vậy được gọi là một **ước lượng tiên nghiệm** (*a priori*): ta chứng minh nó trước khi biết rằng nghiệm tồn tại. Bây giờ ta chứng tỏ rằng chính ước lượng này tạo ra nghiệm. Ý tưởng là nối toán tử $L$ với một toán tử mà ta giải được, và đi dọc theo đoạn thẳng giữa hai toán tử này bằng những bước có độ dài cố định. Ước lượng nói rằng không bước nào phải ngắn hơn bước trước nó.

::: theorem thm:esc-continuity (Phương pháp liên tục)
Cho $X$ là một không gian Banach, $Y$ là một không gian định chuẩn, và $L_0, L_1 \colon X \to Y$ là các ánh xạ tuyến tính bị chặn. Với $t \in [0, 1]$, đặt $L_t = (1 - t) L_0 + t L_1$. Giả sử có một hằng số $K$ với
$$ \lVert x \rVert_X \le K \lVert L_t x \rVert_Y \qquad \text{với mọi } x \in X \text{ và mọi } t \in [0, 1] . $$ {#eq:esc-uniform}
Nếu $L_0$ biến $X$ lên $Y$, thì mỗi $L_t$ là một song ánh từ $X$ tới $Y$, và $\lVert L_t^{-1} \rVert \le K$.
:::

::: proof
Theo @eq:esc-uniform, mỗi $L_t$ là đơn ánh. Giả sử $L_s$ là toàn ánh với một $s$ nào đó. Khi đó $T = L_s^{-1}$ tồn tại, và $\lVert T \rVert \le K$. Vì $L_t = L_s + (t - s)(L_1 - L_0)$, phương trình $L_t x = y$ tương đương với
$$ x - (t - s) \, T (L_0 - L_1) \, x = T y . $$ {#eq:esc-step}
Đặt $\delta = \frac{1}{2K (\lVert L_0 \rVert + \lVert L_1 \rVert)}$. Với $|t - s| \le \delta$, toán tử $(t - s) \, T (L_0 - L_1)$ trên $X$ có chuẩn không vượt quá $\frac12$. Theo @prop:cmap-neumann, có một nghiệm $x \in X$ với mỗi $y$. Vậy $L_t$ cũng là toàn ánh. Số $\delta$ không phụ thuộc vào $s$. Bắt đầu từ $s = 0$, ta tới $t = 1$ sau nhiều nhất $\frac1\delta + 1$ bước.
:::

Đây là **phương pháp liên tục**. Chứng minh này cũng là một thuật toán, và @sec:esc-computing chạy nó. @fig:esc-continuity cho thấy một họ mà với nó cuộc đi tới đích và một họ mà với nó cuộc đi không tới đích.

::: figure fig:esc-continuity {fig=n11-esc-continuity width=0.9}
Chuẩn của $L_t^{-1}$ với hai họ trên $(0, 1)$ có giá trị biên bằng không, theo chuẩn cực đại. (a) $L_t u = -(1 - t) u'' - t (1 + x) u''$: chuẩn luôn bị chặn, và các bước có độ dài $\frac16$ dẫn từ $0$ tới $1$ (các chấm trên trục). (b) $L_t u = -u'' - 20 t u$: chuẩn tiến tới vô cực tại $t = \pi^2 / 20$, và các bước mà chứng minh cho phép trở nên ngày càng ngắn.
:::

::: example ex:esc-walk-stops (Một cuộc đi không tới đích)
Trên $(0, 1)$ với giá trị biên bằng không, đặt $L_0 u = -u''$ và $L_1 u = -u'' - 20 u$. Cả hai là song ánh, vì $20$ không phải là một trong các số $k^2 \pi^2$. Nhưng $L_t u = -u'' - 20 t u$, và với $t = \frac{\pi^2}{20} \approx 0.4935$ hàm $\sin \pi x$ là một nghiệm của $L_t u = 0$. Vậy không có hằng số $K$ nào, và phương pháp không thể vượt qua điểm này. Điểm cuối thì tốt, nhưng con đường thì không. Ta cần ước lượng cho cả họ.
:::

## Bài toán Dirichlet trong không gian Hölder

::: theorem thm:esc-solvability (Tính giải được trong không gian Hölder)
Cho $U$ bị chặn với biên thuộc lớp $C^\infty$, và cho $L$ có các cận $a_0$, $\Lambda$ trên $U$ với $c \ge 0$. Với mọi $f \in C^{0,\gamma}(\bar U)$ và $G \in C^{2,\gamma}(\bar U)$, có đúng một $u \in C^{2,\gamma}(\bar U)$ với $Lu = f$ trong $U$ và $u = G$ trên $\partial U$. Nó thỏa mãn
$$ \lVert u \rVert_{C^{2,\gamma}(\bar U)} \le C \big( \lVert f \rVert_{C^{0,\gamma}(\bar U)} + \lVert G \rVert_{C^{2,\gamma}(\bar U)} \big) , $$ {#eq:esc-solvability}
trong đó $C$ chỉ phụ thuộc vào $U$, $\gamma$, $a_0$ và $\Lambda$.
:::

::: proof
Ước lượng là @thm:esc-global, và nó cho tính duy nhất. Để chứng minh sự tồn tại, ta tìm $u - G$, nên có thể giả sử $G = 0$. Gọi $X$ là tập các $u \in C^{2,\gamma}(\bar U)$ với $u = 0$ trên $\partial U$. Đây là một không gian con đóng, và do đó là một không gian Banach theo @prop:esc-rules. Đặt $Y = C^{0,\gamma}(\bar U)$, $L_0 = -\Delta$ và $L_1 = L$.

*Ước lượng.* Toán tử $L_t$ có các cận $\min(a_0, 1)$ và $\max(\Lambda, 1)$ trên $U$, và hệ số cuối của nó là $tc \ge 0$. Theo @thm:esc-global với $G = 0$, điều kiện @eq:esc-uniform đúng với cùng một hằng số $K$ cho mọi $t$. Các ánh xạ $L_0$ và $L_1$ từ $X$ tới $Y$ bị chặn theo @prop:esc-rules.

*Toán tử Laplace là toàn ánh.* Cho $f \in Y$. Hàm $\inf_{y \in U} \big( f(y) + [f]_\gamma |x - y|^\gamma \big)$, được cắt cụt ở các mức $\pm \sup |f|$, thác triển $f$ lên $\mathbb{R}^n$ với cùng cận trên đúng và cùng nửa chuẩn. Gọi $f_j$ là các hàm được làm trơn từ thác triển này. Một trung bình của các bản tịnh tiến không làm tăng cận trên đúng hay nửa chuẩn, nên $\lVert f_j \rVert_Y \le \lVert f \rVert_Y$, và $f_j \to f$ đều. Theo @cor:edq-classical, có các $u_j \in C^\infty(\bar U)$ với $-\Delta u_j = f_j$ trong $U$ và $u_j = 0$ trên $\partial U$. Ước lượng cho $\lVert u_j \rVert_X \le K \lVert f \rVert_Y$. Theo @prop:esc-compact, một dãy con hội tụ trong $C^2(\bar U)$ tới một hàm $u$. Khi đó $-\Delta u = f$ và $u = 0$ trên $\partial U$, và $u \in C^{2,\gamma}(\bar U)$ theo phần 4 của @prop:esc-rules.

Bây giờ @thm:esc-continuity nói rằng $L$ biến $X$ lên $Y$.
:::

Ở đây hai phần của cuốn sách gặp nhau. Phương pháp năng lượng đã giải phương trình Laplace với dữ liệu trơn, ước lượng đưa nghiệm tới dữ liệu liên tục Hölder, và cuộc đi đưa nó tới các hệ số biến thiên. Toán tử $L$ không ở dạng divergence, và các hệ số của nó không cần có đạo hàm, nên phương pháp năng lượng không thể giải trực tiếp bài toán này.

Biên thuộc lớp $C^{2,\gamma}$ là đủ. Ta xấp xỉ $U$ bằng các miền trơn với cùng các hằng số trong các bản đồ địa phương và lấy giới hạn nhờ @prop:esc-compact; Gilbarg và Trudinger [@gilbargtrudinger2001, Chương 6] trình bày các chi tiết. Nếu không có điều kiện về dấu của $c$, tính duy nhất có thể không còn đúng. Khi đó ta có cùng một định lý luân phiên như trong Chương 3.

::: corollary cor:esc-fredholm (Định lý luân phiên Fredholm trong không gian Hölder)
Cho $U$ và $L$ như trong @thm:esc-solvability, nhưng không có điều kiện $c \ge 0$. Hoặc bài toán $Lu = f$ trong $U$, $u = G$ trên $\partial U$ có đúng một nghiệm $u \in C^{2,\gamma}(\bar U)$ với mọi $f \in C^{0,\gamma}(\bar U)$ và $G \in C^{2,\gamma}(\bar U)$, hoặc bài toán với $f = 0$ và $G = 0$ có một nghiệm khác $0$. Các nghiệm của bài toán với dữ liệu bằng không tạo thành một không gian có số chiều hữu hạn.
:::

Chứng minh là @exr:esc-fredholm. Nó cộng một hằng số vào $c$ và dùng việc nghịch đảo là compact.

::: check chk:esc-continuity
1. Chứng minh của @thm:esc-continuity dùng việc $X$ đầy đủ ở chỗ nào?
2. Có cần giả thiết rằng $Y$ đầy đủ không? Hãy chứng tỏ rằng điều đó suy ra từ các giả thiết.
3. Trong @ex:esc-walk-stops, hãy chọn một họ khác từ $L_0$ tới $L_1$, chẳng hạn đi qua các số phức. Cuộc đi có thể thành công không?
4. Điều kiện $c \ge 0$ đúng với $L$. Vì sao nó đúng với mỗi $L_t$?
:::
