---
title: "Lược đồ"
source: content/G13-schemes/03-schemes-and-gluing/02-schm-schemes.md
source_hash: "7565c3a2"
translator: agent
reviewed_by: ""
---

## Định nghĩa

Đường thẳng trên $\mathbb{Z}$ cùng với các điểm ở vô cực của nó không phải là $\operatorname{Spec}$ của một vành, nhưng mỗi điểm của nó có một lân cận là như vậy. Đây là điều kiện cho một lược đồ. Nó giống như điều kiện cho một đa tạp trong hình học vi phân, với các lược đồ afin thay chỗ các tập mở của $\mathbb{R}^n$.

::: definition def:schm-scheme (Lược đồ)
Một **lược đồ** là một [[locally-ringed-space|không gian vành địa phương]] $X$ trong đó mọi điểm có một lân cận mở $U$ sao cho $(U, \mathcal{O}_X|_U)$ là một [[affine-scheme|lược đồ afin]]. Một *cấu xạ giữa các lược đồ* là một cấu xạ giữa các không gian vành địa phương.

Một tập mở $U \subseteq X$ là *afin* nếu $(U, \mathcal{O}_X|_U)$ là một lược đồ afin. Một *phủ mở afin* của $X$ là một phủ gồm các tập mở afin.
:::

::: lean def:schm-scheme
:::

Vậy một cấu xạ giữa các lược đồ là một ánh xạ liên tục cùng với một phép kéo lùi các hàm gửi không điểm đến không điểm (@prop:lrs-vanish). Với một lược đồ $X$ và một vành $A$, @thm:aff-adjunction cho mọi cấu xạ $X \to \operatorname{Spec} A$: chúng là các đồng cấu vành $A \to \Gamma(X, \mathcal{O}_X)$.

Nếu $U$ là một tập mở afin với vành $A = \mathcal{O}_X(U)$, ta đồng nhất $U$ với $\operatorname{Spec} A$ bằng đẳng cấu chính tắc của @cor:aff-canonical-map. Với $f \in A$, tập mở $U_f = D(f)$ là afin với vành $A_f$ (@prop:aff-basic-affine). Ta gọi các tập này là các *tập mở cơ bản* của $U$. Trong @fig:schm-pieces có một đường cong với ba mảnh afin.

::: figure fig:schm-pieces {fig=g13-schm-pieces width=0.95}
Một đường cong $X$ được phủ bởi ba tập mở afin, và ba phổ. Các vành $A_1$, $A_2$ và $A_3$ là các hàm trên các mảnh. Một hàm toàn cục trên $X$ là một bộ ba phần tử trùng nhau trên các phần giao.
:::

::: example ex:schm-first (Một vài lược đồ và hai không gian không phải là lược đồ)
1. Một lược đồ afin là một lược đồ, và không gian rỗng $\operatorname{Spec} 0$ cũng vậy.
2. Hợp rời của một họ bất kỳ các lược đồ afin là một lược đồ (@ex:lrs-disjoint-union).
3. Không gian $\mathbb{P}^1_{\mathbb{Z}}$ là một lược đồ, vì mỗi điểm nằm trong một trong hai đường thẳng afin.
4. Không gian có một điểm và vành $\mathbb{Z}_{(3)}$ là một không gian vành địa phương, nhưng nó không phải là một lược đồ. Lân cận duy nhất của điểm ấy là cả không gian, mà $\operatorname{Spec}\mathbb{Z}_{(3)}$ có hai điểm.
5. Đường thẳng $\mathbb{R}$ với các hàm liên tục của nó là một không gian vành địa phương, nhưng không phải là một lược đồ. Một lược đồ afin là tựa compact (@prop:prsp-quasi-compact), và không có tập mở khác rỗng nào của $\mathbb{R}$ là tựa compact.
:::

## Các mảnh mở của lược đồ

::: proposition prop:schm-basis (Các tập mở afin tạo thành một cơ sở)
Cho $X$ là một lược đồ.

1. Các tập mở afin là một cơ sở của tôpô của $X$.
2. Với mỗi tập mở $U \subseteq X$, không gian con mở $(U, \mathcal{O}_X|_U)$ là một lược đồ.
3. Cho $U$ và $V$ là các tập mở afin và $x \in U \cap V$. Có một tập mở $W$ với $x \in W \subseteq U \cap V$ vừa là một tập mở cơ bản của $U$ vừa là một tập mở cơ bản của $V$.
:::

