---
title: Lời giải
source: content/C23-mathematical-biology/03-structured-populations/solutions.md
source_hash: "17909db6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:popm-opening
1. $n(1) = (0, 50, 0)$, $n(2) = (0, 0, 50/3)$ và $n(3) = (100, 0, 0)$.
2. Với $\tilde L$, $V(t + 1) = (n_2 + 6 n_3) + 2 \cdot n_1 / 2 + 6 \cdot n_2 / 3 = V(t) + n_2(t)$. Các con cái của lớp thứ hai làm nó tăng.
3. Tích của ba nghiệm của $z^3 - z/2 - 1$ bằng $1$. Cặp phức $\mu, \bar \mu$ có tích $\lvert \mu \rvert^2$, nên $\lambda \lvert \mu \rvert^2 = 1$.
:::

::: answer chk:popm-leslie
1. Có. Các tuổi có sinh đẻ là 3 và 4, với ước chung lớn nhất bằng 1, và $f_4 > 0$. Theo @prop:popm-primitive, ma trận nguyên thủy, nên chu kỳ của nó bằng 1.
2. $\det \begin{pmatrix} z - f_1 & -f_2 \\ -s_1 & z \end{pmatrix} = z^2 - f_1 z - s_1 f_2$. Đây là phần 2 với $\ell_1 = 1$ và $\ell_2 = s_1$.
3. $\ell = (1, 1/2, 1/4)$, nên $1/\lambda + 1/(2 \lambda^2) = 1$, $\lambda^2 - \lambda - 1/2 = 0$ và $\lambda = (1 + \sqrt 3)/2 = 1.3660$.
:::

::: answer chk:popm-growth
1. $\lambda^2 = \lambda + 1$, nên $\lambda = (1 + \sqrt 5)/2 = 1.6180$. Khi đó $w = (1, 1/(2 \lambda)) = (1, 0.3090)$, $v = (1, 2/\lambda) = (1, 1.2361)$ và $\bar T = 1/\lambda + 2/\lambda^2 = 1.3820 = v^{\mathsf T} w$.
2. Trong đoạn thứ hai: một vectơ riêng của $B$ ứng với trị riêng $1$ phải là một bội của $w$. Không có điều này, $1$ có thể là một trị riêng của $Q$, và $Q^t$ không nhất thiết dần tới $0$.
3. Theo @cor:popm-leslie-vectors, $\lambda^{-t} N(t) \to (v^{\mathsf T} n_0 / \bar T) \sum_i w_i$. Ở đây $\lambda = 1.16537$, $v = (1, 2.3307, 5.1486)$, $w = (1, 0.4290, 0.1227)$ và $\bar T = 2.6318$. Vậy giới hạn là $50 \cdot 8.4793 \cdot 1.5518 / 2.6318 = 250.0$.
:::

::: answer chk:popm-r0
1. $1.5/1.5^2 + 1.125/1.5^3 = 2/3 + 1/3 = 1$, nên $\lambda = 1.5$. Vì $S \ne 0$, thứ tự ngặt $1 < 1.5 < 2.625$ đúng.
2. $F - V = \begin{pmatrix} -(g + d_1) & b \\ g & -d_2 \end{pmatrix}$ có biệt thức $(g + d_1 - d_2)^2 + 4 b g \ge 0$, nên các trị riêng của nó là số thực. Tổng của chúng âm. Vậy trị riêng lớn hơn dương khi và chỉ khi tích $(g + d_1) d_2 - b g$ của chúng âm.
3. Các bước 1 đến 3 cho $C$ cần các giả thiết của định lý, và các giả thiết này gồm cả tính bất khả quy. Phần 3 của @lem:popm-spectral-tools cũng chỉ cho một bất đẳng thức ngặt khi ma trận lớn hơn bất khả quy, ở đây là $R_0 C$ hoặc $A$.
:::

::: answer chk:popm-sensitivity
1. Đặt $x = s_1 f_2 / \lambda^2$. Khi đó $f_1 / \lambda = 1 - x$ theo @eq:popm-euler-lotka, $w = (1, s_1/\lambda)$, $v = (1, f_2/\lambda)$ và $v^{\mathsf T} w = 1 + x$. Với $e_{ij} = a_{ij} v_i w_j / (\lambda v^{\mathsf T} w)$, ta được $e_{11} = (1 - x)/(1 + x)$, $e_{12} = e_{21} = x/(1 + x)$ và $e_{22} = 0$. Tổng bằng $1$.
2. Với $v^{\mathsf T} w = 1$, $\sum_i e_{ij} = w_j (v^{\mathsf T} A)_j / \lambda = v_j w_j$ và $\sum_i e_{ji} = v_j (A w)_j / \lambda = v_j w_j$. Vậy tại mỗi giai đoạn, các độ co giãn của các mũi tên đi vào và của các mũi tên đi ra có cùng tổng. Ngoài vòng lặp, các giai đoạn 2 đến 4 có một mũi tên đi vào và một mũi tên đi ra, nên $e_{21} = e_{32} = e_{43} = e_{54}$. Tại giai đoạn 5, dòng tách ra: $e_{54} = e_{15} + e_{65}$. Tại giai đoạn 6, $e_{65} = e_{16} + e_{76}$.
3. Theo @eq:popm-euler-lotka, $\bar T e_1 = \sum_{i > 1} \ell_i f_i \lambda^{-i} = 1 - \ell_1 f_1 \lambda^{-1} = 1 - f_1 / \lambda$.
:::

