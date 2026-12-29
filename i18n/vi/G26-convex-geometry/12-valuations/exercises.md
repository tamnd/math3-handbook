---
title: "Bài tập"
source: content/G26-convex-geometry/12-valuations/exercises.md
source_hash: "e0b72b3a"
translator: agent
reviewed_by: ""
---

::: exercise exr:vltn-parallelogram {level=1}
Cắt hình bình hành có các đỉnh $(0, 0)$, $(3, 0)$, $(5, 2)$, $(2, 2)$ thành hai mảnh ghép lại thành một hình chữ nhật. Hãy cho biết các mảnh, phép dời hình và hình chữ nhật.
:::

::: exercise exr:vltn-two-boxes {level=1}
Cho $A = K \cup L$ với $K = [0, 2] \times [0, 1] \times [0, 1]$ và $L = [1, 3] \times [0, 2] \times [0, 1]$. Các $V_j$ của một hộp là các đa thức đối xứng sơ cấp của các cạnh của nó. Dùng @eq:vltn-inclusion-exclusion để tìm $V_0, \dots, V_3$ của $A$. So sánh $V_2(A)$ với một nửa diện tích của $\partial A$, và so sánh $V_1(A)$ với $\frac{1}{2\pi} \sum_e \ell(e) (\pi - \theta(e))$, trong đó tổng lấy trên các cạnh của $A$ với các góc trong của chúng. Kiểm tra các giá trị bằng `BoxUnionV` của `examples/G26/valuations`.
:::

::: exercise exr:vltn-six-figures {level=1}
Tìm $\chi$ của sáu tập sau. (a) Hai điểm. (b) Biên của một tam giác. (c) Hợp của sáu cạnh của một tứ diện. (d) Biên của một hình lập phương. (e) Khung $[0, 3]^2$ bỏ đi hình vuông mở $(1, 2)^2$. (f) Ba hình tròn nằm thành một hàng, trong đó mỗi hình tròn chỉ gặp các hình tròn bên cạnh nó.
:::

::: exercise exr:vltn-dehn-box {level=1}
Mặt phẳng $x_1 + x_2 + x_3 = 1$ cắt hình lập phương $[0, 1]^3$ thành $T = \operatorname{conv}\{0, e_1, e_2, e_3\}$ và một phần còn lại $R$. Liệt kê các cạnh của $R$ cùng với độ dài và góc của chúng, và tìm $D_f(R)$. Kiểm tra rằng $D_f(T) + D_f(R) = 0$, với $D_f(T)$ lấy từ @ex:vltn-hilbert-pair.
:::

::: exercise exr:vltn-diameter {level=1}
Đường kính có phải là một hàm định giá trên $\mathcal{K}^2$ không? Hãy thử @eq:vltn-valuation với hai hình vuông đơn vị có chung một cạnh. Sau đó chứng minh rằng bề rộng $h_K(u) + h_K(-u)$ theo một hướng cố định $u$ là một hàm định giá. Gợi ý: nếu $K \cup L$ lồi, thì $h_{K \cap L} = \min(h_K, h_L)$; hãy dùng một đoạn thẳng từ $K$ đến $L$ như trong chứng minh của @prop:vltn-intrinsic.
:::

::: exercise exr:vltn-buffon-test {level=2 compute=true}
Dùng hàm `Needle` của chương trình để ném $10^6$ cái kim có độ dài $\ell = d/2$ với một hạt giống cố định. So sánh tỉ lệ các lần trúng với $1/\pi$ theo đơn vị sai số chuẩn $\sqrt{p(1 - p)/N}$, và tìm giá trị ước lượng của $\pi$ mà tỉ lệ này cho. Cần bao nhiêu lần ném để ba lần sai số chuẩn của ước lượng này nhỏ hơn $10^{-4}$?
:::

::: exercise exr:vltn-inclusion-exclusion {level=2}
(a) Cho $\mu$ là một hàm định giá trên $\mathcal{U}^n$. Chứng minh @eq:vltn-inclusion-exclusion với mọi $A_1, \dots, A_m \in \mathcal{U}^n$ thay cho các $K_i$. (b) Cho $K_1, \dots, K_m$, $m \ge 3$, là các vật thể lồi trong mặt phẳng, sao cho mỗi ba tập trong số chúng có một điểm chung. Dùng @thm:cvxh-helly để chứng minh rằng $\chi(K_1 \cup \dots \cup K_m) = 1$. (c) Hãy đưa ra ba vật thể lồi trong mặt phẳng, hai vật thể bất kỳ trong số đó gặp nhau, sao cho $\chi$ của hợp của chúng khác $1$.
:::

