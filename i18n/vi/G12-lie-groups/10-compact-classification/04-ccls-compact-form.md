---
title: "Các đẳng cấu và dạng thực compact"
source: content/G12-lie-groups/10-compact-classification/04-ccls-compact-form.md
source_hash: "a9a0f106"
translator: agent
reviewed_by: ""
---

Đại số Lie phức $\mathfrak{sl}(2, \mathbb{C})$ là phức hóa của $\mathfrak{su}(2)$, và cũng là phức hóa của $\mathfrak{sl}(2, \mathbb{R})$. Đại số thực thứ nhất ứng với một nhóm compact, đại số thứ hai thì không. Có phải mỗi đại số Lie phức nửa đơn đều đến từ một nhóm compact không? Có, theo @cor:ccls-compact-group trong Mục 10.6. Ở đây ta dựng dạng compact từ các nghiệm, bằng một ánh xạ đưa vectơ nghiệm của mỗi nghiệm đến vectơ nghiệm của nghiệm trái dấu, với dấu trừ. Để định nghĩa ánh xạ này, ta cần một định lý biến một đẳng cấu giữa các hệ nghiệm thành một đẳng cấu giữa các đại số.

Trong mục này, $L$ là một đại số Lie phức nửa đơn với một đại số con xuyến tối đại $H$, hệ nghiệm $\Phi$ và một cơ sở nghiệm $\{\alpha_1, \dots, \alpha_\ell\}$. Ta chọn $e_i \in L_{\alpha_i}$ và $f_i \in L_{-\alpha_i}$ với $[e_i, f_i] = h_i$, trong đó $h_i$ là [[coroot|đối nghiệm]] của $\alpha_i$ (@thm:rtsp-sl2-of-root).

## Định lý đẳng cấu

A9 phát biểu định lý tiếp theo và suy ra nó từ định lý của Serre, mà A9 không chứng minh (@thm:dynk-isomorphism). Ta cho một chứng minh không dùng định lý của Serre.

::: theorem thm:ccls-isomorphism (Định lý đẳng cấu) {lean="none: Mathlib có đại số Lie nửa đơn và hệ nghiệm, nhưng không có định lý đẳng cấu"}
Cho $L'$ là một đại số Lie phức nửa đơn thứ hai, với $H'$, $\Phi'$, và cho $\varphi \colon \Phi \to \Phi'$ là một đẳng cấu giữa các hệ nghiệm. Khi đó các $\alpha'_i = \varphi(\alpha_i)$ là một cơ sở nghiệm của $\Phi'$. Chọn $e'_i$, $f'_i$ và $h'_i$ cho nó theo cùng cách. Khi đó có đúng một đẳng cấu $g \colon L \to L'$ với $g(e_i) = e'_i$ và $g(f_i) = f'_i$ với mọi $i$. Nó thỏa mãn $g(h_i) = h'_i$, $g(H) = H'$ và $g(L_\beta) = L'_{\varphi(\beta)}$ với mỗi $\beta \in \Phi$.
:::

::: proof
Kế hoạch như sau. Các cặp $(e_i, e'_i)$ và $(f_i, f'_i)$ sinh ra một đại số con $D$ của $L \oplus L'$. Ta chứng minh rằng $D$ là đồ thị của một ánh xạ từ $L$ đến $L'$. Ánh xạ này là $g$.

*Tính duy nhất và phát biểu cuối.* Các $e_i$ và $f_i$ sinh ra $L$ (@prop:dynk-serre-hold), nên có nhiều nhất một $g$. Nó đưa $h_i = [e_i, f_i]$ đến $h'_i$. Các $h_i$ là một cơ sở của $H$, nên $g(H) = H'$. Với $x \in L_\beta$, ta được $[h'_i, g(x)] = \beta(h_i)g(x)$, và $\beta(h_i) = \varphi(\beta)(h'_i)$ vì $\varphi$ bảo toàn các số nguyên này. Vậy $g(x) \in L'_{\varphi(\beta)}$, và các không gian nghiệm có số chiều $1$.