::: answer chk:popm-renewal
1. $\int_0^\infty c \, a e^{-(1 + s) a} \, da$ chỉ hữu hạn khi $s > -1$, nên $I = (-1, \infty)$ và $\psi(s) = c/(1 + s)^2$ trên đó. Số $-1 - \sqrt c$ không thuộc $I$. Nghiệm là $r = \sqrt c - 1$.
2. $R_0 = 3 \int_1^2 e^{-a} \, da = 3(e^{-1} - e^{-2}) = 0.698 < 1$. Theo phần 4 của @lem:popm-lotka-root, nghiệm tồn tại, và theo phần 3, nó âm. Vậy là không.
3. Cận $h \le C$ cho $z \le C \tilde K$, nên $z$ khả tích Riemann trực tiếp. Nó cũng cho $c^* \le C$ và chặn phần $a > t$ của khoảng cách. Với $\tilde\ell(a) = e^{-ra} \ell(a)$, điều kiện $W < \infty$ cho $\int_t^\infty \tilde\ell \to 0$ và cận khả tích $(M_Z + C) \tilde\ell$.
4. Chỉ trong ý 2: khi có một mật độ, tập $\{d, 2d, \ldots\}$ có xác suất $0$, nên phân phối không có dạng lưới, và phần 1 của @thm:renw-key áp dụng được.
:::

::: answer chk:popm-relative-entropy
1. Các trọng số $v_i w_i > 0$ có tổng bằng 1, và $\sum_i v_i w_i u_i(t) = m^*$. Bất đẳng thức Jensen cho $\mathcal{H}(t) \ge H(m^*)$.
2. Cả hai hàm đều lồi, nên $\mathcal{H}$ và $-\mathcal{H}$ đều không tăng. Vậy $\mathcal{H} = e^{-\lambda t} v^{\mathsf T} n(t) = m^*$ là hằng số.
3. Các trọng số là $v_i w_i = (2/3, 1/3)$ và $u(0) = (0, 3)$. Vậy $\mathcal{H}(0) = \frac13 \cdot 3 \ln 3 = \ln 3 = 1.0986$. Vì $m^* = 1$, giới hạn là $H(1) = 0$.
:::

::: answer chk:popm-random-environment
1. $N_{20} = 2^k \, 0.45^{20 - k}$ tăng theo $k$, và với $k = 13$ nó bằng $30.6 < 57.9$.
2. $\Lambda(g) = \ln(1 + g(y - 1))$ tăng, nên $g = 1$ là tốt nhất. Điều này khớp với phần 3, vì $\mathbb{E}(\sigma/Y) = 1/y < 1$.
3. Chứng minh dùng $\lVert n(t) \rVert_1 \ge c_1 \lVert P_t \rVert$ với $c_1 = \min_j n_j(0)$. Với $A_t = \operatorname{diag}(2, 1/2)$ và $n(0) = (0, 1)$, ta được $\lVert n(t) \rVert_1 = 2^{-t}$, nhưng $\lVert P_t \rVert = 2^t$.
:::

## Bài tập

::: solution exr:popm-graph-matrix
1. Các mũi tên là $1 \to 2$, $2 \to 2$, $2 \to 3$, $3 \to 3$ và $3 \to 1$.
2. Chu trình $1 \to 2 \to 3 \to 1$ đi qua mọi lớp, nên $A$ bất khả quy. Từ mỗi lớp có một đường đi dài nhiều nhất 2 bước tới lớp 2, và từ lớp 2 có một đường đi dài nhiều nhất 2 bước tới mỗi lớp. Thêm các vòng lặp tại lớp 2 để được một đường đi dài đúng 4 giữa hai lớp bất kỳ. Vậy $A^4 > 0$, và $A$ nguyên thủy.
3. Không. Khi đó không có mũi tên nào đi vào lớp 1, nên không có đường đi nào từ lớp 2 tới lớp 1.
:::

