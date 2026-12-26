---
title: "Tích phân đầu và định lý Poisson"
source: content/C8-classical-mechanics/08-canonical-transformations/03-cano-integrals.md
source_hash: "61cc9385"
translator: agent
reviewed_by: ""
---

Một tích phân đầu là một hàm không đổi dọc theo mỗi nghiệm. Móc tìm ra các tích phân đầu bằng đại số.

## Tốc độ biến thiên

::: proposition prop:cano-first-integral (Tốc độ biến thiên dọc theo một dòng) {lean="none: math3-lean chứng minh điều này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Cho $H$ và $f$ là các hàm trơn trên $\mathbb{R} \times N$, tức là các hàm của $(t, z)$. Dọc theo mỗi nghiệm $z(t)$ của các phương trình Hamilton ứng với $H$,
$$ \frac{d}{dt}f(t, z(t)) = \Bigl( \frac{\partial f}{\partial t} + \{f, H\} \Bigr)(t, z(t)) . $$ {#eq:cano-rate}
Ở đây móc được lấy tại một thời điểm cố định. Vậy $f$ không đổi dọc theo mọi nghiệm khi và chỉ khi $\partial f/\partial t + \{f, H\} = 0$. Nếu $f$ và $H$ không phụ thuộc $t$, thì $f$ là một [[first-integral|tích phân đầu]] của $X_H$ khi và chỉ khi $\{f, H\} = 0$.
:::

::: proof
Quy tắc dây chuyền cho $\partial f/\partial t + df(X_H)$, và $df(X_H) = \{f, H\}$ theo @eq:cano-bracket-derivative. Qua mỗi $(t, z)$ có một nghiệm, xác định ít nhất trong một thời gian ngắn. Vậy đạo hàm bằng $0$ dọc theo mọi nghiệm khi và chỉ khi vế phải bằng $0$ tại mọi điểm.
:::

Điều kiện $\{f, H\} = 0$ là đối xứng. Nếu $f$ là một tích phân đầu ứng với $H$, thì $H$ là một tích phân đầu ứng với $f$: dòng của $X_f$ giữ nguyên năng lượng. Đây là một dạng khác của mối liên hệ giữa đối xứng và tích phân đầu trong @thm:symn-noether.

::: theorem thm:cano-poisson-theorem (Định lý Poisson) {lean="none: math3-lean chứng minh điều này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Cho $f$ và $g$ không đổi dọc theo mọi nghiệm ứng với $H$, trong đó $f$, $g$ và $H$ có thể phụ thuộc $t$. Khi đó $\{f, g\}$ không đổi dọc theo mọi nghiệm.
:::

::: proof
Theo @prop:cano-first-integral, $\partial f/\partial t = -\{f, H\}$ và $\partial g/\partial t = -\{g, H\}$. Đạo hàm theo $t$ giao hoán với các đạo hàm trong @eq:cano-bracket-coordinates. Trong các tọa độ chính tắc, dùng @eq:cano-jacobi-derivation ở bước cuối,
$$ \frac{\partial}{\partial t}\{f, g\} = \Bigl\{ \frac{\partial f}{\partial t}, g \Bigr\} + \Bigl\{ f, \frac{\partial g}{\partial t} \Bigr\} = -\{\{f, H\}, g\} - \{f, \{g, H\}\} = -\{\{f, g\}, H\} . $$
Vậy $\{f, g\}$ thỏa mãn điều kiện của @prop:cano-first-integral. Trên một đa tạp không có sẵn các tọa độ chính tắc, chú ý rằng $X_{\partial f/\partial t} = \partial X_f/\partial t$, vì $\omega$ không phụ thuộc $t$. Vậy bước thứ nhất cũng đúng ở đó.
:::

Đây là **định lý Poisson**. Nó không hứa rằng $\{f, g\}$ là mới. Với một hạt tự do $H = \frac1{2m}p^2$, các hàm $p$ và $f = q - tp/m$ không đổi dọc theo các nghiệm. Móc của chúng là $\{f, p\} = 1$. Trong những trường hợp khác, móc là $0$ hoặc là một hàm của $f$ và $g$. Trường hợp tốt nhất là trường hợp tiếp theo.

## Mômen động lượng

Cho $N = \mathbb{R}^3 \times \mathbb{R}^3$ với $\omega = \sum dq^i \wedge dp_i$, và viết $\mathbf{q}$ và $\mathbf{p}$ cho hai vectơ. Mômen động lượng là $\mathbf{M} = \mathbf{q} \times \mathbf{p}$, với các thành phần $M_1 = q^2p_3 - q^3p_2$ và cứ thế theo thứ tự vòng. Cho $\varepsilon_{ijk}$ là $1$ hoặc $-1$ nếu $(i, j, k)$ là một hoán vị chẵn hoặc lẻ của $(1, 2, 3)$, và là $0$ nếu không.

::: proposition prop:cano-angular-brackets (Móc với mômen động lượng)
Với $i, j \in \{1, 2, 3\}$,
$$ \{M_i, q^j\} = \sum_k \varepsilon_{ijk}\,q^k , \qquad \{M_i, p_j\} = \sum_k \varepsilon_{ijk}\,p_k , \qquad \{M_i, M_j\} = \sum_k \varepsilon_{ijk}\,M_k . $$ {#eq:cano-angular}
Nếu $f$ là một hàm trơn của $\lvert\mathbf{q}\rvert^2$, $\lvert\mathbf{p}\rvert^2$ và $\mathbf{q} \cdot \mathbf{p}$, thì $\{M_i, f\} = 0$ với $i = 1, 2, 3$. Nói riêng $\{M_i, \lvert\mathbf{M}\rvert^2\} = 0$.
:::

::: lean prop:cano-angular-brackets
:::

Bạn chứng minh điều này trong @exr:cano-angular. Viết ra, $\{M_1, M_2\} = M_3$, $\{M_2, M_3\} = M_1$ và $\{M_3, M_1\} = M_2$.

::: example ex:cano-angular-point (Các móc tại một điểm)
Ta tính $\{M_1, M_2\}$ bằng @eq:cano-bracket-coordinates. Ta có $M_1 = q^2p_3 - q^3p_2$ và $M_2 = q^3p_1 - q^1p_3$. Cặp biến duy nhất mà cả hai cùng chứa là $q^3$ và $p_3$, nên
$$ \{M_1, M_2\} = \frac{\partial M_1}{\partial q^3}\frac{\partial M_2}{\partial p_3} - \frac{\partial M_1}{\partial p_3}\frac{\partial M_2}{\partial q^3} = (-p_2)(-q^1) - q^2p_1 = M_3 . $$
Tại $\mathbf{q} = (1, 2, 0)$ và $\mathbf{p} = (0, 1, 3)$ ta được $\mathbf{M} = (6, -3, 1)$, nên $\{M_1, M_2\} = 1$ ở đó. Tại điểm này, dòng của $M_1$ thay đổi $M_2$ với tốc độ $X_{M_1}M_2 = \{M_2, M_1\} = -1$.
:::

@fig:cano-angular cho thấy ý nghĩa. Dọc theo dòng của $M_3$, vectơ $\mathbf{M}$ có tốc độ $\{\mathbf{M}, M_3\} = (-M_2, M_1, 0) = \mathbf{e}_3 \times \mathbf{M}$. Vậy dòng này quay $\mathbf{M}$ quanh trục thứ ba, và $\lvert\mathbf{M}\rvert$ không thay đổi.

::: figure fig:cano-angular {fig=c8-cano-angular width=0.95}
(a) Các móc của các thành phần của $\mathbf{M}$. Móc của hai thành phần theo chiều một mũi tên là thành phần thứ ba, và ngược chiều mũi tên là trừ thành phần thứ ba. (b) Mặt cầu $\lvert\mathbf{M}\rvert^2 = 46$ với vectơ $\mathbf{M} = (6, -3, 1)$. Dòng của $M_3$ di chuyển $\mathbf{M}$ dọc theo đường tròn, theo hướng $\mathbf{e}_3 \times \mathbf{M} = (3, 6, 0)$.
:::

Theo định lý Poisson, trong không gian không có hệ nào mà đúng hai thành phần của $\mathbf{M}$ là các tích phân đầu. Nếu $M_1$ và $M_2$ là các tích phân đầu, thì $M_3 = \{M_1, M_2\}$ cũng vậy.

## Đại số của bài toán Kepler

Cho $H = \frac1{2m}\lvert\mathbf{p}\rvert^2 - k/\lvert\mathbf{q}\rvert$ với $m, k > 0$. Vectơ Runge-Lenz của @def:nwtn-runge-lenz là, với $\mathbf{x}' = \mathbf{p}/m$,
$$ \mathbf{A} = \frac1m\,\mathbf{p} \times \mathbf{M} - k\frac{\mathbf{q}}{\lvert\mathbf{q}\rvert} . $$ {#eq:cano-lenz}
Nó không đổi dọc theo mỗi chuyển động (@thm:nwtn-runge-lenz). Các elip ứng với $H < 0$. Trên tập mở $N_- = \{\mathbf{q} \ne \mathbf{0}, \; H < 0\}$ ta đặt
$$ \mathbf{D} = \sqrt{\frac{m}{-2H}}\;\mathbf{A} . $$ {#eq:cano-scaled-lenz}

::: proposition prop:cano-kepler-algebra (Các tích phân đầu của bài toán Kepler)
Trên $\{\mathbf{q} \ne \mathbf{0}\}$,
$$ \{M_i, A_j\} = \sum_k \varepsilon_{ijk}A_k , \qquad \{A_i, A_j\} = -\frac{2H}{m}\sum_k \varepsilon_{ijk}M_k . $$ {#eq:cano-lenz-brackets}
Trên $N_-$, sáu hàm $M_i$, $D_i$ là các tích phân đầu, chúng độc lập tuyến tính, và
$$ \{M_i, M_j\} = \sum_k \varepsilon_{ijk}M_k , \quad \{M_i, D_j\} = \sum_k \varepsilon_{ijk}D_k , \quad \{D_i, D_j\} = \sum_k \varepsilon_{ijk}M_k . $$ {#eq:cano-so4}
Bao tuyến tính của chúng là một đại số Lie với móc này, và nó đẳng cấu với đại số Lie $\mathfrak{so}(4)$ của các ma trận $4 \times 4$ phản đối xứng, tức là đại số Lie của $SO(4)$.
:::

::: lean prop:cano-kepler-algebra
:::

Bạn chứng minh điều này trong @exr:cano-kepler-algebra. Các phép quay của không gian chỉ giải thích $\mathbf{M}$. Ba tích phân đầu còn lại không có nguồn gốc đơn giản như vậy (@prop:symn-not-from-space), và vì thế người ta nói đến một đối xứng ẩn. Các tổ hợp $\mathbf{B}^\pm = \frac12(\mathbf{M} \pm \mathbf{D})$ tách đại số này ra: theo @eq:cano-so4
$$ \{B^\pm_i, B^\pm_j\} = \sum_k \varepsilon_{ijk}B^\pm_k , \qquad \{B^+_i, B^-_j\} = 0 . $$
Đây là hai bản sao của đại số của $\mathbf{M}$ giao hoán với nhau. Phát biểu này nói về các móc. Nó không nói rằng nhóm $SO(4)$ tác động lên toàn bộ $N_-$. Các quỹ đạo với $\mathbf{M} = \mathbf{0}$ chạy vào tâm trong một thời gian hữu hạn, nên dòng của $H$ không đầy đủ ở đó.

::: check chk:cano-integrals
1. Dùng các móc để chứng tỏ rằng $H = \frac1{2m}(p_1^2 + p_2^2) + U(q^1 - q^2)$ có tích phân đầu $p_1 + p_2$.
2. Với $H = \frac12(p_1^2 + p_2^2 + (q^1)^2 + (q^2)^2)$, cho $f = p_1p_2 + q^1q^2$ và $g = q^1p_2 - q^2p_1$. Chứng tỏ rằng cả hai là các tích phân đầu, và tính $\{f, g\}$.
3. Chứng tỏ rằng $\lvert\mathbf{D}\rvert^2 + \lvert\mathbf{M}\rvert^2 = mk^2/(-2H)$. Dùng $\lvert\mathbf{A}\rvert = ke$ và công thức cho $e$ trong @eq:nwtn-p-e.
:::
