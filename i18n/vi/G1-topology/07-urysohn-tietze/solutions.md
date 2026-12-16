---
title: Lời giải
source: content/G1-topology/07-urysohn-tietze/solutions.md
source_hash: "7e155212"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ury-metric
1. Ở đây $g(x) = |x|/(|x| + |x - 1|)$. Trên $[0, 1]$ hàm này là $x$. Với $x < 0$ nó là $-x/(1 - 2x) < \tfrac12$, và với $x > 1$ nó là $x/(2x - 1) > \tfrac12$. Vậy $U_r = \{ x < 0 : -x < r(1 - 2x) \} \cup [0, r)$. Với $r < \tfrac12$ điều kiện $-x(1 - 2r) < r$ cho $U_r = (-r/(1 - 2r), r)$, và $U_{1/2} = (-\infty, \tfrac12)$. Với $\tfrac12 < r < 1$ các điểm $x > 1$ có $x < r(2x - 1)$ là các điểm có $x > r/(2r - 1)$, nên $U_r = (-\infty, r) \cup (r/(2r - 1), \infty)$, và $U_1 = \mathbb{R} \setminus \{ 1 \}$.
2. Một điểm $x < 1$ thuộc $U_r$ khi và chỉ khi $r > x$, nên $f(x) = \max(x, 0)$ với $x < 1$, và $f(x) = 1$ với $x \ge 1$. Điều kiện bao đóng $\overline{U_r} = (-\infty, r] \subseteq U_s$ đúng với $r < s$.
3. Điểm $s$ cho $x \notin U_s$. Cần điểm $r$ để tập mở $X \setminus \overline{U_r}$ chứa $x$: điều kiện $\overline{U_r} \subseteq U_s$ biến $x \notin U_s$ thành $x \notin \overline{U_r}$. Với một điểm ta chỉ biết $x \notin U_s$, mà phần bù của $U_s$ không nhất thiết mở.
:::

::: answer chk:ury-lemma
1. Các tập $U_{1/4}$ và $U_{3/4}$, với $\overline{U_0} \subseteq U_{1/4} \subseteq \overline{U_{1/4}} \subseteq U_{1/2}$ và $\overline{U_{1/2}} \subseteq U_{3/4} \subseteq \overline{U_{3/4}} \subseteq U_1$.
2. Lấy $U_r = [0, \tfrac54 + \tfrac34 r)$. Khi đó $U_0 = [0, \tfrac54)$ chứa $A$, $U_1 = [0, 2) = X \setminus B$, và $\overline{U_r} = [0, \tfrac54 + \tfrac34 r]$ nằm trong $U_s$ với $r < s$. Chúng xác định $f = 0$ trên $[0, \tfrac54]$, $f(x) = (4x - 5)/3$ trên $[\tfrac54, 2]$ và $f = 1$ trên $[2, 3]$.
3. Mỗi $U_{k+1}$ chứa bao đóng của $U_k$, nên khi $U_k$ không phải toàn lưới thì tập sau có ít nhất thêm một điểm ảnh so với $U_k$. $2^n$ bước từ $U_0$ đến $U_{2^n}$ cần ít nhất $2^n$ điểm ảnh giữa $A$ và $B$, mà một lưới hữu hạn chỉ có hữu hạn điểm ảnh.
:::

::: answer chk:ury-tietze
1. Hàm $F = 1$ trên $(-\infty, 0]$, $F(x) = 1 - 2x$ trên $[0, 1]$ và $F = -1$ trên $[1, \infty)$.
2. Trong bước: các tập $A_-$ và $A_+$ đóng trong $A$, và chúng phải đóng trong $X$ để áp dụng được @thm:ury-urysohn.
3. Trên $A$ sai số $|f - S_N|$ chỉ nhiều nhất là $(\tfrac23)^N$, và nó không nhất thiết bằng $0$. Tổng $F$ là giới hạn của $S_N$, và trên $A$ các sai số dần về $0$, nên tại đó $F = f$.
:::

::: answer chk:ury-partitions
1. Tập nơi hàm khác $0$ là $(0, \pi)$, nên giá là $[0, \pi]$.
2. Các tập $W_1, \dots, W_n$ phủ $X$, nên một điểm $x$ nằm trong một $W_i$ nào đó. Tại đó $\psi_i(x) = 1$, và các số hạng khác ít nhất bằng $0$.
3. Ánh xạ thương đơn ánh trên mỗi bản sao của $\mathbb{R}$ và là ánh xạ mở, nên nó ánh xạ mỗi bản sao một cách đồng phôi lên một tập mở, và hai tập này phủ đường thẳng có hai gốc.
:::

