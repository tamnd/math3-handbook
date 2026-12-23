---
title: Vật vị nhóm
source: content/F6-category-theory/10-monoidal-closed/05-mcc-monoid-objects.md
source_hash: "400bea91"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa một vị nhóm trong một phạm trù monoidal. Các vị nhóm, các vành, các đại số, các vị nhóm tôpô và các đơn tử của Chương 8 là những trường hợp riêng.

## Định nghĩa

Các tiên đề của một [[monoid]] $M$ (@def:cat-monoid) là các đẳng thức giữa các ánh xạ: phép nhân là một ánh xạ $\mu \colon M \times M \to M$, đơn vị là một ánh xạ $\eta \colon 1 \to M$, và luật kết hợp nói rằng hai ánh xạ $(M \times M) \times M \to M$ trùng nhau. Các đẳng thức này có nghĩa trong mọi phạm trù monoidal.

::: definition def:mcc-monoid-object (Vật vị nhóm)
Cho $\mathcal{C}$ là một phạm trù monoidal. Một **vật vị nhóm** $(M, \mu, \eta)$ của $\mathcal{C}$ là một vật $M$ cùng các cấu xạ $\mu \colon M \otimes M \to M$ và $\eta \colon I \to M$ sao cho
$$ \mu \circ (\mu \otimes 1_M) = \mu \circ (1_M \otimes \mu) \circ \alpha_{M, M, M} , \qquad \mu \circ (\eta \otimes 1_M) = \lambda_M , \qquad \mu \circ (1_M \otimes \eta) = \rho_M . $$
Một cấu xạ giữa các vật vị nhóm $f \colon (M, \mu, \eta) \to (N, \mu', \eta')$ là một cấu xạ $f \colon M \to N$ với $f \circ \mu = \mu' \circ (f \otimes f)$ và $f \circ \eta = \eta'$.
:::

::: lean def:mcc-monoid-object
:::

Đẳng thức đầu tiên là luật kết hợp, như @fig:mcc-monoid-object cho thấy, và hai đẳng thức còn lại là các luật đơn vị. Trong một phạm trù monoidal đối xứng, một vật vị nhóm là giao hoán khi $\mu \circ \sigma_{M, M} = \mu$.

::: figure fig:mcc-monoid-object {fig=f6-mcc-monoid-object width=0.95}
Biểu đồ kết hợp của một vật vị nhóm, và vành $\mathbb{Z}/6$ xem như một vật vị nhóm trong $(\mathsf{Ab}, \otimes, \mathbb{Z})$. Bên trái: với một vật vị nhóm $M$ có phép nhân $\mu \colon M \otimes M \to M$, viết $M M$ thay cho $M \otimes M$, hai đường đi từ $(M M) M$ đến $M$ bằng nhau. Đơn vị $\eta \colon I \to M$ thỏa mãn thêm hai đẳng thức, với các phép đơn vị trái và phải. Bên phải: bảng nhân của $\mathbb{Z}/6$. Ánh xạ $(a, b) \mapsto a b$ là song tuyến tính, nên nó là một đồng cấu $\mu \colon \mathbb{Z}/6 \otimes \mathbb{Z}/6 \to \mathbb{Z}/6$, và đơn vị là $\eta(1) = 1$. Chương trình kiểm tra tính song tuyến tính, luật kết hợp và các luật đơn vị trên mọi phần tử. Nó cũng kiểm tra rằng $\mathbb{Z}/6 \otimes \mathbb{Z}/6$ có sáu phần tử, theo công thức $\mathbb{Z}/m \otimes \mathbb{Z}/n \cong \mathbb{Z}/\gcd(m, n)$, và rằng phần tử sinh $1 \otimes 1$ có cấp $6$.
:::

::: theorem thm:mcc-monoid-objects (Vật vị nhóm trong bốn phạm trù)
1. Các vật vị nhóm của $(\mathsf{Set}, \times, 1)$ là các vị nhóm.
2. Các vật vị nhóm của $(\mathsf{Ab}, \otimes, \mathbb{Z})$ là các vành.
3. Các vật vị nhóm của $(\mathsf{Vect}_K, \otimes, K)$ là các đại số trên $K$.
4. Các vật vị nhóm của $(\mathsf{Top}, \times, 1)$ là các vị nhóm tôpô, tức là các vị nhóm có phép nhân liên tục.

