---
title: "Ba phạm trù và các nhóm của chúng"
source: content/F14-monoidal-categories/11-tannakian-categories/07-tnag-examples.md
source_hash: "bedefe06"
translator: agent
reviewed_by: ""
---

Các không gian phân bậc, các biểu diễn của nhóm trừu tượng $\mathbb{Z}$ và các biểu diễn của một nhóm hữu hạn đều có hàm tử quên. Vậy mỗi phạm trù trong số này có một lược đồ nhóm. Đó là lược đồ nhóm nào?

## Không gian phân bậc

::: proposition prop:tnag-graded (Không gian phân bậc)
Cho $\Gamma$ là một nhóm abel và $K$ là một trường bất kỳ. Gọi $\mathcal{C}$ là phạm trù các không gian hữu hạn chiều phân bậc theo $\Gamma$, viết là $V = \bigoplus_\gamma V_\gamma$, với $(V \otimes W)_\gamma = \bigoplus_{\alpha \beta = \gamma} V_\alpha \otimes W_\beta$ và phép đổi chỗ. Nhóm của phạm trù này đối với hàm tử quên là [[diagonalizable-group-scheme|lược đồ nhóm chéo hóa được]] $D(\Gamma)$. Một điểm $\chi \in \operatorname{Hom}(\Gamma, R^\times)$ tác động lên $V_\gamma \otimes R$ bởi vô hướng $\chi(\gamma)$.
:::

::: proof
Theo mục 2 của @ex:rphf-comodules, một đối môđun trên $K[\Gamma]$ là một không gian phân bậc theo $\Gamma$, với $\rho(v) = v \otimes \gamma$ khi $v \in V_\gamma$. Đối tác động @eq:rphf-comodule-tensor trên $V \otimes W$ đưa $v \otimes w$ đến $v \otimes w \otimes \alpha \beta$ với $v \in V_\alpha$ và $w \in W_\beta$. Vậy $\mathcal{C} = \operatorname{Rep}_K(D(\Gamma))$ với cùng tích tensor, cùng phép đổi chỗ và cùng hàm tử quên, và @thm:tnag-recover cho ta nhóm. Tác động được cho bởi @eq:tnag-action.
:::

Với $\Gamma = \mathbb{Z}$, nhóm này là $\mathbb{G}_m$, và $t \in R^\times$ tác động lên $V_n$ bởi $t^n$, như trong @sec:tnag-opening.

## Biểu diễn của nhóm các số nguyên

Một biểu diễn của nhóm trừu tượng $\mathbb{Z}$ là một không gian với một ánh xạ khả nghịch $T$.

::: lemma lem:tnag-jordan (Phân tích Jordan nhân tính)
Cho $K$ là một trường đóng đại số và $T$ là một ánh xạ tuyến tính khả nghịch của một không gian hữu hạn chiều $V$ trên $K$. Có đúng một cặp $(T_s, T_u)$ các ánh xạ tuyến tính sao cho $T = T_s T_u = T_u T_s$, $T_s$ chéo hóa được và $T_u - 1$ lũy linh. Trên $V_\lambda = \{ v : (T - \lambda)^n v = 0 \text{ với một số mũ } n \}$, ánh xạ $T_s$ là vô hướng $\lambda$.
:::

Một ánh xạ tuyến tính $U$ được gọi là *lũy đơn* nếu $U - 1$ lũy linh. Vậy $T_u$ là *phần lũy đơn* của $T$, và $T_s$ là *phần nửa đơn*.

::: proof
Theo @thm:minp-jordan-chevalley, có đúng một cặp $(D, M)$ với $T = D + M$, $DM = MD$, $D$ chéo hóa được và $M$ lũy linh. Không gian $V$ là tổng trực tiếp của các $V_\lambda$. Ánh xạ $D'$ bằng $\lambda$ trên mỗi $V_\lambda$ và ánh xạ $T - D'$ có các tính chất này, nên $D = D'$. Vì $T$ khả nghịch nên mọi $\lambda$ với $V_\lambda \neq 0$ đều khác $0$, và $D$ khả nghịch. Đặt $T_s = D$ và $T_u = 1 + D^{-1} M$. Khi đó $T_s T_u = D + M = T$, và $D^{-1} M$ lũy linh vì $D^{-1}$ và $M$ giao hoán với nhau. Ngược lại, cho $(T_s, T_u)$ là một cặp như trong bổ đề. Khi đó $T = T_s + T_s (T_u - 1)$, và số hạng thứ hai lũy linh và giao hoán với $T_s$. Vậy $T_s = D$ và $T_u = D^{-1} T$.
:::

