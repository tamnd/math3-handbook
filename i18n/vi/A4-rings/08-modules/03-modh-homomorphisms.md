---
title: Đồng cấu
source: content/A4-rings/08-modules/03-modh-homomorphisms.md
source_hash: "cdcc330f"
translator: agent
reviewed_by: ""
---

## Môđun các đồng cấu

Cho $M$ và $N$ là các $R$-môđun. Viết $\operatorname{Hom}_R(M, N)$ cho tập các đồng cấu $M \to N$. Với các ánh xạ tuyến tính giữa các không gian vectơ, A1 cộng hai ánh xạ và nhân một ánh xạ với một vô hướng, và nhận được một không gian vectơ. Điều tương tự đúng trên một vành giao hoán.

::: proposition prop:modh-hom-module (Các đồng cấu tạo thành một môđun)
Với $\varphi, \psi \in \operatorname{Hom}_R(M, N)$ và $r \in R$, đặt $(\varphi + \psi)(m) = \varphi(m) + \psi(m)$ và $(r\varphi)(m) = r\varphi(m)$. Với các phép toán này $\operatorname{Hom}_R(M, N)$ là một $R$-môđun.
:::

::: proof
Tổng $\varphi + \psi$ là một đồng cấu, bằng một phép kiểm tra ngắn. Với $r\varphi$, phép kiểm tra dùng việc $R$ giao hoán:
$$ (r\varphi)(sm) = r\varphi(sm) = r(s\varphi(m)) = (rs)\varphi(m) = (sr)\varphi(m) = s\big((r\varphi)(m)\big) . $$
Các tiên đề môđun đúng trong $\operatorname{Hom}_R(M, N)$, vì chúng đúng trong $N$ tại mỗi điểm $m$.
:::

::: lean prop:modh-hom-module
:::

::: pitfall pit:modh-noncommutative (Các vô hướng phải giao hoán)
Trên một vành không giao hoán, $m \mapsto r\varphi(m)$ không nhất thiết là một đồng cấu. Với vành ma trận $R = M_2(\mathbb{R})$ tác động lên $M = \mathbb{R}^2$, ánh xạ đồng nhất là một đồng cấu, nhưng $m \mapsto rm$ không phải đồng cấu trừ khi $r$ giao hoán với mọi ma trận. Vậy trên một vành như vậy $\operatorname{Hom}_R(M, N)$ chỉ là một nhóm abel. Cuốn sách này giữ $R$ giao hoán.
:::

Một đồng cấu đi ra từ $R$ được cố định bởi một giá trị. Nếu $\varphi: R \to M$ là một đồng cấu, thì $\varphi(r) = \varphi(r \cdot 1) = r\varphi(1)$. Ngược lại, với mỗi $m \in M$ ánh xạ $r \mapsto rm$ là một đồng cấu. Điều này chứng minh mệnh đề sau.

::: proposition prop:modh-hom-from-r (Ánh xạ đi ra từ vành)
Ánh xạ $\operatorname{Hom}_R(R, M) \to M$, $\varphi \mapsto \varphi(1)$, là một đẳng cấu $R$-môđun.
:::

::: lean prop:modh-hom-from-r
:::

## Hạt nhân, ảnh và đối hạt nhân

Hạt nhân và ảnh của một đồng cấu $\varphi: M \to N$ là các môđun con (@prop:modh-kernel-image). Hạt nhân đo $\varphi$ cách đơn ánh bao xa. *Đối hạt nhân* $\operatorname{coker}\varphi = N / \operatorname{im}\varphi$ đo nó cách toàn ánh bao xa: $\varphi$ là toàn ánh khi và chỉ khi $\operatorname{coker}\varphi = 0$.

::: example ex:modh-kernels (Hạt nhân và đối hạt nhân trên số nguyên)
1. Phép nhân với $n \geq 1$ trên $\mathbb{Z}$ có hạt nhân $0$, ảnh $n\mathbb{Z}$ và đối hạt nhân $\mathbb{Z}/n$. Nó là đơn ánh, nhưng không toàn ánh khi $n \geq 2$.
2. Phép nhân với $4$ trên $\mathbb{Z}/12$ có hạt nhân $\{0, 3, 6, 9\}$ và ảnh $\{0, 4, 8\}$. Đối hạt nhân là $(\mathbb{Z}/12)/\{0, 4, 8\} \cong \mathbb{Z}/4$. Định lý đẳng cấu thứ nhất khớp các cấp: $12 / 4 = 3$.
3. Ánh xạ $\varphi: \mathbb{Z}^2 \to \mathbb{Z}^2$ cho bởi ma trận $\begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$ là đơn ánh, vì định thức $6$ khác không. Ảnh của nó là môđun con $N$ của @fig:modh-z-module, và đối hạt nhân của nó là $\mathbb{Z}^2/N \cong \mathbb{Z}/6$ (@ex:modh-quotient).
:::

