---
title: Đạo hàm lôgarit
source: content/N5-complex-analysis/07-argument-principle/01-argp-log-derivative.md
source_hash: "8e562efb"
translator: agent
reviewed_by: ""
---

Trên một đĩa nơi $f$ không có không điểm, $f = e^{g}$ với một $g$ chỉnh hình, và $g' = f'/f$. Vậy thương $f'/f$ là đạo hàm của một lôgarit của $f$, ngay cả ở nơi không có lôgarit nào của $f$ trên toàn miền xác định. Nó biến tích thành tổng, và các cực điểm của nó đánh dấu các không điểm và các cực điểm của $f$.

## Định nghĩa và các quy tắc

::: definition def:argp-log-derivative (Đạo hàm lôgarit)
Cho $f$ phân hình trên một tập mở $U$ (@def:laur-meromorphic), và không đồng nhất bằng $0$ trên thành phần nào của $U$. **Đạo hàm lôgarit** của $f$ là hàm phân hình $f'/f$ trên $U$.
:::

::: lean def:argp-log-derivative
:::

Thương $f'/f$ chỉnh hình tại mỗi điểm nơi $f$ chỉnh hình và khác $0$. Các điểm kỳ dị khác của nó nằm trong số các không điểm và các cực điểm của $f$. Các điểm này tạo thành một tập không có điểm giới hạn trong $U$, theo @prop:cif-zeros-isolated trên mỗi thành phần và theo định nghĩa của hàm phân hình.

