---
title: "Định lý chọn Michael"
source: content/G27-dimension-and-continua/02-paracompact-spaces/08-pcpt-selection.md
source_hash: "b511fdca"
translator: agent
reviewed_by: ""
---

Một phân hoạch đơn vị dán các lựa chọn địa phương thành một hàm liên tục. Định lý chọn Michael áp dụng điều này cho các ánh xạ có giá trị là tập hợp.

Cho $X$ là một không gian và $Y$ là một không gian định chuẩn. Cho $\Phi$ gán cho mỗi $x \in X$ một tập khác rỗng $\Phi(x) \subseteq Y$. Ánh xạ $\Phi$ là *nửa liên tục dưới* khi với mỗi tập mở $V \subseteq Y$, tập $\{ x \in X : \Phi(x) \cap V \neq \emptyset \}$ mở trong $X$. Một *phép chọn liên tục* của $\Phi$ là một ánh xạ liên tục $f \colon X \to Y$ sao cho $f(x) \in \Phi(x)$ với mỗi $x$.

::: theorem thm:pcpt-selection (Định lý chọn Michael, chỉ phát biểu) {lean="none: Mathlib has it as LowerHemicontinuous.exists_continuous_selection for normal paracompact spaces and Fréchet spaces; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Cho $X$ là một không gian Hausdorff paracompact và $Y$ là một không gian Banach. Cho $\Phi$ là một ánh xạ nửa liên tục dưới từ $X$ vào các tập con lồi, đóng, khác rỗng của $Y$. Khi đó $\Phi$ có một phép chọn liên tục.
:::

Michael chứng minh định lý này năm 1956 [@michael1956]. Ở đây ta không chứng minh đầy đủ, mà chỉ phác thảo chứng minh. Mathlib chứng minh nó cho một không gian paracompact chuẩn tắc $X$ và một không gian Fréchet $Y$ [@wilson2026]. Kết quả đó bao gồm phát biểu trên, theo @thm:metz-paracompact-normal.

Chứng minh bắt đầu giống như với một phân hoạch đơn vị. Cố định $\varepsilon > 0$. Với mỗi $x$, chọn một điểm $y_x \in \Phi(x)$ và đặt $W_x = \{ z : \Phi(z) \cap B(y_x, \varepsilon) \neq \emptyset \}$. Tập này mở vì $\Phi$ nửa liên tục dưới, và nó chứa $x$. Cho $(\varphi_x)$ là một phân hoạch đơn vị phụ thuộc $(W_x)$ (@thm:metz-partition), và đặt $f(z) = \sum_x \varphi_x(z) y_x$. Gần mỗi điểm, tổng này hữu hạn, nên $f$ liên tục. Nếu $\varphi_x(z) > 0$ thì $z \in W_x$, nên $y_x$ nằm trong $\Phi(z) + B(0, \varepsilon)$. Tập đó lồi, vì $\Phi(z)$ và quả cầu đều lồi, nên nó chứa tổ hợp lồi $f(z)$. Vậy khoảng cách từ $f(z)$ đến $\Phi(z)$ nhỏ hơn $\varepsilon$.

Michael lấy $f_1$ từ bước này với $\varepsilon = \tfrac12$, rồi áp dụng bước đó với $\varepsilon = 2^{-n-1}$ cho $\Phi_{n+1}(z) = \Phi(z) \cap B(f_n(z), 2^{-n})$. Các giá trị của ánh xạ này lồi, và chúng khác rỗng vì khoảng cách từ $f_n(z)$ đến $\Phi(z)$ nhỏ hơn $2^{-n}$. Ánh xạ này lại nửa liên tục dưới. Cho $V$ mở và $p \in \Phi_{n+1}(z_0) \cap V$, và chọn $r > 0$ với $B(p, r) \subseteq V$ và $\| p - f_n(z_0) \| < 2^{-n} - r$. Với $z$ gần $z_0$, tập $\Phi(z)$ giao $B(p, r/2)$ và $\| f_n(z) - f_n(z_0) \| < r/2$; khi đó một điểm của $\Phi(z) \cap B(p, r/2)$ nằm trong $\Phi_{n+1}(z) \cap V$. Bước trên cho một hàm $f_{n+1}$ cách $\Phi$ một khoảng nhỏ hơn $2^{-n-1}$, với $\| f_{n+1} - f_n \| < 2^{-n} + 2^{-n-1}$. Vậy các hàm $f_n$ hội tụ đều tới một hàm liên tục $f$, vì $Y$ đầy đủ. Các giá trị của $f$ nằm trong $\Phi(z)$ vì $\Phi(z)$ đóng.

Với $Y = \mathbb{R}$ và các giá trị là những đoạn bị chặn $[a(x), b(x)]$, @exr:pcpt-selection-line chứng minh định lý này.

::: check chk:pcpt-selection
1. Cho $\Phi(x) = [0, 1]$ với mỗi $x$. Ánh xạ $\Phi$ có nửa liên tục dưới không, và các phép chọn liên tục của nó là gì?
2. Trên $X = \mathbb{R}$, cho $\Phi(x) = \{ 0 \}$ với $x \le 0$ và $\Phi(x) = [-1, 1]$ với $x > 0$. Ánh xạ $\Phi$ có nửa liên tục dưới không?
:::
