---
title: "Trở lại đặc số 0"
source: content/G14-cohomology-of-schemes/11-characteristic-p/04-dgen-degeneration.md
source_hash: "9afd0670"
translator: agent
reviewed_by: ""
---

## Các phương trình có hệ số nguyên

Đường cong $y^2 = x^3 + x + 1$ trên $\mathbb{Q}$ có biệt thức $-16 \cdot 31$. Cũng phương trình này xác định một đường cong xạ ảnh trơn trên $\mathbb{Z}/p$ và trên $\mathbb{Z}/p^2$ với mỗi số nguyên tố $p \neq 2, 31$. Vậy nó là một thành viên của một họ trên vành $R = \mathbb{Z}[\frac{1}{62}]$, và mỗi thớ trên một số nguyên tố $p$ có một phép nâng lên $W_2(\mathbb{F}_p) = \mathbb{Z}/p^2$. Bây giờ ta làm điều này cho mọi lược đồ riêng trơn trong đặc số $0$ (@fig:dgen-spread). Một trường tổng quát không chỉ chứa các phân số, nên $R$ là một vành kiểu hữu hạn trên $\mathbb{Z}$.

::: figure fig:dgen-spread {fig=g14-dgen-spread width=0.95}
Mô hình của $y^2 = x^3 + x + 1$ trên một phần mở của $\operatorname{Spec}\mathbb{Z}$. Thớ $X$ trên điểm tổng quát $\eta$ là đường cong trong đặc số $0$. Các số nguyên tố $2$ và $31$ bị bỏ đi. Thớ trên một số nguyên tố $p$ còn lại có phép nâng trên $\mathbb{Z}/p^2$. Khung cho thấy phép nâng này với $p = 5$.
:::

::: lemma lem:dgen-model (Một mô hình riêng trơn) {lean="none: phát biểu cần các lược đồ riêng trơn có mô hình trên một vành kiểu hữu hạn, và ta không tìm thấy phép trải rộng trong Mathlib"}
Cho $K$ là một trường có đặc số $0$, cho $X$ trơn và riêng trên $K$, và cho $n \geq 0$ với $\Omega^{n+1}_{X/K} = 0$. Có một vành con $R \subset K$ kiểu hữu hạn trên $\mathbb{Z}$ và một lược đồ riêng trơn $X_R$ trên $R$ với $X_R \times_R K \cong X$, sao cho:

1. $R$ trơn trên $\mathbb{Z}$, số $n!$ khả nghịch trong $R$, và $\Omega^{n+1}_{X_R/R} = 0$.
2. Cho $X$ xạ ảnh và $\mathcal{L}$ dồi dào trên $X$. Khi đó ta có thể chọn $X_R$ cùng với một bó khả nghịch $\mathcal{L}_R$ sao cho bó này cho ta $\mathcal{L}$ trên $K$ và là dồi dào trên mỗi thớ của $X_R$ trên $R$.
:::

Chứng minh thu thập hữu hạn phương trình và thu nhỏ $\operatorname{Spec} R$ hữu hạn lần. Thu nhỏ có nghĩa là thay $R$ bằng $R_a$ với một $a \in R$ khác $0$. Khi đọc lần đầu, bạn có thể bỏ qua chứng minh này với $X$ xạ ảnh, vì ở đó các phương trình của $X$ trong $\mathbb{P}^N$ làm cho khẳng định dễ chấp nhận.

