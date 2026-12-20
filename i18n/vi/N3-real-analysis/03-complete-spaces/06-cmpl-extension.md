---
title: Thác triển ánh xạ lên bổ sung đầy đủ
source: content/N3-real-analysis/03-complete-spaces/06-cmpl-extension.md
source_hash: "26ee8ea5"
translator: agent
reviewed_by: ""
---

Một hàm trên một tập trù mật thường có một thác triển tự nhiên lên toàn bộ không gian. Hàm $q \mapsto 2^q$ trên các số hữu tỉ được định nghĩa bằng căn và lũy thừa, và các giá trị của nó tại các số hữu tỉ gần $\sqrt 2$ gợi ý một giá trị cho $2^{\sqrt 2}$. Mục này cho biết khi nào một thác triển như vậy tồn tại và duy nhất. Điều kiện là tính liên tục đều.

Một ánh xạ $f \colon A \to Y$ giữa các không gian mêtric là [liên tục đều]{.idx} khi với mỗi $\varepsilon > 0$ có một $\delta > 0$ với $d_Y(f(a), f(a')) < \varepsilon$ với mọi $a, a' \in A$ có $d(a, a') < \delta$. Với các hàm thực, đây là @def:uniformly-continuous, và Chương 5 nghiên cứu các ánh xạ này một cách tổng quát. Mỗi phép nhúng đẳng cự là liên tục đều, với $\delta = \varepsilon$. Ở đây ta cần một tính chất của chúng: một ánh xạ liên tục đều biến các dãy Cauchy thành các dãy Cauchy. Thật vậy, nếu $(a_n)$ là một dãy Cauchy và $\delta$ ứng với $\varepsilon$, thì $d(a_m, a_n) < \delta$ khi $m$ và $n$ lớn, và do đó $d_Y(f(a_m), f(a_n)) < \varepsilon$.

::: theorem thm:cmpl-extension (Thác triển các ánh xạ liên tục đều)
Cho $A$ là một tập con trù mật của một không gian mêtric $X$, cho $Y$ là một không gian mêtric đầy đủ, và cho $f \colon A \to Y$ liên tục đều. Khi đó có đúng một ánh xạ liên tục đều $g \colon X \to Y$ với $g(a) = f(a)$ với mỗi $a \in A$. Với mỗi $x \in X$ và mỗi dãy $a_n \in A$ với $a_n \to x$,
$$ g(x) = \lim_{n \to \infty} f(a_n) . $$
:::

::: proof
Cho $x \in X$. Vì $A$ trù mật, @thm:mtop-closure-limits cho một dãy $a_n \in A$ với $a_n \to x$. Dãy này là một dãy Cauchy theo @prop:cmpl-cauchy-bounded, nên $(f(a_n))$ là một dãy Cauchy của $Y$, và nó có một giới hạn vì $Y$ đầy đủ. Giới hạn không phụ thuộc vào dãy. Nếu cũng có $b_n \to x$ với $b_n \in A$, thì dãy trộn $a_1, b_1, a_2, b_2, \dots$ hội tụ về $x$. Vậy ảnh của nó qua $f$ hội tụ, và hai dãy con $(f(a_n))$ và $(f(b_n))$ của nó có cùng giới hạn. Ta định nghĩa $g(x)$ là giới hạn này. Với $x \in A$, dãy hằng cho $g(x) = f(x)$.

Ánh xạ $g$ liên tục đều. Cho $\varepsilon > 0$, và cho $\delta$ ứng với $\varepsilon$ đối với $f$. Cho $d(x, x') < \delta$, và chọn $a_n \to x$ và $a'_n \to x'$ trong $A$. Khi đó $d(a_n, a'_n) \to d(x, x') < \delta$, nên $d(a_n, a'_n) < \delta$ khi $n$ lớn, và khi đó $d_Y(f(a_n), f(a'_n)) < \varepsilon$. Qua giới hạn, $d_Y(g(x), g(x')) \le \varepsilon$. Vậy $\delta$ ứng với $2\varepsilon$ đối với $g$.

Về tính duy nhất, cho $h \colon X \to Y$ liên tục đều với $h = f$ trên $A$. Nếu $a_n \to x$ với $a_n \in A$, thì $d(a_n, x) < \delta$ khi $n$ lớn cho $d_Y(h(a_n), h(x)) < \varepsilon$, nên $h(a_n) \to h(x)$. Nhưng $h(a_n) = f(a_n) \to g(x)$. Vậy $h(x) = g(x)$.
:::

::: lean thm:cmpl-extension
:::

Chứng minh tính duy nhất chỉ dùng việc $h$ giữ các giới hạn của dãy. Vậy thác triển là duy nhất ngay cả trong số các ánh xạ liên tục của Chương 5. Định lý không còn đúng khi không có tính liên tục đều, như ví dụ tiếp theo cho thấy.

::: example ex:cmpl-no-extension (Các ánh xạ liên tục không có thác triển)
1. Trên $A = \mathbb{Q}$, một tập con trù mật của $\mathbb{R}$, cho $f(q) = 0$ với $q < \sqrt 2$ và $f(q) = 1$ với $q > \sqrt 2$. Mỗi số hữu tỉ có một khoảng quanh nó trên đó $f$ là hằng, nên $f$ giữ các giới hạn của dãy trong $\mathbb{Q}$. Nhưng các xấp xỉ dưới và xấp xỉ trên của $\sqrt 2$ có các giới hạn $0$ và $1$ qua $f$, nên không thác triển nào giữ các giới hạn tại $\sqrt 2$.
2. Trên $A = (0, 1]$, trù mật trong $[0, 1]$, hàm $f(x) = 1/x$ liên tục, và nó không có thác triển lên $[0, 1]$ với giá trị thực mà giữ giới hạn, vì $f(1/n) = n$ không có giới hạn.
:::

## Các lũy thừa của 2

Định lý thác triển định nghĩa các lũy thừa với số mũ thực. Với một số hữu tỉ $q = k/m$ với $m \ge 1$, cho $2^q$ là căn bậc $m$ dương của $2^k$ (@thm:reals-nth-root). Nó không phụ thuộc vào cách viết $q$ thành phân số, và các quy tắc $2^{q + r} = 2^q 2^r$ và $2^q < 2^r$ với $q < r$ đúng với số mũ hữu tỉ.

::: example ex:cmpl-power-extension (Thác triển $2^q$ lên số mũ thực)
Trên tập con trù mật $A = \mathbb{Q} \cap [0, 1]$ của $[0, 1]$, ánh xạ $q \mapsto 2^q$ liên tục đều. Trước hết, $2^{1/n} \le 1 + \tfrac1n$, vì $(1 + \tfrac1n)^n \ge 1 + n \cdot \tfrac1n = 2$ theo định lý nhị thức. Bây giờ cho $p < q$ là các số hữu tỉ trong $[0, 1]$ với $q - p < \tfrac1n$. Khi đó
$$ 0 < 2^q - 2^p = 2^p (2^{q - p} - 1) < 2 \big(2^{1/n} - 1\big) \le \tfrac2n . $$
Vậy $\delta = \tfrac1n$ ứng với $\varepsilon = \tfrac2n$. Theo @thm:cmpl-extension, có đúng một hàm liên tục đều trên $[0, 1]$ trùng với $2^q$ tại các điểm hữu tỉ, như trong @fig:cmpl-extension. Giá trị của nó tại $x$ là giới hạn của $2^{a_n}$ với một dãy hữu tỉ bất kỳ $a_n \to x$.
:::

::: figure fig:cmpl-extension {fig=n3-cmpl-extension width=0.45}
Các giá trị $2^q$ tại các số hữu tỉ $q$ của $[0, 1]$ có mẫu số không quá $12$, vẽ bằng các chấm. Chúng nằm trên một đường cong, đồ thị của thác triển $2^x$, đường cong này lấp các khoảng trống giữa chúng.
:::

Cùng lập luận đó áp dụng được trên mỗi khoảng bị chặn, và cho $2^x$ với mỗi $x$ thực. N1 thay vào đó định nghĩa $2^x = \exp(x \ln 2)$ (@def:real-power). Hàm $\exp(x \ln 2)$ trùng với $2^q$ tại các điểm hữu tỉ và liên tục đều trên $[0, 1]$, nên theo phần duy nhất của định lý, hai định nghĩa trùng nhau.

## Tính duy nhất của bổ sung đầy đủ

Bây giờ ta chứng minh phần 2 của @thm:cmpl-completion-exists. Cho $(Y, j)$ là một bổ sung đầy đủ của $X$. Ánh xạ $f = j \circ \iota^{-1}$ được định nghĩa trên tập con trù mật $\iota(X)$ của $\widehat{X}$ và lấy giá trị trong không gian đầy đủ $Y$. Nó là một phép nhúng đẳng cự, nên nó liên tục đều. Theo @thm:cmpl-extension, nó thác triển thành một ánh xạ $\varphi \colon \widehat{X} \to Y$ với $\varphi \circ \iota = j$, và $\varphi$ là duy nhất. Ánh xạ $\varphi$ là một phép nhúng đẳng cự: với $\xi, \eta \in \widehat{X}$, chọn $\iota(x_n) \to \xi$ và $\iota(y_n) \to \eta$. Khi đó
$$ d_Y(\varphi(\xi), \varphi(\eta)) = \lim d_Y(j(x_n), j(y_n)) = \lim d(x_n, y_n) = \lim \widehat{d}(\iota(x_n), \iota(y_n)) = \widehat{d}(\xi, \eta) . $$
Ảnh $\varphi(\widehat{X})$ của nó đẳng cự với $\widehat{X}$, nên nó đầy đủ, và nó đóng trong $Y$ theo @thm:cmpl-closed-subspace. Nó chứa tập trù mật $j(X)$, nên nó chứa bao đóng của $j(X)$, tức là $Y$. Vậy $\varphi$ là toàn ánh, và nó là một phép đẳng cự.

::: check chk:cmpl-extension
1. Hàm $f(q) = q^2$ trên $\mathbb{Q}$ có thác triển thành một hàm liên tục đều trên $\mathbb{R}$ không? Trên $\mathbb{Q} \cap [0, 1]$ thì nó có thác triển không?
2. Chứng minh rằng $f(x) = \sin(1/x)$ trên $(0, 1]$ không có thác triển liên tục lên $[0, 1]$.
3. Cho $f \colon A \to Y$ là một phép nhúng đẳng cự của một tập con trù mật $A$ của $X$ vào một không gian đầy đủ $Y$. Chứng minh rằng thác triển $g$ của nó là một phép nhúng đẳng cự của $X$.
:::
