---
title: "Các mở rộng dài hơn"
source: content/A10-homological-algebra/05-ext-tor/05-exto-yoneda.md
source_hash: "1488ed4e"
translator: agent
reviewed_by: ""
---

## Các mở rộng có độ dài n

Một phần tử của $\operatorname{Ext}^2$ mô tả điều gì? Câu trả lời của Yoneda là một dãy khớp dài hơn [@yoneda1954].

::: definition def:exto-yoneda (Mở rộng Yoneda) {lean="none: Mathlib không có các mở rộng Yoneda độ dài n"}
Cho $n \geq 1$. Một **mở rộng Yoneda** có độ dài $n$ của $A$ bởi $B$ là một dãy khớp
$$ X\colon \quad 0 \to B \to X_{n-1} \to \cdots \to X_1 \to X_0 \to A \to 0 . $$ {#eq:exto-yoneda}
Một cấu xạ $X \to X'$ là một cấu xạ của các phức và là đồng nhất trên $A$ và $B$. Hai mở rộng có độ dài $n$ *tương đương* khi một chuỗi các cấu xạ, theo các chiều bất kỳ, nối chúng.
:::

Với $n \geq 2$ các số hạng ở trong có thể khác nhau dù có một cấu xạ. Vậy ta cần các chuỗi.

Cắt $X$ thành các dãy khớp ngắn $0 \to K_{j+1} \to X_j \to K_j \to 0$ với $0 \leq j < n$, trong đó $K_0 = A$ và $K_n = B$. Mỗi dãy có một cấu xạ nối $\operatorname{Ext}^j(A, K_j) \to \operatorname{Ext}^{j+1}(A, K_{j+1})$. *Lớp* $c(X) \in \operatorname{Ext}^n(A, B)$ là ảnh của $1_A$ qua cả $n$ cấu xạ đó. Với $n = 1$ đây là @def:exto-class.

::: lemma lem:exto-yoneda-class (Lớp của một mở rộng dài hơn) {lean="none: phát biểu dùng các mở rộng Yoneda độ dài n, mà Mathlib không có"}
Cho $P \to A$ là một giải thức xạ ảnh, và cho $\varphi\colon P \to X$ gồm các $\varphi_j\colon P_j \to X_j$ với $j < n$ và $\varphi_n\colon P_n \to B$, giao hoán với các vi phân và với các ánh xạ đến $A$. Khi đó $c(X) = \varepsilon_n[\varphi_n]$ với $\varepsilon_n = (-1)^{n(n+1)/2}$.
:::

::: proof
Một $\varphi$ như vậy tồn tại theo @thm:resl-comparison. Cho $\bar\varphi_j\colon P_j \to K_j$ là hợp thành của $\varphi_j$ với $X_j \to K_j$. Khi đó $\bar\varphi_0 = \varepsilon$ và $\bar\varphi_n = \varphi_n$. Đối chu trình $\bar\varphi_j \in \operatorname{Hom}^j(P, K_j)$ nâng lên thành $\varphi_j \in \operatorname{Hom}^j(P, X_j)$, và $d(\varphi_j) = (-1)^{j+1}\varphi_jd = (-1)^{j+1}\bar\varphi_{j+1}$. Vậy cấu xạ nối gửi $[\bar\varphi_j]$ đến $(-1)^{j+1}[\bar\varphi_{j+1}]$. Tích của các dấu với $j = 0, \dots, n - 1$ là $\varepsilon_n$.
:::

::: theorem thm:exto-yoneda (Yoneda) {lean="none: phát biểu dùng các mở rộng Yoneda độ dài n, mà Mathlib không có"}
Với $n \geq 1$ ánh xạ $X \mapsto c(X)$ là một song ánh từ các lớp tương đương của các mở rộng có độ dài $n$ của $A$ bởi $B$ đến $\operatorname{Ext}^n(A, B)$.
:::

::: proof
Một cấu xạ $X \to X'$ đưa các dãy của các $K_j$ đến các dãy của các $K'_j$. Vậy $c(X) = c(X')$ theo tính tự nhiên.

*Toàn ánh.* Cho $h\colon P_n \to B$ thỏa mãn $hd_{n+1} = 0$. Cho $K = \operatorname{im} d_n \subseteq P_{n-1}$ và $h = \bar hd_n$ với $\bar h\colon K \to B$. Như trong @eq:exto-pushout đặt $S = (B \oplus P_{n-1})/\{(\bar hk, -k) : k \in K\}$, và cho $X(h)$ là
$$ 0 \to B \to S \to P_{n-2} \to \cdots \to P_0 \to A \to 0 . $$ {#eq:exto-xh}
Ở đây $S \to P_{n-2}$ là $[b, x] \mapsto d_{n-1}x$, hoặc $\varepsilon x$ đến $A$ nếu $n = 1$. Dãy này là khớp vì cùng các lý do. Các đồng nhất của các $P_j$ với $j \leq n - 2$, ánh xạ $x \mapsto [0, x]$ và $h$ lập thành một cấu xạ nâng, nên $c(X(h)) = \varepsilon_n[h]$.

*Đơn ánh.* Trước hết, cho $X$ là một mở rộng bất kỳ có độ dài $n$, với một cấu xạ nâng $\varphi$ và $h = \varphi_n$. Các ánh xạ $\varphi_j$ với $j \leq n - 2$ và ánh xạ $S \to X_{n-1}$, $[b, x] \mapsto b + \varphi_{n-1}x$, lập thành một cấu xạ $X(h) \to X$. Nó được định nghĩa tốt, vì $\varphi_{n-1}$ là $\bar h$ trên $K$. Vậy $X$ tương đương với $X(h)$.

Bây giờ cho $c(X) = c(X')$. Khi đó $h' - h = gd_n$ với $g\colon P_{n-1} \to B$ nào đó. Ánh xạ $[b, x] \mapsto [b - gx, x]$ gửi $(\bar hk, -k)$ đến $[\bar hk + gk, -k] = [\bar h'k, -k] = 0$. Vậy nó cho một cấu xạ $X(h) \to X(h')$ là đồng nhất trên $B$ và trên mọi $P_j$. Do đó $X$, $X(h)$, $X(h')$ và $X'$ tương đương.
:::

Vậy các lớp mở rộng có độ dài $n$, khi chúng lập thành một tập, có thể dùng làm định nghĩa của $\operatorname{Ext}^n$ trong một phạm trù abel không có vật xạ ảnh và không có vật nội xạ nào.

## Dãy ghép và tích

Một mở rộng $X$ có độ dài $p$ của $A$ bởi $B$ và một mở rộng $Y$ có độ dài $q$ của $B$ bởi $C$ gặp nhau tại $B$. *Dãy ghép* $Y \circ X$ là
$$ 0 \to C \to Y_{q-1} \to \cdots \to Y_0 \to X_{p-1} \to \cdots \to X_0 \to A \to 0 , $$ {#eq:exto-splice}
trong đó $Y_0 \to X_{p-1}$ là hợp thành $Y_0 \to B \to X_{p-1}$ trong @fig:exto-splice. Nó là khớp, và nó có độ dài $p + q$.

::: figure fig:exto-splice {fig=a10-exto-splice width=0.95}
Dãy ghép của hai dãy khớp ngắn. Hợp thành có màu qua $B$ nối chúng thành một dãy khớp với hai số hạng ở trong. Mỗi mở rộng có độ dài $n$ là một dãy ghép của $n$ dãy khớp ngắn.
:::

Các giải thức cho một tích thứ hai. Cho $P \to A$ và $Q \to B$ là các giải thức xạ ảnh. Theo @thm:exto-ext-balance và @cor:resl-complex-projective
$$ \operatorname{Ext}^p(A, B) = \operatorname{Hom}_{\mathsf{K}}(P, B[p]) \cong \operatorname{Hom}_{\mathsf{K}}(P, Q[p]), \qquad \operatorname{Ext}^q(B, C) = \operatorname{Hom}_{\mathsf{K}}(Q, C[q]) . $$ {#eq:exto-product-groups}

::: definition def:exto-yoneda-product (Tích Yoneda) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $\alpha \in \operatorname{Ext}^p(A, B)$ và $\beta \in \operatorname{Ext}^q(B, C)$, với $\tilde\alpha\colon P \to Q[p]$ trên $\alpha$. **Tích Yoneda** $\beta\alpha \in \operatorname{Ext}^{p+q}(A, C)$ là lớp của $\beta[p]\,\tilde\alpha\colon P \to Q[p] \to C[p + q]$.
:::

::: proposition prop:exto-yoneda-product (Các tính chất của tích Yoneda) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
1. Tích là cộng tính theo cả hai nhân tử và kết hợp, và $1_A$ và $1_B$ là trung hòa.
2. Với các mở rộng $X$ của $A$ bởi $B$ và $Y$ của $B$ bởi $C$ ta có $c(Y \circ X) = c(Y)\,c(X)$, không có dấu.
:::

@exr:exto-yoneda-product yêu cầu chứng minh. Vậy $\operatorname{Ext}_R^\ast(A, A) = \bigoplus_n \operatorname{Ext}_R^n(A, A)$ là một vành phân bậc, *đại số Ext* của $A$. Với $p = 0$ hay $q = 0$ tích là ánh xạ $b_\ast$ hay $a^\ast$ của @sec:exto-extensions.

## Hai đại số Ext

::: example ex:exto-algebras (Trường trên hai vành)
Cho $k$ là một trường mà trên đó $x$ tác động như $0$.

1. *Trên $R = k[x]$.* Giải thức $R \xrightarrow{x} R$ cho $\operatorname{Ext}_R^0(k, k) = \operatorname{Ext}_R^1(k, k) = k$, và $0$ ở các bậc cao hơn. Một phần tử sinh $\xi$ của $\operatorname{Ext}_R^1$ là lớp của $0 \to k \to k[x]/(x^2) \to k \to 0$. Ở đây $\xi^2 = 0$, vì $\operatorname{Ext}_R^2(k, k) = 0$. Vậy đại số Ext là $k[\xi]/(\xi^2)$.
2. *Trên $R = k[x]/(x^2)$.* Giải thức của $k$ có $P_n = R$ với mọi ánh xạ là $x$ (@prop:proj-periodic). Vậy $\operatorname{Hom}(P_n, k) = k$ với mọi ánh xạ là $0$, và $\operatorname{Ext}_R^n(k, k) = k$ với mọi $n \geq 0$. Cho $\xi$ là lớp của $0 \to k \to R \to k \to 0$. Dãy ghép của $n$ bản sao là
$$ 0 \to k \to R \xrightarrow{\ x\ } R \to \cdots \xrightarrow{\ x\ } R \to k \to 0 , $$ {#eq:exto-periodic-splice}
với $n$ số hạng $R$. Các đồng nhất của $P_0, \dots, P_{n-1}$ và ánh xạ bổ sung $P_n \to k$ lập thành một cấu xạ nâng. Vậy $\xi^n = \varepsilon_n[P_n \to k] \neq 0$. Đại số Ext là vành đa thức $k[\xi]$.
:::

Vậy mỗi vành trong hai vành cho một đại số Ext trông giống vành kia. Đây là trường hợp đầu tiên của đối ngẫu Koszul. Vành $k[x]/(x^3)$ thì khác (@exr:exto-truncated).

::: check chk:exto-yoneda
1. Cho $X$ là một mở rộng có độ dài $2$ mà ánh xạ $X_1 \to X_0$ của nó là $0$. $X_1$ và $X_0$ là gì, và $c(X)$ là gì?
2. Trên $\mathbb{Z}$ mỗi mở rộng có độ dài $2$ tương đương với $0 \to B \xrightarrow{1} B \xrightarrow{0} A \xrightarrow{1} A \to 0$. Vì sao?
3. Trên $\mathbb{Z}/4$ hãy viết một mở rộng có độ dài $2$ của $\mathbb{Z}/2$ bởi $\mathbb{Z}/2$ có lớp khác $0$.
:::
