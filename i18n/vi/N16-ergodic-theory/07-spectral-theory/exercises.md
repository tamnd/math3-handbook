---
title: "Bài tập"
source: content/N16-ergodic-theory/07-spectral-theory/exercises.md
source_hash: "2ec6239f"
translator: agent
reviewed_by: ""
---

::: exercise exr:kpm-three-points {level=1}
Cho $T(x) = x + 1$ trên $\mathbb{Z}/3$ với các trọng số bằng nhau và $f = 1_{\{0\}}$. Tìm $\sigma_f$.
:::

::: exercise exr:kpm-mass {level=1}
Chứng minh rằng $\sigma_f$ có khối lượng toàn phần $\lVert f \rVert^2$, và $\sigma_f = 0$ chỉ khi $f = 0$.
:::

::: exercise exr:kpm-half {level=1}
Tìm các hệ số Fourier của $\delta_{1/2}$ và của $\frac12(\delta_0 + \delta_{1/2})$.
:::

::: exercise exr:kpm-geometric {level=1}
Độ đo nào trên $\mathbb{T}$ có các hệ số $2^{-\lvert n \rvert}$? Tìm giá trị nhỏ nhất và giá trị lớn nhất của mật độ của nó.
:::

::: exercise exr:kpm-two-functions {level=2}
Cho $U$ là một toán tử unita. Chứng minh rằng $\sigma_{f+g} + \sigma_{f-g} = 2\sigma_f + 2\sigma_g$ với mọi $f, g$. Chứng minh rằng $\sigma_{f+g} = \sigma_f + \sigma_g$ nếu $Z(f) \perp Z(g)$, và tìm $f \perp g$ sao cho đẳng thức này sai.
:::

::: exercise exr:kpm-shifted {level=2}
Chứng minh rằng $\sigma_{Uf} = \sigma_f$ với mỗi phép đẳng cự $U$. Tìm mật độ của $\sigma_{f + Uf}$ đối với $\sigma_f$.
:::

::: exercise exr:kpm-two-atoms {level=2}
Cho $\sigma = p\delta_a + q\delta_b$ với $a \ne b$. Chứng minh phần 2 của @thm:kpm-wiener cho $\sigma$ bằng một tổng hình học, và nêu một cận cho sai số tại $N$.
:::

::: exercise exr:kpm-two-rotations {level=2}
Cho $\alpha, \beta$ là các số vô tỉ. Chứng minh rằng các phép quay của $\mathbb{T}$ theo $\alpha$ và $\beta$ đẳng cấu sai khác các tập không khi và chỉ khi $\beta = \alpha$ hoặc $\beta = -\alpha$ theo modulo $1$.
:::

::: exercise exr:kpm-morse-limit {level=2}
Chứng minh rằng các tương quan $\gamma(n)$ của dãy Thue-Morse không dần tới $0$. Tìm vô hạn số $n$ với $\gamma(n) = 0$.
:::

::: exercise exr:kpm-riemann-lebesgue {level=3}
1. Cho $\sigma$ có một mật độ trong $L^1(\mathbb{T})$. Chứng minh rằng $\hat\sigma(n) \to 0$.
2. Cho $T$ khả nghịch trên một không gian chuẩn, và cho $f$ có kiểu tối đại đối với $U$ trên $L^2_0(\mu)$. Chứng minh rằng $T$ là trộn nếu $\sigma_f$ có một mật độ.
:::

::: exercise exr:kpm-multiplicative {level=3}
Cho $W : L^2(\nu) \to L^2(\mu)$ là một đẳng cấu phổ của hai hệ trên các không gian chuẩn. Giả sử $W$ và $W^{-1}$ đưa các hàm bị chặn tới các hàm bị chặn, và $W(gh) = Wg \cdot Wh$ với $g, h$ bị chặn. Chứng minh rằng hai hệ đẳng cấu sai khác các tập không.
:::

::: exercise exr:kpm-odometer {level=3}
Chứng minh rằng máy đếm cộng một có nhớ trong cơ số $2$ (@def:uqe-odometer) có phổ rời rạc, và các trị riêng của nó là các căn của đơn vị có cấp $2^k$ với $k \ge 0$.
:::

::: exercise exr:kpm-factor {level=3}
Chứng minh rằng mỗi nhân tử của một hệ ergodic có phổ rời rạc cũng có phổ rời rạc. Dùng các phép chiếu $P_a$.
:::

::: exercise exr:kpm-splitting {level=3}
Chứng minh @prop:kpm-splitting.
:::

::: exercise exr:kpm-wiener-wintner {level=4 source=wienerwintner1938}
Đặt $n_j = 3^j$ và cho $a_1, a_2, \dots$ là các số trong $[-1, 1]$. Gọi $\sigma_J$ là độ đo với mật độ $\prod_{j \le J} (1 + a_j \cos 2\pi n_j x)$.

1. Chứng minh rằng $\sigma_J$ hội tụ yếu tới một độ đo xác suất $\sigma$, và tìm các hệ số của nó.
2. Cho $a_j \to 0$. Chứng minh rằng $\hat\sigma(n) \to 0$, và do đó $\sigma$ không có nguyên tử.
3. Cho $\sum a_j^2 = \infty$. Chứng minh rằng $\sigma \perp m$.
4. Tìm một toán tử unita $U$ với $\langle U^n\varphi, \psi \rangle \to 0$ với mọi vectơ $\varphi$ và $\psi$, sao cho $\sigma_\varphi \perp m$ với mỗi $\varphi$.
:::

::: exercise exr:kpm-every-group {level=4 source=halmosvonneumann1942}
Cho $\Lambda$ là một nhóm con đếm được của $\mathbb{S}^1$. Chứng minh rằng $\Lambda$ là nhóm các trị riêng của một hệ ergodic có phổ rời rạc.
:::

::: exercise exr:kpm-rudin-shapiro {level=2 compute=true source=rudin1959}
Đặt $r_k = 1$ nếu từ $11$ xuất hiện một số chẵn lần trong $k$ viết trong cơ số $2$, và $r_k = -1$ nếu không. Tính chu kỳ đồ với $N = 2^{14}$ tại $2N$ điểm, và so sánh nó với chu kỳ đồ của dãy Thue-Morse. Chứng minh rằng $I_N \le 2$ với mỗi $N$ là lũy thừa của hai.
:::

::: exercise exr:kpm-lean {level=2 lean=true}
Cho $U$ là một phép đẳng cự tuyến tính từ một không gian tích trong phức $H$ lên chính nó, $f \in H$ và $a(n) = \langle U^n f, f \rangle$ với $n \in \mathbb{Z}$. Chứng minh trong Lean rằng $\sum_{i,j} c_i \overline{c_j} \, a(i - j)$ là bình phương của một chuẩn với mỗi tập hữu hạn các số nguyên và mọi $c_i \in \mathbb{C}$.
:::

## Cùng trao đổi

Một người bạn nói: “Phổ của một hệ là danh sách các trị riêng của nó.” Những hệ nào của chương này phù hợp với điều đó? Với các hệ khác, danh sách này bỏ mất điều gì?