::: proof
1. Cho $W$ là một tập mở và $x \in W$. Điểm $x$ có một lân cận mở afin $U$. Các tập mở cơ bản của $U$ là một cơ sở của tôpô của $U$, nên một trong số đó chứa $x$ và nằm trong $W \cap U$. Tập ấy là afin.
2. Theo phần 1, mỗi điểm của $U$ có một lân cận mở afin nằm trong $U$.
3. Chọn $f \in \mathcal{O}_X(U)$ với $x \in U_f \subseteq U \cap V$, rồi chọn $g \in \mathcal{O}_X(V)$ với $x \in V_g \subseteq U_f$. Đặt $W = V_g$. Thu hẹp của $g$ lên $U_f$ là một phần tử của $\mathcal{O}_X(U)_f$, nên nó là $h/f^n$ với $h \in \mathcal{O}_X(U)$. Tập $W$ gồm các điểm của $U_f$ mà tại đó $g$ khác $0$. Trên $U_f$ hàm $f$ là một phần tử khả nghịch, nên đây là các điểm của $U_f$ mà tại đó $h$ khác $0$. Vậy $W = U_f \cap U_h = U_{fh}$.
:::

::: lean prop:schm-basis
:::

Lược đồ $(U, \mathcal{O}_X|_U)$ là một **lược đồ con mở** của $X$. Một cấu xạ $Y \to X$ có ảnh nằm trong $U$ cũng chính là một cấu xạ $Y \to U$, như ta đã thấy trong @sec:lrs-open.

::: example ex:schm-punctured (Một lược đồ con mở không phải là afin)
Cho $k$ là một trường và cho $U$ là mặt phẳng $\operatorname{Spec} k[x, y]$ bỏ đi gốc tọa độ. Theo @prop:schm-basis nó là một lược đồ, với phủ mở afin gồm $D(x)$ và $D(y)$. Theo @prop:aff-punctured nó không phải là afin, và $\Gamma(U, \mathcal{O}_U) = k[x, y]$. Vậy một lược đồ có thể là hợp của hai tập mở afin bên trong một lược đồ afin mà vẫn không phải là afin.
:::

Giao của hai tập mở afin là mở, nên nó là một lược đồ, nhưng nó không nhất thiết là afin. Trong @ex:schm-two-origins bạn thấy điều này. Phần 3 của mệnh đề có ích ở đây: các tập mở cơ bản đủ nhỏ thuộc về cả hai mảnh afin.

::: pitfall pit:schm-points-map (Một cấu xạ không chỉ là ánh xạ của nó trên các điểm)
Cho $A$ là một vành trong đó $p = 0$ với một số nguyên tố $p$. Khi đó $\varphi(a) = a^p$ là một đồng cấu vành $A \to A$, và $\varphi^{-1}(\mathfrak{p}) = \mathfrak{p}$ với mỗi iđêan nguyên tố $\mathfrak{p}$. Vậy cấu xạ $\operatorname{Spec} A \to \operatorname{Spec} A$ của $\varphi$ là ánh xạ đồng nhất trên các điểm. Với $A = \mathbb{F}_p[t]$ nó không phải là cấu xạ đồng nhất, vì nó kéo lùi hàm $t$ thành $t^p$. Để chứng tỏ hai cấu xạ bằng nhau, bạn hãy so sánh cả các hàm.
:::

::: check chk:schm-schemes
1. Tập con mở $\operatorname{Spec}\mathbb{Z} \setminus \{(2), (3)\}$ có phải là afin không? Vành của nó là gì?
2. Cho $X$ là một lược đồ có đúng một điểm. Chứng tỏ rằng $X$ là afin. Những vành nào xuất hiện?
3. Mô tả các cấu xạ từ một lược đồ $X$ đến $\operatorname{Spec}\mathbb{Z}[t]$ và đến $\operatorname{Spec}\mathbb{Z}[t, t^{-1}]$.
4. Cho $U$ là một tập mở afin của $X$, và cho $f \in \Gamma(X, \mathcal{O}_X)$. Vì sao $U \cap X_f$ là afin?
:::