::: answer chk:ury-completely-regular
1. Để dùng @thm:ury-urysohn cho $\{ x \}$ và $F$, tập $\{ x \}$ phải đóng.
2. Không. Nó không chính quy theo @ex:sax-k-line, mà một không gian chính quy hoàn toàn thì chính quy theo @prop:ury-hierarchy.
3. Tập $\{ y \}$ đóng và không chứa $x$, nên có một hàm liên tục $f \colon X \to [0, 1]$ với $f(x) = 0$ và $f(y) = 1$. Tọa độ $f$ của $e(x)$ là $0$, còn của $e(y)$ là $1$.
:::

## Bài tập

::: solution exr:ury-metric-formula
Các khoảng cách là $d(x, A) = \max(x, 0)$, và $d(x, B) = 2 - x$ với $x \le 2$, bằng $0$ trên $[2, 3]$ và bằng $x - 3$ với $x \ge 3$. Vậy $g = 0$ trên $(-\infty, 0]$, $g(x) = x/2$ trên $[0, 2]$, $g = 1$ trên $[2, 3]$ và $g(x) = x/(2x - 3)$ với $x \ge 3$. Trên $[3, \infty)$ hàm giảm từ $1$ về phía $\tfrac12$ và luôn lớn hơn $\tfrac12$. Vậy $\{ g < \tfrac14 \} = (-\infty, \tfrac12)$ và $\{ g < \tfrac12 \} = (-\infty, 1)$. Với $x > 3$, $x/(2x - 3) < \tfrac34$ khi và chỉ khi $x > \tfrac92$, nên $\{ g < \tfrac34 \} = (-\infty, \tfrac32) \cup (\tfrac92, \infty)$.
:::

::: solution exr:ury-partition-03
Cho $\varphi_1 = 1$ trên $[0, \tfrac54]$, $\varphi_1(x) = \tfrac72 - 2x$ trên $[\tfrac54, \tfrac74]$ và $\varphi_1 = 0$ trên $[\tfrac74, 3]$, và cho $\varphi_2 = 1 - \varphi_1$. Cả hai đều liên tục với giá trị trong $[0, 1]$. Giá của $\varphi_1$ là $[0, \tfrac74] \subseteq [0, 2)$, và giá của $\varphi_2$ là $[\tfrac54, 3] \subseteq (1, 3]$.
:::

::: solution exr:ury-supports
1. Hàm khác $0$ đúng trên $(-1, 1)$, nên giá là $[-1, 1]$.
2. Hàm bằng $0$ tại $0$ và tại các điểm $1/(k\pi)$ với $k$ là một số nguyên khác không. Tập nơi hàm khác $0$ trù mật trong $\mathbb{R}$, nên giá là $\mathbb{R}$.
3. Hàm khác $0$ đúng trên $(0, \infty)$, nên giá là $[0, \infty)$.
:::

::: solution exr:ury-converse-proof
Cho $A$ và $B$ là hai tập đóng rời nhau, và cho $f$ như trong phát biểu. Các tập $U = f^{-1}([0, \tfrac12))$ và $V = f^{-1}((\tfrac12, 1])$ mở, vì $f$ liên tục. Chúng rời nhau, $A \subseteq U$ vì $f = 0$ trên $A$, và $B \subseteq V$ vì $f = 1$ trên $B$. Cùng với tính chất $T_1$, $X$ chuẩn tắc.
:::

::: solution exr:ury-cr-regular
Cho $X$ chính quy hoàn toàn, $F$ đóng và $x \notin F$. Lấy $f$ với $f(x) = 0$ và $f = 1$ trên $F$. Khi đó $f^{-1}([0, \tfrac12))$ và $f^{-1}((\tfrac12, 1])$ là các tập mở rời nhau chứa $x$ và $F$. Cùng với tính chất $T_1$, $X$ chính quy.
:::

::: solution exr:ury-extend-gap
Các khe là $(-\infty, 0)$, $(0, 1)$, $(1, 2)$ và $(3, \infty)$. Phương pháp cho $F = 1$ trên $(-\infty, 0]$, $F(x) = 1 - 2x$ trên $[0, 1]$, $F = -1$ trên $[1, 2]$, vì $f(2) = -1$, rồi $F(x) = 2x - 5$ trên $[2, 3]$ và $F = 1$ trên $[3, \infty)$. Các mảnh khớp nhau tại các đầu mút, nên $F$ liên tục theo @thm:tmap-pasting, và $|F| \le 1$. Một mở rộng thứ hai thay $1 - 2x$ trên $[0, 1]$ bằng $\cos \pi x$, hàm này cũng đi từ $1$ đến $-1$ và nằm trong $[-1, 1]$.
:::

