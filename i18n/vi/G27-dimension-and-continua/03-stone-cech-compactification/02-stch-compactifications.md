---
title: "Các compact hóa"
source: content/G27-dimension-and-continua/03-stone-cech-compactification/02-stch-compactifications.md
source_hash: "6459604f"
translator: agent
reviewed_by: ""
---

Mục này sắp thứ tự các compact hóa của một không gian và tìm thấy $\beta X$ ở đỉnh. Mục kết thúc với các tập không điểm, những tập đóng mà từ đó Mục 3.3 dựng $\beta X$.

## Các compact hóa và thứ tự của chúng

::: definition def:stch-compactification (Compact hóa) {lean="none: Mathlib has StoneCech and OnePoint; general compactifications are not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Một **compact hóa** của một không gian $X$ là một cặp $(K, e)$ gồm một không gian Hausdorff compact $K$ và một phép nhúng $e \colon X \to K$ có ảnh trù mật. Tập $K \setminus e(X)$ là phần dư của nó.
:::

Ta thường đồng nhất $X$ với $e(X)$. Các không gian Hausdorff compact và các không gian con của chúng là chính quy hoàn toàn (@thm:sax-compact-normal, @prop:ury-hierarchy). Vậy theo @thm:tych-stone-cech, những không gian có một compact hóa chính là các không gian chính quy hoàn toàn, và ta gọi chúng là các không gian Tychonoff. Chúng là $T_1$ (@def:ury-completely-regular).

Ta viết $X^* = \beta X \setminus X$, đó là **phần dư của compact hóa Stone-Čech**. Với không gian rời rạc $\mathbb{N}$, phần dư này là $\mathbb{N}^*$, tập các siêu lọc tự do (@thm:tych-beta-n).

::: definition def:stch-order (Thứ tự của các compact hóa) {lean="none: Mathlib has StoneCech and OnePoint; the order is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Cho $(K_1, e_1)$ và $(K_2, e_2)$ là các compact hóa của $X$. Ta viết $(K_1, e_1) \ge (K_2, e_2)$ khi có một ánh xạ liên tục $g \colon K_1 \to K_2$ với $g \circ e_1 = e_2$. Hai compact hóa là tương đương khi có một ánh xạ $g$ như vậy mà $g$ là một phép đồng phôi.
:::

::: proposition prop:stch-order (Các tính chất của thứ tự) {lean="none: Mathlib has StoneCech and OnePoint; the order is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Cho $X$ là một không gian Tychonoff.

1. Một ánh xạ $g$ như trong @def:stch-order là duy nhất, và nó ánh xạ $K_1$ lên $K_2$.
2. Compact hóa Stone-Čech lớn hơn hoặc bằng mỗi compact hóa của $X$.
3. Nếu $X$ compact địa phương và không compact thì mỗi compact hóa $(K, e)$ của $X$ lớn hơn hoặc bằng compact hóa một điểm, và $e(X)$ mở trong $K$.
:::

::: proof
1. Hai ánh xạ như vậy trùng nhau trên tập trù mật $e_1(X)$, và $K_2$ là một không gian Hausdorff, nên chúng bằng nhau. Ảnh $g(K_1)$ compact, nên đóng, và nó chứa tập trù mật $e_2(X)$.

2. Theo @def:tych-stone-cech, ánh xạ $e \colon X \to K$ mở rộng thành một ánh xạ liên tục $\bar{e} \colon \beta X \to K$ với $\bar{e} \circ \iota = e$.

3. Cho $x \in X$, và cho $U \ni x$ là một tập mở có bao đóng $C$ compact trong $X$ (theo @def:tcpt-locally-compact, $x \in U \subseteq D$ với một tập compact $D$; tập $D$ đóng vì $X$ là một không gian Hausdorff, nên $C = \overline{U} \subseteq D$ compact). Viết $e(U) = V \cap e(X)$ với $V$ mở trong $K$. Vì $e(X)$ trù mật và $e(C)$ đóng, ta có $V \subseteq \overline{e(U)} \subseteq e(C)$. Vậy $e(X)$ mở. Cho $g$ bằng $e^{-1}$ trên $e(X)$ và bằng $\infty$ trên $K \setminus e(X)$. Ánh xạ này liên tục trên tập mở $e(X)$. Một lân cận của $\infty$ chứa một tập $(X \setminus C) \cup \{ \infty \}$ với $C$ compact (@def:tcpt-one-point), và nghịch ảnh của tập đó là tập mở $K \setminus e(C)$. Vậy $g$ liên tục.
:::

Với $X = (0, 1)$, bốn compact hóa của Mục 3.1 tạo thành một xích (@fig:stch-order): đường tròn nằm ở đáy theo phần 3, và $\beta (0, 1)$ nằm ở đỉnh theo phần 2. Không ánh xạ nào trong xích là đơn ánh, nên không có hai compact hóa nào trong đó tương đương với nhau.

::: figure fig:stch-order {fig=g27-stch-order width=0.9}
Thứ tự của bốn compact hóa của $(0, 1)$. Mỗi mũi tên là một ánh xạ liên tục lên không gian kế tiếp, và ánh xạ này là ánh xạ đồng nhất trên $(0, 1)$. Ánh xạ từ $S$ tới $[0, 1]$ là tọa độ thứ nhất, và ánh xạ từ $[0, 1]$ tới $S^1$ dán hai đầu mút lại với nhau.
:::

## Các tập con nhúng C\*

::: definition def:stch-c-embedded (Tập nhúng C* và tập nhúng C) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Cho $A$ là một không gian con của một không gian $X$. Tập $A$ **nhúng C*** trong $X$ khi mỗi hàm liên tục bị chặn $f \colon A \to \mathbb{R}$ là thu hẹp của một hàm liên tục $g \colon X \to \mathbb{R}$. Tập $A$ nhúng C khi điều này đúng với mọi hàm liên tục $f \colon A \to \mathbb{R}$.
:::

Nếu $\lvert f \rvert \le M$ và $g$ mở rộng $f$ thì $\max(-M, \min(g, M))$ là một mở rộng bị chặn. Theo định lý Tietze (@thm:ury-tietze, @thm:ury-tietze-unbounded), một tập con đóng của một không gian chuẩn tắc là nhúng C. Khoảng $(0, 1)$ không nhúng C* trong $[0, 1]$.

::: proposition prop:stch-c-star-criterion (Nhận biết compact hóa Stone-Čech qua phép nhúng C*) {lean="none: Mathlib defines StoneCech by ultrafilters; this criterion is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Cho $(K, e)$ là một compact hóa của một không gian Tychonoff $X$. Khi đó $(K, e)$ là một compact hóa Stone-Čech của $X$ theo nghĩa của @def:tych-stone-cech khi và chỉ khi $e(X)$ nhúng C* trong $K$.
:::

::: proof
Nếu $(K, e)$ là một compact hóa Stone-Čech và $f \colon e(X) \to [-M, M]$ liên tục thì mở rộng của $f \circ e$ lên $K$ là một mở rộng của $f$.

Ngược lại, cho $e(X)$ nhúng C*, và cho $f \colon X \to L$ liên tục, với $L$ compact và Hausdorff. Theo @thm:ury-cube-embedding có một phép nhúng $j \colon L \to [0, 1]^S$. Mỗi tọa độ $j_s \circ f \circ e^{-1}$ mở rộng thành một hàm liên tục trên $K$ có giá trị trong $[0, 1]$, như ở trên. Gộp lại, các hàm này tạo thành một ánh xạ liên tục $F \colon K \to [0, 1]^S$ với $F \circ e = j \circ f$. Vì $j(L)$ đóng nên
$$ F(K) = F\bigl(\overline{e(X)}\bigr) \subseteq \overline{F(e(X))} \subseteq j(L) . $$
Vậy $\bar{f} = j^{-1} \circ F$ liên tục và $\bar{f} \circ e = f$. Ánh xạ này là duy nhất, vì $e(X)$ trù mật.
:::

## Tập không điểm

::: definition def:stch-zero-set (Tập không điểm) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Cho $X$ là một không gian và $f \colon X \to \mathbb{R}$ liên tục. **Tập không điểm** của $f$ là $Z(f) = \{ x \in X : f(x) = 0 \}$. Phần bù của nó là một tập đối không điểm. Hai tập $A, B \subseteq X$ là tách hoàn toàn khi có một hàm liên tục $h \colon X \to [0, 1]$ với $h = 0$ trên $A$ và $h = 1$ trên $B$.
:::

::: lemma lem:stch-zero-sets (Đại số của các tập không điểm) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Cho $X$ là một không gian và $f, g, f_1, f_2, \dots$ là các hàm thực liên tục trên $X$.

1. $Z(f) = Z(\min(\lvert f \rvert, 1))$, nên mỗi tập không điểm là tập không điểm của một hàm có giá trị trong $[0, 1]$.
2. $Z(f) \cup Z(g) = Z(f g)$ và $Z(f) \cap Z(g) = Z(\lvert f \rvert + \lvert g \rvert)$. Một giao đếm được của các tập không điểm là một tập không điểm.
3. Với $r \in \mathbb{R}$, các tập $\{ f \ge r \}$ và $\{ f \le r \}$ là các tập không điểm.
4. Hai tập không điểm rời nhau $Z_1, Z_2$ thì tách hoàn toàn. Có các tập không điểm $W_1, W_2$ với $W_1 \cup W_2 = X$, $W_1 \cap Z_1 = \varnothing$ và $W_2 \cap Z_2 = \varnothing$.
5. Cho $X$ là một không gian Tychonoff, $F \subseteq X$ đóng và $x \notin F$. Có một tập không điểm $W \supseteq F$ với $x \notin W$. Vậy mỗi tập đóng là một giao của các tập không điểm.
:::

::: proof
1. Hai hàm triệt tiêu tại cùng những điểm.

2. Hai khẳng định đầu là rõ ràng. Với trường hợp đếm được, theo phần 1, ta lấy $0 \le g_n \le 1$ với $Z(g_n) = Z(f_n)$. Chuỗi $g = \sum_{n \ge 1} 2^{-n} g_n$ hội tụ đều, nên $g$ liên tục, và $Z(g) = \bigcap_n Z(g_n)$.

3. $\{ f \ge r \} = Z(\min(f - r, 0))$ và $\{ f \le r \} = Z(\max(f - r, 0))$.

4. Viết $Z_1 = Z(f)$ và $Z_2 = Z(g)$ với $f, g \ge 0$. Khi đó $f + g > 0$, và $h = f / (f + g)$ tách $Z_1$ và $Z_2$. Đặt $W_1 = \{ h \ge \tfrac12 \}$ và $W_2 = \{ h \le \tfrac12 \}$.

5. Theo @def:ury-completely-regular có một hàm liên tục $f \colon X \to [0, 1]$ với $f(x) = 0$ và $f = 1$ trên $F$. Đặt $W = \{ f \ge \tfrac12 \}$.
:::

Trong một không gian mêtric, mỗi tập đóng là một tập không điểm (@exr:stch-metric-zero), nhưng $\{ \omega_1 \}$ không phải là một tập không điểm của $[0, \omega_1]$.

::: check chk:stch-compactifications
1. Vì sao các compact hóa $[0, 1]$ và $S^1$ của $(0, 1)$ không tương đương?
2. Tìm một hàm liên tục trên $\mathbb{R}$ có tập không điểm là $\mathbb{Z}$, và một hàm có tập không điểm là $[0, \infty)$.
3. Chỉ ra rằng $\{ \omega_1 \}$ không phải là một tập không điểm của $[0, \omega_1]$. Hãy dùng hai sự kiện: một tập không điểm là một giao đếm được của các tập mở, và một tập đếm được các số thứ tự đếm được có cận trên đúng đếm được.
:::
