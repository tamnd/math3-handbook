---
title: "Bài tập"
source: content/G26-convex-geometry/07-alexandrov-fenchel/exercises.md
source_hash: "fd6210f0"
translator: agent
reviewed_by: ""
---

::: exercise exr:alfe-square-disc {level=1}
Cho $K = [0, 1]^2$ và cho $B$ là hình tròn đơn vị. Tìm $V(K, B)$, kiểm tra @thm:alfe-main cho $K$ và $B$, và chứng minh rằng đa thức $\operatorname{area}(K + tB)$ có hai nghiệm thực.
:::

::: exercise exr:alfe-six-forms {level=1}
Dạng nào trong các dạng sau có một hướng dương: $x_1^2 - x_2^2$, $x_1^2 + x_2^2 - x_3^2$, $x_1 x_2 + x_2 x_3 + x_3 x_1$, $x_1^2$ trên $\mathbb{R}^2$, $-x_1^2 - x_2^2$, và $x_1 x_2 - x_3^2$?
:::

::: exercise exr:alfe-small-poset {level=1}
Cho $P = \{0, 1, 2, 3\}$ với $0 < 2$, $1 < 2$ và $1 < 3$, và cho $z = 1$. Liệt kê các mở rộng tuyến tính, tìm $N_1, \dots, N_4$, và kiểm tra @thm:alfe-stanley.
:::

::: exercise exr:alfe-diagonal {level=1}
Tính $D(\operatorname{diag}(1, 4), \operatorname{diag}(4, 1))$ theo hai cách: từ tổng đan dấu và từ @eq:alfe-per. Kiểm tra @thm:alfe-mixed-discriminants.
:::

::: exercise exr:alfe-pascal {level=1}
Cố định $k \ge 1$ và $N > k$. Chứng minh rằng các số $a_m = \binom{m}{k}$, $m = k, k + 1, \dots, N$, trong một cột của tam giác Pascal lập thành một dãy lõm loga. Dãy $1, 2, 6, 20, \dots$ gồm các số $\binom{2m}{m}$ có phải là dãy lõm loga không?
:::

::: exercise exr:alfe-hexagon {level=2 compute=true}
Dùng `PolygonForm`, `ScaledForm` và `SymEigen` của gói Go để tìm các trị riêng của $A$ cho lục giác đều với $h = (1, \dots, 1)$ và cho lục giác có cùng các pháp tuyến với $h = (2, 3, 2, 3, 2, 3)$. Kiểm tra rằng $1$ là trị riêng đơn và không có trị riêng nào nằm trong $(0, 1)$. Sau đó tìm các trị riêng cho lục giác thứ hai bằng tay.
:::

::: exercise exr:alfe-three-bodies {level=2}
Cho $K$, $L$ và $M$ là các vật thể lồi trong $\mathbb{R}^3$. Chứng minh rằng $V(K, L, M)^3 \ge \operatorname{vol}(K) \operatorname{vol}(L) \operatorname{vol}(M)$.
:::

::: exercise exr:alfe-product {level=2}
Chứng minh rằng tích từng số hạng của hai dãy lõm loga có cùng độ dài là một dãy lõm loga. Tổng từng số hạng có lõm loga không?
:::

::: exercise exr:alfe-lean-reversed {level=2 lean=true}
Trong Lean, hãy chứng minh rằng $(x_1^2 - x_2^2)(y_1^2 - y_2^2) \le (x_1 y_1 - x_2 y_2)^2$ với mọi số thực. Giải thích vì sao đây là bất đẳng thức của @lem:alfe-hyperbolic cho dạng $x_1 y_1 - x_2 y_2$ trên $\mathbb{R}^2$, không có điều kiện $Q(y, y) \ge 0$.
:::

::: exercise exr:alfe-newton {level=2}
Cho $a_1, \dots, a_n > 0$, và gọi $e_j$ là các đa thức đối xứng sơ cấp của các $a_i$. Dùng @prop:mixv-boxes và @cor:alfe-log-concave để chứng minh các bất đẳng thức Newton: các số $e_j / \binom{n}{j}$ lập thành một dãy lõm loga.
:::

::: exercise exr:alfe-cylinder {level=2}
Cho $Z \subseteq \mathbb{R}^3$ là một hình trụ đặc có bán kính $r$ và chiều cao $h$. Chứng minh rằng $\operatorname{vol}(Z + tB) = \pi r^2 h + (2\pi r^2 + 2\pi r h) t + (\pi h + \pi^2 r) t^2 + \frac{4\pi}{3} t^3$. Chứng minh rằng $W_1^2 \ge W_0 W_2$ có nghĩa là $4r^2 + (8 - 3\pi) rh + h^2 \ge 0$, và kiểm tra trực tiếp bất đẳng thức này.
:::

