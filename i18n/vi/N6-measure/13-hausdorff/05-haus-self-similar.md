---
title: "Các tập tự đồng dạng"
source: content/N6-measure/13-hausdorff/05-haus-self-similar.md
source_hash: "661d5e6e"
translator: agent
reviewed_by: ""
---

Nhắc lại từ N3 khái niệm hệ hàm lặp: các ánh xạ co $f_1, \dots, f_q$ của một không gian mêtric đầy đủ (@def:cmap-ifs). Theo @thm:cmap-hutchinson có đúng một tập compact khác rỗng $F$ với $F = f_1(F) \cup \dots \cup f_q(F)$, đó là tập hút (@def:cmap-attractor). Trong mục này mỗi $f_i$ là một phép đồng dạng của $\mathbb{R}^n$ với tỉ số $r_i \in (0, 1)$. Khi đó $F$ là hợp của $q$ bản sao của chính nó, được co theo các tỉ số $r_1, \dots, r_q$, và ta gọi nó là tập tự đồng dạng. Tập Cantor đến từ $x/3$ và $x/3 + \frac23$. @fig:haus-sierpinski cho thấy tam giác Sierpiński, đến từ ba ánh xạ có tỉ số $\frac12$.

::: figure fig:haus-sierpinski {fig=n6-haus-sierpinski width=0.8}
Trái: tam giác $T$ có các đỉnh $(0, 0)$, $(1, 0)$ và $(\frac12, \frac{\sqrt3}{2})$, cùng các ảnh của nó qua $f_1(x) = x/2$, $f_2(x) = x/2 + (\frac12, 0)$ và $f_3(x) = x/2 + (\frac14, \frac{\sqrt3}{4})$. Chúng chỉ gặp nhau ở các đỉnh. Phải: bước $5$, gồm $3^5 = 243$ ảnh của $T$ qua mọi hợp thành của năm ánh xạ.
:::

Giả sử các bản sao $f_i(F)$ chồng lên nhau trên các tập có độ đo $\mathcal{H}^s$ bằng $0$ và $0 < \mathcal{H}^s(F) < \infty$. Khi đó @prop:haus-scaling cho $\mathcal{H}^s(F) = \sum_i r_i^s \mathcal{H}^s(F)$, nên $\sum_i r_i^s = 1$. Điều này gợi ý định nghĩa tiếp theo (@exr:haus-heuristic).

::: definition def:haus-similarity-dimension (Số chiều đồng dạng)
Cho $r_1, \dots, r_q \in (0, 1)$ và $\varphi(s) = r_1^s + \dots + r_q^s$. Hàm $\varphi$ liên tục và giảm ngặt, với $\varphi(0) = q \ge 1$ và $\varphi(s) \to 0$ khi $s \to \infty$. Số duy nhất $s \ge 0$ với $\varphi(s) = 1$ là **số chiều đồng dạng** của các tỉ số.
:::

Với $q$ tỉ số bằng nhau $r$, phương trình $q r^s = 1$ cho $s = \log q/\log(1/r)$: $\log 2/\log 3 \approx 0.6309$ với tập Cantor và $\log 3/\log 2 \approx 1.5850$ với tam giác Sierpiński. Với các tỉ số $\frac12$ và $\frac14$, đặt $u = 2^{-s}$. Khi đó $u + u^2 = 1$, nên $u = (\sqrt5 - 1)/2$ và $s = \log\frac{1 + \sqrt5}{2} / \log 2 \approx 0.6942$. @fig:haus-similarity vẽ $\varphi$ cho ba trường hợp này.

::: figure fig:haus-similarity {fig=n6-haus-similarity width=0.8}
Hàm $\varphi(s) = \sum_i r_i^s$ với các tỉ số $(\frac13, \frac13)$, $(\frac12, \frac14)$ và $(\frac12, \frac12, \frac12)$. Các chấm đánh dấu các nghiệm của $\varphi(s) = 1$, tìm được bằng phép chia đôi: $0.6309$, $0.6942$ và $1.5850$.
:::

Nói chung nghiệm không có dạng đóng, nhưng phép chia đôi tìm được nó, vì $\varphi$ giảm.

::: algorithm alg:haus-similarity (Số chiều đồng dạng bằng phép chia đôi)
1. cho các tỉ số $r_1, \dots, r_q \in (0, 1)$ và một sai số cho phép $\varepsilon > 0$
2. đặt $lo = 0$ và $hi = 1$
3. khi $\varphi(hi) > 1$
4. | đặt $hi = 2 \, hi$
5. khi $hi - lo > \varepsilon$
6. | đặt $mid = (lo + hi)/2$
7. | nếu $\varphi(mid) > 1$ thì đặt $lo = mid$, nếu không thì đặt $hi = mid$
8. trả về $(lo + hi)/2$
:::