*Sự tồn tại với $L$ đơn.* Khi đó $\Phi$ bất khả quy (@thm:rsys-simple-irreducible), nên $\Phi'$ cũng vậy, và $L'$ là đơn. Cho $\theta$ là nghiệm cao nhất của $\Phi$ (@prop:dynk-highest). Khi đó $\theta' = \varphi(\theta)$ là nghiệm cao nhất của $\Phi'$. Đặt $M = L \oplus L'$, và chọn hai vectơ $x \in L_\theta$ và $x' \in L'_{\theta'}$, cả hai khác $0$. Trong $M$, đặt
$$ \bar x = (x, x') , \quad \bar e_i = (e_i, e'_i) , \quad \bar f_i = (f_i, f'_i) , \quad \bar h_i = [\bar e_i, \bar f_i] = (h_i, h'_i) , $$
và cho $D$ là đại số con mà các $\bar e_i$ và $\bar f_i$ sinh ra. Trước hết ta chứng minh rằng $D \ne M$. Cho $V$ là không gian sinh bởi mọi phần tử
$$ y = \operatorname{ad}\bar f_{i_1} \cdots \operatorname{ad}\bar f_{i_k}\,\bar x , \qquad k \ge 0 . $$
Đại số $D$ đưa $V$ vào chính nó. Với các $\bar f_i$, điều này đúng theo định nghĩa. Phần tử $\bar h_j$ nhân $y$ với $(\theta - \alpha_{i_1} - \dots - \alpha_{i_k})(h_j)$, và thừa số này như nhau trong cả hai thành phần. Với các $\bar e_j$, ta dùng quy nạp theo $k$. Ta có $[\bar e_j, \bar x] = 0$, vì $\theta + \alpha_j$ không phải là nghiệm. Và $[\bar e_j, \bar f_i] = \delta_{ij}\bar h_i$, vì $\alpha_j - \alpha_i$ không phải là nghiệm với $i \ne j$. Vậy $[\bar e_j, [\bar f_i, y]] = \delta_{ij}[\bar h_i, y] + [\bar f_i, [\bar e_j, y]]$ nằm trong $V$ nếu $[\bar e_j, y]$ cũng nằm trong đó.

Với $k \ge 1$, đặt $\beta = \theta - \alpha_{i_1} - \dots - \alpha_{i_k} \ne \theta$. Nếu $\beta$ là một nghiệm thì $y$ nằm trong $L_\beta \oplus L'_{\varphi(\beta)}$. Nếu $\beta = 0$ thì $y$ nằm trong $H \oplus H'$. Trong mọi trường hợp khác, $y = 0$. Vậy $V$ chỉ giao mặt phẳng $L_\theta \oplus L'_{\theta'}$ theo đường thẳng của $\bar x$, và $V \ne M$. Nếu $D$ bằng $M$ thì $V$ là một iđêan của $M$. Các iđêan của $M$ là $0$, $L$, $L'$ và $M$ (@cor:kill-ideals). Nhưng $V \ne M$ chứa $\bar x$, mà phần tử này không nằm trong $L$ và cũng không nằm trong $L'$. Vậy $D \ne M$.

