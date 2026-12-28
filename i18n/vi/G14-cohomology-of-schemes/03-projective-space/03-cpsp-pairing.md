---
title: "Phép ghép cặp và vết"
source: content/G14-cohomology-of-schemes/03-projective-space/03-cpsp-pairing.md
source_hash: "ced8798b"
translator: agent
reviewed_by: ""
---

## Các dạng tác động lên đối đồng điều

Cho $A$ là một vành, $n \geq 1$, $P = \mathbb{P}^n_A$ và $S = A[x_0, \dots, x_n]$. Một dạng $F \in S_d$ cho ta cấu xạ $\mathcal{O}(m) \to \mathcal{O}(m + d)$, $s \mapsto Fs$, và do đó cho ta một ánh xạ
$$ F : H^i(P, \mathcal{O}(m)) \to H^i(P, \mathcal{O}(m + d)) . $$ {#eq:cpsp-action}
Trên các đối xích, ánh xạ này nhân mỗi lát cắt với $F$. Vậy nó cộng tính theo $F$, và tích $FG$ tác động như $F$ sau $G$. Với $i = 0$, đây là tích của các dạng. Với $i = n$, đây là tích của $F$ với các phân thức, và sau phép nhân ta bỏ đi mọi đơn thức có một số mũ $\geq 0$.

::: example ex:cpsp-transpose (Một phép nhân và chuyển vị của nó)
Cho $n = 1$ và $F = x_0^2 + x_1^2$. Ánh xạ $F : S_1 \to S_3$ gửi $x_0$ đến $x_0^3 + x_0x_1^2$ và gửi $x_1$ đến $x_0^2x_1 + x_1^3$. Ánh xạ $F : H^1(\mathcal{O}(-5)) \to H^1(\mathcal{O}(-3))$ đi từ một môđun hạng $4$ đến một môđun hạng $2$:

| lớp | $\frac{1}{x_0^4x_1}$ | $\frac{1}{x_0^3x_1^2}$ | $\frac{1}{x_0^2x_1^3}$ | $\frac{1}{x_0x_1^4}$ |
| --- | --- | --- | --- | --- |
| $F$ nhân với lớp đó | $\frac{1}{x_0^2x_1}$ | $\frac{1}{x_0x_1^2}$ | $\frac{1}{x_0^2x_1}$ | $\frac{1}{x_0x_1^2}$ |

Với lớp thứ nhất, tích còn lại là $\frac{x_1}{x_0^4}$, và tích này bằng $0$ trong $H^1$. Ma trận của ánh xạ thứ hai là chuyển vị của ma trận của ánh xạ thứ nhất, nếu ta dùng các cơ sở ứng với nhau qua $x^a \leftrightarrow x^{-1-a}$.
:::

Gọi $\eta \in H^n(P, \mathcal{O}(-n - 1))$ là lớp của $\frac{1}{x_0x_1 \cdots x_n}$. Theo @thm:cpsp-cohomology, môđun này là tự do với cơ sở $\eta$. Một ánh xạ song tuyến tính $V \times W \to L$ các $A$-môđun là *hoàn hảo* nếu cả hai ánh xạ $V \to \operatorname{Hom}_A(W, L)$ và $W \to \operatorname{Hom}_A(V, L)$ đều là đẳng cấu.

::: theorem thm:cpsp-pairing (Các dạng và các lớp bậc cao nhất đối ngẫu với nhau) {lean="none: phát biểu dùng đối đồng điều của các bó xoắn Serre trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $A$ là một vành, $n \geq 1$ và $m \in \mathbb{Z}$. Ánh xạ song tuyến tính
$$ H^0(P, \mathcal{O}(m)) \times H^n(P, \mathcal{O}(-m - n - 1)) \to H^n(P, \mathcal{O}(-n - 1)) = A\eta , \qquad (F, \alpha) \mapsto F\alpha $$ {#eq:cpsp-pairing}
là hoàn hảo. Với các bộ số mũ $a, b$ có $|a| = |b| = m$ và mọi $a_j, b_j \geq 0$, tích của $x^a$ và lớp của $x^{-1-b} = \prod_j x_j^{-1-b_j}$ là $\eta$ khi $a = b$, và bằng $0$ khi $a \neq b$. Nếu $F \in S_d$ thì $F : H^n(P, \mathcal{O}(-m - d - n - 1)) \to H^n(P, \mathcal{O}(-m - n - 1))$ là ánh xạ chuyển vị của $F : S_m \to S_{m+d}$.
:::

::: proof
Tích của hai đơn thức là $\prod_j x_j^{a_j - b_j - 1}$. Với $a = b$, tích này là $\frac{1}{x_0 \cdots x_n}$. Với $a \neq b$, ta có $|a| = |b|$, nên $a_j > b_j$ với một $j$ nào đó. Khi đó số mũ của $x_j$ ít nhất là $0$, và lớp bằng $0$. Các đơn thức $x^a$ là một cơ sở hữu hạn của $S_m$. Các lớp $x^{-1-b}$ là một cơ sở của môđun thứ hai, vì $c \mapsto -1 - c$ đổi chỗ các bộ số mũ có mọi $c_j \geq 0$ và các bộ số mũ có mọi $c_j \leq -1$, và bậc trở thành $-m - n - 1$. Vậy hai cơ sở là đối ngẫu, và phép ghép cặp là hoàn hảo. Với $m < 0$, cả hai môđun bằng $0$. Khẳng định cuối là $(FG)\alpha = G(F\alpha)$ với $G \in S_m$.
:::

Phép ghép cặp này là [[cup-product-sheaf|tích cup]] của Mục 2.8, đối với một lớp bậc $0$. Theo @eq:cech-cup, một lát cắt $s$ và một đối xích $c$ cho ta $s \cdot c_{0 \dots n}$. Với $n = 1$, định lý là @ex:cech-pairing.

Nếu $A = k$ là một trường và $F \neq 0$ thì $F : S_m \to S_{m+d}$ là đơn ánh. Vậy ánh xạ chuyển vị của nó là toàn ánh: *một dạng khác không tác động lên các nhóm bậc cao nhất như một ánh xạ toàn ánh*. Trong ví dụ trên, hạng là $2$.

## Một dạng vi phân có cực điểm dọc theo mỗi siêu phẳng tọa độ

Môđun $A\eta$ có một cơ sở, nhưng cơ sở này phụ thuộc vào các tọa độ. Nếu ta thay mỗi $x_i$ bởi $2x_i$ (và $2$ là một phần tử khả nghịch trong $A$) thì $\eta$ trở thành $2^{-n-1}\eta$. Bó chính tắc khắc phục được điều này.

Ta viết $\Omega^p = \Lambda^p\Omega_{P/A}$ và $\omega = \Omega^n$, tức là bó chính tắc (@def:smo-canonical). Gọi $V$ là môđun tự do $S_1$, với cơ sở $dx_0, \dots, dx_n$ khi ta xem các phần tử của nó như các vi phân. [[euler-sequence|Dãy Euler]] (@thm:smo-euler) trở thành
$$ 0 \to \Omega^1 \xrightarrow{\ \theta\ } V \otimes_A \mathcal{O}(-1) \xrightarrow{\ \delta\ } \mathcal{O} \to 0 , \qquad \theta(dg) = \sum_j \frac{\partial g}{\partial x_j}\,dx_j , \qquad \delta(dx_j) = x_j . $$ {#eq:cpsp-euler-sequence}
Trên mỗi $U_i$, dãy này chẻ ra, nên $\Lambda^p\theta : \Omega^p \to \Lambda^pV \otimes \mathcal{O}(-p)$ là đơn ánh. Ta xem $\Omega^p$ như một bó con. Ánh xạ $\delta$ mở rộng lên các lũy thừa ngoài theo công thức
$$ \delta(v_1 \wedge \dots \wedge v_p) = \sum_{k=1}^{p} (-1)^{k-1}\delta(v_k)\,v_1 \wedge \dots \wedge \widehat{v_k} \wedge \dots \wedge v_p . $$ {#eq:cpsp-contraction}
Đặt $\sigma = \delta(dx_0 \wedge \dots \wedge dx_n) = \sum_{i=0}^{n} (-1)^ix_i\,dx_0 \wedge \dots \wedge \widehat{dx_i} \wedge \dots \wedge dx_n$. Với $n = 1$, đây là $x_0\,dx_1 - x_1\,dx_0$.

::: lemma lem:cpsp-sigma (Bó chính tắc cho bởi một dạng vi phân) {lean="none: phát biểu dùng bó vi phân của một cấu xạ lược đồ, mà Mathlib không có"}

1. Ánh xạ $g \mapsto g\sigma$ là một đẳng cấu $\mathcal{O}(-n - 1) \to \omega$. Trên $U_0$ với $t_i = x_i/x_0$, ta có $dt_1 \wedge \dots \wedge dt_n = x_0^{-n-1}\sigma$.
2. Đặt $x_i' = \sum_j g_{ij}x_j$ với $(g_{ij}) \in \operatorname{GL}_{n+1}(A)$, và gọi $\sigma'$ là dạng $\sigma$ ứng với các tọa độ $x_i'$. Khi đó $\sigma' = \det(g)\,\sigma$.
:::

::: proof
Ta có $\theta(dt_i) = x_0^{-1}dx_i - x_0^{-2}x_i\,dx_0$. Trong tích của $n$ phần tử này, $dx_0$ xuất hiện nhiều nhất một lần. Vậy
$$ dt_1 \wedge \dots \wedge dt_n = x_0^{-n}\,dx_1 \wedge \dots \wedge dx_n - \sum_{i=1}^{n} x_0^{-n-1}x_i\,dx_1 \wedge \dots \wedge dx_0 \wedge \dots \wedge dx_n , $$
trong đó $dx_0$ đứng ở chỗ của $dx_i$. Khi ta chuyển nó lên đầu, ta được thừa số $(-1)^{i-1}$. Vậy tổng này là $x_0^{-n-1}\sigma$. Vế trái là một cơ sở của $\omega$ trên $U_0$, và $x_0^{-n-1}$ là một cơ sở của $\mathcal{O}(-n-1)$ trên $U_0$. Vậy $g \mapsto g\sigma$ là một đẳng cấu trên $U_0$.

Trong phần 2, công thức @eq:cpsp-contraction không nhắc đến các tọa độ, và $\delta(dx_i') = \sum_j g_{ij}x_j = x_i'$. Vậy $\sigma' = \delta(dx_0' \wedge \dots \wedge dx_n')$, và $dx_0' \wedge \dots \wedge dx_n' = \det(g)\,dx_0 \wedge \dots \wedge dx_n$, theo @prop:talg-det-top. Với một tập $U_i$ khác trong phần 1, ta đổi chỗ $x_0$ và $x_i$. Theo phần 2, việc này chỉ làm $\sigma$ đổi dấu, và phép tính trên $U_0$ áp dụng được.
:::

Vậy $H^i(P, \omega) = 0$ với $i \neq n$, và $H^n(P, \omega)$ là tự do hạng $1$. Cơ sở của nó là lớp của
$$ \tau = \frac{\sigma}{x_0x_1 \cdots x_n} = \frac{dt_1}{t_1} \wedge \dots \wedge \frac{dt_n}{t_n} \qquad \text{trên } U_0 \cap \dots \cap U_n . $$ {#eq:cpsp-tau}
**Ánh xạ vết** là đẳng cấu $t : H^n(P, \omega) \to A$ có $t([\tau]) = 1$. Với $n = 1$, nó gửi lớp của $f(t_1)\,dt_1$ trên $U_0 \cap U_1$ đến hệ số của $t_1^{-1}$ trong $f$, tức là thặng dư của dạng vi phân này tại $t_1 = 0$.

## Vết không phụ thuộc vào các tọa độ

Hãy đổi chỗ $x_0$ và $x_1$ trên $\mathbb{P}^1$. Khi đó $\sigma$ đổi dấu. Nhưng phủ bây giờ là $U_0' = U_1$, $U_1' = U_0$. Lớp Čech của một lát cắt $s$ trên $U_0' \cap U_1'$ được cho bởi $c_{0'1'} = s$, tức là $c_{10} = s$ theo cách đánh số cũ, nên $c_{01} = -s$. Dấu này cũng thay đổi, và lớp của $\tau$ vẫn như cũ. Mệnh đề tiếp theo nói điều này cho mọi phép đổi tọa độ.

::: proposition prop:cpsp-trace (Vết là chính tắc) {lean="none: phát biểu dùng bó chính tắc của không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $x_0', \dots, x_n'$ là một cơ sở khác của $A$-môđun $S_1$. Đặt $U_i' = D_+(x_i')$, gọi $\sigma'$ là dạng $\sigma$ ứng với các tọa độ này, và đặt $\tau' = \frac{\sigma'}{x_0' \cdots x_n'}$. Khi đó lớp của $\tau'$ đối với phủ $(U_i')$ và lớp của $\tau$ đối với phủ $(U_i)$ bằng nhau trong $H^n(P, \omega)$. Vậy $t$ không phụ thuộc vào các tọa độ.
:::

::: proof
Ta có $x_i' = \sum_j g_{ij}x_j$. Gọi $\eta' \in H^n(P, \mathcal{O}(-n - 1))$ là lớp của $\frac{1}{x_0' \cdots x_n'}$ đối với phủ $(U_i')$. Lược đồ $P$ cũng là không gian xạ ảnh với các tọa độ $x_i'$. Vậy theo @thm:cpsp-cohomology, $\eta'$ là một cơ sở, và $\eta' = u\eta$ với một phần tử khả nghịch $u \in A^\times$. Theo @lem:cpsp-sigma, khẳng định cần chứng minh là $\det(g) \cdot \eta' = \eta$, tức là $u = \det(g)^{-1}$.

*Một trường hợp phổ dụng.* Đặt $R = \mathbb{Z}[a_{ij}][\det^{-1}]$ với $(n + 1)^2$ biến $a_{ij}$, và gọi $u_R$ là phần tử khả nghịch ứng với ma trận $(a_{ij})$. Đồng cấu $R \to A$, $a_{ij} \mapsto g_{ij}$, cho ta một cấu xạ $\mathbb{P}^n_A \to \mathbb{P}^n_R$. Cấu xạ này kéo lùi các phủ ứng với $x$ và $x'$ thành các phủ ứng với $x$ và $x'$. Theo phần 5 của @thm:cpsp-cohomology, áp dụng cho cả hai hệ tọa độ, phép kéo lùi gửi $\eta$ đến $\eta$ và gửi $\eta'$ đến $\eta'$. Vậy $u$ là ảnh của $u_R$. Ta chỉ cần chỉ ra rằng $u_R = \det^{-1}$.

*Các phần tử khả nghịch của $R$.* Đa thức $\det$ là bất khả quy trong $\mathbb{Z}[a_{ij}]$. Để thấy điều này, giả sử $\det = FG$. Mỗi đơn thức của $\det$ có đúng một biến ở mỗi hàng, nên $\det$ là thuần nhất bậc $1$ theo các biến của mỗi hàng. Khi đó $F$ và $G$ cũng thuần nhất theo các biến của mỗi hàng, và một trong hai đa thức có bậc $1$, đa thức kia có bậc $0$. Với các cột cũng như vậy. Gọi $I$ là tập các hàng và $J$ là tập các cột xuất hiện trong $F$. Nếu $i \in I$ và $j \notin J$ thì $a_{ij}$ không xuất hiện trong $F$ và cũng không xuất hiện trong $G$. Nhưng nó xuất hiện trong $\det$. Vậy không có cặp nào như thế, và tương tự, không có cặp nào với $i \notin I$ và $j \in J$. Do đó $I$ và $J$ cùng rỗng hoặc cùng đầy, và một thừa số là hằng số. Hằng số này là ước của các hệ số của $\det$, và các hệ số đó là $\pm 1$. Vậy nó là $\pm 1$.

Vành $\mathbb{Z}[a_{ij}]$ có sự phân tích duy nhất (@cor:pring-z-ufd). Một phần tử khả nghịch của $R$ có dạng $f/\det^r$, trong đó $f$ là ước của một lũy thừa của $\det$. Vậy $f = \pm\det^{r'}$, và $u_R = \varepsilon\det^s$ với $\varepsilon = \pm 1$ và $s \in \mathbb{Z}$.

*Hai ma trận đặc biệt.* Với ma trận đơn vị trên $\mathbb{Z}$, ta có $\eta' = \eta$. Vậy $\varepsilon = 1$. Với ma trận $\lambda \cdot 1$ trên $\mathbb{Z}[\lambda, \lambda^{-1}]$, hai phủ bằng nhau, và $\eta' = \lambda^{-n-1}\eta$. Ở đây $\det = \lambda^{n+1}$, nên $s = -1$.
:::

Trong cả chứng minh, ta không hề tính lớp của $\frac{1}{x_0' \cdots x_n'}$ trong phủ cũ.

::: corollary cor:cpsp-duality (Đối ngẫu cho các bó xoắn Serre) {lean="none: phát biểu dùng bó chính tắc của không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Với mọi $m \in \mathbb{Z}$, ánh xạ song tuyến tính $H^0(P, \mathcal{O}(m)) \times H^n(P, \omega(-m)) \to A$, $(F, \alpha) \mapsto t(F\alpha)$, là hoàn hảo. Ánh xạ này không phụ thuộc vào các tọa độ.
:::

::: proof
Theo @lem:cpsp-sigma, ta có $\omega(-m) \cong \mathcal{O}(-m - n - 1)$. Phép ghép cặp trở thành @eq:cpsp-pairing, tiếp theo là đẳng cấu $\eta \mapsto 1$. Tác động của $F$ và ánh xạ vết không dùng đến các tọa độ.
:::

Chương 5 mở rộng hệ quả này cho mọi bó mạch lạc trên $\mathbb{P}^n_k$, rồi cho các lược đồ xạ ảnh khác.

::: check chk:cpsp-pairing

1. Trên $\mathbb{P}^2$, tính $F\alpha$ với $F = x_0^2 - 3x_1x_2$ và $\alpha$ là lớp của $\frac{1}{x_0^3x_1x_2} + \frac{1}{x_0x_1^2x_2^2}$.
2. Viết $\sigma$ với $n = 2$, và kiểm tra $dt_1 \wedge dt_2 = x_0^{-3}\sigma$.
3. Cho $A = \mathbb{Z}[\frac{1}{5}]$, $n = 1$, $x_0' = 5x_0$ và $x_1' = x_1$. Viết $\eta'$, $\sigma'$ và $\tau'$ theo $\eta$, $\sigma$ và $\tau$.
4. Giá trị của $t$ tại lớp của $\frac{(1 + t_1)^3}{t_1^2}\,dt_1$ trên $\mathbb{P}^1$ là gì?
:::
