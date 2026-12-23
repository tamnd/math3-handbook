---
title: Bài tập
source: content/G1-topology/12-function-spaces/exercises.md
source_hash: "f2204014"
translator: agent
reviewed_by: ""
---

::: exercise exr:fsp-neighbourhoods {level=1}
Cho $f = 0$ trong $C(\mathbb{R}, \mathbb{R})$. Hãy viết một lân cận cơ sở của $f$ trong tôpô hội tụ điểm, một lân cận cơ sở trong tôpô hội tụ compact và một lân cận cơ sở trong tôpô hội tụ đều. Lân cận nào trong ba lân cận đó chứa ánh xạ $g(x) = x^2/100$?
:::

::: exercise exr:fsp-powers {level=1}
Trên $[0, 1)$ cho $f_n(x) = x^n$. Dãy $(f_n)$ có hội tụ trong $C([0, 1), \mathbb{R})$ với tôpô hội tụ điểm không? Với tôpô compact-mở thì sao? Với mêtric đều thì sao?
:::

::: exercise exr:fsp-homotopy-plane {level=1}
Cho $f, g \colon S^1 \to \mathbb{R}^2$ là $f(\cos s, \sin s) = (\cos s, \sin s)$ và $g(\cos s, \sin s) = (2 + \cos s, \sin s)$. Hãy viết một đồng luân từ $f$ đến $g$. Mỗi ánh xạ $H_t$ có đơn ánh không?
:::

::: exercise exr:fsp-pointwise-product {level=2}
Chứng minh @prop:fsp-pointwise-product.
:::

::: exercise exr:fsp-discrete {level=2}
Cho $X$ là một không gian rời rạc và $Y$ là một không gian tôpô. Chứng minh rằng mọi ánh xạ $X \to Y$ đều liên tục, và tôpô compact-mở trên $C(X, Y) = Y^X$ là tôpô tích.
:::

::: exercise exr:fsp-convex {level=2}
Cho $C \subseteq \mathbb{R}^n$ lồi và $X$ là một không gian tôpô. Chứng minh rằng hai ánh xạ liên tục bất kỳ $X \to C$ đồng luân với nhau, và $C(X, C)$ liên thông đường khi $X$ là không gian Hausdorff compact địa phương.
:::

::: exercise exr:fsp-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng phép lấy giá trị $C(X, Y) \times X \to Y$ liên tục khi $X$ là một không gian compact địa phương, rằng một ánh xạ liên tục $X \times Y \to Z$ cho một ánh xạ liên tục $X \to C(Y, Z)$, và chiều ngược lại khi $Y$ compact địa phương. In ra các tiên đề mà các chứng minh sử dụng.
:::

::: lean exr:fsp-lean
:::

::: exercise exr:fsp-closure-dense {level=3}
Chứng minh rằng $C([0, 1], \mathbb{R})$ trù mật trong $\mathbb{R}^{[0, 1]}$ với tôpô hội tụ điểm.
:::

::: exercise exr:fsp-eval-rationals {level=3}
Chứng minh rằng phép lấy giá trị $C(\mathbb{Q}, \mathbb{R}) \times \mathbb{Q} \to \mathbb{R}$ không liên tục tại $(0, 0)$ đối với tôpô compact-mở. Gợi ý: một tập con compact của $\mathbb{Q}$ có phần trong rỗng.
:::

::: exercise exr:fsp-metric-r {level=3}
Với $f, g \in C(\mathbb{R}, \mathbb{R})$, đặt
$$ D(f, g) = \sum_{n \ge 1} 2^{-n} \min \Bigl( \sup_{|x| \le n} |f(x) - g(x)|, 1 \Bigr) . $$
Chứng minh rằng $D$ là một mêtric đầy đủ có tôpô là tôpô compact-mở.
:::

::: exercise exr:fsp-regular {level=3}
Cho $Y$ là một không gian chính quy. Chứng minh rằng $C(X, Y)$ là một không gian chính quy. Gợi ý: trước hết chứng minh rằng $\{ f : f(K) \subseteq F \}$ đóng khi $K$ compact và $F$ đóng.
:::

::: exercise exr:fsp-ascoli-sin {level=3}
Với $t \in \mathbb{R}$, đặt $f_t(x) = \sin(t x)$. Chứng minh rằng họ $\{ f_t : t \in \mathbb{R} \}$ của $C(\mathbb{R}, \mathbb{R})$ không có bao đóng compact, và họ $\{ f_t : |t| \le 1 \}$ là compact.
:::

::: exercise exr:fsp-fox-paper {level=4 source=fox1945}
Hãy đọc bài báo năm 1945 của Fox. Ông đòi hỏi tính chất nào ở một tôpô trên không gian ánh xạ, và ông dùng tính chất đó cho đồng luân như thế nào? Hãy so sánh kết quả của ông với @thm:fsp-exponential-law.
:::

::: exercise exr:fsp-arens-paper {level=4 source=arens1946}
Hãy đọc bài báo năm 1946 của Arens. Chứng minh rằng khi $X$ là không gian Hausdorff compact địa phương, tôpô compact-mở là tôpô thô nhất trên $C(X, Y)$ làm cho phép lấy giá trị liên tục, như Arens đã chứng minh.
:::

::: exercise exr:fsp-ascoli-paper {level=4 source=ascoli1884}
Ascoli năm 1884 và Arzelà năm 1895 [@arzela1895] đã viết về các họ đường cong. Hãy tìm trong bài báo của Ascoli điều kiện về sau trở thành tính đồng liên tục, và phát biểu điều kiện đó bằng ngôn ngữ của chương này.
:::
