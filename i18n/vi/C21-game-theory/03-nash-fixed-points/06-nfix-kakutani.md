---
title: "Định lý Kakutani"
source: content/C21-game-theory/03-nash-fixed-points/06-nfix-kakutani.md
source_hash: "e58e0f10"
translator: agent
reviewed_by: ""
---

Các cân bằng của một trò chơi là các điểm bất động của ánh xạ phản ứng tốt nhất $B$ của @sec:nfix-correspondences. **Định lý điểm bất động Kakutani** cho các điểm bất động của những ánh xạ đa trị như vậy, và nó là công cụ đầu tiên của Nash [@nash1950].

::: theorem thm:nfix-kakutani (Định lý điểm bất động Kakutani) {lean="none: Mathlib không có định lý điểm bất động Kakutani"}
Cho $K \subseteq \mathbb{R}^d$ là một tập lồi compact khác rỗng, và cho $F \colon K \rightrightarrows K$ có các giá trị lồi khác rỗng và có đồ thị đóng. Khi đó $F$ có một điểm bất động: có một $x \in K$ với $x \in F(x)$.
:::

Kế hoạch của chứng minh:

- với $\varepsilon > 0$, chọn hữu hạn điểm $x_j$ của $K$ sao cho mọi điểm đều cách một trong chúng không quá $\varepsilon$, và chọn $y_j \in F(x_j)$;
- dán các $y_j$ lại bằng một [[partition-of-unity|phân hoạch đơn vị]] thành một ánh xạ liên tục $g_\varepsilon \colon K \to K$, và lấy một điểm bất động $x_\varepsilon$ theo định lý Brouwer;
- $x_\varepsilon$ là một tổ hợp lồi của các điểm $y_j$ có $x_j$ gần $x_\varepsilon$, và theo định lý Carathéodory, $d + 1$ điểm trong số đó là đủ;
- cho $\varepsilon \to 0$ dọc theo một dãy con: đồ thị đóng đưa các giới hạn của các $y_j$ vào $F(x)$, và tính lồi của $F(x)$ đưa $x$ vào $F(x)$.

::: proof
Bước 1: một ε-lưới hữu hạn. Cố định $\varepsilon > 0$ và đặt $s = \varepsilon / d$. Cắt $\mathbb{R}^d$ thành các khối lập phương $s m + [0, s)^d$ với $m \in \mathbb{Z}^d$. Chỉ hữu hạn khối trong số đó gặp tập bị chặn $K$. Chọn một điểm của $K$ trong mỗi khối này, và gọi các điểm đó là $x_1, \dots, x_N$. Hai điểm của cùng một khối khác nhau ít hơn $s$ ở mỗi tọa độ, nên khoảng cách giữa chúng nhỏ hơn $s \sqrt{d} \le \varepsilon$. Vậy mọi $x \in K$ có $|x - x_j| < \varepsilon$ với một $j$ nào đó.

Bước 2: một ánh xạ liên tục. Đặt $\psi_j(x) = \max(0, \varepsilon - |x - x_j|)$. Mỗi $\psi_j$ liên tục, và $\sum_j \psi_j(x) > 0$ với mọi $x \in K$ theo Bước 1. Vậy
$$ \phi_j = \frac{\psi_j}{\psi_1 + \dots + \psi_N} $$
là các hàm liên tục trên $K$ với $\phi_j \ge 0$ và $\sum_j \phi_j = 1$, và $\phi_j(x) > 0$ chỉ khi $|x - x_j| < \varepsilon$. Chọn $y_j \in F(x_j)$, và đặt $g(x) = \sum_j \phi_j(x) \, y_j$. Khi đó $g$ liên tục, và $g(x) \in K$ vì $K$ lồi. Theo @thm:nfix-brouwer, có một $x_\varepsilon \in K$ với $g(x_\varepsilon) = x_\varepsilon$. @fig:nfix-kakutani vẽ bước này cho một ánh xạ đa trị trên $[0, 1]$.