::: solution exr:popm-leslie-r0
1. $\ell = (1, 0.5, 0.2)$ và $R_0 = 0 + 1 + 0.6 = 1.6$. Vì $f_3 > 0$, $L$ bất khả quy, và $\lambda > 1$ theo @thm:popm-r0.
2. $\lambda^{-2} + 0.6 \lambda^{-3} = 1$ cho $\lambda^3 - \lambda - 0.6 = 0$, và $\lambda = 1.2212$. Vì $S \ne 0$, ta có $1 < 1.2212 < 1.6$.
3. Vì nghiệm là duy nhất, $\lambda = 1$ khi và chỉ khi $\lambda = 1$ là nghiệm của @eq:popm-euler-lotka, tức là $0.5 f_2 + 0.6 = 1$. Vậy $f_2 = 0.8$.
:::

::: solution exr:popm-primitive-test
Theo @prop:popm-primitive:

1. Các tuổi có sinh đẻ 2 và 4 có $d = 2$. Không nguyên thủy.
2. Các tuổi 3 và 5 có $d = 1$. Nguyên thủy.
3. Các tuổi 4 và 6 có $d = 2$. Không nguyên thủy.
4. $p(z) = z^4 - \ell_2 f_2 z^2 - \ell_4 f_4$ chỉ có các lũy thừa chẵn, nên $p(-\lambda) = p(\lambda) = 0$.
:::

::: solution exr:popm-single-age
1. $L e_j = s_j e_{j+1}$ khi $j < m$, và $L e_m = f_m e_1$. Vậy $m$ bước từ $e_j$ quay về $e_j$ với hệ số $s_j \cdots s_{m-1} f_m s_1 \cdots s_{j-1} = R_0$.
2. Theo phần 2 của @prop:popm-euler-lotka, $p(z) = z^m - R_0$. Các nghiệm của nó là các số $\lambda \zeta$.
3. Với $0 \le t < m$, $\lambda^{-t} n(t) = \lambda^{-t} \ell_{t+1} e_{t+1} = w_{t+1} e_{t+1}$, và theo ý 1, dãy này lặp lại với chu kỳ $m$. Các vectơ $w_1 e_1$ và $w_2 e_2$ khác nhau, nên không có giới hạn. Trung bình trên một chu kỳ là $w/m$, nên các trung bình dần tới $w/m$. Trong @cor:popm-leslie-vectors, $v_1 = 1$ và $\bar T = m \ell_m f_m \lambda^{-m} = m$, nên $(v^{\mathsf T} e_1 / \bar T) w = w/m$ cũng vậy.
:::

::: solution exr:popm-stage-elasticities
1. Hàng thứ hai cho $a_{21} w_1 = (\lambda - a_{22}) w_2$, và cột thứ hai cho $a_{12} v_1 = (\lambda - a_{22}) v_2$. Vậy $a_{12} v_1 w_2 = (\lambda - a_{22}) v_2 w_2 = a_{21} v_2 w_1$. Chia cho $\lambda v^{\mathsf T} w$.
2. Dùng câu 1 của @chk:popm-sensitivity với $\lambda = (1 + \sqrt 5)/2$ và $x = 1/\lambda^2$. Khi đó $e_{11} = 1/\sqrt 5 = 0.4472$, $e_{12} = e_{21} = 0.2764$ và $e_{22} = 0$.
:::

::: solution exr:popm-constant-rates
1. $k(a) = \beta e^{-\mu a}$, nên $\psi(s) = \beta/(s + \mu)$ trên $I = (-\mu, \infty)$, và $r = \beta - \mu$. Khi đó $e^{-ra} k(a) = \beta e^{-\beta a}$ và $\kappa = \int_0^\infty a \beta e^{-\beta a} \, da = 1/\beta$.
2. $G(t) = \int_0^\infty n_0(b) \, \beta e^{-\mu(b + t)} / e^{-\mu b} \, db = \beta N_0 e^{-\mu t}$.
3. Vì $r + \mu = \beta$, $\int_0^t \beta e^{-\mu a} \beta N_0 e^{r(t - a)} \, da = \beta N_0 (e^{rt} - e^{-\mu t})$. Cộng thêm $G(t)$ ta được $\beta N_0 e^{rt}$. Hàm $e^{-rt} G = \beta N_0 e^{-\beta t}$ liên tục, không tăng và khả tích, nên nó khả tích Riemann trực tiếp theo @lem:popm-dri-bound. Vậy @thm:popm-renewal áp dụng được: $B$ là nghiệm duy nhất, và $c^* = \beta N_0$.
:::