::: example ex:tnag-jordan (Một ma trận)
Đặt $T = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$. Giá trị riêng duy nhất là 2, nên
$$ T_s = \begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix} , \qquad T_u = \begin{pmatrix} 1 & \frac{1}{2} \\ 0 & 1 \end{pmatrix} , \qquad \log T_u = \begin{pmatrix} 0 & \frac{1}{2} \\ 0 & 0 \end{pmatrix} . $$
Xem @fig:tnag-jordan.
:::

::: figure fig:tnag-jordan {fig=f14-tnag-jordan width=0.95}
Ánh xạ $T$ của @ex:tnag-jordan được thực hiện qua hai bước trên hình vuông đơn vị. Phần lũy đơn $T_u$ làm hình vuông trượt thành một hình bình hành, và diện tích vẫn là 1. Phần nửa đơn $T_s$ nhân mọi vectơ với 2.
:::

::: theorem thm:tnag-integers (Nhóm của các biểu diễn của $\mathbb{Z}$)
Cho $K$ là một trường đóng đại số có đặc số 0, và đặt $G = \mathbb{G}_a \times D(K^\times)$, trong đó $K^\times$ được xem như một nhóm trừu tượng. Gọi $\mathcal{C}$ là phạm trù các biểu diễn hữu hạn chiều của nhóm trừu tượng $\mathbb{Z}$, với tác động đường chéo trên $\otimes$ và phép đổi chỗ.

1. Có một đẳng cấu $\operatorname{Rep}_K(G) \to \mathcal{C}$ giữa các phạm trù monoidal đối xứng, giữ nguyên các không gian và các ánh xạ tuyến tính. Vậy nhóm của $\mathcal{C}$ đối với hàm tử quên là $G$.
2. Phần tử sinh của $\mathbb{Z}$ tác động như điểm $(1, \operatorname{id})$ của $G(K) = K \times \operatorname{Hom}(K^\times, K^\times)$.
:::

::: proof
*Bước 1: các biểu diễn của $G$.* Các điểm $(r, \chi) = (r, 1)(0, \chi)$ của $G$ là tích của các điểm giao hoán với nhau của hai nhân tử. Vậy một biểu diễn của $G$ trên $V$ gồm một biểu diễn của $\mathbb{G}_a$ và một biểu diễn của $D(K^\times)$ giao hoán với nhau. Theo @prop:tnag-graded, biểu diễn thứ hai là một phân bậc $V = \bigoplus_{\lambda \in K^\times} V_\lambda$.

