---
title: "Đạo hàm"
source: content/N13-harmonic-analysis/06-multipliers/06-hml-derivatives.md
source_hash: "abb05e35"
translator: agent
reviewed_by: ""
---

Đạo hàm $\partial^\beta$ có ký hiệu $(2\pi i \xi)^\beta$, và ký hiệu này không bị chặn. Nhưng thương của các ký hiệu như vậy có thể bị chặn, và khi đó một đạo hàm kiểm soát một đạo hàm khác. Chẳng hạn $\partial_i \partial_j u = T_m \Delta u$ với $m = \xi_i \xi_j / |\xi|^2$. Ta dùng điều này để so sánh hai cách nói rằng $u$ có $k$ đạo hàm trong $L^p$.

Với $s \in \mathbb{R}$ đặt $\langle \xi \rangle = (1 + |\xi|^2)^{1/2}$, và gọi $J_s$ là toán tử trên $\mathcal{S}'(\mathbb{R}^n)$ có ký hiệu $\langle \xi \rangle^s$. Ký hiệu này tăng ôn hòa, và $J_s J_t = J_{s+t}$. Vậy $J_s$ là một song ánh với ánh xạ ngược $J_{-s}$.

::: definition def:hml-bessel-potential (Không gian thế vị Bessel) {lean="none: Mathlib has these operators on tempered distributions but not the spaces for p other than 2"}
Cho $1 < p < \infty$ và $s \in \mathbb{R}$. **Không gian thế vị Bessel** $H^{s,p}(\mathbb{R}^n)$ là không gian mọi $u \in \mathcal{S}'(\mathbb{R}^n)$ với $J_s u \in L^p(\mathbb{R}^n)$. Chuẩn của nó là $\lVert u \rVert_{H^{s,p}} = \lVert J_s u \rVert_p$.
:::

Ánh xạ $J_s$ là một phép đẳng cự từ $H^{s,p}$ lên $L^p$, nên $H^{s,p}$ là một không gian Banach. Với $p = 2$ nó là không gian $H^s$ của @def:tdis-sobolev. Các hàm trong $H^{s,p}$ là các $J_{-s} f$ với $f \in L^p$, và $J_{-s} f$ là một thế vị Bessel của $f$.

