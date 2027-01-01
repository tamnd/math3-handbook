---
title: Bài tập
source: content/C24-control-theory/04-stabilization/exercises.md
source_hash: "c78b8593"
translator: agent
reviewed_by: ""
---

::: exercise exr:stbz-double-gains {level=1}
Với bộ tích phân kép $x_1' = x_2$, $x_2' = u$, tìm $K$ sao cho $A + bK$ có các nghiệm $-1 \pm i$. Giải vòng kín từ $x(0) = (1, 0)$, và chỉ ra rằng giá trị lớn nhất của $|u(t)|$ là $2$, tại $t = 0$.
:::

::: exercise exr:stbz-observer-double {level=1}
Với bộ tích phân kép và $y = x_1$, tìm $L$ sao cho $A - LC$ có các nghiệm $-2 \pm 2i$. Tìm sai số ước lượng $e(t) = x(t) - \hat x(t)$ của @eq:stbz-observer từ $e(0) = (1, 0)$.
:::

::: exercise exr:stbz-which-stabilizable {level=1}
Cho $A = \operatorname{diag}(1, 2, -1)$, $b_1 = (1, 0, 1)$ và $b_2 = (1, 1, 0)$. Cặp nào trong hai cặp $(A, b_1)$ và $(A, b_2)$ ổn định hóa được? Với cặp đó, tìm $K$ với $\det(sI - A - bK) = (s + 1)^2 (s + 2)$.
:::

::: exercise exr:stbz-free-mode {level=1}
Cho $x_1' = x_1$ và $x_2' = x_1 - x_2 + u$. Chỉ ra rằng không điều khiển chấp nhận được nào đưa $x(t)$ về $0$ từ một điểm xuất phát có $x_1(0) \ne 0$, kể cả một điều khiển được tính trước từ điểm xuất phát. Những điểm xuất phát nào có thể được điều khiển đưa về $0$?
:::

::: exercise exr:stbz-ackermann-three {level=2}
Cho $A$ có các hàng $(1, 1, 0)$, $(0, 1, 1)$, $(0, 0, 1)$, và cho $b = e_3$. Tìm $K$ với $\det(sI - A - bK) = (s + 1)^3$ bằng @eq:stbz-ackermann, và kiểm tra kết quả bằng đa thức đặc trưng của $A + bK$.
:::

::: exercise exr:stbz-many-gains {level=2}
Cho $A = 0$ và $B = I$ trong $\mathbb{R}^{2 \times 2}$. Mô tả mọi $K$ với $\det(sI - A - BK) = (s + 1)^2$. Chỉ ra rằng $K = -I$ và $K = \begin{bmatrix} -1 & 1 \\ 0 & -1 \end{bmatrix}$ nằm trong số đó, và rằng hai vòng kín không đồng dạng.
:::

::: exercise exr:stbz-fixed-eigenvalues {level=2}
Chỉ ra rằng $\operatorname{rank} [\lambda I - A - BK, B] = \operatorname{rank} [\lambda I - A, B]$ với mỗi $K$ và mỗi $\lambda$ phức. Suy ra rằng $(A, B)$ và $(A + BK, B)$ có cùng các trị riêng không điều khiển được.
:::

::: exercise exr:stbz-double-root {level=2}
Cho $(A, b)$ điều khiển được với một đầu vào, và cho $p$ có một nghiệm kép $\mu$. Chỉ ra rằng @eq:stbz-ackermann vẫn cho $\det(sI - A - bK) = p$, và khi đó $A + bK$ không chéo hóa được. Gợi ý: $\mu I - A_c$ có hạng $n - 1$ với ma trận đồng hành $A_c$.
:::

::: exercise exr:stbz-heated-room {level=2}
Một căn phòng tuân theo $x' = -\tfrac12 x + 2 u + d$, với một hằng số $d$ chưa biết. Dùng luật điều khiển tích phân $u = k_1 x + k_2 z$ với $z' = x - r$. Tìm $k_1$ và $k_2$ sao cho vòng kín có nghiệm kép $-1$, và tìm các giới hạn $x^*$, $z^*$ và $u^*$.
:::

::: exercise exr:stbz-wrong-start {level=2}
Lấy bộ tích phân kép với $y = x_1$, $K = (-1, -2)$ và $L = (4, 4)$, như trong @ex:stbz-separation-double. Chiếc xe xuất phát khi đứng yên tại $x(0) = 0$, nhưng bộ quan sát khởi động tại $\hat x(0) = (1, 0)$. Tìm $x_1(t)$, và giải thích vì sao chiếc xe chuyển động.
:::