Đối với biểu diễn thứ nhất, ta viết đối tác động của $K[x]$ là $\rho(v) = \sum_i M_i(v) \otimes x^i$. Với mỗi $v$, tổng này hữu hạn, và $V$ hữu hạn chiều, nên $M_i = 0$ với $i$ đủ lớn. Các luật của một đối môđun là
$$ M_0 = 1 , \qquad M_i M_j = \tbinom{i + j}{i} M_{i + j} . $$ {#eq:tnag-additive-comodule}
Trong đặc số 0, điều đó có nghĩa là $M_i = M^i / i!$ với $M = M_1$, và $M$ lũy linh. Ngược lại, mỗi $M$ lũy linh cho ta một đối tác động. Vậy $r \in R$ tác động như $\exp(rM)$. Hai tác động giao hoán với nhau trên mọi $R$ khi và chỉ khi $M$ tương thích với phân bậc. Để thấy điều đó, ta lấy $R = K[x] \otimes K[K^\times]$, điểm $x$ của $\mathbb{G}_a$ và điểm $\lambda \mapsto \lambda$ của $D(K^\times)$. Với $v \in V_\lambda$ và $M_i(v) = \sum_\mu w_\mu$, trong đó $w_\mu \in V_\mu$, ta so sánh $\sum_\mu w_\mu \otimes x^i \otimes \mu$ với $\sum_\mu w_\mu \otimes x^i \otimes \lambda$.

Vậy một biểu diễn của $G$ là một không gian phân bậc $V = \bigoplus_\lambda V_\lambda$ với một ánh xạ lũy linh $M$ bậc $0$, và các ánh xạ giữa các biểu diễn là các ánh xạ tuyến tính tương thích với phân bậc và giao hoán với $M$.

*Bước 2: hàm tử.* Ta đưa $(V, M)$ đến $V$ với $T = \lambda \exp(M)$ trên $V_\lambda$. Đó là tác động của điểm $(1, \operatorname{id})$, và đây là khẳng định 2. Hàm tử này tương thích với các tích tensor, vì các điểm của $G(K)$ tác động lên $V \otimes W$ bởi $T \otimes T$. Nó giữ nguyên phép đổi chỗ và vật đơn vị.

*Bước 3: nghịch đảo.* Cho $T$ là một ánh xạ khả nghịch của $V$. Theo @lem:tnag-jordan, $T = T_s T_u$, và các không gian $V_\lambda$ mà trên đó $T_s = \lambda$ lập thành một phân bậc. Ánh xạ
$$ M = \log T_u = \sum_{i \geq 1} \frac{(-1)^{i - 1}}{i} (T_u - 1)^i $$
là lũy linh, nó tương thích với phân bậc vì $T_u$ giao hoán với $T_s$, và $\exp(M) = T_u$. Theo hướng ngược lại, nếu $T = \lambda \exp(M)$ trên $V_\lambda$ thì theo tính duy nhất trong bổ đề, $T_s$ bằng $\lambda$ trên $V_\lambda$ và $T_u = \exp(M)$, còn $\log \exp(M) = M$. Vậy trên các vật, hai phép dựng là nghịch đảo của nhau.

*Bước 4: các cấu xạ.* Cho $h \colon V \to W$ là một ánh xạ tuyến tính với $hT = T'h$. Khi đó $h$ đưa $V_\lambda$ vào $W_\lambda$, vì $(T' - \lambda)^n h = h (T - \lambda)^n$. Vậy $h T_s = T'_s h$, do đó $h T_u = T'_u h$, và $h$ giao hoán với $M$ và $M'$, vì đó là các đa thức theo $T_u$ và $T'_u$. Ngược lại, một ánh xạ tương thích với các phân bậc và giao hoán với $M$ và $M'$ thì thỏa mãn $hT = T'h$. Vậy hàm tử này là một đẳng cấu giữa các phạm trù. Theo @thm:tnag-recover, nhóm của $\mathcal{C}$ là $G$.
:::

Nhóm $\mathbb{Z}$ có một phần tử sinh, nhưng $G(K)$ rất lớn: mỗi đồng cấu $\chi \colon K^\times \to K^\times$ cho ta một họ tự nhiên bằng $\chi(\lambda)$ trên $V_\lambda$.

## Nhóm hữu hạn

::: example ex:tnag-finite-groups (Trở lại định lý Tannaka cho nhóm hữu hạn)
Cho $\Gamma$ là một nhóm hữu hạn và $K$ là một trường bất kỳ. Theo mục 1 của @ex:rphf-comodules, các biểu diễn của $\Gamma$ là các đối môđun trên $K^\Gamma$. Vậy $\operatorname{Rep}_K(\Gamma)$ là phạm trù của lược đồ nhóm hằng $G$ với $\mathcal{O}(G) = K^\Gamma$. Theo @thm:tnag-recover, các tự đẳng cấu tensor của $\omega$ trên $K$ là các phần tử của $G(K)$, và theo @ex:tnag-groups, $G(K) = \Gamma$.
:::

::: check chk:tnag-examples
1. Tìm $T_s$, $T_u$ và $\log T_u$ với $T = \begin{pmatrix} 3 & 6 \\ 0 & 3 \end{pmatrix}$.
2. Chứng minh của @thm:tnag-integers dùng đặc số 0 ở đâu? Chỉ ra rằng trong đặc số $p$, mỗi $T$ với $T - 1$ lũy linh thỏa mãn $T^{p^k} = 1$ với một $k$ nào đó.
3. Nhóm nào tương ứng với các không gian phân bậc theo $\mathbb{Z}/2$ với phép đổi chỗ, trong đặc số 2?
:::
