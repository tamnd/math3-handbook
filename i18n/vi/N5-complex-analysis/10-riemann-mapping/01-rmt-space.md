---
title: Không gian H(U)
source: content/N5-complex-analysis/10-riemann-mapping/01-rmt-space.md
source_hash: "e8f891a9"
translator: agent
reviewed_by: ""
---

Định lý Montel là một phát biểu về các tập compact của hàm chỉnh hình, nên trước hết ta cần một mêtric trên các hàm của một tập mở. Chương 4 đã dùng sự hội tụ đều địa phương: hội tụ đều trên mỗi tập con compact (@def:cif-locally-uniform). Mục này tìm một mêtric mà các dãy hội tụ theo nó đúng là các dãy hội tụ đều địa phương. Trong suốt mục này, $U \subseteq \mathbb{C}$ là tập mở, $C(U)$ là tập các hàm liên tục $U \to \mathbb{C}$, và $H(U) \subseteq C(U)$ là tập các hàm chỉnh hình trên $U$. Với một tập compact $K$ và một hàm $f$ trên $K$ ta viết $\lVert f \rVert_K = \max_{z \in K} |f(z)|$.

## Dãy vét cạn

::: definition def:rmt-exhaustion (Dãy vét cạn bởi các tập compact)
Một *dãy vét cạn* của tập mở $U$ là một dãy các tập compact $K_1, K_2, \dots$ có hợp bằng $U$ sao cho mỗi $K_n$ nằm trong phần trong của $K_{n+1}$.
:::

::: lean def:rmt-exhaustion
:::

