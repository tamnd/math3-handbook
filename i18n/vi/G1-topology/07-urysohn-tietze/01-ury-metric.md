---
title: Trường hợp mêtric
source: content/G1-topology/07-urysohn-tietze/01-ury-metric.md
source_hash: "b5f1fd79"
translator: agent
reviewed_by: ""
---

Cho $A$ và $B$ là hai tập đóng khác rỗng rời nhau của một không gian mêtric $X$. Theo @prop:mcont-urysohn hàm
$$ g(x) = \frac{d(x, A)}{d(x, A) + d(x, B)} $$
liên tục, với $g = 0$ trên $A$ và $g = 1$ trên $B$. Trong một không gian chuẩn tắc không có khoảng cách, nên ta cần một con đường khác để đến một hàm như vậy. Con đường đó đi qua các tập nơi $g$ nhỏ.

## Tập mức

Với $0 < r \le 1$ đặt $U_r = \{ x : g(x) < r \}$. Mỗi $U_r$ mở, vì $g$ liên tục. Mỗi tập đều chứa $A$, và $U_1 = X \setminus B$. Với $r < s$, tập đóng $\{ x : g(x) \le r \}$ chứa $U_r$, nên nó chứa $\overline{U_r}$, và nó nằm trong $U_s$. Vậy
$$ A \subseteq U_r, \qquad \overline{U_r} \subseteq U_s \quad \text{với } r < s, \qquad U_1 = X \setminus B . $$ {#eq:ury-nested}
Hàm $g$ có thể đọc ra từ các tập này: $g(x)$ là cận dưới đúng của các $r$ có $x \in U_r$. Kế hoạch của chứng minh tổng quát là dựng các tập mở có các tính chất @eq:ury-nested chỉ từ tính chuẩn tắc, rồi định nghĩa hàm bằng cận dưới đúng này. Bước thứ hai chỉ cần đếm được tập, và nó đúng trong mọi không gian tôpô.

## Một hàm từ các tập mở lồng nhau

Một tập $D \subseteq [0, 1]$ trù mật trong $[0, 1]$ khi mỗi khoảng mở của $\mathbb{R}$ giao $[0, 1]$ tại nhiều hơn một điểm đều chứa một điểm của $D$. Các số hữu tỉ nhị phân $k/2^n$ với $0 \le k \le 2^n$ tạo thành một tập như vậy.

::: lemma lem:ury-family (Một hàm từ các tập mở lồng nhau)
Cho $X$ là một không gian tôpô, cho $D$ là một tập con trù mật của $[0, 1]$ với $1 \in D$, và cho $(U_r)_{r \in D}$ là các tập mở của $X$ với $\overline{U_r} \subseteq U_s$ mỗi khi $r < s$. Đặt
$$ f(x) = \inf \big( \{ r \in D : x \in U_r \} \cup \{ 1 \} \big) . $$
Khi đó $f \colon X \to [0, 1]$ liên tục. Hơn nữa $f \le r$ trên $\overline{U_r}$, và $f \ge r$ ngoài $U_r$.
:::

::: proof
Trước hết là hai bất đẳng thức. Cho $x \in \overline{U_r}$. Với mỗi $s \in D$ có $s > r$ ta có $x \in \overline{U_r} \subseteq U_s$, nên $f(x) \le s$. Những $s$ như vậy đến gần $r$ bao nhiêu tùy ý khi $r < 1$, nên $f(x) \le r$; khi $r = 1$ chặn này là hiển nhiên. Tiếp theo cho $x \notin U_r$. Với $s < r$ trong $D$ ta có $U_s \subseteq \overline{U_s} \subseteq U_r$, nên $x \notin U_s$. Vậy mỗi $s$ có $x \in U_s$ đều lớn hơn $r$, và $f(x) \ge r$.

Theo @prop:tmap-subbasis-test, chỉ cần chứng minh các tập $f^{-1}([0, a))$ và $f^{-1}((b, 1])$ mở, vì các tập $[0, a)$ và $(b, 1]$ tạo thành một tiền cơ sở của $[0, 1]$. Lấy $0 < a \le 1$; với $a > 1$ tập thứ nhất là $X$. Nếu $f(x) < a$, thì theo định nghĩa của cận dưới đúng, có một $r \in D$ với $r < a$ và $x \in U_r$. Ngược lại, $x \in U_r$ với $r < a$ cho $f(x) \le r < a$. Vậy
$$ f^{-1}([0, a)) = \bigcup_{r \in D, \, r < a} U_r , $$
một hợp của các tập mở. Giờ lấy $0 \le b < 1$. Nếu $f(x) > b$, chọn $r < s$ trong $D$ với $b < r < s < f(x)$. Khi đó $x \notin U_s$, vì nếu không thì $f(x) \le s$, và do đó $x \notin \overline{U_r}$. Ngược lại, $x \notin \overline{U_r}$ với $r > b$ cho $x \notin U_r$ và do đó $f(x) \ge r > b$. Vậy
$$ f^{-1}((b, 1]) = \bigcup_{r \in D, \, r > b} \big( X \setminus \overline{U_r} \big) , $$
lại là một hợp của các tập mở.
:::

Với các tập mức của hàm mêtric $g$, lấy $D = (0, 1]$, bổ đề cho lại $f = g$. Trong trường hợp tổng quát ta sẽ lấy $D$ là các số hữu tỉ nhị phân, vì có thể chọn một tập cho từng số một. Bổ đề không đòi $A \subseteq U_r$ hay $U_1 = X \setminus B$. Các điều kiện này chỉ cố định giá trị của $f$: nếu $A \subseteq U_0$, thì $f = 0$ trên $A$, và nếu $U_1 = X \setminus B$, thì $f = 1$ trên $B$.

::: check chk:ury-metric
1. Cho $X = \mathbb{R}$, $A = \{ 0 \}$ và $B = \{ 1 \}$. Tìm các tập $U_r = \{ g < r \}$ với $0 < r \le 1$.
2. Trong @lem:ury-family lấy $X = \mathbb{R}$ và $U_r = (-\infty, r)$ với $r$ chạy trên các số hữu tỉ nhị phân của $[0, 1]$. Hàm $f$ là gì?
3. Vì sao chứng minh của @lem:ury-family chọn hai điểm $r < s$ giữa $b$ và $f(x)$, mà không chọn một điểm?
:::
