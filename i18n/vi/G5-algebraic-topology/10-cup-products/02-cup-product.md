---
title: "Tích cup"
source: content/G5-algebraic-topology/10-cup-products/02-cup-product.md
source_hash: "325eaecb"
translator: agent
reviewed_by: ""
---

Trong suốt mục này, $R$ là một vành giao hoán có $1$, chẳng hạn $\mathbb{Z}$, $\mathbb{Z}/2$ hoặc một trường. Các đối xích nhận giá trị trong $R$ là các đối xích của @def:coh-cohomology cho nhóm abel $R$.

## Mặt trước và mặt sau

Cho $\sigma \colon \Delta^n \to X$ là một đơn hình kỳ dị, và viết $v_i$ cho đỉnh $e_i$ của $\Delta^n$. Với các chỉ số $0 \le i_0 < \cdots < i_k \le n$, đặt
$$ \sigma | [v_{i_0}, \ldots, v_{i_k}] = \sigma \circ [e_{i_0}, \ldots, e_{i_k}] , $$
một đơn hình kỳ dị $k$ chiều, với ánh xạ afin $[e_{i_0}, \ldots, e_{i_k}] \colon \Delta^k \to \Delta^n$ của Mục 6.3. Với $n = p + q$, mặt trước $p$ chiều của $\sigma$ là $\sigma | [v_0, \ldots, v_p]$ và mặt sau $q$ chiều là $\sigma | [v_p, \ldots, v_{p+q}]$. Hai mặt này có chung đỉnh $v_p$ (@fig:cup-front-back).

