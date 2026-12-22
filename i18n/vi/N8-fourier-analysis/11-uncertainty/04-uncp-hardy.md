---
title: "Nguyên lý bất định Hardy"
source: content/N8-fourier-analysis/11-uncertainty/04-uncp-hardy.md
source_hash: "5bf1d66d"
translator: agent
reviewed_by: ""
---

Một hàm Gauss $e^{-\pi a x^2}$ có một biến đổi với sự giảm $e^{-\pi \xi^2 / a}$. Một hàm và biến đổi của nó không thể cùng giảm nhanh hơn cặp này, và chỉ các hàm Gauss nằm ở giới hạn.

::: theorem thm:uncp-hardy (Định lý Hardy) {lean="none: Mathlib has no Hardy uncertainty theorem"}
Cho $a, b, K > 0$, và cho $f : \mathbb{R} \to \mathbb{C}$ là một hàm đo được với
$$ |f(x)| \le K e^{-\pi a x^2} \ \text{ với hầu hết mọi } x , \qquad |\hat f(\xi)| \le K e^{-\pi b \xi^2} \ \text{ với mọi } \xi . $$ {#eq:uncp-hardy-bounds}

1. Nếu $ab = 1$, thì $f(x) = c \, e^{-\pi a x^2}$ hầu khắp nơi, với một hằng số $c$.
2. Nếu $ab > 1$, thì $f = 0$ hầu khắp nơi.
3. Nếu $ab < 1$, thì các hàm thỏa mãn @eq:uncp-hardy-bounds với một $K$ nào đó tạo thành một không gian vectơ vô hạn chiều.
:::

Đây là **nguyên lý bất định Hardy**. Cận thứ nhất làm cho $f$ khả tích, nên $\hat f$ xác định tại mọi điểm. @fig:uncp-hardy cho thấy ba trường hợp với $a = 1$.

::: figure fig:uncp-hardy {fig=n8-uncp-hardy width=1.0}
Cận $e^{-\pi x^2}$ cho $f$ (nét liền) và hàm Gauss $e^{-\pi x^2 / b}$, có biến đổi là $\sqrt b \, e^{-\pi b \xi^2}$ (nét đứt), với $b = \frac12, 1, 2$. Một hàm Gauss $e^{-\pi a' x^2}$ thỏa mãn cả hai cận khi và chỉ khi $1 \le a' \le \frac1b$. Với $b = \frac12$ đó là các hàm Gauss nằm giữa hai đường cong, với $b = 1$ có một hàm, và với $b = 2$ không có hàm nào.
:::

## Một nguyên lý cực đại cho các hình quạt

Chứng minh mở rộng $\hat f$ ra mặt phẳng phức và dùng các cận trên các trục. Nguyên lý môđun cực đại cần một miền bị chặn. Trên một hình quạt không bị chặn nó có thể sai: $e^{-iz^2}$ có môđun $1$ trên cả hai cạnh của góc phần tư thứ nhất, và có môđun $e^{r^2}$ tại $z = r e^{i\pi/4}$. Kết quả sau nói rằng nguyên lý đúng với các hàm tăng chậm hơn.

::: proposition prop:uncp-phragmen-lindelof (Nguyên lý Phragmén-Lindelöf cho một hình quạt) {lean="none: Mathlib has the Phragmén-Lindelöf principle for strips and quadrants but not for a sector of any angle"}
Cho $0 < \theta \le \pi$ và $S = \{ r e^{i\varphi} : r > 0, \ 0 < \varphi < \theta \}$. Cho $G$ liên tục trên $\overline S$ và chỉnh hình trên $S$, với $|G| \le M$ trên hai tia biên. Giả sử
$$ |G(z)| \le K e^{B |z|^\rho} \qquad (z \in S) $$ {#eq:uncp-sector-growth}
với các hằng số $K, B \ge 0$ và $0 \le \rho < \frac{\pi}{\theta}$. Khi đó $|G| \le M$ trên $\overline S$.
:::

::: proof
Ta nhân $G$ với một hàm giảm trong hình quạt và gần $1$. Lấy $\sigma$ với $\rho < \sigma < \frac\pi\theta$, và với $\varepsilon > 0$ cho
$$ G_\varepsilon(z) = G(z) \exp\!\big( {-\varepsilon} \, (e^{-i\theta/2} z)^\sigma \big) , \qquad (r e^{i\psi})^\sigma = r^\sigma e^{i\sigma\psi} \ \text{ với } |\psi| \le \tfrac\theta2 . $$
Thừa số này có môđun $\exp(-\varepsilon r^\sigma \cos \sigma\psi)$, và $\cos \sigma\psi \ge \cos \frac{\sigma\theta}{2} > 0$. Vậy $|G_\varepsilon| \le M$ trên các tia. Trên cung $|z| = R$,
$$ |G_\varepsilon(z)| \le K \exp\!\big( B R^\rho - \varepsilon R^\sigma \cos \tfrac{\sigma\theta}{2} \big) \to 0 \qquad (R \to \infty) . $$
Với $R$ lớn giá trị này nhiều nhất là $M$ (nếu $M = 0$, thay $M$ bằng một số dương bất kỳ). Theo @cor:cif-maximum-boundary, $|G_\varepsilon| \le M$ trên phần của $\overline S$ có $|z| \le R$. Vậy $|G_\varepsilon| \le M$ trên $\overline S$, và $\varepsilon \to 0$ cho $|G| \le M$.
:::

Với góc phần tư, $\theta = \frac\pi2$ và cận của $\rho$ là $2$. Ví dụ $e^{-iz^2}$ có $\rho = 2$, nên điều kiện là tốt nhất.

## Chứng minh định lý Hardy

::: proof
Ta mở rộng $\hat f$ thành một hàm nguyên $F$ và chứng tỏ rằng $e^{\pi z^2} F(z)$ bị chặn.

Phần 1. Thay $f(x)$ bằng $f(x / \sqrt a)$, có biến đổi là $\sqrt a \hat f(\sqrt a \xi)$. Điều này đưa khẳng định về trường hợp $a = b = 1$, với một hằng số mới $K$. Vì $e^{c|x|} f$ khả tích với mọi $c$, $F(z) = \int f(x) e^{-2\pi i x z} \, dx$ là hàm nguyên (Mục 11.1), và
$$ |F(\xi + i\eta)| \le K \int_{\mathbb{R}} e^{-\pi x^2 + 2\pi x \eta} \, dx = K e^{\pi \eta^2} . $$ {#eq:uncp-hardy-entire}
Cho $G(z) = e^{\pi z^2} F(z)$. Vì $|e^{\pi z^2}| = e^{\pi(\xi^2 - \eta^2)}$,
$$ |G(\xi + i\eta)| \le K e^{\pi \xi^2} , \qquad |G(\xi)| \le K \quad (\xi, \eta \in \mathbb{R}) . $$ {#eq:uncp-hardy-quotient}
Vậy $|G| \le K$ trên cả hai trục. Trong một góc phần tư $G$ có thể tăng như $e^{\pi |z|^2}$, và đây là số mũ $\rho = 2$ mà @prop:uncp-phragmen-lindelof loại trừ. Ta cần thêm một bước.

Cho $\delta > 0$ và $G_\delta(z) = e^{i \delta z^2} G(z)$ trong góc phần tư thứ nhất. Tại $z = r e^{i\varphi}$ thừa số mới có môđun $e^{-\delta r^2 \sin 2\varphi} \le 1$, nên
$$ |G_\delta(r e^{i\varphi})| \le K \exp\!\big( r^2 \cos\varphi \, ( \pi \cos\varphi - 2\delta \sin\varphi ) \big) . $$
Chọn $\theta \in (0, \frac\pi2)$ với $\tan \theta \ge \frac{\pi}{2\delta}$. Với $\theta \le \varphi \le \frac\pi2$ số mũ nhiều nhất là $0$, nên $|G_\delta| \le K$ ở đó. Trong hình quạt $0 < \varphi < \theta$ ta có $|G_\delta| \le K$ trên cả hai tia, và $|G_\delta(z)| \le K e^{\pi |z|^2}$. Bây giờ $2 < \frac\pi\theta$, nên @prop:uncp-phragmen-lindelof áp dụng được và cho $|G_\delta| \le K$. Vậy $|G_\delta| \le K$ trên cả góc phần tư, và $\delta \to 0$ cho $|G| \le K$.

Các hàm $G(-z)$, $\overline{G(\bar z)}$ và $\overline{G(-\bar z)}$ là hàm nguyên và cũng thỏa mãn @eq:uncp-hardy-quotient. Vậy $|G| \le K$ trong cả bốn góc phần tư. Theo định lý Liouville (@thm:cif-liouville) $G$ là một hằng số $c$, và $\hat f(\xi) = c \, e^{-\pi \xi^2}$. Đây là biến đổi của $c \, e^{-\pi x^2}$, nên $f(x) = c \, e^{-\pi x^2}$ hầu khắp nơi (@cor:ftr-injective). Hủy phép co giãn cho $c \, e^{-\pi a x^2}$ với hàm ban đầu.

Phần 2. Cho $a' = \frac1b < a$. Khi đó $|f(x)| \le K e^{-\pi a' x^2}$ và $a' b = 1$, nên phần 1 cho $f(x) = c \, e^{-\pi a' x^2}$ hầu khắp nơi. Theo cận với $a$, $|c| \le K e^{-\pi (a - a') x^2}$ với hầu hết mọi $x$, nên $c = 0$.

Phần 3. Lấy $a'$ với $a < a' < \frac1b$. Với mỗi $n$ biến đổi của $x^n e^{-\pi a' x^2}$ là một đa thức nhân với $e^{-\pi \xi^2 / a'}$ (@prop:ftr-derivative). Vậy hàm và biến đổi của nó thỏa mãn @eq:uncp-hardy-bounds với một $K$ nào đó.
:::

Theo @eq:uncp-hardy-entire, $F$ có cấp nhiều nhất là $2$ (@def:ent-order), cấp của $e^{-\pi z^2}$ (@prop:ent-order-examples). Vậy độ tăng này không quyết định trường hợp $ab = 1$. Các cận trên cả hai trục mới quyết định.

::: check chk:uncp-hardy
1. Có một $f \ne 0$ với $|f(x)| \le e^{-4x^2}$ và $|\hat f(\xi)| \le e^{-4\xi^2}$ không?
2. Với những $\rho$ nào @prop:uncp-phragmen-lindelof áp dụng được trong nửa mặt phẳng trên?
3. Bước nào của chứng minh phần 1 thất bại nếu ta chỉ biết cận của $\hat f$ với $\xi \ge 0$?
:::