::: exercise exr:vltn-hill {level=2}
Cho $O = \operatorname{conv}\{0, e_1, e_1 + e_2, e_1 + e_2 + e_3\}$ như trong @ex:vltn-hilbert-pair, và đặt $\varphi(x) = (x_3 + 1, x_1, x_2)$. (a) Chứng minh rằng $\varphi$ là một phép dời hình thuận. (b) Các mặt phẳng $x_1 + x_2 + x_3 = 1$ và $x_1 + x_2 + x_3 = 2$ cắt $O$ thành $\tau_0, \tau_1, \tau_2$. Tìm các đỉnh của chúng. (c) Chứng minh rằng $\tau_0$, $\varphi^{-1} \tau_1$ và $\varphi^{-2} \tau_2$ là một cách cắt của lăng trụ $\{x : x_1 \ge x_2 \ge x_3 \ge x_1 - 1, \ 0 \le x_1 + x_2 + x_3 \le 1\}$. (d) Chứng minh rằng $O$ đồng dư cắt ghép với một hình lập phương. Hãy dùng @thm:vltn-bolyai-gerwien cho một đáy của một hộp, nhân với một khoảng. Ba mảnh này là các mảnh của Schöbi, như trong [@sloanevaishampayan2009, Theorem 2].
:::

::: exercise exr:vltn-lean-interval {level=2 lean=true}
Cho $a \le c \le b \le d$ là các số thực. Trong Lean, hãy chứng minh rằng $[a, b] \cup [c, d] = [a, d]$, rằng $[a, b] \cap [c, d] = [c, b]$, và rằng $\mu([x, y]) = c_0 + c_1 (y - x)$ thỏa mãn @eq:vltn-valuation với hai khoảng này. Hãy dùng `Set.Icc_union_Icc'` và `Set.Icc_inter_Icc`.
:::

::: exercise exr:vltn-lattice {level=2}
Với $K \in \mathcal{K}^n$, gọi $N(K)$ là số điểm của $\mathbb{Z}^n$ nằm trong $K$, và đặt $N(\varnothing) = 0$. (a) Chứng minh rằng $N(K)$ hữu hạn và $N$ là một hàm định giá, bất biến qua các phép tịnh tiến theo các vectơ thuộc $\mathbb{Z}^n$. (b) Chứng minh rằng $N$ không liên tục và không bất biến qua mọi phép tịnh tiến. (c) Hàm $N$ có một mở rộng lên $\mathcal{U}^n$ tuân theo @eq:vltn-valuation không?
:::

::: exercise exr:vltn-random-line {level=2}
Một đường thẳng ngẫu nhiên có phân phối $\mu_1$, thu hẹp lên các đường thẳng gặp một hình tròn $D$ bán kính $R$ và chia cho độ đo của tập các đường thẳng này. Cho $K \subseteq D$ là một vật thể lồi. Chứng minh rằng đường thẳng gặp $K$ với xác suất $V_1(K)/(\pi R)$. Tìm xác suất này cho một đoạn thẳng có độ dài $\ell$ và cho một hình tròn bán kính $R/2$.
:::

::: exercise exr:vltn-regular-solids {level=2}
Năm khối đa diện đều có các cạnh dài $1$ có $6$, $12$, $12$, $30$ và $30$ cạnh, và các góc tại các cạnh lần lượt là $\arccos(1/3)$, $\pi/2$, $\pi - \arccos(1/3)$, $\arccos(-1/\sqrt{5})$ và $\arccos(-\sqrt{5}/3)$. Hãy xem các giá trị này là đã biết. Tìm các bất biến Dehn, và chứng minh rằng chỉ có hình lập phương là đồng dư cắt ghép với một hình lập phương. Gợi ý: như trong @lem:vltn-arccos, hãy nghiên cứu $\cos(k\alpha)$ với $\alpha$ là hai lần góc đó.
:::

::: exercise exr:vltn-chord {level=2}
Cho $K$ là một vật thể lồi trong mặt phẳng có điểm trong, có diện tích $A$ và chu vi $L$. Một đường thẳng ngẫu nhiên có phân phối $\mu_1$, thu hẹp lên các đường thẳng gặp $K$ và chia cho độ đo của tập các đường thẳng này. Dùng @thm:vltn-crofton để chứng minh rằng độ dài trung bình của dây cung bằng $\pi A / L$. Tìm giá trị này cho một hình tròn bán kính $R$. So sánh với độ dài trung bình của dây cung nối hai điểm độc lập có phân phối đều trên đường tròn.
:::

