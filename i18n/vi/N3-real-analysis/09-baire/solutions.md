---
title: Lời giải
source: content/N3-real-analysis/09-baire/solutions.md
source_hash: "52d6ca82"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:baire-meagre
1. Có. Các số $m + 1/n$ chỉ tụ lại tại các số nguyên, và các số nguyên nằm trong tập, vì $m + 1 = m + 1/1$. Vậy tập là tập đóng. Nó đếm được, nên không chứa khoảng nào, và phần trong của nó rỗng.
2. Trục $x$ là tập đóng và không chứa hình tròn nào, nên nó không đâu trù mật trong $\mathbb{R}^2$. Một tập không đâu trù mật thì gầy, nên nó cũng là tập gầy.
3. Khoảng $(0, 1)$ là hợp của các khoảng đóng $[\tfrac1n, 1 - \tfrac1n]$ với $n \ge 3$, và $[0, 1]$ là giao của các khoảng mở $(-\tfrac1n, 1 + \tfrac1n)$ với $n \ge 1$.
:::

::: answer chk:baire-theorem
1. Chứng minh dùng định lý giao Cantor, định lý này cần các tập đóng. Các hình cầu mở lồng nhau có bán kính dần tới $0$ có thể có giao rỗng, như các khoảng $(0, \tfrac1n)$ cho thấy. Hình cầu mở $B(c_n, 2r_n)$ nằm trong $U_n$ làm cho hình cầu đóng $B_n$ cũng nằm trong $U_n$.
2. Trong không gian $[0, 1]$, phần trong của $[\tfrac1n, 1]$ là $(\tfrac1n, 1]$ khi $n \ge 2$. Các tập $F_0 = \{0\}$ và $F_1 = \{1\}$ có phần trong rỗng. Vậy $F_n$ có phần trong khác rỗng khi và chỉ khi $n \ge 2$.
3. Có. Một dãy Cauchy các số nguyên là hằng kể từ một số hạng nào đó, nên không gian đầy đủ. Ngoài ra mỗi điểm là điểm cô lập, nên tập trù mật duy nhất là chính $\mathbb{N}$, và mỗi giao của các tập trù mật đều là $\mathbb{N}$.
:::

::: answer chk:baire-first-uses
1. Nó đầy đủ, vì là một tập con đóng của $\mathbb{R}$. Nhưng mỗi điểm $1/n$ là điểm cô lập, vì hình cầu bán kính $\tfrac{1}{n(n+1)}$ quanh nó không chứa điểm nào khác của tập. Chỉ có $0$ không phải là điểm cô lập. Điều này phù hợp với @prop:baire-perfect-uncountable, vì tập này đếm được.
2. Mỗi hình cầu quanh $0$ chứa các điểm có giá trị $0$ và $1$, hai giá trị này chênh nhau $1$. Tại $x \ne 0$, hàm là hằng trên hình cầu bán kính $|x|$. Vậy $G_1 = G_2 = \mathbb{R} \setminus \{0\}$, và hàm liên tục đúng tại các điểm $x \ne 0$.
3. Có. Tập $\mathbb{Z}$ là tập đóng, nên nó là một tập $G_\delta$ theo phần 2 của @ex:baire-g-delta: $\mathbb{Z} = \bigcap_n \{ x : d(x, \mathbb{Z}) < \tfrac1n \}$.
:::

::: answer chk:baire-nowhere
1. Khai triển là $\tfrac58 = 0.1010000\ldots_2$, với bốn chữ số đầu là $1, 0, 1, 0$. Các hệ số góc đếm số chữ số $0$ trừ số chữ số $1$, nên $D_1 = -1$, $D_2 = 0$, $D_3 = -1$ và $D_4 = 0$.
2. Điều kiện là $\tfrac{b}{4} > 1 + \tfrac{3\pi}{2} \approx 5.712$, nghĩa là $b > 22.85$. Vậy các số nguyên lẻ $b \ge 23$ thỏa mãn nó.
3. Có. Bất đẳng thức tam giác đảo cho $\big| |t - \tfrac12| - |x - \tfrac12| \big| \le |t - x|$ với mỗi $x$. Với $\sqrt{x}$, lấy điểm $1$: $|\sqrt{t} - 1| = |t - 1|/(\sqrt{t} + 1) \le |t - 1|$. Vậy $\sqrt{x}$ nằm trong $E_1$, và trong mỗi $E_n$, vì $E_1 \subseteq E_n$. Một hàm trong $E_n$ vẫn có thể có hệ số góc vô hạn tại một điểm, ở đây là tại $0$.
:::

