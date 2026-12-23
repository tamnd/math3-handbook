---
title: Bài tập
source: content/N3-real-analysis/11-banach-derivatives/exercises.md
source_hash: "6f3bd033"
translator: agent
reviewed_by: ""
---

::: exercise exr:bder-linear-bilinear-maps {level=1}
Tìm đạo hàm của mỗi ánh xạ trên $C[0, 1]$ với chuẩn max, và chặn phần dư.

1. $L(f) = \int_0^1 x f(x) \, dx$.
2. $Q(f) = f(0) f(1)$.
3. $P(f, g) = \int_0^1 f g \, dx$ trên $C[0, 1] \times C[0, 1]$.
:::

::: exercise exr:bder-cube-integral {level=1}
Cho $F(f) = \int_0^1 f(x)^3 \, dx$ trên $C[0, 1]$.

1. Chứng minh rằng $DF(f) h = 3 \int_0^1 f^2 h \, dx$, với phần dư có chuẩn nhiều nhất là $(3 \lVert f \rVert_\infty + \lVert h \rVert_\infty) \lVert h \rVert_\infty^2$.
2. Chứng minh rằng $\lVert DF(f) - DF(g) \rVert \le 3 (\lVert f \rVert_\infty + \lVert g \rVert_\infty) \lVert f - g \rVert_\infty$, nên $F$ thuộc lớp $C^1$.
3. Tìm các hàm $f$ với $DF(f) = 0$.
:::

::: exercise exr:bder-gateaux-examples {level=1}
1. Cho $f(x, y) = x^2 y / (x^4 + y^2)$ với $(x, y) \ne 0$, và $f(0) = 0$. Chứng minh rằng $\partial_v f(0) = u^2 / w$ với $v = (u, w)$ có $w \ne 0$, và $\partial_v f(0) = 0$ khi $w = 0$. Ánh xạ $v \mapsto \partial_v f(0)$ có tuyến tính không? Hàm $f$ có liên tục tại $0$ không?
2. Cho $f(x) = \lVert x \rVert_\infty = \max(|x_1|, |x_2|)$ trên $\mathbb{R}^2$. Chứng minh rằng $f$ có đạo hàm Gâteaux $h \mapsto h_1$ tại $(1, 0)$. Tại $(1, 1)$, chứng minh rằng thương $(f(a + t v) - f(a))/t$ tiến tới $\max(v_1, v_2)$ khi $t \to 0^+$ và tới $\min(v_1, v_2)$ khi $t \to 0^-$. Theo những hướng nào thì $\partial_v f(1, 1)$ tồn tại?
:::

::: exercise exr:bder-chain-examples {level=1}
Dùng quy tắc dây chuyền và @ex:bder-square-integral để tính đạo hàm của các ánh xạ sau trên $C[0, 1]$.

1. $f \mapsto \sin \big( \int_0^1 f^2 \big)$.
2. $f \mapsto \big( \int_0^1 f \big)^2$.
3. $f \mapsto \int_0^1 e^{f(x)} \, dx$. Dùng @prop:bder-superposition.
:::

::: exercise exr:bder-square-inverse {level=2}
Cho $X$ là một không gian Banach, và viết $L(X)$ thay cho $L(X, X)$.

1. Chứng minh rằng $f(A) = A^2$ trên $L(X)$ có $Df(A) H = AH + HA$. Khi nào thì nó bằng $2AH$?
2. Chứng minh rằng $A \mapsto A^n$ có đạo hàm $H \mapsto \sum_{k = 0}^{n - 1} A^k H A^{n - 1 - k}$.
3. Lấy đạo hàm đẳng thức $A \, A^{-1} = I$ bằng quy tắc tích, và tìm lại @eq:bder-inverse-derivative. Vì sao điều này không chứng minh được rằng $A \mapsto A^{-1}$ khả vi?
:::

::: exercise exr:bder-gateaux-discontinuous {level=2}
Cho $f(x, y) = 1$ khi $y = x^2$ và $x \ne 0$, và $f(x, y) = 0$ trong các trường hợp còn lại.

1. Chứng minh rằng mỗi đường thẳng qua gốc tọa độ cắt parabol $y = x^2$ tại nhiều nhất một điểm khác gốc tọa độ.
2. Suy ra rằng $\partial_v f(0) = 0$ với mỗi $v$, nên $f$ có đạo hàm Gâteaux bằng $0$ tại gốc tọa độ.
3. Chứng minh rằng $f$ không liên tục tại gốc tọa độ.
:::

