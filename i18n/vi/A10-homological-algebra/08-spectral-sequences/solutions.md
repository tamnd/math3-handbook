---
title: "Lời giải"
source: content/A10-homological-algebra/08-spectral-sequences/solutions.md
source_hash: "a145f523"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spsq-opening
1. Vòng 1 xóa $x_1$ và $y_1$, và vòng 2 xóa $x_0'$ và $y_1'$. Bây giờ $d(x_0 - x_1) = 0$, nên vòng 3 không xóa gì. Các số đếm là $8 \to 6 \to 4 \to 4$. $H^0$ có cơ sở $x_0 - x_1$, $x_2$, và $H^1$ có các lớp của $y_0$ và $y_2$.
2. Hai. Vòng 1 lấy đối đồng điều của phức con và của thương. Vòng 2 là cấu xạ nối từ đối đồng điều của thương đến đối đồng điều của phức con.
3. $x_0$ và $x_0'$ ở $(0, 0)$, $y_0$ ở $(0, 1)$, $y_1'$ ở $(1, 0)$, $x_2$ ở $(2, -2)$ và $y_2$ ở $(2, -1)$.
:::

::: answer chk:spsq-pages
1. $d_2$ từ $(2, 1)$, $d_3$ từ $(1, 2)$ và $d_4$ từ $(0, 3)$.
2. Chỉ $d_2\colon E_2^{0,1} \to E_2^{2,0}$ có thể khác không. Nếu nó bằng $0$, thì $E_\infty = E_2$. Ngược lại nó là một đẳng cấu, và $E_\infty = 0$.
3. $\dim E_{r+1}^{p,q} \leq \dim \ker d_r \leq \dim E_r^{p,q}$. Đẳng thức nghĩa là $\ker d_r = E_r^{p,q}$.
:::

::: answer chk:spsq-couples
1. Nếu $E = 0$, thì $\ker i = \operatorname{im} k = 0$ và $\operatorname{im} i = \ker j = D$. Vậy $i$ là một đẳng cấu, và cặp dẫn xuất chính là cặp ban đầu.
2. $ke = 4 = i^2(1)$ trong $\mathbb{Z}/8$. Vậy $d_1 = d_2 = 0$, và $d_3e = [j(1)] = f$.
3. Một thứ tự là $x_2, y_2, x_1, y_1, y_1', x_0, x_0', y_0$. Các vectơ là $dx_1 = y_1$, với số hạng cuối $y_1$, rồi $dx_0 = y_2 + y_1$ với cùng số hạng cuối, trở thành $y_2$ sau một phép trừ, và $dx_0' = y_1'$. Các cặp là $(x_1, y_1)$, $(x_0, y_2)$ và $(x_0', y_1')$, ứng với $d_0$, $d_2$ và $d_1$.
:::

::: answer chk:spsq-convergence
1. $\dim H^n$ là tổng của các $\dim E_\infty^{p,q}$ với $p + q = n$, và $E_\infty^{p,q}$ là một thương con của $E_2^{p,q}$. Đẳng thức với mọi $n$ nghĩa là $E_\infty = E_2$, nên mọi $d_r$ bằng $0$.
2. $E_\infty^{1,0} = E_2^{1,0}$ và $E_\infty^{0,1} = \ker(d_2\colon E_2^{0,1} \to E_2^{2,0})$. Vậy ta cần $E_2^{1,0}$, $E_2^{0,1}$, $E_2^{2,0}$ và $d_2$ này.
3. $E_\infty^{p,q} = 0$ với mọi $(p, q) \neq (0, 0)$.
:::

::: answer chk:spsq-five-term
1. $E_2^{1,0} = 0$, và $d_2\colon E_2^{0,1} \to E_2^{2,0}$ là một đẳng cấu.
2. $0 \to E_2^{0,0} \to H^0 \to 0 \to E_2^{1,0} \to H^1 \to E_2^{0,1} \to E_2^{2,0} \to H^2 \to E_2^{1,1} \to \cdots$. Từ $E_2^{1,0}$ đến $H^2$, đó là dãy năm số hạng.
3. Vi phân duy nhất có thể khác không là $d_2\colon E_2^{0,2} \to E_2^{2,1}$. Nếu nó bằng $0$, thì số chiều của $H^0, H^2, H^3$ là $1, 2, 1$. Nếu nó có hạng $1$, thì chúng là $1, 1, 0$. Mọi $H^n$ khác bằng $0$.
:::

