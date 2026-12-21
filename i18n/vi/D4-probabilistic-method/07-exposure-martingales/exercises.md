---
title: Bài tập
source: content/D4-probabilistic-method/07-exposure-martingales/exercises.md
source_hash: "52d21a29"
translator: agent
reviewed_by: ""
---

::: exercise exr:expo-triangles {level=1}
Gọi $T$ là số tam giác của $G(n, p)$, với $n \ge 3$. Hãy tìm $c$ nhỏ nhất sao cho đổi một cặp làm $T$ thay đổi không quá $c$. Hãy tìm $c'$ nhỏ nhất sao cho đổi các cặp tại một đỉnh làm $T$ thay đổi không quá $c'$. Trong hai cửa sổ mà @thm:expo-bounded-differences cho với $T$, cửa sổ nào nhỏ hơn?
:::

::: exercise exr:expo-independence-lipschitz {level=1}
Hãy chứng minh rằng số độc lập $\alpha$ là Lipschitz theo cạnh. Hãy tìm một đồ thị và một cặp mà đổi cặp đó làm $\alpha$ thay đổi đúng 1. Hãy làm tương tự với sắc số.
:::

::: exercise exr:expo-azuma-hundred {level=1}
Một martingale $(X_i)_{0 \le i \le 100}$ có $|X_i - X_{i-1}| \le 1$ với mỗi $i$. Hãy dùng phần 1 của P3, @prop:mart-azuma để tìm $s$ nhỏ nhất mà với nó mệnh đề cho $\mathbb{P}(X_{100} - X_0 \ge s) \le 0.01$. Hãy làm tương tự với @thm:expo-bounded-differences khi $X_{100} - X_0$ là tổng đã quy tâm của 100 biến độc lập nhận giá trị trong $\{0, 1\}$.
:::

::: exercise exr:expo-clique-three {level=1}
Cho $X_0, X_1, X_2, X_3$ là martingale phơi bày cạnh của số clique của $G(3, 1/2)$. Hãy tìm $X_0$ và hai giá trị của $X_1$, rồi kiểm tra rằng trung bình của chúng là $X_0$.
:::

::: exercise exr:expo-which-lipschitz {level=1}
Xét bốn hàm của một đồ thị trên $[n]$: số cạnh, số đỉnh cô lập, bậc lớn nhất và số thành phần liên thông. Với mỗi hàm, hãy tìm $c$ nhỏ nhất sao cho đổi một cặp làm hàm đó thay đổi không quá $c$.
:::

::: exercise exr:expo-vertex-edges {level=2}
Gọi $e(H)$ là số cạnh của $H$. Hãy tìm martingale phơi bày đỉnh $(Y_i)$ của $e(G(n, p))$ dưới dạng tường minh, và chứng minh rằng $|Y_i - Y_{i-1}| \le i - 1$. Với các bước này, @thm:expo-bounded-differences cho gì?
:::

::: exercise exr:expo-from-azuma {level=2}
Cho $f$ và $c_k$ như trong @thm:expo-bounded-differences. Hãy dùng phần 1 của P3, @prop:mart-azuma với martingale $(M_k)$ trong chứng minh để nhận được một cận cho $\mathbb{P}(Z - \mathbb{E}Z \ge t)$. Hãy so sánh nó với @eq:expo-bounded-differences tại $t = \lambda \sqrt{C}$.
:::

::: exercise exr:expo-clique-windows {level=2}
Hãy dùng @thm:expo-bounded-differences để tìm các cửa sổ cho số clique của $G(n, 1/2)$, một lần với phơi bày cạnh và một lần với phơi bày đỉnh. Hãy so sánh cả hai với @thm:smm-clique-two-point.
:::

::: exercise exr:expo-distinct-values {level=2}
Cho $\xi_1, \dots, \xi_N$ độc lập và phân phối đều trên $[K]$, và gọi $X$ là số giá trị phân biệt trong chúng. Hãy chứng minh rằng $X$ là một hàm có chứng nhận và đổi một $\xi_i$ làm $X$ thay đổi không quá 1. @cor:expo-median cho gì với $X$?
:::

