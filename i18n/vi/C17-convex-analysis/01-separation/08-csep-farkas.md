---
title: "Bổ đề Farkas với một phép lấy bao đóng"
source: content/C17-convex-analysis/01-separation/08-csep-farkas.md
source_hash: "75db6d7d"
translator: agent
reviewed_by: ""
---

Bổ đề Farkas của C4 (@thm:cvxs-farkas) cho biết $A x = b$ có một nghiệm $x \ge 0$ hay không. Chứng minh của nó dùng việc nón $\{ A x : x \ge 0 \}$ đóng. Với một nón tổng quát và một ánh xạ tuyến tính, ảnh không nhất thiết đóng, và khi đó bổ đề mô tả bao đóng của nó.

## Bổ đề

Cho $X$ và $Z$ là các không gian lồi địa phương, và cho $T : X \to Z$ là một ánh xạ tuyến tính liên tục. Toán tử liên hợp $T^* : Z^* \to X^*$ của nó là $T^* y = y \circ T$, nên $\langle T x, y \rangle = \langle x, T^* y \rangle$. Với một nón $K \subseteq X$, nón đối ngẫu $K^* \subseteq X^*$ được lấy trong cặp đối ngẫu $(X, X^*)$, như trong @def:csep-polar.

::: theorem thm:csep-farkas (Bổ đề Farkas với một phép lấy bao đóng) {lean="none: phát biểu cho các ánh xạ tuyến tính liên tục giữa các không gian lồi địa phương được để lại cho một lượt làm sau"}
Cho $X$ và $Z$ là các không gian lồi địa phương, cho $K \subseteq X$ là một nón lồi, và cho $T : X \to Z$ là một ánh xạ tuyến tính liên tục. Với $b \in Z$, các điều sau tương đương.

1. Điểm $b$ thuộc bao đóng của $T(K)$ trong $Z$.
2. $\langle b, y \rangle \ge 0$ với mỗi $y \in Z^*$ có $T^* y \in K^*$.
:::

::: proof
Cho $D$ là bao đóng của $T(K)$. Nó là một nón lồi đóng. Cho $y \in Z^*$ có $T^* y \in K^*$. Với $k \in K$ ta được $\langle T k, y \rangle = \langle k, T^* y \rangle \ge 0$. Vậy $y \ge 0$ trên $T(K)$, và trên $D$ theo tính liên tục. Điều này chứng minh rằng 1 kéo theo 2.

Bây giờ lấy $b \notin D$. Phần 2 của @thm:csep-separation, với điểm $b$ và tập lồi đóng $D$, cho $y \in Z^*$ với $\langle b, y \rangle < \inf_D y$. Vì $D$ là một nón chứa $0$, infimum bằng $0$: nó không quá $0$, và một $d \in D$ với $\langle d, y \rangle < 0$ sẽ cho $\langle t d, y \rangle \to -\infty$. Vậy $\langle b, y \rangle < 0$, và $\langle k, T^* y \rangle = \langle T k, y \rangle \ge 0$ với $k \in K$. Vậy $T^* y \in K^*$, và 2 không đúng.
:::

Theo @cor:csep-mazur, bao đóng chỉ phụ thuộc vào đối ngẫu $Z^*$, nên tôpô yếu của $Z$ cho cùng bao đóng đó.

Khi $T(K)$ đóng, bổ đề cho biết hệ có nghiệm hay không. Đúng một trong hai hệ có nghiệm.

1. $T x = b$ với $x \in K$.
2. $T^* y \in K^*$ với $\langle b, y \rangle < 0$.

Cả hai không thể cùng đúng: $\langle b, y \rangle = \langle T x, y \rangle = \langle x, T^* y \rangle \ge 0$. Nếu 1 không đúng và $T(K)$ đóng, thì $b$ không thuộc bao đóng, và bổ đề cho một $y$ thỏa mãn 2. Ảnh đóng khi $K = \mathbb{R}^k_+$ và $T$ là một ma trận, theo @prop:cvxs-cone-closed, và khi $K$ compact địa phương và $\ker T \cap K = \{ 0 \}$, theo @cor:csep-closed-image.

## Một nón có ảnh không đóng

Nón Lorentz của $\mathbb{R}^3$ là $L = \{ x : x_3 \ge (x_1^2 + x_2^2)^{1/2} \}$. Nó tự đối ngẫu, $L^* = L$. Thật vậy, nếu $v_3 \ge \lVert (v_1, v_2) \rVert$ và $x \in L$, thì $\langle x, v \rangle \ge x_3 v_3 - \lVert (x_1, x_2) \rVert \, \lVert (v_1, v_2) \rVert \ge 0$, theo bất đẳng thức Cauchy-Schwarz. Ngược lại, với $v \in L^*$ có $(v_1, v_2) \ne 0$, điểm $x = (-v_1, -v_2, \lVert (v_1, v_2) \rVert)$ của $L$ cho $\lVert (v_1, v_2) \rVert (v_3 - \lVert (v_1, v_2) \rVert) \ge 0$, và $x = e_3$ cho $v_3 \ge 0$.

