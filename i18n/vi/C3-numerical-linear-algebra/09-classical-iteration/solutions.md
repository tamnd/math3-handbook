---
title: Lời giải
source: content/C3-numerical-linear-algebra/09-classical-iteration/solutions.md
source_hash: "f977edae"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cit-opening
1. Ở đây $h = 1/4$, nên trị riêng lớn nhất là $\cos(\pi/4) = 0.7071$ và trị riêng nhỏ nhất là $-0.7071$.
2. $\rho_J = \cos(\pi/64)$, và $6 \ln 10 / (-\ln \cos(\pi/64)) \approx 11{,}463$ bước, khoảng 4 lần con số 2,863 của $m = 31$.
3. $\rho(G_{GS}) = \rho(G_J)^{2}$, nên $-\ln \rho$ lớn gấp đôi.
:::

::: answer chk:cit-m-matrices
1. Có. Nó là một ma trận Z, $s = 3$, $B = \begin{pmatrix} 0 & 1 \\ 2 & 0 \end{pmatrix}$ và $\rho(B) = \sqrt{2} < 3$.
2. $a_{ii} = s - b_{ii}$, và $b_{ii} \le \rho(B) < s$ theo @lem:cit-nonnegative, vì $B \ge b_{ii} E_{ii}$, trong đó $E_{ii}$ là ma trận có 1 tại $(i, i)$ và 0 ở mọi chỗ khác.
3. Không. Ma trận đơn vị là một ma trận M, và nghịch đảo của nó có các số không. Nghịch đảo dương khi $B$ bất khả quy.
:::

::: answer chk:cit-regular
1. $A^{-1} N = \frac{1}{3} \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$, nên $\tau = 1$ và $\tau/(1 + \tau) = 1/2 = \rho(G_J)$.
2. $G = 0$, $\tau = 0$ và $\rho(G) = 0$: một bước cho nghiệm.
3. Một phần tử dương ngoài đường chéo của $A$ là một phần tử âm của $L$ hoặc $U$, nên điều kiện $L, U \ge 0$ không thỏa.
:::

::: answer chk:cit-young
1. $\sqrt{1 - 0.36} = 0.8$, nên $\omega_{\mathrm{opt}} = 2/1.8 = 1.111$ và $\rho = 0.111$.
2. Tính chất A chỉ phụ thuộc vào đồ thị, nên nó có tính chất A. Một thứ tự ngẫu nhiên nói chung không phải là thứ tự nhất quán, và khi đó @thm:cit-young có thể không đúng.
3. $1.9 > \omega_{\mathrm{opt}} = 1.446$, nên $\rho(G_{1.9}) = 0.9$.
:::

::: answer chk:cit-chebyshev
1. $\alpha = 2/12 = 1/6$, $\kappa = 5$ và tốc độ là $4/6 = 2/3$.
2. $\sigma = 3/2$ và tốc độ là $1/(\sigma + \sqrt{\sigma^{2} - 1}) = (\sqrt{5} - 1)/(\sqrt{5} + 1) = 0.382$.
3. Các đa thức Chebyshev thỏa một hệ thức truy hồi ba số hạng, và $p_k$ không phải là lũy thừa của một đa thức.
:::

::: answer chk:cit-ssor
1. Với $\omega = 1$.
2. $M = (D - \omega L) D^{-1} (D - \omega U) / (\omega(2 - \omega))$ đối xứng khi $U = L^{\mathsf T}$.
3. Phần trơn, dọc theo các vectơ riêng với $k$ và $l$ nhỏ.
:::

## Bài tập

::: solution exr:cit-omega-08
1. $\rho(G_{GS}) = 0.64$. $\sqrt{1 - 0.64} = 0.6$, nên $\omega_{\mathrm{opt}} = 2/1.6 = 1.25$ và $\rho = 0.25$.
2. $6 \ln 10 / (-\ln \rho)$ cho 62, 31 và 10 bước. Khối Jordan tại $\omega_{\mathrm{opt}}$ thêm vài bước cho SOR.
:::