::: answer chk:spsq-extension
1. $F^1H^2$ là một mở rộng của $\mathbb{Z}/3$ bởi $\mathbb{Z}$, nên nó là $\mathbb{Z}$ hoặc $\mathbb{Z} \oplus \mathbb{Z}/3$. Bước tiếp theo cho $\mathbb{Z}$, $\mathbb{Z} \oplus \mathbb{Z}/2$, $\mathbb{Z} \oplus \mathbb{Z}/3$ và $\mathbb{Z} \oplus \mathbb{Z}/6$. Cả bốn đều xuất hiện: lấy $\mathbb{Z} \oplus \mathbb{Z}/a$ với $a \mid 6$ và nhóm con sinh bởi $(6/a, 1)$. Thương có cấp $6$, và nó là cyclic, vì lớp của $(1, 0)$ sinh ra nó.
2. Tầng $\mathbb{Z}$ tại $(0, 2)$ là thương, và nó là xạ ảnh. Vậy $H^2 \cong \mathbb{Z} \oplus \mathbb{Z}/2$.
3. $d_r(x^2) = d_r(x)x - xd_r(x) = 0$.
:::

## Lời giải

::: solution exr:spsq-target
1. Tại $(2 + 3, 5 - 2) = (5, 3)$.
2. $d_4$, vì $p$ tăng $4$ và $q$ giảm $3$.
3. Tại $(5 - 3, 3 + 2) = (2, 5)$.
:::

::: solution exr:spsq-one-row
Với $r \geq 2$, vi phân $d_r$ thay đổi hàng một lượng $1 - r \neq 0$, nên nguồn hoặc đích của nó bằng $0$. Vậy $E_\infty = E_2$. Đường chéo của $H^n$ có một vị trí có thể khác không, là $(n - b, b)$. Theo @prop:spsq-no-extension, phần 1, mà chứng minh của nó đúng trong mọi phạm trù abel, $H^n \cong E_2^{n-b,b}$.
:::

::: solution exr:spsq-last-page
$d_r$ đi đến $(3, 0)$ từ $(3 - r, r - 1)$, và $3 - r \geq 0$ cho $r \leq 3$. Vậy vi phân cuối cùng là $d_3$ từ $(0, 2)$. Mọi vi phân đi ra từ $(3, 0)$ kết thúc ở dưới hàng $0$. Vậy $E_4^{3,0} = E_\infty^{3,0}$.
:::

::: solution exr:spsq-checkerboard
Các vị trí khác không có $p$ và $q$ chẵn, nên $p + q$ là chẵn. Mỗi $d_r$ tăng $p + q$ thêm $1$, nên nguồn hoặc đích của nó bằng $0$. Vậy $E_\infty = E_2$. $\dim H^n = \sum_{p+q=n} \dim E_2^{p,q}$, bằng $0$ với $n$ lẻ.
:::

::: solution exr:spsq-edge
Mọi vi phân đi ra từ $(n, 0)$ kết thúc ở một hàng âm. Vậy $Z_\infty^{n,0} = E_2^{n,0}$, và $E_\infty^{n,0} = E_2^{n,0}/B_\infty^{n,0}$. Vì $F^{n+1}H^n = 0$, ta có $E_\infty^{n,0} \cong F^nH^n \subseteq H^n$. Hợp thành $E_2^{n,0} \to E_\infty^{n,0} \cong F^nH^n \to H^n$ có hạt nhân $B_\infty^{n,0}$ và ảnh $F^nH^n$.

Mọi vi phân đi đến $(0, n)$ xuất phát từ một cột âm. Vậy $B_\infty^{0,n} = 0$, và $E_\infty^{0,n} = Z_\infty^{0,n} \subseteq E_2^{0,n}$. Vì $F^0H^n = H^n$, ta có $H^n/F^1H^n \cong E_\infty^{0,n}$. Hợp thành $H^n \to H^n/F^1H^n \cong Z_\infty^{0,n} \to E_2^{0,n}$ có hạt nhân $F^1H^n$ và ảnh $Z_\infty^{0,n}$.
:::

::: solution exr:spsq-two-columns
Với $r \geq 2$, vi phân $d_r$ thay đổi cột một lượng $r$, nên nguồn hoặc đích của nó bằng $0$. Vậy $E_\infty = E_2$. Các tầng của $H^n$ bằng $0$ trừ khi $p = 0$ và $p = 1$. Vậy $F^0H^n = H^n$ và $F^2H^n = 0$, và $0 \to F^1H^n \to H^n \to H^n/F^1H^n \to 0$ là dãy @eq:spsq-two-columns.

