---
title: "Tính liên tục có sẵn"
source: content/C17-convex-analysis/02-convex-functions-conjugates/03-lcvf-continuity.md
source_hash: "55b83ee6"
translator: agent
reviewed_by: ""
---

Một hàm lồi hữu hạn trên $\mathbb{R}^n$ thì liên tục. Điều này có đúng trên một không gian Banach không? Không phải lúc nào cũng đúng. Một ví dụ xấu là một phiếm hàm tuyến tính $\ell$ không bị chặn. Các phiếm hàm như vậy tồn tại trên mọi không gian định chuẩn vô hạn chiều, nhờ một cơ sở Hamel và tiên đề chọn (@exr:bop-unbounded-functional). Hàm $\ell$ lồi và hữu hạn khắp nơi, và nó không liên tục tại điểm nào. Mục này chứng minh rằng một cận trên gần một điểm, hoặc tính nửa liên tục dưới trên một không gian đầy đủ, loại trừ điều này.

Trong mục này, $X$ là một không gian định chuẩn thực, và $B(x, r)$ là hình cầu mở với tâm $x$ và bán kính $r$.

## Từ một cận suy ra một hằng số Lipschitz

::: theorem thm:lcvf-lipschitz (Tính liên tục Lipschitz địa phương) {lean="none: Mathlib có ConvexOn.continuousOn_tfae cho các hàm nhận giá trị thực trên một không gian định chuẩn, dưới một dạng khác"}
Cho $f \colon X \to (-\infty, +\infty]$ lồi, và giả sử $f \le M$ trên một hình cầu $B(x_0, \delta)$. Khi đó $\operatorname{int} \operatorname{dom} f$ khác rỗng, và $f$ là Lipschitz địa phương trên tập này. Cụ thể, mỗi $x \in \operatorname{int} \operatorname{dom} f$ có một bán kính $r > 0$ và một cận $K$ với $\lvert f \rvert \le K$ trên $B(x, 2r)$, và khi đó
$$ \lvert f(w) - f(w') \rvert \le \frac{2K}{r} \lVert w - w' \rVert \qquad \text{với mọi } w, w' \in B(x, r) . $$ {#eq:lcvf-lipschitz}
:::

Kế hoạch: dùng tính lồi để chuyển cận trên từ $x_0$ tới một điểm trong bất kỳ, rồi dùng tính đối xứng để biến nó thành một cận dưới. Hai cận này cho một hằng số Lipschitz trên một hình cầu nhỏ hơn.

::: proof
Hình cầu $B(x_0, \delta)$ nằm trong $\operatorname{dom} f$, nên $\operatorname{int} \operatorname{dom} f$ khác rỗng.

Bước 1: một cận trên gần $x$. Cho $x \in \operatorname{int} \operatorname{dom} f$. Chọn $\rho > 0$ với $z = x + \rho (x - x_0) \in \operatorname{dom} f$, và đặt $\lambda = \rho/(1 + \rho)$. Khi đó $x = (1 - \lambda) z + \lambda x_0$. Mỗi điểm của $B(x, \lambda \delta)$ có dạng $(1 - \lambda) z + \lambda u$ với $u \in B(x_0, \delta)$. Theo tính lồi, $f \le (1 - \lambda) f(z) + \lambda M$ ở đó. Vậy $f \le M'$ trên một hình cầu $B(x, 2r)$ với một $r > 0$ và một $M' < \infty$ nào đó.

Bước 2: một cận dưới. Với $w \in B(x, 2r)$, điểm $2x - w$ cũng thuộc $B(x, 2r)$, và $x$ là trung điểm của $w$ và $2x - w$. Vậy $f(x) \le \frac12 f(w) + \frac12 f(2x - w) \le \frac12 f(w) + \frac12 M'$. Ở đây $f(x)$ hữu hạn, và $f(w) \ge 2 f(x) - M'$. Với $K = \max(M', \lvert 2 f(x) - M' \rvert)$, ta được $\lvert f \rvert \le K$ trên $B(x, 2r)$.

Bước 3: cận Lipschitz. Cho $w \ne w'$ trong $B(x, r)$, và đặt $d = \lVert w' - w \rVert$ và $w'' = w' + r (w' - w)/d$. Khi đó $\lVert w'' - x \rVert < 2r$, và $w' = (1 - t) w + t w''$ với $t = d/(d + r)$. Theo tính lồi,
$$ f(w') - f(w) \le t \big( f(w'') - f(w) \big) \le \frac{d}{d + r} \, 2K \le \frac{2K}{r} \, d . $$
Đổi chỗ $w$ và $w'$, ta được @eq:lcvf-lipschitz.
:::

Cho một hàm lồi $f$ nhận giá trị $-\infty$ tại $z$. Mỗi $x \in \operatorname{int} \operatorname{dom} f$ nằm trên một đoạn thẳng mở từ $z$ tới một điểm của $\operatorname{dom} f$, nên $f(x) = -\infty$ như trong chứng minh của @prop:lcvf-improper. Vậy định lý áp dụng được cho mọi hàm lồi bị chặn trên gần một điểm và không bằng $-\infty$ trên phần trong của miền hữu hiệu của nó.

::: example ex:lcvf-lipschitz (Một cận và một hằng số)
Cho $f(x) = 1/x$ với $x > 0$ và $f = +\infty$ ở các điểm khác, và lấy $x = 1$. Trên $B(1, \frac12) = (\frac12, \frac32)$ ta có $\frac23 < f < 2$, nên $r = \frac14$ và $K = 2$ dùng được. Định lý cho hằng số Lipschitz $2K/r = 16$ trên $(\frac34, \frac54)$. Hằng số đúng ở đó là $\sup 1/x^2 = \frac{16}{9}$. Cận này thô, nhưng nó không dùng đạo hàm nào.
:::

Như với các phiếm hàm tuyến tính, chỉ cần một cận trên ở một hình cầu là có tính liên tục. Cho $f \colon X \to (-\infty, +\infty]$ lồi. Khi đó các điều sau tương đương: $f$ bị chặn trên trên một tập mở khác rỗng; $f$ liên tục tại một điểm của miền hữu hiệu của nó; $f$ liên tục trên $\operatorname{int} \operatorname{dom} f \ne \emptyset$. Phát biểu thứ nhất cho phát biểu thứ ba theo @thm:lcvf-lipschitz, phát biểu thứ ba cho ngay phát biểu thứ hai, và một hàm liên tục tại $x$ với $f(x) < +\infty$ thì không vượt quá $f(x) + 1$ gần $x$.

## Tính đầy đủ và tính nửa liên tục dưới

Phần trong đại số của một tập lồi $C$ gồm các điểm $x$ sao cho với mỗi $v \in X$ có một $\varepsilon > 0$ với $x + tv \in C$ khi $0 \le t \le \varepsilon$ (@def:csep-core). Theo @thm:csep-core, với các tập lồi đóng trong một không gian Banach, phần trong đại số và phần trong trùng nhau. Một miền hữu hiệu không nhất thiết đóng, nên ta cần một dạng cho các hàm.

::: theorem thm:lcvf-core (Tính liên tục trên một không gian Banach) {lean="none: phát biểu dùng phần trong đại số của một tập, mà thư viện này chưa phát biểu"}
Cho $X$ là một không gian Banach và $f \in \Gamma_0(X)$. Khi đó $\operatorname{core} \operatorname{dom} f = \operatorname{int} \operatorname{dom} f$, và $f$ liên tục trên tập này.
:::

Kế hoạch: phủ $X$ bằng một số đếm được các tập đóng mà trên đó $f$ bị chặn, dùng định lý Baire để tìm một hình cầu mà trên đó $f$ bị chặn, rồi áp dụng @thm:lcvf-lipschitz.

::: proof
Phần trong luôn nằm trong phần trong đại số. Cho $x_0 \in \operatorname{core} \operatorname{dom} f$. Với $n = 1, 2, \dots$, cho
$$ E_n = \{ v \in X : f(x_0 + v/n) \le n \} . $$
Mỗi $E_n$ đóng. Đây là chỗ ta dùng tính nửa liên tục dưới: $E_n$ là nghịch ảnh của tập đóng $\{ f \le n \}$ qua ánh xạ liên tục $v \mapsto x_0 + v/n$.

Các tập $E_n$ phủ $X$. Cho $v \in X$. Vì $x_0$ thuộc phần trong đại số, có một $\varepsilon > 0$ với $x_0 + tv \in \operatorname{dom} f$ khi $0 \le t \le \varepsilon$. Trên đoạn thẳng này $f$ lồi và hữu hạn, nên $f(x_0 + tv) \le m = \max(f(x_0), f(x_0 + \varepsilon v))$. Với $n \ge \max(1/\varepsilon, m)$ ta được $f(x_0 + v/n) \le m \le n$, nên $v \in E_n$.

Đây là chỗ ta dùng tính đầy đủ. Theo định lý Baire (@cor:baire-category, phần 3), một $E_n$ nào đó chứa một hình cầu $B(v_0, \eta)$. Khi đó $f \le n$ trên hình cầu $B(z, \eta/n)$ với tâm $z = x_0 + v_0/n$. Vậy $f$ bị chặn trên trên một hình cầu, và @thm:lcvf-lipschitz cho thấy $f$ liên tục trên $\operatorname{int} \operatorname{dom} f$.

Còn phải thấy rằng $x_0$ là một điểm trong. Vì $x_0$ thuộc phần trong đại số, $w = x_0 - s (z - x_0) \in \operatorname{dom} f$ với một $s > 0$ nào đó. Khi đó $x_0 = \frac{1}{1 + s} w + \frac{s}{1 + s} z$, và Bước 1 trong chứng minh của @thm:lcvf-lipschitz cho thấy $f$ bị chặn trên trên một hình cầu quanh $x_0$. Vậy $x_0 \in \operatorname{int} \operatorname{dom} f$.
:::

## Các giả thiết cần ở đâu

Không thể bỏ tính đầy đủ. Cho $c_{00}$ là không gian các dãy hữu hạn với chuẩn của $\ell^2$, và cho $C = \{ x \in c_{00} : \lvert x_n \rvert \le 1/n \text{ với mọi } n \}$. Tập này đóng và lồi, nên $\iota_C \in \Gamma_0(c_{00})$. Một vectơ $v$ với $v_n = 0$ khi $n > N$ có $tv \in C$ với $t$ nhỏ, nên $0$ thuộc phần trong đại số của $C$. Nhưng $\frac{2}{n} e_n \notin C$ dần tới $0$, nên $0$ không phải là một điểm trong, và $\iota_C$ không liên tục tại $0$. @exr:lcvf-c00 cho một ví dụ với một hàm hữu hạn.

Không thể bỏ tính nửa liên tục dưới. Phiếm hàm tuyến tính không bị chặn $\ell$ của đoạn mở đầu, trên một không gian Banach, có $\operatorname{core} \operatorname{dom} \ell = X = \operatorname{int} \operatorname{dom} \ell$, và nó không liên tục tại điểm nào. Vậy theo định lý, nó không nửa liên tục dưới. Lập luận trực tiếp: hạt nhân của nó trù mật, nên $\{ \ell \le 0 \} \ne X$ không đóng.

::: check chk:lcvf-continuity
(a) Cho $f$ lồi trên một không gian định chuẩn với $f \le 1$ trên $B(0, 1)$ và $f(0) = 0$. Hãy đưa ra một hằng số Lipschitz của $f$ trên $B(0, \frac12)$ từ chứng minh của @thm:lcvf-lipschitz. (b) Bước nào trong chứng minh của @thm:lcvf-core không còn đúng với $\iota_C$ trên $c_{00}$ ở trên?
:::