::: solution exr:ury-tietze-normal
Cho $A$ và $B$ là hai tập đóng rời nhau. Hàm $f$ với $f = 0$ trên $A$ và $f = 1$ trên $B$ liên tục trên tập đóng $A \cup B$, theo @thm:tmap-pasting, vì $A$ và $B$ đóng trong $A \cup B$. Theo giả thiết nó mở rộng thành một hàm liên tục $F \colon X \to [0, 1]$. Khi đó $X$ chuẩn tắc theo @prop:ury-converse.
:::

::: solution exr:ury-sorgenfrey-cr
Đường thẳng Sorgenfrey là một không gian $T_1$, vì nó chính quy. Cho $F$ đóng và $x \notin F$. Một tập cơ sở $[x, b)$ nằm trong tập mở $X \setminus F$. Cho $f = 0$ trên $[x, b)$ và $f = 1$ ở mọi nơi khác. Tập $[x, b)$ mở, và nó đóng vì phần bù $(-\infty, x) \cup [b, \infty)$ của nó mở. Vậy nghịch ảnh của mỗi tập qua $f$ là một trong các tập $\varnothing$, $[x, b)$, phần bù của nó và $\mathbb{R}$, tất cả đều mở, và $f$ liên tục. Trên $\mathbb{R}$ tập $[x, b)$ không mở, nên $f$ không liên tục ở đó: nó nhảy tại $x$.
:::

::: solution exr:ury-dyadic-compute
1. Hai tập là hợp của các cột nguyên. Bao đóng và khoảng cách theo bước của một hợp các cột lại là hợp của các cột, nên mỗi $U_k$ là một hợp các cột, và hàm chỉ phụ thuộc vào $x$. Ở độ sâu $3$ các giá trị thay đổi tại các cột $7, 20, 33, 46, 60, 73, 87$ và $100$, cách nhau khoảng $13$ cột, và ở độ sâu $6$ thì khoảng mỗi $1.7$ cột.
2. Tập $U_0$ là bao đóng của $A$, các cột $x \le 6$, và $U_{128}$ là phần bù của $B$, các cột $x \le 113$. Mỗi bước trong $128$ bước thêm ít nhất một cột, nhưng từ $7$ đến $113$ chỉ có $107$ cột.
3. Tính theo bước, $d(x, A) = x - 5$ và $d(x, B) = 114 - x$ giữa hai dải, nên hàm mêtric là $(x - 5)/109$. Ở độ sâu $6$ hai hàm khác nhau ít hơn $0.03$ tại mỗi cột, và khoảng $0.13$ ở độ sâu $3$. Sự khác biệt đến từ việc làm tròn về các bội của $1/2^n$ và từ các bao đóng trong cách dựng.
:::

::: solution exr:ury-lean
Nghịch ảnh của $(-\infty, \tfrac12)$ và $(\tfrac12, \infty)$ qua hàm Urysohn là các tập mở cần tìm.

```lean
example {X : Type*} [TopologicalSpace X] [NormalSpace X] {s t : Set X}
    (hs : IsClosed s) (ht : IsClosed t) (hd : Disjoint s t) :
    ∃ U V : Set X, IsOpen U ∧ IsOpen V ∧ s ⊆ U ∧ t ⊆ V ∧ Disjoint U V := by
  obtain ⟨f, hfs, hft, -⟩ := exists_continuous_zero_one_of_isClosed hs ht hd
  refine ⟨f ⁻¹' Set.Iio (1 / 2), f ⁻¹' Set.Ioi (1 / 2),
    isOpen_Iio.preimage f.continuous, isOpen_Ioi.preimage f.continuous, ?_, ?_, ?_⟩
  · intro x hx
    have h0 : f x = 0 := by simpa using hfs hx
    show f x < 1 / 2
    rw [h0]
    norm_num
  · intro x hx
    have h1 : f x = 1 := by simpa using hft hx
    show (1 : ℝ) / 2 < f x
    rw [h1]
    norm_num
  · rw [Set.disjoint_left]
    intro x hx hx'
    exact lt_asymm (show f x < 1 / 2 from hx) (show (1 : ℝ) / 2 < f x from hx')
```
:::

