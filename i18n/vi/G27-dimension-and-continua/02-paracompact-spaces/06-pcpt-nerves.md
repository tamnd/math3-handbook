---
title: "Thần kinh và ánh xạ chính tắc"
source: content/G27-dimension-and-continua/02-paracompact-spaces/06-pcpt-nerves.md
source_hash: "223c9def"
translator: agent
reviewed_by: ""
---

Một phủ cho một phức đơn hình, gọi là thần kinh của phủ, và một phân hoạch đơn vị ánh xạ không gian vào phức đó. Ánh xạ này chuyển các câu hỏi về phủ thành các câu hỏi về phức.

::: definition def:pcpt-nerve (Thần kinh của một phủ) {lean="none: Mathlib has no nerve of a cover; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Cho $\mathcal{U} = (U_s)_{s \in S}$ là một phủ của một tập $X$ bởi các tập khác rỗng. **Thần kinh** $N(\mathcal{U})$ là phức đơn hình trên $S$ (@def:shom-simplicial-complex) có các đơn hình là các tập hữu hạn khác rỗng $\sigma \subseteq S$ với $\bigcap_{s \in \sigma} U_s \neq \emptyset$.
:::

Mỗi $U_s$ khác rỗng, nên mỗi tập một điểm $\{ s \}$ là một đơn hình. Một tập con khác rỗng của một đơn hình là một đơn hình, vì giao của ít tập hơn thì lớn hơn.

::: example ex:pcpt-circle-nerve (Các cung của một đường tròn)
Phủ đường tròn $S^1$ bởi ba cung mở $U_0, U_1, U_2$, mỗi cung dài hơn một phần ba đường tròn một chút. Hai cung bất kỳ chồng lên nhau, và không có điểm nào nằm trong cả ba. Thần kinh có ba đỉnh, ba cạnh và không có tam giác, nên không gian của nó là biên của một tam giác, lại là một đường tròn (@fig:pcpt-nerve vẽ cùng phủ này, được làm dày thành một hình vành khăn). Hai cung mở phủ $S^1$ cho thần kinh là một cạnh duy nhất, và vòng bị mất.
:::

::: figure fig:pcpt-nerve {fig=g27-pcpt-nerve width=0.9}
(a) Một hình vành khăn, tức là một đường tròn dày, được phủ bởi ba dải mở. Hai dải bất kỳ giao nhau và không có điểm nào nằm trong cả ba, nên thần kinh là biên của một tam giác. (b) Ba đĩa có một điểm chung, và thần kinh của chúng là một tam giác đặc.
:::

## Không gian của một phức

G5 đặt không gian của một phức hữu hạn trong $\mathbb{R}^{m+1}$. Một thần kinh có thể có vô hạn đỉnh, nên ta dùng các hàm trên tập đỉnh.

::: definition def:pcpt-space (Không gian của một phức đơn hình) {lean="none: Mathlib has no geometric realization of a simplicial complex with these two topologies; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Cho $\mathcal{K}$ là một phức đơn hình trên một tập $V$. Không gian $|\mathcal{K}|$ của nó là tập các hàm $t \colon V \to [0, 1]$ có tập mang $\{ v : t_v > 0 \}$ là một đơn hình của $\mathcal{K}$ và có tổng các giá trị bằng $1$. Với một đơn hình $\sigma$, đơn hình đóng $|\sigma|$ là tập các $t \in |\mathcal{K}|$ sao cho $t_v = 0$ với mọi $v \notin \sigma$.

1. *Tôpô mêtric* sinh bởi khoảng cách $d(t, t') = \sum_{v \in V} |t_v - t'_v|$. Ta viết $|\mathcal{K}|_m$.
2. Trong *tôpô yếu*, một tập $A$ là đóng khi $A \cap |\sigma|$ đóng trong $|\sigma|_m$ với mỗi đơn hình $\sigma$. Ta viết $|\mathcal{K}|_w$.
:::

Tổng trong $d$ chỉ có hữu hạn số hạng khác không. Mỗi tọa độ $t \mapsto t_v$ liên tục trên $|\mathcal{K}|_m$, vì $|t_v - t'_v| \le d(t, t')$. Nếu $\sigma$ có $n + 1$ đỉnh thì $|\sigma|_m$ là đơn hình chuẩn của $\mathbb{R}^{n+1}$ với khoảng cách của chuẩn $\ell^1$, nên nó compact.

Với $V = \{ 0, 1, \ldots, m \}$, ánh xạ $t \mapsto \sum_v t_v e_v$ là một song ánh từ $|\mathcal{K}|$ lên không gian của G5, và $d$ trở thành khoảng cách của chuẩn $\ell^1$ trên $\mathbb{R}^{m+1}$. Mọi chuẩn trên $\mathbb{R}^{m+1}$ đều tương đương, nên $|\mathcal{K}|_m$ là không gian của G5, tức là đa diện của $\mathcal{K}$. Tôpô yếu ở đây cũng là tôpô đó: nếu mỗi $A \cap |\sigma|$ đóng thì $A$ là hợp hữu hạn của các tập compact, nên $A$ đóng. Với một phức vô hạn, tôpô yếu là tôpô của một phức CW (@def:cw-complex). Trong tôpô đó, một tập là đóng khi nó giao bao đóng của mỗi ô theo một tập đóng [@hatcher2002, Appendix].

Một tập đóng trong $|\mathcal{K}|_m$ giao mỗi $|\sigma|$ theo một tập đóng, vì thu hẹp của $d$ là khoảng cách của $|\sigma|_m$. Vậy ánh xạ đồng nhất $|\mathcal{K}|_w \to |\mathcal{K}|_m$ liên tục. Ánh xạ ngược của nó không nhất thiết liên tục. Lấy các cạnh $\{ 0, n \}$ với $n \ge 1$, và cho $p_n$ là điểm có $t_0 = 1 - 1/n$ và $t_n = 1/n$. Khi đó $p_n$ dần tới đỉnh $0$ trong $|\mathcal{K}|_m$. Tập tất cả các $p_n$ giao mỗi đơn hình đóng tại nhiều nhất một điểm, nên nó đóng trong $|\mathcal{K}|_w$.

## Ánh xạ chính tắc

::: definition def:pcpt-canonical (Ánh xạ chính tắc vào thần kinh) {lean="none: Mathlib has no nerve of a cover; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Cho $\mathcal{U} = (U_s)_{s \in S}$ là một phủ mở của một không gian $X$ bởi các tập khác rỗng, và cho $(\varphi_s)_{s \in S}$ là một phân hoạch đơn vị phụ thuộc $\mathcal{U}$, với các giá hữu hạn địa phương như trong G1 (@thm:metz-partition). **Ánh xạ chính tắc vào thần kinh** là ánh xạ $\varphi \colon X \to |N(\mathcal{U})|$ với $\varphi(x) = (\varphi_s(x))_{s \in S}$.
:::

Ánh xạ này được định nghĩa đúng đắn. Các giá hữu hạn địa phương, nên chỉ có hữu hạn giá trị $\varphi_s(x)$ dương. Nếu $\varphi_s(x) > 0$ thì $x \in \operatorname{supp} \varphi_s \subseteq U_s$. Vậy $x$ nằm trong mỗi $U_s$ với $s$ thuộc tập mang của $\varphi(x)$, và tập mang này là một đơn hình của thần kinh. Tổng các tọa độ bằng $1$.

::: example ex:pcpt-interval-canonical (Bốn khoảng)
Trên $X = [0, 3]$, lấy $U_0 = [0, 1)$, $U_1 = (0, 2)$, $U_2 = (1, 3)$ và $U_3 = (2, 3]$. Chỉ các tập liên tiếp mới giao nhau, nên thần kinh là đường đi có các cạnh $\{ 0, 1 \}$, $\{ 1, 2 \}$ và $\{ 2, 3 \}$. Cho $h(x) = \min(1, \max(0, 3x - 1))$; hàm này tăng từ $0$ tại $1/3$ đến $1$ tại $2/3$. Đặt

$$ \begin{aligned} \varphi_0(x) &= 1 - h(x), & \varphi_1(x) &= h(x) - h(x - 1), \\ \varphi_2(x) &= h(x - 1) - h(x - 2), & \varphi_3(x) &= h(x - 2). \end{aligned} $$

Tổng này rút gọn liên tiếp thành $1$. Các giá $[0, 2/3]$, $[1/3, 5/3]$, $[4/3, 8/3]$ và $[7/3, 3]$ nằm trong $U_0, U_1, U_2, U_3$. Ánh xạ chính tắc đưa $[0, 1/3]$ tới đỉnh $0$, đưa $[1/3, 2/3]$ lên cạnh $\{ 0, 1 \}$, dừng ở đỉnh $1$ trên $[2/3, 4/3]$, và cứ thế tiếp tục (@fig:pcpt-canonical).
:::

::: figure fig:pcpt-canonical {fig=g27-pcpt-canonical width=0.9}
(a) Bốn hàm $\varphi_0, \ldots, \varphi_3$ của phân hoạch đơn vị trên $[0, 3]$. (b) Thần kinh, một đường đi có bốn đỉnh. Ánh xạ chính tắc dừng ở mỗi đỉnh trên một khoảng và chạy dọc mỗi cạnh trên một khoảng.
:::

::: theorem thm:pcpt-nerve-map (Ánh xạ chính tắc là liên tục) {lean="none: Mathlib has no nerve of a cover; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Cho $\mathcal{U} = (U_s)_{s \in S}$ là một phủ mở của một không gian $X$ bởi các tập khác rỗng, cho $(\varphi_s)_{s \in S}$ là một phân hoạch đơn vị phụ thuộc $\mathcal{U}$, và cho $\varphi$ là ánh xạ chính tắc. Khi đó:

1. $\varphi$ liên tục vào $|N(\mathcal{U})|_m$;
2. $\varphi$ liên tục vào $|N(\mathcal{U})|_w$;
3. $\varphi^{-1}(\operatorname{St} s) \subseteq U_s$ với mỗi $s \in S$, trong đó $\operatorname{St} s = \{ t : t_s > 0 \}$ là sao mở của đỉnh $s$ (@def:lef-star).

Đặc biệt, mỗi phủ mở của một không gian Hausdorff paracompact bởi các tập khác rỗng có một ánh xạ chính tắc liên tục.
:::

Chứng minh có một kế hoạch gồm bốn ý. Một điểm có một lân cận chỉ giao hữu hạn giá. Gần điểm đó, ánh xạ chỉ có hữu hạn tọa độ khác không, mỗi tọa độ liên tục, nên ánh xạ liên tục với khoảng cách $\ell^1$. Gần điểm đó, ảnh nằm trong một phức con hữu hạn, và trên đó hai tôpô trùng nhau. Một điểm với $\varphi_s(x) > 0$ nằm trong $U_s$.

::: proof
Cố định $x \in X$. Các giá hữu hạn địa phương, nên $x$ có một lân cận mở $N$ chỉ giao $\operatorname{supp} \varphi_s$ với $s$ thuộc một tập hữu hạn $F$. Với $y \in N$ và $s \notin F$, ta có $\varphi_s(y) = 0$.

*Phần 1.* Với $y \in N$, ta có $d(\varphi(y), \varphi(x)) = \sum_{s \in F} |\varphi_s(y) - \varphi_s(x)|$. Đây là một tổng hữu hạn các hàm liên tục theo $y$ và bằng $0$ tại $y = x$. Vậy nó dần tới $0$ khi $y \to x$, và $\varphi$ liên tục tại $x$.

*Phần 3.* Nếu $\varphi(y) \in \operatorname{St} s$ thì $\varphi_s(y) > 0$, nên $y \in \operatorname{supp} \varphi_s \subseteq U_s$.

*Phần 2.* Cho $A$ đóng trong $|N(\mathcal{U})|_w$. Với $y \in N$, tập mang của $\varphi(y)$ là một đơn hình nằm trong $F$. Vậy $\varphi(N)$ nằm trong hợp $L$ của các đơn hình đóng $|\sigma|$ với $\sigma \subseteq F$, và chỉ có hữu hạn đơn hình như vậy. Ở đây ta lại dùng tính hữu hạn địa phương của các giá. Mỗi tập $A \cap |\sigma|$ đóng trong không gian compact $|\sigma|_m$, nên nó compact, và do đó nó đóng trong $|N(\mathcal{U})|_m$. Vậy $A \cap L$ đóng trong $|N(\mathcal{U})|_m$. Theo phần 1, tập $\varphi^{-1}(A) \cap N$ đóng trong $N$, vì nó là nghịch ảnh của $A \cap L$ qua thu hẹp của $\varphi$ trên $N$.

Vậy mỗi điểm có một lân cận mở $N$ sao cho $\varphi^{-1}(A) \cap N$ đóng trong $N$. Khi đó $\varphi^{-1}(A)$ đóng trong $X$. Thật vậy, cho $z \notin \varphi^{-1}(A)$ và lấy $N$ ứng với $z$. Tập $N \setminus \varphi^{-1}(A)$ mở trong $N$, nên nó mở trong $X$. Tập này chứa $z$ và không giao $\varphi^{-1}(A)$. Vậy $\varphi$ liên tục vào $|N(\mathcal{U})|_w$.

Câu cuối suy ra từ các phần 1 và 2, vì một không gian Hausdorff paracompact có một phân hoạch đơn vị phụ thuộc mỗi phủ mở (@thm:metz-partition).
:::

Phủ $\mathcal{U}$ không nhất thiết hữu hạn địa phương; định lý chỉ đòi hỏi các giá hữu hạn địa phương. Theo phần 3, các tập $\varphi^{-1}(\operatorname{St} s)$ tạo thành một phủ mở của $X$, và phủ này mịn hơn $\mathcal{U}$.

::: check chk:pcpt-nerves
1. Thần kinh của phủ của $\mathbb{R}$ bởi các khoảng $(n - 1, n + 1)$ với $n \in \mathbb{Z}$ là gì?
2. Vì sao @def:pcpt-nerve đòi hỏi mỗi $U_s$ khác rỗng?
3. Trong @ex:pcpt-interval-canonical, những điểm nào đi tới đỉnh $1$, và $\varphi^{-1}(\operatorname{St} 1)$ là gì?
:::
