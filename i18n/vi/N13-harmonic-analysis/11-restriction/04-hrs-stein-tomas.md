---
title: "Định lý của Stein và Tomas"
source: content/N13-harmonic-analysis/11-restriction/04-hrs-stein-tomas.md
source_hash: "72d22124"
translator: agent
reviewed_by: ""
---

Điều kiện Knapp là đủ với $q = 2$ nếu mặt có độ cong.

::: theorem thm:hrs-stein-tomas (Định lý Stein-Tomas) {lean="none: Mathlib has no surface measures on graphs and no restriction estimates"}
Cho $S$ là một siêu mặt trơn trong $\mathbb{R}^n$, $n \ge 2$. Cho $\psi \ge 0$ là một hàm trơn trên $S$ có giá compact, sao cho $S$ có độ cong Gauss khác không tại mỗi điểm của $\operatorname{supp} \psi$, và cho $\mu = \psi\sigma$. Khi đó với $1 \le p \le \frac{2(n+1)}{n+3}$ có một hằng số $C$ với
$$ \lVert \hat f \rVert_{L^2(\mu)} \le C \, \lVert f \rVert_p \qquad (f \in \mathcal{S}(\mathbb{R}^n)) . $$ {#eq:hrs-stein-tomas}
:::

Đây là **định lý Stein-Tomas**. Với mặt cầu đơn vị ta lấy $\psi = 1$. Theo @lem:hrs-tt-star nó cũng nói rằng $\lVert Eg \rVert_{s} \le C \lVert g \rVert_{L^2(\mu)}$ với $s \ge \frac{2(n+1)}{n-1}$.

::: example ex:hrs-exponents (Các số mũ với $n$ nhỏ)
Giá trị $p$ lớn nhất là $\frac65$ với $n = 2$, $\frac43$ với $n = 3$ và $\frac{10}{7}$ với $n = 4$. Các số mũ liên hợp là $6$, $4$ và $\frac{10}{3}$. Khi $n \to \infty$ cả hai dần tới $2$.
:::

## Số mũ này từ đâu ra

Đoạn này không phải là một phần của chứng minh. Ta cắt nhân thành các vành khăn, $\check\mu = \sum_j K_j$, trong đó $K_j$ là phần của $\check\mu$ ở gần $|x| = 2^j$ (@fig:hrs-pieces). Ta có hai cận cho $f \mapsto f * K_j$. Từ $L^1$ đến $L^\infty$ chuẩn của nó không quá $\sup |K_j| \le C 2^{-j(n-1)/2}$. Từ $L^2$ đến $L^2$ chuẩn của nó là $\sup |\hat K_j|$. Hàm $\hat K_j$ là độ đo $\mu$ được trải ra trên một lớp vỏ có bề dày $2^{-j}$, nên độ lớn của nó vào khoảng $2^j$. Phép nội suy giữa hai cận này cho một lũy thừa $2^{j e(p)}$ từ $L^p$ đến $L^{p'}$, và $e(p) < 0$ khi và chỉ khi $p < \frac{2(n+1)}{n+3}$. Tại đầu mút $e(p) = 0$, và mọi vành khăn có các cận cùng độ lớn. Ta không thể cộng chúng lại.

::: figure fig:hrs-pieces {fig=n13-hrs-pieces width=0.95}
Trái: các vành khăn $2^j \le |x| < 2^{j+1}$ trong mặt phẳng với $j = 0, 1, 2$. Phải: số mũ $e(p) = 1 - \frac{n+1}{2} (\frac{2}{p} - 1)$ của cận cho vành khăn $j$ theo $\frac1p$, với $n = 2$ và $n = 3$. Nó bằng $0$ tại $\frac1p = \frac{n+3}{2(n+1)}$, tức là tại $\frac56$ và tại $\frac34$.
:::

Vậy đầu mút cần một cách cắt khác. Ta chỉ cắt dọc theo một biến. Khi đó cận trong $L^2$ theo các biến còn lại không bị mất gì, và bất đẳng thức Hardy-Littlewood-Sobolev cộng các phần lại.

## Chứng minh

::: proof thm:hrs-stein-tomas
*Đưa về một đồ thị.* Ta phủ $\operatorname{supp} \psi$ bằng hữu hạn tập mở mà trong mỗi tập đó $S$ là một đồ thị @eq:hos-graph sau một phép quay. Ta lấy các hàm $\eta_j$ như trong @eq:hos-partition. Khi đó $\lVert \hat f \rVert_{L^2(\mu)}^2$ là tổng của các số $\lVert \hat f \rVert_{L^2(\eta_j \mu)}^2$. Một phép quay của $f$ làm quay $\hat f$, và nó không làm thay đổi $\lVert f \rVert_p$. Vậy ta có thể giả sử $S$ là một đồ thị $\{(y, h(y)) : y \in V\}$. Phương của trục cuối có thể khác nhau với mỗi mảnh. Cho $w(y) = \psi(y, h(y)) \, (1 + |\nabla h(y)|^2)^{1/2}$. Đây là một hàm trong $C_c^\infty(V)$, và
$$ \check\mu(x', t) = \int_V e^{2\pi i x' \cdot y} \, e^{2\pi i t h(y)} \, w(y) \, dy \qquad (x' \in \mathbb{R}^{n-1}, \ t \in \mathbb{R}) . $$ {#eq:hrs-slice}

*Một lát cắt.* Với $t$ cố định cho $K_t(x') = \check\mu(x', t)$, và cho $T_t F = F * K_t$ với các hàm $F$ trên $\mathbb{R}^{n-1}$. Theo @eq:hrs-slice hàm $K_t$ thuộc $\mathcal{S}(\mathbb{R}^{n-1})$, và biến đổi của nó là $e^{2\pi i t h} \, w$. Đây là một mật độ bị chặn nhân với một thừa số có môđun $1$. Vậy định lý Plancherel cho
$$ \lVert T_t F \rVert_2 \le \max |w| \, \lVert F \rVert_2 , \qquad \lVert T_t F \rVert_\infty \le \sup |K_t| \, \lVert F \rVert_1 \le C \, |t|^{-(n-1)/2} \, \lVert F \rVert_1 . $$ {#eq:hrs-slice-bounds}
Cận thứ nhất không phụ thuộc vào $t$. Cận thứ hai là @thm:hos-surface-decay, vì $\check\mu(x) = \hat\mu(-x)$ và $|(x', t)| \ge |t|$.

*Nội suy.* Cho $p = \frac{2(n+1)}{n+3}$ và $a = \frac{2}{n+1}$. Khi đó $\frac1p = \frac{1 - a}{2} + a$ và $\frac{1}{p'} = \frac{1-a}{2}$. Theo @thm:hip-riesz-thorin với $\theta = a$,
$$ \lVert T_t F \rVert_{p'} \le C \, |t|^{-a(n-1)/2} \, \lVert F \rVert_p = C \, |t|^{-(1 - a)} \, \lVert F \rVert_p \qquad (t \ne 0) . $$ {#eq:hrs-slice-p}

*Tổng trên các lát cắt.* Cho $f \in \mathcal{S}(\mathbb{R}^n)$, $f_s(x') = f(x', s)$ và $\varphi(s) = \lVert f_s \rVert_p$. Khi đó $(f * \check\mu)(\cdot, t) = \int_{\mathbb{R}} T_{t-s} f_s \, ds$. Theo bất đẳng thức Minkowski và @eq:hrs-slice-p
$$ \lVert (f * \check\mu)(\cdot, t) \rVert_{L^{p'}(\mathbb{R}^{n-1})} \le C \int_{\mathbb{R}} |t - s|^{-(1-a)} \, \varphi(s) \, ds . $$
Ở vế phải ta thấy tích phân phân thứ cấp $a$ trong số chiều $1$. Các số mũ khớp với @thm:hip-hls: ta có $\frac1p - \frac{1}{p'} = a$, và $1 < p < \frac1a$, vì $\frac{2}{n+3} < \frac12$. Vậy
$$ \lVert f * \check\mu \rVert_{p'} \le C \, \lVert \varphi \rVert_{L^p(\mathbb{R})} = C \, \lVert f \rVert_p , $$
và @lem:hrs-tt-star cho @eq:hrs-stein-tomas tại đầu mút.

*Các số mũ nhỏ hơn.* Với $p = 1$ cận đúng với $C = \mu(\mathbb{R}^n)^{1/2}$. Ánh xạ $f \mapsto \hat f$ được xác định trên $L^1$ và mở rộng được lên $L^p$ với $p$ là đầu mút, và theo Mục 11.1 hai ánh xạ này trùng nhau trên phần giao. Định lý Riesz-Thorin cho mọi $p$ ở giữa.
:::

Chứng minh chỉ dùng độ cong qua số mũ của sự giảm. Một mặt có sự giảm chậm hơn cũng có một định lý với $p$ nhỏ hơn, và ta làm điều này cho một mặt nón trong @exr:hrs-cone.

::: check chk:hrs-stein-tomas
1. Chứng minh suy ra cận thứ nhất trong @eq:hrs-slice-bounds từ định lý Plancherel trong $\mathbb{R}^{n-1}$. Vì sao ta không thể lấy $p = 2$ ở đó rồi lấy tích phân theo $s$?
2. Bước nào sai với một mảnh của một siêu phẳng?
3. Cho $\hat f = 1$ trên $S^2 \subset \mathbb{R}^3$. Định lý nói gì về $\lVert f \rVert_{4/3}$?
:::