::: example ex:csep-image-not-closed (Một ảnh của nón Lorentz)
Cho $T : \mathbb{R}^3 \to \mathbb{R}^2$ là $T x = (x_3 - x_1, x_2)$. Khi đó
$$ T(L) = \{ (u, v) : u > 0 \} \cup \{ (0, 0) \} . $$
Vậy $b = (0, 1)$ thuộc bao đóng của $T(L)$ và không thuộc $T(L)$.
:::

::: proof
Với $x \in L$ ta có $x_3 \ge \lvert x_1 \rvert$, nên $u = x_3 - x_1 \ge 0$. Nếu $u = 0$, thì $x_1 = x_3 \ge (x_1^2 + x_2^2)^{1/2}$ buộc $x_2 = 0$, nên $T x = 0$. Ngược lại, giả sử $u > 0$. Với $v \ne 0$, hàm $s \mapsto (s^2 + v^2)^{1/2} - s$ giảm từ $\infty$ xuống $0$ trên $\mathbb{R}$, nên một $s$ nào đó có $T(s, v, (s^2 + v^2)^{1/2}) = (u, v)$. Với $v = 0$, điểm $(0, 0, u)$ của $L$ thỏa mãn.
:::

Các ảnh $((s^2 + 1)^{1/2} - s, 1)$ của các điểm $(s, 1, (s^2 + 1)^{1/2})$ của $L$ dần tới $b$ khi $s \to \infty$ (@fig:csep-cone-image).

::: figure fig:csep-cone-image {fig=c17-csep-cone-image width=0.95}
Trái: nón Lorentz $L$, được cắt ở một độ cao, với tia gồm các điểm $(t, 0, t)$ mà $T$ biến thành $0$. Phải: ảnh $T(L)$, nửa mặt phẳng mở $u > 0$ và gốc tọa độ. Các ảnh của $(s, 1, (s^2 + 1)^{1/2})$ với $s = 0, 0.75, 2, 5$ tới gần điểm $(0, 1)$, điểm này không thuộc $T(L)$.
:::

Ở đây bổ đề xác nhận rằng $b$ thuộc bao đóng. Với $\langle T x, y \rangle = y_1 (x_3 - x_1) + y_2 x_2$ ta được $T^* y = (-y_1, y_2, y_1)$. Vectơ này thuộc $L^* = L$ khi và chỉ khi $y_1 \ge (y_1^2 + y_2^2)^{1/2}$, tức là khi $y_2 = 0$ và $y_1 \ge 0$. Khi đó $\langle b, y \rangle = y_2 = 0$. Vậy không $y$ nào chứng nhận rằng $T x = b$ không có nghiệm trong $L$, dù thật ra không có nghiệm nào. Nguyên nhân là tia của $(1, 0, 1)$, vốn nằm trong $\ker T \cap L$, nên @cor:csep-closed-image không áp dụng được.

## Một phương pháp giải một hệ bằng tay

Để xác định xem $T x = b$ có một nghiệm $x \in K$ hay không, hãy tìm một chứng chỉ cho một trong hai câu trả lời.

1. Thử giải. Đoán xem những tọa độ nào hoặc mặt nào của $K$ chứa nghiệm, giải các phương trình tuyến tính ở đó, và kiểm tra rằng nghiệm thuộc $K$. Một nghiệm là một chứng chỉ cho câu trả lời “có”.
2. Nếu các phép đoán không thành, tìm $y$ với $T^* y \in K^*$ và $\langle b, y \rangle < 0$. Các siêu phẳng $\langle \cdot , y \rangle = 0$ đi qua các mặt của $T(K)$ là các ứng viên đầu tiên. Một $y$ như vậy là một chứng chỉ cho câu trả lời “không”.
3. Nếu cả hai cách tìm đều không thành, kiểm tra $T(K)$ có đóng hay không, bằng @prop:cvxs-cone-closed hoặc @cor:csep-closed-image. Cả hai loại chứng chỉ đều không tồn tại khi và chỉ khi $b$ thuộc bao đóng của $T(K)$ và không thuộc $T(K)$, nên điều này không thể xảy ra khi $T(K)$ đóng.

Một ví dụ làm bằng tay. Cho $K = \mathbb{R}^3_+$, và cho các cột của $T$ là $(1, 0)$, $(1, 1)$ và $(-1, 2)$. Với $b = (0, 3)$, phép đoán $x = (0, 1, 1)$ cho $T x = (1, 1) + (-1, 2) = (0, 3)$, nên câu trả lời là “có”. Với $b = (-2, 1)$, lấy $y = (2, 1)$. Các tích của $y$ với các cột là $2$, $3$ và $0$, nên $T^{\mathsf T} y \ge 0$, và $\langle b, y \rangle = -3 < 0$. Vậy câu trả lời là “không”. Vectơ $y$ vuông góc với cột $(-1, 2)$, cột này sinh ra một cạnh của nón $T(K)$.

::: check chk:csep-farkas
1. Hệ $x_1 + x_2 = 1$, $x_2 - x_3 = 2$ có một nghiệm với $x \ge 0$ hay không? Hãy đưa ra một chứng chỉ.
2. Với $T$ và $L$ như trong @ex:csep-image-not-closed, có phải $(1, 5) \in T(L)$ không? Tìm một điểm của $L$ có ảnh là điểm đó.
3. Vì sao bổ đề không cho biết hệ có nghiệm hay không với $b = (0, 1)$ trong @ex:csep-image-not-closed?
:::