::: exercise exr:expo-lis-compute {level=2 compute=true}
Hãy lấy mẫu $L_n$ 400 lần với $n = 10^3$, $10^4$ và $10^5$, dùng độ dài của @alg:expo-patience. Hãy in ra trung bình, trung vị và độ lệch chuẩn mẫu, rồi chia độ lệch chuẩn cho $n^{1/4}$ và cho $n^{1/6}$. Thang đo nào khớp với các mẫu?
:::

::: exercise exr:expo-lean-azuma {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh bất đẳng thức Azuma và Hoeffding với cùng tham số $c$ ở mọi bước. Hãy chứng minh rằng nếu $Y_0$ và mỗi bước về sau, khi biết quá khứ, có hàm sinh mômen dưới Gauss với tham số $c$ thì $\mathbb{P}(\sum_{i < n} Y_i \ge s) \le \exp(-s^2/(2nc))$ với $s \ge 0$. Hãy dùng `ProbabilityTheory.measure_sum_ge_le_of_hasCondSubgaussianMGF`.
:::

::: exercise exr:expo-cube-half {level=2}
Cho $n$ chẵn và cho $A \subseteq \{0, 1\}^n$ là tập các điểm có không quá $n/2$ chữ số 1. Hãy chứng minh rằng $A$ có ít nhất $2^{n-1}$ điểm và $d_H(x, A) = \max(0, |x| - n/2)$, trong đó $|x|$ là số chữ số 1. Hãy dùng bất đẳng thức Hoeffding (P1, @thm:hoeffding) để tìm một bán kính $r$ thỏa $\mathbb{P}(d_H(\xi, A) \ge r) \le \varepsilon$, rồi so sánh nó với bán kính trong @thm:expo-cube.
:::

::: exercise exr:expo-five-values {level=3}
Cho $k \ge 3$ và $\alpha > 1/2 + 1/k$, cho $c > 0$, và đặt $p = n^{-\alpha}$. Hãy chứng minh rằng whp mọi tập có không quá $c\sqrt{n}$ đỉnh của $G(n, p)$ cảm sinh một đồ thị tô được bằng $k$ màu. Từ đó suy ra rằng với $\alpha > 3/4$, whp sắc số của $G(n, p)$ nhận một trong năm giá trị liên tiếp.
:::

::: exercise exr:expo-talagrand-hamming {level=3}
Hãy chứng minh rằng $d_T(x, A) \ge d_H(x, A)/\sqrt{N}$. Từ @thm:expo-talagrand, hãy suy ra một cận có dạng như @thm:expo-cube, rồi so sánh hai bán kính.
:::

::: exercise exr:expo-lcs-talagrand {level=3}
Cho $r \ge 1$, và sửa @def:expo-certifiable sao cho tập $I$ có $|I| \le rs$. Hãy chứng minh rằng khi đó @thm:expo-certifiable đúng với $t\sqrt{rb}$ thay cho $t\sqrt{b}$. Hãy áp dụng điều này với $r = 2$ cho độ dài của một dãy con chung dài nhất của hai từ ngẫu nhiên đều độc lập có độ dài $n$ trên một bảng chữ cái hữu hạn. Sau đó hãy so sánh với P3, @exr:mart-azuma-lcs.
:::

::: exercise exr:expo-matching {level=3}
Gọi $\nu$ là số lớn nhất các cạnh rời nhau trong $G(n, p)$. Hãy chứng minh rằng $\nu$, xem như một hàm của các biến chỉ báo của các cặp, là một hàm có chứng nhận và Lipschitz theo cạnh. Với $p = n^{-3/2}$, hãy so sánh cửa sổ của @cor:expo-median với cửa sổ của @cor:expo-graph-lipschitz.
:::

::: exercise exr:expo-bounded-values {level=4 source=shamirspencer1987}
Hãy đọc bài báo của Shamir và Spencer. Hãy tìm cận cho số giá trị của $\chi(G(n, n^{-\alpha}))$ khi $1/2 < \alpha \le 5/6$, và giải thích bước nào trong chứng minh của @thm:expo-shamir-spencer thay đổi.
:::

::: exercise exr:expo-talagrand-general {level=4 source=talagrand1995}
Hãy đọc bài báo của Talagrand. Hãy tìm dạng của @thm:expo-talagrand trong đó cho một tích tổng quát của các không gian xác suất, rồi so sánh chứng minh của nó với chứng minh trong chương này.
:::
