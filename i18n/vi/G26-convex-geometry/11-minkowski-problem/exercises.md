---
title: "Bài tập"
source: content/G26-convex-geometry/11-minkowski-problem/exercises.md
source_hash: "4a09e4ce"
translator: agent
reviewed_by: ""
---

::: exercise exr:mnkp-three-bodies {level=2}
Hãy tìm $S_K$ cho hộp $[0, a] \times [0, b] \times [0, c]$, cho hình trụ $\{x : x_1^2 + x_2^2 \le r^2, \; 0 \le x_3 \le t\}$ và cho nửa hình cầu $B \cap \{x_3 \ge 0\}$ trong $\mathbb{R}^3$. Kiểm tra phần 2 của @prop:mnkp-area-measure trong mỗi trường hợp. Gợi ý: với nửa hình cầu, trước hết hãy chứng minh rằng ngoài điểm $-e_3$, $S_K$ không có khối lượng nào trên nửa dưới mở của mặt cầu. Sau đó dùng các bóng và @thm:mnkp-cosine.
:::

::: exercise exr:mnkp-six-vectors {level=1}
Sáu vectơ $(4, 0)$, $(1, 3)$, $(-2, 2)$, $(-3, -1)$, $(-1, -2)$, $(1, -2)$ có tổng bằng $0$. Hãy tìm các đỉnh của hình lục giác mà các cạnh nhận các vectơ này làm pháp tuyến ngoài, mỗi vectơ dài bằng cạnh của nó. Hãy tìm diện tích của hình lục giác này.
:::

::: exercise exr:mnkp-cube-diagonal {level=1}
Hãy tìm diện tích bóng của hình lập phương $[0, 1]^3$ trên mặt phẳng trực giao với $(1, 1, 1)$ bằng công thức Cauchy (@thm:mixv-cauchy). Kiểm tra lại bằng hình dạng của bóng.
:::

::: exercise exr:mnkp-blaschke-plane {level=1}
Hãy chứng minh rằng với hai vật thể $K$ và $L$ trong mặt phẳng có điểm trong, $K \# L$ là một ảnh tịnh tiến của $K + L$. Vì sao phát biểu cần có cụm từ "một ảnh tịnh tiến của"?
:::

::: exercise exr:mnkp-why-balance {level=2}
Cho $P$ là một đa diện lồi có điểm trong, với các mặt tối đa $F_i$, các pháp tuyến ngoài $u_i$ và các diện tích $a_i$. Cho $v$ là một vectơ đơn vị. Không dùng thể tích hỗn hợp, hãy chứng minh rằng
$$ \sum_{\langle u_i, v \rangle > 0} a_i \langle u_i, v \rangle = \operatorname{vol}_{n-1}(P | v^\perp) = \sum_{\langle u_i, v \rangle < 0} a_i |\langle u_i, v \rangle| , $$
rồi suy ra $\sum_i a_i u_i = 0$. Sau đó hãy giải thích vì sao không có đa giác lồi nào trong mặt phẳng có độ đo $\delta_{e_1} + \delta_{e_2} + \delta_{-e_1}$.
:::

::: exercise exr:mnkp-gradient {level=2 compute=true}
Cho $u_1, \dots, u_6$ là $e_1$, $-e_1$, $e_2$, $-e_2$, $e_3$ và $(0, -0.6, -0.8)$ trong $\mathbb{R}^3$, và cho các diện tích là $2, 2, 4, 1, 4, 5$. Kiểm tra @eq:mnkp-balance. Chạy `Solve` của `examples/G26/minkowski` để tìm đa diện lồi, rồi tìm nó một cách chính xác: đó là một lăng trụ. So sánh các thể tích.
:::

::: exercise exr:mnkp-plane-sum {level=2}
(a) Hãy chứng minh $S_{K + L} = S_K + S_L$ cho các vật thể lồi trong mặt phẳng. Trước hết chứng minh cho các đa giác, từ các cạnh của chúng, rồi lấy giới hạn. (b) Cho $C = [0, 1]^3$, và gọi $\lambda_i$ là độ đo độ dài trên đường tròn lớn $S^2 \cap e_i^\perp$. Hãy chứng minh rằng $S_{C + tB} = S_C + t(\lambda_1 + \lambda_2 + \lambda_3) + t^2 \sigma$ với $t \ge 0$, nên $S_{C + tB} \ne S_C + S_{tB}$ với $t > 0$.
:::

::: exercise exr:mnkp-two-tetrahedra {level=2}
Cho $T$ có các đỉnh $(p, q, r)$, $(p, -q, -r)$, $(-p, q, -r)$, $(-p, -q, r)$. Hãy chứng minh rằng $p = q = r = 1$ và $p = q = \sqrt{3/2}$, $r = 1/2$ cho hai khối tứ diện mà cả bốn mặt tối đa đều có diện tích $2\sqrt{3}$, nhưng thể tích của chúng khác nhau. Vì sao điều này không mâu thuẫn với @thm:mnkp-polytopes?
:::

::: exercise exr:mnkp-lean-triangle {level=2 lean=true}
Đặt $\rho(p) = (p_2, -p_1)$, phép quay một phần tư vòng theo chiều âm. Với một tam giác có các đỉnh $a, b, c$ theo chiều dương, $\rho(b - a)$ là pháp tuyến ngoài của cạnh $[a, b]$, dài bằng cạnh đó. Trong Lean, hãy chứng minh $\rho(b - a) + \rho(c - b) + \rho(a - c) = 0$ và $\langle p, \rho(p) \rangle = 0$. Đây là @eq:mnkp-balance cho một tam giác.
:::

