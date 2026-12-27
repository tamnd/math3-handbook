---
title: "Nhóm cơ bản"
source: content/G5-algebraic-topology/02-fundamental-group/03-fgrp-group.md
source_hash: "5b9aa7b9"
translator: agent
reviewed_by: ""
---

Tích của hai vòng tại $x_0$ lại là một vòng tại $x_0$. Vậy các luật của @prop:fgrp-path-laws biến các lớp đường của các vòng tại một điểm thành một nhóm. Mục này định nghĩa nhóm đó, chứng minh rằng nó không phụ thuộc vào điểm gốc sai khác đẳng cấu, và tính nó cho các tập lồi.

## Nhóm các vòng

::: definition def:fgrp-fundamental-group (Nhóm cơ bản)
Cho $x_0 \in X$. **Nhóm cơ bản** $\pi_1(X, x_0)$ là tập các lớp đường $[f]$ của các vòng $f$ tại $x_0$, với phép nhân $[f] [g] = [f \cdot g]$.
:::

::: lean def:fgrp-fundamental-group
:::

::: theorem thm:fgrp-group (Nhóm cơ bản là một nhóm)
$\pi_1(X, x_0)$ là một nhóm. Phần tử đơn vị của nó là lớp của vòng hằng $c_{x_0}$, và nghịch đảo của $[f]$ là $[\bar{f}]$.
:::

::: proof
Phép nhân được định nghĩa tốt theo @lem:fgrp-product-classes, và $f \cdot g$ là một vòng tại $x_0$ khi $f$ và $g$ là các vòng tại $x_0$. Phần 1 của @prop:fgrp-path-laws cho luật kết hợp, phần 2 nói rằng $[c_{x_0}]$ là một phần tử đơn vị, và phần 3 nói rằng $[\bar{f}]$ là một nghịch đảo của $[f]$.
:::

::: lean thm:fgrp-group
:::

Các lũy thừa của một lớp vòng là các lớp của các vòng được chạy nhiều lần. Chẳng hạn $[\omega_1]^n = [\omega_n]$ trong $\pi_1(S^1, (1, 0))$ với $n \ge 1$, theo @exr:fgrp-power-degree. Nhóm này không nhất thiết abel. Chương 3 chứng minh rằng hình số tám có một nhóm trong đó hai đường tròn cho các lớp không giao hoán với nhau.

::: example ex:fgrp-convex (Các tập lồi)
Cho $C \subseteq \mathbb{R}^n$ lồi và $x_0 \in C$. Hai vòng bất kỳ tại $x_0$ đều đồng luân đường với nhau, nhờ đồng luân đường thẳng của @sec:fgrp-path-homotopy. Vậy $\pi_1(C, x_0)$ là nhóm tầm thường. Điều này đúng cho $\mathbb{R}^n$ và cho các đĩa $D^n$.
:::

## Đổi điểm gốc

Cho $h$ là một đường đi từ $x_0$ tới $x_1$. Một vòng $f$ tại $x_0$ cho vòng $\bar{h} \cdot f \cdot h$ tại $x_1$: đi ngược dọc $h$ về $x_0$, chạy $f$, rồi quay lại dọc $h$ (@fig:fgrp-basepoint). Theo phần 1 của @prop:fgrp-path-laws, các dấu ngoặc trong một tích của nhiều đường đi không làm thay đổi lớp, nên ta bỏ chúng đi.

::: figure fig:fgrp-basepoint {fig=g5-fgrp-basepoint width=0.7}
Phép đổi điểm gốc dọc theo một đường đi $h$ từ $x_0$ tới $x_1$. Một vòng $f$ tại $x_0$ đi quanh lỗ của một hình vành khăn. Vòng $\bar{h} \cdot f \cdot h$ tại $x_1$ chạy $\bar{h}$ từ $x_1$ tới $x_0$, rồi $f$, rồi $h$ quay về $x_1$. Nó được vẽ lệch sang một bên của $h$ một chút, để thấy được hai lần chạy dọc $h$.
:::

::: theorem thm:fgrp-basepoint (Đổi điểm gốc)
Cho $h$ là một đường đi từ $x_0$ tới $x_1$. Quy tắc
$$ \beta_h [f] = [\bar{h} \cdot f \cdot h] $$
là một đẳng cấu được định nghĩa tốt $\beta_h \colon \pi_1(X, x_0) \to \pi_1(X, x_1)$. Nó chỉ phụ thuộc vào lớp đường của $h$.
:::

