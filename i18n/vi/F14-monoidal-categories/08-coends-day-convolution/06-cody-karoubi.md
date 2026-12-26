---
title: Bao Karoubi
source: content/F14-monoidal-categories/08-coends-day-convolution/06-cody-karoubi.md
source_hash: "9a959038"
translator: agent
reviewed_by: ""
---

Một phép chiếu $e$ của mặt phẳng lên một đường thẳng thỏa mãn $e^2 = e$, và đường thẳng đó là ảnh của nó. Trong một số phạm trù, một cấu xạ với $e^2 = e$ không có ảnh. Ta có thể thêm các vật còn thiếu không?

## Lũy đẳng và cách chẻ

Một *lũy đẳng* trên một vật $A$ là một cấu xạ $e \colon A \to A$ với $e \circ e = e$. Một *cách chẻ* của $e$ gồm một vật $B$ và các cấu xạ $r \colon A \to B$ và $s \colon B \to A$ với $s \circ r = e$ và $r \circ s = 1_B$. Nếu có một cách chẻ, ta nói $e$ *chẻ ra*. Với các tập hợp và với các không gian vectơ, ta có thể lấy $B$ là ảnh của $e$. Mỗi hàm tử bảo toàn các cách chẻ. Cách chẻ là duy nhất sai khác một đẳng cấu: với một cách chẻ thứ hai $(B', r', s')$ ta có $(r s')(r' s) = r e s = (r s)(r s) = 1_B$, và cũng như vậy $(r' s)(r s') = 1_{B'}$.