::: exercise exr:vltn-width {level=3}
Đặt $w(K) = h_K(e_2) + h_K(-e_2)$ với $K \in \mathcal{K}^2$. Chứng minh rằng $w$ là một hàm định giá liên tục, bất biến qua phép tịnh tiến, thuần nhất bậc $1$, và $w$ không phải là một tổ hợp tuyến tính của $V_0$, $V_1$ và $V_2$. Giả thiết nào của @thm:vltn-hadwiger không thỏa mãn?
:::

::: exercise exr:vltn-constants {level=3}
Tìm mọi hằng số $c_{3jk}$, $0 \le j \le k \le 3$, của @eq:vltn-kinematic. Kiểm tra trường hợp $j = 0$ với hai hình cầu $rB$ và $sB$, và trường hợp $j = 3$ bằng @thm:fub-tonelli.
:::

::: exercise exr:vltn-translations {level=3}
Cho $u$ là một vectơ đơn vị trong mặt phẳng. Với một đa giác $P$ có điểm trong, gọi $\ell_u(P)$ là độ dài của mặt $\{x \in P : \langle x, u \rangle = h_P(u)\}$, và đặt $H_u(P) = \ell_u(P) - \ell_{-u}(P)$. (a) Chứng minh rằng $H_u$ có tính cộng theo các cách cắt. Gợi ý: làm theo chứng minh của @prop:vltn-dehn-invariant, với hai nửa hình tròn ở hai phía của một đường thẳng vuông góc với $u$. (b) Chứng minh rằng một tam giác và một hình vuông có cùng diện tích không đồng dư cắt ghép nếu chỉ cho phép các phép tịnh tiến làm phép dời hình. (c) Tìm $H_u$ của một đa giác đối xứng tâm.
:::

::: exercise exr:vltn-hadwiger-low {level=3}
Chứng minh @thm:vltn-hadwiger cho $n = 1$ và $n = 2$ mà không dùng @thm:vltn-klain. Với $n = 1$, hãy dùng $f(a) = \mu([0, a]) - \mu(\{0\})$. Với $n = 2$, hãy đưa về một hàm định giá đơn như trong chứng minh của @thm:vltn-hadwiger, và tìm hàm đó trên các hình chữ nhật, trên các tam giác vuông và sau đó trên mọi tam giác.
:::

::: exercise exr:vltn-sydler {level=4 source=jessen1968}
Chứng minh bước đầu tiên trong cách trình bày định lý Sydler của Jessen: hai lăng trụ có cùng thể tích thì đồng dư cắt ghép. Một lăng trụ là một tập $P = Q + [0, v]$, trong đó $Q$ là một đa giác lồi trong một mặt phẳng $E$ và $v$ không song song với $E$. (a) Chứng minh rằng $[0, a] \times [0, b] \times [0, c] \sim [0, 1]^2 \times [0, abc]$. (b) Chứng minh rằng một lăng trụ với $v \perp E$ đồng dư cắt ghép với một hộp. (c) Đặt $Z = Q + \mathbb{R} v$, gọi $H$ là một mặt phẳng vuông góc với $v$, và gọi $R$ là phần của $Z$ nằm giữa $H$ và $H + v$. Chứng minh rằng các tập khác rỗng có điểm trong $P \cap (R + kv)$, $k \in \mathbb{Z}$, là một cách cắt của $P$, và các tập $(P - kv) \cap R$ là một cách cắt của $R$. (d) Đọc [@jessen1968, Sections 3 and 4], trang 242 và 243, và giải thích bước này đưa định lý Sydler về một phát biểu về các khối đa diện modulo các lăng trụ như thế nào.
:::

## Cùng trao đổi

1. Trong mặt phẳng, diện tích quyết định sự đồng dư cắt ghép; trong không gian, thể tích và các bất biến Dehn quyết định điều đó. Bạn đoán điều gì sẽ xảy ra trong số chiều $4$, và bạn sẽ thử những vật thể nào trước?
2. Phép đếm điểm nguyên và bề rộng là các hàm định giá nằm ngoài @thm:vltn-hadwiger. Mỗi hàm bỏ đi giả thiết nào, và mỗi hàm thấy được điều gì mà các $V_j$ không thấy?
3. Bài toán cái kim Buffon có phải là một cách tốt để tính $\pi$ không? Hãy so sánh số lần ném trong @exr:vltn-buffon-test với các số hạng của một chuỗi cho $\pi$ mà bạn biết.