::: answer chk:baire-class-one
1. Đặt $f_n(x) = \max(0, 1 - n|x|)$. Khi đó $f_n(0) = 1$ với mỗi $n$, và với $x \ne 0$, $f_n(x) = 0$ khi $n > 1/|x|$.
2. Tập $\{ x : |f_m(x) - f_k(x)| \le \delta \}$ là nghịch ảnh của tập đóng $[-\delta, \delta]$ qua hàm liên tục $f_m - f_k$, nên nó là tập đóng. Tập $F_N$ là giao của các tập này với mọi $m, k \ge N$, và một giao của các tập đóng là tập đóng.
3. Không. Hàm nhận các giá trị $0$ và $1$ trên $[0, 1]$, nhưng không nhận giá trị $\tfrac12$. Theo @prop:darboux, một đạo hàm trên một khoảng nhận mọi giá trị nằm giữa hai giá trị của nó. Lưu ý rằng $\mathbf{1}_{\mathbb{Z}}$ thuộc lớp Baire một, vì $\mathbb{Z}$ là tập đóng (@ex:baire-class-one). Vậy @cor:baire-derivative không quyết định được câu hỏi này.
:::

::: answer chk:baire-uniform-boundedness
1. Không. Tại $x = 0$ mọi giá trị đều bằng $0$, nhưng tại $x \ne 0$ các giá trị $n x$ không bị chặn. Các chuẩn $\lVert T_n \rVert = n$ không bị chặn, và theo phần 2 của @thm:baire-uniform-boundedness, các điểm xấu tạo thành một tập phần dư. Ở đây đó là $\mathbb{R} \setminus \{0\}$.
2. Khoảng cách từ nó tới $x_0$ là $\lVert s u \rVert = s \lVert u \rVert \le s < r$.
3. Ở đây $D_1(t) = 1 + 2 \cos t$, hàm này không nhỏ hơn $0$ đúng khi $|t| \le \tfrac{2\pi}{3}$. Theo tính chẵn,
$$ \int_{-\pi}^{\pi} |D_1| = 2 \Big( \int_0^{2\pi/3} (1 + 2 \cos t) \, dt - \int_{2\pi/3}^{\pi} (1 + 2 \cos t) \, dt \Big) = 2 \Big( \tfrac{2\pi}{3} + \sqrt3 - \tfrac{\pi}{3} + \sqrt3 \Big) = \tfrac{2\pi}{3} + 4\sqrt3 . $$
Vậy $L_1 = \tfrac13 + \tfrac{2\sqrt3}{\pi} \approx 1.436$, lớn hơn cận $\tfrac{4}{\pi^2} \log 2 \approx 0.281$ của @eq:baire-lebesgue-constants.
:::

## Bài tập

::: solution exr:baire-nowhere-dense-sets
1. Không đâu trù mật. Tập là tập đóng, vì điểm giới hạn duy nhất của nó là $0$ nằm trong nó, và nó đếm được, nên không chứa khoảng nào.
2. Không phải là không đâu trù mật. Bao đóng của nó là $[0, 1]$, có phần trong $(0, 1)$ khác rỗng.
3. Không đâu trù mật. Ta dùng phần 1 của @prop:baire-nowhere-dense-balls. Cho $U$ là một tập mở khác rỗng, và chọn một khoảng $[k/10^n, (k + 1)/10^n]$ nằm trong $U$. Mỗi số của khoảng mở $V$ từ $k/10^n + 5/10^{n+1}$ tới $k/10^n + 6/10^{n+1}$ có chữ số $5$ ở vị trí $n + 1$ trong mỗi khai triển thập phân của nó. Vậy $V \subseteq U$ không giao với tập.
4. Không đâu trù mật. Đồ thị là tập đóng, vì là tập không điểm của hàm liên tục $(x, y) \mapsto y - f(x)$. Mỗi hình tròn quanh một điểm $(x, f(x))$ của đồ thị chứa các điểm $(x, y)$ với $y \ne f(x)$, các điểm này không nằm trên đồ thị. Vậy đồ thị không chứa hình tròn nào.
5. Trong $\mathbb{R}^2$, đường tròn là tập đóng và không chứa hình tròn nào, nên nó không đâu trù mật. Trong chính nó, nó là toàn bộ không gian, có phần trong là cả đường tròn, nên nó không phải là không đâu trù mật.
:::

