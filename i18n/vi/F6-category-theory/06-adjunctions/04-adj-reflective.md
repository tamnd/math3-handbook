---
title: Phạm trù con phản xạ
source: content/F6-category-theory/06-adjunctions/04-adj-reflective.md
source_hash: "77f9ae84"
translator: agent
reviewed_by: ""
---

Trong @prop:adj-abelianization, liên hợp phải là phép bao hàm của các nhóm abel vào các nhóm. Các nhóm abel tạo thành một [[full-subcategory|phạm trù con đầy]] của $\mathsf{Grp}$, và liên hợp trái biến mỗi nhóm thành nhóm abel theo cách tốt nhất. Mục này nghiên cứu các phép liên hợp loại này.

::: definition def:adj-reflective (Phạm trù con phản xạ)
Cho $\mathcal{A}$ là một phạm trù con đầy của một phạm trù $\mathcal{C}$, với hàm tử bao hàm $I \colon \mathcal{A} \to \mathcal{C}$. Khi đó $\mathcal{A}$ là một **phạm trù con phản xạ** của $\mathcal{C}$ khi $I$ có một liên hợp trái $R \colon \mathcal{C} \to \mathcal{A}$. Ta gọi $R(X)$ là phản xạ của $X$ trong $\mathcal{A}$.
:::

::: lean def:adj-reflective
:::

Theo @thm:adj-universal-arrows, $\mathcal{A}$ là phản xạ khi và chỉ khi mỗi vật $X$ của $\mathcal{C}$ có một cấu xạ $\eta_X \colon X \to R(X)$ vào một vật của $\mathcal{A}$ với tính chất sau. Mỗi cấu xạ từ $X$ tới một vật của $\mathcal{A}$ phân tích qua $\eta_X$ theo đúng một cách. Định lý tiếp theo chỉ ra rằng phép phản xạ không thay đổi các vật của $\mathcal{A}$. Định lý đúng với mọi phép liên hợp có liên hợp phải đầy đủ và trung thành.

::: theorem thm:adj-reflective (Liên hợp đầy đủ và trung thành)
Cho $F \dashv G$ là một phép liên hợp, với $F \colon \mathcal{C} \to \mathcal{D}$, đơn vị $\eta$ và đối đơn vị $\varepsilon$.

1. $G$ đầy đủ và trung thành khi và chỉ khi mỗi $\varepsilon_Y$ là một đẳng cấu.
2. $F$ đầy đủ và trung thành khi và chỉ khi mỗi $\eta_X$ là một đẳng cấu.
:::

