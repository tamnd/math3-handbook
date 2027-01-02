---
title: "Thành hệ lớp"
source: content/T6-class-field-theory/02-class-formations/04-clfm-class-formations.md
source_hash: "fde71c7d"
translator: agent
reviewed_by: ""
---

Định lý của Tate cần hai sự kiện cho một nhóm hữu hạn và mọi nhóm con của nó. Trong lý thuyết trường lớp, các sự kiện này đến cùng lúc từ cả một tháp mở rộng. Một thành hệ lớp gói tháp đó vào một nhóm profinite. Nó cũng cố định phần tử sinh $u$ của mỗi tầng bằng một số, bất biến, và điều này loại bỏ sự lựa chọn của @pit:clfm-tate-choice.

## Ngôn ngữ của các trường

Cho $G$ là một nhóm profinite, và cho $C$ là một $G$-môđun rời rạc (@def:grco-discrete). Ta dùng một ngôn ngữ của các trường. Các nhóm con mở của $G$ được viết là $G_K$, và ta gọi chỉ số $K$ là một *trường*. Ta viết $K \subseteq L$ khi $G_L \subseteq G_K$, và $[L : K] = [G_K : G_L]$, một số hữu hạn. Cặp $L/K$ là một *tầng*. Tầng này là *chuẩn tắc* khi $G_L$ là một nhóm con chuẩn tắc của $G_K$, và khi đó
$$ \operatorname{Gal}(L/K) = G_K/G_L , \qquad C_K = C^{G_K} , \qquad H^q(L/K) = H^q(\operatorname{Gal}(L/K), C_L) . $$
Nhóm $\operatorname{Gal}(L/K)$ tác động lên $C_L$, vì $G_L$ giữ cố định mỗi phần tử của $C_L$, và $C_L^{\operatorname{Gal}(L/K)} = C_K$. Các trường $K'$ với $K \subseteq K' \subseteq L$ tương ứng với các nhóm con $\operatorname{Gal}(L/K') = G_{K'}/G_L$ của $\operatorname{Gal}(L/K)$, và $L/K'$ lại là chuẩn tắc. Ta viết $\widehat{H}^q(L/K)$ cho các nhóm Tate của $\operatorname{Gal}(L/K)$ với giá trị trong $C_L$.

Với một tầng chuẩn tắc $L/K$, chuẩn là $N_{L/K} = \sum_{s \in \operatorname{Gal}(L/K)} s \colon C_L \to C_K$. Vậy $\widehat{H}^0(L/K) = C_K/N_{L/K}C_L$.

Cho $\Omega/k$ là một mở rộng Galois của các trường với $\Omega$ đếm được, và cho $G = \operatorname{Gal}(\Omega/k)$. Theo @thm:igal-fundamental, các nhóm con mở của $G$ là các nhóm $\operatorname{Gal}(\Omega/K)$ của các mở rộng hữu hạn $K$ của $k$ trong $\Omega$, và chỉ số là bậc. Vậy khi đó các trường của $G$ là các trường theo nghĩa thông thường. Ngôn ngữ này đến từ đây.

