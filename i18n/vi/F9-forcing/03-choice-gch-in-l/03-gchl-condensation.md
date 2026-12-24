---
title: "Sự cô đặc"
source: content/F9-forcing/03-choice-gch-in-l/03-gchl-condensation.md
source_hash: "dfbdb095"
translator: agent
reviewed_by: ""
---

Lấy một tầng lớn $L_\delta$ và chọn đếm được phần tử của tầng này, sao cho phần được chọn $X$ thỏa cùng các câu. Tập $X$ có đầy chỗ hổng. Tập này chứa $\omega_1$, nhưng nó thiếu hầu hết các số thứ tự đếm được. Bây giờ ta khép các chỗ hổng lại. Ta được gì?

Với một mô hình con của $V_\delta$ hay của $H(\theta)$, câu trả lời là “một tập bắc cầu đếm được nào đó” (@prop:absm-submodels). Ta biết những câu nào đúng trong tập này, nhưng không biết đó là tập nào. Với $\mathbf{L}$, câu trả lời tốt hơn nhiều. Kết quả là $L_\beta$ với một số thứ tự $\beta$ nào đó. Với mỗi chiều cao chỉ có một thế giới xây dựng được.

## Bổ đề

Ta nhắc lại phép co của một tập $X$ mà trên đó tiên đề ngoại diên đúng (@lem:absm-collapse). Phép co là đẳng cấu $\pi$ từ $(X, \in)$ lên một tập bắc cầu, cho bởi
$$ \pi(x) = \{\pi(y) : y \in x \cap X\} . $$ {#eq:gchl-collapse}

::: theorem thm:gchl-condensation (Bổ đề cô đặc)
Lý thuyết ZF chứng minh điều sau đây. Cho $\delta$ là một số thứ tự sao cho $\sigma$ đúng trong $L_\delta$, và cho $(X, \in) \preccurlyeq (L_\delta, \in)$. Cho $\pi : X \to M$ là phép co của $X$. Khi đó:

1. ta có $M = L_\beta$ với một số thứ tự giới hạn $\beta \le \delta$, và $\beta$ là kiểu thứ tự của $X \cap \delta$;
2. nếu $T \subseteq X$ là một tập bắc cầu thì $\pi(x) = x$ với mỗi $x \in T$;
3. với $x, y \in X$, ta có $x <_{\mathbf{L}} y$ khi và chỉ khi $\pi(x) <_{\mathbf{L}} \pi(y)$.
:::

Ta gọi định lý này là **bổ đề cô đặc**. @fig:gchl-condensation minh họa bổ đề.

::: figure fig:gchl-condensation {fig=f9-gchl-condensation width=0.95}
Bổ đề cô đặc. Bên trái là một mô hình con $X$ của $L_\delta$, với các chỗ hổng. Phần thấp $T$ bắc cầu và không có chỗ hổng nào. Phép co $\pi$ khép các chỗ hổng lại. Kết quả là một tầng $L_\beta$ với $\beta \le \delta$, và $T$ ở nguyên chỗ cũ.
:::

::: proof
Tầng $L_\delta$ bắc cầu, nên tiên đề ngoại diên đúng trong $L_\delta$, và do đó đúng trong $X$. Vậy phép co tồn tại. Ảnh $M$ của phép co là một tập bắc cầu, và $\pi$ là một đẳng cấu từ $(X, \in)$ lên $(M, \in)$.

*Phần 1.* Câu $\sigma$ đúng trong $L_\delta$. Vì $X$ là một mô hình con sơ cấp, câu này đúng trong $X$. Các cấu trúc đẳng cấu thỏa cùng các câu (@thm:fol-isomorphism-invariance), nên $\sigma$ đúng trong $M$. Theo @thm:cstr-recognition, $M = L_\beta$ với số thứ tự giới hạn $\beta = M \cap \mathbf{Ord}$.

Công thức “$x$ là một số thứ tự” là $\Delta_0$. Cho $x \in X$. Khi đó $x$ là một số thứ tự khi và chỉ khi công thức này đúng với $x$ trong $L_\delta$, tức là khi và chỉ khi công thức đúng với $x$ trong $X$. Điều kiện cuối tương đương với việc công thức đúng với $\pi(x)$ trong $M$, tức là với việc $\pi(x)$ là một số thứ tự. Vậy $\pi$ ánh xạ $X \cap \delta$ lên $\beta$, và nó giữ thứ tự. Nói cách khác, $\beta$ là kiểu thứ tự của $X \cap \delta$. Ánh xạ ngược $j : \beta \to \delta$ là hàm tăng. Giả sử $\delta < \beta$. Khi đó $j$ ánh xạ $\beta$ vào $\delta \subseteq \beta$, nên $j(\delta) \ge \delta$ theo @lem:wo-increasing. Nhưng mọi giá trị của $j$ đều nhỏ hơn $\delta$. Vậy $\beta \le \delta$.

*Phần 2.* Đây là phần 2 của @lem:absm-collapse.

*Phần 3.* Câu $\sigma$ đúng trong $L_\delta$ và trong $L_\beta$. Vậy công thức $\vartheta$ của @prop:gchl-order-absolute định nghĩa thứ tự $<_{\mathbf{L}}$ trong cả hai tầng. Nếu $x, y \in X$ thì $\vartheta(x, y)$ đúng trong $L_\delta$ khi và chỉ khi nó đúng trong $X$, tức là khi và chỉ khi $\vartheta(\pi(x), \pi(y))$ đúng trong $L_\beta$.
:::

Ta xem chứng minh dùng gì của $X \preccurlyeq L_\delta$. Nó cần $X$ và $L_\delta$ cho cùng kết quả với bốn công thức: tiên đề ngoại diên, $\sigma$, “$x$ là một số thứ tự”, và $\vartheta$. Ta dùng các mô hình con sơ cấp theo nghĩa đầy đủ, vì định lý Löwenheim-Skolem cho ta các mô hình con ấy mà không tốn thêm gì.

Nói chung, chính tập $X$ không bắc cầu, và nó không phải là một tầng. Chỉ có ảnh của nó qua phép co mới là một tầng. Hơn nữa, $\pi$ dời nhiều phần tử của $X$. Ánh xạ này không dời một phần tử $x$ nếu $x$ thuộc một tập bắc cầu là tập con của $X$. Chỉ riêng việc $x$ thuộc $X$ thì chưa đủ.

::: remark rem:gchl-condensation-all
Kết luận $M = L_\beta$ đúng với mỗi số thứ tự giới hạn $\delta$, dù có $\sigma$ hay không [@devlin1984]. Để chứng minh, người ta viết một câu đúng trong mọi tầng giới hạn, với các tiên đề yếu hơn nhiều so với các tiên đề của $\sigma$. Ta không cần điều này. Phía trên mỗi số thứ tự có một $\delta$ sao cho $\sigma$ đúng trong $L_\delta$, và ta luôn có thể chọn một $\delta$ như vậy.
:::

## Điều gì xảy ra với ω₁

::: example ex:gchl-collapse-omega-two (Một mô hình con đếm được của $L_{\omega_2}$)
Giả sử $\mathbf{V} = \mathbf{L}$. Bản số $\omega_2$ chính quy, nên $\sigma$ đúng trong $L_{\omega_2}$ (@prop:cstr-l-kappa). Cho $X \preccurlyeq L_{\omega_2}$ đếm được.

*Các số tự nhiên.* Theo tiêu chuẩn Tarski-Vaught (@thm:lsk-tarski-vaught), mỗi phần tử của $L_{\omega_2}$ định nghĩa được trong $L_{\omega_2}$ từ các phần tử của $X$ đều thuộc $X$. Vậy $\omega \subseteq X$ và $\omega \in X$.

*Các số thứ tự đếm được.* Cho $\gamma \in X$ là một số thứ tự đếm được, $\gamma > 0$. Có một hàm $f$ từ $\omega$ lên $\gamma$. Hàm này thuộc $H(\omega_1)$, và $H(\omega_1) = L_{\omega_1}$ theo @exr:cstr-h-omega-one. Vậy $L_{\omega_2}$ thỏa câu “có một hàm từ $\omega$ lên $\gamma$”. Khi đó có một hàm $f$ như vậy thuộc $X$, và mọi giá trị $f(n)$ đều thuộc $X$. Vậy $\gamma \subseteq X$.

Điều này chỉ ra rằng $X \cap \omega_1$ bắc cầu. Vậy tập này là một số thứ tự $\alpha$. Số thứ tự $\alpha$ đếm được vì $X$ đếm được, và $\alpha$ là một số thứ tự giới hạn, vì $\gamma \in X$ cho $\gamma + 1 \in X$.

*Số thứ tự $\omega_1$.* Không có hàm nào từ $\omega$ lên $\omega_1$, còn với mỗi số thứ tự $\gamma > 0$ nhỏ hơn $\omega_1$ thì có một hàm như vậy trong $L_{\omega_2}$. Vậy $\omega_1$ định nghĩa được trong $L_{\omega_2}$, và $\omega_1 \in X$.

*Phép co.* Theo @thm:gchl-condensation, phép co là $\pi : X \to L_\beta$, và $\beta$ là một số thứ tự giới hạn đếm được. Số thứ tự $\alpha$ là một tập con bắc cầu của $X$, nên $\pi(\gamma) = \gamma$ với $\gamma < \alpha$. Bây giờ @eq:gchl-collapse cho
$$ \pi(\omega_1) = \{\pi(\gamma) : \gamma \in X \cap \omega_1\} = \{\gamma : \gamma < \alpha\} = \alpha . $$
Trong $L_\beta$, số thứ tự $\alpha$ là số thứ tự không đếm được đầu tiên. Nhìn từ bên ngoài, ta thấy nó đếm được.

*Các tập con của $\omega_1$.* Cho $A \in X$ và $A \subseteq \omega_1$. Theo cùng cách đó
$$ \pi(A) = \{\pi(\gamma) : \gamma \in A \cap X\} = A \cap \alpha . $$ {#eq:gchl-restrict}
Phép co cắt $A$ tại $\alpha$. Với một số thực $x \in X$, không có gì bị cắt đi: ta có $\pi(x) = x$, vì $x \subseteq \omega \subseteq X$.
:::

Hai kết quả cuối của ví dụ được dùng nhiều lần. *Một tập bị chặn ở nguyên chỗ cũ, còn một tập con của $\omega_1$ bị cắt tại $\alpha$.* Khẳng định thứ nhất cho GCH trong mục sau. Khẳng định thứ hai cho nguyên lý của Jensen trong @sec:gchl-diamond.

::: pitfall
Số thứ tự $\beta$ có thể lớn hơn $\alpha$ rất nhiều. Trong ví dụ, $\alpha$ là $\omega_1$ của $L_\beta$, và nhiều số thứ tự của $L_\beta$ nằm phía trên nó, chẳng hạn $\alpha + \alpha$. Hai chữ cái này có hai vai trò khác nhau: $\alpha$ là chỗ mà $X$ bắt đầu có chỗ hổng, còn $\beta$ là chiều cao của thế giới nhỏ.
:::

::: check chk:gchl-condensation
1. Cho $X \preccurlyeq L_{\omega_2}$ đếm được, với giả thiết $\mathbf{V} = \mathbf{L}$. Tìm $\pi(\omega_1 + 5)$. Tìm $\pi(\omega_1 \cdot 2)$.
2. Tập $\{\omega_1\} \subseteq X$ có phải là một tập con bắc cầu của $X$ không? Phần 2 của @thm:gchl-condensation nói gì về $\omega_1$?
3. Ảnh qua phép co của một tập $X \preccurlyeq L_{\omega_1}$ đếm được là tập nào, nếu $\mathbf{V} = \mathbf{L}$?
4. Cho $X \preccurlyeq V_{\omega + \omega}$ đếm được. Có thể nói rằng ảnh của nó qua phép co là một $V_\beta$ nào đó không?
:::