::: proof
1. Cho $Y$ và $Y'$ là các vật của $\mathcal{D}$, và cho $b \colon Y \to Y'$. Đối đơn vị là $\varepsilon_Y = \varphi^{-1}(1_{G(Y)})$. Đặt $u = 1$, $h = \varepsilon_Y$ và $k = b$ trong @eq:adj-natural:
$$ \varphi(b \circ \varepsilon_Y) = G(b) \circ \varphi(\varepsilon_Y) = G(b) . $$
Vậy ánh xạ $b \mapsto G(b)$ từ $\mathcal{D}(Y, Y')$ tới $\mathcal{C}(G(Y), G(Y'))$ là ánh xạ $\varepsilon_Y^\ast \colon b \mapsto b \circ \varepsilon_Y$, theo sau bởi song ánh $\varphi$. Do đó $G$ đầy đủ và trung thành khi và chỉ khi $\varepsilon_Y^\ast \colon \mathcal{D}(Y, Y') \to \mathcal{D}(F(G(Y)), Y')$ là một song ánh với mọi $Y$ và $Y'$. Nếu $\varepsilon_Y$ là một đẳng cấu, thì phép hợp thành với $\varepsilon_Y^{-1}$ là nghịch đảo của $\varepsilon_Y^\ast$. Ngược lại, giả sử mỗi $\varepsilon_Y^\ast$ là một song ánh. Với $Y' = F(G(Y))$, có một $s \colon Y \to F(G(Y))$ với $s \circ \varepsilon_Y = 1_{F(G(Y))}$. Khi đó $(\varepsilon_Y \circ s) \circ \varepsilon_Y = \varepsilon_Y = 1_Y \circ \varepsilon_Y$, và vì $\varepsilon_Y^\ast$ là đơn ánh với $Y' = Y$, nên $\varepsilon_Y \circ s = 1_Y$. Vậy $\varepsilon_Y$ là một đẳng cấu với nghịch đảo $s$.
2. Cho $a \colon X \to X'$ trong $\mathcal{C}$. Đơn vị là $\eta_{X'} = \varphi(1_{F(X')})$. Đặt $k = 1$, $f = \eta_{X'}$ và $u = a$ trong @eq:adj-natural-inverse: $\varphi^{-1}(\eta_{X'} \circ a) = F(a)$. Vậy $a \mapsto F(a)$ là ánh xạ $a \mapsto \eta_{X'} \circ a$, theo sau bởi song ánh $\varphi^{-1}$. Như ở phần 1, các ánh xạ này là song ánh với mọi $X$ và $X'$ khi và chỉ khi mỗi $\eta_{X'}$ là một đẳng cấu.
:::

::: lean thm:adj-reflective
:::

Với một phạm trù con phản xạ, @thm:adj-reflective nói rằng đối đơn vị $\varepsilon_A \colon R(I(A)) \to A$ là một đẳng cấu với mỗi vật $A$ của $\mathcal{A}$. Theo đẳng thức tam giác thứ hai, $I(\varepsilon_A) \circ \eta_{A} = 1_A$, nên $\eta_A$ cũng là một đẳng cấu. Một vật đã nằm trong $\mathcal{A}$ là phản xạ của chính nó.

## Bốn phản xạ trong đại số và tôpô

Các nhóm abel tạo thành một phạm trù con phản xạ của $\mathsf{Grp}$, với phản xạ $G \mapsto G^{\mathrm{ab}}$ và đơn vị $\pi_G$. Trong @prop:adj-abelianization, đối đơn vị là một đẳng cấu, đúng như @thm:adj-reflective dự đoán.

Các nhóm abel không xoắn tạo thành một phạm trù con phản xạ của $\mathsf{Ab}$. Cho $T(A)$ là [[torsion-subgroup|nhóm con xoắn]] của một nhóm abel $A$, tức là tập các phần tử có cấp hữu hạn. Thương $A/T(A)$ không xoắn: nếu $n(a + T(A)) = 0$ với $n \ge 1$, thì $na$ có cấp hữu hạn $m$, nên $mn a = 0$ và $a \in T(A)$. Một đồng cấu $f \colon A \to B$ vào một nhóm không xoắn gửi một phần tử có cấp hữu hạn tới một phần tử có cấp hữu hạn, tức là tới $0$. Vậy $f$ bằng không trên $T(A)$, và nó phân tích qua ánh xạ thương $A \to A/T(A)$ theo đúng một cách. Chẳng hạn, phản xạ của $\mathbb{Z} \oplus \mathbb{Z}/6$ là $\mathbb{Z}$.

Các không gian Hausdorff tạo thành một phạm trù con phản xạ $\mathsf{Haus}$ của $\mathsf{Top}$. Phép phản xạ đồng nhất các điểm mà không ánh xạ liên tục nào vào một [[hausdorff-space|không gian Hausdorff]] tách được.

::: proposition prop:adj-hausdorff (Phản xạ Hausdorff)
Cho $X$ là một không gian tôpô, và cho $E$ là tập các quan hệ tương đương ${\sim}$ trên $X$ sao cho không gian thương $X/{\sim}$ là một không gian Hausdorff. Cho $R$ là giao của mọi quan hệ trong $E$, và cho $q \colon X \to X/R$ là ánh xạ thương. Khi đó $X/R$ là một không gian Hausdorff, và mỗi ánh xạ liên tục $f \colon X \to H$ vào một không gian Hausdorff $H$ bằng $\bar f \circ q$ với đúng một ánh xạ liên tục $\bar f \colon X/R \to H$.
:::

::: proof
Với ${\sim}$ thuộc $E$, ánh xạ thương $X \to X/{\sim}$ là hằng trên mỗi lớp của $R$, nên nó phân tích qua $q$ bởi một ánh xạ liên tục $X/R \to X/{\sim}$ (G1, @thm:spq-quotient-universal). Gộp các ánh xạ này lại, ta được một ánh xạ liên tục $j \colon X/R \to \prod_{\sim \in E} X/{\sim}$ (@thm:spq-product-universal). Ánh xạ $j$ là đơn ánh: nếu hai lớp của $R$ có cùng ảnh, thì các điểm của chúng có quan hệ với nhau theo mọi ${\sim}$ trong $E$, nên chúng có quan hệ với nhau theo $R$. Một tích các không gian Hausdorff là một không gian Hausdorff, và một không gian có một đơn ánh liên tục vào một không gian Hausdorff là một không gian Hausdorff, vì các tập mở rời nhau kéo lùi thành các tập mở rời nhau. Vậy $X/R$ là một không gian Hausdorff.

Cho $f \colon X \to H$ liên tục, và đặt $x \sim_f x'$ khi $f(x) = f(x')$. Theo @thm:spq-quotient-universal, $f$ cảm sinh một đơn ánh liên tục $X/{\sim_f} \to H$, nên $X/{\sim_f}$ là một không gian Hausdorff, và ${\sim_f}$ thuộc $E$. Vậy $R \subseteq {\sim_f}$, và $f$ là hằng trên mỗi lớp của $R$. Lại theo @thm:spq-quotient-universal, $f = \bar f \circ q$ với đúng một ánh xạ liên tục $\bar f$.
:::

::: lean prop:adj-hausdorff
:::

Phản xạ thứ tư là compact hóa Stone-Čech của G1. Cho $\mathsf{CHaus}$ là phạm trù con đầy của $\mathsf{Top}$ gồm các không gian Hausdorff compact. G1 dựng $\beta X$ cho một không gian chính quy hoàn toàn $X$, nhưng cách dựng này dùng được cho mọi không gian.

::: proposition prop:adj-stone-cech (Các không gian Hausdorff compact là phản xạ)
Cho $X$ là một không gian tôpô, cho $J$ là tập các ánh xạ liên tục $X \to [0, 1]$, và cho $e \colon X \to [0, 1]^J$ là ánh xạ $e(x) = (u(x))_{u \in J}$. Cho $\beta X$ là bao đóng của $e(X)$. Khi đó $\beta X$ là một không gian Hausdorff compact, và mỗi ánh xạ liên tục $f \colon X \to K$ vào một không gian Hausdorff compact $K$ bằng $\bar f \circ e$ với đúng một ánh xạ liên tục $\bar f \colon \beta X \to K$. Vậy $\mathsf{CHaus}$ là một phạm trù con phản xạ của $\mathsf{Top}$.
:::

::: proof
Hãy đọc phần tồn tại trong chứng minh của @thm:tych-stone-cech cho $X$ này. Chứng minh đó chỉ dùng tính chính quy hoàn toàn của $X$ để chỉ ra rằng $e$ là một phép nhúng. Phần còn lại, gồm tính compact của $\beta X$, cách dựng $\bar f = e_K^{-1} \circ \varphi$ và tính duy nhất của nó suy từ tính trù mật của $e(X)$, đúng với mọi không gian $X$. Vậy $(\beta X, e)$ là một mũi tên phổ dụng từ $X$ tới phép bao hàm $\mathsf{CHaus} \to \mathsf{Top}$, và @thm:adj-universal-arrows cho liên hợp trái $\beta$.
:::

::: lean prop:adj-stone-cech
:::

Khi $X$ chính quy hoàn toàn, $e$ là một phép nhúng và $\beta X$ là [[stone-cech-compactification|compact hóa Stone-Čech]] của G1. Khi $X$ không chính quy hoàn toàn, đơn vị $e$ có thể đồng nhất các điểm. @fig:adj-stone-cech cho thấy trường hợp cực đoan của một không gian hữu hạn. Một không gian Hausdorff hữu hạn là rời rạc, và một ánh xạ liên tục vào một không gian rời rạc là hằng trên mỗi [[top-component|thành phần liên thông]] (G1, @thm:tcon-image). Một không gian hữu hạn có hữu hạn thành phần liên thông, mỗi thành phần đều đóng, nên mỗi thành phần cũng mở. Vậy một ánh xạ từ $X$ tới một không gian Hausdorff compact là liên tục khi và chỉ khi nó hằng trên các thành phần liên thông, và phản xạ của một không gian hữu hạn là tập rời rạc các thành phần liên thông của nó.

::: figure fig:adj-stone-cech {fig=f6-adj-stone-cech width=0.85}
Ánh xạ phổ dụng $X \to \beta X$ và sự mở rộng của một ánh xạ vào một không gian Hausdorff compact. Bên trái: đơn vị $\eta \colon X \to \beta X$, một ánh xạ liên tục $f$ từ $X$ tới một không gian Hausdorff compact $K$, và ánh xạ liên tục duy nhất $\bar f \colon \beta X \to K$, vẽ nét đứt, với $\bar f \circ \eta = f$. Bên phải: phản xạ của một không gian hữu hạn. Một không gian Hausdorff hữu hạn là rời rạc, nên $\beta X$ là tập các thành phần liên thông của $X$, và $\eta$ gửi mỗi điểm tới thành phần liên thông chứa nó. Ở đây $X$ có các điểm $1$, $2$, $3$, $4$ và các tập mở sinh bởi $\{1\}$, $\{1, 2\}$, $\{3\}$ và $\{3, 4\}$. Chương trình liệt kê các tôpô trên nhiều nhất $3$ điểm và kiểm tra rằng các tôpô Hausdorff là rời rạc. Sau đó nó lấy từng tôpô trong $29$ tôpô trên $3$ điểm và không gian $X$ của hình. Với mỗi không gian, nó kiểm tra rằng các ánh xạ liên tục tới một không gian rời rạc $K$ có nhiều nhất $3$ điểm là các ánh xạ $k \circ \eta$, mỗi ánh xạ ứng với đúng một ánh xạ $k$ từ tập các thành phần liên thông tới $K$.
:::

Trong các trường hợp này, phản xạ là một thương của $X$, hoặc bao đóng của một ảnh của $X$. Đây là điều thường gặp: đơn vị của một phép phản xạ áp đặt một tính chất bằng cách đồng nhất các phần tử hoặc bằng cách thêm vào các giới hạn.

## Một phạm trù con không phản xạ

Các trường tạo thành một phạm trù con đầy $\mathsf{Field}$ của $\mathsf{CRing}$, vì một đồng cấu vành giữa các trường là một đồng cấu trường. Phạm trù con này không phản xạ. Một phản xạ của $\mathbb{Z}$ sẽ là một trường $K$ cùng một đồng cấu $\mathbb{Z} \to K$ sao cho mỗi đồng cấu $\mathbb{Z} \to L$ vào một trường đều phân tích qua nó. Vì $\mathbb{Z}$ là vật đầu trong $\mathsf{CRing}$, một $K$ như vậy sẽ có đúng một đồng cấu tới mỗi trường. Như trong @sec:adj-free, khi đó $K$ sẽ ánh xạ tới cả $\mathbb{F}_2$ lẫn $\mathbb{Q}$, điều này không thể xảy ra. Với một miền nguyên $D$, trường các thương là một phản xạ thuộc loại khác, với các đồng cấu đơn ánh làm cấu xạ (@exr:adj-fractions).

::: check chk:adj-reflective
1. Tính phản xạ của $\mathbb{Z}/4 \oplus \mathbb{Z}^2 \oplus \mathbb{Q}/\mathbb{Z}$ trong các nhóm abel không xoắn.
2. Cho $X = \{1, 2\}$ với các tập mở $\varnothing$, $\{1\}$ và $X$. Tính phản xạ Hausdorff của $X$, và số ánh xạ liên tục từ $X$ tới một không gian rời rạc có $3$ điểm.
3. Trong phép liên hợp $D \dashv U$ của @prop:adj-discrete-indiscrete, $D$ có đầy đủ và trung thành không? $U$ thì sao? Hãy dùng @thm:adj-reflective.
:::
