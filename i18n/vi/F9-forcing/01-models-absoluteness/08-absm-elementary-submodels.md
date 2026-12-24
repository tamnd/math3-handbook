---
title: "Các mô hình con sơ cấp đếm được"
source: content/F9-forcing/01-models-absoluteness/08-absm-elementary-submodels.md
source_hash: "209134a7"
translator: agent
reviewed_by: ""
---

Tự nó, một mô hình con đếm được cũng là một công cụ, cho các phát biểu về các tập có lực lượng $\aleph_1$.

Ta lấy $H(\theta)$ thay cho một tầng $V_\beta$, với $\theta$ chính quy không đếm được. Theo @thm:absm-h-kappa, nó là một mô hình của ZFC không có tiên đề tập lũy thừa, cho mọi tiên đề cùng một lúc.

Cho $X \preccurlyeq H(\theta)$, tức là $(X, \in)$ là một cấu trúc con sơ cấp của $(H(\theta), \in)$ (@def:lsk-elementary-substructure). Ta dùng tính chất này chủ yếu dưới một dạng. Cho $b \in H(\theta)$ là phần tử duy nhất với $H(\theta) \models \varphi[a_1, \dots, a_n, b]$, trong đó $a_1, \dots, a_n \in X$. Khi đó $b \in X$. Thật vậy, $H(\theta) \models \exists y\, \varphi[a_1, \dots, a_n]$, nên theo tiêu chuẩn Tarski-Vaught (@thm:lsk-tarski-vaught) có một $b' \in X$ thỏa $\varphi$, và $b' = b$. Nói bằng lời: *cái gì định nghĩa được trong $H(\theta)$ từ các phần tử của $X$ thì thuộc $X$*.

::: example ex:absm-submodel-elements (Những gì phải thuộc $X$)
Cho $X \preccurlyeq H(\theta)$. Tập rỗng định nghĩa được, nên $0 \in X$. Số kế tiếp của $n$ định nghĩa được từ $n$, nên $1, 2, 3, \dots \in X$ theo quy nạp. Tập $\omega$ là số thứ tự giới hạn nhỏ nhất, nên $\omega \in X$. Tập $X$ cũng chứa $\omega + \omega$ và hàm $n \mapsto n^2$. Nếu $\theta > \omega_1$ thì $\omega_1 \in X$: nó là số thứ tự $\alpha > 0$ nhỏ nhất mà không có hàm nào từ $\omega$ lên nó. Tập $H(\theta)$ đúng về điều này, vì nó chứa mọi hàm từ $\omega$ lên các số thứ tự đếm được.

Nhưng nếu $X$ đếm được thì hầu hết các phần tử của $\omega_1$ không thuộc $X$. Vậy $X$ không bắc cầu: ta có $\omega_1 \in X$ và $\omega_1 \not\subseteq X$.
:::

::: proposition prop:absm-submodels (Các mô hình con sơ cấp đếm được)
Cho $\theta$ là một bản số chính quy không đếm được, và cho $X \preccurlyeq H(\theta)$ đếm được.

1. Ta có $\omega \subseteq X$. Nếu $a \in X$ đếm được thì $a \subseteq X$.
2. Tập $X \cap \omega_1$ là một số thứ tự giới hạn đếm được. Ta viết $\delta_X$ cho nó.
3. Với mỗi $p \in H(\theta)$, tập
$$ \{X \cap \omega_1 : X \preccurlyeq H(\theta), \ X \text{ đếm được}, \ p \in X\} $$
chứa một tập club trong $\omega_1$.
4. Phép co $M$ của $X$ là một mô hình bắc cầu đếm được của ZFC không có tiên đề tập lũy thừa. Nếu $\theta > \omega_1$ và $\pi : X \to M$ là đẳng cấu này thì $\pi(\alpha) = \alpha$ với $\alpha < \delta_X$, và $\pi(\omega_1) = \delta_X = \omega_1^M$.
:::

::: proof
*Phần 1.* Ví dụ trên cho $\omega \subseteq X$. Cho $a \in X$ đếm được và khác rỗng. Có một hàm từ $\omega$ lên $a$. Hàm này là một tập con đếm được của $H(\theta)$, nên nó là một phần tử của $H(\theta)$, theo phần 3 của @lem:absm-h-kappa. Vậy $H(\theta)$ thỏa câu “có một hàm từ $\omega$ lên $a$”. Theo tiêu chuẩn Tarski-Vaught, có một $f \in X$ là một hàm như vậy. Với mỗi $n \in \omega$, giá trị $f(n)$ định nghĩa được từ $f$ và $n$, nên $f(n) \in X$. Vậy $a = \{f(n) : n \in \omega\} \subseteq X$.

*Phần 2.* Cho $\alpha \in X \cap \omega_1$. Khi đó $\alpha$ đếm được, nên $\alpha \subseteq X$ theo phần 1. Vậy $X \cap \omega_1$ là một tập bắc cầu các số thứ tự, và nó là một số thứ tự. Nó đếm được, vì $X$ đếm được. Nếu $\alpha \in X$ thì $\alpha + 1 \in X$, nên nó là một số thứ tự giới hạn.