```go file=examples/N6/hausdorff/hausdorff.go region=bisect
lo, hi := 0.0, 1.0
for phi(hi) > 1 {
    hi *= 2
}
for hi-lo > tol {
    mid := (lo + hi) / 2
    if phi(mid) > 1 {
        lo = mid
    } else {
        hi = mid
    }
}
return (lo + hi) / 2
```

Ở đây `phi` là $\varphi$. Các bài kiểm thử Go kiểm tra nghiệm cho các tập của chương này so với dạng đóng của chúng, tới $10^{-12}$.

## Nguyên lý phân bố khối lượng

Các cận trên của $\mathcal{H}^s$ đến từ một phủ tốt. Một cận dưới phải đúng với mọi phủ, và một độ đo cho cận đó qua **nguyên lý phân bố khối lượng**.

::: theorem thm:haus-mass-distribution (Nguyên lý phân bố khối lượng)
Cho $E$ là một tập Borel trong một không gian mêtric $X$, và $\mu$ là một độ đo trên các tập Borel của $X$ với $\mu(E) > 0$. Cho $s \ge 0$, $b > 0$ và $\varepsilon > 0$, và giả sử $\mu(U) \le b \, (\operatorname{diam} U)^s$ với mọi tập đóng $U$ có $\operatorname{diam} U \le \varepsilon$. Khi đó $\mathcal{H}^s(E) \ge \mu(E)/b$, nên $\dim_H E \ge s$.
:::

::: proof
Cho $\delta \le \varepsilon$, và cho $\{U_j\}$ là một δ-phủ của $E$ bằng các tập đóng. Khi đó $\mu(E) \le \sum_j \mu(U_j) \le b \sum_j (\operatorname{diam} U_j)^s$. Theo @thm:haus-properties (3), $\mathcal{H}^s_\delta(E) \ge \mu(E)/b$. Cho $\delta \to 0$.
:::

Với tập Cantor, độ đo là độ đo Cantor $\mu_c$ của Chương 3, với $\mu_c(C) = 1$ (@prop:omeas-cantor-measure). Hàm Cantor tăng thêm $2^{-k}$ trên mỗi khoảng của $C_k$, nên mỗi khoảng có khối lượng $2^{-k}$. @fig:haus-mass cho thấy một khoảng ngắn không bao giờ chứa nhiều khối lượng này.

::: figure fig:haus-mass {fig=n6-haus-mass width=0.95}
Trái: hàm Cantor $c$, một khoảng $U = [0.6, 0.8]$ và khối lượng của nó $\mu_c(U) = c(0.8) - c(0.6) = \frac34 - \frac12 = \frac14$. Phải: khối lượng lớn nhất $\mu_c([x, x + h])$ của một khoảng có độ dài $h$, trên các trục logarit. Các chấm nằm dưới đường $h^{\,s}$, và các chấm lớn hơn, tại $h = 3^{-k}$, nằm trên đường đó. Chứng minh của @prop:haus-cantor dùng cận yếu hơn $2 h^{\,s}$ (nét đứt).
:::

::: proposition prop:haus-cantor
Cho $s = \log 2/\log 3$. Khi đó $\frac12 \le \mathcal{H}^s(C) \le 1$, nên $\dim_H C = \log 2/\log 3$.
:::

::: proof
Phủ bằng $C_k$ cho $\mathcal{H}^s_{3^{-k}}(C) \le 2^k 3^{-ks} = 1$, nên $\mathcal{H}^s(C) \le 1$. Với cận dưới, cho $U$ là một tập đóng với $0 < \operatorname{diam} U < 1$. Lấy $k \ge 0$ với $3^{-k-1} \le \operatorname{diam} U < 3^{-k}$. Các khe giữa các khoảng của $C_k$ có độ dài ít nhất $3^{-k}$, nên $U$ cắt nhiều nhất một khoảng của $C_k$, như trong @fig:haus-cantor-covers. Vì $\mu_c$ gán cho $\mathbb{R} \setminus C_k$ độ đo $0$,
$$ \mu_c(U) \le 2^{-k} = 3^{-ks} = 2 \, (3^{-k-1})^s \le 2 \, (\operatorname{diam} U)^s . $$
Một điểm có độ đo $\mu_c$ bằng $0$. Vậy @thm:haus-mass-distribution với $b = 2$ và $\varepsilon = \frac12$ cho $\mathcal{H}^s(C) \ge \frac12$.
:::