Bước 3: ít điểm. Điểm $x_\varepsilon$ nằm trong bao lồi của các $y_j$ có $\phi_j(x_\varepsilon) > 0$. Theo @thm:cvxs-caratheodory, nó là một tổ hợp lồi của nhiều nhất $d + 1$ điểm trong số đó. Nếu cần, lặp lại một điểm với trọng số $0$. Khi đó
$$ x_\varepsilon = \sum_{l = 0}^{d} \lambda_l \, y^l , \qquad y^l \in F(x^l) , \qquad | x^l - x_\varepsilon | < \varepsilon , $$
với $\lambda \in \Delta_{d + 1}$, trong đó mỗi cặp $(x^l, y^l)$ là một trong các cặp $(x_j, y_j)$.

Bước 4: giới hạn. Làm Bước 3 với $\varepsilon = 1/k$, $k = 1, 2, \dots$, và viết $x_k$, $\lambda_k$, $x^l_k$, $y^l_k$ cho các điểm. Mọi điểm này nằm trong các tập compact $K$ và $\Delta_{d + 1}$. Áp dụng @thm:bolzano-weierstrass-rn cho dãy các bộ $(x_k, \lambda_k, y^0_k, \dots, y^d_k)$. Dọc theo một dãy con, $x_k \to x$, $\lambda_k \to \lambda$ và $y^l_k \to y^l$, với các giới hạn trong $K$ và $\Delta_{d + 1}$. Vì $|x^l_k - x_k| < 1/k$, cũng có $x^l_k \to x$. Đồ thị của $F$ đóng và $y^l_k \in F(x^l_k)$, nên $y^l \in F(x)$ với mỗi $l$. Qua giới hạn, $x = \sum_l \lambda_l y^l$. Đây là một tổ hợp lồi của các điểm của tập lồi $F(x)$, nên $x \in F(x)$.
:::

::: figure fig:nfix-kakutani {fig=c21-nfix-kakutani width=0.6}
Bước 2 của chứng minh trên $K = [0, 1]$. Ánh xạ đa trị $F$ màu xám là $\{ 1 \}$ khi $x < \frac12$, $[0, 1]$ tại $x = \frac12$, và $\{ 0 \}$ khi $x > \frac12$, tức là các phản ứng tốt nhất của người chơi cột trong trò khớp đồng xu. Đường màu nhấn là $g_\varepsilon$ với $\varepsilon = 0.15$. Các chấm là các cặp $(x_j, y_j)$ với $x_j = 0, 0.15, \dots, 0.9$. Đồ thị của $g_\varepsilon$ cắt đường chéo tại điểm $x_\varepsilon$ gần $\frac12$, điểm bất động duy nhất của $F$.
:::

Mọi giả thiết đều cần. Không có các giá trị lồi, ánh xạ đa trị bậc thang của @fig:nfix-kakutani với $F(\frac12) = \{ 0, 1 \}$ không có điểm bất động (@exr:nfix-kakutani-convex). Không có đồ thị đóng, hàm $f(x) = 1$ khi $x < \frac12$ và $f(x) = 0$ khi $x \ge \frac12$ cho một ánh xạ đa trị có các giá trị lồi và không có điểm bất động.

## Lại định lý Nash

Cho $G$ là một trò chơi hữu hạn. Theo @sec:nfix-correspondences, ánh xạ đa trị $B \colon \Sigma \rightrightarrows \Sigma$ có các giá trị lồi khác rỗng và có đồ thị đóng, và $\Sigma$ là một tập lồi compact khác rỗng trong $\mathbb{R}^m$. Theo @thm:nfix-kakutani, $B$ có một điểm bất động, và các điểm bất động của nó là các cân bằng. Đây là một chứng minh thứ hai của @thm:nfix-nash. Nó không cần một ánh xạ đặc biệt như $\varphi$, và nó mở rộng được cho các trò chơi mà các tập chiến lược là các tập lồi chứ không phải các đơn hình. Mục tiếp theo làm việc này.

Định lý Kakutani cũng chứa định lý Brouwer, và với hai người chơi nó chứa định lý minimax (@exr:nfix-kakutani-brouwer). Vậy ba định lý của chương này, của Sperner, của Brouwer và của Kakutani, là họ hàng gần của nhau.

::: check chk:nfix-kakutani
1. Trong Bước 2, vì sao $\sum_j \psi_j(x) > 0$ với mọi $x \in K$?
2. Chứng minh dùng việc các giá trị của $F$ khác rỗng ở chỗ nào?
:::