Các quy tắc suy ra từ các quy tắc của đạo hàm. Với $f$ và $g$ phân hình và khác $0$,
$$ \frac{(fg)'}{fg} = \frac{f'}{f} + \frac{g'}{g} , \qquad \frac{(f/g)'}{f/g} = \frac{f'}{f} - \frac{g'}{g} , \qquad \frac{(f^n)'}{f^n} = n \, \frac{f'}{f} \quad (n \in \mathbb{Z}) . $$ {#eq:argp-log-rules}
Nếu $f = e^{g}$, thì $f'/f = g'$. Với một đa thức $p(z) = c (z - z_1) \cdots (z - z_n)$, trong đó các không điểm được lặp lại theo cấp của chúng, quy tắc thứ nhất cho
$$ \frac{p'(z)}{p(z)} = \sum_{j = 1}^{n} \frac{1}{z - z_j} . $$ {#eq:argp-polynomial-log}
Hằng số $c$ không có ảnh hưởng gì. Với một hàm hữu tỉ, các không điểm của mẫu số thêm vào các số hạng $-1/(z - b)$.

## Thặng dư của đạo hàm lôgarit

::: proposition prop:argp-log-derivative-residues (Thặng dư của $f'/f$) {lean="none: thư viện này chỉ có các điểm mà f khác không, chưa có thặng dư tại các không điểm và các cực điểm"}
Cho $f$ phân hình trên $U$ và không đồng nhất bằng $0$ gần $a \in U$.

1. Nếu $f$ có một không điểm cấp $m$ tại $a$, thì $f'/f$ có một cực điểm đơn tại $a$ với thặng dư $m$.
2. Nếu $f$ có một cực điểm cấp $m$ tại $a$, thì $f'/f$ có một cực điểm đơn tại $a$ với thặng dư $-m$.
3. Nếu $f$ chỉnh hình tại $a$ với $f(a) \ne 0$, thì $f'/f$ chỉnh hình tại $a$.
:::

::: proof
Trong mỗi trường hợp, $f(z) = (z - a)^k g(z)$ trên một đĩa quanh $a$, với $k \in \mathbb{Z}$ và $g$ chỉnh hình, không có không điểm trên đĩa. Với một không điểm cấp $m$, đây là @prop:cif-factor với $k = m$. Với một cực điểm cấp $m$, đây là @thm:laur-pole-order với $k = -m$. Trong trường hợp thứ ba $k = 0$ và $g = f$. Theo @eq:argp-log-rules,
$$ \frac{f'(z)}{f(z)} = \frac{k}{z - a} + \frac{g'(z)}{g(z)} , $$
và $g'/g$ chỉnh hình trên đĩa. Vậy $\operatorname{Res}(f'/f, a) = k$ (@def:res-residue).
:::

::: example ex:argp-log-derivative (Ba đạo hàm lôgarit)
Với $f(z) = \sin z$, đạo hàm lôgarit là $\cot z$. Mỗi không điểm $k\pi$ của $\sin z$ là đơn, nên $\cot z$ có một cực điểm đơn với thặng dư $1$ tại mỗi $k\pi$. Với $f(z) = z^2/(z - 1)^3$, các quy tắc cho $f'/f = 2/z - 3/(z - 1)$, với các thặng dư $2$ và $-3$. Với $f(z) = e^{z^2}$, đạo hàm lôgarit là $2z$, không có cực điểm, vì $f$ không có không điểm.
:::

## Đạo hàm lôgarit như độ biến thiên của một lôgarit

Cho $\gamma \colon [\alpha, \beta] \to U$ là một đường cong trơn từng khúc trên đó $f$ chỉnh hình và không có không điểm. Khi đó $f \circ \gamma$ là một đường cong trơn từng khúc tránh $0$, và $(f \circ \gamma)'(t) = f'(\gamma(t)) \gamma'(t)$ theo quy tắc dây chuyền. Do đó
$$ \int_\gamma \frac{f'(z)}{f(z)} \, dz = \int_\alpha^\beta \frac{(f \circ \gamma)'(t)}{f(\gamma(t))} \, dt = \int_{f \circ \gamma} \frac{dw}{w} . $$ {#eq:argp-substitution}
Tích phân của $f'/f$ dọc $\gamma$ là tích phân của $dw/w$ dọc đường cong ảnh. Trong chứng minh của @thm:cint-index-integer, tích phân $h(t)$ của $dw/w$ dọc một đường cong là một lôgarit của đường cong, biến thiên liên tục theo $t$, sai khác một hằng số. Vậy
$$ \int_\gamma \frac{f'}{f} \, dz = \log |f(\gamma(\beta))| - \log |f(\gamma(\alpha))| + i \, \Delta_\gamma \arg f , $$ {#eq:argp-change}
trong đó $\Delta_\gamma \arg f$ là độ biến thiên của một cách chọn liên tục acgumen của $f(\gamma(t))$.

Với một đường cong đóng, hai số hạng đầu triệt tiêu nhau, và tích phân bằng $i$ nhân với độ biến thiên của acgumen. Độ biến thiên này là một bội của $2\pi$, vì $f$ quay về giá trị ban đầu của nó. Mục tiếp theo chứng tỏ rằng bội số này đếm số không điểm trừ số cực điểm bên trong đường cong.

## Tổng lũy thừa của các nghiệm của một đa thức

Với $|z| > \max_j |z_j|$, mỗi số hạng của @eq:argp-polynomial-log là một chuỗi hình học:
$$ \frac{p'(z)}{p(z)} = \sum_{j = 1}^{n} \frac{1}{z} \cdot \frac{1}{1 - z_j/z} = \sum_{k = 0}^{\infty} \frac{s_k}{z^{k + 1}} , \qquad s_k = \sum_{j = 1}^{n} z_j^k . $$ {#eq:argp-power-series}
Vậy các hệ số Laurent của $p'/p$ tại $\infty$ là các tổng lũy thừa $s_k$ của các nghiệm. Hệ số $s_0 = n$ đếm số nghiệm. Với $p(z) = z^3 - 1$ ta được $p'/p = 3z^2/(z^3 - 1) = 3 z^{-1} (1 - z^{-3})^{-1} = 3 z^{-1} + 3 z^{-4} + \dots$, nên $s_0 = 3$, $s_1 = s_2 = 0$ và $s_3 = 3$. Các nghiệm là các căn bậc ba của đơn vị, và mỗi nghiệm có lập phương bằng $1$. @sec:argp-counting tính cùng các tổng đó cho các không điểm của một hàm không phải là đa thức.

::: check chk:argp-log-derivative
1. Tìm đạo hàm lôgarit của $f(z) = (z - 2)^3 e^{z}/(z + 1)$, và các thặng dư của nó.
2. Tìm thặng dư của $\tan z$ tại $\pi/2$ bằng cách viết $\tan z = -(\cos z)'/\cos z$.
3. Cho $p(z) = z^2 - 2z + 5$. Tìm $s_1$ và $s_2$ cho các nghiệm của nó từ @eq:argp-power-series, mà không giải tìm các nghiệm.
:::
