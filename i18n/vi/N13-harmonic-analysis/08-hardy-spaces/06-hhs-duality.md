---
title: "Không gian đối ngẫu"
source: content/N13-harmonic-analysis/08-hardy-spaces/06-hhs-duality.md
source_hash: "a8b3d865"
translator: agent
reviewed_by: ""
---

Một hàm $b \in L^\infty$ cho phiếm hàm $f \mapsto \int fb$ trên $L^1$. Trên không gian nhỏ hơn $H^1$ có nhiều hàm $b$ hơn cho các phiếm hàm bị chặn. Nếu $a$ là một nguyên tử trên $Q$, thì $\int a = 0$, và với $b \in \mathrm{BMO}$
$$ \Big| \int a b \, dx \Big| = \Big| \int_Q a (b - b_Q) \, dx \Big| \le \frac{1}{|Q|} \int_Q |b - b_Q| \, dx \le \lVert b \rVert_{\mathrm{BMO}} . $$ {#eq:hhs-atom-pairing}
Vậy có một cận chung cho mọi nguyên tử. Như trong Mục 8.3, điều này chưa cho một phiếm hàm trên $H^1$. Ngoài ra, $fb$ không nhất thiết khả tích với $f \in H^1$.

::: example ex:hhs-divergent (Một tích không khả tích)
Trên đường thẳng, cho $b(x) = \log |x|$, $r_j = e^{-2^j}$ và $a_j = \frac{1}{2 r_j} \operatorname{sgn}(x) \, 1_{\{|x| < r_j\}}$ với $j \ge 1$. Các $a_j$ là các nguyên tử, và $f = \sum_j 2^{-j} a_j$ thuộc $H^1$. Mọi $a_j$ có cùng dấu tại mỗi $x$, và trung bình của $|b|$ trên $(-r_j, r_j)$ là $1 + 2^j$. Vậy $\int |f b| \, dx = \sum_j 2^{-j} (1 + 2^j) = \infty$. Nhưng $\int a_j b = 0$ với mỗi $j$, vì $a_j$ lẻ và $b$ chẵn. Vậy giá trị của phiếm hàm tại $f$ phải là $0$.
:::

::: theorem thm:hhs-duality (Tính đối ngẫu của $H^1$ và BMO) {lean="none: new; Mathlib has no BMO and no Hardy spaces of functions on the space"}
1. Với mỗi $b \in \mathrm{BMO}(\mathbb{R}^n)$ có đúng một phiếm hàm tuyến tính bị chặn $\ell_b$ trên $H^1(\mathbb{R}^n)$ sao cho $\ell_b(f) = \int f b \, dx$ với mọi tổng hữu hạn $f$ của các bội của nguyên tử. Chuẩn của nó không quá $2 \lVert b \rVert_{\mathrm{BMO}}$. Với mỗi phân tích nguyên tử $f = \sum_j c_j a_j$
$$ \ell_b(f) = \sum_{j=1}^\infty c_j \int a_j b \, dx . $$ {#eq:hhs-pairing}
Nếu $f \in H^1$ và $fb \in L^1$, thì $\ell_b(f) = \int fb \, dx$.
2. Mỗi phiếm hàm tuyến tính bị chặn $\ell$ trên $H^1(\mathbb{R}^n)$ là $\ell_b$ với một $b \in \mathrm{BMO}$ nào đó. Hàm $b$ là duy nhất, sai khác một hằng số, và $\lVert b \rVert_{\mathrm{BMO}} \le 12 \cdot 2^n \lVert \ell \rVert$.
:::

Đây là **tính đối ngẫu của $H^1$ và BMO**. Phiếm hàm của hằng số $b = 1$ là $0$, vì $\int f = 0$ với mọi $f \in H^1$.

Vế phải của @eq:hhs-pairing có thể phụ thuộc vào phân tích không? Với $b$ bị chặn thì không, vì khi đó nó là $\int fb$. Vậy ta cắt $b$ thành một hàm bị chặn, và ta cần một cận không phụ thuộc vào độ cao của phép cắt.

::: proof
*Phần 1, $b$ bị chặn.* Cho $b \in L^\infty$ và $f \in H^1$. Với mỗi phân tích nguyên tử, chuỗi hội tụ tới $f$ trong $L^1$. Vậy $\int fb = \sum_j c_j \int a_j b$, và theo @eq:hhs-atom-pairing ta có $|\int fb| \le \lVert b \rVert_{\mathrm{BMO}} \sum_j |c_j|$. Cận dưới đúng trên các phân tích cho
$$ \Big| \int f b \, dx \Big| \le \lVert b \rVert_{\mathrm{BMO}} \, \lVert f \rVert_{H^1} \qquad (b \in L^\infty, \; f \in H^1) . $$ {#eq:hhs-bounded-pairing}

*Phần 1, mọi $b$.* Với $N > 0$, cho $\varphi_N(w) = w$ với $|w| \le N$ và $\varphi_N(w) = N \frac{w}{|w|}$ với $|w| > N$. Đây là phép chiếu của $\mathbb{C}$ lên một hình tròn, nên $|\varphi_N(w) - \varphi_N(w')| \le |w - w'|$. Cho $b_N = \varphi_N \circ b$. Theo @eq:hbm-lipschitz, $\lVert b_N \rVert_{\mathrm{BMO}} \le 2 \lVert b \rVert_{\mathrm{BMO}}$, và $|b_N| \le \min(N, |b|)$. Cho $f \in H^1$ với $fb \in L^1$. Khi đó $\int f b_N \to \int fb$ theo định lý hội tụ bị trội, và @eq:hhs-bounded-pairing cho $b_N$ dẫn tới
$$ \Big| \int f b \, dx \Big| \le 2 \lVert b \rVert_{\mathrm{BMO}} \, \lVert f \rVert_{H^1} \qquad (f \in H^1, \; fb \in L^1) . $$ {#eq:hhs-general-pairing}
Một tổng hữu hạn $f$ của các bội của nguyên tử bị chặn và có giá compact, và $b \in L^1_{\mathrm{loc}}$. Vậy $fb \in L^1$. Ánh xạ $f \mapsto \int fb$ tuyến tính trên không gian các $f$ này, và nó chỉ phụ thuộc vào hàm $f$. Theo @prop:hhs-complete, không gian này trù mật trong $H^1$. Vậy theo @eq:hhs-general-pairing và @thm:cmpl-extension có đúng một mở rộng bị chặn $\ell_b$. Vì chuỗi $\sum_j c_j a_j$ hội tụ trong $H^1$ và $\ell_b$ liên tục, ta được @eq:hhs-pairing với mỗi phân tích.

Bây giờ cho $f \in H^1$ với $fb \in L^1$. Theo @eq:hhs-bounded-pairing, các phiếm hàm $\ell_{b_N}$ có chuẩn không quá $2 \lVert b \rVert_{\mathrm{BMO}}$. Với mỗi nguyên tử $a$ ta có $\ell_{b_N}(a) = \int a b_N \to \int ab = \ell_b(a)$, và các tổng hữu hạn của các bội của nguyên tử trù mật. Vậy $\ell_{b_N}(f) \to \ell_b(f)$. Nhưng $\ell_{b_N}(f) = \int f b_N$ dần tới $\int fb$.

*Phần 2, một hình lập phương.* Với một hình lập phương $Q$ cho $X_Q$ là không gian con đóng gồm các $f \in L^2(\mathbb{R}^n)$ có $f = 0$ ở ngoài $Q$ và $\int f = 0$. Nếu $f \in X_Q$ và $\lVert f \rVert_2 = |Q|^{-1/2}$, thì $f$ là một nguyên tử $L^2$. Vậy theo @prop:hhs-l2-atoms
$$ |\ell(f)| \le \lVert \ell \rVert \, \lVert f \rVert_{H^1} \le 12 \cdot 2^n \, |Q|^{1/2} \, \lVert \ell \rVert \, \lVert f \rVert_2 \qquad (f \in X_Q) . $$
Do đó $\ell$ bị chặn trên không gian Hilbert $X_Q$. Theo @thm:hilb-riesz-frechet, có đúng một $\beta_Q \in X_Q$ sao cho $\ell(f) = \int f \beta_Q$ với $f \in X_Q$, và $\lVert \beta_Q \rVert_2 \le 12 \cdot 2^n |Q|^{1/2} \lVert \ell \rVert$.

*Phần 2, một hàm.* Cho $Q \subseteq R$ là các hình lập phương. Cho $m$ là trung bình của $\beta_R$ trên $Q$. Khi đó $(\beta_R - m) 1_Q$ thuộc $X_Q$, và với $f \in X_Q$ ta có $\int f (\beta_R - m) = \int f \beta_R = \ell(f)$. Do tính duy nhất, $\beta_R - m = \beta_Q$ trên $Q$. Vậy $\beta_R$ và $\beta_Q$ sai khác một hằng số trên $Q$. Như trong chứng minh của @thm:hbm-singular, ta lấy các hình lập phương $R_i = [-i, i]^n$ và các hằng số $m_i$ sao cho $\beta_{R_i} - m_i = \beta_{R_1}$ trên $R_1$. Các hàm $\beta_{R_i} - m_i$ trùng nhau ở những nơi chúng cùng được định nghĩa, và chúng cho một hàm $b \in L^2_{\mathrm{loc}}(\mathbb{R}^n)$. Mỗi hình lập phương $Q$ nằm trong một $R_i$ nào đó, nên $b - \beta_Q$ là hằng số trên $Q$. Vì $\beta_Q$ có trung bình $0$, điều này cho $b - b_Q = \beta_Q$ trên $Q$. Trung bình của $|b - b_Q|$ trên $Q$ không quá $|Q|^{-1/2} \lVert \beta_Q \rVert_2 \le 12 \cdot 2^n \lVert \ell \rVert$. Vậy $b \in \mathrm{BMO}$. Một nguyên tử $a$ trên $Q$ thuộc $X_Q$, và $\ell(a) = \int a \beta_Q = \int ab$. Các phiếm hàm $\ell$ và $\ell_b$ trùng nhau trên các nguyên tử, nên chúng bằng nhau theo phần 1. Nếu $\ell_b = \ell_{b'}$, thì $\int f (b - b') = 0$ với mỗi $f \in X_Q$ bị chặn và mỗi hình lập phương $Q$. Vậy $b - b'$ là hằng số trên mỗi hình lập phương.
:::

Định lý cho các cận dưới của chuẩn trong $H^1$. Với $f_N = 1_{[0, 1]} - 1_{[N, N+1]}$ và $b = \log |x|$ ta có $\int_0^1 \log x \, dx = -1$ và $\int_N^{N+1} \log x \, dx \ge \log N$. Vậy $|\ell_b(f_N)| \ge 1 + \log N$. Cùng với @ex:hhs-telescoping, $\lVert f_N \rVert_{H^1}$ nằm giữa hai bội của $1 + \log N$ với $N = 2^m - 1$, $m \ge 1$. Không gian $H^1$ không phản xạ (@exr:hhs-not-reflexive).

::: check chk:hhs-duality
1. Tìm $\ell_b(f)$ với $b = \operatorname{sgn}$ và $f = 1_{[0, 1]} - 1_{[-3, -2]}$.
2. Chứng minh rằng $\ell_b(f) = \lim_{N \to \infty} \int f b_N \, dx$ với mỗi $f \in H^1$, với các $b_N$ của chứng minh. Tính cả hai vế trong @ex:hhs-divergent.
3. Phần 2 dùng các nguyên tử $L^2$ ở đâu, và vì sao các nguyên tử $H^1$ không hợp ở đó?
:::