Mọi tập mở $U \ne \mathbb{C}$ đều có một dãy vét cạn. Đặt
$$ K_n = \{ z \in \mathbb{C} : |z| \le n , \ \operatorname{dist}(z, \mathbb{C} \setminus U) \ge 1/n \} . $$ {#eq:rmt-exhaustion}
Khoảng cách tới tập đóng $\mathbb{C} \setminus U$ là một hàm liên tục theo $z$, nên $K_n$ đóng. Nó bị chặn, nên nó compact (@thm:cpt-heine-borel), và nó nằm trong $U$. Tập $\{ |z| < n + 1 , \ \operatorname{dist}(z, \mathbb{C} \setminus U) > 1/(n + 1) \}$ mở, chứa $K_n$ và nằm trong $K_{n+1}$. Mỗi $z \in U$ có khoảng cách dương tới $\mathbb{C} \setminus U$, nên $z \in K_n$ với $n$ lớn. Với $U = \mathbb{C}$ lấy $K_n = \bar D(0, n)$. @fig:rmt-exhaustion cho thấy các tập này với mặt phẳng có vết cắt.

::: figure fig:rmt-exhaustion {fig=n5-rmt-exhaustion width=0.5}
Các tập $K_2$, $K_3$ và $K_5$ của @eq:rmt-exhaustion với mặt phẳng có vết cắt $U = \mathbb{C} \setminus (-\infty, 0]$. Mỗi tập là một đĩa đóng bị bỏ đi một rãnh dọc theo tia và một đĩa nhỏ quanh $0$.
:::

Một dãy vét cạn bắt được mọi tập compact. Nếu $K \subseteq U$ compact thì các phần trong của các tập $K_n$ tạo thành một phủ mở của $K$, phủ này có một phủ con hữu hạn. Các phần trong tăng dần, nên $K$ nằm trong phần trong của một $K_n$.

## Mêtric

::: proposition prop:rmt-metric (Mêtric của sự hội tụ đều địa phương) {lean="none: needs the comparison of the metric of an exhaustion with locally uniform convergence; the proof is long"}
Cho $(K_n)$ là một dãy vét cạn của $U$. Với $f, g \in C(U)$ đặt
$$ \rho(f, g) = \sum_{n = 1}^{\infty} 2^{-n} \min \big( 1, \lVert f - g \rVert_{K_n} \big) . $$ {#eq:rmt-metric}
Khi đó $\rho$ là một mêtric trên $C(U)$, và $\rho(f_k, f) \to 0$ khi và chỉ khi $f_k \to f$ đều địa phương trên $U$.
:::

::: proof
Chuỗi hội tụ, vì các số hạng của nó không quá $2^{-n}$. Nếu $\rho(f, g) = 0$ thì $f = g$ trên mỗi $K_n$, nên trên $U$. Tính đối xứng là rõ ràng. Với bất đẳng thức tam giác, chú ý rằng $\min(1, s + t) \le \min(1, s) + \min(1, t)$ với $s, t \ge 0$, và áp dụng nó cho từng số hạng.

Giả sử $f_k \to f$ đều địa phương. Cho $\varepsilon > 0$ và chọn $N$ với $2^{-N} < \varepsilon/2$. Các số hạng với $n > N$ có tổng nhỏ hơn $\varepsilon/2$. Mỗi số hạng trong $N$ số hạng đầu tiến tới $0$, vì $K_n$ compact. Vậy $\rho(f_k, f) < \varepsilon$ với $k$ lớn.

Ngược lại, giả sử $\rho(f_k, f) \to 0$, và cho $K \subseteq U$ compact. Khi đó $K \subseteq K_n$ với một $n$ nào đó, và $2^{-n} \min(1, \lVert f_k - f \rVert_{K_n}) \le \rho(f_k, f)$. Vậy $\lVert f_k - f \rVert_K \le \lVert f_k - f \rVert_{K_n} \to 0$.
:::

Mêtric phụ thuộc vào dãy vét cạn, nhưng theo @prop:rmt-metric các dãy hội tụ của nó thì không. Vậy tất cả các mêtric này có cùng các tập đóng và cùng các tập compact. Từ đây trở đi $C(U)$ và $H(U)$ được trang bị một mêtric như vậy.

::: theorem thm:rmt-complete (Tính đầy đủ)
Không gian mêtric $C(U)$ là đầy đủ, và $H(U)$ là một tập con đóng. Vậy $H(U)$ cũng đầy đủ.
:::

::: proof
Cho $(f_k)$ là một dãy Cauchy theo $\rho$. Với mỗi $n$ và mỗi $\varepsilon \in (0, 1)$ có $N$ với $\rho(f_k, f_l) < 2^{-n} \varepsilon$ khi $k, l \ge N$, và khi đó $\lVert f_k - f_l \rVert_{K_n} < \varepsilon$. Vậy các thu hẹp lên $K_n$ tạo thành một dãy Cauchy theo chuẩn max. Với mỗi $z \in U$ các số $f_k(z)$ tạo thành một dãy Cauchy, với một giới hạn $f(z)$. Cho $l \to \infty$ trong $\lVert f_k - f_l \rVert_{K_n} < \varepsilon$ ta được $\lVert f_k - f \rVert_{K_n} \le \varepsilon$ với $k \ge N$. Vậy $f_k \to f$ đều trên mỗi $K_n$. Mỗi điểm của $U$ nằm trong phần trong của một $K_n$ nào đó, nơi $f$ là giới hạn đều của các hàm liên tục, nên $f$ liên tục. Mọi tập compact nằm trong một $K_n$ nào đó, nên $f_k \to f$ đều địa phương, và $\rho(f_k, f) \to 0$ theo @prop:rmt-metric. Vậy $C(U)$ đầy đủ (@def:cmpl-complete).

Nếu $f_k \in H(U)$ và $f_k \to f$ trong $C(U)$ thì $f$ chỉnh hình theo định lý Weierstrass (@thm:cif-weierstrass). Vậy $H(U)$ đóng, và một tập con đóng của một không gian đầy đủ là đầy đủ.
:::

::: lean thm:rmt-complete
:::

Cũng theo định lý Weierstrass đó, ánh xạ $f \mapsto f'$ liên tục từ $H(U)$ vào $H(U)$: nếu $f_k \to f$ đều địa phương thì $f_k' \to f'$ đều địa phương. Nói riêng, $f \mapsto f'(a)$ là một hàm liên tục trên $H(U)$ với mỗi $a \in U$. Chứng minh định lý ánh xạ sẽ cực đại hóa $|f'(a)|$ trên một tập các hàm, và tính liên tục này là nửa đầu của những gì nó cần. Nửa sau là tính compact, chủ đề của mục tiếp theo.

::: check chk:rmt-space
Cho $U = \mathbb{D}$ và $K_n = \bar D(0, 1 - 1/(n + 1))$. Tính $\rho(z^m, 0)$ với sai số không quá $2^{-10}$ khi $m = 1$, và xác định xem $\rho(z^m, 0) \to 0$ khi $m \to \infty$ hay không.
:::
