---
title: "Tính liên thông của tổng nêm"
source: content/F11-homotopy-type-theory/10-freudenthal-suspension/03-freu-wedge.md
source_hash: "3247292c"
translator: agent
reviewed_by: ""
---

Các mã của @sec:freu-codes cần một ánh xạ của hai biến $x_1, x_2 : X$. Ta chỉ biết ánh xạ này trên hai trục: khi $x_2$ là điểm gốc, và khi $x_1$ là điểm gốc. Hai trục gặp nhau tại $(x_0, x_0)$ và tạo thành tổng nêm của $X$ với chính nó (@fig:freu-wedge). Mục này chỉ ra rằng một ánh xạ như vậy mở rộng được ra toàn bộ $X \times X$ khi các giá trị của nó được chặt cụt đủ mức.

::: figure fig:freu-wedge {fig=f11-freu-wedge width=0.55}
Tích $A \times B$ được vẽ như một hình vuông. Lát cắt $f$ được cho trên cạnh dưới $A \times \{b_0\}$ và lát cắt $g$ trên cạnh trái $\{a_0\} \times B$. Đường $p$ nối chúng tại góc. Lát cắt $h$ lấp đầy hình vuông.
:::

Định lý tiếp theo là **bổ đề liên thông của tổng nêm** (wedge connectivity lemma). Cuốn sách năm 2013 gọi nó là một bổ đề [@hottbook2013, Section 8.6], và ta giữ tên đó.

::: theorem thm:freu-wedge-connectivity (Tính liên thông của tổng nêm) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so connected types and truncation levels of types have no counterpart there"}
Cho $(A, a_0)$ và $(B, b_0)$ là các kiểu có điểm gốc trong $\mathcal{U}_i$, trong đó $A$ là $n$-liên thông và $B$ là $m$-liên thông, với $n, m \ge 0$. Cho $P : A \to B \to \mathcal{U}_j$ là một họ các $(n + m)$-kiểu. Cho
$$ f : \textstyle\prod_{a : A} P(a, b_0) , \qquad g : \textstyle\prod_{b : B} P(a_0, b) , \qquad p : f(a_0) = g(b_0) . $$
Khi đó có một lát cắt $h : \prod_{a : A} \prod_{b : B} P(a, b)$ và hai họ đường
$$ H_1 : \textstyle\prod_{a : A} h(a, b_0) = f(a) , \qquad H_2 : \textstyle\prod_{b : B} h(a_0, b) = g(b) , $$
cùng với một đường $H_1(a_0)^{-1} \bullet H_2(b_0) = p$. Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$, và tính ngoại diên của hàm cho $\mathcal{U}_{\max(i, j)}$.
:::

::: proof
Ta viết $h(a, b)$ thay cho $h(a)(b)$.

Bước 1. Với $a : A$, cho $\mathrm{ev}_a : \left(\prod_{b : B} P(a, b)\right) \to P(a, b_0)$ đưa $k$ tới $k(b_0)$, và đặt
$$ Q(a) := \textstyle\sum_{k : \prod_{b : B} P(a, b)} \big( k(b_0) = f(a) \big) \equiv \mathrm{fib}_{\mathrm{ev}_a}(f(a)) . $$

Bước 2. Bước này dùng tính $m$-liên thông của $B$. Áp dụng phần 2 của @lem:trnc-precompose cho $B$, vốn là $m$-liên thông, và cho họ $P(a, -)$ các $(n + m)$-kiểu. Giả thiết $n + m \ge m - 1$ của bổ đề đúng vì $n \ge 0$. Vậy $\mathrm{ev}_a$ là $(n + m - m - 1)$-chặt cụt, tức là $(n - 1)$-chặt cụt. Mỗi $Q(a)$ là một thớ của $\mathrm{ev}_a$, nên nó là một $(n - 1)$-kiểu.

Bước 3. Bước này dùng tính $n$-liên thông của $A$. Theo @prop:trnc-point-connected, ánh xạ $\hat a_0 : \mathbf{1} \to A$ là $(n - 1)$-liên thông. Theo phần 1 của @thm:trnc-connected-induction tại bậc $n - 1$, phép hợp thành với $\hat a_0$ áp dụng trước là một tương đương từ $\prod_{a : A} Q(a)$ tới $\mathbf{1} \to Q(a_0)$. Lúc này $(g, p^{-1})$ là một phần tử của $Q(a_0)$. Vậy có $\ell : \prod_{a : A} Q(a)$ và một đường $\varepsilon : \ell(a_0) = (g, p^{-1})$.