::: exercise exr:stbz-broom-force {level=2 compute=true}
Với cây chổi của @eq:stbz-cart, chọn $K$ sao cho $\det(sI - A - bK) = (s + a)^4$, với $a = 1, 2, 3, 4, 5$. Tính giá trị lớn nhất của $|u(t)|$ trên nghiệm xuất phát từ $x(0) = (0, 0, 0.1, 0)$. Giá trị này tăng theo $a$ như thế nào?
:::

::: exercise exr:stbz-cubic-input {level=2}
Cho $x' = x^2 + u^3$. Tìm phần tuyến tính tại gốc tọa độ. Chỉ ra rằng không luật điều khiển $u = k(x)$ nào với $k$ thuộc lớp $C^1$ và $k(0) = 0$ làm gốc tọa độ ổn định tiệm cận, và rằng luật điều khiển liên tục $u = -(x^2 + x^3)^{1/3}$ làm được điều đó.
:::

::: exercise exr:stbz-mean-gain {level=3}
Tìm $A$, $B$, $K_1$ và $K_2$ với $n = 2$ sao cho $A + BK_1$ và $A + BK_2$ là các ma trận Hurwitz, nhưng $A + \tfrac12 B (K_1 + K_2)$ thì không. Vì sao $B$ phải có nhiều hơn một cột?
:::

::: exercise exr:stbz-discrete {level=3}
Cho $x_{k+1} = A x_k + b u_k$ với $(A, b)$ điều khiển được.

1. Chỉ ra rằng với luật điều khiển $u_k = K x_k$, $x_k \to 0$ với mỗi điểm xuất phát khi và chỉ khi mọi trị riêng của $A + bK$ nằm trong đĩa đơn vị mở, và rằng một $K$ như vậy tồn tại.
2. Chỉ ra rằng $K$ của @eq:stbz-ackermann với $p(s) = s^n$ đưa mỗi trạng thái về $0$ sau $n$ bước.
3. Tìm $K$ này với $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ và $b = (\tfrac12, 1)$.
:::

::: exercise exr:stbz-varying-gain {level=3}
Cho $(A, B)$ ở dạng @eq:ctrb-decomposition, và cho $A_{22}$ có một trị riêng $\lambda$ với $\operatorname{Re} \lambda \ge 0$. Cho $G(t)$ đo được và bị chặn trên mỗi khoảng bị chặn. Chỉ ra rằng vòng kín $x' = (A + B G(t)) x$ có một nghiệm không tiến tới $0$.
:::

::: exercise exr:stbz-reduced-observer {level=3}
Cho $C \in \mathbb{R}^{p \times n}$ có hạng $p$, và cho $(C, A)$ quan sát được.

1. Tìm các tọa độ $x = (y, w)$ với $C x = y$, và viết $w' = A_{21} y + A_{22} w + B_2 u$ và $y' = A_{11} y + A_{12} w + B_1 u$.
2. Chỉ ra rằng $(A_{12}, A_{22})$ quan sát được.
3. Chọn $M$ với $A_{22} - M A_{12}$ là Hurwitz, và đặt $\hat w = z + M y$ với $z' = (A_{22} - M A_{12}) z + F y + (B_2 - M B_1) u$. Tìm $F$ sao cho $w - \hat w \to 0$. Bộ quan sát này có số chiều $n - p$ và không dùng đạo hàm nào của $y$.
4. Viết nó ra cụ thể cho bộ tích phân kép với $y = x_1$.
:::

::: exercise exr:stbz-lean-double {level=2 lean=true}
Cho $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $b = e_2$ và $K = (k_1, k_2)$, như với bộ tích phân kép. Trong Lean với Mathlib, hãy chứng minh rằng $A + bK$ có `charpoly` bằng `X ^ 2 - C k₂ * X - C k₁`, tức là $s^2 - k_2 s - k_1$. Dùng `Matrix.charpoly` và `Matrix.det_fin_two`.
:::

## Thảo luận

- Các độ lợi của cây chổi tăng như $a^4$ khi các nghiệm dời tới $-a$. Những giới hạn nào của một chiếc xe thật quyết định các nghiệm có thể đi xa về bên trái đến đâu?
- Một bộ quan sát khởi động sai sẽ đẩy chiếc xe dù chiếc xe đang đứng yên. Khi nào bạn sẽ chờ bộ quan sát trước khi đóng vòng?
- Với một đầu vào và một đầu ra, các độ lợi tĩnh làm ổn định tạo thành hữu hạn khoảng. Vì sao bài toán trở nên khó với nhiều đầu vào và nhiều đầu ra?
