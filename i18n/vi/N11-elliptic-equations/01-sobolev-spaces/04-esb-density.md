---
title: "Các hàm trơn là trù mật"
source: content/N11-elliptic-equations/01-sobolev-spaces/04-esb-density.md
source_hash: "0b256fb5"
translator: agent
reviewed_by: ""
---

## Bên trong tập mở

Định nghĩa của $W^{k,p}(U)$ nói về các hàm thử, không nói về giới hạn. Bây giờ ta chứng tỏ rằng mỗi phần tử là một giới hạn của các hàm trơn. Cần hai công cụ: phép làm trơn từ @sec:esb-weak, và phép nhân với một hàm trơn.

::: lemma lem:esb-leibniz (Một nhân tử trơn)
Cho $u \in W^{1,p}(U)$, $1 \le p \le \infty$, và cho $\zeta \in C^\infty(U)$ bị chặn với các đạo hàm cấp một bị chặn. Khi đó $\zeta u \in W^{1,p}(U)$ và $\partial_i (\zeta u) = \zeta \, \partial_i u + u \, \partial_i \zeta$. Nếu $u \in W^{k,p}(U)$ và mọi đạo hàm của $\zeta$ tới cấp $k$ đều bị chặn thì $\zeta u \in W^{k,p}(U)$, và quy tắc Leibniz đúng.
:::

::: proof
Với một hàm thử $\varphi$, tích $\zeta \varphi$ cũng là một hàm thử, và
$$ \int_U \zeta u \, \partial_i \varphi \, dx = \int_U u \, \big( \partial_i (\zeta \varphi) - \varphi \, \partial_i \zeta \big) \, dx = -\int_U (\zeta \, \partial_i u + u \, \partial_i \zeta) \, \varphi \, dx . $$
Hàm trong ngoặc thuộc $L^p(U)$. Với $k > 1$, dùng điều này cho các đạo hàm của $u$, lần lượt từng cấp một.
:::

::: proposition prop:esb-local-approximation (Xấp xỉ bên trong)
Cho $1 \le p < \infty$ và $u \in W^{k,p}(U)$.

1. Nếu $V \Subset U$ thì $u * \rho_\varepsilon \to u$ trong $W^{k,p}(V)$ khi $\varepsilon \to 0$.
2. Nếu $u = 0$ hầu khắp nơi ngoài một tập con compact của $U$ thì $u \in W_0^{k,p}(U)$.
3. $C_c^\infty(\mathbb{R}^n)$ trù mật trong $W^{k,p}(\mathbb{R}^n)$, nên $W_0^{k,p}(\mathbb{R}^n) = W^{k,p}(\mathbb{R}^n)$.
:::

::: proof
*Phần 1.* Theo @lem:esb-mollify, $\partial^\alpha (u * \rho_\varepsilon) = (\partial^\alpha u) * \rho_\varepsilon$ trên $V$ khi $\varepsilon$ nhỏ. Theo @prop:lsp-mollify, hàm này hội tụ tới $\partial^\alpha u$ trong $L^p(V)$. Để dùng được mệnh đề đó, đặt $\partial^\alpha u = 0$ ngoài một lân cận compact của $\bar V$ trong $U$.

*Phần 2.* Khi $\varepsilon$ nhỏ, các hàm $u * \rho_\varepsilon$ đều bằng $0$ ngoài cùng một tập con compact của $U$, nên chúng là các hàm thử. Chúng hội tụ theo phần 1.

*Phần 3.* Cho $\chi$ là một hàm cắt cho $\bar B_1$ có giá trong $B_2$, và $\chi_R(x) = \chi(\frac xR)$. Các đạo hàm cấp $j$ của $\chi_R$ không vượt quá $C R^{-j}$. Vậy $\chi_R u \to u$ trong $W^{k,p}(\mathbb{R}^n)$ khi $R \to \infty$, theo quy tắc Leibniz và định lý hội tụ bị trội. Các hàm $\chi_R u$ thuộc $W_0^{k,p}(\mathbb{R}^n)$ theo phần 2.
:::

## Định lý Meyers và Serrin

Gần $\partial U$, bán kính của hàm làm trơn phải co lại. Ta làm được điều này bằng cách dùng một bán kính cho mỗi lớp của $U$.

::: theorem thm:esb-meyers-serrin (Định lý Meyers-Serrin)
Cho $U$ là một tập mở bất kỳ và $1 \le p < \infty$. Khi đó các hàm trong $C^\infty(U) \cap W^{k,p}(U)$ trù mật trong $W^{k,p}(U)$. Đây là **định lý Meyers-Serrin**.
:::

::: proof
Kế hoạch: cắt $u$ thành các mảnh nằm trong các lớp mỏng, làm trơn mỗi mảnh với một bán kính riêng, rồi cộng lại.