::: proof
Theo @lem:fgrp-product-classes, lớp $[\bar{h} \cdot f \cdot h]$ chỉ phụ thuộc vào $[f]$ và $[h]$. Theo @prop:fgrp-path-laws,
$$ \beta_h [f] \, \beta_h [g] = [\bar{h} \cdot f \cdot h \cdot \bar{h} \cdot g \cdot h] = [\bar{h} \cdot f \cdot c_{x_0} \cdot g \cdot h] = [\bar{h} \cdot f \cdot g \cdot h] = \beta_h ([f] [g]) , $$
nên $\beta_h$ là một đồng cấu. Cũng các luật đó cho $\beta_{\bar{h}} \beta_h [f] = [h \cdot \bar{h} \cdot f \cdot h \cdot \bar{h}] = [f]$, và tương tự $\beta_h \beta_{\bar{h}}$ là ánh xạ đồng nhất của $\pi_1(X, x_1)$. Vậy $\beta_h$ là một đẳng cấu với nghịch đảo $\beta_{\bar{h}}$.
:::

::: lean thm:fgrp-basepoint
:::

**Phép đổi điểm gốc** là đẳng cấu $\beta_h$. Nếu $X$ liên thông đường, các nhóm $\pi_1(X, x_0)$ tại mọi điểm đều đẳng cấu với nhau, và ta thường viết $\pi_1(X)$ cho một nhóm bất kỳ trong số đó. Đẳng cấu này phụ thuộc vào lớp của $h$. Nếu $h'$ là một đường đi khác từ $x_0$ tới $x_1$ và $\gamma = [\bar{h} \cdot h']$, một lớp vòng tại $x_1$, thì $\beta_{h'}[f] = \gamma^{-1} \, \beta_h[f] \, \gamma$. Vậy $\beta_h$ và $\beta_{h'}$ sai khác nhau một phép liên hợp, phép này là ánh xạ đồng nhất khi nhóm là abel (@exr:fgrp-abelian-basepoint).

## Không gian đơn liên

::: definition def:fgrp-simply-connected (Không gian đơn liên)
Một **không gian đơn liên** là một không gian liên thông đường $X$ với $\pi_1(X, x_0)$ tầm thường tại một điểm $x_0$, và do đó, theo @thm:fgrp-basepoint, tại mọi điểm.
:::

::: lean def:fgrp-simply-connected
:::

Các tập lồi là đơn liên, theo @ex:fgrp-convex, và các tập hình sao cũng vậy (@exr:fgrp-star-shaped). Trong một không gian đơn liên, hai đường đi bất kỳ có cùng hai đầu đều đồng luân đường với nhau (@exr:fgrp-simply-connected-paths). Mục 2.4 chứng minh rằng mỗi không gian co rút được là đơn liên, và Mục 2.6 phát biểu rằng các mặt cầu $S^n$ với $n \ge 2$ cũng vậy. Đường tròn và xuyến thì không, như Mục 2.5 chứng minh.

Nhóm này chỉ thấy thành phần liên thông đường chứa điểm gốc. Cho $C$ là tập các điểm của $X$ được nối với $x_0$ bởi một đường đi. Một vòng tại $x_0$ có ảnh liên thông đường chứa $x_0$, nên ảnh đó nằm trong $C$. Điều tương tự đúng cho một đồng luân đường của các vòng như vậy, vì $I \times I$ liên thông đường. Vậy mỗi vòng tại $x_0$ nằm trong $C$, và một vòng co lại được trong $X$ thì co lại được trong $C$. Do đó phép nhúng $C$ cảm sinh một đẳng cấu từ $\pi_1(C, x_0)$ lên $\pi_1(X, x_0)$. Chẳng hạn, cho $X$ là hợp của một đường tròn và một điểm $y$ nằm ngoài nó. Khi đó $\pi_1(X, y)$ tầm thường, và Mục 2.5 chứng minh rằng $\pi_1(X, x_0) \cong \mathbb{Z}$ với $x_0$ trên đường tròn.

Mọi lớp đường của một không gian, giữa mọi cặp điểm, tạo thành một grupoit với phép nhân của @eq:fgrp-product, theo @prop:fgrp-path-laws. Nó được gọi là grupoit cơ bản của $X$, và F6 gặp nó như một ví dụ về grupoit. Nhóm $\pi_1(X, x_0)$ gồm các mũi tên của nó từ $x_0$ tới $x_0$, và $\beta_h$ là phép liên hợp bởi mũi tên $[h]$. Grupoit này giữ thông tin của mọi điểm gốc cùng một lúc, và Chương 3 dùng nó cho định lý van Kampen.

::: check chk:fgrp-group
1. $\pi_1(X, x_0)$ là gì khi $X$ là một điểm? Khi $X = \mathbb{R}^2 \setminus \{ (x, 0) : x \le 0 \}$?
2. Cho $h$ là đường đi hằng tại $x_0$. $\beta_h$ là gì?
3. Cho $X$ là hợp của hai đĩa đóng rời nhau trong mặt phẳng. $X$ có đơn liên không? $\pi_1(X, x_0)$ có tầm thường tại mỗi điểm không?
:::