::: definition def:cup-cup (Tích cup) {lean="none: định nghĩa dùng đối xích kỳ dị, mà Mathlib không có"}
Cho $\varphi \in C^p(X; R)$ và $\psi \in C^q(X; R)$. Ta gọi đối xích $\varphi \smile \psi \in C^{p+q}(X; R)$ là **tích cup** nếu
$$ (\varphi \smile \psi)(\sigma) = \varphi(\sigma | [v_0, \ldots, v_p]) \, \psi(\sigma | [v_p, \ldots, v_{p+q}]) $$ {#eq:cup-cup}
với mỗi đơn hình kỳ dị $(p+q)$ chiều $\sigma$, trong đó tích được lấy trong $R$. Với một phức Delta $X$, cùng công thức đó định nghĩa tích cup của các đối xích đơn hình. Khi đó mặt trước của $x \in X_{p+q}$ là $d_{p+1} \cdots d_{p+q} x$, và mặt sau là $d_0^{\, p} x$, tức là mặt $d_0$ áp dụng $p$ lần.
:::

::: figure fig:cup-front-back {fig=g5-cup-front-back width=0.85}
Tích cup của hai đối xích bậc $1$ trên một đơn hình $2$ chiều $\sigma$ với các đỉnh $v_0$, $v_1$, $v_2$. Mặt trước $[v_0, v_1]$ được đưa vào $\alpha$ và mặt sau $[v_1, v_2]$ được đưa vào $\beta$, và $(\alpha \smile \beta)(\sigma) = \alpha([v_0, v_1]) \, \beta([v_1, v_2])$. Cạnh thứ ba $[v_0, v_2]$ không được dùng.
:::

Với $p = q = 0$, công thức là tích từng điểm của các hàm trên các điểm. Đối xích bậc $0$ là $1$, nhận giá trị $1$ tại mỗi điểm, là một phần tử đơn vị: $(1 \smile \varphi)(\sigma) = 1 \cdot \varphi(\sigma)$, và cũng có $\varphi \smile 1 = \varphi$. Tích này song tuyến tính trên $R$. Nó kết hợp trên các đối xích, vì $((\varphi \smile \psi) \smile \omega)(\sigma)$ và $(\varphi \smile (\psi \smile \omega))(\sigma)$ đều bằng
$$ \varphi(\sigma | [v_0, \ldots, v_p]) \, \psi(\sigma | [v_p, \ldots, v_{p+q}]) \, \omega(\sigma | [v_{p+q}, \ldots, v_{p+q+s}]) . $$
Nó không giao hoán trên các đối xích: với các đối xích bậc $1$, $\varphi \smile \psi$ đọc $\varphi$ trên cạnh thứ nhất và $\psi$ trên cạnh thứ hai, còn $\psi \smile \varphi$ đọc chúng theo thứ tự ngược lại.

## Công thức Leibniz

Đối biên của @eq:coh-coboundary là $\delta \varphi = \varphi \circ \partial$, nên $(\delta \varphi)(\sigma) = \sum_i (-1)^i \varphi(\sigma | [v_0, \ldots, \hat{v}_i, \ldots, v_{n}])$, trong đó dấu mũ nghĩa là $v_i$ bị bỏ đi.

::: proposition prop:cup-leibniz (Công thức Leibniz) {lean="none: phát biểu dùng đối xích kỳ dị, mà Mathlib không có"}
Với $\varphi \in C^p(X; R)$ và $\psi \in C^q(X; R)$,
$$ \delta (\varphi \smile \psi) = \delta \varphi \smile \psi + (-1)^p \, \varphi \smile \delta \psi . $$ {#eq:cup-leibniz}
Điều tương tự đúng cho các đối xích đơn hình trên một phức Delta.
:::

::: proof
Cho $\sigma$ là một đơn hình kỳ dị có số chiều $p + q + 1$. Theo @eq:cup-cup,
$$ (\delta \varphi \smile \psi)(\sigma) = \sum_{i=0}^{p+1} (-1)^i \varphi(\sigma | [v_0, \ldots, \hat{v}_i, \ldots, v_{p+1}]) \, \psi(\sigma | [v_{p+1}, \ldots, v_{p+q+1}]) , $$
$$ (-1)^p (\varphi \smile \delta \psi)(\sigma) = \sum_{i=p}^{p+q+1} (-1)^i \varphi(\sigma | [v_0, \ldots, v_p]) \, \psi(\sigma | [v_p, \ldots, \hat{v}_i, \ldots, v_{p+q+1}]) . $$
Ở dòng thứ hai, dấu $(-1)^p (-1)^{i-p}$ là $(-1)^i$. Số hạng $i = p + 1$ của tổng thứ nhất và số hạng $i = p$ của tổng thứ hai đều là $\pm \varphi(\sigma | [v_0, \ldots, v_p]) \, \psi(\sigma | [v_{p+1}, \ldots, v_{p+q+1}])$, với dấu ngược nhau, nên chúng triệt tiêu. Các số hạng với $i \le p$ trong tổng thứ nhất bỏ đi một đỉnh của mặt trước. Các số hạng với $i \ge p + 1$ trong tổng thứ hai bỏ đi một đỉnh của mặt sau. Gộp lại, chúng là $\sum_{i=0}^{p+q+1} (-1)^i (\varphi \smile \psi)(\sigma | [v_0, \ldots, \hat{v}_i, \ldots, v_{p+q+1}])$, tức là $\delta(\varphi \smile \psi)(\sigma)$. Chứng minh cho một phức Delta là cùng phép tính đó với các ánh xạ mặt $d_i$.
:::

Nếu $\varphi$ và $\psi$ là các đối chu trình, thì @eq:cup-leibniz cho $\delta(\varphi \smile \psi) = 0$, nên tích của hai đối chu trình là một đối chu trình. Nếu $\varphi$ là một đối chu trình và $\psi = \delta \eta$, thì $\varphi \smile \delta \eta = \pm \delta(\varphi \smile \eta)$ là một đối biên. Tương tự, $\delta \eta \smile \psi = \delta(\eta \smile \psi)$ với một đối chu trình $\psi$. Vậy lớp của $\varphi \smile \psi$ chỉ phụ thuộc vào các lớp của $\varphi$ và $\psi$, và
$$ [\varphi] \smile [\psi] = [\varphi \smile \psi] $$
là một tích được định nghĩa tốt $H^p(X; R) \times H^q(X; R) \to H^{p+q}(X; R)$.

## Vành đối đồng điều

Một vành phân bậc là một vành $A = \bigoplus_{n \ge 0} A^n$, một tổng trực tiếp các nhóm abel, với $A^p A^q \subseteq A^{p+q}$. Các phần tử của $A^n$ là thuần nhất bậc $n$, và ta viết $|a| = n$.

::: definition def:cup-ring (Vành đối đồng điều) {lean="none: định nghĩa dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Với một không gian $X$ và hệ số trong $R$, ta gọi vành phân bậc
$$ H^*(X; R) = \bigoplus_{n \ge 0} H^n(X; R) , $$
với phép nhân mở rộng tích cup của các lớp theo tính song tuyến tính, là **vành đối đồng điều**. Một vành phân bậc $A$ có phần tử đơn vị được gọi là một **vành giao hoán phân bậc** nếu $a b = (-1)^{p q} \, b a$ với mọi $a \in A^p$ và $b \in A^q$.
:::

Với một cặp $(X, A)$, vành tương đối $H^*(X, A; R)$ được lập theo cùng cách. Một đồng cấu vành phân bậc bảo toàn bậc, tổng, tích và phần tử đơn vị. Trên $\mathbb{Z}$ ta viết $H^*(X) = H^*(X; \mathbb{Z})$. Đại số ngoài $\Lambda V$ của một không gian vectơ (@def:wedge-exterior-algebra) là giao hoán phân bậc, theo phần 2 của @prop:wedge-product-rules. Một vành đa thức $R[x]$ với $x$ có bậc chẵn là giao hoán phân bậc, và $\mathbb{Z}/2[x]$ với $x$ có bậc bất kỳ cũng vậy.

::: theorem thm:cup-properties (Các tính chất của tích cup) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $R$ là một vành giao hoán có $1$.

1. *Vành.* $H^*(X; R)$ là một vành kết hợp, với lớp của đối xích $1$ là phần tử đơn vị, và tích song tuyến tính trên $R$.
2. *Tính tự nhiên.* Một ánh xạ $f \colon X \to Y$ cho một đồng cấu vành phân bậc $f^* \colon H^*(Y; R) \to H^*(X; R)$, nên $f^*(a \smile b) = f^* a \smile f^* b$. Các ánh xạ đồng luân cho cùng một đồng cấu, và một tương đương đồng luân cho một đẳng cấu vành.
3. *Phức Delta.* Với một phức Delta $X$, đẳng cấu $\theta^* \colon H^*(|X|; R) \to H^*_\Delta(X; R)$ của @prop:coh-cellular bảo toàn tích cup.
4. *Hệ số.* Một đồng cấu vành $R \to S$, chẳng hạn $\mathbb{Z} \to \mathbb{Z}/2$, cho một đồng cấu vành phân bậc $H^*(X; R) \to H^*(X; S)$.
:::

::: proof
1. Các đẳng thức trên đối xích ở trên đúng cho các đối chu trình, và chúng chuyển xuống các lớp.
2. Với một đơn hình kỳ dị $\sigma$ của $X$, $(f \circ \sigma) | [v_0, \ldots, v_p] = f \circ (\sigma | [v_0, \ldots, v_p])$, và điều tương tự đúng cho mặt sau. Vậy $f^\sharp(\varphi \smile \psi) = f^\sharp \varphi \smile f^\sharp \psi$ trên các đối xích, và $f^\sharp 1 = 1$. Phần 1 của @thm:coh-cohomology-axioms cho $f^* = g^*$ với các ánh xạ đồng luân. Nếu $g$ là một nghịch đảo đồng luân của $f$, thì $f^* g^*$ và $g^* f^*$ là các ánh xạ đồng nhất.
3. Ánh xạ $\theta$ gửi một đơn hình $x \in X_n$ tới ánh xạ đặc trưng $\sigma_x$ của nó. Phép nhúng mặt trước $[e_0, \ldots, e_p]$ là $\delta_n \circ \cdots \circ \delta_{p+1}$, và $\sigma_x \circ \delta_i = \sigma_{d_i x}$ (@def:shom-delta-complex). Vậy mặt trước $p$ chiều của $\sigma_x$ là $\sigma_y$ với $y = d_{p+1} \cdots d_n x$. Tương tự, mặt sau là $\sigma_{d_0^{\, p} x}$. Do đó $\theta^\sharp(\varphi \smile \psi) = \theta^\sharp \varphi \smile \theta^\sharp \psi$.
4. Hợp các giá trị của một đối xích với đồng cấu giao hoán với $\delta$ và với các tích trong @eq:cup-cup.
:::

Theo phần 2, hai không gian có các vành không đẳng cấu thì không tương đương đồng luân. Phần 3 biến @eq:cup-cup thành một bảng hữu hạn trên một phức Delta hữu hạn.

## Tính giao hoán phân bậc

Tích của các lớp giao hoán sai khác một dấu. Chứng minh đọc mỗi đơn hình theo chiều ngược lại. Với một đơn hình kỳ dị $n$ chiều $\sigma$, đặt $\bar{\sigma} = \sigma | [v_n, v_{n-1}, \ldots, v_0]$, tức là đơn hình với các đỉnh theo thứ tự ngược lại, và đặt
$$ \varepsilon_n = (-1)^{n(n+1)/2} , \qquad \kappa(\sigma) = \varepsilon_n \, \bar{\sigma} . $$ {#eq:cup-reverse}
Dấu $\varepsilon_n$ là dấu của hoán vị đảo ngược $n + 1$ chữ cái, vốn là tích của $n(n+1)/2$ phép chuyển vị hai phần tử kề nhau.

::: theorem thm:cup-commutative (Tính giao hoán phân bậc) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Với $a \in H^p(X; R)$ và $b \in H^q(X; R)$,
$$ a \smile b = (-1)^{p q} \, b \smile a . $$
Vậy $H^*(X; R)$ là một vành giao hoán phân bậc. Điều tương tự đúng cho $H^*(X, A; R)$.
:::

::: proof
Kế hoạch gồm bốn bước.

1. Ánh xạ $\kappa$ của @eq:cup-reverse là một ánh xạ xích $C_\bullet(X) \to C_\bullet(X)$.
2. Nó đồng luân xích với ánh xạ đồng nhất.
3. Trên các đối xích, $\kappa^\sharp \varphi \smile \kappa^\sharp \psi = (-1)^{p q} \kappa^\sharp (\psi \smile \varphi)$.
4. Các bước 2 và 3 cho định lý.

*Bước 1.* Mặt của $\bar{\sigma}$ bỏ đi đỉnh thứ $i$ của nó là mặt bỏ đi $v_{n-i}$. Vậy $\partial \kappa \sigma = \varepsilon_n \sum_i (-1)^i \, \sigma | [v_n, \ldots, \hat{v}_{n-i}, \ldots, v_0]$. Ngoài ra $\kappa \partial \sigma = \varepsilon_{n-1} \sum_j (-1)^j \, \sigma | [v_n, \ldots, \hat{v}_j, \ldots, v_0]$. Với $j = n - i$, hai tổng bằng nhau từng số hạng một, vì $\varepsilon_n = (-1)^n \varepsilon_{n-1}$ và $(-1)^{i} = (-1)^{n} (-1)^{n-i}$.

*Bước 2.* Ta xây dựng các ánh xạ $D \colon C_n(X) \to C_{n+1}(X)$ với $\partial D + D \partial = \kappa - 1$, bằng quy nạp theo $n$. Chúng tự nhiên: $f_\sharp D = D f_\sharp$ với mỗi ánh xạ $f$. Ở bậc $0$, $\kappa = 1$ và $D = 0$. Cho $n \ge 1$, và giả sử $D$ đã được xây dựng ở các bậc nhỏ hơn $n$. Cho $\iota \colon \Delta^n \to \Delta^n$ là ánh xạ đồng nhất, một đơn hình kỳ dị của $\Delta^n$, và đặt $c = \kappa \iota - \iota - D \partial \iota$. Khi đó $\partial c = \kappa \partial \iota - \partial \iota - (\kappa \partial \iota - \partial \iota - D \partial \partial \iota) = 0$. Đơn hình $\Delta^n$ co rút được, nên $H_n(\Delta^n) = 0$ (@cor:shom-contractible), và $c = \partial b$ với một $b \in C_{n+1}(\Delta^n)$ nào đó. Đặt $D \iota = b$ và $D \sigma = \sigma_\sharp b$ với mỗi $\sigma \colon \Delta^n \to X$. Vì $\sigma = \sigma_\sharp \iota$ và $\kappa$, $\partial$ cùng $D$ cũ giao hoán với $\sigma_\sharp$,
$$ \partial D \sigma = \sigma_\sharp c = \kappa \sigma - \sigma - D \partial \sigma . $$

*Bước 3.* Mặt trước $q$ chiều của đơn hình đảo ngược $\overline{\sigma}$ là $\sigma | [v_{p+q}, \ldots, v_p]$, và mặt sau $p$ chiều của nó là $\sigma | [v_p, \ldots, v_0]$. Vậy
$$ (\kappa^\sharp \varphi \smile \kappa^\sharp \psi)(\sigma) = \varepsilon_p \varepsilon_q \, \varphi(\sigma | [v_p, \ldots, v_0]) \, \psi(\sigma | [v_{p+q}, \ldots, v_p]) , $$
$$ \kappa^\sharp (\psi \smile \varphi)(\sigma) = \varepsilon_{p+q} \, \psi(\sigma | [v_{p+q}, \ldots, v_p]) \, \varphi(\sigma | [v_p, \ldots, v_0]) . $$
Vì $R$ giao hoán và $(p+q)(p+q+1)/2 = p(p+1)/2 + q(q+1)/2 + p q$, hai biểu thức bằng nhau sai khác dấu $(-1)^{p q}$.

*Bước 4.* Theo Bước 2 và phần 1 của @lem:coh-dual, $\kappa^* = 1$ trên đối đồng điều. Đặt $a = [\varphi]$ và $b = [\psi]$. Khi đó Bước 3 cho $a \smile b = \kappa^* a \smile \kappa^* b = (-1)^{p q} \kappa^* (b \smile a) = (-1)^{p q} \, b \smile a$. Các ánh xạ $\kappa$ và $D$ gửi xích của $A$ tới xích của $A$, nên cùng chứng minh đó đúng cho một cặp.
:::

Với một lớp $a$ có bậc lẻ, định lý cho $a \smile a = - a \smile a$, nên $2 (a \smile a) = 0$. Trên $\mathbb{Z}$ với $H^{2p}(X)$ tự do, điều này buộc $a \smile a = 0$. Theo modulo $2$ dấu biến mất, và Mục 10.3 chỉ ra rằng $a \smile a \ne 0$ có thể xảy ra với $a$ có bậc $1$.

## Tích tương đối

Nếu $\varphi$ triệt tiêu trên các đơn hình của một không gian con $A$, thì $\varphi \smile \psi$ cũng vậy, vì một đơn hình nằm trong $A$ có mặt trước nằm trong $A$. Vậy tích cup cho các tích
$$ H^p(X, A; R) \times H^q(X; R) \to H^{p+q}(X, A; R) , \qquad H^p(X; R) \times H^q(X, A; R) \to H^{p+q}(X, A; R) . $$
Tổng quát hơn, cho $A$ và $B$ là các tập con mở của $X$, với $\varphi$ bằng không trên các đơn hình của $A$ và $\psi$ bằng không trên các đơn hình của $B$. Khi đó $\varphi \smile \psi$ bằng không trên $C_\bullet(A) + C_\bullet(B)$. Phép nhúng $C_\bullet(A) + C_\bullet(B)$ vào $C_\bullet(A \cup B)$ cảm sinh các đẳng cấu trên đồng điều, theo @prop:exc-small-chains cho phủ mở $\{ A, B \}$ của $A \cup B$. Theo bổ đề năm và @cor:coh-quasi-iso, các đối xích triệt tiêu trên $C_\bullet(A) + C_\bullet(B)$ có đối đồng điều $H^*(X, A \cup B; R)$. Điều này cho tích cup tương đối
$$ H^p(X, A; R) \times H^q(X, B; R) \to H^{p+q}(X, A \cup B; R) . $$ {#eq:cup-relative}
Nó tự nhiên đối với các ánh xạ giữa các bộ ba, và nó khớp với tích tuyệt đối sau các ánh xạ $j^*$ của @thm:coh-cohomology-axioms. Với các phức con $A$ và $B$ của một phức CW, tích @eq:cup-relative cũng tồn tại, vì chúng có các lân cận mở co rút biến dạng lên chúng [@hatcher2002, Section 3.2].

::: check chk:cup-product
1. Cho $\varphi$ và $\psi$ là các đối xích bậc $1$. Hãy viết $(\varphi \smile \psi)(\sigma)$ và $(\psi \smile \varphi)(\sigma)$ cho một đơn hình $2$ chiều $\sigma$, và tìm một $\sigma$ trong $\mathbb{R}^2$ cùng $\varphi$, $\psi$ cho các giá trị khác nhau.
2. Hãy kiểm tra @eq:cup-leibniz cho hai đối xích bậc $0$ trên một đơn hình $1$ chiều.
3. Hãy tính $\varepsilon_n$ với $n = 0, 1, 2, 3, 4$, và kiểm tra $\varepsilon_{p+q} = (-1)^{p q} \varepsilon_p \varepsilon_q$ với $p = q = 1$.
:::