::: solution exr:baire-meagre-sets
1. Tập $\mathbb{Q}$ là hợp đếm được của các tập không đâu trù mật $\{q\}$, và tập Cantor $C$ không đâu trù mật (@ex:baire-nowhere-dense). Vậy $\mathbb{Q} \cup C$ là một hợp đếm được của các tập không đâu trù mật, và nó là tập gầy. Nó trù mật, vì nó chứa $\mathbb{Q}$, và không đếm được, vì nó chứa $C$.
2. Nếu $[0, 1]$ gầy trong $\mathbb{R}$ thì tập con $(0, 1)$ của nó cũng gầy. Nhưng đó là một tập mở khác rỗng của không gian đầy đủ $\mathbb{R}$, mâu thuẫn với phần 2 của @cor:baire-category.
3. Tập $\mathbb{R} \times \{0\}$ là một đường thẳng, nên nó không đâu trù mật trong $\mathbb{R}^2$ (@ex:baire-nowhere-dense), và gầy. Tập $\mathbb{Q} \times \mathbb{R}$ là hợp của đếm được các đường thẳng đứng $\{q\} \times \mathbb{R}$, nên nó gầy trong $\mathbb{R}^2$, dù nó trù mật.
:::

::: solution exr:baire-g-delta-forms
1. Khoảng này là tập đóng, nên nó là hợp các tập đóng gồm chính nó, và $[0, 1] = \bigcap_n (-\tfrac1n, 1 + \tfrac1n)$.
2. Khoảng này là tập mở, nên nó là giao các tập mở gồm chính nó, và $(0, 1) = \bigcup_{n \ge 3} [\tfrac1n, 1 - \tfrac1n]$.
3. Đặt $A = \{ 1/n : n \ge 1 \}$. Nó là hợp của các tập đóng $\{1/n\}$. Nó không đóng, nhưng $A \cup \{0\}$ thì đóng. Vậy các tập mở $U_k = \{ x : d(x, A \cup \{0\}) < \tfrac1k \} \setminus \{0\}$ có giao là $(A \cup \{0\}) \setminus \{0\} = A$.
4. Theo de Morgan, $\mathbb{R} \setminus A = \bigcap_n (\mathbb{R} \setminus \{1/n\})$, một giao của các tập mở, và $\mathbb{R} \setminus A = \bigcup_k (\mathbb{R} \setminus U_k)$, một hợp của các tập đóng. Vậy cả bốn tập đều vừa là $G_\delta$ vừa là $F_\sigma$.
:::

::: solution exr:baire-continuity-points-examples
1. Tại $0$, $|f(x)| \le |x|$, nên $f$ liên tục tại đó. Tại $a \ne 0$, mỗi hình cầu quanh $a$ chứa các số hữu tỉ, nơi $f$ gần $a$, và các số vô tỉ, nơi $f$ bằng $0$. Vậy $f$ không liên tục tại $a$. Tập cần tìm là $\{0\} = \bigcap_n (-\tfrac1n, \tfrac1n)$.
2. Tại $x \ne 0$, gần $x$ hàm là hợp của các hàm liên tục, nên nó liên tục. Mỗi hình cầu quanh $0$ chứa các điểm mà $\sin(1/x)$ bằng $1$ và bằng $-1$, nên hàm không liên tục tại $0$. Tập cần tìm là tập mở $\mathbb{R} \setminus \{0\}$, một tập $G_\delta$ với một tập mở.
3. Hàm là hằng địa phương tại mỗi điểm trừ $0$ và $1$, và nó có bước nhảy tại hai điểm này. Tập cần tìm là tập mở $\mathbb{R} \setminus \{0, 1\}$.
:::

::: solution exr:baire-closed-sets
1. Với một tập đóng $A$, ta có $\overline{A} = A$, nên $\operatorname{int} \overline{A} = \operatorname{int} A$.
2. Tập $A = \overline{U} \setminus U$ là tập đóng, vì là giao của $\overline{U}$ với tập đóng $X \setminus U$. Cho $V$ là một tập mở nằm trong $A$. Nếu $V$ có một điểm $x$ thì $x \in \overline{U}$, và tập mở $V$ quanh $x$ sẽ giao với $U$. Nhưng $V \subseteq A$ không giao với $U$. Vậy $V = \varnothing$, và theo phần 1, tập $A$ không đâu trù mật.
3. Bao đóng của $\overline{A}$ là $\overline{A}$, nên cả hai điều kiện đều nói $\operatorname{int} \overline{A} = \varnothing$. Tập $\mathbb{Q}$ có phần trong rỗng trong $\mathbb{R}$, nhưng nó không phải là không đâu trù mật (@ex:baire-nowhere-dense).
:::

