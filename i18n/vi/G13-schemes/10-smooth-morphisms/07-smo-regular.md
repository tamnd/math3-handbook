---
title: "Trơn và chính quy"
source: content/G13-schemes/10-smooth-morphisms/07-smo-regular.md
source_hash: "63617c6c"
translator: agent
reviewed_by: ""
---

## Các lược đồ chính quy

Một đa tạp đại số trên một trường đóng đại số là trơn tại một điểm nếu không gian tiếp xúc của nó có số chiều đúng (@def:tspc-smooth). Với một lược đồ, có hai cách nói điều này. Một trong hai cách không nhắc đến lược đồ cơ sở.

::: definition def:smo-regular (Lược đồ chính quy)
Một lược đồ Noether địa phương $X$ là *chính quy* tại một điểm $x$ nếu $\mathcal{O}_{X,x}$ là một vành địa phương chính quy (@def:rlr-regular-local). Nó là một **lược đồ chính quy** nếu nó chính quy tại mỗi điểm.
:::

::: lean def:smo-regular
:::

Vậy $\operatorname{Spec} A$ là chính quy khi và chỉ khi $A$ là một vành chính quy (@def:rlr-regular-ring). Theo một định lý của Serre, trên một lược đồ Noether chỉ cần xét các điểm đóng. A7 phát biểu định lý này mà không chứng minh (@sec:rlr-regular-rings), và ta không dùng nó.

Các lược đồ $\operatorname{Spec}\mathbb{Z}$, $\mathbb{A}^n_{\mathbb{Z}}$ và $\mathbb{A}^n_k$ là chính quy (@prop:rlr-polynomial). Chính quy là một tính chất của lược đồ $X$. Trơn là một tính chất của một cấu xạ $X \to S$. Trên một trường, ta có thể so sánh chúng, bằng số $\operatorname{rk}_x\Omega_{X/k} = \dim_{\kappa(x)}\Omega_{X/k} \otimes \kappa(x)$.

::: theorem thm:smo-regular (Trơn và chính quy trên một trường) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một lược đồ có kiểu hữu hạn địa phương trên một trường $k$, và cho $x \in X$.

