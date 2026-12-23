---
title: "Phân thớ đường chỉnh hình"
source: content/G6-riemann-surfaces/05-divisors-line-bundles/04-divl-bundles.md
source_hash: "28f6c399"
translator: agent
reviewed_by: ""
---

Trên một mặt compact, một hàm không thể có không điểm mà không có cực điểm. Một lát cắt của một phân thớ đường thì có thể. Mục này biến một ước thành một phân thớ đường, sao cho các hàm trong $L(D)$ trở thành các lát cắt không có cực điểm.

## Phân thớ đường và lát cắt

G4 đã định nghĩa các phân thớ vectơ thực với các hàm chuyển trơn. Ở đây các thớ là các đường thẳng phức và các hàm chuyển là chỉnh hình.

::: definition def:divl-line-bundle (Phân thớ đường chỉnh hình)
Một **phân thớ đường chỉnh hình** trên một mặt Riemann $X$ là một tập $L$ cùng một ánh xạ $\pi \colon L \to X$ sao cho mỗi thớ $L_p = \pi^{-1}(p)$ là một không gian vectơ phức có số chiều $1$. Ngoài ra, tập đó đi kèm một phủ mở $(U_i)$ của $X$ và các song ánh $\Phi_i \colon \pi^{-1}(U_i) \to U_i \times \mathbb{C}$. Mỗi $\Phi_i$ ánh xạ $L_p$ một cách tuyến tính lên $\{ p \} \times \mathbb{C}$, và
$$ \Phi_i \circ \Phi_j^{-1}(p, v) = (p, g_{ij}(p) \, v) , \qquad p \in U_i \cap U_j , $$ {#eq:divl-transition}
với các hàm chỉnh hình $g_{ij} \colon U_i \cap U_j \to \mathbb{C} \setminus \{ 0 \}$, gọi là các hàm chuyển.
:::

::: lean def:divl-line-bundle
:::

Đây là quy ước của @def:vbd-transition: $g_{ij}$ đi từ tọa độ trên $U_j$ sang tọa độ trên $U_i$ (@fig:divl-transition). Các hàm chuyển thỏa mãn
$$ g_{ii} = 1 , \qquad g_{ij} \, g_{jk} = g_{ik} \quad \text{trên } U_i \cap U_j \cap U_k . $$ {#eq:divl-cocycle}
Ngược lại, các hàm chỉnh hình $g_{ij}$ không có không điểm và thỏa mãn @eq:divl-cocycle xác định một phân thớ đường, bằng cách dán các tập $U_i \times \mathbb{C}$ như trong chứng minh của @thm:vbd-cocycle. Đồng nhất $\mathbb{C} = \mathbb{R}^2$, một phân thớ đường chỉnh hình cũng là một phân thớ vectơ thực trơn hạng $2$.

::: figure fig:divl-transition {fig=g6-divl-transition width=0.85}
Hai tập $U_i$ và $U_j$ của phủ cùng các tích $U_i \times \mathbb{C}$ và $U_j \times \mathbb{C}$ của chúng, được vẽ thành các dải. Trên một điểm $p$ của phần giao, cùng một phần tử của $L_p$ có tọa độ $s_j$ trong dải bên phải và tọa độ $s_i = g_{ij}(p) \, s_j$ trong dải bên trái.
:::

Một lát cắt $s$ của $L$ trên $X$ chọn một phần tử $s(p) \in L_p$ cho mỗi $p$. Trong các tọa độ, nó là một họ các hàm $s_i$ trên $U_i$ với
$$ s_i = g_{ij} \, s_j \quad \text{trên } U_i \cap U_j . $$ {#eq:divl-section}
Lát cắt là chỉnh hình nếu mọi $s_i$ chỉnh hình. Một lát cắt phân hình là một họ các hàm phân hình $s_i$ thỏa mãn @eq:divl-section. Vì $g_{ij}$ không có không điểm và không có cực điểm, cấp $\operatorname{ord}_p s = \operatorname{ord}_p s_i$ không phụ thuộc vào $i$. Nếu $X$ compact và $s$ khác $0$ thì @prop:rsurf-identity chứng tỏ, giống như với các hàm, rằng $s$ có hữu hạn không điểm và cực điểm. Vậy nó có một ước $\operatorname{div} s = \sum_p (\operatorname{ord}_p s) \, p$, và $s$ chỉnh hình đúng khi $\operatorname{div} s \geq 0$.

Hai phân thớ đường là đẳng cấu nếu có một song ánh giữa chúng, tuyến tính trên mỗi thớ và được cho trong các tọa độ bởi các hàm chỉnh hình không có không điểm. Sau khi chuyển sang một phủ chung mịn hơn, điều này nghĩa là có các hàm chỉnh hình $\lambda_i \colon U_i \to \mathbb{C} \setminus \{ 0 \}$ với
$$ g_{ij}' = \lambda_i \, g_{ij} \, \lambda_j^{-1} . $$ {#eq:divl-isomorphic}
Khi đó $s_i' = \lambda_i s_i$ chuyển các lát cắt thành các lát cắt có cùng cấp. Tích tensor $L \otimes M$ có các hàm chuyển $g_{ij} h_{ij}$, tích các hàm chuyển của hai phân thớ, và phân thớ đối ngẫu $L^{-1}$ có các hàm chuyển $1/g_{ij}$. Phân thớ tầm thường $X \times \mathbb{C}$ có $g_{ij} = 1$, và các lát cắt của nó là các hàm. Với phép $\otimes$, các lớp đẳng cấu lập thành một nhóm abel.

## Phân thớ của một ước

Cho $D$ là một ước trên mặt compact $X$. Một phương trình địa phương của $D$ trên một tập mở $U$ là một hàm phân hình $f_U \neq 0$ trên $U$ với $\operatorname{ord}_p f_U = D(p)$ với mỗi $p \in U$. Trên một đĩa bản đồ có tâm tại $p$ không chứa điểm nào khác có $D \neq 0$, hàm $z^{D(p)}$ là một phương trình như vậy. Vậy $X$ có một phủ bởi các tập mở $U_i$ với các phương trình địa phương $f_i$.

::: definition def:divl-bundle-of-divisor (Phân thớ đường O(D)) {lean="none: Mathlib không có phân thớ đường của một ước trên một mặt Riemann"}
**Phân thớ đường của ước** $D$ là phân thớ đường $O(D)$ với các hàm chuyển
$$ g_{ij} = \frac{f_i}{f_j} $$ {#eq:divl-bundle-of-divisor}
trong đó $f_i$ là các phương trình địa phương của $D$ trên các tập $U_i$ của một phủ.
:::

Thương $f_i/f_j$ có cấp $0$ tại mọi điểm của $U_i \cap U_j$, nên nó chỉnh hình và không có không điểm, và @eq:divl-cocycle đúng. Các phương trình địa phương khác trên cùng phủ đó là $f_i' = \lambda_i f_i$ với $\lambda_i$ chỉnh hình không có không điểm, và @eq:divl-isomorphic chứng tỏ phân thớ là như cũ, sai khác một đẳng cấu. Hai phủ có một phủ chung mịn hơn. Vậy lớp của $O(D)$ chỉ phụ thuộc vào $D$. Khi cộng các ước thì các phương trình địa phương nhân với nhau, nên $O(D) \otimes O(E) \cong O(D + E)$ và $O(D)^{-1} \cong O(-D)$.

::: theorem thm:divl-bundle-divisor (Ước và phân thớ của chúng) {lean="none: phát biểu dùng phân thớ đường của một ước, mà Mathlib không có"}
Cho $D$ và $E$ là các ước trên mặt Riemann compact $X$.

1. Ánh xạ gửi một hàm phân hình $f$ tới lát cắt $s_i = f f_i$ là một đẳng cấu tuyến tính. Nó đi từ không gian các hàm phân hình trên $X$ lên không gian các lát cắt phân hình của $O(D)$. Với $f \neq 0$, lát cắt đó có ước $\operatorname{div} f + D$. Vậy các lát cắt chỉnh hình của $O(D)$ tương ứng với $L(D)$.
2. Nếu một phân thớ đường chỉnh hình $L$ trên $X$ có một lát cắt phân hình khác không $s$ thì $L \cong O(\operatorname{div} s)$.
3. Ta có $O(D) \cong O(E)$ khi và chỉ khi $D \sim E$.
:::

::: proof
1. Ta có $f f_i = (f_i/f_j) \, f f_j$, nên các $s_i$ lập thành một lát cắt. Ngược lại, cho $(s_i)$ là một lát cắt phân hình. Khi đó $s_i/f_i = s_j/f_j$ trên $U_i \cap U_j$, nên các thương này tạo thành một hàm phân hình $f$ trên $X$. Tại $p \in U_i$, cấp của $s_i$ là $\operatorname{ord}_p f + D(p)$. Vậy $s$ chỉnh hình đúng khi $\operatorname{div} f + D \geq 0$ hoặc $f = 0$.
2. Cho $s$ có các tọa độ $s_i$. Theo định nghĩa, $s_i$ là một phương trình địa phương của $\operatorname{div} s$ trên $U_i$, và $g_{ij} = s_i/s_j$ theo @eq:divl-section. Đó là các hàm chuyển của $O(\operatorname{div} s)$.
3. Các phân thớ đẳng cấu có cùng các ước của lát cắt phân hình. Theo phần 1, với $O(D)$ đó là các ước $\operatorname{div} f + D$, tức là các ước tương đương với $D$. Vậy $O(D) \cong O(E)$ kéo theo $D \sim E$. Ngược lại, cho $D \sim E$. Khi đó $E$ là ước của một lát cắt của $O(D)$, và $O(D) \cong O(E)$ theo phần 2.
:::

Hàm $f = 1$ cho lát cắt có các tọa độ $f_i$ và có ước $D$. Vậy mỗi ước là ước của một lát cắt, và mỗi ước chính là ước của một lát cắt của phân thớ tầm thường. Mọi phân thớ đường chỉnh hình trên $X$ đều xuất hiện theo cách này:

::: theorem thm:divl-meromorphic-section (Sự tồn tại của lát cắt phân hình) {lean="none: Mathlib không có định lý rằng mỗi phân thớ đường chỉnh hình trên một mặt compact có một lát cắt phân hình"}
Mọi phân thớ đường chỉnh hình trên một mặt Riemann compact đều có một lát cắt phân hình khác $0$.
:::

Ta không chứng minh định lý này. Chứng minh cần nhiều công cụ giải tích hơn những gì cuốn sách đã dựng đến lúc này, và Forster trình bày nó trong Mục 29 của ông [@forster1981]. Cùng với phần 2 của @thm:divl-bundle-divisor, định lý cho thấy $D \mapsto O(D)$ là một đẳng cấu từ $\operatorname{Cl}(X)$ lên nhóm các phân thớ đường trên $X$ sai khác đẳng cấu, với phép $\otimes$. Nhóm đó là nhóm Picard. Ta đánh dấu vài chỗ cần đến định lý này. Các Chương 6 đến 8 chỉ dùng ước và các phân thớ $O(D)$, nên chúng không phụ thuộc vào nó.

## Phân thớ chính tắc

Cho $(U_i, z_i)$ là các bản đồ của một tập bản đồ của $X$. Một vi phân $\omega$ kiểu $(1, 0)$ bằng $s_i \, dz_i$ trên $U_i$, và $s_i = (dz_j/dz_i) \, s_j$ trên các phần giao. **Phân thớ chính tắc** $K_X$ là phân thớ đường với các hàm chuyển
$$ g_{ij} = \frac{dz_j}{dz_i} . $$ {#eq:divl-canonical-bundle}
Chúng chỉnh hình và không có không điểm, và quy tắc dây chuyền chính là quy tắc @eq:divl-cocycle. Thớ của $K_X$ tại $p$ là không gian các đối vectơ kiểu $(1, 0)$ tại $p$.

::: proposition prop:divl-canonical-bundle (Các lát cắt của phân thớ chính tắc) {lean="none: phát biểu dùng phân thớ đường của một ước, mà Mathlib không có"}
Các lát cắt chỉnh hình của $K_X$ là các vi phân chỉnh hình trên $X$, và các lát cắt phân hình là các vi phân phân hình. Nếu $X$ compact và $K = \operatorname{div} \omega$ với một vi phân phân hình khác không $\omega$ thì $K_X \cong O(K)$ và $\dim \Omega(X) = l(K)$.
:::

::: proof
Câu thứ nhất chính là định nghĩa của vi phân chỉnh hình hay phân hình, viết bằng @eq:divl-section. Ước của lát cắt $\omega$ là $\operatorname{div} \omega = K$, nên $K_X \cong O(K)$ theo phần 2 của @thm:divl-bundle-divisor. Theo phần 1, các lát cắt chỉnh hình có số chiều $l(K)$. Trực tiếp hơn, $f \mapsto f \omega$ là một đẳng cấu $L(K) \to \Omega(X)$.
:::

Trên $y^2 = x^5 - 1$, ta có thể lấy $K = 2 \infty$, và $L(2 \infty)$ có cơ sở $1, x$. Với $\omega = dx/y$, điều này lại cho cơ sở $dx/y$, $x \, dx/y$ của $\Omega(X)$.

## Các phân thớ trên mặt cầu

Trên $\mathbb{P}^1$, cho $U_0 = \mathbb{C}$ với bản đồ $z$, và $U_1 = \mathbb{P}^1 \setminus \{ 0 \}$ với bản đồ $w = 1/z$. Ta viết $O(n)$ thay cho $O(n \infty)$. Theo @prop:divl-sphere-classes, mỗi $O(D)$ trên $\mathbb{P}^1$ đẳng cấu với $O(n)$, trong đó $n = \deg D$. Các phương trình địa phương $f_0 = 1$ và $f_1 = w^n$ của $n \infty$ cho hàm chuyển
$$ g_{10} = \frac{f_1}{f_0} = z^{-n} , \qquad s_1 = z^{-n} s_0 . $$ {#eq:divl-on}
Với $n \geq 0$, các lát cắt chỉnh hình là các đa thức $s_0(z)$ bậc không quá $n$, vì $s_1 = w^n s_0(1/w)$ phải chỉnh hình tại $w = 0$. Với $n < 0$, chỉ có lát cắt $0$.

::: example ex:divl-tautological (Phân thớ tự nhiên là O(-1))
Các điểm của $\mathbb{P}^1$ là các đường thẳng qua $0$ trong $\mathbb{C}^2$, trong đó $(t : 1)$ là số $t$. Phân thớ tự nhiên có thớ trên điểm $p$ chính là đường thẳng $\ell_p \subset \mathbb{C}^2$. Nó là dạng phức của @def:vbd-tautological. Trên $U_0$, vectơ $e_0(z) = (z, 1)$ sinh ra thớ, và trên $U_1$ thì vectơ $e_1 = (1, w)$ sinh ra thớ. Vì $e_0 = z \, e_1$, một phần tử $s_0 e_0 = s_1 e_1$ có các tọa độ $s_1 = z \, s_0$. Theo @eq:divl-on với $n = -1$, phân thớ này là $O(-1)$. Lát cắt $s_0 = 1$, tức là $z \mapsto (z, 1)$, không có không điểm trên $\mathbb{C}$. Trong khung kia, nó là $s_1 = z = 1/w$, một cực điểm đơn tại $\infty$ (@fig:divl-tautological). Một lát cắt chỉnh hình sẽ là một ánh xạ chỉnh hình $\mathbb{P}^1 \to \mathbb{C}^2$, nên là hằng, và chỉ có vectơ $0$ nằm trên mọi đường thẳng.

Các tọa độ $X$ và $Y$ của $\mathbb{C}^2$ tuyến tính trên mỗi đường thẳng $\ell_p$, nên chúng là các lát cắt của phân thớ đối ngẫu $O(1)$. Trên $e_0$ chúng nhận các giá trị $z$ và $1$, và đó là các đa thức bậc không quá $1$ trong $L(\infty)$.
:::

::: figure fig:divl-tautological {fig=g6-divl-tautological width=0.62}
Một hình ảnh thực của phân thớ tự nhiên: các đường thẳng qua $0$ trong mặt phẳng, mỗi đường là thớ trên tỉ số $X/Y$ của các điểm $(X, Y)$ của nó. Lát cắt $z \mapsto (z, 1)$ đánh dấu điểm mà tại đó một đường thẳng cắt đường nét đứt $Y = 1$. Nó không có không điểm. Khi đường thẳng quay về đường nằm ngang, tức là thớ trên $\infty$, điểm đó chạy ra vô cùng, và đó là cực điểm.
:::

::: example ex:divl-canonical-sphere (Phân thớ chính tắc của mặt cầu là O(-2))
Theo @eq:sdf-sphere-dz, vi phân $dz = - dw/w^2$ có một cực điểm kép tại $\infty$ và không có không điểm hay cực điểm nào khác. Vậy $K_{\mathbb{P}^1} \cong O(-2 \infty) = O(-2)$. Trong tọa độ, $g_{10} = dz/dw = - z^2$, đó là @eq:divl-on với $n = -2$, sai khác dấu. Các hằng số $\lambda_0 = 1$, $\lambda_1 = -1$ trong @eq:divl-isomorphic khử dấu đó.
:::

::: check chk:divl-bundles
1. Viết các phương trình địa phương và hàm chuyển của $O([1])$ trên $\mathbb{P}^1$, với phủ $U_0 = \mathbb{C}$, $U_1 = \mathbb{P}^1 \setminus \{ 1 \}$. Hàm nào trong $L([1])$ cho một lát cắt chỉ triệt tiêu tại $\infty$?
2. Chứng minh rằng phân thớ chính tắc của $\mathbb{C}/\Lambda$ là tầm thường.
3. Cho $L$ là một phân thớ đường trên một mặt compact, có hai lát cắt chỉnh hình khác không $s$ và $t$. Chứng minh rằng $\operatorname{div} s \sim \operatorname{div} t$.
:::