::: proof
*Lược đồ.* Phủ $X$ bằng hữu hạn tập mở afin $U_\lambda$ có các vành trơn chuẩn trên $K$ (@def:smo-smooth). Như trong phần 1 của lời giải của @exr:mph-ax, lược đồ $X$ được mô tả bởi hữu hạn đa thức và đồng nhất thức trên $K$. Ta thêm ba thứ vào các dữ liệu này. Thứ nhất là một nghịch đảo của mỗi định thức con Jacobi trong định nghĩa của “trơn chuẩn”. Thứ hai là các vành của các giao $U_\lambda \cap U_\mu$, vốn là afin. Thứ ba, với mỗi phần tử sinh của một vành như vậy, là một biểu thức $\sum_\nu a_\nu b_\nu$ với $a_\nu \in \mathcal{O}(U_\lambda)$ và $b_\nu \in \mathcal{O}(U_\mu)$. Biểu thức này tồn tại theo @prop:vlc-cover, vì $X$ là tách. Gọi $R \subset K$ là vành sinh bởi tất cả các hệ số. Trên $R$, các dữ liệu cho ta một lược đồ $X_R$ kiểu hữu hạn với $X_R \times_R K \cong X$. Nó trơn, vì các mảnh của nó trơn chuẩn, và tách theo @prop:vlc-cover. Bó $\Omega^{n+1}_{X_R/R}$ là tự do địa phương. Nó bằng $0$ trên $K$, do đó bằng $0$ trên trường các thương $K_0$ của $R$, do đó bằng $0$ trên $X_R$ sau một lần thu nhỏ (@cor:mph-generic-image).

*Tính riêng.* Lược đồ $X$ là chính quy (@thm:smo-regular), và các vành địa phương chính quy là các miền nguyên (@thm:rlr-domain). Vậy các thành phần liên thông của $X$ là nguyên. Theo @exr:prj-chow, mỗi thành phần là ảnh của một lược đồ xạ ảnh trên $K$. Gọi $\pi : X^\ast \to X$ là hợp rời của các cấu xạ này. Ta thêm vào các dữ liệu các phương trình của các thành phần của $X^\ast$ trong các không gian xạ ảnh, và cấu xạ $\pi$. Điều này cho ta $\pi_R : X^\ast_R \to X_R$ với $X^\ast_R$ riêng trên $R$. Vì $\pi$ là toàn ánh, $\pi_R$ trên $K_0$ cũng vậy (@exr:fpr-surjective), và theo @prop:mph-spreading, nó là toàn ánh sau một lần thu nhỏ. Với mỗi lược đồ $T$ trên $R$, một tập đóng trong $X_R \times_R T$ là ảnh của nghịch ảnh của nó trong $X^\ast_R \times_R T$, nên ảnh của nó trong $T$ là đóng. Vậy $X_R$ là riêng trên $R$.

*Phần 1.* Vành $R$ là một miền nguyên với $\mathbb{Z} \subset R$, nên nó phẳng trên $\mathbb{Z}$ (@prop:flt-dedekind). Vành địa phương của nó tại điểm tổng quát là trường $K_0$. Theo phần 3 của @thm:smo-regular, $\operatorname{Spec}(R \otimes \mathbb{Q})$ trơn trên $\mathbb{Q}$ tại điểm này. Theo @thm:flm-smooth và phần 2 của @cor:flm-smooth-locus, $R$ trơn trên $\mathbb{Z}$ trên một tập mở khác rỗng. Vậy ta có thể thu nhỏ, và ta cũng có thể làm cho $n!$ khả nghịch.

*Phần 2.* Chọn các $U_\lambda$ đủ nhỏ để $\mathcal{L}$ là tầm thường trên mỗi tập đó. Thêm vào các dữ liệu các hàm chuyển của $\mathcal{L}$, các nghịch đảo của chúng, và quy tắc đối chu trình. Chúng xác định $\mathcal{L}_R$. Gọi $X_0$ và $\mathcal{L}_0$ là các thu hẹp lên $K_0$. Với mỗi bó mạch lạc $\mathcal{F}$ trên $X_0$, nhóm $H^i(X_0, \mathcal{F} \otimes \mathcal{L}_0^m) \otimes_{K_0} K$ là nhóm tương ứng trên $X$ (@thm:cech-flat-base-change). Vậy $\mathcal{L}_0$ là dồi dào theo @thm:sfin-ample. Theo @thm:lbd-ample, có $e \geq 1$ và một phép nhúng $u_0 : X_0 \to \mathbb{P}^N$ trên $K_0$ với $u_0^\ast\mathcal{O}(1) \cong \mathcal{L}_0^e$. Phép nhúng này là đóng, vì $X_0$ là riêng, nên nó hữu hạn. Nó được cho bởi $N + 1$ lát cắt của $\mathcal{L}_0^e$ không có không điểm chung. Sau một lần thu nhỏ, chúng là các lát cắt của $\mathcal{L}_R^e$ không có không điểm chung (@cor:mph-generic-image). Vậy chúng xác định $u : X_R \to \mathbb{P}^N_R$ với $u^\ast\mathcal{O}(1) \cong \mathcal{L}_R^e$. Theo @prop:mph-spreading, $u$ là hữu hạn sau một lần thu nhỏ. Trên một thớ $X_s$, bó $\mathcal{L}_s^e$ là phép kéo lùi của $\mathcal{O}(1)$ bởi một cấu xạ hữu hạn. Vậy $\mathcal{L}_s^e$ là dồi dào (@prop:sfin-ample-finite), và $\mathcal{L}_s$ cũng vậy (@lem:lbd-ample-rules).
:::