::: solution exr:cit-m-2x2
1. $A = 2I - B$ với $B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và $\rho(B) = 1 < 2$. $A^{-1} = \frac{1}{3} \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} \ge 0$. Với $x = (1, 1)^{\mathsf T}$, $Ax = (1, 1)^{\mathsf T} > 0$.
2. Ở đây $\rho(B) = a$, nên nó là một ma trận M đúng khi $0 \le a < 2$. Với $a = 2$ nó suy biến.
:::

::: solution exr:cit-richardson-19
1. $\alpha = 2/10 = 0.2$ và $\rho = 8/10 = 0.8$, nên cần $6 \ln 10 / (-\ln 0.8) \approx 62$ bước.
2. $1 - 0.25 \cdot 9 = -1.25$, nên $\rho = 1.25$. Thành phần dọc theo vectơ riêng ứng với 9 tăng theo hệ số 1.25 mỗi bước, và phép lặp phân kỳ.
:::

::: solution exr:cit-line-numbers
Với $c = \cos(\pi/16)$:

| Phương pháp | $\rho$ | giá trị | số bước |
| --- | --- | --- | --- |
| Jacobi | $c$ | 0.98079 | 713 |
| Gauss-Seidel | $c^{2}$ | 0.96194 | 357 |
| Jacobi theo dòng | $c/(2 - c)$ | 0.96230 | 360 |
| Gauss-Seidel theo dòng | $(c/(2 - c))^{2}$ | 0.92601 | 180 |
:::

::: solution exr:cit-gs-square-2x2
1. $G_J = \begin{pmatrix} 0 & -a \\ -b & 0 \end{pmatrix}$ có các trị riêng $\pm \sqrt{ab}$, nên $\rho(G_J) = \sqrt{\lvert ab \rvert}$. $(D - L)^{-1} = \begin{pmatrix} 1 & 0 \\ -b & 1 \end{pmatrix}$ và $G_{GS} = \begin{pmatrix} 0 & -a \\ 0 & ab \end{pmatrix}$, nên $\rho(G_{GS}) = \lvert ab \rvert$.
2. Cho $u$ và $l$ là các phần tử ngoài đường chéo của $D^{-1} U$ và $D^{-1} L$. Khi đó $J(\alpha) = \begin{pmatrix} 0 & \alpha^{-1} u \\ \alpha l & 0 \end{pmatrix}$ có đa thức đặc trưng $\lambda^{2} - ul$, không phụ thuộc vào $\alpha$.
:::

::: solution exr:cit-tridiagonal
$(S G_J S^{-1})_{ij} = \alpha^{i - j} (G_J)_{ij}$. Các phần tử ngoài đường chéo chỉ nằm tại $j = i - 1$, được nhân với $\alpha$, và tại $j = i + 1$, được nhân với $\alpha^{-1}$. Đó là $J(\alpha)$. Trong trường hợp khối, lấy $S = \operatorname{diag}(I, \alpha I, \alpha^{2} I, \dots)$.
:::

::: solution exr:cit-property-a
1. Đặt $(i, j, k)$ vào $S_1$ khi $i + j + k$ chẵn. Một điểm kề thay đổi một tọa độ đi 1, nên nó đổi tính chẵn lẻ.
2. Các điểm $(i, j)$, $(i + 1, j)$ và $(i + 1, j + 1)$ kề nhau từng đôi một. Hai trong số chúng nằm trong cùng một tập, điều này không được phép.
:::

::: solution exr:cit-dominant-m
Với $x = e$, $(Ae)_i = a_{ii} - \sum_{j \ne i} \lvert a_{ij} \rvert > 0$, nên điều kiện 3 của @thm:cit-m-matrix thỏa, và $A^{-1} \ge 0$. Jacobi và Gauss-Seidel là các phép tách chính quy, nên chúng hội tụ theo @thm:cit-regular-splitting.
:::