Bước 4. Đặt $h(a) := \mathrm{pr}_1(\ell(a))$ và $H_1(a) := \mathrm{pr}_2(\ell(a))$. Theo @thm:pths-sigma-paths, $\varepsilon$ cho một đường $\varepsilon_1 : h(a_0) = g$ và một đường
$$ \varepsilon_2 : \mathrm{transport}^{k \mapsto k(b_0) = f(a_0)}(\varepsilon_1, H_1(a_0)) = p^{-1} . $$
Đặt $H_2(b) := \mathrm{happly}(\varepsilon_1, b)$.

Bước 5. Với mỗi đường $e : k = k'$ trong $\prod_{b} P(a_0, b)$ và mỗi $w : k(b_0) = f(a_0)$, có một đường
$$ \mathrm{transport}^{k \mapsto k(b_0) = f(a_0)}(e, w) = \mathrm{happly}(e, b_0)^{-1} \bullet w . $$
Chứng minh bằng quy nạp trên $e$: tại $\mathrm{refl}$, vế trái là $w$ và vế phải là $\mathrm{refl} \bullet w$, và $\mathrm{lu}_w$ nối chúng. Với $e := \varepsilon_1$ và $\varepsilon_2$, ta được $H_2(b_0)^{-1} \bullet H_1(a_0) = p^{-1}$. Lấy nghịch đảo của cả hai vế và dùng các luật grupoit của @sec:pths-concatenation. Điều này cho $H_1(a_0)^{-1} \bullet H_2(b_0) = p$.
:::

Các bậc khớp với nhau như sau. Ánh xạ $\mathrm{ev}_a$ giảm $m + 1$ bậc so với họ, nên còn lại $n - 1$. Điểm $a_0$ là $(n - 1)$-liên thông khi xem như một ánh xạ. Cùng chứng minh đó cũng đúng với $n, m \ge -1$, vì cả hai kết quả được dẫn đều cho phép các giá trị này.

Định lý cho một $h$ với mỗi cách chọn $f$, $g$ và $p$, nhưng không nói rằng $h$ là duy nhất. @exr:freu-extension-level tính xem nó còn cách tính duy nhất bao xa khi các giá trị được chặt cụt ít hơn.

::: example ex:freu-commuting-square (Hai vòng giao hoán)
Cho $Y$ là một kiểu với một điểm $y_0$ và hai vòng $\ell_1, \ell_2 : y_0 = y_0$. Đặt $f := \mathrm{rec}_{S^1}(y_0, \ell_1)$ và $g := \mathrm{rec}_{S^1}(y_0, \ell_2)$, hai ánh xạ $S^1 \to Y$ với $f(\mathrm{base}) \equiv g(\mathrm{base}) \equiv y_0$. Ta có tìm được $h : S^1 \to S^1 \to Y$ là $f$ trên một trục và là $g$ trên trục kia không?

Đường tròn là $0$-liên thông. Nếu $Y$ là một tập hợp, định lý với $n = m = 0$ cho một $h$ như vậy. Nếu $Y$ là một $1$-kiểu thì không áp dụng được định lý, và sau đây là điều ta cần. Giả sử có một đường $c : \ell_2 \bullet \ell_1 = \ell_1 \bullet \ell_2$. Ta dựng $L : \prod_{x : S^1} f(x) = f(x)$ bằng quy nạp trên đường tròn, với $L(\mathrm{base}) := \ell_2$. Ở phía trên $\mathrm{loop}$, ta cần một đường từ $\mathrm{transport}^{x \mapsto f(x) = f(x)}(\mathrm{loop}, \ell_2)$ tới $\ell_2$. Theo phần 1 của @thm:pths-transport-paths và đường $\mathrm{ap}_f(\mathrm{loop}) = \ell_1$, kết quả vận chuyển bằng $\ell_1^{-1} \bullet \ell_2 \bullet \ell_1$, và $c$ cùng với các luật grupoit biến hạng thức này thành $\ell_2$. Đặt $h(x) := \mathrm{rec}_{S^1}(f(x), L(x))$.

Các hàm tạo điểm tính được theo phán đoán, nên $h(x, \mathrm{base}) \equiv f(x)$ và $h(\mathrm{base}) \equiv \mathrm{rec}_{S^1}(y_0, \ell_2) \equiv g$. Vậy $H_1$, $H_2$ và đường tại góc đều là $\mathrm{refl}$. Ngược lại, @exr:freu-false-bound chỉ ra rằng một $h$ như vậy buộc $\ell_1$ và $\ell_2$ giao hoán với nhau. Trong hình số tám, hai vòng không giao hoán, nên ở đó không thể nâng cận $n + m$ lên một đơn vị.
:::

::: check chk:freu-wedge

1. Trong chứng minh, tính liên thông của $A$ được dùng ở đâu, và tính liên thông của $B$ được dùng ở đâu?
2. $Q(a_0)$ là gì, và ta mở rộng phần tử nào của nó?
3. Với $A := S^2$ và $B := S^3$, các giá trị của $P$ có thể ở bậc nào?
:::