::: solution exr:baire-real-line
Cho $A_1, A_2, \dots$ là các tập không đâu trù mật của $\mathbb{R}$, và đặt $I_0 = [0, 1]$. Giả sử đã chọn được khoảng đóng $I_{n-1}$ có độ dài dương. Phần trong của nó là một tập mở khác rỗng, nên theo phần 1 của @prop:baire-nowhere-dense-balls, nó chứa một tập mở khác rỗng không giao với $A_n$, và tập mở này chứa một khoảng mở $(c, d)$ với $c < d$. Đặt $I_n = [c + \tfrac{d - c}{3}, d - \tfrac{d - c}{3}]$. Khi đó $I_n \subseteq I_{n-1}$, $I_n \cap A_n = \varnothing$, và $I_n$ có độ dài dương.

Theo @prop:reals-nested-intervals, các khoảng $I_n$ có một điểm chung $x$. Với mỗi $n$, $x \in I_n$, nên $x \notin A_n$. Vậy $x$ không nằm trong $A_n$ nào, và các tập $A_n$ không phủ $\mathbb{R}$.
:::

::: solution exr:baire-irrationals
1. Tập các số vô tỉ là giao của các tập mở $\mathbb{R} \setminus \{q\}$ với đếm được các $q \in \mathbb{Q}$, nên nó là $G_\delta$. Giả sử nó là hợp của các tập đóng $F_1, F_2, \dots$. Mỗi $F_n$ không chứa số hữu tỉ nào, nên không chứa khoảng nào, và nó không đâu trù mật theo phần 1 của @exr:baire-closed-sets. Khi đó $\mathbb{R} = \bigcup_{q \in \mathbb{Q}} \{q\} \cup \bigcup_n F_n$ gầy trong chính nó, mâu thuẫn với phần 2 của @cor:baire-category.
2. Số $x \sqrt2$ hữu tỉ khi và chỉ khi $x = q/\sqrt2$ với $q \in \mathbb{Q}$. Vậy tập này là giao của các tập mở $\mathbb{R} \setminus \{ q/\sqrt2 \}$ với $q \in \mathbb{Q}$. Mỗi tập trong số đó trù mật, nên giao là một tập $G_\delta$ trù mật theo @thm:baire-category.
3. Cho $D = \{ d_1, d_2, \dots \}$ là một tập đếm được trù mật của $X$, và giả sử $D = \bigcap_n U_n$ với mỗi $U_n$ mở. Mỗi $U_n$ chứa tập trù mật $D$, nên nó trù mật. Các tập $V_k = X \setminus \{d_k\}$ là mở, và trù mật vì không điểm nào của $X$ là điểm cô lập. Họ đếm được gồm tất cả các $U_n$ và tất cả các $V_k$ có giao là $D \setminus D = \varnothing$. Điều này mâu thuẫn với @thm:baire-category, vì $X$ khác rỗng và đầy đủ.
:::

::: solution exr:baire-dense-g-delta
1. Cho $G = \bigcap_n U_n$ với mỗi $U_n$ mở. Mỗi $U_n$ chứa $G$, nên nó trù mật. Giả sử $G = \{ g_1, g_2, \dots \}$ đếm được, với một danh sách hữu hạn nếu $G$ hữu hạn. Các tập $X \setminus \{g_k\}$ là mở, và trù mật vì không có điểm nào là điểm cô lập. Giao của tất cả các $U_n$ và tất cả các tập $X \setminus \{g_k\}$ là $G \setminus G = \varnothing$. Điều này mâu thuẫn với @thm:baire-category. Vậy $G$ không đếm được.
2. Cho $G = \bigcap_n U_n$ và $H = \bigcap_n V_n$ với mọi $U_n$ và $V_n$ đều mở. Như trong phần 1, chúng trù mật. Tập $G \cap H$ là giao của họ đếm được gồm tất cả các $U_n$ và $V_n$. Vậy nó là một tập $G_\delta$, và trù mật theo @thm:baire-category.
3. Không gian $\mathbb{R}$ đầy đủ và không có điểm cô lập, nên theo phần 1, một tập $G_\delta$ trù mật của $\mathbb{R}$ không đếm được. Cho $J$ là một khoảng mở và $G = \bigcap_n U_n$ là một tập $G_\delta$ trù mật của $\mathbb{R}$. Chọn $c < d$ với $[c, d] \subseteq J$. Không gian $[c, d]$ đầy đủ và không có điểm cô lập. Tập $G \cap (c, d)$ là giao của các tập $U_n \cap (c, d)$, các tập này mở trong $[c, d]$. Nó trù mật trong $[c, d]$: một tập mở khác rỗng của $[c, d]$ chứa một khoảng mở nằm trong $(c, d)$, khoảng này giao với $G$. Theo phần 1, tập $G \cap (c, d)$ không đếm được, và $G \cap J$ cũng vậy.
:::