Với hai tầng chuẩn tắc với $K \subseteq L \subseteq M$, ánh xạ nâng là một ánh xạ $\inf\colon H^q(L/K) \to H^q(M/K)$, vì $\operatorname{Gal}(L/K)$ là thương của $\operatorname{Gal}(M/K)$ theo $\operatorname{Gal}(M/L)$ và $C_L = C_M^{\operatorname{Gal}(M/L)}$. Với các trường $K \subseteq K' \subseteq L$ với $L/K$ chuẩn tắc, ánh xạ hạn chế là một ánh xạ $\operatorname{res}\colon H^q(L/K) \to H^q(L/K')$, và ánh xạ đối hạn chế là một ánh xạ $\operatorname{cor}\colon H^q(L/K') \to H^q(L/K)$.

## Các tiên đề

::: definition def:clfm-formation (Thành hệ lớp) {lean="none: Mathlib không có thành hệ lớp"}
Một **thành hệ lớp** (class formation) là một nhóm profinite $G$ cùng với một $G$-môđun rời rạc $C$ và, với mỗi tầng chuẩn tắc $L/K$, một đẳng cấu
$$ \operatorname{inv}_{L/K} \colon H^2(L/K) \to \tfrac{1}{[L : K]}\mathbb{Z}/\mathbb{Z} , $$
gọi là *bất biến*, có các tính chất sau.

1. $H^1(L/K) = 0$ với mỗi tầng chuẩn tắc $L/K$.
2. Cho $K \subseteq L \subseteq M$, với $L/K$ và $M/K$ chuẩn tắc. Khi đó $\operatorname{inv}_{M/K}(\inf x) = \operatorname{inv}_{L/K}(x)$ với $x \in H^2(L/K)$.
3. Cho $K \subseteq K' \subseteq L$, với $L/K$ chuẩn tắc. Khi đó $\operatorname{inv}_{L/K'}(\operatorname{res} x) = [K' : K]\operatorname{inv}_{L/K}(x)$ với $x \in H^2(L/K)$.
:::

Tiên đề 2 nói rằng các bất biến của mọi tầng trên $K$ khớp với nhau. Vì $\operatorname{inv}_{L/K}$ là đơn ánh, tiên đề 2 cũng cho thấy ánh xạ nâng là đơn ánh trên $H^2$. Tiên đề 3 nói bất biến thay đổi như thế nào khi trường cơ sở lớn lên. Trong ví dụ dưới đây, thừa số $[K' : K]$ xuất hiện vì Frobenius của $K'$ là lũy thừa bậc $[K' : K]$ của Frobenius của $K$.

::: example ex:clfm-zhat (Thành hệ lớp của các trường hữu hạn)
Cho $G = \widehat{\mathbb{Z}}$, và cho $C = \mathbb{Z}$ với tác động tầm thường. Các nhóm con mở của $\widehat{\mathbb{Z}}$ là các nhóm $m\widehat{\mathbb{Z}}$ với $m \geq 1$, nên các trường là $K_m$ với $G_{K_m} = m\widehat{\mathbb{Z}}$. Với một trường hữu hạn $k$, trường $K_m$ là mở rộng $k_m$ bậc $m$, và $G = G_k$ như trong Mục 2.1.

Ở đây $K_m \subseteq K_n$ khi và chỉ khi $m \mid n$, với $[K_n : K_m] = n/m$. Mọi tầng đều chuẩn tắc, vì $\widehat{\mathbb{Z}}$ là abel. Nhóm $\operatorname{Gal}(K_n/K_m) = m\widehat{\mathbb{Z}}/n\widehat{\mathbb{Z}}$ là nhóm cyclic cấp $n/m$, với phần tử sinh $F_{K_m} = m + n\widehat{\mathbb{Z}}$. Ta gọi nó là Frobenius của $K_m$. Mọi $C_K$ đều bằng $\mathbb{Z}$, và chuẩn $N_{K_n/K_m}$ là phép nhân với $n/m$.

Theo @eq:clfm-model-groups, $H^1(K_n/K_m) = 0$, và $\delta$ là một đẳng cấu từ các đặc trưng của $\operatorname{Gal}(K_n/K_m)$ lên $H^2(K_n/K_m)$. Đặt
$$ \operatorname{inv}_{K_n/K_m}(\delta\chi) = \chi(F_{K_m}) . $$ {#eq:clfm-zhat-inv}
Một đặc trưng của một nhóm cyclic được cho bởi giá trị của nó tại một phần tử sinh, và mỗi giá trị trong $\frac{m}{n}\mathbb{Z}/\mathbb{Z}$ đều xuất hiện. Vậy $\operatorname{inv}_{K_n/K_m}$ là một đẳng cấu lên $\frac{1}{[K_n : K_m]}\mathbb{Z}/\mathbb{Z}$.

Tiên đề 2. Ánh xạ nâng là một ánh xạ của các phức đối xích, tự nhiên theo môđun. Vậy nó giao hoán với đồng cấu nối $\delta$ của $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ theo @prop:lexh-natural. Vậy $\inf \delta\chi = \delta(\chi \circ \pi)$, trong đó $\pi\colon \operatorname{Gal}(K_{n'}/K_m) \to \operatorname{Gal}(K_n/K_m)$ là phép chiếu với $n \mid n'$. Phép chiếu gửi $m + n'\widehat{\mathbb{Z}}$ đến $m + n\widehat{\mathbb{Z}}$, nên $(\chi \circ \pi)(F_{K_m}) = \chi(F_{K_m})$.

Tiên đề 3. Ánh xạ hạn chế giao hoán với $\delta$ (@prop:tcoh-cor-res), nên $\operatorname{res} \delta\chi = \delta(\chi|_{\operatorname{Gal}(K_n/K_{m'})})$ với $m \mid m' \mid n$. Frobenius của $K_{m'}$ là $m' + n\widehat{\mathbb{Z}} = \frac{m'}{m}F_{K_m}$, và $\frac{m'}{m} = [K_{m'} : K_m]$. Vậy
$$ \operatorname{inv}_{K_n/K_{m'}}(\operatorname{res}\delta\chi) = \chi\big([K_{m'} : K_m]F_{K_m}\big) = [K_{m'} : K_m]\,\operatorname{inv}_{K_n/K_m}(\delta\chi) . $$
Vậy $(\widehat{\mathbb{Z}}, \mathbb{Z})$ là một thành hệ lớp. Ta kiểm tra mọi dấu của chương trên nó.
:::

Hình ở đầu chương, @fig:clfm-formation, cho thấy các trường $K_m$ với $m \mid 12$ của thành hệ lớp này, cùng với các nhóm $H^2$ của chúng trên $K_{12}$.

## Lớp cơ bản

::: definition def:clfm-fundamental-class (Lớp cơ bản) {lean="none: Mathlib không có thành hệ lớp"}
Cho $L/K$ là một tầng chuẩn tắc của một thành hệ lớp. **Lớp cơ bản của thành hệ lớp** (fundamental class of a class formation) tại tầng $L/K$ là lớp $u_{L/K} \in H^2(L/K)$ với
$$ \operatorname{inv}_{L/K}(u_{L/K}) = \frac{1}{[L : K]} + \mathbb{Z} . $$
:::

Lớp này tồn tại và duy nhất, vì $\operatorname{inv}_{L/K}$ là một đẳng cấu. Nó sinh ra $H^2(L/K)$, một nhóm cyclic cấp $[L : K]$. Với $(\widehat{\mathbb{Z}}, \mathbb{Z})$, lớp cơ bản của $K_n/K_m$ là $\delta\chi_0$ với $\chi_0(F_{K_m}) = \frac{m}{n}$. Đây là lớp $u = \delta\chi_0$ của Mục 2.1.

::: proposition prop:clfm-fundamental-class (Các lớp cơ bản trong một tháp) {lean="none: Mathlib không có thành hệ lớp"}
Cho $K \subseteq K' \subseteq L \subseteq M$ là các trường, với $L/K$ và $M/K$ chuẩn tắc. Khi đó

1. $\operatorname{res} u_{L/K} = u_{L/K'}$;
2. $\inf u_{L/K} = [M : L]\, u_{M/K}$;
3. $\operatorname{cor} u_{L/K'} = [K' : K]\, u_{L/K}$.
:::

::: proof
Phần 1. Theo tiên đề 3, $\operatorname{inv}_{L/K'}(\operatorname{res} u_{L/K}) = [K' : K]/[L : K] = 1/[L : K']$. Đây là bất biến của $u_{L/K'}$, và $\operatorname{inv}_{L/K'}$ là đơn ánh.

Phần 2. Theo tiên đề 2, $\operatorname{inv}_{M/K}(\inf u_{L/K}) = 1/[L : K] = [M : L]/[M : K]$, và đây là bất biến của $[M : L]u_{M/K}$.

Phần 3. Theo phần 1 và @prop:tcoh-cor-res, $\operatorname{cor} u_{L/K'} = \operatorname{cor}\operatorname{res} u_{L/K} = [K' : K]u_{L/K}$.
:::

::: proposition prop:clfm-cor (Bất biến và ánh xạ đối hạn chế) {lean="none: Mathlib không có thành hệ lớp"}
Cho $K \subseteq K' \subseteq L$ là các trường với $L/K$ chuẩn tắc. Khi đó $\operatorname{inv}_{L/K}(\operatorname{cor} x) = \operatorname{inv}_{L/K'}(x)$ với mọi $x \in H^2(L/K')$.
:::

::: proof
Lớp $u_{L/K'}$ sinh ra $H^2(L/K')$, nên $x = k u_{L/K'}$ với một số nguyên $k$. Theo phần 3 của @prop:clfm-fundamental-class,
$$ \operatorname{inv}_{L/K}(\operatorname{cor} x) = k[K' : K]\operatorname{inv}_{L/K}(u_{L/K}) = \frac{k[K' : K]}{[L : K]} = \frac{k}{[L : K']} = \operatorname{inv}_{L/K'}(x) . $$
:::

Các phần 1 và 2 là các tiên đề 3 và 2, phát biểu bằng các lớp cơ bản. Phần 3 và @prop:clfm-cor là các hệ quả. Chứng minh của chúng dùng phần 1, quy tắc $\operatorname{cor} \circ \operatorname{res} = [K' : K]$ của @prop:tcoh-cor-res, và sự kiện rằng ánh xạ hạn chế là toàn ánh giữa các nhóm cyclic $H^2(L/K)$ và $H^2(L/K')$. Milne làm việc với một ánh xạ $\operatorname{inv}_K$ duy nhất trên hợp của các nhóm $H^2(L/K)$ trên mọi $L$ chuẩn tắc [@milne2020, Chapter III, Section 2]. Tiên đề 2 là điều làm cho các ánh xạ $\operatorname{inv}_{L/K}$ ghép lại thành một ánh xạ như vậy.

## Mỗi tầng thỏa mãn các giả thiết của Tate

::: remark rem:clfm-layer-tate
Cho $L/K$ là một tầng chuẩn tắc của một thành hệ lớp, với $G = \operatorname{Gal}(L/K)$. Mỗi nhóm con $H$ của $G$ là $\operatorname{Gal}(L/K')$ với một trường $K'$ nằm giữa $K$ và $L$, và $L/K'$ là chuẩn tắc. Theo tiên đề 1, $H^1(H, C_L) = 0$. Nhóm $H^2(H, C_L) = H^2(L/K')$ là nhóm cyclic cấp $[L : K'] = \lvert H \rvert$, và theo phần 1 của @prop:clfm-fundamental-class, phần tử sinh $u_{L/K'}$ của nó là $\operatorname{res} u_{L/K}$. Vậy $C_L$ và $u = u_{L/K}$ thỏa mãn các giả thiết của @thm:clfm-tate.
:::

::: pitfall pit:clfm-formation-all-layers
Các tiên đề nói về mọi tầng chuẩn tắc, không chỉ các tầng trên một trường cơ sở. Chẳng hạn, lấy môđun tầm thường $\mathbb{Z}$. Với một nhóm hữu hạn $G$ không phải là nhóm cyclic, $H^2(G, \mathbb{Z}) \cong \operatorname{Hom}(G, \mathbb{Q}/\mathbb{Z})$ có cấp $\lvert G^{\mathrm{ab}} \rvert$, và nó không phải là nhóm cyclic cấp $\lvert G \rvert$. Vậy một nhóm profinite với môđun tầm thường $\mathbb{Z}$ chỉ có thể là một thành hệ lớp nếu mỗi nhóm $\operatorname{Gal}(L/K)$ là nhóm cyclic, như với $\widehat{\mathbb{Z}}$. Mỗi tầng chuẩn tắc $L/K$ đều phải qua được phép thử này, dù trường cơ sở $K$ của nó là trường nào.
:::

::: check chk:clfm-class-formations
1. Trong $(\widehat{\mathbb{Z}}, \mathbb{Z})$, tính $\operatorname{inv}_{K_{12}/K_2}(\delta\chi)$ cho đặc trưng $\chi$ của $\operatorname{Gal}(K_{12}/K_2)$ với $\chi(F_{K_2}) = \frac{5}{6}$. Lớp $\delta\chi$ có phải là một phần tử sinh không?
2. Trong cùng thành hệ lớp đó, kiểm tra phần 2 của @prop:clfm-fundamental-class cho $K_1 \subseteq K_2 \subseteq K_4$ bằng các đối chu trình.
3. Vì sao định nghĩa đòi hỏi $\operatorname{inv}_{L/K}$ là một đẳng cấu lên $\frac{1}{[L : K]}\mathbb{Z}/\mathbb{Z}$, mà không chỉ là một đơn ánh vào $\mathbb{Q}/\mathbb{Z}$?
:::