::: solution exr:cit-chebyshev-omegas
1. $4\sigma^{2} = 25/4$. $\omega_2 = 1/(1 - 8/25) = 25/17$, $\omega_3 = 1/(1 - 4/17) = 17/13$ và $\omega_4 = 1/(1 - 68/325) = 325/257 \approx 1.265$. Giới hạn là $1.25$.
2. Đặt $f(\omega) = 1/(1 - \omega/(4\sigma^{2}))$, hàm này tăng trên $[0, 4\sigma^{2})$. Các điểm bất động của nó là các nghiệm của $\omega^{2} - 4\sigma^{2} \omega + 4\sigma^{2} = 0$, tức là $\omega_\pm = 2/(1 \mp \sqrt{1 - \sigma^{-2}})$, với $\omega_- < 2 < \omega_+$. Giữa chúng $f(\omega) < \omega$. Bây giờ $\omega_2 = f(2)$ nằm trong $(\omega_-, 2)$. Bằng quy nạp, $\omega_- < \omega_{k+1} = f(\omega_k) < \omega_k$, và giới hạn là một điểm bất động, nên nó là $\omega_-$.
:::

::: solution exr:cit-ssor-2x2
1. $M = (D - L) D^{-1} (D - L^{\mathsf T}) = \begin{pmatrix} 2 & -1 \\ -1 & 5/2 \end{pmatrix}$ và $N = L D^{-1} L^{\mathsf T} = \begin{pmatrix} 0 & 0 \\ 0 & 1/2 \end{pmatrix}$.
2. $M^{-1} N = \begin{pmatrix} 0 & 1/8 \\ 0 & 1/4 \end{pmatrix}$ có các trị riêng 0 và $1/4$, nên $M^{-1} A$ có 1 và $3/4$. Bán kính $1/4$ bằng $\rho(G_{GS}) = \rho(G_J)^{2}$.
:::

::: solution exr:cit-block-young
1. Chứng minh của @thm:cit-young đúng với các khối. $L_B = D^{-1} L$ là tam giác dưới khối ngặt, nên $\det(I - \omega L_B) = 1$, và $J(\alpha)$ đồng dạng với $G_J$ theo @exr:cit-tridiagonal.
2. $\rho_J = c/(2 - c) = 0.96230$ với $c = \cos(\pi/16)$, nên $\omega_{\mathrm{opt}} = 1.5723$ và $\rho = 0.5723$. SOR điểm có $\omega_{\mathrm{opt}} = 1.6735$ và $\rho = 0.6735$. Tỉ số của các giá trị $-\ln \rho$ là 1.41, khoảng $\sqrt{2}$.
:::

::: solution exr:cit-stein-rosenberg-pf
Đặt $L_B = D^{-1} L$ và $U_B = D^{-1} U$, cả hai đều $\ge 0$. Như trong chứng minh của @thm:cit-young, một số $s > 0$ là một trị riêng của $G_{GS}$ khi nó là một trị riêng của $s L_B + U_B$. Đặt $\psi(s) = \rho(L_B + s^{-1} U_B)$ với $s > 0$. Nó liên tục và giảm theo @lem:cit-nonnegative, $\psi(1) = \rho_J \ge 1$, và $\psi(s) \to \rho(L_B) = 0$. Vậy có $s^{*} \ge 1$ với $\psi(s^{*}) = 1$. Khi đó $\rho(s^{*} L_B + U_B) = s^{*}$, và theo @lem:cit-nonnegative, $s^{*}$ là một trị riêng của $s^{*} L_B + U_B$, nên cũng là trị riêng của $G_{GS}$. Vì $s^{*} L_B + U_B \ge L_B + U_B$, ta được $s^{*} \ge \rho_J$. Vậy $\rho(G_{GS}) \ge s^{*} \ge \rho_J$.
:::

::: solution exr:cit-m-real-eigenvalues
Nếu $A = sI - B$ với $\rho(B) < s$, một trị riêng thực của $A$ là $s - \beta$ với $\beta$ là một trị riêng thực của $B$, và $\beta \le \rho(B) < s$. Ngược lại, cho $s$ là phần tử đường chéo lớn nhất và $B = sI - A \ge 0$. Theo @lem:cit-nonnegative, $\rho(B)$ là một trị riêng của $B$, nên $s - \rho(B)$ là một trị riêng thực của $A$. Nó dương, nên $\rho(B) < s$.
:::

