---
title: Bản số chính quy và bản số kỳ dị
source: content/F3-set-theory/08-cofinality-konig/02-cof-regular.md
source_hash: "9ee94c22"
translator: agent
reviewed_by: ""
---

Theo @prop:cof-cof-cof, độ đồng cuối của một bản số vô hạn $\kappa$ là một bản số vô hạn không vượt quá $\kappa$. Các bản số có độ đồng cuối bằng chính nó là các bản số mà không con đường ngắn hơn nào đi tới được.

::: definition def:cof-regular (Bản số chính quy)
Một bản số vô hạn $\kappa$ là một **bản số chính quy** nếu $\operatorname{cf} \kappa = \kappa$.
:::

::: lean def:cof-regular
:::

::: definition def:cof-singular (Bản số kỳ dị)
Một bản số vô hạn $\kappa$ là một **bản số kỳ dị** nếu $\operatorname{cf} \kappa < \kappa$.
:::

::: lean def:cof-singular
:::

Phần 3 của @ex:cof-small nói rằng $\aleph_0$ là chính quy. Theo @prop:cof-cof-cof, $\operatorname{cf} \alpha$ là một bản số chính quy với mỗi số thứ tự giới hạn $\alpha$. Trong một bản số chính quy, mỗi tập con nhỏ đều bị chặn.

::: lemma lem:cof-bounded (Các tập con nhỏ bị chặn)
Cho $\kappa$ là một bản số vô hạn. Mỗi tập con $X \subseteq \kappa$ với $|X| < \operatorname{cf} \kappa$ bị chặn trong $\kappa$: có một $\beta < \kappa$ nằm trên mỗi phần tử của $X$.
:::

::: proof
Nếu $X$ đồng cuối, kiểu thứ tự của nó sẽ ít nhất là $\operatorname{cf} \kappa$. Khi đó $|X| \ge \operatorname{cf} \kappa$, vì $\operatorname{cf} \kappa$ là một bản số (@prop:cof-cof-cof). Vậy $X$ không đồng cuối, và có một $\beta < \kappa$ với $\gamma < \beta$ cho mỗi $\gamma \in X$.
:::

::: lean lem:cof-bounded
:::

Từ đây trở đi, ta giả sử tiên đề chọn.

::: theorem thm:cof-successor-regular (Các bản số kế tiếp là chính quy)
Với mỗi bản số vô hạn $\kappa$, bản số kế tiếp $\kappa^+$ là chính quy.
:::

::: proof
Cho $X \subseteq \kappa^+$ đồng cuối, và giả sử $|X| \le \kappa$. Số thứ tự $\kappa^+$ là một số thứ tự giới hạn, nên mỗi $\beta < \kappa^+$ nằm dưới một $\gamma \in X$ nào đó, và $\kappa^+ = \bigcup_{\gamma \in X} \gamma$. Mỗi $\gamma \in X$ là một số thứ tự nhỏ hơn $\kappa^+$, nên $|\gamma| \le \kappa$. Chặn của hợp (@thm:crd-union-bound) và @thm:crd-hessenberg cho $\kappa^+ \le |X| \cdot \kappa \le \kappa \cdot \kappa = \kappa$. Điều này sai. Vậy mỗi tập con đồng cuối của $\kappa^+$ có lực lượng $\kappa^+$, và $\operatorname{cf} \kappa^+ = \kappa^+$.
:::

::: lean thm:cof-successor-regular
:::

Chứng minh dùng tiên đề chọn trong chặn của hợp: nó chọn một đơn ánh từ mỗi $\gamma \in X$ vào $\kappa$. Vậy $\aleph_{\alpha + 1}$ là chính quy với mỗi số thứ tự $\alpha$. Với một chỉ số giới hạn, độ đồng cuối của aleph bằng độ đồng cuối của chỉ số.

::: proposition prop:cof-aleph-omega (Độ đồng cuối của một aleph giới hạn)
Với mỗi số thứ tự giới hạn $\alpha$, $\operatorname{cf} \aleph_\alpha = \operatorname{cf} \alpha$. Đặc biệt $\operatorname{cf} \aleph_\omega = \aleph_0$, và $\aleph_\omega$ là kỳ dị.
:::

::: proof
Với $\alpha$ giới hạn, số thứ tự đầu $\omega_\alpha$ là cận trên nhỏ nhất của các $\omega_\xi$ với $\xi < \alpha$. Cho $X$ là một tập con đồng cuối của $\alpha$ có kiểu $\operatorname{cf} \alpha$. Ánh xạ $\xi \mapsto \omega_\xi$ tăng chặt, nên $\{\omega_\xi : \xi \in X\}$ có cùng kiểu, và nó đồng cuối trong $\omega_\alpha$. Vậy $\operatorname{cf} \omega_\alpha \le \operatorname{cf} \alpha$.

Với chiều ngược lại, cho $Y$ là một tập con đồng cuối của $\omega_\alpha$ có kiểu $\operatorname{cf} \omega_\alpha$. Với $y \in Y$, gọi $h(y)$ là $\xi$ nhỏ nhất với $y < \omega_\xi$, số này nhỏ hơn $\alpha$. Cho $\xi < \alpha$. Có một $y \in Y$ với $y \ge \omega_\xi$, và khi đó $h(y) > \xi$. Vậy $h$ đồng cuối trong $\alpha$, và @lem:cof-any-map cho $\operatorname{cf} \alpha \le \operatorname{cf} \omega_\alpha$.
:::

::: lean prop:cof-aleph-omega
:::

Vậy $\aleph_\omega$, $\aleph_{\omega \cdot 2}$ và $\aleph_{\omega^2}$ là kỳ dị, có độ đồng cuối $\aleph_0$. Bản số $\aleph_{\omega_1}$ cũng kỳ dị, có độ đồng cuối $\aleph_1$. @fig:cof-regular-singular đánh dấu các bản số cho tới $\aleph_{\omega + 1}$.

::: figure fig:cof-regular-singular {fig=f3-cof-regular-singular width=0.85}
Các bản số $\aleph_0, \aleph_1, \aleph_2, \aleph_3, \dots, \aleph_\omega, \aleph_{\omega+1}$ cùng với độ đồng cuối của chúng. Bản số $\aleph_0$ và các bản số kế tiếp là chính quy. Điểm rỗng $\aleph_\omega$ là kỳ dị, có độ đồng cuối $\aleph_0$.
:::

::: remark rem:cof-weakly-inaccessible (Các bản số giới hạn chính quy)
Cho $\alpha$ là một số thứ tự giới hạn, và giả sử $\aleph_\alpha > \aleph_0$ là chính quy. Khi đó $\aleph_\alpha = \operatorname{cf} \alpha \le \alpha \le \aleph_\alpha$, nên $\alpha = \aleph_\alpha$. Một bản số như thế là không đạt tới được yếu. Nếu ZFC phi mâu thuẫn thì ZFC không chứng minh được rằng có một bản số như thế. Ta không chứng minh điều này ở đây.
:::

::: check chk:cof-regular
1. $\aleph_{17}$ có chính quy không? $\aleph_{\omega + 5}$ thì sao? $\aleph_{\omega^2}$ thì sao?
2. Hãy tìm $\operatorname{cf} \aleph_{\omega_1 + \omega}$.
3. Chứng minh của @thm:cof-successor-regular dùng tiên đề chọn ở đâu?
:::
