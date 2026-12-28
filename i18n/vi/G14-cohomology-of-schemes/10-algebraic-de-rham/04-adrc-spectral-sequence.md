---
title: "Dãy phổ từ Hodge đến de Rham"
source: content/G14-cohomology-of-schemes/10-algebraic-de-rham/04-adrc-spectral-sequence.md
source_hash: "8152a6fc"
translator: agent
reviewed_by: ""
---

## Đối đồng điều Hodge

Các bó $\Omega^p_X$ là mạch lạc, và ta tính được đối đồng điều của chúng bằng các phương pháp của các Chương 3 đến 5. Các nhóm này cho ta biết bao nhiêu về $H^n_{\mathrm{dR}}(X/k)$?

::: definition def:adrc-hodge (Đối đồng điều Hodge) {lean="none: định nghĩa dùng đối đồng điều của các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $X$ trơn trên $k$. **Đối đồng điều Hodge** của $X$ là họ các nhóm $H^q(X, \Omega^p_X)$. Nếu các nhóm này có số chiều hữu hạn thì các số chiều của chúng
$$ h^{p,q} = h^{p,q}(X) = \dim_k H^q(X, \Omega^p_X) $$ {#eq:adrc-hodge-numbers}
là **các số Hodge** của $X$. Với $X$ có số chiều tương đối $n$, ta viết chúng vào một hình vuông đứng trên một góc của nó, với $h^{0,0}$ ở dưới cùng và $h^{n,n}$ ở trên cùng. Các số có cùng $p + q$ đứng trên một hàng. Đây là **hình thoi Hodge** của $X$ (@fig:adrc-diamond).
:::

Với $X$ riêng, các số này hữu hạn (@thm:sfin-proper). Một mở rộng trường không làm thay đổi chúng (@thm:cech-flat-base-change). Nếu $X$ trơn và xạ ảnh, với mọi thành phần đều có số chiều $n$, thì $h^{p,q} = h^{n-p,n-q}$ theo @cor:sdua-hodge-symmetry. Vậy hình thoi đối xứng qua tâm của nó.

## Định lý

::: theorem thm:adrc-spectral (Dãy phổ từ Hodge đến de Rham) {lean="none: Mathlib có một phần lý thuyết dãy phổ, nhưng không có phức các bó dạng vi phân trên một lược đồ"}
Cho $X$ trơn trên một trường $k$.

1. Có một dãy phổ hội tụ
   $$ E_1^{p,q} = H^q(X, \Omega^p_X) \Longrightarrow H^{p+q}_{\mathrm{dR}}(X/k) , $$ {#eq:adrc-spectral}
   gọi là **dãy phổ từ Hodge đến de Rham**. Nó tự nhiên theo $X$, và $d_1 : H^q(X, \Omega^p_X) \to H^q(X, \Omega^{p+1}_X)$ là ánh xạ do $d$ cảm sinh.
2. Cho $X$ là riêng. Khi đó mọi $H^n_{\mathrm{dR}}(X/k)$ có số chiều hữu hạn, và
   $$ \dim_k H^n_{\mathrm{dR}}(X/k) \leq \sum_{p+q=n} h^{p,q} . $$ {#eq:adrc-inequality}
   Đẳng thức xảy ra với mọi $n$ khi và chỉ khi mọi vi phân $d_r$ với $r \geq 1$ đều bằng $0$.
3. Với $X$ riêng, ta có $\sum_n (-1)^n\dim_k H^n_{\mathrm{dR}}(X/k) = \sum_p (-1)^p\chi(X, \Omega^p_X)$.
:::

::: proof
*Phần 1.* Lấy phức kép $C^{p,q}$ của @eq:adrc-double đối với một phủ afin hữu hạn, và bộ lọc của nó theo $p$. Theo @thm:dbcx-double, trang thứ nhất là đối đồng điều của các cột. Theo @thm:cech-compare, đây là $H^q(X, \Omega^p_X)$, và $d_1$ là ánh xạ do $d$ cảm sinh. Phức kép này nằm trong góc phần tư thứ nhất, nên dãy phổ hội tụ đến đối đồng điều của phức toàn phần, tức là $H^{p+q}_{\mathrm{dR}}(X/k)$ theo @prop:adrc-cech. Một phép làm mịn của phủ cho ta một ánh xạ của các phức kép, và ánh xạ này là một đẳng cấu trên $E_1$. Do đó nó là một đẳng cấu trên mọi trang sau và trên giới hạn cùng với bộ lọc của giới hạn (@thm:dbcx-convergence). Vậy việc chọn phủ không có ảnh hưởng gì. Với một cấu xạ $f$, ánh xạ $f^\ast$ của @prop:adrc-rules là một ánh xạ của các phức kép. Một cách chọn $\lambda$ khác cho ta cùng một ánh xạ trên $E_1$, do đó cả trên mọi trang sau.

*Phần 2.* Trang thứ nhất có số chiều hữu hạn, vì mọi $h^{p,q}$ đều hữu hạn và chỉ có hữu hạn số trong đó khác $0$ (@cor:cech-bound). Gọi $e_r^n$ là tổng các số chiều của các $E_r^{p,q}$ với $p + q = n$. Trang $E_{r+1}$ là đối đồng điều của $E_r$, và $d_r$ tăng $p + q$ thêm $1$. Vậy
$$ e_{r+1}^n = e_r^n - \operatorname{rk}(d_r^n) - \operatorname{rk}(d_r^{n-1}) , $$ {#eq:adrc-page-ranks}
trong đó $d_r^n$ là phần của $d_r$ xuất phát từ bậc toàn phần $n$. Sau hữu hạn trang, mọi $d_r$ đều bằng $0$, và $e_\infty^n = \dim_k H^n_{\mathrm{dR}}(X/k)$. Điều này cho ta @eq:adrc-inequality, và đẳng thức xảy ra với mọi $n$ khi và chỉ khi mọi hạng đều bằng $0$.

*Phần 3.* Theo @eq:adrc-page-ranks, tổng $\sum_n (-1)^ne_r^n$ là như nhau với mọi $r$, vì mỗi hạng xuất hiện hai lần với hai dấu ngược nhau. Với $r = 1$, tổng này là $\sum_{p,q}(-1)^{p+q}h^{p,q}$.
:::

Nếu mọi $d_r$ đều bằng $0$, ta nói rằng dãy phổ *suy biến tại $E_1$*. Theo @fig:adrc-page, một mặt có sáu mũi tên $d_1$ và hai mũi tên $d_2$ mà ta phải hiểu. Trên $\mathbb{P}^n$, mọi số hạng khác $0$ đều có $p = q$, nên mọi mũi tên đều bằng $0$, và định lý cho ta @thm:adrc-projective-space một lần nữa.

::: figure fig:adrc-page {fig=g14-adrc-page width=0.95}
Trang thứ nhất của một mặt riêng. Mọi mũi tên $d_1$ đi một bước sang phải. Các vi phân duy nhất ở các trang sau có thể khác $0$ là hai mũi tên $d_2$, đi hai bước sang phải và một bước xuống dưới. Các số hạng trên một đường chéo đóng góp vào cùng một nhóm $H^n_{\mathrm{dR}}$.
:::

Giới hạn mang bộ lọc
$$ F^pH^n_{\mathrm{dR}}(X/k) = \operatorname{im}\bigl(H^n(X, \Omega^{\geq p}_X) \to H^n_{\mathrm{dR}}(X/k)\bigr) , $$ {#eq:adrc-filtration}
gọi là *bộ lọc Hodge*. Các thương của nó là các $E_\infty^{p,n-p}$. Trong @prop:adrc-elliptic, bước $F^1$ của $H^1_{\mathrm{dR}}(E/k)$ là đường thẳng sinh bởi $[\omega]$. Lớp $[\eta]$ cho ta một cơ sở của thương, nhưng ta cũng có thể lấy $[\eta] + c[\omega]$.

## Đường cong

::: proposition prop:adrc-curves (Đường cong) {lean="none: phát biểu dùng phức các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $k$ là một trường bất kỳ, và cho $X$ là một đường cong xạ ảnh trơn liên thông hình học trên $k$, với $g = h^1(X, \mathcal{O}_X)$. Khi đó dãy phổ @eq:adrc-spectral suy biến tại $E_1$. Các nhóm $H^0_{\mathrm{dR}}(X/k)$, $H^1_{\mathrm{dR}}(X/k)$, $H^2_{\mathrm{dR}}(X/k)$ có số chiều lần lượt là $1$, $2g$, $1$.
:::

::: proof
Một mở rộng trường không làm thay đổi các số Hodge, và cũng không làm thay đổi số chiều của các nhóm $H^n_{\mathrm{dR}}$ (@prop:adrc-rules). Vì vậy, theo phần 2 của @thm:adrc-spectral, ta có thể giả sử $k$ đóng đại số. Khi đó $h^{0,0} = 1$ (@cor:sfin-functions), và $h^{1,1} = 1$, $h^{1,0} = h^{0,1} = g$ theo @cor:sdua-hodge-symmetry. Chỉ có $p = 0$ và $p = 1$ xuất hiện, nên ta cần $d_1 = 0$ ở hai chỗ.

*Bậc $q = 0$.* Ánh xạ $H^0(X, \mathcal{O}_X) \to H^0(X, \Omega^1_X)$ bằng $0$, vì $H^0(X, \mathcal{O}_X) = k$.

*Bậc $q = 1$.* Gọi $K$ là trường hàm của $X$. Theo @prop:sdua-repartitions, một lớp trong $H^1(X, \mathcal{O}_X)$ được cho bởi một họ $(f_P)$ các phần chính $f_P \in K/\mathcal{O}_{X,P}$, ứng với hữu hạn điểm đóng $P$. Một lớp trong $H^1(X, \Omega^1_X)$ được cho bởi một họ các phần chính của các dạng. Ánh xạ $d$ tác động lên hai giải thức nhão ở đó. Vậy $d_1$ gửi lớp của $(f_P)$ đến lớp của $(df_P)$. Theo @thm:sdua-residues, tổng các thặng dư là một đẳng cấu $H^1(X, \Omega^1_X) \cong k$; đây là chỗ mà ta cần một trường đóng đại số. Cho $t$ là một tham số tại $P$. Đạo hàm của $\sum c_mt^m$ là $\sum mc_mt^{m-1}$, và hệ số của nó tại $t^{-1}$ là $0 \cdot c_0 = 0$. Vậy mọi thặng dư của $(df_P)$ đều bằng $0$, và $d_1 = 0$.
:::

## Mặt trong không gian

::: example ex:adrc-surfaces (Các mặt trơn trong $\mathbb{P}^3$)
Cho $X \subset \mathbb{P}^3_k$ là một mặt trơn bậc $s$ trên một trường bất kỳ. Ta tính các số Hodge của nó. Từ $0 \to \mathcal{O}(m-s) \to \mathcal{O}(m) \to \mathcal{O}_X(m) \to 0$ và @thm:cpsp-cohomology, ta được $H^1(X, \mathcal{O}_X(m)) = 0$ với mọi $m$, và $H^0(X, \mathcal{O}_X(-1)) = 0$. Hơn nữa, $h^{0,0} = 1$, $h^{0,1} = 0$ và $h^{0,2} = \binom{s-1}{3}$ (@prop:cpsp-hypersurface). Ta cần thêm hai dãy, lấy từ @cor:sdua-smooth và @thm:smo-euler:
$$ 0 \to \mathcal{O}_X(-s) \to \Omega^1_{\mathbb{P}^3}|_X \to \Omega^1_X \to 0 , \qquad 0 \to \Omega^1_{\mathbb{P}^3}|_X \to \mathcal{O}_X(-1)^4 \to \mathcal{O}_X \to 0 . $$ {#eq:adrc-surface-sequences}
Dãy thứ hai cho ta $H^0(X, \Omega^1_{\mathbb{P}^3}|_X) = 0$. Vì $H^1(X, \mathcal{O}_X(-s)) = 0$, dãy thứ nhất cho ta $h^{1,0} = 0$. Theo đối ngẫu, $h^{1,2} = h^{1,0} = 0$ và $h^{2,1} = h^{0,1} = 0$. Vậy chỉ còn lại $h^{1,1}$, và nó là $-\chi(X, \Omega^1_X)$:
$$ h^{1,1} = \chi(\mathcal{O}_X) + \chi(\mathcal{O}_X(-s)) - 4\chi(\mathcal{O}_X(-1)) = \frac{s(2s^2 - 6s + 7)}{3} . $$ {#eq:adrc-surface-h11}
Ở đây $\chi(\mathcal{O}_X(m)) = \binom{m+3}{3} - \binom{m-s+3}{3}$, trong đó các hệ số nhị thức là các đa thức theo $m$.

| $s$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| $h^{0,2} = h^{2,0}$ | 0 | 0 | 0 | 1 | 4 | 10 | 20 |
| $h^{1,1}$ | 1 | 2 | 7 | 20 | 45 | 86 | 147 |
| $\dim_k H^2_{\mathrm{dR}}$ | 1 | 2 | 7 | 22 | 53 | 106 | 187 |

Mọi số hạng $E_1^{p,q}$ với $p + q$ lẻ đều bằng $0$. Mỗi $d_r$ làm thay đổi tính chẵn lẻ của $p + q$. Vậy dãy phổ suy biến tại $E_1$ trong mọi đặc số, và từ đó suy ra dòng cuối của bảng.
:::

::: figure fig:adrc-diamond {fig=g14-adrc-diamond width=0.95}
Ba hình thoi Hodge: của mặt phẳng xạ ảnh, của một mặt trơn bậc $4$ trong $\mathbb{P}^3$, và của tích của $\mathbb{P}^1$ với một đường cong giống $g$ (@ex:adrc-ruled). Tổng của các hàng, ở bên phải mỗi hình thoi, là số chiều của các nhóm $H^n_{\mathrm{dR}}$.
:::

Dãy phổ này có luôn suy biến với $X$ riêng không? Trong đặc số $0$ thì có, và Chương 11 chứng minh điều này. Trong đặc số $\ell$, nó có thể không suy biến, ngay cả với các mặt xạ ảnh trơn [@antieaubhattmathew2021, Nhận xét 4.14]. Điều này được phát biểu mà không được chứng minh trong cuốn sách này. Chương 11 đưa ra một điều kiện đủ để dãy phổ suy biến.

::: check chk:adrc-spectral-sequence

1. Cho $X$ là afin và trơn. Trang thứ nhất trông như thế nào, và dãy phổ nói lên điều gì?
2. Cho $X$ là một mặt xạ ảnh trơn với $h^{0,1} = 0$. Với những mũi tên nào trong tám mũi tên, ta không biết trước rằng nguồn hay đích bằng $0$? Hãy dùng tính đối xứng của hình thoi.
3. Tính đặc trưng Euler $\sum (-1)^n\dim_k H^n_{\mathrm{dR}}$ của một mặt trơn bậc bốn bằng hai cách.
4. Cho $X$ là một đường cong xạ ảnh trơn trên $\mathbb{R}$ với $H^0(X, \mathcal{O}_X) = \mathbb{C}$. Những số nào thay cho $1$, $2g$, $1$?
:::
