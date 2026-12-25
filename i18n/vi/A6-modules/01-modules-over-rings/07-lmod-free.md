---
title: Môđun tự do và số cơ sở bất biến
source: content/A6-modules/01-modules-over-rings/07-lmod-free.md
source_hash: "390a640b"
translator: agent
reviewed_by: ""
---

A4 đã định nghĩa môđun tự do và chứng minh rằng trên một vành giao hoán, mọi cơ sở của một môđun tự do có cùng số phần tử (@thm:modh-rank). Định nghĩa cơ sở dùng được trên mọi vành. Định lý thì không: mục này tìm ra một vành $R$ với $R \cong R^2$.

## Cơ sở và ma trận

Một cơ sở của một $R$-môđun trái $M$ là một họ $(b_j)$ sao cho mỗi $m \in M$ bằng $\sum r_jb_j$ với đúng một họ $(r_j)$ gồm các phần tử của $R$, trong đó chỉ hữu hạn phần tử khác không. Một [[free-module|môđun tự do]] là một môđun có một cơ sở, và $R^n$, với cơ sở chính tắc $e_1, \dots, e_n$, là tự do. Như trong A4, một đồng cấu đi ra từ một môđun tự do có thể gửi cơ sở đi bất kỳ đâu (@thm:modh-free-universal); chứng minh không dùng tính giao hoán.

Ta viết các phần tử của $R^n$ thành hàng và cho ma trận tác động bên phải, như trong chứng minh của @thm:lmod-end-free. Khi đó một đồng cấu $R^m \to R^n$ là $u \mapsto uA$ với một ma trận $A$ cỡ $m \times n$ trên $R$, có hàng $i$ là ảnh của $e_i$, và hợp thành của $u \mapsto uA$ rồi đến $w \mapsto wB$ là $u \mapsto uAB$.

::: proposition prop:lmod-iso-matrices (Đẳng cấu giữa các môđun tự do)
$R^m \cong R^n$ như các $R$-môđun trái khi và chỉ khi có một ma trận $A$ cỡ $m \times n$ và một ma trận $B$ cỡ $n \times m$ trên $R$ với $AB = I_m$ và $BA = I_n$.
:::

::: proof
Một đẳng cấu $u \mapsto uA$ có đồng cấu ngược $w \mapsto wB$, và hai hợp thành là các ánh xạ đồng nhất, nên $AB = I_m$ và $BA = I_n$. Ngược lại, các ma trận như vậy cho hai đồng cấu ngược nhau.
:::

::: lean prop:lmod-iso-matrices
:::

::: definition def:lmod-ibn (Số cơ sở bất biến)
Một vành $R$ có **số cơ sở bất biến** nếu $R^m \cong R^n$ như các $R$-môđun trái chỉ khi $m = n$.
:::

::: lean def:lmod-ibn
:::

Mệnh đề cho thấy đây là một tính chất của các ma trận trên $R$. Lấy chuyển vị, nó cũng cho thấy rằng cùng điều kiện đó cho môđun phải là một điều kiện trên $R^{\mathrm{op}}$, và @exr:lmod-ibn-op yêu cầu bạn kiểm tra rằng hai điều kiện này trùng nhau.

## Các vành có số cơ sở bất biến

::: theorem thm:lmod-ibn-division (Một ánh xạ tới một vành chia cho số cơ sở bất biến)
Cho $R$ là một vành và cho $\varphi : R \to D$ là một đồng cấu vành tới một [[division-ring|vành chia]] $D$. Khi đó $R$ có số cơ sở bất biến.
:::

::: proof
Giả sử $R^m \cong R^n$. Theo @prop:lmod-iso-matrices, có các ma trận với $AB = I_m$ và $BA = I_n$. Áp dụng $\varphi$ cho từng phần tử. Vì $\varphi$ giữ tổng, tích và $1$, các ma trận $\varphi(A)$ và $\varphi(B)$ trên $D$ thỏa mãn cùng các phương trình, nên $D^m \cong D^n$ như các $D$-môđun trái. Bây giờ $D^m$ là một không gian vectơ trên $D$ với một cơ sở gồm $m$ phần tử. Bổ đề trao đổi của A1 chỉ dùng tổng và tích của các vô hướng và nghịch đảo của các vô hướng khác không, theo đúng thứ tự chúng được viết. Vậy nó đúng nguyên văn trên $D$, và mọi cơ sở của một không gian vectơ trái trên $D$ có cùng số phần tử. Do đó $m = n$.
:::

::: lean thm:lmod-ibn-division
:::

::: corollary cor:lmod-ibn-commutative (Vành giao hoán)
Mọi vành giao hoán khác không đều có số cơ sở bất biến.
:::

::: proof
Cho $\mathfrak{m}$ là một iđêan tối đại của $R$, tồn tại theo @prop:rquo-maximal-exists. Khi đó $R \to R/\mathfrak{m}$ là một đồng cấu tới một trường. Áp dụng @thm:lmod-ibn-division.
:::

::: lean cor:lmod-ibn-commutative
:::

Đây là chứng minh của @thm:modh-rank trong A4, với các ma trận của @prop:lmod-iso-matrices thay cho thương $R^n/\mathfrak{m}R^n$, và ở dạng này nó không còn cần tính giao hoán. Định lý cũng bao gồm các vành chia và các đại số nhóm $k[G]$ (gửi mọi $g$ thành $1$ trong $k$). Nó bao gồm vành tam giác $T_2(k)$ (gửi một ma trận thành phần tử $a_{11}$ của nó) và mọi đại số đường đi (gửi mọi mũi tên thành $0$, $e_1$ thành $1$ và mọi $e_i$ khác thành $0$). Các vành ma trận $M_d(D)$ không có đồng cấu nào tới một vành chia khi $d \geq 2$, vì chúng có ước của không và không có iđêan hai phía nào ngoài $0$ và cả vành. Chúng vẫn có số cơ sở bất biến, nhờ phép đếm số chiều ở cuối mục này.

