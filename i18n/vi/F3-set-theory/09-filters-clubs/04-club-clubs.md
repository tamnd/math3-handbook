---
title: Tập đóng không bị chặn
source: content/F3-set-theory/09-filters-clubs/04-club-clubs.md
source_hash: "02970c44"
translator: agent
reviewed_by: ""
---

Trên $\omega$, các tập có phần bù hữu hạn là các tập lớn tự nhiên. Trên $\omega_1$ có nhiều ứng viên tự nhiên hơn. Một tập con đếm được của $\omega_1$ bị chặn, theo @prop:wo-sup và @prop:cho-countable-union, nên các tập có phần bù đếm được tạo thành một bộ lọc chứa mỗi đuôi. Nhưng thứ tự của $\omega_1$ cho một khái niệm tinh hơn. Nó là chủ đề của phần còn lại của chương. Trong mục này và ba mục tiếp theo, $\kappa$ là một bản số chính quy không đếm được (@def:cof-regular), và bạn có thể nghĩ tới $\kappa = \omega_1$. Mỗi bản số kế tiếp là chính quy theo @thm:cof-successor-regular, nên $\omega_1$ và $\omega_2$ là các ví dụ.

::: definition def:club-club (Tập club)
Cho $C \subseteq \kappa$. Tập $C$ là *đóng* trong $\kappa$ nếu $\alpha \in C$ với mỗi số thứ tự giới hạn $\alpha < \kappa$ có $\sup(C \cap \alpha) = \alpha$. Nó *không bị chặn* trong $\kappa$ nếu với mỗi $\beta < \kappa$ có $\gamma \in C$ với $\gamma \ge \beta$. Một **tập club** trong $\kappa$ là một tập con đóng không bị chặn của $\kappa$.
:::

::: lean def:club-club
:::

Một tập $C$ là đóng khi và chỉ khi $\sup X \in C$ với mỗi $X \subseteq C$ khác rỗng có $\sup X < \kappa$. Nếu $X$ có một phần tử lớn nhất thì $\sup X$ là phần tử đó. Nếu không, $\alpha = \sup X$ là một số thứ tự giới hạn và $\sup (C \cap \alpha) = \alpha$. Vậy giới hạn của mỗi dãy tăng các điểm của $C$ thuộc $C$, nếu nó nhỏ hơn $\kappa$. @fig:club-club cho thấy một tập club trong $\omega_1$.

::: figure fig:club-club {fig=f3-club-club width=0.9}
Một tập club trong $\omega_1$, vẽ trên một đường thẳng đi lên tới $\omega_1$. Mỗi dãy tăng các điểm của tập club, được tô màu, có cận trên nhỏ nhất nằm trong tập club, tại một vòng tròn tô đặc. Các số thứ tự kế tiếp, vẽ bằng chấm rỗng, tạo thành một tập không bị chặn nhưng không đóng.
:::

*Các ví dụ trong* $\omega_1$. Tập $\omega_1$ là một tập club, và mỗi đuôi $\{\alpha : \beta < \alpha < \omega_1\}$ cũng vậy. Các số thứ tự giới hạn đếm được tạo thành một tập club: cận trên nhỏ nhất của các số thứ tự giới hạn là một số thứ tự giới hạn, và $\beta + \omega$ là một số thứ tự giới hạn lớn hơn $\beta$. Các số thứ tự kế tiếp tạo thành một tập không bị chặn nhưng không đóng: $\omega$ là cận trên nhỏ nhất của các số thứ tự kế tiếp nhỏ hơn nó. Một tập đếm được không phải là tập club, vì nó bị chặn. Tập $\omega + 1 = \{0, 1, \dots, \omega\}$ đóng nhưng bị chặn.

Định lý sau là công cụ chính. Nó cần $\operatorname{cf} \kappa > \omega$, và đó là lý do ta lấy $\kappa$ chính quy và không đếm được.

::: theorem thm:club-club-filter (Bộ lọc club)
Cho $\kappa$ là một bản số chính quy không đếm được.

1. Giao của ít hơn $\kappa$ tập club trong $\kappa$ là một tập club.
2. Các tập $A \subseteq \kappa$ chứa một tập club tạo thành một bộ lọc trên $\kappa$, gọi là *bộ lọc club*. Nó chứa giao của mỗi họ gồm ít hơn $\kappa$ phần tử của nó, và nó không chứa tập bị chặn nào.
:::

::: proof
*Phần 1.* Cho $\lambda < \kappa$, và cho $C_\xi$ là một tập club với mỗi $\xi < \lambda$, có giao là $C$. Cho $\alpha < \kappa$ là một số thứ tự giới hạn có $\sup(C \cap \alpha) = \alpha$. Với mỗi $\xi$, $C_\xi \cap \alpha \supseteq C \cap \alpha$, nên $\sup (C_\xi \cap \alpha) = \alpha$ và $\alpha \in C_\xi$. Vậy $C$ đóng.

Về tính không bị chặn, cho $\beta < \kappa$. Ta dựng $\beta_0 < \beta_1 < \dots$ nhỏ hơn $\kappa$. Đặt $\beta_0 = \beta$. Khi đã có $\beta_n$, gọi $\gamma_{n, \xi}$ là phần tử nhỏ nhất của $C_\xi$ lớn hơn $\beta_n$, với mỗi $\xi < \lambda$, và đặt $\beta_{n+1} = \sup_{\xi < \lambda} (\gamma_{n, \xi} + 1)$. Đây là cận trên nhỏ nhất của $\lambda < \kappa$ số thứ tự nhỏ hơn $\kappa$, nên $\beta_{n+1} < \kappa$, vì $\kappa$ chính quy. Đặt $\alpha = \sup_n \beta_n$. Khi đó $\alpha < \kappa$, vì $\operatorname{cf} \kappa > \omega$, và $\alpha$ là một số thứ tự giới hạn. Với mỗi $\xi$, các điểm $\gamma_{n, \xi}$ của $C_\xi$ thỏa $\beta_n < \gamma_{n, \xi} < \beta_{n+1} < \alpha$. Vậy $\sup (C_\xi \cap \alpha) = \alpha$, và $\alpha \in C_\xi$. Do đó $\alpha \in C$ và $\alpha > \beta$.