Các phép chiếu từ $D$ đến $L$ và đến $L'$ là toàn ánh, vì các ảnh chứa các phần tử sinh. Cho $y \in D \cap L$ và $z \in L$. Có một cặp $(z, z') \in D$, và $[(z, z'), y] = [z, y]$. Vậy $D \cap L$ là một iđêan của $L$. Nếu giao này bằng $L$ thì $D$ chứa $L$, và vì đại số con này chiếu toàn ánh lên $L'$, nó chứa cả $M$. Vậy $D \cap L = 0$, và theo cùng cách $D \cap L' = 0$. Vậy $D$ là đồ thị của một ánh xạ tuyến tính song ánh $g \colon L \to L'$. Vì $D$ là một đại số con, $g$ là một đẳng cấu giữa các đại số Lie.

*Sự tồn tại trong trường hợp tổng quát.* Cho $\Phi_1, \dots, \Phi_m$ là các thành phần bất khả quy của $\Phi$ (@prop:rsys-decomposition), và cho $L_j$ là không gian sinh bởi mọi $h_\beta$ và $L_\beta$ với $\beta \in \Phi_j$. Cho $\beta$ và $\gamma$ nằm trong các thành phần khác nhau. Khi đó $\gamma(h_\beta) = 0$. Ngoài ra $\beta + \gamma$ khác $0$ và không phải là nghiệm, vì nó không trực giao với $\beta$ và cũng không trực giao với $\gamma$, còn mỗi nghiệm chỉ nằm trong một thành phần. Vậy $[L_j, L_k] = 0$ với $j \ne k$. Nếu $\beta$ và $\gamma$ nằm trong $\Phi_j$ và $\beta + \gamma$ là một nghiệm thì nghiệm này nằm trong không gian sinh bởi $\Phi_j$, nên nó nằm trong $\Phi_j$. Vậy mỗi $L_j$ là một đại số con, và $L$ là tổng trực tiếp của các iđêan $L_j$. Mỗi $L_j$ là nửa đơn với hệ nghiệm bất khả quy $\Phi_j$, nên nó là đơn. Ánh xạ $\varphi$ đưa các thành phần của $\Phi$ đến các thành phần của $\Phi'$. Ta được $g$ từ các đẳng cấu của các thành phần đơn.
:::

## Dạng compact

::: definition def:ccls-compact-form (Dạng thực compact)
Cho $L$ là một đại số Lie phức hữu hạn chiều. Một **dạng thực compact** của $L$ là một [[real-form|dạng thực]] của $L$, đồng thời là một đại số Lie compact (@def:lhaa-compact-algebra).
:::

::: lean def:ccls-compact-form
:::

Vậy $\mathfrak{su}(n)$ là một dạng thực compact của $\mathfrak{sl}(n, \mathbb{C})$. Trên dạng này, ánh xạ $\sigma X = -X^*$ là ánh xạ đồng nhất. Trên $\mathfrak{sl}(n, \mathbb{C})$, ánh xạ này phản tuyến tính, nó là một tự đẳng cấu của đại số Lie thực, và nó đưa vectơ nghiệm $E_{jk}$ đến $-E_{kj}$. Ta tìm một ánh xạ như vậy trong trường hợp tổng quát.

::: theorem thm:ccls-compact-form (Dạng thực compact) {lean="none: Mathlib không có dạng thực compact của một đại số Lie phức nửa đơn"}
Cho $L$ là một đại số Lie phức nửa đơn với $H$, $\Phi$ và $e_i, f_i, h_i$ như trên, và với dạng Killing $\kappa$.

1. Có đúng một ánh xạ phản tuyến tính $\sigma \colon L \to L$ với $\sigma[x, y] = [\sigma x, \sigma y]$ với mọi $x, y$ và
$$ \sigma(e_i) = -f_i , \qquad \sigma(f_i) = -e_i \qquad \text{với } i = 1, \dots, \ell . $$ {#eq:ccls-sigma}
   Nó thỏa mãn $\sigma^2 = 1$, $\sigma(h_i) = -h_i$ và $\sigma(L_\beta) = L_{-\beta}$ với $\beta \in \Phi$.
2. Ánh xạ $(x, y) \mapsto -\kappa(x, \sigma y)$ là một dạng Hermite xác định dương trên $L$.
3. Tập $\mathfrak{u} = \{x \in L : \sigma x = x\}$ là một dạng thực compact của $L$, và dạng Killing của nó xác định âm. Không gian sinh thực $\mathfrak{t}$ của $ih_1, \dots, ih_\ell$ là một đại số con abel tối đại của $\mathfrak{u}$, và $\mathfrak{t} \oplus i\mathfrak{t} = H$.
:::

::: proof
Kế hoạch như sau. Phần 1 là định lý đẳng cấu cho $L$ và liên hợp phức của nó. Trong phần 2, ta kiểm tra dấu trên $H$ và trên các $e_i$, rồi chuyển nó đến mọi không gian nghiệm bằng các tự đẳng cấu giao hoán với $\sigma$. Phần 3 suy ra từ đó.

*Phần 1.* Cho $\overline L$ là đại số Lie thực $L$ với phép nhân mới với các vô hướng $c \cdot x = \bar cx$. Nó là một đại số Lie phức nửa đơn với đại số con xuyến tối đại $H$. Với $x \in L_\beta$ và $h \in H$, ta có $[h, x] = \beta(h)x = \overline{\beta(h)} \cdot x$. Vậy các nghiệm của $\overline L$ là các hàm $\bar\beta$ có các giá trị $\overline{\beta(h)}$, với cùng các không gian nghiệm và cùng các đối nghiệm. Ở đây $\bar\beta(h_\gamma) = \beta(h_\gamma)$, vì đây là một số nguyên. Vậy $\beta \mapsto -\bar\beta$ là một đẳng cấu từ $\Phi$ đến hệ nghiệm của $\overline L$. Với nghiệm $-\bar\alpha_i$, ta có thể chọn các vectơ nghiệm $e'_i = -f_i$ và $f'_i = -e_i$, vì $[e'_i, f'_i] = [f_i, e_i] = -h_i$ là đối nghiệm của nó. Theo @thm:ccls-isomorphism, có đúng một đẳng cấu $L \to \overline L$ với $e_i \mapsto -f_i$ và $f_i \mapsto -e_i$. Đó là $\sigma$. Nó đưa $h_i$ đến $-h_i$ và $L_\beta$ đến $L_{-\beta}$. Ánh xạ $\sigma^2$ là một tự đẳng cấu tuyến tính phức giữ cố định mọi $e_i$ và $f_i$, và các phần tử này sinh ra $L$. Vậy $\sigma^2 = 1$.

*Phần 2.* Vì $\operatorname{ad}(\sigma x) = \sigma\operatorname{ad}(x)\sigma^{-1}$ và $\sigma$ phản tuyến tính, ta có $\kappa(\sigma x, \sigma y) = \overline{\kappa(x, y)}$. Vậy $(x, y) = -\kappa(x, \sigma y)$ là một dạng Hermite. Các không gian $H$ và $L_\beta$ với $\beta \in \Phi$ đôi một trực giao với nhau đối với dạng này, theo $\sigma(L_\beta) = L_{-\beta}$ và @prop:rtsp-orthogonality. Vậy ta có thể kiểm tra từng không gian.

Với $x \in H$ và $\beta \in \Phi$, ta có $\beta(\sigma x) = -\overline{\beta(x)}$, vì $\beta(h_i)$ là số thực. Theo @prop:rtsp-form-sum, ta có $-\kappa(x, \sigma x) = \sum_{\beta \in \Phi}|\beta(x)|^2$. Tổng này dương với $x \ne 0$, vì các nghiệm sinh ra $H^*$. Với vectơ nghiệm $e_i$, ta được $-\kappa(e_i, \sigma e_i) = \kappa(e_i, f_i) = \tfrac{1}{2}\kappa([h_i, e_i], f_i) = \tfrac{1}{2}\kappa(h_i, [e_i, f_i]) = \tfrac{1}{2}\kappa(h_i, h_i) > 0$.

Bây giờ đặt $\tau_i = \exp(\operatorname{ad}e_i)\exp(-\operatorname{ad}f_i)\exp(\operatorname{ad}e_i)$. Đây là một tự đẳng cấu của $L$. Trên không gian sinh bởi $e_i, h_i, f_i$, vốn là một bản sao của $\mathfrak{sl}(2, \mathbb{C})$, nó là phép liên hợp với ma trận
$$ \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ -1 & 1 \end{pmatrix}\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} . $$
Vậy $\tau_ie_i = -f_i$, $\tau_if_i = -e_i$ và $\tau_ih_i = -h_i$. Nếu $h \in H$ có $\alpha_i(h) = 0$ thì $h$ giao hoán với $e_i$ và $f_i$, và $\tau_ih = h$. Vậy $\tau_i$ tác động trên $H$ như phép phản xạ của $\alpha_i$, và $\tau_i(L_\beta) = L_{s_i\beta}$. Từ $\tau_i = \tau_i\tau_i\tau_i^{-1}$, ta được đẳng thức thứ nhất trong
$$ \tau_i = \exp(-\operatorname{ad}f_i)\exp(\operatorname{ad}e_i)\exp(-\operatorname{ad}f_i) = \sigma\tau_i\sigma^{-1} , $$
và đẳng thức thứ hai là @eq:ccls-sigma. Vậy $\tau_i$ giao hoán với $\sigma$. Nó bảo toàn $\kappa$, nên nó bảo toàn dạng $(x, y)$. Mỗi nghiệm là $w\alpha_i$ với một tích $w$ của các phép phản xạ $s_j$ (@thm:wgrp-generated). Vậy một tích của các ánh xạ $\tau_j$ đưa $L_{\alpha_i}$ lên $L_\beta$, và dạng này cũng dương trên $L_\beta$.

*Phần 3.* Vì $\sigma$ phản tuyến tính với $\sigma^2 = 1$, mỗi $x$ là tổng của $\tfrac{1}{2}(x + \sigma x) \in \mathfrak{u}$ và $\tfrac{1}{2}(x - \sigma x) \in i\mathfrak{u}$. Vậy $\mathfrak{u}$ là một dạng thực, và dạng Killing của nó là thu hẹp của $\kappa$. Với $x \ne 0$ trong $\mathfrak{u}$, ta có $\kappa(x, x) = \kappa(x, \sigma x) < 0$. Vậy $-\kappa$ là một tích vô hướng bất biến, và $\mathfrak{u}$ là một đại số Lie compact. Tiếp theo, $\sigma(ih_i) = -i\sigma(h_i) = ih_i$, nên $\mathfrak{t} \subseteq \mathfrak{u}$ và $\mathfrak{t} \oplus i\mathfrak{t} = H$. Một phần tử của $\mathfrak{u}$ giao hoán với $\mathfrak{t}$ thì nằm trong $C_L(H) = H$ (@thm:rtsp-centralizer), và $H \cap \mathfrak{u} = \mathfrak{t}$.
:::

Trường hợp $\mathfrak{sl}(3, \mathbb{C})$ có trong @fig:ccls-compact-form.

::: figure fig:ccls-compact-form {fig=g12-ccls-compact-form width=0.9}
Ánh xạ $\sigma$ trên các nghiệm của $\mathfrak{sl}(3, \mathbb{C})$. Nó đổi chỗ các không gian nghiệm của $\beta$ và $-\beta$. Với mỗi cặp nghiệm, dạng compact chứa một mặt phẳng thực, sinh bởi $x_\beta + \sigma x_\beta$ và $i(x_\beta - \sigma x_\beta)$. Ba mặt phẳng này và mặt phẳng $\mathfrak{t}$ cho $\dim\mathfrak{su}(3) = 8$.
:::

::: example ex:ccls-sl3 (Dạng Hermite trên $\mathfrak{sl}(3, \mathbb{C})$)
Lấy $e_1 = E_{12}$, $e_2 = E_{23}$, $f_1 = E_{21}$ và $f_2 = E_{32}$. Ánh xạ $x \mapsto -x^*$ thỏa mãn @eq:ccls-sigma, nên nó là $\sigma$, và $\mathfrak{u} = \mathfrak{su}(3)$. Với nghiệm dương thứ ba, ta có $E_{13} = [e_1, e_2]$ và $\sigma E_{13} = [f_1, f_2] = E_{21}E_{32} - E_{32}E_{21} = -E_{31}$. Dạng Killing là $\kappa(x, y) = 6\operatorname{tr}(xy)$ (@prop:kill-sl-n). Vậy $-\kappa(E_{13}, \sigma E_{13}) = 6\operatorname{tr}(E_{13}E_{31}) = 6 > 0$.
:::

::: pitfall pit:ccls-signs (Các dấu là quan trọng)
Cũng có một tự đẳng cấu phản tuyến tính với $e_i \mapsto f_i$ và $f_i \mapsto e_i$. Với $\mathfrak{sl}(2, \mathbb{C})$, đại số các điểm bất động của nó có cơ sở $e + f$, $i(e - f)$ và $ih$. Ở đây $\operatorname{tr}\big((e + f)^2\big) = 2 > 0$, nên dạng Killing không xác định âm. Dạng thực này đẳng cấu với $\mathfrak{sl}(2, \mathbb{R})$ và không đẳng cấu với $\mathfrak{su}(2)$.
:::

Dạng $\mathfrak{u}$ phụ thuộc vào cách chọn $H$ và các $e_i$. Chương 11 chứng minh rằng hai dạng thực compact của $L$ luôn chỉ khác nhau một tự đẳng cấu trong của $L$. Ở đây ta không cần điều này.

::: check chk:ccls-compact-form
1. Trong chứng minh của @thm:ccls-isomorphism, ta dùng giả thiết $L$ là đơn ở đâu?
2. Hãy nêu một cơ sở của dạng thực compact của $\mathfrak{sl}(2, \mathbb{C})$ theo $e, f, h$.
3. Số $\dim_{\mathbb{R}}\mathfrak{u}$ là bao nhiêu nếu $L$ có kiểu $G_2$?
:::