::: definition def:cody-karoubi (Bao Karoubi)
**Bao Karoubi** $\operatorname{Kar}(\mathcal{C})$ của một phạm trù $\mathcal{C}$ có các vật là các cặp $(A, d)$ gồm một vật $A$ và một lũy đẳng $d$ trên $A$. Một cấu xạ $(A, d) \to (B, e)$ là một cấu xạ $f \colon A \to B$ với
$$ e \circ f \circ d = f . $$ {#eq:cody-karoubi}
Phép hợp thành là phép hợp thành của $\mathcal{C}$, và cấu xạ đồng nhất của $(A, d)$ là $d$. Hàm tử $J \colon \mathcal{C} \to \operatorname{Kar}(\mathcal{C})$ gửi $A$ tới $(A, 1_A)$ và gửi $f$ tới $f$.
:::

Theo @eq:cody-karoubi, $e \circ f = f = f \circ d$. Vậy $d$ là một cấu xạ đồng nhất, và hợp thành của các cấu xạ lại là một cấu xạ. Hãy hình dung $(A, d)$ như ảnh của $d$.

::: example ex:cody-walking (Vị nhóm có thêm một lũy đẳng)
Cho $\mathcal{C}$ là phạm trù có một vật $\ast$ và các cấu xạ $1$ và $e$ với $e^2 = e$. Ở đây $e$ không chẻ ra: $r s = 1$ cho $r = s = 1$, và khi đó $s r = 1 \ne e$.

Bao có hai vật $(\ast, 1)$ và $(\ast, e)$. Các tự đồng cấu của $(\ast, 1)$ là $1$ và $e$. Với mọi cặp vật có thứ tự khác, cấu xạ duy nhất là $e$ (@fig:cody-karoubi). Gọi $r \colon (\ast, 1) \to (\ast, e)$ và $s \colon (\ast, e) \to (\ast, 1)$ là hai cấu xạ cho bởi $e$. Bây giờ $e = s \circ r$, và $r \circ s$ là cấu xạ đồng nhất của $(\ast, e)$.
:::

::: figure fig:cody-karoubi {fig=f14-cody-karoubi width=0.85}
Bên trái: phạm trù có một vật và một lũy đẳng $e$. Bên phải: bao Karoubi của nó. Bây giờ $e$ phân tích qua vật mới $(\ast, e)$.
:::

## Tính chất phổ dụng

::: theorem thm:cody-karoubi (Tính chất phổ dụng của bao Karoubi)
Cho $\mathcal{C}$ là một phạm trù.

1. Hàm tử $J \colon \mathcal{C} \to \operatorname{Kar}(\mathcal{C})$ là đầy đủ và trung thành, và mỗi lũy đẳng của $\operatorname{Kar}(\mathcal{C})$ chẻ ra.
2. Cho $\mathcal{D}$ là một phạm trù trong đó mỗi lũy đẳng chẻ ra. Phép thu hẹp dọc theo $J$ là một tương đương phạm trù $[\operatorname{Kar}(\mathcal{C}), \mathcal{D}] \to [\mathcal{C}, \mathcal{D}]$.
:::

::: proof
*Phần 1.* Các cấu xạ từ $(A, 1)$ tới $(B, 1)$ là tất cả các cấu xạ $A \to B$ của $\mathcal{C}$. Cho $g$ là một lũy đẳng trên $(A, d)$. Khi đó $g$ là một lũy đẳng của $\mathcal{C}$ với $d g = g = g d$, nên $(A, g)$ là một vật. Cấu xạ $g$ của $\mathcal{C}$ cho $r \colon (A, d) \to (A, g)$ và $s \colon (A, g) \to (A, d)$. Ta có $s r = g$, và $r s = g$ là cấu xạ đồng nhất của $(A, g)$.

*Hai cấu xạ đặc biệt.* Với một vật $(A, d)$, cấu xạ $d$ cho $r_d \colon J(A) \to (A, d)$ và $s_d \colon (A, d) \to J(A)$ với $r_d s_d = 1$ và $s_d r_d = J(d)$. Với một cấu xạ $f \colon (A, d) \to (B, e)$ ta có
$$ f = r_e \circ J(f) \circ s_d . $$ {#eq:cody-karoubi-factor}

*Phần 2, đầy đủ và trung thành.* Cho $F, G \colon \operatorname{Kar}(\mathcal{C}) \to \mathcal{D}$ là các hàm tử và $\tau \colon F J \to G J$ là một phép biến đổi tự nhiên. Nếu $\bar\tau \colon F \to G$ có thu hẹp là $\tau$, thì tính tự nhiên với $r_d$ cho $\bar\tau_{(A, d)} = \bar\tau_{(A, d)} F(r_d) F(s_d) = G(r_d) \, \tau_A \, F(s_d)$, nên $\bar\tau$ là duy nhất. Lấy đẳng thức này làm định nghĩa. Với $d = 1$ nó cho $\tau_A$. Nó là tự nhiên: với $f \colon (A, d) \to (B, e)$, theo @eq:cody-karoubi-factor và tính tự nhiên của $\tau$,
$$ \begin{aligned} \bar\tau_{(B, e)} F(f) &= G(r_e) \, \tau_B \, F(s_e r_e) \, F J(f) \, F(s_d) = G(r_e) \, \tau_B \, F J(e f) \, F(s_d) = G(r_e) \, G J(f) \, \tau_A \, F(s_d) , \\ G(f) \bar\tau_{(A, d)} &= G(r_e) \, G J(f) \, G(s_d r_d) \, \tau_A \, F(s_d) = G(r_e) \, G J(f d) \, \tau_A \, F(s_d) = G(r_e) \, G J(f) \, \tau_A \, F(s_d) . \end{aligned} $$

*Phần 2, toàn ánh cốt yếu.* Cho $F \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử. Với mỗi vật $(A, d)$, chọn một cách chẻ $\rho_d \colon F(A) \to \bar F(A, d)$, $\sigma_d \colon \bar F(A, d) \to F(A)$ của lũy đẳng $F(d)$. Với $d = 1_A$, chọn $\bar F(A, 1) = F(A)$ với các cấu xạ đồng nhất. Với $f \colon (A, d) \to (B, e)$ đặt $\bar F(f) = \rho_e \circ F(f) \circ \sigma_d$. Đây là một hàm tử. Cấu xạ đồng nhất $d$ được gửi tới $\rho_d \sigma_d \rho_d \sigma_d = 1$. Với $g \colon (B, e) \to (C, c)$ ta được $\bar F(g) \bar F(f) = \rho_c F(g) \sigma_e \rho_e F(f) \sigma_d = \rho_c F(g e f) \sigma_d = \bar F(g f)$. Theo cách chọn cho các cấu xạ đồng nhất, $\bar F \circ J = F$. Vậy phép thu hẹp là một tương đương (@thm:eqv-criterion).
:::

Trong $\mathsf{Set}$ mỗi lũy đẳng đều chẻ ra, và $\operatorname{Kar}(\mathcal{C}^{\mathrm{op}}) = \operatorname{Kar}(\mathcal{C})^{\mathrm{op}}$. Vậy một phạm trù và bao của nó có cùng các tiền bó: $[\operatorname{Kar}(\mathcal{C})^{\mathrm{op}}, \mathsf{Set}] \simeq [\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$. Với các vành, hãy so sánh với @thm:mrt-morita.

## Phiên bản tuyến tính

Với các môđun ta còn muốn có các tổng trực tiếp. Cho $\mathcal{C}$ là một phạm trù $K$-tuyến tính: các tập hom của nó là các không gian vectơ và phép hợp thành là song tuyến tính. Gọi $\mathcal{C}^{\oplus}$ là phạm trù có các vật là các dãy hữu hạn $(A_1, \ldots, A_n)$ với $n \ge 0$, và các cấu xạ là các ma trận gồm các cấu xạ, với phép hợp thành là phép nhân ma trận. Trong $\mathcal{C}^{\oplus}$, một dãy là tổng trực tiếp của các số hạng của nó.

::: proposition prop:cody-linear (Bao tuyến tính)
Cho $\mathcal{C}$ là một phạm trù $K$-tuyến tính, và cho $\mathcal{D}$ là một phạm trù $K$-tuyến tính có các tổng trực tiếp hữu hạn, trong đó mỗi lũy đẳng chẻ ra. Phép thu hẹp dọc theo $\mathcal{C} \to \operatorname{Kar}(\mathcal{C}^{\oplus})$ là một tương đương giữa các phạm trù gồm các hàm tử $K$-tuyến tính tới $\mathcal{D}$.
:::

::: proof
Một hàm tử tuyến tính bảo toàn các tổng trực tiếp hữu hạn, vì chúng được cho bởi các đẳng thức $\pi_i \iota_j = \delta_{ij}$ và $\sum_i \iota_i \pi_i = 1$. Vậy một hàm tử tuyến tính $F$ trên $\mathcal{C}$ mở rộng lên các dãy bằng $\bigoplus_i F(A_i)$ và lên các ma trận bằng $(F(f_{ij}))$, và đây là cách duy nhất sai khác một đẳng cấu. Một phép biến đổi mở rộng bằng các ma trận đường chéo. Vậy phép thu hẹp dọc theo $\mathcal{C} \to \mathcal{C}^{\oplus}$ là một tương đương. Ở bước thứ hai dùng @thm:cody-karoubi: hàm tử $\bar F(f) = \rho_e F(f) \sigma_d$ là tuyến tính nếu $F$ tuyến tính.
:::

Với một $K$-đại số $R$, xem như một phạm trù có một vật, $\mathcal{C}^{\oplus}$ là phạm trù các môđun phải tự do $R^n$. Bao của nó là phạm trù các môđun xạ ảnh hữu hạn sinh (@exr:cody-projective). Với $R = K \times K$ và lũy đẳng $(1, 0)$ của $R$, vật mới là $K \times 0$. Nó không tự do, vì $R^n$ có số chiều $2n$ trên $K$.

## Profunctor có liên hợp phải

Một tiền bó trên $\mathcal{C}$ là một profunctor từ phạm trù $\mathsf{1}$ có một cấu xạ tới $\mathcal{C}$. Theo @prop:cody-representable, $\mathcal{C}(-, a)$ có một liên hợp phải. Có còn tiền bó nào khác như thế không?

::: proposition prop:cody-cauchy (Lũy đẳng chẻ ra và liên hợp)
Cho $\mathcal{C}$ là một phạm trù nhỏ. Mỗi lũy đẳng của $\mathcal{C}$ chẻ ra khi và chỉ khi mỗi profunctor từ $\mathsf{1}$ tới $\mathcal{C}$ có liên hợp phải đều đẳng cấu với $\mathcal{C}(-, a)$, trong đó $a$ là một vật nào đó.
:::

::: proof
Cho $P \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ có liên hợp phải $Q \colon \mathcal{C} \to \mathsf{Set}$. Đơn vị $\eta$ chọn ra một phần tử của $\int^c Q(c) \times P(c)$. Nó là lớp $q_0 \otimes p_0$ của một cặp với $q_0 \in Q(b)$ và $p_0 \in P(b)$, với một vật $b$ nào đó. Đối đơn vị là một họ tự nhiên $\varepsilon \colon P(c) \times Q(c') \to \mathcal{C}(c, c')$. Hai hợp thành trong @eq:cody-profunctor-triangles cho
$$ p_0 \, \varepsilon(p, q_0) = p , \qquad \varepsilon(p_0, q) \, q_0 = q \qquad \text{với mọi } p \in P(c), \; q \in Q(c') . $$ {#eq:cody-cauchy}
Đặt $e = \varepsilon(p_0, q_0) \colon b \to b$. Theo tính tự nhiên của $\varepsilon$ và @eq:cody-cauchy, $e \circ \varepsilon(p, q_0) = \varepsilon(p_0 \, \varepsilon(p, q_0), q_0) = \varepsilon(p, q_0)$. Với $p = p_0$ điều này nói rằng $e^2 = e$. Vậy $p \mapsto \varepsilon(p, q_0)$ là một ánh xạ từ $P(c)$ tới tập $P_e(c)$ gồm mọi $h \colon c \to b$ với $e h = h$. Ánh xạ ngược của nó là $h \mapsto p_0 h$, vì $\varepsilon(p_0 h, q_0) = e h = h$. Do đó $P \cong P_e$.

*Lũy đẳng chẻ ra thì có tính biểu diễn được.* Cho $e = s r$ với $r s = 1_a$. Khi đó $h \mapsto r h$ là một song ánh $P_e(c) \to \mathcal{C}(c, a)$ với ánh xạ ngược $k \mapsto s k$. Vậy $P \cong \mathcal{C}(-, a)$.

*Có tính biểu diễn được thì có cách chẻ.* Cho $e$ là một lũy đẳng trên $b$. Tiền bó $P_e$ có liên hợp phải $Q_e(c) = \{ k \colon b \to c \mid k e = k \}$, với đơn vị $e \otimes e$ và đối đơn vị $\varepsilon(h, k) = k h$. Các đẳng thức @eq:cody-cauchy là $e \circ e h = h$ và $k e \circ e = k$. Theo giả thiết có một đẳng cấu $\mathcal{C}(-, a) \cong P_e$. Cho $s \in P_e(a)$ là ảnh của $1_a$. Khi đó mỗi $h \in P_e(c)$ viết được thành $s k$ với đúng một $k \colon c \to a$. Với $h = e$ điều này cho $r \colon b \to a$ với $s r = e$. Bây giờ $s (r s) = e s = s = s \, 1_a$, nên $r s = 1_a$.
:::

::: check chk:cody-karoubi
1. Trong $\operatorname{Kar}(\mathcal{C})$, vì sao nói chung $1_A$ không phải là một cấu xạ từ $(A, d)$ tới $(A, d)$?
2. Cho $e$ chẻ ra qua $B$. Chứng minh rằng $(A, e) \cong (B, 1_B)$ trong $\operatorname{Kar}(\mathcal{C})$.
3. Cho $G$ là một nhóm. $\operatorname{Kar}(\mathsf{B}G)$ là gì?
:::