## Một vành không có số cơ sở bất biến

Cho $V$ là một không gian vectơ trên một trường $k$ với một cơ sở đếm được $v_0, v_1, v_2, \dots$, chẳng hạn $V = k[x]$ với $v_i = x^i$. Cho $R = \operatorname{End}_k(V)$, với phép nhân là phép hợp thành. Ta định nghĩa bốn phần tử của $R$ trên cơ sở:
$$
\begin{aligned} &s_1(v_i) = v_{2i}, && t_1(v_{2i}) = v_i, && t_1(v_{2i+1}) = 0, \\ &s_2(v_i) = v_{2i+1}, && t_2(v_{2i}) = 0, && t_2(v_{2i+1}) = v_i. \end{aligned}
$$
Các ánh xạ $s_1$ và $s_2$ chép $V$ lên các vectơ cơ sở chẵn và lẻ, còn $t_1$ và $t_2$ đọc chúng trở lại (@fig:lmod-no-ibn).

::: figure fig:lmod-no-ibn {fig=a6-lmod-no-ibn width=0.9}
Bốn ánh xạ dịch chuyển trên cơ sở $v_0, v_1, \dots, v_7$. Phía trên: $s_1$ gửi $v_i$ thành $v_{2i}$ và $s_2$ gửi $v_i$ thành $v_{2i+1}$, nên cùng nhau chúng xếp vừa hai bản sao của $V$ vào một. Phía dưới: $t_1$ và $t_2$ hoàn tác chúng trên các vectơ cơ sở chẵn và trên các vectơ cơ sở lẻ.
:::

Kiểm tra trên cơ sở rằng
$$
t_1s_1 = 1, \quad t_2s_2 = 1, \quad t_1s_2 = 0, \quad t_2s_1 = 0, \quad s_1t_1 + s_2t_2 = 1.
$$ {#eq:lmod-cuntz}
Chẳng hạn $t_1s_2(v_i) = t_1(v_{2i+1}) = 0$, và $s_1t_1 + s_2t_2$ gửi $v_{2i}$ thành $s_1(v_i) = v_{2i}$ và $v_{2i+1}$ thành $s_2(v_i) = v_{2i+1}$.

::: proposition prop:lmod-no-ibn (Một vành không có số cơ sở bất biến)
Cho $R = \operatorname{End}_k(V)$ với một không gian vectơ $V$ có số chiều đếm được. Khi đó $R \cong R^2$ như các $R$-môđun trái, và $R^m \cong R^n$ với mọi $m, n \geq 1$.
:::

::: proof
Theo ngôn ngữ của @prop:lmod-iso-matrices, lấy ma trận $A = (s_1 \ \ s_2)$ cỡ $1 \times 2$ và ma trận $B$ cỡ $2 \times 1$ có các phần tử $t_1$ và $t_2$. Khi đó $AB = s_1t_1 + s_2t_2 = 1$ và
$$
BA = \begin{pmatrix} t_1s_1 & t_1s_2 \\ t_2s_1 & t_2s_2 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}
$$
theo @eq:lmod-cuntz. Vậy $R \cong R^2$, qua $r \mapsto (rs_1, rs_2)$ với ánh xạ ngược $(r_1, r_2) \mapsto r_1t_1 + r_2t_2$. Khi đó $R^n = R^{n-1} \oplus R \cong R^{n-1} \oplus R^2 = R^{n+1}$ với mọi $n \geq 1$, và do đó $R^m \cong R^n$ với mọi $m, n \geq 1$.
:::

::: lean prop:lmod-no-ibn
:::

Theo @thm:lmod-ibn-division, vành $R$ này không có đồng cấu nào tới bất kỳ vành chia nào. Kết quả nói rằng một cơ sở của $V$ có thể tách thành hai nửa vô hạn, mỗi nửa tương ứng một đối một với toàn bộ cơ sở; vành nhìn điều này dưới dạng $R \cong R^2$. Với một không gian vectơ có số chiều hữu hạn $d$, $\operatorname{End}_k(V) = M_d(k)$, và $M_d(k)^m \cong M_d(k)^n$ buộc $m = n$ khi ta đếm số chiều trên $k$: một đẳng cấu của các $M_d(k)$-môđun là $k$-tuyến tính, và hai vế có số chiều $d^2m$ và $d^2n$. Cũng phép đếm đó trên $D$ dùng được cho $M_d(D)$.

::: pitfall pit:lmod-rank (Hạng khi không có số cơ sở bất biến)
Trên một vành không có số cơ sở bất biến, một môđun tự do không có hạng xác định tốt, và một ma trận vuông có nghịch đảo một phía không nhất thiết khả nghịch: $t_1s_1 = 1$ trong khi $s_1t_1 \neq 1$.
:::

::: check chk:lmod-free
1. Chứng minh rằng $\mathbb{Z}^2 \not\cong \mathbb{Z}^3$ nhờ @cor:lmod-ibn-commutative với ánh xạ $\mathbb{Z} \to \mathbb{F}_2$.
2. Trong $R = \operatorname{End}_k(V)$, tính $s_1t_1(v_5)$ và $s_2t_2(v_5)$.
3. Viết đẳng cấu $R^2 \cong R^3$ của @prop:lmod-no-ibn dưới dạng một cặp ma trận.
:::