::: example ex:hml-bessel-kernel (Nhân với $n = 1$ và $s = 2$)
Cho $G(x) = \pi e^{-2\pi |x|}$ trên $\mathbb{R}$. Khi đó
$$ \hat G(\xi) = \pi \int_0^\infty \big( e^{-2\pi x (1 + i\xi)} + e^{-2\pi x (1 - i\xi)} \big) \, dx = \frac12 \Big( \frac{1}{1 + i\xi} + \frac{1}{1 - i\xi} \Big) = \frac{1}{1 + \xi^2} . $$ {#eq:hml-bessel-kernel}
Vậy $J_{-2} f = f * G$, và $\int G \, dx = \hat G(0) = 1$. Theo @ex:hml-positive chuẩn của $J_{-2}$ trên $L^p$ là $1$ với mọi $p$. Hàm $u = f * G$ thỏa mãn $u - \frac{1}{4\pi^2} u'' = f$. Theo tỉ lệ của cuốn sách này $J_2 = I - \frac{1}{4\pi^2} \Delta$, vì $\Delta$ có ký hiệu $-4\pi^2 |\xi|^2$. Phép co giãn $x \mapsto 2\pi x$ biến nó thành $I - \Delta$.
:::

Cách thứ hai dùng chính các đạo hàm.

::: definition def:hml-wkp (Đạo hàm trong $L^p$) {lean="none: Mathlib has no Sobolev spaces with weak derivatives on Rn for general p"}
Cho $k \ge 0$ là một số nguyên và $1 \le p \le \infty$. Không gian $W^{k,p}(\mathbb{R}^n)$ gồm các hàm $u \in L^p(\mathbb{R}^n)$ mà các đạo hàm $\partial^\beta u$ theo nghĩa phân bố thuộc $L^p(\mathbb{R}^n)$ với $|\beta| \le k$. Chuẩn của nó là $\lVert u \rVert_{W^{k,p}} = \sum_{|\beta| \le k} \lVert \partial^\beta u \rVert_p$.
:::

::: theorem thm:hml-bessel-potential (Hai không gian bằng nhau) {lean="none: new; Mathlib has no multiplier theorem on Lp"}
Cho $1 < p < \infty$, và cho $k \ge 0$ và $n \ge 1$ là các số nguyên. Với $u \in \mathcal{S}'(\mathbb{R}^n)$ các điều sau tương đương.

1. Ta có $u \in H^{k,p}(\mathbb{R}^n)$.
2. Ta có $u \in W^{k,p}(\mathbb{R}^n)$.
3. Ta có $u \in L^p(\mathbb{R}^n)$ và $\partial_j^k u \in L^p(\mathbb{R}^n)$ với $j = 1, \dots, n$.

Có một hằng số $C$ chỉ phụ thuộc vào $k$, $p$ và $n$ sao cho với các $u$ này
$$ \tfrac1C \lVert u \rVert_{H^{k,p}} \le \lVert u \rVert_p + \sum_{j=1}^n \lVert \partial_j^k u \rVert_p \le (n + 1) \lVert u \rVert_{W^{k,p}} \le C \lVert u \rVert_{H^{k,p}} . $$ {#eq:hml-bessel-equivalence}
:::

Vậy các đạo hàm cấp cao nhất theo riêng từng biến kiểm soát mọi đạo hàm hỗn hợp và mọi đạo hàm cấp trung gian. Chứng minh viết mỗi phép toán thành một nhân tử và thử điều kiện Mikhlin. Để tránh các đạo hàm dài, trước hết ta gom các ký hiệu mà các đạo hàm có độ lớn thích hợp.

::: proof
*Cấp.* Ta nói rằng một hàm trơn $g$ trên $\mathbb{R}^n$ có cấp $r \in \mathbb{R}$ nếu $|\partial^\gamma g(\xi)| \le C_\gamma \langle \xi \rangle^{r - |\gamma|}$ với mọi $\xi$ và $\gamma$. Ta dùng bốn điều.

- Một đa thức có bậc không quá $d$ có cấp $d$.
- Nếu $g$ và $h$ có các cấp $r$ và $s$, thì $gh$ có cấp $r + s$, theo quy tắc đạo hàm của tích.
- Cho $g > 0$ có cấp $r$ với $g \ge c \langle \xi \rangle^r$, $c > 0$, và cho $a \in \mathbb{R}$. Khi đó $g^a$ có cấp $ar$, vì $\partial^\gamma g^a$ là một tổng các số hạng $C g^{a - l} \, \partial^{\gamma_1} g \cdots \partial^{\gamma_l} g$ với $\gamma_1 + \dots + \gamma_l = \gamma$. Nói riêng, $\langle \xi \rangle^s = (1 + |\xi|^2)^{s/2}$ có cấp $s$.
- Một hàm có cấp $r \le 0$ thỏa mãn @eq:hml-mikhlin, vì $\langle \xi \rangle^{r - |\gamma|} \le |\xi|^{-|\gamma|}$. Theo @thm:hml-mikhlin nó thuộc $\mathcal{M}_p$. Trên $\mathcal{S}$ các toán tử của hai trường hợp trong @def:fpde-multiplier trùng nhau. Cả hai đều liên tục từ $L^p$ vào $\mathcal{S}'$, nên chúng trùng nhau trên $L^p$.

*Từ 1 đến 2.* Đặt $f = J_k u \in L^p$. Với $|\beta| \le k$ ta có $\partial^\beta u = T_a f$ với $a(\xi) = (2\pi i \xi)^\beta \langle \xi \rangle^{-k}$. Hàm này có cấp $|\beta| - k \le 0$. Vậy $\lVert \partial^\beta u \rVert_p \le C \lVert f \rVert_p$, và điều này cho bất đẳng thức cuối của @eq:hml-bessel-equivalence.

*Từ 2 đến 3.* Điều này đúng theo định nghĩa, và nó cho bất đẳng thức ở giữa.

*Từ 3 đến 1.* Cho $k \ge 1$ và $D(\xi) = 1 + \sum_j \xi_j^{2k}$. Hàm $\sum_j \xi_j^{2k}$ thuần nhất và dương trên mặt cầu đơn vị, nên $D \ge c \langle \xi \rangle^{2k}$ với một $c > 0$. Ta tách
$$ \langle \xi \rangle^k = b_0(\xi) + \sum_{j=1}^n b_j(\xi) \, \xi_j^k , \qquad b_0 = \frac{\langle \xi \rangle^k}{D} , \quad b_j = \frac{\langle \xi \rangle^k \xi_j^k}{D} . $$ {#eq:hml-split}
Theo các điều trên $b_0$ có cấp $k - 2k = -k$, và $b_j$ có cấp $k + k - 2k = 0$. Vậy tất cả chúng thuộc $\mathcal{M}_p$. Ký hiệu của $\partial_j^k$ là $(2\pi i \xi_j)^k$. Do đó
$$ J_k u = T_{b_0} u + (2\pi i)^{-k} \sum_{j=1}^n T_{b_j} \partial_j^k u . $$
Vế phải thuộc $L^p$, với chuẩn không quá $C \big( \lVert u \rVert_p + \sum_j \lVert \partial_j^k u \rVert_p \big)$. Với $k = 0$ không có gì phải chứng minh.
:::

::: pitfall
Với $p = 1$ và $p = \infty$ chứng minh không còn dùng được, vì nói chung $b_j$ không thuộc $\mathcal{M}_1$. Với $n \ge 2$ và $k \ge 1$ kết quả cũng sai [@stein1970, Chapter V]. Trong @exr:hml-l1 ta thấy một lý do: $\Delta u \in L^1$ không kiểm soát $\partial_1^2 u$ trong $L^1$.
:::

Cùng lập luận đó dùng được cho các phương trình eliptic. Cho $P(\xi)$ là một đa thức bậc $k$ với $|P(\xi)| \ge c \langle \xi \rangle^k$. Khi đó $u = T_{1/P} f$ có mọi đạo hàm đến cấp $k$ trong $L^p$ khi $f \in L^p$. N11 mở rộng điều này cho các phương trình có hệ số biến thiên và cho các miền.

::: check chk:hml-derivatives
1. Với những $p$ nào thỏa mãn $1 < p < \infty$ ta có $\delta_0 \in H^{-2,p}(\mathbb{R})$?
2. Chứng minh rằng $\lVert \partial_1 u \rVert_p \le C (\lVert u \rVert_p + \lVert \Delta u \rVert_p)$ với $1 < p < \infty$ và $u \in \mathcal{S}(\mathbb{R}^n)$.
3. Bước nào của chứng minh dùng việc $k$ là một số nguyên?
:::
