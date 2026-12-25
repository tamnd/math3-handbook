---
title: "Dạng vết và tính bất biến"
source: content/A9-lie-algebras/04-killing-form/02-kill-trace-forms.md
source_hash: "5886404f"
translator: agent
reviewed_by: ""
---

Trong mục này $k$ là một trường bất kỳ. Một môđun $V$ trên một đại số Lie $L$ được cho bởi một đồng cấu $\rho \colon L \to \mathfrak{gl}(V)$, và ta viết $x_V$ cho ánh xạ $\rho(x)$.

## Dạng vết của một môđun

::: definition def:kill-trace-form (Dạng vết)
Cho $V$ là một môđun trên một đại số Lie $L$. Khi đó **dạng vết** của $V$ là dạng song tuyến tính (@def:form-bilinear) trên $L$ với
$$ \beta_V(x, y) = \operatorname{tr}(x_V y_V) . $$
:::

::: lean def:kill-trace-form
:::

Nó đối xứng, vì $\operatorname{tr}(ab) = \operatorname{tr}(ba)$. Với một đại số các ma trận $L \subseteq \mathfrak{gl}_n$ và môđun tự nhiên $k^n$, nó là $\operatorname{tr}(xy)$.

::: definition def:kill-killing-form (Dạng Killing)
Theo định nghĩa, **dạng Killing** của một đại số Lie $L$ là dạng vết của môđun phụ hợp:
$$ \kappa(x, y) = \operatorname{tr}(\operatorname{ad} x \operatorname{ad} y) \qquad (x, y \in L) . $$
Ta viết $\kappa_L$ khi có nhiều hơn một đại số Lie.
:::

::: lean def:kill-killing-form
:::

## Tính bất biến

::: definition def:kill-invariant (Dạng song tuyến bất biến)
Một dạng song tuyến tính $(\ ,\ )$ trên một đại số Lie $L$ là một **dạng song tuyến bất biến** khi
$$ ([x, y], z) = (x, [y, z]) \qquad \text{với mọi } x, y, z \in L . $$
:::

::: lean def:kill-invariant
:::