Trong mỗi trường hợp, các cấu xạ giữa các vật vị nhóm là các đồng cấu, và trong phần 4 là các đồng cấu liên tục.
:::

::: proof
1. Một ánh xạ $\mu \colon M \times M \to M$ là một phép toán hai ngôi, và một ánh xạ $\eta \colon 1 \to M$ là một phần tử $e = \eta(\ast)$. Trên phần tử $((a, b), c)$, luật kết hợp của @def:mcc-monoid-object trở thành $(a b) c = a (b c)$. Trên $(\ast, a)$, luật đơn vị thứ nhất trở thành $e a = a$, và luật thứ hai cho $a e = a$. Vậy một vật vị nhóm là một vị nhóm. Hai điều kiện trên $f$ nói rằng $f(a b) = f(a) f(b)$ và $f(e) = e'$.
2. Theo tính chất phổ dụng của tích tensor của các nhóm abel, một đồng cấu $\mu \colon M \otimes M \to M$ là một ánh xạ song cộng tính $M \times M \to M$, tức là một phép nhân phân phối đối với phép cộng ở cả hai phía. Một đồng cấu $\eta \colon \mathbb{Z} \to M$ được xác định bởi phần tử $1_M = \eta(1)$. Luật kết hợp đúng trên các phần tử sinh $(a \otimes b) \otimes c$ đúng khi phép nhân có tính kết hợp. Luật đơn vị thứ nhất trên $1 \otimes a$ trở thành $1_M a = a$, và nó đúng trên mọi $n \otimes a$ nhờ tính song cộng tính. Vậy các vật vị nhóm là các vành có đơn vị, và các cấu xạ là các đồng cấu vành.
3. Cùng lập luận đó với các ánh xạ song tuyến tính trên $K$ cho một phép nhân kết hợp trên $M$ có tính song tuyến tính, với đơn vị $1_M = \eta(1)$. Đó là một đại số trên $K$.
4. Lập luận của phần 1 vẫn áp dụng được. Một ánh xạ đi ra từ không gian một điểm luôn liên tục, nên điều kiện mới duy nhất là $\mu$ liên tục.
:::

::: lean thm:mcc-monoid-objects
:::

Các vật vị nhóm giao hoán là các vị nhóm giao hoán, các vành giao hoán và các đại số giao hoán. Vì $\mathbb{Z}/6 \otimes \mathbb{Z}/6$ là cyclic với phần tử sinh $1 \otimes 1$, một cấu trúc vành trên nhóm $\mathbb{Z}/6$ được xác định bởi $k = \mu(1 \otimes 1)$, và phần tử này phải khả nghịch. @fig:mcc-monoid-object cho thấy trường hợp $k = 1$.

Một hàm tử monoidal lỏng $(F, \varphi, \varphi_0)$ gửi một vật vị nhóm $(M, \mu, \eta)$ đến vật vị nhóm $(F(M), F(\mu) \circ \varphi_{M, M}, F(\eta) \circ \varphi_0)$, như một phép kiểm tra các tiên đề cho thấy. Sau đây là ba trường hợp.

1. Hàm tử không gian vectơ tự do của @prop:mcc-free-strong gửi một vị nhóm $M$ đến đại số $K^{(M)}$ với $e_m e_n = e_{m n}$. Với một nhóm $G$, đây là đại số nhóm của $G$.
2. Hàm tử quên $\mathsf{Vect}_K \to \mathsf{Set}$ gửi một đại số trên $K$ đến vị nhóm nhân của nó.
3. Hàm tử monoidal mạnh $M \mapsto M \times -$ của @sec:mcc-coherence gửi một vị nhóm $M$ đến một vật vị nhóm trong các tự hàm tử của $\mathsf{Set}$, tức là một đơn tử.

## Đơn tử là vật vị nhóm

Các tự hàm tử $[\mathcal{C}, \mathcal{C}]$ với $F \otimes G = F \circ G$ lập thành một phạm trù monoidal ngặt (@sec:mcc-monoidal). Một vật vị nhóm trong đó là một hàm tử $T \colon \mathcal{C} \to \mathcal{C}$ cùng các phép biến đổi tự nhiên $\mu \colon T \circ T \Rightarrow T$ và $\eta \colon 1_{\mathcal{C}} \Rightarrow T$.