::: solution exr:baire-quotients-compute
1. Với $b = 3$, chương trình cho $Q_4 \approx 18.95$ và $Q_{40} \approx 141631$, và hệ số góc của $\log_2 Q_k$ trên $k = 4, \dots, 40$ khoảng $0.364$, gần với $1 - \log 2/\log 3 \approx 0.369$. Với $b = 13$, nó cho $Q_4 \approx 33$ và $Q_{40} \approx 2.78 \cdot 10^9$, với hệ số góc khoảng $0.726$, gần với $1 - \log 2/\log 13 \approx 0.730$. Với $b$ càng lớn, các thương tăng càng nhanh. Ở đây $ab = 6.5$, nên @prop:baire-weierstrass-function áp dụng được cho $b = 13$.
2. Tại $0$, chương trình cho $Q_k = k + \tfrac{10}{9}$ với mỗi $k$, từ bước $h = 9/2^{k+4}$. Mọi chữ số nhị phân của $0$ đều là $0$, nên $D_n = n$. Thật vậy, $s(2^j h) = 2^{j-n}$ với $h = 2^{-n}$ và $j < n$, và $s(2^j h) = 0$ với $j \ge n$, nên $T(h)/h = n$. Các thương tăng như $k$, không có giới hạn. Tại điểm nhị phân hữu hạn gần $\tfrac{3}{10}$, các giá trị lặp lại $1.6, 1.6, 2.52, 1.92$ với chu kỳ $4$ của các chữ số. Chúng vẫn bị chặn, giống như các hệ số góc $D_n$, và chúng không hội tụ, nên $T$ không có đạo hàm tại đó.
3. Các thương chính xác là $|(\tfrac12 + h)^2 - \tfrac14|/|h| = |1 + h|$, với giá trị lớn nhất $1 + 2^{-k}$ tại $h = 2^{-k}$. Chương trình khớp với điều này khi $k \le 25$, lệch khỏi nó tại $k = 26$ và $k = 27$, và cho đúng $1$ khi $k \ge 28$. Một số dấu phẩy động có $53$ chữ số nhị phân, nên $f(x + h)$ gần $\tfrac14$ mang một sai số làm tròn tới $2^{-55}$. Chia cho $|h| \ge 2^{-k-1}$ làm nó lên tới $2^{k-54}$, vượt qua $2^{-k}$ ở gần $k = 27$. Các cận sai số $E_k$ của @alg:baire-difference-quotients cho thấy điều này.
:::

::: solution exr:baire-lean
Phát biểu thứ nhất là `dense_iInter_of_isOpen_nat`. Một không gian mêtric đầy đủ là một không gian Baire nhờ một instance của Mathlib, nên phát biểu chỉ cần `CompleteSpace X`. Phát biểu thứ hai và thứ ba là `IsGδ.setOfPred_irrational` và `IsGδ.setOfPred_continuousAt`. Phát biểu thứ tư là `banach_steinhaus`, cho các ánh xạ tuyến tính liên tục `E →L[ℝ] F`.

```lean
example {X : Type*} [MetricSpace X] [CompleteSpace X] {U : ℕ → Set X}
    (ho : ∀ n, IsOpen (U n)) (hd : ∀ n, Dense (U n)) : Dense (⋂ n, U n) :=
  dense_iInter_of_isOpen_nat ho hd

example : IsGδ {x : ℝ | Irrational x} :=
  IsGδ.setOfPred_irrational

example (f : ℝ → ℝ) : IsGδ {x | ContinuousAt f x} :=
  IsGδ.setOfPred_continuousAt f

example {E F ι : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]
    [NormedAddCommGroup F] [NormedSpace ℝ F] (T : ι → E →L[ℝ] F)
    (h : ∀ x, ∃ C, ∀ i, ‖T i x‖ ≤ C) : ∃ C', ∀ i, ‖T i‖ ≤ C' :=
  banach_steinhaus h
```
:::