Với các cột $0$ và $2$, vi phân $d_2\colon E_2^{0,q} \to E_2^{2,q-1}$ có thể khác không. Khi đó $H^n$ là một mở rộng của $\ker(d_2\colon E_2^{0,n} \to E_2^{2,n-1})$ bởi $\operatorname{coker}(d_2\colon E_2^{0,n-1} \to E_2^{2,n-2})$.
:::

::: solution exr:spsq-euler
1. Với $r$ cố định, đặt $E_r^n = \bigoplus_{p+q=n} E_r^{p,q}$. Đây là một phức bị chặn với vi phân $d_r$ và đối đồng điều $E_{r+1}^n$. Theo @prop:chcx-euler, cả hai có cùng đặc trưng Euler. Chỉ có hữu hạn vị trí khác không, nên $E_r = E_\infty$ với $r$ lớn. Cuối cùng $\dim H^n = \sum_{p+q=n} \dim E_\infty^{p,q}$, vì các số chiều cộng lại dọc theo một bộ lọc.
2. $\sum_{p,q} (-1)^{p+q} \dim A^p \dim B^q = \left( \sum_p (-1)^p \dim A^p \right) \left( \sum_q (-1)^q \dim B^q \right)$.
:::

::: solution exr:spsq-homology-five
Vi phân $d^r$ đi từ $(p, q)$ đến $(p - r, q + r - 1)$. Tại $(1, 0)$ không có gì đi đến hay đi ra, nên $E^\infty_{1,0} = E^2_{1,0}$. Tại $(0, 1)$ chỉ $d^2$ từ $(2, 0)$ có thể đi đến, và không có gì đi ra. Tại $(2, 0)$ chỉ $d^2$ này đi ra, và không có gì đi đến từ các hàng âm. Vậy $E^\infty_{0,1} = \operatorname{coker} d^2$ và $E^\infty_{2,0} = \ker d^2$.

Bộ lọc của $H_1$ cho $0 \to E^\infty_{0,1} \to H_1 \to E^\infty_{1,0} \to 0$. Tầng trên cùng của $H_2$ là $H_2/F_1H_2 \cong E^\infty_{2,0} = \ker d^2$. Vậy ảnh của $H_2 \to E^2_{2,0}$ là $\ker d^2$, hạt nhân của $E^2_{0,1} \to H_1$ là $\operatorname{im} d^2$, và phần còn lại là dãy khớp ngắn.
:::