Công cụ thứ hai nói rằng đối đồng điều không nhảy trên một tập mở nhỏ.

::: lemma lem:dgen-generic (Đối đồng điều không đổi) {lean="none: ta không tìm thấy trong Mathlib sự so sánh một phức phẳng với một phức các môđun xạ ảnh hữu hạn sinh"}
Cho $R$ là một miền nguyên Noether và $D^\bullet$ là một phức bị chặn các $R$-môđun phẳng, với đối đồng điều hữu hạn sinh và $D^m = 0$ khi $m < 0$. Có một $a \in R$ khác $0$ sao cho mọi $H^m(D^\bullet)_a$ đều tự do trên $R_a$, và $H^m(D^\bullet \otimes_R M) \cong H^m(D^\bullet) \otimes_R M$ với mọi $m$ và mọi môđun $M$ trên $R_a$.
:::

::: proof
Theo @lem:cohb-perfect, ta có thể thay $D^\bullet$ bằng một phức bị chặn $K^\bullet$ gồm các môđun hữu hạn sinh. Theo @thm:flm-generic-freeness, có một $a$ sao cho mọi $K^m_a$, mọi ảnh $B^m_a$ của các vi phân và mọi $H^m(K^\bullet)_a$ đều tự do. Khi đó các dãy $0 \to B^m \to Z^m \to H^m \to 0$ và $0 \to Z^m \to K^m \to B^{m+1} \to 0$ chẻ ra trên $R_a$. Vậy $K^\bullet_a$ là tổng của phức các $H^m_a$ với vi phân $0$ và của các phức $B^m_a \to B^m_a$ với ánh xạ đồng nhất. Tích tensor với $M$ bảo toàn điều này.
:::

## Sự suy biến