::: solution exr:baire-hamel
1. Không gian $V_n$ có số chiều hữu hạn, nên nó đóng theo @cor:nsp-finite-dim. Giả sử một không gian con $Y$ chứa một hình cầu $B(x, r)$. Với $v \ne 0$, điểm $x + \tfrac{r}{2} v/\lVert v \rVert$ nằm trong hình cầu, nên nằm trong $Y$. Trừ đi $x \in Y$ rồi nhân với $2\lVert v \rVert/r$: khi đó $v \in Y$. Vậy $Y = V$. Vectơ $e_{n+1}$ không nằm trong $V_n$, vì cách biểu diễn theo cơ sở là duy nhất. Vậy $V_n \ne V$, và $V_n$ có phần trong rỗng.
2. Giả sử cơ sở là vô hạn. Mỗi vectơ là một tổ hợp hữu hạn của các $e_k$, nên $V = \bigcup_n V_n$. Mỗi $V_n$ là tập đóng có phần trong rỗng theo phần 1, nên nó không đâu trù mật (@exr:baire-closed-sets), và $V$ gầy trong chính nó. Điều này mâu thuẫn với phần 2 của @cor:baire-category. Vậy cơ sở là hữu hạn, và $V$ có số chiều hữu hạn.
3. Các đa thức $1, x, x^2, \dots$ tạo thành một cơ sở Hamel đếm được của không gian các đa thức, và không gian này có số chiều vô hạn. Theo phần 2, không chuẩn nào làm nó thành một không gian Banach.
:::

::: solution exr:baire-monotone
1. Với $s < t$ trong $[c, d]$, ánh xạ $f \mapsto f(t) - f(s)$ liên tục trên $C[0, 1]$, vì $|f(t) - g(t)| \le \lVert f - g \rVert_\infty$. Vậy $\{ f : f(s) \le f(t) \}$ là tập đóng, và $M_{c,d}$ là giao của các tập này với mọi $s < t$ trong $[c, d]$.
2. Cho $f \in M_{c,d}$ và $\varepsilon > 0$. Theo tính liên tục đều, có $t_0 < t_1$ trong $[c, d]$ với $f(t_1) - f(t_0) < \tfrac{\varepsilon}{4}$. Cho $\psi$ là một răng đơn: hàm liên tục bằng $\tfrac{\varepsilon}{2}$ tại $t_0$, tuyến tính trên $[t_0 - \eta, t_0]$ và trên $[t_0, t_0 + \eta]$, và bằng $0$ ngoài $(t_0 - \eta, t_0 + \eta)$, với $0 < \eta < t_1 - t_0$. Đặt $g = f + \psi$. Khi đó $\lVert g - f \rVert_\infty = \tfrac{\varepsilon}{2}$, và $g(t_1) - g(t_0) < \tfrac{\varepsilon}{4} - \tfrac{\varepsilon}{2} < 0$. Vậy $g \notin M_{c,d}$, và không hình cầu nào quanh $f$ nằm trong $M_{c,d}$.
3. Giả sử $f$ đơn điệu trên một khoảng có độ dài dương. Khoảng đó chứa một $[c, d]$ với $c < d$ hữu tỉ. Khi đó $f \in M_{c,d}$ hoặc $-f \in M_{c,d}$. Ánh xạ $f \mapsto -f$ là một phép đẳng cự của $C[0, 1]$, nên các tập $-M_{c,d}$ cũng là tập đóng có phần trong rỗng. Vậy các hàm này nằm trong hợp của đếm được các tập không đâu trù mật $M_{c,d}$ và $-M_{c,d}$, một tập gầy.
:::

::: solution exr:baire-c-one-meagre
1. Tập $L_n$ là giao của các tập $\{ f : |f(t) - f(s)| \le n |t - s| \}$, các tập này đóng như trong @exr:baire-monotone. Cho $f \in C[0, 1]$ và $\varepsilon > 0$. Chọn một đa thức $p$ với $\lVert f - p \rVert_\infty < \tfrac{\varepsilon}{2}$, đặt $M = \max |p'|$, và chọn $m$ với $\varepsilon m > n + M$. Đặt $g = p + \varepsilon s(mt)$. Khi đó $\lVert g - f \rVert_\infty < \varepsilon$. Với $s < t$ trong khoảng $[0, \tfrac{1}{2m}]$, nơi hàm răng cưa có hệ số góc $\varepsilon m$, ta được $|g(t) - g(s)| \ge (\varepsilon m - M)(t - s) > n (t - s)$. Vậy $g \notin L_n$, và $L_n$ có phần trong rỗng.
2. Cho $f \in C^1[0, 1]$. Hàm $f'$ liên tục trên khoảng compact $[0, 1]$, nên $|f'| \le M$ với một $M$ nào đó. Theo định lý giá trị trung bình, $|f(t) - f(s)| \le M |t - s|$, nên $f \in L_n$ với mỗi $n \ge M$. Vậy $C^1[0, 1] \subseteq \bigcup_n L_n$, một tập gầy.
3. Có. Các đa thức nằm trong $C^1[0, 1]$, và chúng trù mật theo @thm:weierstrass-approximation. Vậy $C^1[0, 1]$ là một tập gầy trù mật.
:::

