---
title: "Phép suy dẫn"
source: content/A9-lie-algebras/04-killing-form/07-kill-derivations.md
source_hash: "332e0a25"
translator: agent
reviewed_by: ""
---

Một phép suy dẫn của $L$ là một ánh xạ tuyến tính $D \colon L \to L$ với $D[x, y] = [Dx, y] + [x, Dy]$, và các phép suy dẫn tạo thành đại số Lie $\operatorname{Der} L \subseteq \mathfrak{gl}(L)$ (@prop:lalg-der-subalgebra). Mỗi $\operatorname{ad} x$ là một phép suy dẫn theo đồng nhất thức Jacobi, và đây là các phép suy dẫn trong. Ta giữ $k \subseteq \mathbb{C}$.

## Các phép suy dẫn trong tạo thành một iđêan

Với $D \in \operatorname{Der} L$ và $x, y \in L$,
$$ [D, \operatorname{ad} x](y) = D[x, y] - [x, Dy] = [Dx, y] . $$
Vậy
$$ [D, \operatorname{ad} x] = \operatorname{ad}(Dx), $$ {#eq:kill-der-ad}
và $\operatorname{ad} L$ là một iđêan của $\operatorname{Der} L$. Ánh xạ $x \mapsto \operatorname{ad} x$ là một đồng cấu lên $\operatorname{ad} L$ với hạt nhân $Z(L)$. Khi $L$ nửa đơn, $Z(L)$ là một iđêan abel và do đó nó bằng $0$. Khi đó $\operatorname{ad} L \cong L$.

::: theorem thm:kill-derivations-inner (Các phép suy dẫn của một đại số nửa đơn là trong)
Cho $L$ là một đại số Lie nửa đơn trên $k \subseteq \mathbb{C}$. Khi đó mọi phép suy dẫn của $L$ là $\operatorname{ad} x$ với đúng một $x \in L$. Vậy $\operatorname{Der} L = \operatorname{ad} L \cong L$.
:::

::: proof
Viết $D = \operatorname{Der} L$ và $A = \operatorname{ad} L$. Đại số $A$ đẳng cấu với $L$, nên nó nửa đơn, và dạng Killing $\kappa_A$ của nó không suy biến theo @thm:kill-cartan-semisimple. Vì $A$ là một iđêan của $D$, $\kappa_A$ là thu hẹp của $\kappa_D$ lên $A$ (@prop:kill-ideal-restriction).

Cho $A^{\perp}$ là không gian trực giao của $A$ trong $D$ đối với $\kappa_D$. Nó là hạt nhân của ánh xạ tuyến tính từ $D$ đến không gian đối ngẫu $A^{*}$ đưa $\delta$ đến phiếm hàm $\kappa_D(\delta, \cdot)$ trên $A$. Vậy $\dim A^{\perp} \ge \dim D - \dim A$. Một phần tử của $A \cap A^{\perp}$ nằm trong căn của $\kappa_A$, nên $A \cap A^{\perp} = 0$. Gộp lại, $D = A \oplus A^{\perp}$.

Cả $A$ và $A^{\perp}$ là các iđêan của $D$, cái thứ hai theo @prop:kill-perp-ideal. Vậy $[A^{\perp}, A] \subseteq A \cap A^{\perp} = 0$. Cho $\delta \in A^{\perp}$. Theo @eq:kill-der-ad, $\operatorname{ad}(\delta x) = [\delta, \operatorname{ad} x] = 0$ với mọi $x \in L$. Vì $\operatorname{ad}$ là đơn ánh, $\delta x = 0$ với mọi $x$, và $\delta = 0$. Vậy $A^{\perp} = 0$ và $D = A$. Do đó mỗi phép suy dẫn là $\operatorname{ad} x$ với một $x$ nào đó, và $x$ là duy nhất, vì $\operatorname{ad}$ là đơn ánh.
:::

::: lean thm:kill-derivations-inner
:::

@fig:kill-derivations cho thấy hai iđêan của chứng minh, và @exr:kill-derivations-inner cho một chứng minh thứ hai.

::: figure fig:kill-derivations {fig=a9-kill-derivations width=0.95}
Chứng minh của @thm:kill-derivations-inner. Ô lớn là $\operatorname{Der} L$, tách thành iđêan $\operatorname{ad} L$ và không gian trực giao của nó đối với dạng Killing của $\operatorname{Der} L$. Mọi $\delta$ trong không gian trực giao có $\operatorname{ad}(\delta x) = 0$ với mọi $x$, nên ô ấy có số chiều $0$.
:::

## Ví dụ

::: example ex:kill-der-sl3 (Hai đại số có số chiều 8 và 3)
Với $\mathfrak{sl}_3$ định lý cho $\dim \operatorname{Der} \mathfrak{sl}_3 = \dim \mathfrak{sl}_3 = 8$. @alg:lalg-derivations tìm ra cùng con số ấy bằng cách giải một hệ tuyến tính cho $64$ phần tử của $D$.

Với đại số Heisenberg có $[x, y] = z$, tâm là đường thẳng của $z$. Vậy các phép suy dẫn trong có số chiều $3 - 1 = 2$. Một phép suy dẫn $D$ đưa tâm vào chính nó, nên $Dz = cz$. Viết $Dx = a_{11}x + a_{21}y + b_1z$ và $Dy = a_{12}x + a_{22}y + b_2z$. Điều kiện duy nhất là $Dz = [Dx, y] + [x, Dy] = (a_{11} + a_{22})z$. Các cặp $(x, z)$ và $(y, z)$ cho $0 = 0$. Vậy sáu số $a_{ij}$, $b_i$ tự do, và $\dim \operatorname{Der} \mathfrak{n}_3 = 6$. Các phép suy dẫn trong là các phép suy dẫn với $a_{ij} = 0$ với mọi $i$ và $j$. Vậy $\operatorname{Der} \mathfrak{n}_3$ lớn hơn $\operatorname{ad} \mathfrak{n}_3$, và định lý cần đến giả thiết của nó.
:::

Mệnh đề đảo của định lý không đúng. Đại số với $[x, y] = y$ giải được, và mọi phép suy dẫn của nó là trong (@exr:lalg-der-two).

::: check chk:kill-derivations
1. Chứng minh rằng $D = \operatorname{ad} h$ trên $\mathfrak{sl}_2$ chéo hóa được, và tìm mọi phép suy dẫn của $\mathfrak{sl}_2$ là chéo trong cơ sở $e$, $h$, $f$.
2. Cho $L$ nửa đơn. Chứng minh rằng mọi phép suy dẫn của $L$ có vết $0$.
3. Tìm một phép suy dẫn của đại số abel $k^2$ không phải là trong.
:::