*Phần 3.* Ta chọn các tập đếm được $X_\alpha \preccurlyeq H(\theta)$ với $\alpha < \omega_1$ bằng đệ quy. Tập $X_0$ là một mô hình con sơ cấp đếm được bất kỳ với $p \in X_0$ (@thm:lsk-downward). Lấy $X_{\alpha + 1}$ là một mô hình con sơ cấp đếm được chứa $X_\alpha \cup \{\delta_{X_\alpha}\}$ như một tập con. Điều này làm được, vì $\delta_{X_\alpha} < \omega_1 \le \theta$ thuộc $H(\theta)$. Với $\lambda$ giới hạn, đặt $X_\lambda = \bigcup_{\alpha < \lambda} X_\alpha$. Đây là một tập đếm được. Nó là một mô hình con sơ cấp theo tiêu chuẩn Tarski-Vaught. Thật vậy, các tham số $a_1, \dots, a_n \in X_\lambda$ đều thuộc cùng một $X_\alpha$. Nếu $H(\theta) \models \exists y\, \varphi[a_1, \dots, a_n]$ thì ngay trong $X_\alpha$ đã có một nhân chứng.

Đặt $\delta_\alpha = X_\alpha \cap \omega_1$. Khi đó $\delta_\alpha \in X_{\alpha + 1}$, nên $\delta_\alpha < \delta_{\alpha + 1}$. Với $\lambda$ giới hạn, ta có $\delta_\lambda = \bigcup_{\alpha < \lambda} \delta_\alpha$. Vậy $\alpha \mapsto \delta_\alpha$ là một hàm tăng ngặt và liên tục từ $\omega_1$ vào $\omega_1$. Tập giá trị $C$ của nó không bị chặn, vì $\delta_\alpha \ge \alpha$. Tập này đóng: nếu $\gamma < \omega_1$ là một giới hạn của các phần tử $\delta_\alpha$ của $C$, ta đặt $\lambda$ là cận trên nhỏ nhất của các $\alpha$ này. Đây là một số thứ tự giới hạn nhỏ hơn $\omega_1$, và $\gamma = \delta_\lambda \in C$. Vậy $C$ là một tập club, và nó là một tập con của tập đã cho.

*Phần 4.* Mọi tiên đề của ZFC trừ tiên đề tập lũy thừa đều đúng trong $H(\theta)$, nên chúng đúng trong $X$ và trong $M$. Nếu $\alpha < \delta_X$ thì $\alpha \in X$, và $\delta_X \subseteq X$ là bắc cầu. Vậy $\pi(\alpha) = \alpha$ theo @lem:absm-collapse. Theo phần 1 của bổ đề đó, $\pi(\omega_1) = \{\pi(\alpha) : \alpha \in X \cap \omega_1\} = \delta_X$. Tập $H(\theta)$ thỏa câu “$\omega_1$ là số thứ tự không đếm được đầu tiên”, nên $M$ thỏa câu đó về $\pi(\omega_1)$.
:::

Chứng minh của phần 3 dùng tiên đề chọn, cho $\omega_1$ lần chọn một mô hình con. Trường hợp $\theta = \omega_1$ được phép. Trong trường hợp này mọi phần tử của $H(\theta)$ đều đếm được, nên theo phần 1, mỗi $X \preccurlyeq H(\omega_1)$ đếm được là bắc cầu.

@fig:absm-collapse cho thấy trường hợp $\theta = \omega_3$.

::: figure fig:absm-collapse {fig=f9-absm-collapse width=0.95}
Một tập $X \preccurlyeq H(\omega_3)$ đếm được và phép co $M$ của nó. Đường trên: các số thứ tự của $H(\omega_3)$, với các số thứ tự của $X$ là các đoạn đậm và các chấm. Tập $X$ chứa mọi số thứ tự nhỏ hơn $\delta_X$, và không chứa số thứ tự nào từ $\delta_X$ đến trước $\omega_1$. Đường dưới: các số thứ tự của $M$. Các chỗ hổng được lấp, $\omega_1$ đi đến $\delta_X$, và $\omega_2$ đi đến kiểu thứ tự của $X \cap \omega_2$.
:::

Trong hình, số thứ tự $\omega_1 + \beta$ với $\beta < \delta_X$ đi đến $\delta_X + \beta$. Tất cả những gì $H(\omega_3)$ nói về $\omega_1$ và $\omega_2$, $M$ nói về hai số thứ tự đếm được.

## Dùng các mô hình con như thế nào

::: example ex:absm-submodel-club (Một tập club chứa $\delta_X$)
Cho $C$ là một tập club trong $\omega_1$, và cho $X \preccurlyeq H(\omega_2)$ đếm được với $C \in X$. Ta chỉ ra rằng $\delta_X \in C$. Với mỗi $\beta < \delta_X$, ta có $\beta \in X$, và $H(\omega_2)$ thỏa câu “có $\gamma \in C$ với $\gamma \ge \beta$”. Vậy có một $\gamma$ như vậy trong $X$, và $\beta \le \gamma < \delta_X$. Vậy $C$ không bị chặn trong $\delta_X$. Vì $C$ đóng, $\delta_X \in C$.

Nếu $X$ chứa đếm được tập club thì $\delta_X$ thuộc tất cả chúng, nên giao của chúng khác rỗng.
:::

Các văn bản toán thường nói “cho $\theta$ đủ lớn”. Câu này có nghĩa là mọi tập của chứng minh, và các tập lũy thừa của chúng trong chừng mực chứng minh dùng đến, đều thuộc $H(\theta)$.

::: check chk:absm-elementary-submodels
1. Cho $X \preccurlyeq H(\omega_2)$ đếm được. Có phải $\delta_X \in X$ không? Có phải $\mathcal{P}(\omega) \in X$ không?
2. Cho $X \preccurlyeq H(\omega_2)$ đếm được, và cho $f \in X$ là một hàm từ $\omega_1$ vào $\omega_1$. Chỉ ra rằng $f(\alpha) < \delta_X$ với mỗi $\alpha < \delta_X$.
3. Phép co của một tập $X \preccurlyeq H(\omega_1)$ đếm được là gì?
:::