::: solution exr:baire-smooth
1. Hàm $f^{(n)}$ khả vi, nên nó liên tục, và $A_n$ là nghịch ảnh của tập đóng $\{0\}$. Vậy $A_n$ là tập đóng. Theo giả thiết, mỗi $x$ nằm trong một $A_n$ nào đó.
2. Không gian $\mathbb{R}$ đầy đủ, nên theo phần 3 của @cor:baire-category có một $A_n$ có phần trong khác rỗng, phần trong này chứa một khoảng $(c, d)$ với $c < d$. Trên $(c, d)$, hàm $f^{(n)}$ bằng $0$. Một hàm có đạo hàm bằng $0$ trên một khoảng thì là hằng trên khoảng đó. Vậy $f^{(n-1)}$ là hằng trên $(c, d)$, và bằng quy nạp, $f$ là một đa thức bậc nhỏ hơn $n$ trên $(c, d)$.
3. Theo phần 3 của @cor:baire-category, tập mở $\bigcup_n \operatorname{int} A_n$ trù mật trong $\mathbb{R}$. Vậy mỗi khoảng mở $J$ giao với một $\operatorname{int} A_n$ nào đó, và tập mở $J \cap \operatorname{int} A_n$ chứa một khoảng có độ dài dương. Trên khoảng này, $f$ là một đa thức theo phần 2.
:::

::: solution exr:baire-one-sided
1. Tập $R_n$ là tập đóng. Cho $f_k \in R_n$ với $f_k \to f$ đều, và cho $x_k \in [0, 1 - \tfrac1n]$ là một điểm ứng với $f_k$. Có một dãy con của $(x_k)$ hội tụ về một $x \in [0, 1 - \tfrac1n]$. Với $h \in (0, \tfrac1n]$,
$$ |f(x + h) - f(x)| \le |f(x + h) - f(x_k + h)| + 2 \lVert f - f_k \rVert_\infty + n h + |f(x_k) - f(x)| . $$
Dọc theo dãy con, các số hạng thứ nhất, thứ hai và thứ tư dần tới $0$, nhờ tính liên tục của $f$. Vậy $f \in R_n$ với điểm $x$.

Tập $R_n$ có phần trong rỗng. Cho $f \in C[0, 1]$ và $\varepsilon > 0$. Chọn $p$, $M$ và $g = p + \varepsilon s(mt)$ như trong chứng minh của @thm:baire-nowhere-differentiable, giờ với $\varepsilon m > n + M$ và $m \ge n$. Cho $x \in [0, 1 - \tfrac1n]$, và gọi $\tfrac{i+1}{2m}$ là bội nhỏ nhất của $\tfrac{1}{2m}$ lớn hơn $x$. Đặt $h = \tfrac{i+1}{2m} - x$. Khi đó $0 < h \le \tfrac{1}{2m} \le \tfrac1n$, và $g$ tuyến tính trên $[x, x + h]$ với hệ số góc răng cưa $\pm \varepsilon m$. Vậy $|g(x + h) - g(x)| \ge (\varepsilon m - M) h > n h$, và $g \notin R_n$.

2. Giả sử $f$ có đạo hàm phải hữu hạn $L$ tại $x \in [0, 1)$. Có một $\delta > 0$ với $|f(x + h) - f(x)| \le (|L| + 1) h$ khi $0 < h < \delta$. Khi $h \ge \delta$, $|f(x + h) - f(x)| \le 2 \lVert f \rVert_\infty \le (2 \lVert f \rVert_\infty/\delta) h$. Chọn một số nguyên $n$ với $n \ge |L| + 1$, $n \ge 2 \lVert f \rVert_\infty / \delta$ và $n \ge 1/(1 - x)$. Khi đó $x \le 1 - \tfrac1n$, và $f \in R_n$.
3. Theo phần 1, mỗi $R_n$ không đâu trù mật, nên $\bigcup_n R_n$ là tập gầy, và phần bù của nó là tập phần dư. Theo phần 2, mỗi hàm nằm ngoài $\bigcup_n R_n$ không có đạo hàm phải hữu hạn tại điểm nào của $[0, 1)$. Một tập chứa một tập phần dư là tập phần dư.
:::

