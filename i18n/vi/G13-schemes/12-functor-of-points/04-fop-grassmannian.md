---
title: "Không gian xạ ảnh và lược đồ Grassmann"
source: content/G13-schemes/12-functor-of-points/04-fop-grassmannian.md
source_hash: "f092489f"
translator: agent
reviewed_by: ""
---

## Hai cách nhìn một đường thẳng

Một cấu xạ $T \to \mathbb{P}^n$ là một bó khả nghịch $\mathcal{L}$ trên $T$ với $n + 1$ lát cắt sinh ra nó, sai khác đẳng cấu (@thm:lbd-maps). Cho các lát cắt cũng là cho một ánh xạ toàn ánh $q : \mathcal{O}_T^{n + 1} \to \mathcal{L}$. Vậy
$$ \mathbb{P}^n(T) = \{ \text{các thương } \mathcal{O}_T^{n + 1} \to \mathcal{L} \text{ với } \mathcal{L} \text{ khả nghịch} \} , $$ {#eq:fop-projective-space}
trong đó hai thương bằng nhau nếu chúng có cùng hạt nhân.

Trên một trường $K$, điểm $(a_0 : \dots : a_n)$ cho ánh xạ $q(v) = \sum_i a_iv_i$ đến $K$. Nhưng ta nghĩ về điểm này như một đường thẳng trong $K^{n + 1}$, đường thẳng qua $(a_0, \dots, a_n)$. Hai cách nhìn này đối ngẫu với nhau. Ánh xạ đối ngẫu $\mathcal{L}^\vee \to \mathcal{O}_T^{n + 1}$ gửi một phần tử sinh địa phương của $\mathcal{L}^\vee$ đến vectơ gồm các lát cắt $s_i$ theo cơ sở đối ngẫu của $\mathcal{L}$. Vậy một cách địa phương $\mathcal{L}^\vee$ là đường thẳng sinh bởi một vectơ unimodular. Ta dùng cách nhìn này, vì khi đó các điểm là các không gian con.

::: definition def:fop-grassmannian (Hàm tử Grassmann)
Cho $0 \le r \le n$. Một môđun con $\mathcal{W} \subseteq \mathcal{O}_T^n$ là *hạng tử trực tiếp địa phương hạng* $r$ nếu $T$ có một phủ mở gồm các tập $V$ với tính chất sau. Môđun $\mathcal{W}|_V$ tự do hạng $r$, và $\mathcal{O}_V^n = \mathcal{W}|_V \oplus \mathcal{W}'$ với một môđun con tự do $\mathcal{W}'$. Gọi $\operatorname{Gr}(r, n)(T)$ là tập các môđun con này. Một cấu xạ $g : T' \to T$ gửi $\mathcal{W}$ đến $g^\ast\mathcal{W}$. **Lược đồ Grassmann** $\operatorname{Gr}(r, n)$ là lược đồ biểu diễn hàm tử này. Nó tồn tại theo @thm:fop-grassmannian.
:::

::: lean def:fop-grassmannian
:::

Kéo lùi xác định được là nhờ tổng trực tiếp: môđun $g^\ast\mathcal{O}_T^n = \mathcal{O}_{T'}^n$ là tổng trực tiếp của các kéo lùi, nên $g^\ast\mathcal{W}$ lại là một môđun con. Chỉ cần đòi hỏi rằng $\mathcal{O}_T^n/\mathcal{W}$ là tự do địa phương hạng $n - r$. Khi đó ánh xạ thương chẻ ra một cách địa phương, và $\mathcal{W}$ là hạng tử trực tiếp địa phương, nên nó cũng tự do địa phương (@prop:flt-projective). Các điểm với giá trị trong $K$, với một trường $K$, là các không gian con $r$ chiều trong $K^n$, như trong G7 (@def:grsm-variety).

::: pitfall pit:fop-submodule (Một môđun con tự do không nhất thiết là một điểm)
Cho $W = 2\mathbb{Z} \subseteq \mathbb{Z}$. Nó tự do hạng $1$, nhưng ánh xạ $W/2W \to \mathbb{Z}/2$ là $0$. Vậy trên $\mathbb{F}_2$ môđun con này biến mất. Tương tự, $\mathbb{Z}(2, 4)$ không phải là một điểm của $\operatorname{Gr}(1, 2)(\mathbb{Z})$, nhưng $\mathbb{Z}(1, 2)$ là một điểm.
:::

Theo tính đối ngẫu ở trên, $\mathbb{P}^n = \operatorname{Gr}(1, n + 1)$ trong quy ước này. Nhiều cuốn sách, và cả Mathlib, lấy các thương tự do địa phương hạng $r$ làm các điểm của lược đồ Grassmann. Phép chuyển đổi là $\mathcal{W} \mapsto \mathcal{O}_T^n/\mathcal{W}$, và nó đổi $r$ thành $n - r$.

## Lược đồ của mọi mặt phẳng

Với một tập $I \subseteq \{ 1, \dots, n \}$ có $r$ phần tử, gọi $\pi_I : \mathcal{O}_T^n \to \mathcal{O}_T^I$ là phép chiếu lên các tọa độ trong $I$. Cho $w_1, \dots, w_r$ là một cơ sở địa phương của $\mathcal{W}$, được viết thành các cột của một ma trận cỡ $n \times r$. Khi đó $p_I(\mathcal{W})$ ký hiệu định thức của $r$ hàng trong $I$. Đây là các *tọa độ Plücker*. Một cơ sở khác nhân tất cả chúng với cùng một phần tử khả nghịch.

::: theorem thm:fop-grassmannian (Lược đồ Grassmann là một lược đồ) {lean="none: Mathlib không có Grassmannian như một lược đồ"}
Cho $0 \le r \le n$.

1. Hàm tử $\operatorname{Gr}(r, n)$ được biểu diễn bởi một lược đồ trên $\mathbb{Z}$. Lược đồ này có một phủ mở gồm $\binom{n}{r}$ tập $U_I \cong \mathbb{A}^{r(n - r)}_{\mathbb{Z}}$, mỗi $I$ một tập.
2. Lược đồ $\operatorname{Gr}(r, n)$ trơn với số chiều tương đối $r(n - r)$ và riêng trên $\operatorname{Spec}\mathbb{Z}$.
3. Quy tắc $\mathcal{W} \mapsto \Lambda^r\mathcal{W}$ là một phép nhúng đóng $\operatorname{Gr}(r, n) \to \mathbb{P}^N_{\mathbb{Z}}$ với $N = \binom{n}{r} - 1$, gọi là *phép nhúng Plücker*.
:::

::: proof
1. *Bó.* Các môđun con $\mathcal{W}_i$ của $\mathcal{O}_{T_i}^n$ trùng nhau trên các phần giao là các thu hẹp của đúng một môđun con của $\mathcal{O}_T^n$. Tính chất là hạng tử trực tiếp địa phương là một điều kiện địa phương.

   *Các bản đồ.* Gọi $\operatorname{Gr}_I(T)$ là tập các $\mathcal{W}$ sao cho $\pi_I|_{\mathcal{W}} : \mathcal{W} \to \mathcal{O}_T^I$ là một đẳng cấu. Đối với một cơ sở địa phương, ma trận của ánh xạ này có định thức $p_I(\mathcal{W})$. Vậy nó là một đẳng cấu trên đúng tập mở $T_I$, gồm các điểm mà ở đó $p_I(\mathcal{W})$ khả nghịch. Với $g : T' \to T$, hàm $p_I(g^\ast\mathcal{W})$ là kéo lùi của $p_I(\mathcal{W})$, và nó khả nghịch khi và chỉ khi $g(T') \subseteq T_I$. Vậy $\operatorname{Gr}_I$ là một hàm tử con mở.

   Cho $\mathcal{W} \in \operatorname{Gr}_I(T)$, và gọi $I'$ là phần bù của $I$. Nghịch đảo của $\pi_I|_{\mathcal{W}}$ gửi $u \in \mathcal{O}_T^I$ đến một vectơ có các tọa độ $u$ trong $I$ và $Xu$ trong $I'$, với một ma trận $X$ cỡ $(n - r) \times r$ trên $\Gamma(T, \mathcal{O}_T)$. Vậy $\mathcal{W}$ là đồ thị của $X$. Ngược lại, đồ thị của mỗi ma trận như vậy là tự do hạng $r$, và $\mathcal{O}_T^{I'}$ là một phần bù. Do đó $\operatorname{Gr}_I(T) = \Gamma(T, \mathcal{O}_T)^{r(n - r)}$, và $\mathbb{A}^{r(n - r)}_{\mathbb{Z}}$ biểu diễn $\operatorname{Gr}_I$.

   *Phủ.* Một không gian con $r$ chiều trong $K^n$ có một ma trận hạng $r$, nên có một $p_I$ nào đó khác $0$. Theo @lem:fop-field-test, các $\operatorname{Gr}_I$ tạo thành một phủ, và @thm:fop-representable cho lược đồ.
2. Các bản đồ là các không gian afin, nên lược đồ trơn với số chiều tương đối $r(n - r)$ (@def:smo-smooth). Để chứng minh tính riêng, ta dùng @thm:vlc-proper. Có hữu hạn bản đồ kiểu hữu hạn, và $U_I \cap U_J$ là tập $D(p_J)$ trong lược đồ afin $U_I$, nên nó là tựa compact. Do đó $\operatorname{Gr}(r, n)$ có kiểu hữu hạn và tựa tách. Cho $R$ là một [[valuation-ring|vành định giá]] với trường các thương $K$ và định giá $v$, và cho $W_K \subseteq K^n$ là một không gian con $r$ chiều. Ta cần đúng một $W \in \operatorname{Gr}(r, n)(R)$ sinh ra $W_K$ trên $K$.

   *Sự tồn tại.* Cho $M$ là một ma trận cỡ $n \times r$ có các cột là một cơ sở của $W_K$, với các định thức con $p_J$. Chọn $I$ sao cho $v(p_I)$ là nhỏ nhất trong mọi $v(p_J)$. Khi đó $p_I \ne 0$. Ta đổi cơ sở và giả sử rằng các hàng trong $I$ tạo thành ma trận đơn vị. Việc này thay $p_J$ bằng $p_J/p_I \in R$. Phần tử của $M$ ở hàng $l \notin I$ và cột $j$ là $\pm p_J/p_I$, trong đó $J$ là $I$ với phần tử thứ $j$ được thay bằng $l$. Vậy $M$ có các phần tử trong $R$, và các cột của nó sinh ra đồ thị của một ma trận trên $R$. Đó là $W$.

   *Tính duy nhất.* Ta chứng tỏ rằng $W = W_K \cap R^n$. Môđun $W$ nằm trong vế phải. Nếu $x \in W_K \cap R^n$ thì $ax \in W$ với một $a \in R$ khác không nào đó. Môđun $R^n/W$ đẳng cấu với một môđun con của $R^n$, nên nó không xoắn. Do đó $x \in W$.
3. Nếu $\mathcal{O}_V^n = \mathcal{W} \oplus \mathcal{W}'$ thì $\Lambda^r\mathcal{W}$ là một hạng tử trực tiếp của $\Lambda^r\mathcal{O}_V^n = \mathcal{O}_V^{N + 1}$. Nó tự do hạng $1$, sinh bởi vectơ gồm các $p_J(\mathcal{W})$. Điều này là tự nhiên theo $T$, nên ta được một cấu xạ đến $\operatorname{Gr}(1, N + 1) = \mathbb{P}^N_{\mathbb{Z}}$. Tính chất là một phép nhúng đóng là một điều kiện địa phương trên $\mathbb{P}^N_{\mathbb{Z}}$. Nghịch ảnh của tập mở chuẩn $D_+(p_I)$ là $U_I$, và nó là afin. Vậy theo @thm:fpr-closed-affine, chỉ cần đồng cấu $\mathbb{Z}[p_J/p_I] \to \mathbb{Z}[x_{lj}]$ đến vành của bản đồ $U_I$ là toàn ánh. Mỗi phần tử $x_{lj}$ là $\pm p_J/p_I$ với tập $J$ của phần 2, nên nó nằm trong ảnh.
:::

Vậy $\operatorname{Gr}(r, n)$ là xạ ảnh trên $\mathbb{Z}$ (@def:prj-projective), và @thm:prj-projective-proper là một chứng minh thứ hai rằng nó riêng. Một mặt phẳng trên $\mathbb{Q}$ có một phép rút gọn modulo mỗi số nguyên tố: chọn một cơ sở trên $\mathbb{Z}_{(p)}$ như trong chứng minh. Trên một trường đóng đại số, các điểm và phép nhúng trùng với các điểm và phép nhúng của G7 (@thm:grsm-embedding), ở đó chỉ số đầu tiên là $0$.

::: example ex:fop-gr24 (Các mặt phẳng trong một không gian 4 chiều)
Lược đồ $\operatorname{Gr}(2, 4)$ có sáu bản đồ $4$ chiều (@fig:fop-grassmannian). Trong bản đồ $U_{12}$, một mặt phẳng được sinh bởi các cột của
$$ \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ a & b \\ c & d \end{pmatrix} , \qquad p_{12} = 1, \quad p_{13} = b, \quad p_{14} = d, \quad p_{23} = -a, \quad p_{24} = -c, \quad p_{34} = ad - bc . $$ {#eq:fop-chart}
Vậy $U_{12} \cap U_{13}$ là tập mà ở đó phần tử $b$ khả nghịch, và $U_{12} \cap U_{34}$ là tập mà ở đó ma trận gồm $a, b, c, d$ khả nghịch. Các tọa độ thỏa mãn $p_{12}p_{34} - p_{13}p_{24} + p_{14}p_{23} = 0$.

Trên $\mathbb{F}_2$, mỗi bản đồ có $16$ điểm. Một mặt phẳng trong $\mathbb{F}_2^4$ có $6$ cơ sở, và có $15 \cdot 14$ cặp vectơ độc lập. Vậy có $15 \cdot 14/6 = 35$ mặt phẳng. Trên $\mathbb{F}_3$ có $80 \cdot 78/48 = 130$ mặt phẳng.
:::

::: figure fig:fop-grassmannian {fig=g13-fop-grassmannian width=0.95}
Sáu bản đồ của $\operatorname{Gr}(2, 4)$. Trên $\mathbb{F}_2$, mỗi bản đồ có $16$ điểm. Hai bản đồ mà các tập chỉ số có chung một số thì có $8$ điểm chung. Hai bản đồ có các tập chỉ số rời nhau thì có $6$ điểm chung, đó là các ma trận khả nghịch cỡ $2$.
:::

## Phân thớ xạ ảnh

Một họ các không gian vectơ trên $S$ là một bó tự do địa phương $\mathcal{E}$. Ta có thể lập không gian xạ ảnh của mọi thớ cùng một lúc.

::: definition def:fop-projective-bundle (Phân thớ xạ ảnh) {lean="none: Mathlib không có các phân thớ xạ ảnh"}
Cho $\mathcal{E}$ là một bó tự do địa phương hạng hữu hạn trên $S$. **Phân thớ xạ ảnh** $\mathbb{P}(\mathcal{E})$ là $S$-lược đồ biểu diễn hàm tử
$$ (t : T \to S) \mapsto \{ \text{các thương } t^\ast\mathcal{E} \to \mathcal{L} \text{ với } \mathcal{L} \text{ khả nghịch} \} . $$ {#eq:fop-projective-bundle}
:::

Nó tồn tại. Hàm tử này là một bó Zariski, vì một thương được cho bởi hạt nhân của nó. Nếu $\mathcal{E}$ tự do hạng $n + 1$ trên một tập mở $S_i$ thì trên $S_i$ hàm tử này là @eq:fop-projective-space, và $\mathbb{P}^n_{S_i}$ biểu diễn nó. Bây giờ @cor:fop-local-base áp dụng được. Cấu xạ đồng nhất của $\mathbb{P}(\mathcal{E})$ là một thương phổ dụng, và phân thớ đường của nó được gọi là $\mathcal{O}(1)$. Bộ Éléments dựng cùng lược đồ này dưới dạng $\operatorname{Proj}$ tương đối của đại số đối xứng của $\mathcal{E}$.

::: pitfall pit:fop-bundle (Đường thẳng hay siêu phẳng)
Cho $s \in S$ là một điểm với $\kappa(s) = k$ và gọi $E$ là thớ thặng dư của $\mathcal{E}$ tại $s$. Các $k$-điểm của $\mathbb{P}(\mathcal{E})$ trên $s$ là các thương $E \to k$ sai khác một nhân tử. Đó là các siêu phẳng trong $E$, và cũng là các đường thẳng trong không gian đối ngẫu của $E$. Các sách khác viết $\mathbb{P}(\mathcal{E})$ cho phân thớ gồm các đường thẳng trong $\mathcal{E}$, tức là $\mathbb{P}(\mathcal{E}^\vee)$ của ta. Với $\mathcal{E} = \mathcal{O}_S^{n + 1}$, cơ sở chuẩn che đi sự khác nhau này.
:::

::: check chk:fop-grassmannian
1. Lược đồ $\operatorname{Gr}(2, 5)$ có bao nhiêu bản đồ, và số chiều tương đối của nó là bao nhiêu? Lược đồ Grassmann nào khác của các không gian con của $K^5$ có cùng các số này?
2. Môđun $\mathbb{Z}(2, 3)$ có phải là một điểm của $\operatorname{Gr}(1, 2)(\mathbb{Z})$ không? Còn $\mathbb{Z}(4, 6)$ thì sao?
3. Cho $W_K \subseteq \mathbb{Q}^2$ là không gian sinh bởi $(4, 6)$. Tìm đường thẳng trong $\mathbb{F}_2^2$ là rút gọn của nó.
4. Nếu $\mathcal{W}$ chỉ là một môđun con mà không phải là một hạng tử trực tiếp thì phép chứng minh tính mở của $\operatorname{Gr}_I$ hỏng ở đâu?
:::