::: solution exr:ury-manifold-proof
1. Cho $g_i = \varphi_i h_i$ trên $U_i$ và $g_i = 0$ trên $X \setminus \operatorname{supp} \varphi_i$. Trên phần giao $\varphi_i = 0$, nên hai quy tắc khớp nhau. Hai tập này mở và phủ $X$, vì $\operatorname{supp} \varphi_i \subseteq U_i$. Mỗi quy tắc liên tục trên tập của nó, nên $g_i$ liên tục theo @thm:tmap-pasting.
2. Cho $F(x) = F(y)$. Vì $\sum_i \varphi_i(x) = 1$, có một $\varphi_i(x) > 0$, và khi đó $\varphi_i(y) = \varphi_i(x) > 0$. Vậy $x$ và $y$ nằm trong $\operatorname{supp} \varphi_i \subseteq U_i$, và $\varphi_i(x) h_i(x) = \varphi_i(y) h_i(y)$ cho $h_i(x) = h_i(y)$. Bản đồ $h_i$ đơn ánh, nên $x = y$.
3. Ánh xạ $F$ là một song ánh liên tục từ không gian compact $X$ lên ảnh của nó, một không gian Hausdorff. Theo @thm:tcpt-homeomorphism nó là một phép đồng phôi lên ảnh, nên nó là một phép nhúng.
:::

::: solution exr:ury-cube-proof
1. Khoảng $[0, 1]$ là một không gian mêtric, nên nó chuẩn tắc theo @thm:sax-metric-normal và chính quy hoàn toàn theo @prop:ury-hierarchy. Tích $[0, 1]^J$ và mỗi không gian con của nó đều chính quy hoàn toàn theo phần 3 của mệnh đề. Một không gian đồng phôi với một trong số chúng cũng vậy.
2. Cho $x \ne y$. Tập $\{ y \}$ đóng, nên có $f \in J$ với $f(x) = 0$ và $f(y) = 1$. Khi đó $e(x)$ và $e(y)$ khác nhau tại tọa độ $f$.
3. Cho $y \in X$ với $p_f(e(y)) = f(y) < 1$. Khi đó $y \in U$, vì $f = 1$ ngoài $U$. Vậy $e(U)$ chứa tập $e(X) \cap p_f^{-1}([0, 1))$, tập này mở trong $e(X)$ và chứa $e(x)$. Vậy $e(U)$ mở trong $e(X)$. Ánh xạ $e$ liên tục, đơn ánh, và mở lên ảnh của nó, nên nó là một phép nhúng.
:::

::: solution exr:ury-moore-cr
Mặt phẳng Moore là một không gian $T_1$, vì nó chính quy. Đĩa $D$ là tập các điểm có $(u - a)^2 + (v - \varepsilon)^2 < \varepsilon^2$, tức là $(u - a)^2 + v^2 < 2 \varepsilon v$. Vậy với $v > 0$ thương $q(u, v) = ((u - a)^2 + v^2)/(2 \varepsilon v)$ nhỏ hơn $1$ đúng trên $D$, và $f < 1$ đúng trên $\{ p \} \cup D$.

Hàm liên tục tại các điểm có $v > 0$, nơi $q$ liên tục và tôpô là tôpô thông thường. Tại $p$: tập cơ sở bán kính $\delta$ tại $p$ là tập nơi $(u - a)^2 + v^2 < 2 \delta v$, và ở đó $q < \delta/\varepsilon$. Vậy $f < \delta/\varepsilon$ trên tập đó, và $f$ liên tục tại $p$. Tại một điểm khác $(b, 0)$ của trục, lấy $\delta = |b - a|/2$. Trên tập cơ sở bán kính $\delta$ tại $(b, 0)$ ta có $|u - a| > \delta$ và $v < 2\delta$, nên $q > \delta^2/(4 \varepsilon \delta) = \delta/(4\varepsilon)$. Thu nhỏ bán kính xuống $\eta \le \delta$: khi đó $v < 2\eta$ và $q > \delta^2/(4 \varepsilon \eta)$, ít nhất bằng $1$ khi $\eta \le \delta^2/(4\varepsilon)$. Vậy $f = 1$ gần $(b, 0)$.

Vậy với mỗi tập đóng $F$ có $p \notin F$, một tập cơ sở $\{ p \} \cup D$ không giao $F$, và $f$ bằng $0$ tại $p$ và bằng $1$ trên $F$. Với một điểm $x$ phía trên trục và một tập đóng $F \not\ni x$, lấy một đĩa $B(x, s)$ nằm phía trên trục và không giao $F$, và đặt $f(y) = \min(1, |y - x|/s)$. Hàm này liên tục với tôpô thông thường của nửa mặt phẳng đóng, nên cũng liên tục với tôpô Moore mịn hơn, và nó bằng $1$ trên $F$.
:::