::: solution exr:baire-holder
1. Vì $0 < |h| \le 1$, có một số nguyên $m \ge 0$ với $b^{-m} \le |h| < b^{1-m}$. Lưu ý rằng $a = b^{-\alpha}$, nên $a^m = (b^{-m})^\alpha \le |h|^\alpha$. Với $k < m$, định lý giá trị trung bình cho $|\cos(b^k \pi (x + h)) - \cos(b^k \pi x)| \le b^k \pi |h|$. Với $k \ge m$, hiệu không quá $2$. Vậy
$$ |W(x + h) - W(x)| \le \pi |h| \sum_{k < m} (ab)^k + 2 \sum_{k \ge m} a^k \le \frac{\pi (ab)^m |h|}{ab - 1} + \frac{2 a^m}{1 - a} . $$
Ở đây $b^m |h| < b$, nên $(ab)^m |h| < b a^m$. Cả hai số hạng đều không quá một hằng số nhân với $a^m$, và $a^m \le |h|^\alpha$. Vậy cận đúng với $C = \pi b/(ab - 1) + 2/(1 - a)$.
2. Theo @eq:baire-weierstrass-quotients, $|W(y_m) - W(x)| > c (ab)^m |y_m - x|$ với $c > 0$, và $|y_m - x| \ge 1/(2b^m)$. Vậy $|W(y_m) - W(x)| > \tfrac{c}{2} a^m = \tfrac{c}{2} b^{-m\alpha}$. Giả sử $|W(t) - W(x)| \le C |t - x|^\beta$ với $t$ gần $x$, với $\beta > \alpha$. Vì $|y_m - x| \le 3/(2b^m)$, với mọi $m$ đủ lớn
$$ \tfrac{c}{2} b^{-m\alpha} < C \big( \tfrac32 \big)^\beta b^{-m\beta} , \qquad \text{nên} \qquad b^{m(\beta - \alpha)} < \tfrac{2C}{c} \big( \tfrac32 \big)^\beta . $$
Vế trái dần tới $\infty$, mâu thuẫn. Vậy số mũ $\alpha$ của phần 1 không thể nâng lên tại bất kỳ điểm nào.
:::

::: solution exr:baire-class-one-closed
1. Giả sử $f_n \to f$ tại mỗi điểm với mỗi $f_n$ liên tục. Các thu hẹp của các $f_n$ lên $F$ liên tục và hội tụ về thu hẹp của $f$, nên thu hẹp này thuộc lớp Baire một trên $F$. Tập $F$ đóng trong một không gian đầy đủ, nên nó đầy đủ (@thm:cmpl-closed-subspace). Theo @thm:baire-class-one, thu hẹp liên tục tại các điểm của một tập trù mật của $F$, tập này khác rỗng vì $F$ khác rỗng.
2. Cho $C$ là tập Cantor, một tập đóng khác rỗng với $E \subseteq C$. Cho $x \in C$ và $r > 0$, và chọn $n$ với $3^{-n} < r$. Điểm $x$ nằm trong một khoảng $I$ của $C_n$ có độ dài $3^{-n}$, nên $I \subseteq B(x, r)$. Các đầu mút của $I$ nằm trong $E$. Tập $C \cap I$ là một bản sao của $C$ thu nhỏ theo tỉ lệ $3^{-n}$, nên nó không đếm được, và nó chứa các điểm nằm ngoài tập đếm được $E$. Vậy mỗi hình cầu quanh một điểm của $C$ chứa các điểm của $C$ nơi $\mathbf{1}_E$ bằng $1$ và các điểm của $C$ nơi nó bằng $0$. Thu hẹp của $\mathbf{1}_E$ lên $C$ không liên tục tại điểm nào, và theo phần 1, $\mathbf{1}_E$ không thuộc lớp Baire một.
3. Cho $F$ là một tập đóng khác rỗng của $\mathbb{R}$. Nếu $F$ chứa một điểm vô tỉ $x$ thì hàm Thomae liên tục tại $x$ (@ex:baire-continuity-sets), và thu hẹp của nó lên $F$ cũng vậy. Nếu không thì $F$ là một không gian đầy đủ đếm được, và theo @prop:baire-perfect-uncountable nó có một điểm cô lập. Mỗi hàm trên $F$ đều liên tục tại một điểm cô lập. Vậy thu hẹp lên mỗi tập đóng khác rỗng có một điểm liên tục, và theo chiều ngược lại của phần 1, hàm Thomae thuộc lớp Baire một.
:::