*Các lớp.* Với $j \ge 1$, gọi $U_j$ là tập mọi $x \in U$ với $|x| < j$ và có khoảng cách tới $\mathbb{R}^n \setminus U$ lớn hơn $\frac1j$, và đặt $U_0 = U_{-1} = \emptyset$. Khi đó $\bar U_j$ là một tập con compact của $U_{j+1}$, và $U$ là hợp của các $U_j$. Tập compact $K_j = \bar U_j \setminus U_{j-1}$ nằm trong tập mở $V_j = U_{j+1} \setminus \bar U_{j-2}$ (@fig:esb-meyers-serrin). Các tập $K_j$ phủ $U$, và $U_m$ chỉ giao với $V_j$ khi $j \le m + 1$.

*Các mảnh.* Cho $\eta_j$ là một hàm cắt cho $K_j$ có giá trong $V_j$. Gần mỗi điểm của $U$ chỉ có hữu hạn $\eta_j$ khác $0$, nên $\sigma = \sum_j \eta_j$ trơn, và $\sigma \ge 1$ trên $U$. Các hàm $\zeta_j = \frac{\eta_j}{\sigma}$ là các hàm thử với $\sum_j \zeta_j = 1$ trên $U$.

*Làm trơn.* Cho $u \in W^{k,p}(U)$ và $\delta > 0$. Hàm $\zeta_j u$ bằng $0$ ngoài một tập con compact của $V_j$. Theo @prop:esb-local-approximation, ta chọn được $\varepsilon_j > 0$ sao cho $w_j = (\zeta_j u) * \rho_{\varepsilon_j}$ thuộc $C_c^\infty(V_j)$ và
$$ \lVert w_j - \zeta_j u \rVert_{W^{k,p}(U)} \le 2^{-j} \delta . $$

*Cộng lại.* Đặt $v = \sum_j w_j$. Trên mỗi $U_m$ chỉ các số hạng với $j \le m + 1$ khác $0$, nên $v$ trơn trong $U$. Trên $U_m$ ta có $v - u = \sum_{j \le m+1} (w_j - \zeta_j u)$, nên $\lVert v - u \rVert_{W^{k,p}(U_m)} \le \delta$. Khi $m \to \infty$, định lý hội tụ đơn điệu cho $\lVert v - u \rVert_{W^{k,p}(U)} \le \delta$. Vậy $v \in W^{k,p}(U)$, và $v$ gần $u$.
:::

::: figure fig:esb-meyers-serrin {fig=n11-esb-meyers-serrin width=0.7}
Các tập $U_1, U_2, \dots$ trong một tập mở $U$. Một lớp $V_j = U_{j+1} \setminus \bar U_{j-2}$ được tô bóng, với tập compact $K_j$ bên trong nó tô đậm hơn. Các đĩa nhỏ cho thấy bán kính $\varepsilon_j$ của hàm làm trơn trong mỗi lớp. Bán kính này tiến tới $0$ khi tới biên.
:::

Vậy hai ứng viên của @sec:esb-opening là cùng một không gian: các hàm có đạo hàm yếu thuộc $L^p$, và các giới hạn của các hàm trơn. Không cần điều kiện nào đối với $U$. Cái giá phải trả là các hàm trơn có thể xử sự rất xấu tại $\partial U$.

::: pitfall pit:esb-boundary-smooth (Trơn bên trong không phải là trơn tới tận biên)
Cho $U$ là đĩa đơn vị bỏ đi đoạn thẳng $[0, 1) \times \{0\}$, và cho $u$ là góc $\theta \in (0, 2\pi)$ nhân với một hàm cắt $\eta(r)$ bằng $1$ khi $\frac14 \le r \le \frac34$ và bằng $0$ gần $r = 0$ và gần $r = 1$. Khi đó $u$ trơn trong $U$ và thuộc $W^{1,p}(U)$ với mọi $p$. Nhưng $u$ không là giới hạn của các hàm $v$ lớp $C^1$ trên $\bar U$, tức là trên đĩa đóng. Các hàm $v$ như vậy thỏa mãn
$$ \int_{B_1} v \, \partial_2 \varphi \, dx = -\int_{B_1} \partial_2 v \, \varphi \, dx \qquad \text{với } \varphi \in C_c^\infty(B_1) , $$
và khi đó $u$ cũng phải thỏa mãn. Nhưng $u$ có bước nhảy $2\pi$ trên đoạn thẳng, và tích phân từng phần cho thêm $2\pi \int_0^1 \eta(r) \varphi(r, 0) \, dr$.
:::

Với $p = \infty$, định lý sai. Nếu các hàm trơn $v_j$ hội tụ tới $|x|$ trong $W^{1,\infty}(-1, 1)$ thì $v_j'$ hội tụ đều, và giới hạn liên tục. Nhưng $\operatorname{sgn}$ không bằng hầu khắp nơi một hàm liên tục nào.

::: check chk:esb-density
1. $C_c^\infty(U)$ có trù mật trong $L^p(U)$ không? Nó có trù mật trong $W^{1,p}(U)$ với $U = (0, 1)$ không? Lấy $u = 1$.
2. Chứng minh của @thm:esb-meyers-serrin dùng $p < \infty$ ở đâu?
3. Cho $u \in W^{1,p}(U)$ với $u \ge 0$. Hàm $v$ trong chứng minh có $\ge 0$ không?
:::