::: solution exr:popm-variance-loss
1. Với $x \in [a, b]$, định lý Taylor cho $\ln x = \ln m + (x - m)/m - (x - m)^2/(2 \xi^2)$ với $\xi$ nằm giữa $x$ và $m$, nên $\xi \in [a, b]$. Do đó $\varphi(x) = \ln m + (x - m)/m - \ln x$ nằm giữa $(x - m)^2/(2b^2)$ và $(x - m)^2/(2a^2)$. Hàm $\varphi$ liên tục và bị chặn, và $\mathbb{E}(\lambda - m) = 0$, nên $\mathbb{E} \varphi(\lambda) = \ln m - \mathbb{E} \ln \lambda$. Lấy trung bình của các cận.
2. $a = 0.45$, $b = 2$ và $\operatorname{Var} \lambda = 0.775^2 = 0.6006$. Các cận là $0.0751$ và $1.4830$, và $\ln 1.225 + 0.0527 = 0.2556$ nằm giữa chúng.
:::

::: solution exr:popm-entropy-discrete
1. $u_i(t + 1) = \lambda^{-t-1} \sum_j a_{ij} n_j(t) / w_i = \sum_j \pi_{ij} u_j(t)$. Các tổng hàng là $(A w)_i / (\lambda w_i) = 1$, và $\sum_i v_i w_i \pi_{ij} = w_j (v^{\mathsf T} A)_j / \lambda = v_j w_j$.
2. Mỗi $u_i(t + 1)$ là một tổ hợp lồi của các $u_j(t)$, nên nó nằm trong $J$, bằng quy nạp theo $t$. Bất đẳng thức Jensen cho $H(u_i(t + 1)) \le \sum_j \pi_{ij} H(u_j(t))$. Nhân với $v_i w_i$ và cộng theo $i$. Theo ý 1, vế phải trở thành $\sum_j v_j w_j H(u_j(t)) = \mathcal{H}(t)$.
3. Con bọ có $\lambda = 1$ và $L^3 = I$, nên $u(t + 3) = u(t)$. Theo ý 2, $\mathcal{H}(t) \ge \mathcal{H}(t + 1) \ge \mathcal{H}(t + 2) \ge \mathcal{H}(t + 3) = \mathcal{H}(t)$, nên tất cả đều bằng nhau.
:::

::: solution exr:popm-seed-bad-year
1. $\Lambda(1) = \mathbb{E} \ln Y = -\infty$, vì $Y = 0$ với xác suất $p > 0$. Ngoài ra $\mathbb{E}(\sigma/Y) = \infty > 1$, và phần 3 nói rằng $g = 1$ không phải là tốt nhất.
2. Trên $[0, 1)$, $\Lambda(g) = (1 - p) \ln(\sigma + g(y - \sigma)) + p \ln((1 - g) \sigma)$, và $\Lambda'(g) = (1 - p)(y - \sigma)/(\sigma + g(y - \sigma)) - p/(1 - g)$. Vì $y > \sigma$, cả hai số hạng đều giảm theo $g$. Bây giờ $\Lambda'(g) = 0$ khi và chỉ khi $(1 - p)(y - \sigma)(1 - g) = p(\sigma + g(y - \sigma))$, tức là $g = g^*$. Ngoài ra $g^* > 0$ khi và chỉ khi $(1 - p)(y - \sigma) > p \sigma$, tức là $(1 - p) y > \sigma$, và $g^* < 1 - p$. Vậy $\Lambda$ tăng trước $g^*$ và giảm sau đó.
3. $\Lambda'(0) = ((1 - p) y - \sigma)/\sigma \le 0$. Theo phần 1 của @prop:popm-seed-bank, $\Lambda$ lõm, nên nó không tăng trên $[0, 1)$.
4. $g^* = 2/3 - (1/3)/2 = 1/2$ và $\Lambda(1/2) = \frac23 \ln 2 + \frac13 \ln \frac12 = \frac13 \ln 2 = 0.2310$. Khi $\sigma \to 0$, $g^* \to 1 - p$, xác suất của một năm tốt.
:::

::: solution exr:popm-lean
Mỗi bước chuyển các con cái của một lớp sang lớp kế tiếp, và bước thứ ba đưa chúng về lớp thứ nhất với hệ số $\frac12 \cdot \frac13 \cdot 6 = 1$. Vậy $L^3 = I$, và $n(t + 3) = L^3 n(t) = n(t)$. Trong Lean, viết $L \cdot L \cdot L$ ra bằng `Matrix.mul_fin_three` và so sánh nó với `Matrix.one_fin_three`; `norm_num` kiểm tra chín phần tử hữu tỉ.

```lean
import Mathlib

/-- The Leslie matrix of the beetle: a female lives three years and has six
daughters in her third year. -/
def beetle : Matrix (Fin 3) (Fin 3) ℚ := !![0, 0, 6; 1/2, 0, 0; 0, 1/3, 0]

theorem beetle_cube : beetle ^ 3 = 1 := by
  rw [pow_succ, pow_succ, pow_one, Matrix.one_fin_three]
  simp only [beetle, Matrix.mul_fin_three]
  norm_num
```
:::
