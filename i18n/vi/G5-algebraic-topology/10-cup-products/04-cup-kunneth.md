---
title: "Công thức Künneth"
source: content/G5-algebraic-topology/10-cup-products/04-cup-kunneth.md
source_hash: "dc9a93c2"
translator: agent
reviewed_by: ""
---

Mục này tìm vành của một tích $X \times Y$ từ các vành của $X$ và $Y$. Công cụ là tích chéo, một tích cup của các lớp được kéo lùi từ hai nhân tử. Khi đối đồng điều của $Y$ tự do, tích chéo cho một đẳng cấu vành. Ứng dụng chính là vành của mặt xuyến $T^n$.

## Tích chéo

Cho $p_1 \colon X \times Y \to X$ và $p_2 \colon X \times Y \to Y$ là các phép chiếu.

::: definition def:cup-cross (Tích chéo) {lean="none: định nghĩa dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Với $a \in H^p(X; R)$ và $b \in H^q(Y; R)$, **tích chéo trong đối đồng điều** là
$$ a \times b = p_1^* a \smile p_2^* b \in H^{p+q}(X \times Y; R) . $$
:::

Tích chéo song tuyến tính trên $R$, nên nó cho một đồng cấu $R$-môđun
$$ \mu \colon H^*(X; R) \otimes_R H^*(Y; R) \to H^*(X \times Y; R) , \qquad a \otimes b \mapsto a \times b . $$ {#eq:cup-cross}
Tích tensor của hai vành giao hoán phân bậc $A$ và $B$ là một vành phân bậc, với $(A \otimes B)^n = \bigoplus_{p+q=n} A^p \otimes B^q$ và phép nhân
$$ (a \otimes b)(c \otimes d) = (-1)^{|b| |c|} \, a c \otimes b d . $$
Dấu này chính là dấu mà @thm:cup-commutative gắn với việc chuyển $b$ qua $c$.

::: proposition prop:cup-cross-ring (Tích chéo là một đồng cấu vành) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Ánh xạ $\mu$ của @eq:cup-cross là một đồng cấu vành phân bậc. Với các lớp $a$, $c$ của $X$ và $b$, $d$ của $Y$, ta có $(a \times b) \smile (c \times d) = (-1)^{|b| |c|} (a \smile c) \times (b \smile d)$.
:::

::: proof
Theo tính kết hợp và @thm:cup-commutative,
$$ p_1^* a \, p_2^* b \, p_1^* c \, p_2^* d = (-1)^{|b| |c|} \, p_1^* a \, p_1^* c \, p_2^* b \, p_2^* d , $$
và tính tự nhiên biến vế phải thành $(-1)^{|b| |c|} p_1^*(a c) \, p_2^*(b d)$. Phần tử đơn vị đi tới $1 \times 1 = 1$.
:::

## Công thức

::: theorem thm:cup-kunneth (Công thức Künneth) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $X$ và $Y$ là các phức CW hữu hạn, và cho $R$ là một vành giao hoán sao cho mỗi $H^k(Y; R)$ là một $R$-môđun tự do có hạng hữu hạn. Khi đó tích chéo @eq:cup-cross là một đẳng cấu vành phân bậc
$$ H^*(X; R) \otimes_R H^*(Y; R) \cong H^*(X \times Y; R) . $$ {#eq:cup-kunneth}
:::

Tên gọi **công thức Künneth** chỉ định lý này cùng các dạng của nó trên $\mathbb{Z}$ có một số hạng xoắn. Giả thiết về $Y$ đúng khi $R$ là một trường, và đúng trên $\mathbb{Z}$ khi đồng điều của $Y$ tự do, theo @prop:coh-free-case. Chứng minh tách các đối xích của $Y$ thành đối đồng điều và các phần không có đối đồng điều. Việc này cần một bổ đề về các phức đối xích gồm các $R$-môđun, mà tích tensor của chúng là $(A \otimes_R B)^n = \bigoplus_{p+q=n} A^p \otimes_R B^q$ với
$$ \delta (a \otimes b) = \delta a \otimes b + (-1)^{|a|} \, a \otimes \delta b . $$ {#eq:cup-tensor-delta}

::: lemma lem:cup-split (Tách riêng đối đồng điều) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $A$ và $B$ là các phức đối xích gồm các $R$-môđun tự do hữu hạn sinh, với $B^k = 0$ khi $k < 0$ và $k > N$. Nếu mỗi $H^k(B)$ tự do, thì $[a] \otimes [b] \mapsto [a \otimes b]$ là một đẳng cấu $H(A) \otimes_R H(B) \to H(A \otimes_R B)$.
:::

::: proof
Cho $Z^k \subseteq B^k$ là các đối chu trình và $I^k = \delta B^{k-1}$ là các đối biên. Ta gọi một môđun là tốt nếu nó là một hạng tử trực tiếp của một môđun tự do hữu hạn sinh. Một ánh xạ lên một môđun tốt có một nhát cắt, nên dãy chẻ ra. Ta chứng tỏ bằng quy nạp lùi theo $k$ rằng $I^k$ tốt. Trước hết $I^{N+1} = 0$. Nếu $I^{k+1}$ tốt, thì $0 \to Z^k \to B^k \xrightarrow{\delta} I^{k+1} \to 0$ chẻ ra, nên $Z^k$ tốt. Vì $H^k(B)$ tự do, $0 \to I^k \to Z^k \to H^k(B) \to 0$ chẻ ra, nên $I^k$ tốt.

Các phép chẻ cho $B^k = H'^k \oplus I^k \oplus J^k$, trong đó $H'^k \cong H^k(B)$ nằm trong $Z^k$, và $\delta$ ánh xạ $J^k$ lên $I^{k+1}$ với hạt nhân bằng không. Vậy $B$ là tổng trực tiếp của phức $H'$, với $\delta = 0$, và các phức $E_k = (J^k \xrightarrow{\delta} I^{k+1})$. Khi đó $A \otimes B$ là tổng trực tiếp của $A \otimes H'$ và các $A \otimes E_k$.

Mỗi $A \otimes E_k$ không có đối đồng điều. Viết $x'$ cho $\delta x \in I^{k+1}$, trong đó $x \in J^k$, và đặt $h(a \otimes x') = (-1)^{|a|} a \otimes x$ và $h(a \otimes x) = 0$. Kiểm tra bằng @eq:cup-tensor-delta cho $\delta h + h \delta = 1$, nên mỗi đối chu trình $z$ là $\delta (h z)$. Môđun $H'^k$ tự do và $\delta = 0$ trên nó, nên $A \otimes H'$ là tổng trực tiếp của các bản sao của $A$ với bậc được dịch chuyển. Vậy $H(A \otimes H') = H(A) \otimes H'$. Phép nhúng $H' \to B$ cảm sinh $H' \cong H(B)$, và bổ đề được chứng minh.
:::

::: proof (Chứng minh @thm:cup-kunneth)
Chứng minh gồm ba bước.

1. *Các ô.* Tích $X \times Y$ là một phức CW với các ô $e \times f$, với các ô $e$ của $X$ và $f$ của $Y$ [@hatcher2002, Theorem A.6]. Với các hướng thích hợp, biên tế bào của nó là $d(e \times f) = d e \times f + (-1)^{|e|} e \times d f$ [@hatcher2002, Section 3.B]. Vậy $e \times f \mapsto e \otimes f$ là một đẳng cấu phức xích $C^{\mathrm{CW}}_\bullet(X \times Y) \cong C^{\mathrm{CW}}_\bullet(X) \otimes C^{\mathrm{CW}}_\bullet(Y)$.
2. *Đối ngẫu.* Các nhóm tự do có hạng hữu hạn, nên đối ngẫu của một tích tensor là tích tensor của các đối ngẫu. Phần tử cơ sở đối ngẫu $(e \times f)^*$ đi tới $e^* \otimes f^*$, và các đối biên khớp với @eq:cup-tensor-delta. Điều này cho $C^\bullet_{\mathrm{CW}}(X \times Y; R) \cong A \otimes_R B$, với $A = C^\bullet_{\mathrm{CW}}(X; R)$ và $B = C^\bullet_{\mathrm{CW}}(Y; R)$.
3. *Đối đồng điều.* Theo phần 2 của @prop:coh-cellular, $H(A) \cong H^*(X; R)$ và $H(B) \cong H^*(Y; R)$, vốn tự do. Theo @lem:cup-split, $[a] \otimes [b] \mapsto [a \otimes b]$ là một đẳng cấu $H(A) \otimes_R H(B) \to H^*(X \times Y; R)$.

Đẳng cấu của phần 2 trong @prop:coh-cellular không tự nhiên, nên các bước trên cho một đẳng cấu nhóm nhưng không chứng tỏ rằng nó là $\mu$. Việc chính $\mu$ là song ánh là [@hatcher2002, Theorem 3.15]. Chứng minh của nó xem hai vế như các lý thuyết đối đồng điều theo $X$, với $\mu$ là một ánh xạ tự nhiên giữa chúng, và tiến hành bằng quy nạp theo các ô. Theo @prop:cup-cross-ring, $\mu$ bảo toàn tích.
:::

Trên $\mathbb{Z}$, không cần giả thiết nào về $Y$, có một dãy khớp, tự nhiên theo $X$ và $Y$,
$$ 0 \to \bigoplus_{i+j=n} H^i(X) \otimes H^j(Y) \xrightarrow{\mu} H^n(X \times Y) \to \bigoplus_{i+j=n+1} \operatorname{Tor}(H^i(X), H^j(Y)) \to 0 $$ {#eq:cup-kunneth-tor}
với các phức CW hữu hạn $X$ và $Y$ [@hatcher2002, Section 3.B]. Dãy này chẻ ra, nhưng phép chẻ không tự nhiên. Số hạng chứa $\operatorname{Tor}$ của @def:coh-tor đóng vai trò giống như vai trò của nó trong định lý hệ số phổ dụng. Với $X = Y = \mathbb{R}P^2$, nó cho $H^3(X \times Y) \cong \operatorname{Tor}(\mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2$, một lớp không phải là tích chéo.

## Mặt xuyến n chiều

Cho $T^n = S^1 \times \cdots \times S^1$, với các phép chiếu $p_i \colon T^n \to S^1$. Cho $u \in H^1(S^1)$ là phần tử sinh đối ngẫu với vòng của đường tròn, và đặt $\alpha_i = p_i^* u$. Với một tập con $S = \{ i_1 < \cdots < i_k \}$ của $\{ 1, \ldots, n \}$, viết $\alpha_S = \alpha_{i_1} \cdots \alpha_{i_k}$, với $\alpha_\emptyset = 1$.

::: proposition prop:cup-tn (Vành của mặt xuyến) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Các lớp $\alpha_S$ với $|S| = k$ lập thành một cơ sở của $H^k(T^n)$, và
$$ \alpha_i \alpha_j = - \alpha_j \alpha_i , \qquad \alpha_i^2 = 0 . $$
Vậy $H^*(T^n)$ là đại số ngoài $\Lambda_{\mathbb{Z}}[\alpha_1, \ldots, \alpha_n]$, và $H^k(T^n) \cong \mathbb{Z}^{\binom{n}{k}}$.
:::

::: proof
Các hệ thức đúng trong mọi vành giao hoán phân bậc với các phần tử bậc $1$, trừ $\alpha_i^2 = 0$, vốn là $p_i^*(u^2) = 0$ vì $H^2(S^1) = 0$. Với cơ sở, ta dùng quy nạp theo $n$; trường hợp $n = 1$ là đường tròn. Viết $T^n = T^{n-1} \times S^1$, và cho $q \colon T^n \to T^{n-1}$ là phép chiếu. Vành $H^*(S^1)$ tự do với cơ sở $1$, $u$. Theo @thm:cup-kunneth, mỗi lớp của $T^n$ được viết duy nhất dưới dạng $x \times 1 + y \times u$ với $x, y \in H^*(T^{n-1})$. Bây giờ $x \times 1 = q^* x$ và $1 \times u = \alpha_n$. Các lớp $q^* \alpha_S$ là các $\alpha_S$ với $S \subseteq \{ 1, \ldots, n - 1 \}$, vì $p_i \circ q$ là phép chiếu thứ $i$. Vậy cơ sở gồm các $\alpha_S$ và $\alpha_S \alpha_n = \alpha_{S \cup \{ n \}}$, tức là tất cả các $\alpha_S$.
:::

Với $n = 2$, đây lại là @prop:cup-torus, với $\alpha_1 \alpha_2$ là phần tử sinh của $H^2(T^2)$. Vành này là đại số ngoài của @def:wedge-exterior-algebra được xây dựng trên $\mathbb{Z}$ thay cho một trường: cơ sở $e_S$ của $\Lambda V$ và các dấu của phần 4 trong @prop:wedge-product-rules khớp với các $\alpha_S$. Cùng chứng minh đó với hệ số trong một vành $R$ cho $H^*(T^n; R) = \Lambda_R[\alpha_1, \ldots, \alpha_n]$.

::: check chk:cup-kunneth
1. Hãy dùng @thm:cup-kunneth để tìm $H^*(S^2 \times S^4)$ cùng các tích của nó, và so sánh nó với $H^*(S^6)$.
2. Trong $H^*(T^3)$, hãy tính $(\alpha_1 + \alpha_2)(\alpha_2 + \alpha_3)(\alpha_1 + \alpha_3)$.
3. Hãy tìm $H^*(\mathbb{R}P^2 \times \mathbb{R}P^2; \mathbb{Z}/2)$ như một không gian vectơ ở mỗi bậc.
:::