::: solution exr:ury-urysohn-paper
1. Cho $f$ là một hàm Urysohn cho các tập đóng $\{ x \}$ và $\{ y \}$. Ảnh $f(X)$ liên thông và chứa $0$ và $1$, nên nó là $[0, 1]$. Chọn một điểm của $X$ nằm trên mỗi $t \in [0, 1]$. Các điểm này phân biệt, nên $|X| \ge \mathfrak{c}$.
2. Một không gian đếm được $X$ là một không gian Lindelöf: từ một phủ mở, chọn một tập cho mỗi điểm. Một không gian Lindelöf chính quy là chuẩn tắc theo @thm:sax-lindelof-normal. Nếu $X$ liên thông và có hai điểm, phần 1 sẽ cho $\mathfrak{c}$ điểm.
3. Không gian của Urysohn là một không gian Hausdorff không chính quy. Một không gian Hausdorff không nhất thiết có hàm Urysohn, và phần 1 cần tính chuẩn tắc.
:::

::: solution exr:ury-tietze-paper
1. Với $a \in A$ ta có $d(x, a) \ge d(x, A) > 0$ và $f(a) \ge 1$, nên mỗi số hạng ít nhất bằng $1$, và $F(x) \ge 1$. Mỗi số hạng nhiều nhất bằng $2 d(x, a)/d(x, A)$, và cận dưới đúng của $d(x, a)$ trên $a \in A$ là $d(x, A)$, nên $F(x) \le 2$.
2. Cho $x_0 \notin A$ và $\rho = d(x_0, A) > 0$, và cho $d(x, x_0) < \delta \le \rho/4$. Khi đó $d(x, a)$ cách $d(x_0, a)$ không quá $\delta$ với mỗi $a$, và $d(x, A)$ cách $\rho$ không quá $\delta$, nên $d(x, A) \ge \tfrac34 \rho$. Gọi $a \in A$ là xa khi $d(x_0, a) > 3\rho$. Với một $a$ xa, số hạng tại $x$ ít nhất bằng $(3\rho - \delta)/(\rho + \delta) > 2$, và số hạng tại $x_0$ cũng vậy. Vì $F \le 2$ tại cả hai điểm, cận dưới đúng tại cả hai điểm là cận dưới đúng trên các $a$ còn lại. Với các $a$ này,
$$ \Big| \frac{d(x, a)}{d(x, A)} - \frac{d(x_0, a)}{d(x_0, A)} \Big| \le \frac{|d(x, a) - d(x_0, a)|}{d(x, A)} + d(x_0, a) \frac{|d(x_0, A) - d(x, A)|}{d(x, A)\, d(x_0, A)} \le \frac{4\delta}{3\rho} + \frac{4\delta}{\rho} , $$
nên các số hạng tại $x$ và $x_0$ khác nhau nhiều nhất $C\delta$ với $C = 32/(3\rho)$, vì $f \le 2$. Cận dưới đúng của hai họ khác nhau từng số hạng nhiều nhất $C\delta$ thì khác nhau nhiều nhất $C\delta$. Vậy $|F(x) - F(x_0)| \le C\delta$, và $F$ liên tục tại $x_0$.
3. Chọn $\eta > 0$ với $|f(a) - f(a_0)| < \varepsilon/2$ khi $a \in A$ và $d(a, a_0) < \eta$, và cho $\delta \le \eta/3$. Các điểm $x \in A$ với $d(x, a_0) < \delta$ thỏa $|F(x) - f(a_0)| < \varepsilon/2$. Cho $x \notin A$ với $d(x, a_0) < \delta$, nên $d(x, A) < \delta$. Chặn dưới: một số hạng có $d(a, a_0) < \eta$ ít nhất bằng $f(a) > f(a_0) - \varepsilon/2$, và một số hạng có $d(a, a_0) \ge \eta$ có $d(x, a) \ge \eta - \delta \ge 2\delta$, nên nó ít nhất bằng $2 \ge f(a_0)$. Vậy $F(x) \ge f(a_0) - \varepsilon/2$. Chặn trên: lấy $a \in A$ với $d(x, a) < (1 + \varepsilon/8)\, d(x, A)$, số này nhỏ hơn $2\delta$ khi $\varepsilon < 8$. Khi đó $d(a, a_0) < 3\delta \le \eta$, nên $f(a) < f(a_0) + \varepsilon/2$, và số hạng tại $a$ nhỏ hơn $(f(a_0) + \varepsilon/2)(1 + \varepsilon/8) \le f(a_0) + \varepsilon/2 + \varepsilon/4 + \varepsilon^2/16$, số này nhỏ hơn $f(a_0) + \varepsilon$ khi $\varepsilon < 4$. Vậy $|F(x) - F(a_0)| < \varepsilon$.
:::