::: solution exr:cit-chebyshev-optimal
Đặt $E = 1/T_k(\sigma)$. Tại $k + 1$ điểm $\lambda_j$ với $y(\lambda_j) = \cos(j\pi/k)$, $p_k$ nhận các giá trị $\pm E$ với dấu đan xen. Cho $q$ có bậc không quá $k$, $q(0) = 1$ và $\lvert q \rvert \le E$ trên $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$. Khi đó $d = p_k - q$ có $d(\lambda_j) \ge 0$ ở chỗ $p_k(\lambda_j) = E$ và $d(\lambda_j) \le 0$ ở chỗ $p_k(\lambda_j) = -E$. Như trong chứng minh của @thm:bap-chebyshev-minimal, $d$ có $k$ nghiệm trong $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$, kể cả bội. Cùng với $d(0) = 0$, điều này cho $k + 1$ nghiệm, nên $d = 0$.
:::

::: solution exr:cit-compute-omega
Phép tìm kiếm cho số bước ít nhất, 92, tại $\omega = 1.83$. Công thức cho $\omega_{\mathrm{opt}} = 1.8215$ và 94 bước. Công thức làm cực tiểu tốc độ tiệm cận. Tại $\omega_{\mathrm{opt}}$, ma trận $G_\omega$ có một khối Jordan và sai số giảm như $k \rho^{k}$. Một $\omega$ lớn hơn một chút có bán kính lớn hơn một chút nhưng không có khối Jordan, và với sáu chữ số thì điều đó thắng. Đường cong của @fig:cit-omega chỉ tăng với độ dốc 1 ở bên phải $\omega_{\mathrm{opt}}$, nên phần mất mát nhỏ.
:::

::: solution exr:cit-lean-omega
Chặn $\sqrt{1 - \rho^{2}}$ giữa 0 và 1, rồi khử mẫu số:

```lean
example (ρ : ℝ) (h0 : 0 ≤ ρ) (h1 : ρ < 1) :
    1 ≤ 2 / (1 + Real.sqrt (1 - ρ ^ 2)) ∧ 2 / (1 + Real.sqrt (1 - ρ ^ 2)) < 2 := by
  have hpos : 0 < 1 - ρ ^ 2 := by nlinarith
  have hs : 0 < Real.sqrt (1 - ρ ^ 2) := Real.sqrt_pos.mpr hpos
  have hle : Real.sqrt (1 - ρ ^ 2) ≤ 1 := by
    calc Real.sqrt (1 - ρ ^ 2) ≤ Real.sqrt 1 := Real.sqrt_le_sqrt (by nlinarith)
      _ = 1 := Real.sqrt_one
  constructor
  · rw [le_div_iff₀ (by linarith)]
    linarith
  · rw [div_lt_iff₀ (by linarith)]
    linarith
```

Cận dưới dùng $\sqrt{1 - \rho^{2}} \le 1$, và cận trên ngặt dùng $\sqrt{1 - \rho^{2}} > 0$, điều này cần $\rho < 1$.
:::

::: hint exr:cit-chebyshev-omegas
Vẽ đồ thị của $f$ và đường thẳng $y = \omega$.
:::

::: hint exr:cit-block-young
Chứng minh chỉ dùng hai sự kiện về $L_B$ và $J(\alpha)$.
:::

::: hint exr:cit-stein-rosenberg-pf
Khảo sát $s \mapsto \rho(L_B + s^{-1} U_B)$.
:::

::: hint exr:cit-m-real-eigenvalues
Với chiều ngược lại, dùng trị riêng $\rho(B)$ của $B$.
:::

::: hint exr:cit-chebyshev-optimal
Đếm các nghiệm của $p_k - q$, và đừng quên điểm 0.
:::

::: hint exr:cit-ordering-vector
Dùng ma trận đường chéo của các số $\alpha^{\gamma_i}$.
:::

::: hint exr:cit-strict-comparison
So sánh $A^{-1} N_1 \le A^{-1} N_2$ và dùng định lý Perron-Frobenius cho một ma trận dương.
:::