::: theorem thm:mcc-endofunctor-monads (Đơn tử là vật vị nhóm)
Cho $\mathcal{C}$ là một phạm trù. Một bộ ba $(T, \eta, \mu)$ là một đơn tử trên $\mathcal{C}$ (@def:mnd-monad) đúng khi $(T, \mu, \eta)$ là một vật vị nhóm của $([\mathcal{C}, \mathcal{C}], \circ, 1_{\mathcal{C}})$.
:::

::: proof
Phạm trù monoidal này ngặt, nên $\alpha$, $\lambda$ và $\rho$ là các cấu xạ đồng nhất. Tích của các cấu xạ là hợp thành ngang, với $(\theta \ast \psi)_X = F'(\psi_X) \circ \theta_{G(X)}$ cho $\theta \colon F \Rightarrow F'$ và $\psi \colon G \Rightarrow G'$ (@def:fnt-horizontal). Vậy
$$ (\mu \otimes 1_T)_X = T(1_{T(X)}) \circ \mu_{T(X)} = \mu_{T(X)} , \qquad (1_T \otimes \mu)_X = T(\mu_X) . $$
Tương tự, $(\eta \otimes 1_T)_X = \eta_{T(X)}$ và $(1_T \otimes \eta)_X = T(\eta_X)$. Tại vật $X$, ba đẳng thức của @def:mcc-monoid-object trở thành
$$ \mu_X \circ \mu_{T(X)} = \mu_X \circ T(\mu_X) , \qquad \mu_X \circ \eta_{T(X)} = 1_{T(X)} , \qquad \mu_X \circ T(\eta_X) = 1_{T(X)} , $$
và đây là các luật của @def:mnd-monad. Hai phép biến đổi tự nhiên bằng nhau khi các thành phần của chúng bằng nhau, nên hai hệ điều kiện trùng nhau.
:::

::: lean thm:mcc-endofunctor-monads
:::

Đây là ý nghĩa của câu nói “một đơn tử là một vị nhóm trong phạm trù các tự hàm tử”. @fig:mcc-endofunctors lần theo luật kết hợp cho đơn tử $T = M \times -$ của một vị nhóm $M$, là đơn tử mà trường hợp thứ ba ở trên cho. Phép nhân của nó là $\mu_X(m, (n, x)) = (m n, x)$ và đơn vị của nó là $\eta_X(x) = (e, x)$.

::: figure fig:mcc-endofunctors {fig=f6-mcc-endofunctors width=0.95}
Một đơn tử là một vật vị nhóm trong các tự hàm tử với phép hợp thành, minh họa cho đơn tử $T = M \times -$ của một vị nhóm $M$. Bên trái: luật kết hợp của $\mu \colon T T \to T$ như một vật vị nhóm, trong đó $T T$ là hợp thành $T \circ T$. Cấu xạ $\mu \otimes 1_T$ là hợp thành ngang $\mu T$, và $1_T \otimes \mu$ là $T \mu$. Bên phải: đơn tử $T = M \times -$ trên $\mathsf{Set}$ với $M = \mathbb{Z}/3$ theo phép cộng, trên tập $X = \{a, b\}$. Phần tử $(1, (2, (0, a)))$ của $T T T(X)$ đi đến $(0, a)$ theo cả hai đường. Chương trình kiểm tra cả hai đường trên mọi $54$ phần tử của $T T T(X)$, và các luật đơn vị với $\eta(x) = (0, x)$. Nó cũng duyệt qua mọi $3^9$ phép toán hai ngôi trên $\{0, 1, 2\}$. Các luật đơn tử đúng cho đúng $11$ phép toán trong số đó, là các phép toán kết hợp nhận $0$ làm đơn vị.
:::

Phép kiểm tra cuối của hình cho thấy chiều ngược lại trong một trường hợp nhỏ. Đơn tử danh sách của Chương 8 cũng là một vật vị nhóm, với phép nhân làm phẳng một danh sách các danh sách.

::: check chk:mcc-monoid-objects
1. Tìm mọi vật vị nhóm của $(\mathsf{Set}, \times, 1)$ có vật là một tập hai phần tử, sai khác một đẳng cấu.
2. Viết đại số $K^{(M)}$ cho vị nhóm $M = \{1, x\}$ với $x^2 = 1$, và tìm phép nhân của nó trên cơ sở.
3. Với đơn tử $T = M \times -$ với $M = \mathbb{Z}/3$, tính $\mu_X \circ T(\mu_X)$ trên phần tử $(2, (2, (1, b)))$.
:::