## Đồng cấu giữa các nhóm cyclic

Trên $\mathbb{Z}$, môđun $\operatorname{Hom}_{\mathbb{Z}}(M, N)$ có thể nhỏ hơn nhiều so với trong đại số tuyến tính. Chẳng hạn, không có đồng cấu khác không nào $\mathbb{Z}/n \to \mathbb{Z}$: một phần tử $a$ với $na = 0$ trong $\mathbb{Z}$ là $0$.

::: proposition prop:modh-hom-cyclic (Ánh xạ giữa các nhóm cyclic)
Cho $m, n \geq 1$ và $d = \gcd(m, n)$. Khi đó $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/m, \mathbb{Z}/n) \cong \mathbb{Z}/d$. Có $d$ đồng cấu, là $\varphi_k(x) = k \tfrac{n}{d} x$ với $k = 0, 1, \dots, d - 1$.
:::

::: proof
Một đồng cấu $\varphi: \mathbb{Z}/m \to \mathbb{Z}/n$ được cố định bởi $a = \varphi(1)$, vì $\varphi(x) = x\varphi(1)$. Giá trị $a$ phải có $ma = \varphi(m \cdot 1) = \varphi(0) = 0$ trong $\mathbb{Z}/n$. Ngược lại, nếu $ma = 0$ trong $\mathbb{Z}/n$, thì $x \mapsto xa$ được xác định tốt trên $\mathbb{Z}/m$: nếu $x \equiv x'$ modulo $m$, thì $x - x'$ là một bội của $m$, nên $xa = x'a$. Vậy $\varphi \mapsto \varphi(1)$ là một đẳng cấu từ $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/m, \mathbb{Z}/n)$ lên môđun con $\{a \in \mathbb{Z}/n : ma = 0\}$.

Viết $m = dm'$ và $n = dn'$ với $\gcd(m', n') = 1$. Khi đó $n \mid ma$ khi và chỉ khi $n' \mid m'a$, tức là khi $n' \mid a$, theo bổ đề Euclid. Vậy môđun con là $\{0, n', 2n', \dots, (d - 1)n'\}$, nhóm con cyclic sinh bởi $n'$. Nó có $d$ phần tử, nên nó đẳng cấu với $\mathbb{Z}/d$.
:::

::: example ex:modh-hom-z4-z6 (Từ số nguyên modulo 4 đến số nguyên modulo 6)
Ở đây $d = \gcd(4, 6) = 2$ và $n' = 3$. Có hai đồng cấu $\mathbb{Z}/4 \to \mathbb{Z}/6$: ánh xạ không, và $\varphi(x) = 3x$, biến $0, 1, 2, 3$ thành $0, 3, 0, 3$. Ánh xạ $x \mapsto x$ không phải đồng cấu: nó sẽ biến $4 = 0$ thành $4 \neq 0$. @fig:modh-hom-zm-zn vẽ hai ánh xạ.
:::

::: figure fig:modh-hom-zm-zn {fig=a4-modh-hom-zm-zn width=0.8}
Hai đồng cấu từ $\mathbb{Z}/4$ đến $\mathbb{Z}/6$, với các phần tử của mỗi nhóm trên một đường tròn. Trái: ánh xạ không biến mọi phần tử thành $0$. Phải: ánh xạ $x \mapsto 3x$ biến $0$ và $2$ thành $0$, và $1$ và $3$ thành $3$.
:::

Chứng minh cho nhiều hơn một chút. Với một iđêan $I$ của $R$ và một $R$-môđun $M$, một đồng cấu $R/I \to M$ được cố định bởi ảnh $a$ của $1 + I$, và $a$ có thể là bất kỳ phần tử nào với $ra = 0$ với mọi $r \in I$. @exr:modh-hom-zm-zn tính một vài môđun như vậy.

::: check chk:modh-homomorphisms
1. Có bao nhiêu đồng cấu từ $\mathbb{Z}/12$ đến $\mathbb{Z}/18$? Liệt kê các giá trị của chúng tại $1$.
2. Tìm hạt nhân, ảnh và đối hạt nhân của phép nhân với $6$ trên $\mathbb{Z}/9$.
3. Ánh xạ $\mathbb{Z}/3 \to \mathbb{Z}/6$, $x \mapsto 2x$, có phải một đồng cấu không? $x \mapsto x$ thì sao?
:::