::: theorem thm:dgen-degeneration (Sự suy biến trong đặc số 0) {lean="none: phát biểu dùng phức các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $X$ trơn và riêng trên một trường $K$ có đặc số $0$. Khi đó dãy phổ từ Hodge đến de Rham của $X$ suy biến tại $E_1$, và
$$ \dim_K H^m_{\mathrm{dR}}(X/K) = \sum_{i+j=m} h^{i,j}(X) \qquad \text{với mọi } m . $$ {#eq:dgen-char-zero}
:::

::: proof
Cho $X_R$ là một mô hình như trong @lem:dgen-model, với $n = \dim X$, và cho $\mathfrak{U}$ là một phủ afin hữu hạn của $X_R$. Các dạng $\Omega^\bullet_{X_R/R}$ là một phức; chứng minh của @lem:adrc-differential dùng được trên mọi vành cơ sở. Xét các phức Čech $\check{C}^\bullet(\mathfrak{U}, \Omega^i_{X_R/R})$ và phức toàn phần $\check{C}^\bullet(\mathfrak{U}, \Omega^\bullet_{X_R/R})$. Các phức này bị chặn, và các hạng tử của chúng phẳng trên $R$, vì $X_R$ trơn và $\Omega^i$ là tự do địa phương. Các nhóm $H^j(X_R, \Omega^i_{X_R/R})$ là hữu hạn sinh (@thm:sfin-proper). Theo dãy phổ của một phức kép (@thm:dbcx-double), đối đồng điều của phức toàn phần cũng là hữu hạn sinh. Vậy theo @lem:dgen-generic, ta có thể thu nhỏ $R$ sao cho tất cả các nhóm này là tự do và giao hoán với mọi phép đổi cơ sở.

Phép đổi cơ sở của các phức Čech đến một trường $\kappa$ trên $R$ cho ta các phức Čech của $X_R \times_R \kappa$. Với $\kappa = K$, đây là $X$. Vậy với mỗi điểm $s \in \operatorname{Spec} R$,
$$ h^{i,j}(X_s) = h^{i,j}(X) , \qquad \dim_{\kappa(s)} H^m_{\mathrm{dR}}(X_s/\kappa(s)) = \dim_K H^m_{\mathrm{dR}}(X/K) . $$ {#eq:dgen-constant}

Cho $s$ là một điểm đóng. Trường thặng dư $\kappa(s)$ của nó là hữu hạn (@prop:mph-closed-points), nên nó hoàn chỉnh và có một đặc số $p$ nào đó. Vì $n!$ khả nghịch trong $R$, ta có $p > n$. Iđêan $p\,W_2(\kappa(s))$ có bình phương bằng $0$, và $\operatorname{Spec} W_2(\kappa(s))$ chỉ có một điểm. Vành $R$ trơn trên $\mathbb{Z}$. Vậy theo phần 1 của @thm:smo-lifting, đồng cấu $R \to \kappa(s)$ nâng được thành một đồng cấu $R \to W_2(\kappa(s))$. Khi đó $X_R \times_R W_2(\kappa(s))$ là một phép nâng của $X_s$. Theo phần 1 của @lem:dgen-model, bó $\Omega^{n+1}_{X_R/R}$ bằng $0$. Thu hẹp của nó lên $X_s$ là $\Omega^{n+1}_{X_s/\kappa(s)}$, nên $\dim X_s \leq n < p$. Theo @cor:dgen-degeneration-p, các số chiều của $X_s$ thỏa mãn @eq:dgen-char-zero. Theo @eq:dgen-constant, các số chiều của $X$ cũng vậy. Phần 2 của @thm:adrc-spectral cho ta sự suy biến.
:::

Vậy mọi dạng toàn cục trên một lược đồ riêng trơn $X$ trong đặc số $0$ đều đóng: đây là $d_1 = 0$ trên $E_1^{i,0}$. Tính đối xứng $h^{i,j} = h^{j,i}$ với $K = \mathbb{C}$ không phải là một kết quả của phương pháp này. Nó là một chủ đề của cuốn sách về hình học phức (G15).

## Một định lý triệt tiêu

Lấy một bó khả nghịch $\mathcal{M}$ trên $X$. Cấu xạ Frobenius tuyệt đối thay các hàm chuyển $g$ của $\mathcal{M}$ bằng $g^p$, nên phép kéo lùi của $\mathcal{M}$ bởi cấu xạ này là $\mathcal{M}^p$. Định lý Deligne và Illusie cho phép ta so sánh $\mathcal{M}$ với $\mathcal{M}^p$. Với $\mathcal{M}$ dồi dào, ta biết đối đồng điều của các lũy thừa lớn từ @thm:sfin-ample.

::: lemma lem:dgen-power (Từ một bó đến lũy thừa của nó) {lean="none: phát biểu dùng đối đồng điều của các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $k$ là một trường hoàn chỉnh có đặc số $p$, cho $X$ trơn và riêng trên $k$ với một phép nâng lên $W_2(k)$ và $\dim X < p$, và cho $\mathcal{M}$ khả nghịch trên $X$. Khi đó với mọi $m$,
$$ \sum_{i+j=m} \dim_k H^j(X, \Omega^i_X \otimes \mathcal{M}) \leq \sum_{i+j=m} \dim_k H^j(X, \Omega^i_X \otimes \mathcal{M}^p) . $$ {#eq:dgen-power}
:::

::: proof
Đặt $\mathcal{M}' = W^\ast\mathcal{M}$ trên $X'$, nên $F^\ast\mathcal{M}' \cong \mathcal{M}^p$. Tích tensor với $\mathcal{M}'$ trên $\mathcal{O}_{X'}$ là khớp. Vậy @eq:dgen-decomposition cho ta
$$ \bigoplus_i (\Omega^i_{X'} \otimes \mathcal{M}')[-i] \cong F_\ast\Omega^\bullet_X \otimes \mathcal{M}' . $$ {#eq:dgen-twisted}
Siêu đối đồng điều bậc $m$ của vế trái là $\bigoplus_i H^{m-i}(X', \Omega^i_{X'} \otimes \mathcal{M}')$. Như trong phần 3 của @lem:dgen-twist, số chiều của nó là vế trái của @eq:dgen-power. Vế phải của @eq:dgen-twisted là một phức có các hạng tử $F_\ast(\Omega^i_X \otimes \mathcal{M}^p)$, theo công thức chiếu (@prop:cech-projection). Đối đồng điều của chúng trên $X'$ là đối đồng điều của $\Omega^i_X \otimes \mathcal{M}^p$ trên $X$, vì $F$ là một phép đồng phôi. Theo @prop:adrc-cech và đoạn văn sau nó, ta có thể tính siêu đối đồng điều bằng các đối xích Čech. Theo @thm:dbcx-double, số chiều của nó ở bậc $m$ không vượt quá vế phải của @eq:dgen-power.
:::

::: theorem thm:dgen-vanishing (Kodaira, Akizuki, Nakano) {lean="none: phát biểu dùng đối đồng điều của các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $X$ trơn và xạ ảnh trên một trường $k$, với $\dim X \leq n$, và cho $\mathcal{L}$ dồi dào trên $X$. Giả sử một trong hai điều kiện sau đúng:

- đặc số của $k$ là $0$; hoặc
- $k$ hoàn chỉnh có đặc số $p > n$, và $X$ có một phép nâng lên $W_2(k)$.

Khi đó
$$ H^j(X, \Omega^i_X \otimes \mathcal{L}) = 0 \qquad \text{với } i + j > n . $$ {#eq:dgen-vanishing}
Nếu mọi thành phần của $X$ có số chiều $n$ thì ta cũng có $H^j(X, \Omega^i_X \otimes \mathcal{L}^{-1}) = 0$ với $i + j < n$.
:::

Đây là **định lý triệt tiêu Kodaira-Akizuki-Nakano**.

::: proof
*Đặc số $p$.* Theo @thm:sfin-ample, có một $r$ sao cho $H^j(X, \Omega^i_X \otimes \mathcal{L}^{p^r}) = 0$ với mọi $i$ và mọi $j > 0$. Với $j = 0$ và $i > n$, nhóm này bằng $0$ vì $\Omega^i_X = 0$. Vậy với $m > n$, vế phải của @eq:dgen-power bằng $0$ khi $\mathcal{M} = \mathcal{L}^{p^{r-1}}$. Do đó vế trái bằng $0$. Ta lặp lại điều này với $\mathcal{M} = \mathcal{L}^{p^{r-2}}$, và sau $r$ bước ta đến $\mathcal{L}$.

*Đặc số $0$.* Lấy $X_R$ và $\mathcal{L}_R$ từ @lem:dgen-model. Như trong chứng minh của @thm:dgen-degeneration, ta có thể thu nhỏ $R$ sao cho $H^j(X_R, \Omega^i_{X_R/R} \otimes \mathcal{L}_R)$ là tự do và giao hoán với phép đổi cơ sở. Một điểm đóng $s$ cho ta một thớ $X_s$ có một phép nâng, với $\dim X_s \leq n < p$ và với $\mathcal{L}_s$ dồi dào. Vậy $X_s$ là xạ ảnh (@thm:lbd-ample), và trường hợp thứ nhất áp dụng được cho nó. Hạng của mỗi môđun tự do với $i + j > n$ là $0$.

*Dạng đối ngẫu.* Tích của các dạng cho ta $(\Omega^i_X)^\vee \otimes \omega_X \cong \Omega^{n-i}_X$. Theo @cor:sdua-smooth với $\mathcal{E} = \Omega^i_X \otimes \mathcal{L}^{-1}$, nhóm $H^j(X, \Omega^i_X \otimes \mathcal{L}^{-1})$ là đối ngẫu của $H^{n-j}(X, \Omega^{n-i}_X \otimes \mathcal{L})$. Nếu $i + j < n$ thì $(n - i) + (n - j) > n$.
:::

Với $i = n$, định lý nói rằng $H^j(X, \omega_X \otimes \mathcal{L}) = 0$ với mọi $j > 0$. Nếu $\omega_X^{-1}$ dồi dào, ta có thể lấy $\mathcal{L} = \omega_X^{-1}$. Khi đó $H^j(X, \mathcal{O}_X) = 0$ với mọi $j > 0$.

::: example ex:dgen-bott (Không gian xạ ảnh)
Cho $X = \mathbb{P}^n$ và $\mathcal{L} = \mathcal{O}(m)$ với $m > 0$. Công thức Bott (@thm:cpsp-bott) nói rằng $H^j(X, \Omega^i(m)) = 0$ với mọi $j > 0$, và $H^0(X, \Omega^i(m)) \neq 0$ khi và chỉ khi $m > i$. Vậy định lý đúng cho $\mathbb{P}^n$ trên mọi trường. Với $n = 2$ và $m = 1, 2, 3$, các số $h^0(\Omega^i(m))$ là

| $m$ | $i = 0$ | $i = 1$ | $i = 2$ |
|---|---|---|---|
| $1$ | $3$ | $0$ | $0$ |
| $2$ | $6$ | $3$ | $0$ |
| $3$ | $10$ | $8$ | $1$ |

Ô ứng với $\Omega^2(3) \cong \mathcal{O}$ có $i + j = 2 = n$. Vậy trong định lý, ta không thể thay $i + j > n$ bằng $i + j \geq n$.
:::

## Điều gì có thể không đúng trong đặc số p

Khi không có phép nâng, cả hai định lý đều không còn đúng cho các mặt. Mumford đã tìm được các mặt xạ ảnh trơn có các dạng toàn cục bậc $1$ không đóng [@deligneillusie1987, Nhận xét 2.6 (i)]. Khi đó $d_1 \neq 0$. Raynaud và Szpiro đã dựng các mặt xạ ảnh trơn với một bó dồi dào $\mathcal{L}$ và $H^1(X, \mathcal{L}^{-1}) \neq 0$ [@deligneillusie1987, Nhận xét 2.10 (ii)]. Ta không dựng các ví dụ này ở đây, và ta chỉ biết chúng qua lời tường thuật của Deligne và Illusie. Theo các định lý của ta, các mặt như vậy không có phép nâng lên $W_2(k)$ khi $p \geq 3$. Deligne và Illusie nói điều này với mọi $p$.

::: check chk:dgen-degeneration

1. Chứng minh của @thm:dgen-degeneration dùng một điểm đóng $s$. Vì sao một điểm là đủ?
2. Cho $X \subset \mathbb{P}^3$ là một mặt bậc bốn trơn trong đặc số $0$. Tìm $h^1(X, \mathcal{L}^{-1})$, và tìm $h^j(X, \mathcal{L})$ với $j > 0$, khi $\mathcal{L}$ dồi dào. Dùng $\omega_X \cong \mathcal{O}_X$.
3. Kiểm tra @eq:dgen-power với $X = \mathbb{P}^1$, $\mathcal{M} = \mathcal{O}(1)$ và mọi $m$. Nó nói gì với $\mathcal{M} = \mathcal{O}(-1)$?
4. Vì sao bổ đề về các lũy thừa không cho thấy rằng $H^j(X, \Omega^i_X \otimes \mathcal{L}) = 0$ với mọi $j > 0$?
:::