::: exercise exr:bder-mean-value-bound {level=2}
1. Cho $f(x, y) = \big( \tfrac12 \sin(x + y), \tfrac12 \cos(x - y) \big)$ trên $\mathbb{R}^2$ với chuẩn Euclid. Chứng minh rằng $\lVert Df(x, y) \rVert \le 1/\sqrt2$, và suy ra rằng $f$ là một ánh xạ co của $\mathbb{R}^2$.
2. Cho $f(t) = (t^2, t^3)$. Chứng minh rằng không có $\xi \in (0, 1)$ nào với $f(1) - f(0) = f'(\xi)$, và kiểm tra @thm:bder-mean-value trên $[0, 1]$.
3. Cho $f \colon U \to Y$ khả vi trên một tập lồi mở $U$ với $\lVert Df(x) - I \rVert \le \frac12$, trong đó $Y = X$. Chứng minh rằng $\frac12 \lVert x - x' \rVert \le \lVert f(x) - f(x') \rVert \le \frac32 \lVert x - x' \rVert$.
:::

::: exercise exr:bder-superposition-l1 {level=2}
Trang bị cho $C[0, 1]$ chuẩn $\lVert h \rVert_1 = \int_0^1 |h|$, và cho $N(f) = \sin \circ f$.

1. Chứng minh rằng nếu $N$ khả vi tại $0$ thì $DN(0) h = h$. Dùng các đạo hàm theo hướng.
2. Cho $h_n$ là hàm lều với $h_n(\tfrac12) = \pi$, tuyến tính trên $[\tfrac12 - \tfrac1n, \tfrac12]$ và trên $[\tfrac12, \tfrac12 + \tfrac1n]$ và bằng không ở chỗ khác. Chứng minh rằng $\lVert h_n \rVert_1 = \pi/n$ và $\lVert \sin \circ h_n - h_n \rVert_1 = (\pi^2 - 4)/(n \pi)$.
3. Suy ra rằng $N$ không khả vi tại $0$ với chuẩn này.
:::

::: exercise exr:bder-strict-needed {level=2}
Cho $f(x) = x + 2 x^2 \sin(1/x)$ với $x \ne 0$, và $f(0) = 0$.

1. Chứng minh rằng $f'(0) = 1$.
2. Chứng minh rằng $f'(x) < 0$ tại $x = 1/(2\pi n)$ với $n$ lớn, và suy ra rằng $f$ không đơn ánh trên bất kỳ khoảng nào quanh $0$.
3. Chứng minh rằng $f$ không khả vi ngặt tại $0$. Giả thiết nào của @thm:bder-inverse-function không thỏa mãn?
:::

::: exercise exr:bder-newton-compute {level=2 compute=true}
Dùng chương trình `newtonbvp` của @sec:bder-newton, hoặc chương trình của riêng bạn.

1. Với $\lambda = 1$ và $n = 99$, chạy phương pháp Newton từ $u = 0$. In ra chuẩn max của các bước và các tỉ số $\lVert s_{k+1} \rVert / \lVert s_k \rVert^2$.
2. Lặp lại với $n = 49$ và $n = 199$, và so sánh $u(\tfrac12)$ với giá trị đúng $0.140539$. Sai số thay đổi thế nào theo $h$?
3. Tìm nghiệm trên với $\lambda = 1, 2, 3$ từ các điểm xuất phát $c x(1 - x)$, và ghi lại $u(\tfrac12)$. Những giá trị nào của $c$ dẫn tới nó?
4. Chứng minh rằng phương pháp không hội tụ với $\lambda = 4$, và xác định giá trị của $\lambda$ gần $3.51$ tại đó hai nghiệm gặp nhau.
:::

::: exercise exr:bder-lean {level=2 lean=true}
Trong Mathlib một ánh xạ song tuyến tính bị chặn là `IsBoundedBilinearMap 𝕜 b` với một ánh xạ `b : E × F → G`, và đạo hàm của nó tại `p` là `h.deriv p`. Phát biểu và chứng minh trong Lean rằng một ánh xạ song tuyến tính bị chặn có đạo hàm @eq:bder-bilinear tại mỗi điểm, và áp dụng nó cho tích của các số thực. Dùng `IsBoundedBilinearMap.hasFDerivAt` và `isBoundedBilinearMap_mul`.
:::