::: exercise exr:mnkp-ellipsoids {level=2}
(a) Hãy chứng minh rằng $h_{\Pi K}(x) = n V(K[n-1], [-x/2, x/2])$ với mọi $x \in \mathbb{R}^n$. (b) Cho $A$ là một ánh xạ tuyến tính khả nghịch. Hãy chứng minh $\Pi(AK) = |\det A| \, A^{-\mathsf T} \Pi K$ và $\operatorname{vol}(\Pi(AK)) = |\det A|^{n-1} \operatorname{vol}(\Pi K)$. (c) Hãy tìm $\Pi E$ và diện tích các bóng của ellipsoid $E = AB$.
:::

::: exercise exr:mnkp-plane-projection {level=2}
Cho $J$ là phép quay một phần tư vòng của mặt phẳng. Hãy chứng minh rằng $\Pi K = J(K - K)$ với mọi vật thể lồi $K$ trong mặt phẳng. Hãy tìm $\Pi T$ và diện tích của nó cho tam giác $T = \operatorname{conv}\{0, e_1, e_2\}$.
:::

::: exercise exr:mnkp-simplex-projection {level=2}
Hãy chứng minh rằng mọi đơn hình $T$ trong $\mathbb{R}^n$ có điểm trong thỏa mãn
$$ \frac{\operatorname{vol}(\Pi T)}{\operatorname{vol}(T)^{n-1}} = \frac{(n + 1) \, n^{n-1}}{(n - 1)!} , $$
tức là $6$ trong mặt phẳng và $18$ trong $\mathbb{R}^3$.
:::

::: exercise exr:mnkp-uniform-cosine {level=2}
(a) Cho $\lambda$ là độ đo độ dài trên đường tròn lớn $S^2 \cap e_3^\perp$. Hãy tìm $C\lambda$, và chứng minh rằng một hình tròn dẹt là một zonoid. (b) Hãy chứng minh $\int_{S^{n-1}} |\langle u, v \rangle| \, d\sigma(v) = 2\kappa_{n-1}$ với các vectơ đơn vị $u$ bằng tích phân Gauss, không dùng công thức Cauchy.
:::

::: exercise exr:mnkp-zonotopes {level=3}
Cho $P$ là một đa diện lồi và cũng là một zonoid. Hãy chứng minh rằng $P$ là một zonotope. Gợi ý: ở nơi $h_P$ tuyến tính, $C\rho$ cũng tuyến tính, và điều này buộc $\rho$ không có khối lượng trên nhiều mặt cầu con lớn.
:::

::: exercise exr:mnkp-cauchy-projection {level=3}
Hãy chứng minh rằng $V(K[n-1], \Pi L) = V(L[n-1], \Pi K)$ với mọi vật thể lồi $K$ và $L$. Suy ra công thức bóng trung bình @eq:mixv-mean-shadow với $L = B$.
:::

::: exercise exr:mnkp-continuity {level=3}
Cho $K$ và $K_1, K_2, \dots$ là các vật thể lồi có điểm trong, với $S_{K_i} \to S_K$ yếu. Hãy chứng minh rằng có các điểm $x_i$ sao cho $K_i + x_i \to K$ theo mêtric Hausdorff.
:::

::: exercise exr:mnkp-simplex-sum {level=3}
Cho $u_1, \dots, u_m$ là các vectơ đơn vị trong $\mathbb{R}^n$ ở vị trí tổng quát: bất kỳ $n$ vectơ nào trong số đó cũng độc lập tuyến tính. Hãy chứng minh rằng mỗi đa diện lồi có các pháp tuyến của mặt tối đa là các vectơ này là một tổng Blaschke của các đơn hình có các pháp tuyến nằm trong số các $u_i$.
:::

::: exercise exr:mnkp-lp {level=4 source=huglutwakyangzhang2005}
Cho $p > n$, và với một vật thể lồi $K$ thỏa mãn $0 \in \operatorname{int} K$, cho $S_p(K, \cdot)$ là độ đo có mật độ $h_K^{1-p}$ đối với $S_K$, như trong @sec:mnkp-smooth. Hãy chứng minh: nếu $S_p(K, \cdot) = S_p(L, \cdot)$, thì $K = L$. Hãy theo phương pháp của Lemma 2.1 trong [@huglutwakyangzhang2005], bổ đề này xét một dạng chuẩn hóa của bài toán: so sánh $\frac1n \int h_L^p \, dS_p(K, \cdot)$ với $V(K[n-1], L)$ bằng bất đẳng thức Hölder. Chứng minh dùng $p \ne n$ ở chỗ nào?
:::

## Cùng trao đổi

1. Bài toán Minkowski xác định một vật thể bằng diện tích các mặt tối đa của nó. Bạn muốn thử cho trước những dữ liệu nào khác của một vật thể, và những dữ liệu nào trong số đó có thể xác định vật thể?
2. Chứng minh của @thm:mnkp-general lấy giới hạn của các đa diện lồi. Một chứng minh như vậy không cho bạn biết điều gì về lời giải?
3. Các độ đo chẵn xuất hiện trong vật thể hình chiếu và trong bài toán lôgarit. Vì sao trong cả hai, trường hợp chẵn dễ hơn?