*Phần 2.* Tập $\kappa$ là một tập club. Tập rỗng không chứa tập club nào, vì một tập club không bị chặn nên khác rỗng. Một tập chứa một tập chứa tập club thì cũng chứa tập club đó. Nếu $A_\xi \supseteq C_\xi$ với $\xi < \lambda < \kappa$ thì $\bigcap_\xi A_\xi$ chứa tập club $\bigcap_\xi C_\xi$, theo phần 1. Một tập bị chặn không chứa tập không bị chặn nào, nên nó không chứa tập club nào.
:::

::: lean thm:club-club-filter
:::

Với $\kappa = \omega_1$, bộ lọc club đóng với các giao đếm được, và nó không chứa tập đếm được nào. Mục 9.7 chỉ ra rằng nó không phải là một siêu lọc. Các hàm chuẩn tắc cho nhiều tập club. Chương 4 đã định nghĩa chúng trên mọi số thứ tự (@def:tfr-normal). Ở đây một hàm $f : \kappa \to \kappa$ là *chuẩn tắc* nếu nó tăng chặt và $f(\alpha) = \sup_{\beta < \alpha} f(\beta)$ với mỗi số thứ tự giới hạn $\alpha < \kappa$. Như trong Chương 4, $f(\beta) \ge \beta$ với mỗi $\beta$ (@lem:wo-increasing).

::: proposition prop:club-fixed-points (Tập club từ hàm chuẩn tắc)
Cho $\kappa$ là một bản số chính quy không đếm được, và cho $f : \kappa \to \kappa$ là hàm chuẩn tắc. Khi đó tập giá trị của $f$ và tập $\{\alpha < \kappa : f(\alpha) = \alpha\}$ các điểm bất động của $f$ là các tập club trong $\kappa$.
:::

::: proof
*Tập giá trị.* Nó không bị chặn, vì $f(\beta) \ge \beta$. Cho $\alpha < \kappa$ là một số thứ tự giới hạn có $\sup(\operatorname{ran} f \cap \alpha) = \alpha$. Tập $\{\beta : f(\beta) < \alpha\}$ là một đoạn đầu của $\kappa$, nên nó là một số thứ tự $\delta$, và $0 < \delta \le \alpha$. Nếu $\delta = \gamma + 1$ thì $f(\gamma)$ là phần tử lớn nhất của $\operatorname{ran} f \cap \alpha$, và cận trên nhỏ nhất là $f(\gamma) < \alpha$. Vậy $\delta$ là một số thứ tự giới hạn, và $f(\delta) = \sup_{\beta < \delta} f(\beta) = \sup(\operatorname{ran} f \cap \alpha) = \alpha$.

*Các điểm bất động.* Cho $\alpha < \kappa$ là một số thứ tự giới hạn có $\sup(D \cap \alpha) = \alpha$, trong đó $D$ là tập các điểm bất động. Khi đó $f(\alpha) = \sup_{\beta < \alpha} f(\beta) = \sup_{\beta \in D \cap \alpha} f(\beta) = \sup (D \cap \alpha) = \alpha$, vì $f$ tăng và $D \cap \alpha$ đồng cuối trong $\alpha$. Vậy $D$ đóng. Về tính không bị chặn, cho $\beta < \kappa$, và đặt $\beta_0 = \beta + 1$ và $\beta_{n+1} = f(\beta_n)$. Dãy này không giảm, và $\alpha = \sup_n \beta_n < \kappa$ vì $\operatorname{cf} \kappa > \omega$. Nếu dãy là hằng từ một $n$ nào đó trở đi thì $\alpha = \beta_n$ là một điểm bất động. Nếu không, $\alpha$ là một số thứ tự giới hạn, và $f(\alpha) = \sup_n f(\beta_n) = \sup_n \beta_{n+1} = \alpha$. Trong cả hai trường hợp $\alpha > \beta$.
:::

::: lean prop:club-fixed-points
:::

Nửa sau chính là @thm:tfr-fixed-point bên trong $\kappa$. Chẳng hạn, $\alpha \mapsto \omega^\alpha$ là hàm chuẩn tắc theo @prop:oar-exp-laws, và nó gửi $\omega_1$ vào $\omega_1$. Vậy các số epsilon nhỏ hơn $\omega_1$ tạo thành một tập club trong $\omega_1$. Ánh xạ $\alpha \mapsto \omega \cdot \alpha$ cũng là hàm chuẩn tắc, và tập giá trị của nó gồm $0$ cùng với các số thứ tự giới hạn đếm được.

::: check chk:club-clubs
1. Tập nào sau đây là tập club trong $\omega_1$? (a) $\{\omega \cdot \alpha : \alpha < \omega_1\}$. (b) $\{\alpha + 1 : \alpha < \omega_1\}$. (c) $\{\alpha : \omega^2 < \alpha < \omega_1\}$. (d) Tập các $\alpha$ đếm được sao cho $\alpha$ là giới hạn của các số thứ tự giới hạn.
2. Vì sao một tập con đếm được của $\omega_1$ bị chặn?
3. Chứng minh của @thm:club-club-filter dùng việc $\kappa$ chính quy ở đâu, và dùng $\operatorname{cf} \kappa > \omega$ ở đâu?
:::