::: lean exr:bder-lean
:::

::: exercise exr:bder-global-inverse {level=3}
Cho $X$ và $Y$ là các không gian Banach, cho $A \in L(X, Y)$ khả nghịch với $\beta = \lVert A^{-1} \rVert$, và cho $f \colon X \to Y$ thuộc lớp $C^1$ với $\lVert Df(x) - A \rVert \le 1/(2\beta)$ với mọi $x \in X$.

1. Chứng minh rằng $\varphi_y(x) = x + A^{-1}(y - f(x))$ là một ánh xạ co của $X$ với mỗi $y \in Y$.
2. Suy ra rằng $f$ là một song ánh từ $X$ lên $Y$, và nghịch đảo $g$ của nó là Lipschitz với hằng số $2\beta$.
3. Chứng minh rằng $g$ thuộc lớp $C^1$.
4. Áp dụng kết quả cho $f(x) = 2x + \sin x$ trên $\mathbb{R}$, và cho $u \mapsto u' + \frac14 \sin u$ từ $\{ u \in C^1[0, 1] : u(0) = 0 \}$ vào $C[0, 1]$.
:::

::: exercise exr:bder-inverse-from-implicit {level=3}
Suy ra phần đầu của @thm:bder-inverse-function từ @thm:bder-implicit-function. Áp dụng định lý hàm ẩn cho $F(y, x) = f(x) - y$ gần $(f(a), a)$, và chứng minh rằng ánh xạ $g$ mà nó cho là một nghịch đảo địa phương của $f$. Sau đó tìm $Dg$ từ @eq:bder-implicit-derivative.
:::

::: exercise exr:bder-newton-schulz {level=3}
Cho $X$ là một không gian Banach, và cho $A \in L(X)$ khả nghịch.

1. Chứng minh rằng phương pháp Newton cho $f(B) = B^{-1} - A$ trên các toán tử khả nghịch có bước $N(B) = 2B - BAB$.
2. Cho $B_{k+1} = 2B_k - B_k A B_k$. Chứng minh rằng $I - A B_{k+1} = (I - A B_k)^2$.
3. Suy ra rằng $B_k \to A^{-1}$ khi $\lVert I - A B_0 \rVert < 1$, và chặn $\lVert I - A B_k \rVert$. Vì sao phương pháp này không dùng phép nghịch đảo nào?
:::

::: exercise exr:bder-bratu-contraction {level=3}
Cho $K$ là toán tử của @ex:bder-integral-equation, với $\lVert K \rVert = 1/8$, và cho $T(u) = K(e^u)$ trên $C[0, 1]$.

1. Chứng minh rằng một hàm $u$ với $u = T(u)$ thuộc lớp $C^2$ và là nghiệm của $-u'' = e^u$ với $u(0) = u(1) = 0$.
2. Cho $E = \{ u : \lVert u \rVert_\infty \le 0.15 \}$. Chứng minh rằng $T$ biến $E$ vào $E$ và là một ánh xạ co của $E$ với hằng số $e^{0.15}/8 < 0.15$.
3. Suy ra rằng bài toán có đúng một nghiệm trong $E$, và so sánh với giá trị $u(\tfrac12) = 0.1405$ của @sec:bder-newton.
4. Chứng minh rằng một nghiệm $u$ với $u \ge 0$ và $\lVert u \rVert_\infty \le 0.15$ cũng thỏa mãn $u \ge x(1 - x)/2$.
:::

::: exercise exr:bder-operator-exp {level=3}
Cho $X$ là một không gian Banach, và cho $\exp(A) = \sum_{k \ge 0} A^k / k!$ trên $L(X)$. Cho $P_k(A) H = \sum_{j = 0}^{k - 1} A^j H A^{k - 1 - j}$, đạo hàm của $A \mapsto A^k$ từ @exr:bder-square-inverse.

