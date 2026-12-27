---
title: "Không gian Fréchet"
source: content/N7-functional-analysis/12-schwartz-distributions/03-lcvx-frechet.md
source_hash: "bf3adf00"
translator: agent
reviewed_by: ""
---

G1 đã tìm một mêtric đầy đủ trên các hàm thực của $C(\mathbb{R})$ từ các nửa chuẩn $p_k$ của nó (@exr:fsp-metric-r). Với các hàm phức, ta lấy phần thực và phần ảo. Cùng công thức đó dùng được cho mỗi họ đếm được.

::: theorem thm:lcvx-frechet-metric (Một họ đếm được cho một mêtric)
Cho $X$ là một không gian lồi địa phương có họ là một dãy $p_1, p_2, \ldots$ các nửa chuẩn, và đặt
$$ d(x, y) = \sum_{k \ge 1} 2^{-k} \min \big( 1, p_k(x - y) \big) . $$ {#eq:lcvx-metric}

1. $d$ là một mêtric trên $X$ với $d(x + z, y + z) = d(x, y)$.
2. Mêtric $d$ cho tôpô của họ này.
3. Một dãy $(x_j)$ là dãy Cauchy đối với $d$ khi và chỉ khi $p_k(x_i - x_j) \to 0$ khi $i, j \to \infty$, với mỗi $k$.
:::

::: proof
Phần 1. Mỗi số hạng không vượt quá $2^{-k}$, và $d$ chỉ phụ thuộc vào $x - y$. Vì $p_k(-z) = p_k(z)$, $d(x, y) = d(y, x)$. Nếu $d(x, y) = 0$ thì $p_k(x - y) = 0$ với mỗi $k$, nên $x = y$. Vì $t \mapsto \min(1, t)$ là tăng và $\min(1, a + b) \le \min(1, a) + \min(1, b)$ với $a, b \ge 0$, bất đẳng thức tam giác đúng với từng số hạng.

Phần 2. Cho $\varepsilon > 0$, và chọn $N$ với $2^{-N} < \varepsilon/2$. Nếu $\max_{k \le N} p_k(y - x) < \varepsilon/2$ thì
$$ d(x, y) < \sum_{k \le N} 2^{-k} \frac{\varepsilon}{2} + \sum_{k > N} 2^{-k} < \frac{\varepsilon}{2} + 2^{-N} < \varepsilon . $$
Vậy mỗi hình cầu $B_d(x, \varepsilon)$ chứa một tập cơ sở tại $x$. Ngược lại, cho $U(x; p_{k_1}, \dots, p_{k_m}; r)$ là một tập cơ sở với $r \le 1$, và đặt $K = \max_i k_i$. Nếu $d(x, y) < 2^{-K} r$ thì với $k \le K$, riêng một số hạng đã cho $\min(1, p_k(y - x)) < r \le 1$, nên $p_k(y - x) < r$. Vậy hình cầu $B_d(x, 2^{-K} r)$ nằm trong tập cơ sở đó.

Phần 3. Cùng hai ước lượng đó, với $x_i$ và $x_j$ thay cho $x$ và $y$, chứng tỏ rằng $d(x_i, x_j) \to 0$ khi và chỉ khi mỗi $p_k(x_i - x_j) \to 0$.
:::

::: lean thm:lcvx-frechet-metric
:::

Mêtric này không phải là một chuẩn, vì $d \le 1$ trên toàn $X$. Thay $p_k$ bằng $\max_{j \le k} p_j$ thì được cùng tôpô đó và một họ tăng.

::: definition def:lcvx-frechet (Không gian Fréchet)
Một **không gian Fréchet** là một không gian lồi địa phương có tôpô sinh bởi một dãy $p_1, p_2, \ldots$ các nửa chuẩn, và đầy đủ: mỗi dãy $(x_j)$ với $p_k(x_i - x_j) \to 0$ khi $i, j \to \infty$ với mỗi $k$ hội tụ trong $X$.
:::

::: lean def:lcvx-frechet
:::

Theo @thm:lcvx-frechet-metric, một không gian Fréchet là một không gian mêtric đầy đủ với mêtric bất biến @eq:lcvx-metric.

::: example ex:lcvx-frechet-spaces (Các không gian Fréchet)
1. Mỗi không gian Banach, với một chuẩn duy nhất.
2. $C(\mathbb{R})$ với các nửa chuẩn $p_k$. Mêtric @eq:lcvx-metric của nó đầy đủ theo @exr:fsp-metric-r, áp dụng cho phần thực và phần ảo.
3. $C^\infty[0, 1]$ với các chuẩn $q_k$. @exr:lcvx-smooth-complete yêu cầu chứng minh rằng nó đầy đủ.
4. $\mathbb{R}^{\mathbb{N}}$ với $p_n(x) = |x_n|$. Một dãy Cauchy hội tụ theo từng tọa độ, nên nó hội tụ. Không gian Fréchet này không có chuẩn liên tục nào, theo @cor:lcvx-no-norm.
:::

## Áp dụng định lý Baire

Một không gian Fréchet là một không gian mêtric đầy đủ, nên định lý Baire (@thm:baire-category) đúng trong nó.

::: theorem thm:lcvx-frechet-baire (Ánh xạ mở và Banach-Steinhaus trong không gian Fréchet)
Cho $X$ và $Y$ là các không gian Fréchet với các họ $(p_k)$ và $(q_l)$.

1. Một ánh xạ tuyến tính liên tục $T$ từ $X$ lên $Y$ biến các tập mở thành các tập mở. Vậy một song ánh tuyến tính liên tục $T : X \to Y$ có ánh xạ ngược liên tục.
2. Cho $T_j : X \to Y$ là các ánh xạ tuyến tính liên tục sao cho $T_j x$ hội tụ với mỗi $x \in X$. Khi đó $T x = \lim_j T_j x$ là một ánh xạ tuyến tính liên tục. Với mỗi $l$ có một $C$ và một $k$ với $q_l(T_j x) \le C \max_{i \le k} p_i(x)$ với mọi $j$ và $x$.
:::

::: lean thm:lcvx-frechet-baire
:::

Các chứng minh của Chương 5 vẫn đúng khi thay các hình cầu bằng các tập cơ sở, và ta không lặp lại chúng. Trong chứng minh của @thm:omap-open-mapping, bước 1 áp dụng định lý Baire trong $Y$ cho bao đóng của các tập $n \, T(V)$, với một tập cơ sở lồi và cân $V$ tại $0$. Bước 2 chỉ dùng tính đầy đủ của $X$. Với phần 2, các tập
$$ F_n = \{ x \in X : q_l(T_j x) \le n \text{ với mọi } j \} $$
là đóng và phủ $X$. Theo định lý Baire, một trong chúng chứa một tập cơ sở, và điều này cho cận cần tìm, như trong @thm:baire-uniform-boundedness.

G1 đã hứa rằng N7 sẽ lấy $C(K)$ làm một ví dụ cơ bản về không gian Banach, với định lý Baire đứng sau các định lý chính của nó. @thm:lcvx-frechet-baire cho thấy cùng định lý đó đứng sau các dạng Fréchet, cho $C(\mathbb{R})$, $C^\infty[0, 1]$ và các không gian của mục sau.

::: check chk:lcvx-frechet
1. Trong $\mathbb{R}^{\mathbb{N}}$ với mêtric @eq:lcvx-metric, tính $d(0, x)$ với $x = (1, 1, 1, \ldots)$ và với $x = (0, 5, 0, 0, \ldots)$.
2. Dãy $x_j = (j, 0, 0, \ldots)$ có một dãy con hội tụ trong $\mathbb{R}^{\mathbb{N}}$ không? Nó có bị chặn theo mêtric không?
3. Trong $C(\mathbb{R})$, dãy $g_j(x) = x/j$ có hội tụ không? Tìm giới hạn của nó.
:::
