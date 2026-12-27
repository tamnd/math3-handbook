---
title: Tính nhất quán với phép bện
source: content/F14-monoidal-categories/05-braided-categories/05-brcr-coherence.md
source_hash: "7481ba0e"
translator: agent
reviewed_by: ""
---

Một công thức với các phép kết hợp, phép đơn vị và phép bện có một hình, và hình đó là một bện. Giả sử hai công thức có cùng một bện. Chúng có bằng nhau trong mọi phạm trù monoidal bện không? Ta chứng minh rằng có.

Như trong Chương 2, trước hết ta tìm phạm trù ngặt tự do, ở đây được làm từ các bện, rồi đưa trường hợp tổng quát về trường hợp ngặt.

## Phạm trù các bện

Trong công thức $A \otimes B \otimes A$, ta được đổi chỗ sợi thứ nhất và sợi thứ ba, nhưng không được đổi chỗ sợi thứ nhất và sợi thứ hai. Vậy mỗi sợi có một màu, và một sợi chỉ được kết thúc ở những vị trí có cùng màu với nó.

::: definition def:brcr-braid-category (Phạm trù các bện)
Cho $S$ là một tập hợp, và ta gọi các phần tử của nó là các *màu*. Phạm trù $\mathcal{B}(S)$ các bện có màu có vật là các từ hữu hạn $v = v_1 v_2 \cdots v_n$ với $v_i \in S$. Nếu $v$ và $w$ đều có độ dài $n$, một cấu xạ $v \to w$ là một bện $b \in B_n$ thỏa
$$ w_{\pi(b)(i)} = v_i \qquad (1 \le i \le n) . $$ {#eq:brcr-colour}
Giữa hai từ có độ dài khác nhau không có cấu xạ nào. Hợp thành là tích các bện. Nếu $S$ chỉ có một phần tử, ta viết $\mathcal{B}$ và gọi nó là **phạm trù các bện**. Các vật của nó là các số $0, 1, 2, \dots$, và các cấu xạ $n \to n$ là các phần tử của $B_n$.
:::

Hợp thành của hai bện như thế thỏa @eq:brcr-colour, vì $\pi(ab) = \pi(a) \circ \pi(b)$.

Tích tensor nối hai từ, và đặt hai bện cạnh nhau. Với $b \in B_m$ và $b' \in B_n$, cho $b \otimes b' \in B_{m + n}$ là $b$ nhân với bện $b'$ trong đó mỗi $s_j$ được thay bằng $s_{m + j}$. Các chữ của nhân tử thứ nhất giao hoán với các chữ của nhân tử thứ hai. Vậy đây là một đồng cấu $B_m \times B_n \to B_{m + n}$, và nó cho một hàm tử. Tích này kết hợp ngặt, và từ rỗng là một đơn vị ngặt.

Với phép bện, $m$ sợi ở bên trái đi qua phía trên $n$ sợi ở bên phải. Ta định nghĩa các bện $\beta_{m, n} \in B_{m + n}$ bằng $\beta_{0, n} = 1$ và
$$ \beta_{1, n} = s_n \cdots s_2 s_1 , \qquad \beta_{m + 1, n} = (\beta_{1, n} \otimes 1_m) (1_1 \otimes \beta_{m, n}) . $$ {#eq:brcr-block}
Vậy sợi cuối cùng trong các sợi ở bên trái đi trước. Với các từ $v$ và $w$ có độ dài $m$ và $n$, đặt $\sigma_{v, w} = \beta_{m, n}$. Đây là một cấu xạ $v \, w \to w \, v$, vì $\pi(\beta_{m, n})$ gửi $i$ tới $n + i$ với $i \le m$ và gửi $m + j$ tới $j$ với $j \le n$.

::: lemma lem:brcr-braid-category (Các bện lập thành một phạm trù bện)
Với các ánh xạ $\sigma_{v, w}$ này, phạm trù $\mathcal{B}(S)$ là một phạm trù monoidal bện ngặt.
:::

::: proof
Các màu không tham gia vào đẳng thức nào, nên ta tính với các bện.

*Lục giác thứ hai.* Khẳng định là $\beta_{l + m, n} = (\beta_{l, n} \otimes 1_m)(1_l \otimes \beta_{m, n})$. Với $l = 0$, cả hai vế là $\beta_{m, n}$, và bước từ $l$ tới $l + 1$ là công thức truy hồi @eq:brcr-block.

*Lục giác thứ nhất.* Khẳng định là $\beta_{m, n + k} = (1_n \otimes \beta_{m, k})(\beta_{m, n} \otimes 1_k)$. Với $m = 1$, nó nói rằng $s_{n + k} \cdots s_1 = (s_{n + k} \cdots s_{n + 1})(s_n \cdots s_1)$. Nếu khẳng định đúng cho $m$ thì theo @eq:brcr-block
$$ \beta_{m + 1, n + k} = (1_n \otimes \beta_{1, k} \otimes 1_m) (\beta_{1, n} \otimes 1_{k + m}) (1_{1 + n} \otimes \beta_{m, k}) (1_1 \otimes \beta_{m, n} \otimes 1_k) . $$
Hai nhân tử ở giữa tác động lên những sợi khác nhau, nên ta có thể đổi chỗ chúng. Khi đó hai nhân tử đầu cho $1_n \otimes \beta_{m + 1, k}$ và hai nhân tử cuối cho $\beta_{m + 1, n} \otimes 1_k$.

*Tính tự nhiên ở bên phải.* Ta cần $\beta_{m, n} (1_m \otimes b') = (b' \otimes 1_m) \beta_{m, n}$ với $b' \in B_n$. Chỉ cần lấy $b' = s_j$. Với $m = 1$, đẳng thức này là $s_n \cdots s_1 \, s_{j + 1} = s_j \, s_n \cdots s_1$. Ở đây $s_{j + 1}$ dời sang trái cho đến khi gặp $s_{j + 1} s_j$. Khi đó $s_{j + 1} s_j s_{j + 1} = s_j s_{j + 1} s_j$, và chữ đầu tiên mới $s_j$ dời lên đầu. Với $m$ lớn hơn, ta dùng @eq:brcr-block và quy nạp.

*Tính tự nhiên ở bên trái.* Ta cần $\beta_{m, n} (b \otimes 1_n) = (1_n \otimes b) \beta_{m, n}$ với $b = s_j$ trong $B_m$. Theo @eq:brcr-block, $\beta_{m, 1} = s_1 s_2 \cdots s_m$. Vậy với $n = 1$, đẳng thức này là $s_1 \cdots s_m \, s_j = s_{j + 1} \, s_1 \cdots s_m$ với $j \le m - 1$, tức là quy tắc thứ nhất trong chứng minh của @prop:brcr-full-twist. Với $n$ lớn hơn, ta dùng lục giác thứ nhất với $k = 1$ và quy nạp.
:::

::: theorem thm:brcr-free-braided (Phạm trù bện tự do)
Cho $\mathcal{D}$ là một phạm trù monoidal bện, ngặt khi xét như một phạm trù monoidal, và cho $X_s$ là các vật của $\mathcal{D}$ với $s \in S$. Có đúng một hàm tử monoidal ngặt $\Phi \colon \mathcal{B}(S) \to \mathcal{D}$ sao cho $\Phi(s) = X_s$ với mỗi $s \in S$ và $\Phi(\sigma_{v, w}) = \sigma_{\Phi(v), \Phi(w)}$ với mọi từ $v$ và $w$.
:::

::: proof
Trên các vật, ta phải lấy $\Phi(v) = X_v = X_{v_1} \otimes \dots \otimes X_{v_n}$.

*Tính duy nhất.* Cho $v = u \, a \, b \, u'$ với $a$ ở vị trí $i$ và $b$ ở vị trí $i + 1$. Phần tử sinh $s_i$, xem như một cấu xạ từ $v$ tới $u \, b \, a \, u'$, là $1_u \otimes \sigma_{a, b} \otimes 1_{u'}$. Vậy
$$ \Phi(s_i) = 1 \otimes \sigma_{X_a, X_b} \otimes 1 . $$ {#eq:brcr-phi}
Mỗi cấu xạ của $\mathcal{B}(S)$ là một hợp thành của các cấu xạ như thế và các nghịch đảo của chúng. Vậy $\Phi$ được xác định.

*Sự tồn tại.* Một bện có thể được viết thành một từ theo nhiều cách, và các giá trị phải khớp nhau. Cố định $n$. Cho $Q$ là tập hợp mọi cặp $(p, \theta)$ gồm một hoán vị $p$ của tập $S^n$ các từ có độ dài $n$ và một họ $\theta$ các đẳng cấu $\theta_v \colon X_v \to X_{p(v)}$, mỗi $v \in S^n$ có một đẳng cấu. Đây là một nhóm với tích
$$ (p, \theta) \, (q, \eta) = \bigl( p \circ q , \ (\theta_{q(v)} \circ \eta_v)_v \bigr) . $$
Cho $t_i \in Q$ gồm hoán vị của $S^n$ đổi chỗ các chữ ở vị trí $i$ và $i + 1$, và các đẳng cấu @eq:brcr-phi. Với $\lvert i - j \rvert \ge 2$, ta có $t_i t_j = t_j t_i$ theo luật hoán đổi. Quan hệ $t_i t_{i + 1} t_i = t_{i + 1} t_i t_{i + 1}$ là phương trình Yang-Baxter (@thm:brcr-yang-baxter) cho ba vật $X_a$, $X_b$, $X_c$, tensor với các cấu xạ đồng nhất. Theo @thm:pres-dyck, có một đồng cấu $B_n \to Q$ với $s_i \mapsto t_i$. Nó gửi $b$ tới một cặp $(p, \theta)$, và $p$ gửi $v$ tới từ $w$ thỏa @eq:brcr-colour, vì điều này đúng cho mỗi $s_i$. Với cấu xạ $b \colon v \to w$, ta đặt $\Phi(b) = \theta_v$. Tích của $Q$ nói rằng $\Phi$ là một hàm tử.

*Tích.* Ta cần $\Phi(b \otimes b') = \Phi(b) \otimes \Phi(b')$. Với $b = s_i$ và $b' = 1$, hoặc $b = 1$ và $b' = s_j$, đây là @eq:brcr-phi. Các trường hợp khác suy ra bằng cách hợp thành.

*Phép bện.* Nếu $v$ hoặc $w$ rỗng thì $\sigma_{v, w} = 1$ và $\sigma_{X_v, X_w} = 1$ theo @prop:brcr-unit. Nếu cả hai là một chữ, ta dùng @eq:brcr-phi. Nếu $v$ là một chữ, ta dùng quy nạp theo độ dài của $w$: lục giác thứ nhất đúng trong $\mathcal{B}(S)$ và trong $\mathcal{D}$, và nó viết $\sigma_{v, w c}$ qua $\sigma_{v, w}$ và $\sigma_{v, c}$. Sau đó ta dùng quy nạp theo độ dài của $v$ và lục giác thứ hai.
:::

Vậy $\mathcal{B}$ là phạm trù monoidal bện ngặt tự do trên một vật. Nói riêng, với mỗi vật $X$ của $\mathcal{D}$, nhóm $B_n$ tác động lên $X^{\otimes n}$.

## Định lý nhất quán

Bây giờ ta nói rõ một công thức là gì. Các từ là các từ có dấu ngoặc của @def:mlch-word, chẳng hạn $(a \otimes b) \otimes I$, và $\bar v$ là từ $v$ sau khi bỏ các dấu ngoặc và các đơn vị.

::: definition def:brcr-formal (Hợp thành hình thức)
Cho $S$ là một tập hợp. Một *hợp thành hình thức* $f \colon v \to w$ giữa các từ trên $S$ là một biểu thức thuộc các loại sau, với mọi từ $u$, $u'$, $u''$ trên $S$:

- $1_u$, $\alpha_{u, u', u''}$, $\lambda_u$, $\rho_u$, $\sigma_{u, u'}$ và $\alpha_{u, u', u''}^{-1}$, $\lambda_u^{-1}$, $\rho_u^{-1}$, $\sigma_{u, u'}^{-1}$, với nguồn và đích thông thường của chúng;
- $g \circ f \colon u \to w$ với các hợp thành hình thức $f \colon u \to v$ và $g \colon v \to w$;
- $f \otimes f' \colon v \otimes v' \to w \otimes w'$ với các hợp thành hình thức $f \colon v \to w$ và $f' \colon v' \to w'$.

Trong một phạm trù monoidal bện với các vật $X_s$, $s \in S$, ta thay mỗi chữ $s$ bằng $X_s$, và $f$ nhận một giá trị $f(X) \colon v(X) \to w(X)$. *Bện* $\lvert f \rvert \colon \bar v \to \bar w$ của $f$ là giá trị của nó trong $\mathcal{B}(S)$ với các vật $X_s = s$.
:::

Vậy các ánh xạ $\alpha$, $\lambda$, $\rho$ và $1$ có bện tầm thường, $\lvert \sigma_{u, u'} \rvert = \beta_{m, n}$ với $m$ và $n$ là độ dài của $\bar u$ và $\bar u'$, và $\lvert g \circ f \rvert = \lvert g \rvert \, \lvert f \rvert$.

Các chữ là những cái tên, và định lý so sánh các biểu thức chứ không so sánh các cấu xạ của $\mathcal{C}$. Điều này quan trọng khi có vật lặp lại. Các biểu thức $1_{a \otimes a}$ và $\sigma_{a, a}$ có cùng nguồn và cùng đích, và các bện $1$ và $s_1$ của chúng khác nhau. Nhưng $\sigma_{a, b}$ và $1_{a \otimes b}$ không có cùng đích, ngay cả khi về sau $X_a = X_b$.

::: theorem thm:brcr-coherence (Tính nhất quán cho phạm trù monoidal bện)
Cho $S$ là một tập hợp và cho $f, g \colon v \to w$ là hai hợp thành hình thức có cùng nguồn và cùng đích.

1. Nếu $\lvert f \rvert = \lvert g \rvert$ thì $f(X) = g(X)$ trong mỗi phạm trù monoidal bện $\mathcal{C}$ và với mọi vật $X_s$ của $\mathcal{C}$.
2. Nếu $f(X) = g(X)$ với mỗi phạm trù monoidal bện $\mathcal{C}$ và mọi vật $X_s$ thì $\lvert f \rvert = \lvert g \rvert$.
:::

Với phần 1, ta dùng phạm trù ngặt $\mathcal{C}'$ các dãy hữu hạn của @prop:mlch-strict-functor. Ta chuyển phép bện của $\mathcal{C}$ sang nó, và @thm:brcr-free-braided cho một hàm tử $\Phi \colon \mathcal{B}(S) \to \mathcal{C}'$. Sau đó, với mỗi loại biểu thức, ta chứng minh rằng $f(X)$ là $\Phi(\lvert f \rvert)$, sai khác các phép kết hợp và phép đơn vị.

::: proof
Phần 2 là trường hợp $\mathcal{C} = \mathcal{B}(S)$ với $X_s = s$. Ta chứng minh phần 1. Trong chứng minh này, một *đẳng cấu hình thức* là một giá trị của một cấu xạ hình thức của Chương 2, nên nó được lập từ $\alpha$, $\lambda$ và $\rho$ mà không có $\sigma$. Theo @thm:mlch-coherence, giữa hai từ cho trước có nhiều nhất một đẳng cấu như thế.

*Phép bện của $\mathcal{C}'$.* Một vật của $\mathcal{C}'$ là một dãy hữu hạn $\mathbf{X} = (X_1, \dots, X_n)$ các vật của $\mathcal{C}$. Ta viết $[\mathbf{X}]$ cho tích với mọi dấu ngoặc ở bên phải. Một cấu xạ $\mathbf{X} \to \mathbf{Y}$ là một cấu xạ $[\mathbf{X}] \to [\mathbf{Y}]$ của $\mathcal{C}$, và tích tensor của các vật nối các dãy. Có một đẳng cấu hình thức $c_{\mathbf{X}, \mathbf{Y}} \colon [\mathbf{X}] \otimes [\mathbf{Y}] \to [\mathbf{X} \otimes \mathbf{Y}]$, với một chữ cho mỗi vị trí, và $f \otimes' g = c \circ (f \otimes g) \circ c^{-1}$ theo @eq:mlch-word-product. Đặt
$$ \sigma'_{\mathbf{X}, \mathbf{Y}} = c_{\mathbf{Y}, \mathbf{X}} \circ \sigma_{[\mathbf{X}], [\mathbf{Y}]} \circ c_{\mathbf{X}, \mathbf{Y}}^{-1} . $$ {#eq:brcr-sigma-prime}
Đây là một đẳng cấu $\mathbf{X} \otimes \mathbf{Y} \to \mathbf{Y} \otimes \mathbf{X}$ của $\mathcal{C}'$. Nó tự nhiên, vì $\sigma$ tự nhiên và các ánh xạ $c$ trong $f \otimes' g$ triệt tiêu với các ánh xạ ấy trong $\sigma'$.

Ta kiểm tra lục giác thứ nhất cho $\mathbf{X}$, $\mathbf{Y}$, $\mathbf{Z}$. Đặt $A = [\mathbf{X}]$, $B = [\mathbf{Y}]$ và $C = [\mathbf{Z}]$. Tính tự nhiên của $\sigma$ đối với $c_{\mathbf{Y}, \mathbf{Z}} \colon B \otimes C \to [\mathbf{Y} \otimes \mathbf{Z}]$ cho $\sigma'_{\mathbf{X}, \mathbf{Y} \otimes \mathbf{Z}} = d' \circ \sigma_{A, B \otimes C} \circ d$ với các đẳng cấu hình thức $d$ và $d'$. Theo @eq:mlch-word-product và @eq:brcr-sigma-prime, ta có
$$ (1 \otimes' \sigma'_{\mathbf{X}, \mathbf{Z}}) \circ (\sigma'_{\mathbf{X}, \mathbf{Y}} \otimes' 1) = e'' \circ (1_B \otimes \sigma_{A, C}) \circ e' \circ (\sigma_{A, B} \otimes 1_C) \circ e , $$
cũng với các đẳng cấu hình thức. Ở đây $e'$ đi từ $(B \otimes A) \otimes C$ tới $B \otimes (A \otimes C)$, nên nó là $\alpha_{B, A, C}$. Vì cùng lý do, $d = \alpha_{A, B, C} \circ e$ và $d' \circ \alpha_{B, C, A}^{-1} = e''$. Vậy hai vế bằng nhau theo lục giác thứ nhất của $\mathcal{C}$ cho $A$, $B$, $C$. Lục giác thứ hai được chứng minh theo cùng cách.

*Hàm tử.* Cho $\Phi \colon \mathcal{B}(S) \to \mathcal{C}'$ là hàm tử của @thm:brcr-free-braided với $\Phi(s) = (X_s)$. Ảnh của từ $s_1 \cdots s_n$ là dãy $(X_{s_1}, \dots, X_{s_n})$. Với một từ có dấu ngoặc $v$, đặt $\mathbf{X}_v = \Phi(\bar v)$, và cho $n_v \colon v(X) \to [\mathbf{X}_v]$ là đẳng cấu hình thức giữa hai cách đặt dấu ngoặc. Vì chỉ có một đẳng cấu như thế, ta có
$$ n_{v \otimes w} = c_{\mathbf{X}_v, \mathbf{X}_w} \circ (n_v \otimes n_w) . $$ {#eq:brcr-normal-product}

*Khẳng định.* Với mỗi hợp thành hình thức $f \colon v \to w$, ta có
$$ n_w \circ f(X) = \Phi(\lvert f \rvert) \circ n_v . $$ {#eq:brcr-claim}

- Cho $f$ là $1$, $\alpha$, $\lambda$, $\rho$ hoặc một nghịch đảo của chúng. Khi đó $\lvert f \rvert = 1$, và $n_w \circ f(X)$ và $n_v$ là các đẳng cấu hình thức giữa cùng hai từ. Vậy chúng bằng nhau.
- Cho $f = \sigma_{u, u'}$. Ta viết $c$ và $c'$ cho các ánh xạ $c$ ứng với hai thứ tự. Theo @eq:brcr-normal-product, @eq:brcr-sigma-prime và tính tự nhiên của $\sigma$, ta có
$$ \Phi(\lvert f \rvert) \circ n_{u \otimes u'} = \sigma' \circ c \circ (n_u \otimes n_{u'}) = c' \circ \sigma \circ (n_u \otimes n_{u'}) = c' \circ (n_{u'} \otimes n_u) \circ \sigma_{u(X), u'(X)} = n_{u' \otimes u} \circ f(X) . $$
- Nếu khẳng định đúng cho một đẳng cấu $f$ thì nó đúng cho $f^{-1}$. Nếu nó đúng cho $f \colon u \to v$ và $g \colon v \to w$ thì $n_w \circ g(X) \circ f(X) = \Phi(\lvert g \rvert) \circ n_v \circ f(X) = \Phi(\lvert g \rvert \, \lvert f \rvert) \circ n_u$.
- Giả sử nó đúng cho $f \colon v \to w$ và $f' \colon v' \to w'$. Hàm tử $\Phi$ là ngặt, nên $\Phi(\lvert f \otimes f' \rvert) = \Phi(\lvert f \rvert) \otimes' \Phi(\lvert f' \rvert)$. Do đó
$$ \begin{aligned} \Phi(\lvert f \otimes f' \rvert) \circ n_{v \otimes v'} &= c \circ \bigl( \Phi(\lvert f \rvert) \, n_v \otimes \Phi(\lvert f' \rvert) \, n_{v'} \bigr) \\ &= c \circ (n_w \otimes n_{w'}) \circ (f(X) \otimes f'(X)) = n_{w \otimes w'} \circ (f \otimes f')(X) . \end{aligned} $$

Theo khẳng định, $f(X) = n_w^{-1} \circ \Phi(\lvert f \rvert) \circ n_v$. Nếu $\lvert f \rvert = \lvert g \rvert$ thì vế phải là như nhau đối với $f$ và $g$.
:::

Hàm tử $E \colon \mathcal{C} \to \mathcal{C}'$, $X \mapsto (X)$, là một tương đương monoidal, và $\sigma'_{(X), (Y)} = \sigma_{X, Y}$. Vậy mỗi phạm trù monoidal bện tương đương bện với một phạm trù monoidal bện ngặt.

## Phạm trù đối xứng

Trong một phạm trù đối xứng, một chỗ giao cắt làm hai lần biến mất, và chỉ còn lại hoán vị của $\lvert f \rvert$.

::: corollary cor:brcr-symmetric-coherence (Tính nhất quán cho phạm trù monoidal đối xứng)
Cho $f, g \colon v \to w$ là các hợp thành hình thức có cùng nguồn và cùng đích.

1. Nếu $\pi(\lvert f \rvert) = \pi(\lvert g \rvert)$ thì $f(X) = g(X)$ trong mỗi phạm trù monoidal đối xứng và với mọi vật $X_s$.
2. Nếu $f(X) = g(X)$ với mọi phạm trù monoidal đối xứng và mọi $X_s$ thì $\pi(\lvert f \rvert) = \pi(\lvert g \rvert)$.
3. Nếu các chữ của $\bar v$ đôi một khác nhau thì $f(X) = g(X)$ trong mỗi phạm trù monoidal đối xứng.
:::

::: proof
1. Giả sử $\mathcal{C}$ đối xứng. Theo @eq:brcr-sigma-prime, $\sigma'_{\mathbf{Y}, \mathbf{X}} \circ \sigma'_{\mathbf{X}, \mathbf{Y}} = 1$, nên $\Phi(s_i^2) = 1$ với mỗi $s_i^2 \colon v' \to v'$ theo @eq:brcr-phi. Bện $\lvert g \rvert^{-1} \lvert f \rvert \colon \bar v \to \bar v$ nằm trong hạt nhân của $\pi$. Theo @cor:brcr-pure, nó là một tích các bện $h s_i^{\pm 2} h^{-1}$. Mỗi bện này là một cấu xạ $\bar v \to \bar v$, và nó đi qua từ mà $h^{-1}$ gửi $\bar v$ tới. Vậy $\Phi$ gửi nó tới $\Phi(h) \circ 1 \circ \Phi(h)^{-1} = 1$. Do đó $\Phi(\lvert f \rvert) = \Phi(\lvert g \rvert)$, và @eq:brcr-claim cho $f(X) = g(X)$.

2. Ta thay $B_n$ bằng $S_n$ trong @def:brcr-braid-category, và lấy ảnh của mỗi ánh xạ cấu trúc qua $\pi$. Điều này cho một phạm trù monoidal ngặt $\mathcal{S}(S)$. Mọi đẳng thức của @lem:brcr-braid-category chuyển sang nó, vì $\pi$ là toàn ánh. Bình phương của phép bện của nó là 1, vì $\pi(\beta_{n, m}) \circ \pi(\beta_{m, n}) = 1$. Vậy $\mathcal{S}(S)$ là đối xứng. Giá trị của $f$ ở đó với $X_s = s$ là $\pi(\lvert f \rvert)$.

3. Theo @eq:brcr-colour, hoán vị của $\lvert f \rvert$ gửi vị trí của một chữ trong $\bar v$ tới vị trí của nó trong $\bar w$. Vậy $f$ và $g$ có cùng hoán vị.
:::

::: example ex:brcr-use (Hai cách dùng)
1. Hai hợp thành với $\sigma_{C, A}^{-1}$ trong @ex:brcr-reverse là giá trị của các hợp thành hình thức $a \otimes b \otimes c \to c \otimes b \otimes a$. Trong mỗi phạm trù monoidal đối xứng, chúng bằng nhau theo phần 3. Trong phạm trù bện $\mathcal{B}(\{a, b, c\})$, chúng khác nhau.
2. Trong một phạm trù monoidal đối xứng, mọi hợp thành hình thức từ $a \otimes b \otimes a' \otimes b'$ tới $a \otimes a' \otimes b \otimes b'$ có giá trị $1 \otimes \sigma_{B, A} \otimes 1$ khi $X_a = X_{a'} = A$ và $X_b = X_{b'} = B$. Nếu $a = a'$ và $b = b'$ thì một số hợp thành đổi chỗ hai nhân tử $A$.
:::

::: check chk:brcr-coherence
1. Tìm $\beta_{2, 2}$ dưới dạng một từ, và tìm hoán vị của nó.
2. Những bện nào là các tự đồng cấu của từ $a \, b$ trong $\mathcal{B}(\{a, b\})$, và những bện nào là các tự đồng cấu của $a \, a$?
3. Các hợp thành $\sigma_{A, B}$ và $\sigma_{B, A}^{-1}$ đều là cấu xạ $A \otimes B \to B \otimes A$. Khi nào chúng bằng nhau?
:::