1. Ta có
$$ \dim\mathcal{O}_{X,x} + \operatorname{trdeg}_k\kappa(x) \le \operatorname{rk}_x\Omega_{X/k} . $$ {#eq:smo-jacobian-criterion}
Dấu bằng xảy ra khi và chỉ khi $X$ trơn trên $k$ tại $x$. Khi đó cả hai vế là số chiều tương đối tại $x$.
2. Nếu $X$ trơn trên $k$ tại $x$ thì $X$ chính quy tại $x$.
3. Nếu $k$ là hoàn chỉnh và $X$ chính quy tại $x$ thì $X$ trơn trên $k$ tại $x$.
:::

::: proof
Ta có thể lấy $X = \operatorname{Spec} P/J$ với $P = k[x_1, \dots, x_n]$. Gọi $\mathfrak{q} \supseteq J$ là iđêan nguyên tố của $x$ trong $P$, và cho $R = P_{\mathfrak{q}}$ với iđêan tối đại $\mathfrak{m}$ và $\kappa = \kappa(x)$. Vành $R$ là chính quy (@prop:rlr-polynomial). Số chiều của nó là $n - \operatorname{trdeg}_k\kappa$ (@prop:mph-dimension). Với $f \in \mathfrak{m}$, gọi $D(f) \in \kappa^n$ là vectơ các giá trị của $\partial f/\partial x_i$ tại $x$. Quy tắc tích cho thấy $D$ bằng $0$ trên $\mathfrak{m}^2$, và $D : \mathfrak{m}/\mathfrak{m}^2 \to \kappa^n$ là $\kappa$-tuyến tính.

*Phần 1.* Gọi $\rho$ là số chiều của không gian sinh bởi tất cả các $D(f)$ với $f \in J$. Theo @prop:smo-jacobian, $\operatorname{rk}_x\Omega_{X/k} = n - \rho$. Chọn $f_1, \dots, f_\rho \in J$ sao cho các vectơ $D(f_i)$ độc lập tuyến tính. Khi đó các lớp của các $f_i$ trong $\mathfrak{m}/\mathfrak{m}^2$ cũng độc lập tuyến tính. Theo @prop:rlr-quotient, vành $R' = R/(f_1, \dots, f_\rho)$ là chính quy với số chiều $n - \operatorname{trdeg}_k\kappa - \rho$. Vành $\mathcal{O}_{X,x} = R/JR$ là một thương của $R'$. Điều này chứng minh bất đẳng thức.

Giả sử dấu bằng xảy ra. Vành $R'$ là một miền nguyên (@thm:rlr-domain), và một thương thực sự của một miền nguyên địa phương có số chiều hữu hạn thì có số chiều nhỏ hơn. Vậy $\mathcal{O}_{X,x} = R'$, tức là $JR = (f_1, \dots, f_\rho)R$. Vì $J$ hữu hạn sinh nên $J$ và $(f_1, \dots, f_\rho)$ trùng nhau sau khi ta làm cho một $h \in P \setminus \mathfrak{q}$ nào đó khả nghịch. Do đó gần $x$ lược đồ $X$ là một mảnh mở của $\operatorname{Spec} P/(f_1, \dots, f_\rho)$, và một định thức con cỡ $\rho \times \rho$ nào đó khác $0$ tại $x$. Theo @lem:smo-minor, $X$ trơn tại $x$ với số chiều tương đối $n - \rho$.

Ngược lại, cho $X$ trơn tại $x$. Khi đó ta có thể lấy một cách trình bày chuẩn, $J = (f_1, \dots, f_r)$, với một định thức con cỡ $r \times r$ khác $0$ tại $x$. Vậy $\rho = r$, các phần tử $f_1, \dots, f_r$ thỏa mãn cách chọn ở trên, và $\mathcal{O}_{X,x} = R'$. Do đó dấu bằng xảy ra.

*Phần 2.* Trong bước cuối, $\mathcal{O}_{X,x} = R'$ là chính quy.

*Phần 3.* Ta áp dụng @eq:smo-second cho $k \to \mathcal{O}_{X,x} \to \kappa$, và viết $\mathfrak{m}_x$ cho iđêan tối đại của $\mathcal{O}_{X,x}$. Dãy $\mathfrak{m}_x/\mathfrak{m}_x^2 \to \kappa \otimes \Omega_{X/k} \to \Omega_{\kappa/k} \to 0$ là khớp. Không gian thứ nhất có số chiều $\dim\mathcal{O}_{X,x}$, vì $X$ chính quy tại $x$. Không gian cuối có số chiều $\operatorname{trdeg}_k\kappa$ theo @prop:smo-fields, vì $k$ là hoàn chỉnh. Vậy $\operatorname{rk}_x\Omega_{X/k} \le \dim\mathcal{O}_{X,x} + \operatorname{trdeg}_k\kappa$. Cùng với phần 1, ta có dấu bằng, và $X$ trơn tại $x$.
:::

Phần 1 là tiêu chuẩn Jacobi trên một trường bất kỳ, tại một điểm bất kỳ. Cho $k$ là đóng đại số và $X$ là một đa tạp đại số với một điểm đóng $p$. Khi đó $\kappa(p) = k$, và $\Omega_{X/k} \otimes \kappa(p)$ là đối ngẫu của $T_pX$, theo @eq:smo-universal với $M = \kappa(p)$ và theo @thm:tspc-cotangent. Vậy $X$ trơn tại $p$ theo nghĩa của chương này khi và chỉ khi $\dim T_pX = \dim\mathcal{O}_{X,p}$. Đây là @def:tspc-smooth.

## Chính quy mà không trơn

::: example ex:smo-regular-not-smooth (Hai lược đồ trên $\mathbb{F}_p(t)$)
Cho $k = \mathbb{F}_p(t)$. Đa thức $x^p - t$ là bất khả quy trên $k$ (A5, @ex:sepn-xp-t).

1. Cho $X = \operatorname{Spec} k[x]/(x^p - t)$. Đây là phổ của trường $K = k(t^{1/p})$, nên $X$ là chính quy với số chiều $0$. Nhưng $\Omega_{X/k} = K\,dx$ có hạng $1$. Vậy $X$ không trơn trên $k$.
2. Cho $p$ lẻ và $X = \operatorname{Spec} k[x, y]/(f)$ với $f = y^2 - x^p + t$. Đa thức này theo $y$ là bất khả quy theo tiêu chuẩn Eisenstein với phần tử nguyên tố $x^p - t$ của $k[x]$, nên $X$ là nguyên. Các đạo hàm của $f$ là $0$ và $2y$. Vậy $X$ trơn tại mỗi điểm có $y \neq 0$, kể cả tại điểm tổng quát của nó, và nó chính quy ở đó. Với $y = 0$, ta có $x^p = t$. Đây là một điểm đóng duy nhất $z$ với $\kappa(z) = k(t^{1/p})$. Ở đó $\operatorname{rk}_z\Omega_{X/k} = 2$, và $X$ có số chiều $1$. Vậy $X$ không trơn tại $z$.

    Gọi $R$ là vành địa phương của mặt phẳng tại $z$. Iđêan tối đại $\mathfrak{m}$ của nó được sinh bởi $y$ và $x^p - t$, và $\dim R = 2$. Vậy hai phần tử này là một cơ sở của $\mathfrak{m}/\mathfrak{m}^2$. Ta có $f = y^2 - (x^p - t) \notin \mathfrak{m}^2$. Theo @cor:rlr-hypersurface, vành $\mathcal{O}_{X,z} = R/(f)$ là chính quy. Vậy $X$ chính quy tại mỗi điểm.
:::

Trường cơ sở là nguyên nhân. Trên $k' = k(s)$ với $s^p = t$, lược đồ thứ nhất trở thành $(x - s)^p = 0$, và lược đồ thứ hai trở thành $y^2 = (x - s)^p$. Lược đồ thứ nhất không rút gọn, và lược đồ thứ hai có một điểm kỳ dị tại $(s, 0)$. Tính trơn được bảo toàn qua mỗi phép đổi cơ sở (@prop:smo-permanence), còn tính chính quy thì không. Trong @fig:smo-regular, ta so sánh bốn trường hợp.

::: figure fig:smo-regular {fig=g13-smo-regular width=0.95}
Bốn lược đồ trên một trường hoàn chỉnh và trên $\mathbb{F}_p(t)$, với $p$ lẻ. Các cột cho biết lược đồ có chính quy hay không, nó có trơn hay không, và nó trở thành gì trên bao đóng đại số của trường cơ sở.
:::

Trong cả hai ví dụ, thay vào đó hãy lấy $t$ làm một tọa độ trên $\mathbb{F}_p$. Ví dụ thứ nhất cho đường thẳng với tọa độ $x$, và $t = x^p$. Trong ví dụ thứ hai, phương trình $t = x^p - y^2$ mô tả mặt phẳng afin với các tọa độ $x$ và $y$, và mặt phẳng này trơn trên $\mathbb{F}_p$. Nhưng phép chiếu lên đường thẳng $t$ không trơn tại điểm nào của đường cong $y = 0$, và đường cong này được ánh xạ lên cả đường thẳng $t$. Trong đặc số $0$, điều này không thể xảy ra với một ánh xạ từ một đa tạp đại số trơn (G7, @thm:tspc-generic-smooth).

::: check chk:smo-regular
1. Lược đồ $\operatorname{Spec}\mathbb{Z}[x]/(x^2 - 5)$ có chính quy tại điểm trên $2$ không? Nó có trơn trên $\mathbb{Z}$ ở đó không?
2. Cho $X$ trơn trên $k$. Chứng tỏ rằng $X$ là rút gọn, và $X$ là nguyên nếu nó còn liên thông và Noether. Dùng @thm:rlr-domain.
3. Cho $k = \mathbb{F}_2(t)$. Tại điểm nào thì đường cong $y^2 = x^3 + tx$ không trơn trên $k$? Chứng tỏ rằng nó chính quy ở đó.
4. Chứng minh phần 3 của @thm:smo-regular hỏng ở đâu với $x^p = t$?
:::