::: solution exr:spsq-injective-couple
1. $\operatorname{im} k = \ker i = 0$, nên $k = 0$ và $d = 0$. Khi đó $E' = E$. Ánh xạ $i'$ là hạn chế của $i$, nên nó cũng là đơn ánh, và ta có thể lặp lại điều này. Cuối cùng $\operatorname{im} j = \ker k = E$ và $\ker j = iD$, nên $E \cong D/iD$.
2. $E_r = K[t]/(t^2)$ với mọi $r$, với $d_r = 0$.
3. Khi đó $\ker j = D$, nên $j = 0$ và $d = 0$. Hạt nhân của $k$ là $\operatorname{im} j = 0$, nên $E \cong \ker i$. Cặp dẫn xuất là $(D, E, i, j', k)$ với $j'(ix) = [jx] = 0$, nên nó chính là cặp ban đầu. Mọi trang đều là $\ker i$.
:::

::: solution exr:spsq-order
1. Cấp của một thương con là ước của cấp của nhóm. Vậy $\lvert E_\infty^{p,q} \rvert$ là ước của $\lvert E_2^{p,q} \rvert$, và theo @prop:spsq-no-extension, $\lvert H^n \rvert$ là tích của các $\lvert E_\infty^{p,q} \rvert$ với $p + q = n$.
2. Nếu $d_2 = 0$, thì $H^2 = \mathbb{Z}/2$, và $H^1$ có các tầng $\mathbb{Z}/4$ và $\mathbb{Z}/3$. Các cấp của chúng nguyên tố cùng nhau, nên $H^1 \cong \mathbb{Z}/12$. Nếu $d_2 \neq 0$, thì nó là toàn ánh, với hạt nhân có cấp $2$. Khi đó $H^2 = 0$ và $H^1 \cong \mathbb{Z}/6$.
:::

::: solution exr:spsq-one-step
Với $r = 1$, khẳng định là $E_1 = k^{-1}(D)/j(0) = E$. Giả sử nó đúng với $r$, với $D_r = i^{r-1}D$, $i_r$ là hạn chế của $i$, $j_r(i^{r-1}x) = [jx]$ và $k_r[e] = ke$. Khi đó $D_{r+1} = i(i^{r-1}D) = i^rD$.

Cho $e \in k^{-1}(i^{r-1}D)$ và $ke = i^{r-1}x$. Khi đó $d_r[e] = j_rk_r[e] = [jx]$. Đây là quy tắc cho $d_r$.

*Hạt nhân.* $[jx] = 0$ nghĩa là $jx \in j(\ker i^{r-1})$. Đây là $x \in \ker i^{r-1} + \ker j = \ker i^{r-1} + iD$, và điều đó là $i^{r-1}x \in i^rD$. Vậy $\ker d_r$ gồm các lớp của $k^{-1}(i^rD)$.

*Ảnh.* Các phần tử $x$ xuất hiện là những phần tử có $i^{r-1}x \in \operatorname{im} k = \ker i$, tức là $x \in \ker i^r$. Ảnh của $d_r$ gồm các lớp của $j(\ker i^r)$.

Vậy $E_{r+1} = k^{-1}(i^rD)/j(\ker i^r)$. Theo @eq:spsq-derived, $j_{r+1}(i^rx) = [j_r(i^{r-1}x)] = [jx]$ và $k_{r+1}[e] = ke$.
:::

::: solution exr:spsq-limit-iso
1. Cho $E = 0$ và $H = 0$. Với mỗi $r \geq 2$ cho $E'$ có một cặp lớp tại $(0, 2r)$ và $(r, r + 1)$ mà $d_r$ nối với nhau. Đây là một tổng trực tiếp của các dãy phổ như trong chứng minh của @prop:spsq-adapted. Khi đó $E_r' \neq 0$ với mọi $r$, nhưng $E_\infty' = 0$ và $H' = 0$. Vậy $h = 0$ là một đẳng cấu, và không $f_r$ nào là đẳng cấu.
2. Cho $H^1 = H'^1 = K$ và $h = 1$. Cho $F^1H^1 = 0$, nhưng $F^1H'^1 = H'^1$ và $F^2H'^1 = 0$. Mọi nhóm khác và mọi vi phân bằng $0$. Khi đó $h$ tương thích với các bộ lọc. Trang $E$ có $K$ tại $(0, 1)$, và $E'$ có $K$ tại $(1, 0)$. Vậy $f_\infty = 0$.
3. Chứng minh của @thm:spsq-mapping cho thấy rằng $F^pH^n \to F^pH'^n$ là toàn cấu với mọi $p$. Nó là đơn cấu, vì $h^n$ là đơn cấu. Vậy $h^n$ cho các đẳng cấu từ mọi $F^pH^n$ đến $F^pH'^n$, và do đó cho đẳng cấu của mọi tầng.
:::

::: solution exr:spsq-seven-term
Cho đến $E_2^{2,0}$ đây là @thm:spsq-five-term. Theo @prop:spsq-edge, $N = F^1H^2$, và $E_2^{2,0} \to H^2$ có ảnh $F^2H^2 \subseteq N$. Vậy dãy khớp tại $E_2^{2,0}$.

Tại $(1, 1)$ không có gì đi đến, vì các nguồn ở các cột âm. Chỉ $d_2$ đến $(3, 0)$ đi ra, vì $d_3$ sẽ kết thúc ở hàng $-1$. Vậy $N/F^2H^2 \cong E_\infty^{1,1} = \ker(d_2\colon E_2^{1,1} \to E_2^{3,0})$. Cấu xạ $N \to E_\infty^{1,1} \subseteq E_2^{1,1}$ có hạt nhân $F^2H^2$, là ảnh của $E_2^{2,0}$, và ảnh $\ker d_2$. Đây là tính khớp tại $N$ và tại $E_2^{1,1}$.
:::

::: solution exr:spsq-bockstein-torsion
1. Viết $D^n = H^n(C)$. Các ánh xạ $i$ và $j$ giữ nguyên bậc, và $k$ tăng bậc thêm $1$. Trong @eq:spsq-explicit, mẫu số nằm trong $\operatorname{im} j = \ker k$. Vậy $E_r$ ở bậc $n$ có không gian con
$$ jD^n/j(\ker i^{r-1}) \cong D^n/(\ell D^n + \ker \ell^{r-1}) $$
và thương $\operatorname{im} k \cap \ell^{r-1}D^{n+1} = {}_\ell D^{n+1} \cap \ell^{r-1}D^{n+1}$. Cả hai đều tương thích với tổng trực tiếp, nên hãy xem một hạng tử cyclic.

Một hạng tử $\mathbb{Z}$ cho $\mathbb{Z}/\ell$ trong nhóm thứ nhất và $0$ trong nhóm thứ hai. Một hạng tử hữu hạn có cấp nguyên tố cùng nhau với $\ell$ cho $0$ trong cả hai. Cho hạng tử là $\mathbb{Z}/\ell^s$. Nếu $r > s$, thì $\ell^{r-1}$ triệt tiêu nó, và cả hai nhóm bằng $0$. Nếu $r \leq s$, thì $\ker \ell^{r-1}$ được sinh bởi $\ell^{s-r+1}$, vốn là một bội của $\ell$. Vậy nhóm thứ nhất là $\mathbb{Z}/\ell$. Các phần tử có cấp $\ell$ là các bội của $\ell^{s-1}$, vốn là một bội của $\ell^{r-1}$. Vậy nhóm thứ hai là $\mathbb{Z}/\ell$. Tổng trên mọi hạng tử là công thức cần tìm.

2. Cho $\rho_r^n$ là hạng này. Khi đó $\dim E_r^n - \dim E_{r+1}^n = c_r^n + c_r^{n+1} = \rho_r^{n-1} + \rho_r^n$. Một hạng tử $\mathbb{Z}/\ell^r$ của $D^{n+1}$ cho $e$ với $ke = \ell^{r-1}x$, trong đó $x$ sinh ra nó, và $d_r[e] = [jx] \neq 0$. Với các hạng tử khác nhau, các giá trị này độc lập tuyến tính. Vậy $\rho_r^n \geq c_r^{n+1}$ với mọi $n$, và phương trình cho các tổng cho đẳng thức.
3. Các hạng của mọi $H^n(C)$ và mọi số $c_s^n$ với $s \geq 1$. Vậy chúng xác định $H^n(C)$ sai khác các hạng tử hữu hạn có cấp nguyên tố cùng nhau với $\ell$.
:::

::: solution exr:spsq-realize
1. Cho trước dãy phổ. Tại mỗi vị trí, $\dim E_r - \dim E_{r+1}$ là hạng của $d_r$ đi ra cộng với hạng của $d_r$ đi đến. Một $d_r$ có hạng $m$ là $m$ cặp. Ở góc phần tư thứ nhất, tại mỗi vị trí chỉ có hữu hạn $r \geq 2$ được tính đến, nên tổng được định nghĩa tốt. Ngược lại, cho $e_2 = e_\infty + \text{các cặp}$. Với mỗi cặp, lấy một phức $x \mapsto y$ với các tầng $p$ và $p + r$, và với mỗi đơn vị của $e_\infty$ lấy một phần tử có vi phân $0$. Theo chứng minh của @prop:spsq-adapted, tổng trực tiếp có hai trang đó. Nó là hữu hạn ở mỗi bậc toàn phần, nên nó hội tụ.
2. $e_2(0, 0) = e_2(1, 0) = 1$, và $0$ ở mọi chỗ khác. Hai vị trí có các bậc $0$ và $1$, nhưng chỉ $d_1$ mới có thể nối chúng.
3. Một khởi đầu: $H^1 = \ker d_2$ và $H^2 = \operatorname{coker} d_2$ với một đồng cấu $d_2\colon E_2^{0,1} \to E_2^{2,0}$, và mỗi đồng cấu đều xuất hiện. (Lấy một phức với hai nhóm này và các tầng $0$ và $2$.) Vậy câu hỏi là về mọi hạt nhân và đối hạt nhân của các đồng cấu giữa hai nhóm. Với $E_2^{1,0}$, nhóm $H^1$ là một mở rộng của $\ker d_2$ bởi $E_2^{1,0}$, và Chương 5 mô tả các mở rộng này bằng $\operatorname{Ext}^1$.
:::

::: solution exr:spsq-conditional
1. $E_1^{p,-p} = \ell^p\mathbb{Z}/\ell^{p+1}\mathbb{Z} \cong \mathbb{Z}/\ell$ với $p \geq 0$. Mọi lớp có bậc toàn phần $0$, nên mọi vi phân bằng $0$, và mọi trang bằng nhau. Giới hạn của các nhóm $\ell^p\mathbb{Z}$ với các phép nhúng là giao của chúng, bằng $0$. Với giới hạn dẫn xuất, dùng dãy khớp các tháp $0 \to \ell^p\mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/\ell^p \to 0$. Theo @eq:drvf-lim-sequence,
$$ 0 \to \mathbb{Z} \to \mathbb{Z}_\ell \to R^1\lim_p \ell^p\mathbb{Z} \to 0 , $$
vì $R^1\lim$ của tháp hằng bằng $0$. Vậy $R^1\lim_p \ell^p\mathbb{Z} \cong \mathbb{Z}_\ell/\mathbb{Z} \neq 0$.
2. Giao của các $\ell^p\mathbb{Z}_\ell$ bằng $0$. Trong cùng dãy khớp đó cho $\mathbb{Z}_\ell$, ánh xạ $\mathbb{Z}_\ell \to \lim \mathbb{Z}_\ell/\ell^p\mathbb{Z}_\ell$ là một đẳng cấu, nên $R^1\lim = 0$. Trên trang $1$, ánh xạ là đẳng cấu $\ell^p\mathbb{Z}/\ell^{p+1}\mathbb{Z} \to \ell^p\mathbb{Z}_\ell/\ell^{p+1}\mathbb{Z}_\ell$. Trên đối đồng điều, nó là $\mathbb{Z} \to \mathbb{Z}_\ell$, không phải là toàn ánh. Các bộ lọc không hữu hạn, nên không dãy nào trong hai dãy hội tụ theo nghĩa của @def:spsq-convergence.
3. Một chỉ dẫn. Boardman gắn vào các trang giới hạn dẫn xuất của các nhóm $Z_r$ tại mỗi vị trí, và ông gọi nó là $RE_\infty$. Định lý 7.1 của ông nói rằng sự hội tụ có điều kiện và $RE_\infty = 0$ cùng nhau cho sự hội tụ mạnh. Điều này nghĩa là các tầng là $E_\infty$, và bộ lọc có giao bằng $0$ và giới hạn dẫn xuất bằng $0$. Nếu mọi $E_1^{p,q}$ là hữu hạn, thì các $Z_r$ tại mỗi vị trí trở thành không đổi với $r$ lớn, nên giới hạn dẫn xuất bằng $0$ theo @prop:drvf-mittag-leffler. Ở phần 1 ta cũng có $RE_\infty = 0$, nhưng sự hội tụ không phải là có điều kiện.
:::

::: solution exr:spsq-compute-random
Tạo một phép ghép cặp ngẫu nhiên gồm các cặp có tầng không giảm và có bậc chênh nhau $1$. Sau đó đổi cơ sở bằng các bước $v_i \mapsto v_i + v_h$ với $v_h$ ở cùng bậc và ở cùng tầng hoặc ở một tầng sau. Hàm `random` trong các bài kiểm thử của `examples/A10/spsq` làm việc này. Sau phép khử, với mỗi $r$ hãy đếm các phần tử cơ sở không ở trong cặp nào có độ chênh nhỏ hơn $r$. Trang $6$ là giới hạn, vì không độ chênh nào lớn hơn $5$. Số chiều của nó là $60 - 2\operatorname{rank} d$, bằng tổng các số chiều của đối đồng điều.
:::

::: solution exr:spsq-lean-row
Nếu nguồn hoặc đích không ở trong hàng $0$, thì nó là một vật không. Nếu cả hai ở trong hàng $0$, thì $(p', q') = (p, q) + (2, -1)$ là sai, và vi phân bằng $0$ vì hình dạng của phức không có mũi tên nào ở đó.

```lean
import Mathlib

open CategoryTheory Limits

example {C : Type*} [Category C] [Abelian C]
    (E : E₂CohomologicalSpectralSequence C)
    (h : ∀ pq : ℤ × ℤ, pq.2 ≠ 0 → IsZero ((E.page 2).X pq))
    (pq pq' : ℤ × ℤ) : (E.page 2).d pq pq' = 0 := by
  by_cases h1 : pq.2 = 0
  · by_cases h2 : pq'.2 = 0
    · refine (E.page 2).shape _ _ fun hr => ?_
      have h3 := congrArg Prod.snd (show pq + (2, 1 - 2) = pq' from hr)
      simp [h1, h2] at h3
    · exact (h _ h2).eq_of_tgt _ _
  · exact (h _ h1).eq_of_src _ _
```
:::
