---
title: "Đối đồng điều"
source: content/G5-algebraic-topology/09-cohomology/04-coh-cohomology.md
source_hash: "5e70cbdb"
translator: agent
reviewed_by: ""
---

Mục này đặt các đối xích của Mục 9.1 lên các xích kỳ dị của một không gian. Mỗi công cụ của Chương 6 và 7 nhận một dạng đối ngẫu qua $\operatorname{Hom}(\cdot, G)$.

## Phức đối xích

::: definition def:coh-cochain (Phức đối xích)
Một **phức đối xích các nhóm abel** $C$ là một họ các nhóm abel $C^n$, mỗi nhóm cho một $n \in \mathbb{Z}$, cùng các đồng cấu $\delta^n \colon C^n \to C^{n+1}$ sao cho $\delta^{n+1} \circ \delta^n = 0$ với mọi $n$. Các phần tử của $Z^n(C) = \ker \delta^n$ là các đối chu trình bậc $n$, và các phần tử của $B^n(C) = \operatorname{im} \delta^{n-1}$ là các đối biên bậc $n$. Ta gọi **nhóm đối đồng điều** bậc $n$ là thương
$$ H^n(C) = Z^n(C) / B^n(C) . $$ {#eq:coh-cohomology}
:::

::: lean def:coh-cochain
:::

Đây là một phức xích (@def:shom-chain-complex) với các bậc được nâng lên, nên phần đại số của Chương 6 và 7 vẫn đúng. Một *ánh xạ đối xích* $f \colon C \to C'$ là một họ các ánh xạ $f^n \colon C^n \to C'^n$ với $\delta f = f \delta$, và nó cảm sinh các ánh xạ $f^* \colon H^n(C) \to H^n(C')$. Một *đồng luân đối xích* giữa hai ánh xạ đối xích $f$ và $g$ là một họ các ánh xạ $s \colon C^n \to C'^{n-1}$ với $\delta s + s \delta = f - g$. Như với xích (@prop:shom-chain-homotopy), các ánh xạ đối xích đồng luân với nhau cảm sinh cùng các ánh xạ trên đối đồng điều. Một dãy khớp ngắn $0 \to A \to B \to C \to 0$ của các phức đối xích cho một dãy khớp dài
$$ \cdots \to H^n(A) \to H^n(B) \to H^n(C) \xrightarrow{\delta} H^{n+1}(A) \to H^{n+1}(B) \to \cdots $$ {#eq:coh-long-exact}
theo @thm:exc-long-exact, và dãy này tự nhiên. Ánh xạ nối gửi lớp của một đối chu trình $c \in C^n$ tới lớp của phần tử của $A^{n+1}$ có ảnh là $\delta b$, trong đó $b \in B^n$ có ảnh là $c$.

Nguồn chính của các phức đối xích là đối ngẫu của một phức xích. Cho $C$ là một phức xích và $G$ là một nhóm abel. Đặt
$$ \operatorname{Hom}(C, G)^n = \operatorname{Hom}(C_n, G) , \qquad \delta \varphi = \varphi \circ \partial_{n+1} . $$ {#eq:coh-dual}
Khi đó $\delta \delta \varphi = \varphi \circ \partial \circ \partial = 0$, nên đây là một phức đối xích. Ta viết $H^n(C; G)$ cho đối đồng điều của nó. Một ánh xạ xích $f \colon C \to C'$ cho một ánh xạ đối xích $f^\sharp \colon \operatorname{Hom}(C', G) \to \operatorname{Hom}(C, G)$ với $f^\sharp \varphi = \varphi \circ f$.

::: lemma lem:coh-dual (Đối ngẫu của ánh xạ xích và của dãy) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $G$ là một nhóm abel.

1. Nếu $s$ là một đồng luân xích giữa các ánh xạ xích $f, g \colon C \to C'$, thì $s^\sharp$, với $s^\sharp \varphi = \varphi \circ s$, là một đồng luân đối xích giữa $f^\sharp$ và $g^\sharp$. Vậy một tương đương đồng luân xích $f$ cảm sinh các đẳng cấu $f^* \colon H^n(C'; G) \to H^n(C; G)$.
2. Cho $0 \to A \xrightarrow{i} B \xrightarrow{j} C \to 0$ là một dãy khớp ngắn các phức xích, và cho mỗi $C_n$ là tự do. Khi đó $0 \to \operatorname{Hom}(C, G) \xrightarrow{j^\sharp} \operatorname{Hom}(B, G) \xrightarrow{i^\sharp} \operatorname{Hom}(A, G) \to 0$ là một dãy khớp ngắn các phức đối xích.
:::

::: proof
1. Từ $\partial s + s \partial = f - g$ ta được, với $\varphi \in \operatorname{Hom}(C'_n, G)$,
$$ (\delta s^\sharp + s^\sharp \delta) \varphi = \varphi \circ s \circ \partial + \varphi \circ \partial \circ s = \varphi \circ (f - g) = f^\sharp \varphi - g^\sharp \varphi . $$
Nếu $g f$ và $f g$ đồng luân với các ánh xạ đồng nhất, thì $f^\sharp g^\sharp$ và $g^\sharp f^\sharp$ đồng luân đối xích với các ánh xạ đồng nhất. Vậy $f^*$ và $g^*$ là các đẳng cấu nghịch đảo của nhau.
2. Vì $C_n$ là tự do, dãy $0 \to A_n \to B_n \to C_n \to 0$ chẻ ra (@prop:modh-free-splits). Vậy $B_n \cong A_n \oplus C_n$, với $i$ và $j$ là phép nhúng và phép chiếu. Qua $\operatorname{Hom}(A_n \oplus C_n, G) \cong \operatorname{Hom}(A_n, G) \oplus \operatorname{Hom}(C_n, G)$, các ánh xạ $j^\sharp$ và $i^\sharp$ là phép nhúng và phép chiếu, nên dãy đối ngẫu là khớp. Các ánh xạ $j^\sharp$ và $i^\sharp$ giao hoán với $\delta$, vì $i$ và $j$ giao hoán với $\partial$.
:::

## Đối đồng điều kỳ dị

::: definition def:coh-cohomology (Đối đồng điều kỳ dị) {lean="none: Mathlib có đồng điều kỳ dị, nhưng không có đối đồng điều kỳ dị"}
Cho $X$ là một không gian, $A \subseteq X$ là một không gian con và $G$ là một nhóm abel. Nhóm các đối xích kỳ dị bậc $n$ là $C^n(X; G) = \operatorname{Hom}(C_n(X), G)$, tức nhóm các hàm từ các đơn hình kỳ dị $n$ chiều của $X$ vào $G$. Ta gọi **đối đồng điều kỳ dị** của $X$ với hệ số trong $G$ là
$$ H^n(X; G) = H^n(\operatorname{Hom}(C_\bullet(X), G)) . $$
Với $C^n(X, A; G) = \operatorname{Hom}(C_n(X, A), G)$, nhóm tương đối là $H^n(X, A; G)$. Ta viết $H^n(X) = H^n(X; \mathbb{Z})$.
:::

Một đối xích của $C^n(X, A; G)$ là một đối xích trên $X$ triệt tiêu trên các đơn hình của $A$, vì $C_n(X, A)$ là tự do trên các đơn hình của $X$ không nằm trong $A$. Một ánh xạ $f \colon X \to Y$ cho ánh xạ đối xích $f^\sharp \varphi = \varphi \circ f_\sharp$ và các ánh xạ $f^* \colon H^n(Y; G) \to H^n(X; G)$. Ở đây $(g f)^* = f^* g^*$. Ở bậc $0$ một đối xích là một hàm từ các điểm của $X$ vào $G$, và $H^0(X; G)$ là nhóm các hàm từ tập các thành phần liên thông đường của $X$ vào $G$ (@exr:coh-h0).

::: theorem thm:coh-cohomology-axioms (Các tính chất của đối đồng điều kỳ dị) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $G$ là một nhóm abel.

1. *Đồng luân.* Nếu $f, g \colon X \to Y$ đồng luân với nhau, thì $f^* = g^* \colon H^n(Y; G) \to H^n(X; G)$.
2. *Cặp.* Với $A \subseteq X$ cùng các phép nhúng $i \colon A \to X$ và $j \colon (X, \emptyset) \to (X, A)$, có một dãy khớp dài, tự nhiên theo các ánh xạ giữa các cặp,
$$ \cdots \to H^n(X, A; G) \xrightarrow{j^*} H^n(X; G) \xrightarrow{i^*} H^n(A; G) \xrightarrow{\delta} H^{n+1}(X, A; G) \to \cdots . $$
3. *Cắt bỏ.* Nếu $Z \subseteq A \subseteq X$ và bao đóng của $Z$ nằm trong phần trong của $A$, thì phép nhúng cảm sinh các đẳng cấu $H^n(X, A; G) \to H^n(X \setminus Z, A \setminus Z; G)$.
4. *Mayer-Vietoris.* Nếu $A, B \subseteq X$ và phần trong của chúng phủ $X$, thì có một dãy khớp dài
$$ \cdots \to H^n(X; G) \to H^n(A; G) \oplus H^n(B; G) \to H^n(A \cap B; G) \xrightarrow{\delta} H^{n+1}(X; G) \to \cdots . $$
5. *Điểm.* Với một không gian một điểm $P$, $H^0(P; G) \cong G$ và $H^n(P; G) = 0$ với $n \ne 0$.
:::

::: proof
1. Một đồng luân từ $f$ tới $g$ cho một đồng luân xích $P$ từ $f_\sharp$ tới $g_\sharp$ theo @prop:shom-prism. Theo phần 1 của @lem:coh-dual, $f^\sharp$ và $g^\sharp$ đồng luân đối xích, nên $f^* = g^*$.
2. Dãy $0 \to C_\bullet(A) \to C_\bullet(X) \to C_\bullet(X, A) \to 0$ là khớp, và $C_n(X, A)$ là tự do. Theo phần 2 của @lem:coh-dual, đối ngẫu của nó là một dãy khớp ngắn các phức đối xích. Dãy khớp dài @eq:coh-long-exact của nó là dãy của cặp. Tính tự nhiên đến từ tính tự nhiên trong @thm:exc-long-exact.
3. Cho $B = X \setminus Z$ và $\mathcal{U} = \{ A, B \}$. Phần trong của $A$ và $B$ phủ $X$. Cho $C^{\mathcal{U}}_\bullet(X)$ là các xích là tổng của các đơn hình nằm trong $A$ hoặc trong $B$. Các ánh xạ của @prop:exc-small-chains gửi các xích của $A$ vào các xích của $A$, nên chúng chuyển xuống các thương theo các xích của $A$. Do đó $\iota \colon C^{\mathcal{U}}_\bullet(X) / C_\bullet(A) \to C_\bullet(X, A)$ là một tương đương đồng luân xích. Ngoài ra $C^{\mathcal{U}}_n(X) / C_n(A) \cong C_n(B) / C_n(A \cap B)$, vì cả hai đều tự do trên các đơn hình của $B$ không nằm trong $A$. Đẳng cấu này giao hoán với $\partial$. Vậy phép nhúng $C_\bullet(B, A \cap B) \to C_\bullet(X, A)$ là một tương đương đồng luân xích. Theo phần 1 của @lem:coh-dual nó cảm sinh các đẳng cấu trên $H^n(\cdot; G)$.
4. Dãy $0 \to C_\bullet(A \cap B) \to C_\bullet(A) \oplus C_\bullet(B) \to C^{\mathcal{U}}_\bullet(X) \to 0$ trong chứng minh của @thm:exc-mayer-vietoris là khớp, với $x \mapsto (x, -x)$ và $(y, z) \mapsto y + z$. Nhóm $C^{\mathcal{U}}_n(X)$ là tự do trên các đơn hình nằm trong $A$ hoặc trong $B$. Theo phần 2 của @lem:coh-dual dãy đối ngẫu là khớp, và @eq:coh-long-exact cho một dãy khớp dài. Các số hạng đầu của nó là $H^n(\operatorname{Hom}(C^{\mathcal{U}}_\bullet(X), G))$. Phép nhúng $\iota$ là một tương đương đồng luân xích theo @prop:exc-small-chains, nên phần 1 của @lem:coh-dual đồng nhất các nhóm này với $H^n(X; G)$.
5. Trong chứng minh của @thm:shom-point, $C_n(P) = \mathbb{Z} \sigma_n$, và $\partial \sigma_n$ bằng $\sigma_{n-1}$ với $n \ge 2$ chẵn và bằng $0$ với $n$ lẻ. Với $\operatorname{Hom}(\mathbb{Z} \sigma_n, G) = G$, phức đối ngẫu là $G \xrightarrow{0} G \xrightarrow{1} G \xrightarrow{0} G \xrightarrow{1} \cdots$, có đối đồng điều $G$ ở bậc $0$ và $0$ ở các bậc khác.
:::

Các tương đương đồng luân cảm sinh các đẳng cấu trên đối đồng điều, và một không gian co rút được có đối đồng điều của một điểm. Với các mặt cầu, đối ngẫu của phép quy nạp trong @thm:exc-spheres cho
$$ H^n(S^k; G) \cong G \quad \text{for } n = 0, k , \qquad H^n(S^k; G) = 0 \quad \text{otherwise} , $$ {#eq:coh-spheres}
với $k \ge 1$.

## Đối đồng điều đơn hình và đối đồng điều tế bào

Với một phức Delta $X$, các xích đơn hình $C^\Delta_\bullet(X)$ là tự do trên các đơn hình của $X$. Đối ngẫu của chúng cho đối đồng điều đơn hình $H^n_\Delta(X; G)$. Với một phức hữu hạn, ma trận của $\delta^n$ là ma trận chuyển vị của ma trận của $\partial_{n+1}$ (@alg:coh-coboundary).

Với một phức CW $X$, Chương 8 dựng phức xích tế bào $C^{\mathrm{CW}}_\bullet(X)$ (@def:cell-cellular-complex). Nó tự do trên các ô $n$ chiều, và đối ngẫu của nó cho đối đồng điều tế bào $H^n_{\mathrm{CW}}(X; G)$.

::: proposition prop:coh-cellular (Đối đồng điều đơn hình và đối đồng điều tế bào) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $G$ là một nhóm abel.

1. Với một phức Delta $X$, ánh xạ $\theta$ của @thm:shom-simplicial-singular cảm sinh các đẳng cấu $\theta^* \colon H^n(|X|; G) \to H^n_\Delta(X; G)$.
2. Với một phức CW $X$, $H^n_{\mathrm{CW}}(X; G) \cong H^n(X; G)$ với mọi $n$. Đẳng cấu này không tự nhiên theo cách dựng ở đây, vì nó đến từ một phép chẻ không tự nhiên.
:::

::: proof
1. Ánh xạ $\theta \colon C^\Delta_\bullet(X) \to C_\bullet(|X|)$ là một ánh xạ xích giữa các phức xích tự do, và nó cảm sinh các đẳng cấu trên đồng điều theo @thm:shom-simplicial-singular. Theo @cor:coh-quasi-iso của Mục 9.5 nó cảm sinh các đẳng cấu trên đối đồng điều với hệ số trong $G$. Chứng minh đó chỉ dùng đại số.
2. Theo @thm:cell-cellular-singular, $H_n(C^{\mathrm{CW}}_\bullet(X)) \cong H_n(X)$ với mọi $n$. Cả $C^{\mathrm{CW}}_\bullet(X)$ và $C_\bullet(X)$ đều tự do. Theo @thm:coh-uct, đối đồng điều của một phức xích tự do được xác định, sai khác đẳng cấu, bởi các nhóm đồng điều của nó. Vậy các nhóm đối đồng điều trùng nhau.
:::

## Mặt phẳng xạ ảnh

Lấy phức Delta của $\mathbb{R}P^2$ với các biên @eq:coh-rp2-boundary. Viết $v^*, w^*, a^*, \ldots$ cho cơ sở đối ngẫu: $a^*$ bằng $1$ trên $a$ và $0$ trên các cạnh khác. Đối ngẫu của $\partial \sigma = b - a + c$ và $\partial \tau = a - b + c$ cho
$$ \delta a^* = - \sigma^* + \tau^* , \qquad \delta b^* = \sigma^* - \tau^* , \qquad \delta c^* = \sigma^* + \tau^* , $$ {#eq:coh-rp2-delta}
và $\delta v^* = - a^* - b^*$, $\delta w^* = a^* + b^*$.

* *Bậc $0$.* Các đối chu trình là các bội của $v^* + w^*$, tức các hàm hằng. Vậy $H^0(\mathbb{R}P^2) \cong \mathbb{Z}$.
* *Bậc $1$.* Đối xích $x a^* + y b^* + z c^*$ có đối biên $(-x + y + z) \sigma^* + (x - y + z) \tau^*$. Nó là một đối chu trình khi $z = x - y$ và $z = y - x$, tức khi $z = 0$ và $x = y$. Các đối chu trình là các bội của $a^* + b^* = \delta w^*$, nên $H^1(\mathbb{R}P^2) = 0$.
* *Bậc $2$.* Các đối biên được sinh bởi $\tau^* - \sigma^*$ và $\sigma^* + \tau^*$. Chúng chứa $2 \sigma^*$, và ma trận với hai hàng này có định thức $-2$. Vậy $H^2(\mathbb{R}P^2) \cong \mathbb{Z}/2$, sinh bởi lớp của $\sigma^*$.

Modulo $2$ cả ba cạnh đều có đối biên $\sigma^* + \tau^*$, và $\delta v^* = \delta w^* = a^* + b^*$. Vậy $a^* + c^*$ là một đối chu trình không phải là đối biên, và $H^n(\mathbb{R}P^2; \mathbb{Z}/2) \cong \mathbb{Z}/2$ với $n = 0, 1, 2$.

Vậy các nhóm nguyên là $\mathbb{Z}, 0, \mathbb{Z}/2$ (@fig:coh-rp2-cells), trong khi các nhóm đồng điều là $\mathbb{Z}, \mathbb{Z}/2, 0$ (@prop:shom-rp2). Với hệ số $\mathbb{Z}/2$ các nhóm trùng với đồng điều của @prop:coh-rp2. Mục 9.5 giải thích cả hai sự kiện.

::: figure fig:coh-rp2-cells {fig=g5-coh-rp2-cells width=0.9}
Phức Delta của $\mathbb{R}P^2$, một hình vuông với các cạnh $a$, $b$, $c$ và các tam giác $\sigma$ và $\tau$. (a) Hệ số nguyên: đối biên của $c^*$ là $\sigma^* + \tau^*$, và các đối biên của các cạnh cho $2 \sigma^*$, nên $\sigma^*$ có cấp $2$ trong $H^2$. (b) Hệ số trong $\mathbb{Z}/2$: đối chu trình $a^* + c^*$ không phải là đối biên, và nó sinh ra $H^1$.
:::

::: check chk:coh-cohomology
1. Hãy tính $H^n(S^1)$ từ phức Delta có một đỉnh và một cạnh.
2. Cho $X$ là một không gian có hai thành phần liên thông đường. $H^0(X; \mathbb{Z}/3)$ là gì?
3. Trong @eq:coh-rp2-delta, $a^* + c^*$ có phải là một đối chu trình với hệ số nguyên không? Nó có phải là một đối chu trình với hệ số trong $\mathbb{Z}/2$ không?
:::
