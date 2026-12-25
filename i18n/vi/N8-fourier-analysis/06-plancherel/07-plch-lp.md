---
title: "Phép biến đổi trên $L^p$"
source: content/N8-fourier-analysis/06-plancherel/07-plch-lp.md
source_hash: "49cacced"
translator: agent
reviewed_by: ""
---

Bây giờ ta có hai cận cho phép biến đổi. Với $f \in L^1(\mathbb{R}^n)$, $\lVert \hat f \rVert_\infty \le \lVert f \rVert_1$, vì $|e^{-2\pi i x \cdot \xi}| = 1$. Với $f \in L^2(\mathbb{R}^n)$, $\lVert \mathcal{F} f \rVert_2 = \lVert f \rVert_2$. Các số mũ giữa $1$ và $2$ được nối với nhau qua số mũ liên hợp $p' = \frac{p}{p - 1}$, với $\frac1p + \frac{1}{p'} = 1$.

Một hàm $f \in L^p(\mathbb{R}^n)$ với $1 < p < 2$ có một biến đổi. Tách $f = f_1 + f_2$, trong đó $f_1 = f \mathbf{1}_{\{|f| > 1\}}$ và $f_2 = f \mathbf{1}_{\{|f| \le 1\}}$. Khi đó $|f_1| \le |f|^p$ và $|f_2|^2 \le |f|^p$, nên $f_1 \in L^1$ và $f_2 \in L^2$, và ta đặt $\mathcal{F} f = \hat f_1 + \mathcal{F} f_2$. Một cách tách khác cho cùng một hàm, vì hai định nghĩa trùng nhau trên $L^1 \cap L^2$ theo phần 2 của @thm:plch-plancherel. Định lý tiếp theo nói $\mathcal{F} f$ lớn đến mức nào.

::: theorem thm:plch-hausdorff-young (Bất đẳng thức Hausdorff-Young) {lean="none: Mathlib has no Riesz-Thorin interpolation and no Hausdorff-Young inequality"}
Cho $1 \le p \le 2$ và $f \in L^p(\mathbb{R}^n)$. Khi đó $\mathcal{F} f \in L^{p'}(\mathbb{R}^n)$ và
$$ \lVert \mathcal{F} f \rVert_{p'} \le \lVert f \rVert_p . $$
:::

Bất đẳng thức này là **bất đẳng thức Hausdorff-Young**. Chứng minh của nó nội suy giữa các trường hợp $p = 1$ và $p = 2$ bằng định lý của M. Riesz và Thorin, định lý mà Tập N13 chứng minh. Sách của Titchmarsh đưa ra một chứng minh [@titchmarsh1937], và phần ghi chú kể lịch sử của nó.

Với hàm Gauss $g(x) = e^{-\pi x^2}$ trên $\mathbb{R}$, $\hat g = g$ và $\lVert g \rVert_p = p^{-1/(2p)}$. Với $p = \frac43$ và $p' = 4$,
$$ \frac{\lVert \hat g \rVert_4}{\lVert g \rVert_{4/3}} = \frac{4^{-1/8}}{(4/3)^{-3/8}} = \frac{0.840896}{0.897735} = 0.936687 . $$
Vậy với $p = \frac43$ bất đẳng thức là ngặt cho hàm Gauss, không như trường hợp $p = 2$.

## Chỉ có số mũ $p'$

Giả sử $\lVert \hat f \rVert_q \le C \lVert f \rVert_p$ với mọi $f \in \mathcal{S}(\mathbb{R}^n)$. Cho $f_\lambda(x) = f(\lambda x)$ với $\lambda > 0$. Khi đó $\lVert f_\lambda \rVert_p = \lambda^{-n/p} \lVert f \rVert_p$, và $\hat f_\lambda(\xi) = \lambda^{-n} \hat f(\xi / \lambda)$ cho $\lVert \hat f_\lambda \rVert_q = \lambda^{-n + n/q} \lVert \hat f \rVert_q$. Hai vế thay đổi theo cùng một tỉ lệ với mọi $\lambda$ chỉ khi $-n + \frac{n}{q} = -\frac{n}{p}$, tức là $q = p'$.

Các cặp với $q = p'$ và $p > 2$ cũng hỏng. Lấy hàm chirp $f_t(x) = e^{-\pi (1 - i t) x^2}$ trên $\mathbb{R}$, với $t$ thực. Môđun của nó là $g$, nên $\lVert f_t \rVert_p = \lVert g \rVert_p$. Theo biến đổi của hàm Gauss trong @thm:ftr-gaussian và phép thác triển giải tích theo tham số, $\hat f_t(\xi) = (1 - i t)^{-1/2} e^{-\pi \xi^2 / (1 - i t)}$, có môđun là $(1 + t^2)^{-1/4} e^{-\pi \xi^2 / (1 + t^2)}$. Một phép tính cho
$$ \frac{\lVert \hat f_t \rVert_{p'}}{\lVert f_t \rVert_p} = c_p \, (1 + t^2)^{\frac14 - \frac{1}{2p}} , $$ {#eq:plch-chirp}
với $c_p$ không phụ thuộc vào $t$. Với $p > 2$ số mũ dương, nên tỉ số không bị chặn. Với $p = 4$ nó bằng $1.9008$, $3.3761$ và $6.0035$ tại $t = 10$, $100$ và $1000$. Hàm chirp trải biến đổi của nó ra một dải rộng mà không làm thay đổi $|f_t|$. @fig:plch-lp cho thấy các số mũ.

::: figure fig:plch-lp {fig=n8-plch-lp width=0.55}
Hình vuông gồm các cặp $(\frac1p, \frac1q)$. Một cận $\lVert \hat f \rVert_q \le C \lVert f \rVert_p$ chỉ có thể đúng trên đường thẳng $\frac1p + \frac1q = 1$. Nó đúng trên nửa vẽ nét liền, từ $L^1 \to L^\infty$ đến định lý Plancherel tại $(\frac12, \frac12)$, và sai trên nửa vẽ nét đứt.
:::

Vậy với $p > 2$ không có cận nào theo chuẩn của $L^{p'}$. Thật ra, biến đổi của một hàm thuộc $L^p$ với $p > 2$ không nhất thiết là một hàm. Chương 8 xem các hàm như vậy như các phân bố ôn hòa, nơi phép biến đổi luôn được xác định.

::: check chk:plch-lp
1. Bất đẳng thức Hausdorff-Young nói gì với $p = 1$ và với $p = 2$?
2. Dùng lập luận co giãn để chứng tỏ rằng không có cận $\lVert \hat f \rVert_2 \le C \lVert f \rVert_1$ nào đúng trên $\mathcal{S}(\mathbb{R})$.
3. Vì sao hàm chirp không mâu thuẫn với định lý với $p = \frac43$?
:::