::: exercise exr:alfe-interlacing {level=2}
Cho $n \ge 2$, cho $A$ là một ma trận đối xứng cỡ $n \times n$ có các trị riêng $\lambda_1 \ge \dots \ge \lambda_n$, và đặt $Q(x, y) = x^{\mathsf T} A y$. Cho $U \subseteq \mathbb{R}^n$ là một không gian con có số chiều $n - 1$, và gọi $\mu_1 \ge \dots \ge \mu_{n-1}$ là các trị riêng của ma trận của $Q$ trong một cơ sở trực chuẩn của $U$. Chứng minh rằng $\lambda_i \ge \mu_i \ge \lambda_{i+1}$ với $1 \le i \le n - 1$. Dùng điều này để chứng minh lại rằng điều kiện 2 của @lem:alfe-hyperbolic kéo theo điều kiện 5.
:::

::: exercise exr:alfe-zeros {level=2}
Giả thiết $z$ có đúng $a$ phần tử ở dưới nó và $b$ phần tử ở trên nó. Chứng minh mà không dùng hình học rằng $N_i > 0$ khi và chỉ khi $a + 1 \le i \le n - b$.
:::

::: exercise exr:alfe-several {level=3}
Cho $1 \le m \le n$, và cho $K_1, \dots, K_m, C_{m+1}, \dots, C_n$ là các vật thể lồi trong $\mathbb{R}^n$. Viết $C = (C_{m+1}, \dots, C_n)$. Chứng minh rằng $V(K_1, \dots, K_m, C)^m \ge \prod_{i=1}^m V(K_i[m], C)$.
:::

::: exercise exr:alfe-plane-equality {level=3}
Cho $K$ và $L$ là các vật thể lồi trong mặt phẳng có điểm trong, với $V(K, L)^2 = \operatorname{vol}(K) \operatorname{vol}(L)$. Chứng minh rằng $K = aL + x$ với $a > 0$, nhưng chỉ dùng bất đẳng thức @eq:alfe-plane, không dùng trường hợp dấu bằng trong @thm:mixv-first. Trước hết chứng minh $V(K, M) = a V(L, M)$ với mọi vật thể lồi $M$, trong đó $a = V(K, L)/\operatorname{vol}(L)$. Sau đó lấy $M$ là các tam giác.
:::

::: exercise exr:alfe-waerden {level=3}
Cho $A$ là một ma trận ngẫu nhiên kép cỡ $k \times k$. Với $k = 2$ và $k = 3$, chứng minh rằng $\operatorname{per}(A) \ge k!/k^k$, với dấu bằng chỉ khi mọi phần tử bằng $1/k$.
:::

::: exercise exr:alfe-h-vector {level=3}
Cho $h$ là h-vectơ của một đa diện đơn hình có số chiều $d \le 5$. Dùng @thm:fltc-g-theorem và sự kiện rằng một dãy M với $g_0 = 1$ có $0 \le g_2 \le g_1 (g_1 + 1)/2$ để chứng minh rằng $h$ lõm loga. Kiểm tra điều đó cho $(1, 3, 3, 1)$ và $(1, 4, 10, 4, 1)$.
:::

::: exercise exr:alfe-ball-equality {level=4 source=shenfeldvanhandel2023}
Cho $n \ge 3$, và cho $K$ và $L$ là các vật thể lồi có điểm trong. Chứng minh rằng $V(K, L, B[n - 2])^2 = V(K, K, B[n - 2]) \, V(L, L, B[n - 2])$ chỉ xảy ra khi $K$ là một ảnh vị tự của $L$.
:::

## Cùng trao đổi

1. Chứng minh trong @sec:alfe-proof dùng bất đẳng thức cho các mặt tối đa, nhưng bước quy nạp không cho trực tiếp bất đẳng thức trong số chiều $n$. Nó cho điều gì, và vì sao điều đó là đủ?
2. Bất đẳng thức thứ nhất của Minkowski có các trường hợp dấu bằng là các vật thể vị tự với nhau. Vì sao vật thể thứ ba trong @ex:alfe-cut-cube có thể che đi sự khác nhau giữa $Q$ và $L$?
3. Bất đẳng thức Stanley là một phát biểu về phép đếm. Một phát biểu về phép đếm có nên có một chứng minh bằng phép đếm không?