1. Chứng minh rằng chuỗi hội tụ tuyệt đối, với $\lVert \exp(A) \rVert \le e^{\lVert A \rVert}$.
2. Cho $a = \lVert A \rVert$ và $t = \lVert H \rVert$. Khai triển $(A + H)^k$ và chứng minh rằng $\lVert (A + H)^k - A^k - P_k(A) H \rVert \le (a + t)^k - a^k - k a^{k - 1} t$. Suy ra rằng $\exp$ khả vi, với $D\exp(A) = \sum_{k \ge 1} P_k(A)/k!$ và phần dư có chuẩn nhiều nhất là $e^{a + t} - e^a - t e^a$.
3. Chứng minh rằng $\lVert P_k(A) - P_k(B) \rVert \le k (k - 1) R^{k - 2} \lVert A - B \rVert$ với $\lVert A \rVert, \lVert B \rVert \le R$. Suy ra rằng $\exp$ thuộc lớp $C^1$.
4. Suy ra rằng có các tập mở $U_0 \ni 0$ và $V_0 \ni I$ sao cho mỗi $B \in V_0$ là $\exp(A)$ với đúng một $A \in U_0$.
5. Chứng minh rằng $D\exp(A) H = \exp(A) H$ khi $AH = HA$. Tìm các ma trận $2 \times 2$ với $D\exp(A) H \ne \exp(A) H$.
:::

::: exercise exr:bder-lyusternik-graves {level=4 source=graves1950}
Cho $X$ và $Y$ là các không gian Banach, cho $f \colon U \to Y$ thuộc lớp $C^1$ gần $a$, và cho $Df(a)$ có một nghịch đảo phải bị chặn $R \in L(Y, X)$, với $Df(a) R = I$. Chứng minh rằng ảnh của mỗi hình cầu quanh $a$ chứa một hình cầu quanh $f(a)$, theo các bước sau.

1. Chọn $r$ với $\lVert Df(x) - Df(a) \rVert \le 1/(2 \lVert R \rVert)$ trên $\bar B(a, r)$. Với $y$ gần $f(a)$, cho $x_0 = a$ và $x_{k+1} = x_k + R(y - f(x_k))$.
2. Chứng minh rằng $y - f(x_{k+1}) = -\big( f(x_{k+1}) - f(x_k) - Df(a)(x_{k+1} - x_k) \big)$, và suy ra rằng $\lVert y - f(x_{k+1}) \rVert \le \frac12 \lVert y - f(x_k) \rVert$.
3. Chứng minh rằng $(x_k)$ là một dãy Cauchy trong $\bar B(a, r)$ khi $\lVert y - f(a) \rVert < r / (2 \lVert R \rVert)$, và giới hạn $x$ của nó thỏa mãn $f(x) = y$.
4. Chứng minh rằng $f(x) = x_1^2 + x_2^2 - x_3$ trên $\mathbb{R}^3$ biến mỗi hình cầu quanh $0$ thành một tập chứa một khoảng quanh $0$, mặc dù $f$ không đơn ánh gần $0$.
:::

::: exercise exr:bder-kantorovich {level=4 source=ortega2000}
Chứng minh @thm:bder-kantorovich. Cho $\gamma = \beta L$, $q(t) = \frac12 \gamma t^2 - t + \eta$ và $t_0 = 0$, $t_{k+1} = t_k - q(t_k)/q'(t_k)$.

1. Chứng minh rằng $t_k$ tăng tới nghiệm nhỏ hơn $t^*$ của $q$.
2. Chứng minh bằng quy nạp rằng $\lVert Df(x_k)^{-1} \rVert \le \beta / (1 - \gamma t_k) = -\beta / q'(t_k)$ và $\lVert x_{k+1} - x_k \rVert \le t_{k+1} - t_k$. Dùng @prop:bder-inverse-operators và cận $\lVert f(x_{k+1}) \rVert \le \frac12 L \lVert x_{k+1} - x_k \rVert^2$. Để có cận này, trước hết hãy chứng minh một dạng của @lem:bder-mean-value-curve với $\lVert \varphi'(t) \rVert \le \psi'(t)$ cho một hàm thực $\psi$ thuộc lớp $C^1$, với kết luận $\lVert \varphi(1) - \varphi(0) \rVert \le \psi(1) - \psi(0)$.
3. Suy ra rằng $(x_k)$ hội tụ tới một không điểm của $f$ trong $\bar B(x_0, t^*)$.
4. Với $h = \frac12$, chứng minh rằng sự hội tụ của $t_k$ chỉ là tuyến tính, với $t^* - t_k = 2^{-k} t^*$.
:::