Viết $[x, y] = -[y, x]$ ở vế trái. Khi đó quy tắc trở thành
$$ (\operatorname{ad} y \, x, z) + (x, \operatorname{ad} y \, z) = 0 . $$ {#eq:kill-skew}
Vậy dạng là bất biến khi và chỉ khi mọi ánh xạ $\operatorname{ad} y$ là phản đối xứng đối với nó. Trên $\mathbb{R}^3$ với tích có hướng, tích vô hướng là bất biến: quy tắc là $(u \times v) \cdot w = u \cdot (v \times w)$, và cả hai vế là định thức của $u$, $v$, $w$.

::: proposition prop:kill-invariant (Dạng vết là bất biến)
Với mọi môđun $V$ trên $L$, dạng vết $\beta_V$ là một dạng song tuyến bất biến và đối xứng. Nói riêng dạng Killing là bất biến.
:::

::: proof
Viết $a = x_V$, $b = y_V$ và $c = z_V$. Vì $\rho$ là một đồng cấu, $[x, y]_V = ab - ba$ và $[y, z]_V = bc - cb$. Vậy
$$ \beta_V([x, y], z) = \operatorname{tr}(abc) - \operatorname{tr}(bac), \qquad \beta_V(x, [y, z]) = \operatorname{tr}(abc) - \operatorname{tr}(acb) . $$
Chuyển thừa số $b$ từ đầu của $bac$ xuống cuối: $\operatorname{tr}(bac) = \operatorname{tr}(acb)$. Vậy hai vế bằng nhau. Tính đối xứng đã được chỉ ra ở trên.
:::

::: lean prop:kill-invariant
:::

Tính bất biến tìm ra các giá trị của $\kappa$ mà không cần vết. Trên $\mathfrak{sl}_2$ trong đặc số $0$, @eq:kill-skew với $y = h$ cho $4\kappa(e, e) = 0$. Ngoài ra $\kappa(h, h) = \kappa([e, f], h) = \kappa(e, [f, h]) = 2\kappa(e, f)$. @exr:kill-invariant tìm mọi dạng bất biến trên $\mathfrak{sl}_2$ theo cách này.

## Không gian trực giao của một iđêan

Cho $(\ ,\ )$ là một dạng song tuyến tính đối xứng trên $L$. Với một không gian con $U$ của $L$ ta viết
$$ U^{\perp} = \{x \in L : (x, u) = 0 \text{ với mọi } u \in U\} . $$
Nó là một không gian con, và $L^{\perp}$ là căn của dạng. Với $\kappa$ ta viết $\operatorname{rad} \kappa$ cho $L^{\perp}$. Đừng nhầm nó với $\operatorname{Rad} L$, iđêan giải được lớn nhất.

::: proposition prop:kill-perp-ideal (Không gian trực giao của một iđêan)
Cho $(\ ,\ )$ là một dạng song tuyến bất biến và đối xứng trên $L$, và cho $I$ là một iđêan của $L$. Khi đó $I^{\perp}$ là một iđêan của $L$. Nói riêng căn của dạng là một iđêan.
:::

::: proof
Cho $x \in I^{\perp}$, $y \in L$ và $u \in I$. Khi đó $([x, y], u) = (x, [y, u]) = 0$, vì $[y, u] \in I$. Vậy $[x, y] \in I^{\perp}$. Với $I = L$ đây là khẳng định về căn.
:::

::: lean prop:kill-perp-ideal
:::

Một iđêan có thể cắt không gian trực giao của nó: với $\kappa$ trên $\mathfrak{b}_2$, iđêan $I = \operatorname{rad} \kappa$ có $I^{\perp} = \mathfrak{b}_2$. @fig:kill-perp cho thấy một iđêan của $\mathfrak{gl}_2$ không cắt không gian trực giao của nó.

::: figure fig:kill-perp {fig=a9-kill-perp width=0.5}
Dạng bất biến $\operatorname{tr}(xy)$ trên các ma trận chéo $\operatorname{diag}(a, b)$ trong $\mathfrak{gl}_2$ trên $\mathbb{R}$, vẽ thành mặt phẳng với các tọa độ $a$ và $b$. Đường thẳng $a = b$ là iđêan $\mathbb{R}I$. Đường thẳng $a + b = 0$ là phần chéo của $(\mathbb{R}I)^{\perp} = \mathfrak{sl}_2$, và nó chứa $h$. Các điểm được đánh dấu là $I$ và $h$.
:::

## Thu hẹp lên một iđêan

::: proposition prop:kill-ideal-restriction (Dạng Killing của một iđêan)
Cho $I$ là một iđêan của $L$. Khi đó $\kappa_I(x, y) = \kappa_L(x, y)$ với mọi $x, y \in I$.
:::

::: proof
Lấy một cơ sở của $I$ và mở rộng nó thành một cơ sở của $L$. Với $x, y \in I$, ánh xạ $\varphi = \operatorname{ad}_L x \operatorname{ad}_L y$ đưa $L$ vào $I$, vì $[x, L] \subseteq I$. Vậy ma trận của $\varphi$ có các hàng bằng không bên dưới các hàng của $I$, và vết của nó là vết của thu hẹp $\varphi|_I$. Thu hẹp ấy là $\operatorname{ad}_I x \operatorname{ad}_I y$, có vết là $\kappa_I(x, y)$.
:::

::: lean prop:kill-ideal-restriction
:::

::: pitfall
Mệnh đề này không đúng cho một đại số con không phải là iđêan. Trong $\mathfrak{sl}_2$ cho $B$ là không gian sinh bởi $h$ và $e$. Trên $B$ ánh xạ $\operatorname{ad} h$ có các trị riêng $0$ và $2$, nên $\kappa_B(h, h) = 4$. Nhưng $\kappa(h, h) = 8$ trên $\mathfrak{sl}_2$, vì $f$ thêm trị riêng $-2$.
:::

::: check chk:kill-trace-forms
1. Cho $V$ là một môđun có số chiều $1$ trên $L$. Chứng minh rằng $\beta_V$ triệt tiêu khi một trong hai biến của nó nằm trong $[L, L]$.
2. Chứng minh rằng tâm $Z(L)$ nằm trong $\operatorname{rad} \kappa$.
3. Có phải mọi không gian con chứa $[L, L]$ là một iđêan không? Dùng điều này để cho một iđêan của $\mathfrak{b}_2$ có số chiều $2$ khác với $\operatorname{rad} \kappa$.
:::