::: figure fig:haus-cantor-covers {fig=n6-haus-cantor-covers width=0.95}
Các bước $C_0, \dots, C_4$: $C_k$ có $2^k$ khoảng có độ dài $3^{-k}$, và $2^k (3^{-k})^s = 1$. Dải $U = [0.62, 0.69]$ có $3^{-3} \le \operatorname{diam} U < 3^{-2}$, nên nó chỉ cắt một khoảng của $C_2$, ở đây là $[\frac69, \frac79]$.
:::

Thật ra $\mathcal{H}^s(C) = 1$, và @exr:haus-hausdorff chứng minh điều đó.

## Điều kiện tập mở

Lập luận gợi ý ở trên cần các bản sao không chồng lên nhau nhiều. Các phép đồng dạng $f_1, \dots, f_q$ thỏa **điều kiện tập mở** nếu có một tập mở bị chặn khác rỗng $V$ với $f_i(V) \subseteq V$ với mỗi $i$ và $f_i(V) \cap f_j(V) = \varnothing$ với $i \ne j$. Với tập Cantor lấy $V = (0, 1)$, và với tam giác Sierpiński lấy tam giác mở bên trong $T$. @fig:haus-koch cho thấy đường cong Koch, đến từ bốn ánh xạ có tỉ số $\frac13$, với một tam giác $V$.

::: figure fig:haus-koch {fig=n6-haus-koch width=0.95}
Các bước $0$, $1$, $2$ và $4$ của đường cong Koch, tập hút của $f_1(z) = z/3$, $f_2(z) = e^{i\pi/3} z/3 + \frac13$, $f_3(z) = e^{-i\pi/3} z/3 + \frac12 + \frac{\sqrt3}{6} i$ và $f_4(z) = z/3 + \frac23$ trong ký hiệu số phức. Bước $k$ có $4^k$ đoạn thẳng và độ dài $(4/3)^k$. Tam giác mở $V$ có các đỉnh $0$, $1$ và $\frac12 + \frac{\sqrt3}{6} i$ được tô màu, và ở bước $1$ bốn ảnh của nó cũng vậy. Chúng nằm trong $V$ và không chồng lên nhau.
:::

::: theorem thm:haus-self-similar (Số chiều của các tập tự đồng dạng)
Cho $f_1, \dots, f_q$ là các phép đồng dạng của $\mathbb{R}^n$ với các tỉ số $r_i \in (0, 1)$, cho $F$ là tập hút của chúng, và cho $s$ là số chiều đồng dạng của các tỉ số.

1. $\mathcal{H}^s(F) \le (\operatorname{diam} F)^s < \infty$, nên $\dim_H F \le s$.
2. Nếu điều kiện tập mở được thỏa, thì $\mathcal{H}^s(F) > 0$, nên $\dim_H F = s$.
:::

::: proof
(1) Với một từ $w = i_1 \dots i_k$ đặt $f_w = f_{i_1} \circ \dots \circ f_{i_k}$, một phép đồng dạng với tỉ số $r_w = r_{i_1} \cdots r_{i_k}$. Dùng $F = \bigcup_i f_i(F)$ $k$ lần, ta được $F$ là hợp của các tập $f_w(F)$ trên $q^k$ từ có độ dài $k$. Mỗi tập có đường kính $r_w \operatorname{diam} F \le \delta_k = (\max_i r_i)^k \operatorname{diam} F$, và $\sum_w r_w^s = (\sum_i r_i^s)^k = 1$. Vậy $\mathcal{H}^s_{\delta_k}(F) \le \sum_w (r_w \operatorname{diam} F)^s = (\operatorname{diam} F)^s$. Cho $k \to \infty$.

(2) Ta phát biểu phần này không chứng minh. Moran chứng minh nó cho các tập dựng từ các mảnh đồng dạng [@moran1946], và Hutchinson chứng minh nó cho các tập hút có điều kiện tập mở [@hutchinson1981]. Chứng minh áp dụng @thm:haus-mass-distribution cho độ đo tự nhiên trên $F$, độ đo gán cho mỗi $f_w(F)$ khối lượng $r_w^s$ [@falconer2014, Chapter 9].
:::

Vậy tam giác Sierpiński có số chiều $\log 3/\log 2 \approx 1.5850$ và đường cong Koch có số chiều $\log 4/\log 3 \approx 1.2619$. Khi không có điều kiện tập mở, phần (2) có thể sai (@exr:haus-hutchinson).

::: check chk:haus-self-similar
1. Tìm số chiều đồng dạng của năm ánh xạ có tỉ số $\frac13$.
2. Trong chứng minh của @prop:haus-cantor, số $k$ nào ứng với $U = [0.62, 0.69]$, và nó cho cận nào của $\mu_c(U)$?
3. Vì sao điều kiện tập mở được thỏa với $x/2$ và $x/2 + \frac12$ trên $\mathbb{R}$, và tập hút là gì?
:::
