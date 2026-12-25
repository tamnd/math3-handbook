---
title: "Đủ vật nội xạ"
source: content/A10-homological-algebra/03-resolutions/05-resl-enough-injectives.md
source_hash: "331dd61f"
translator: agent
reviewed_by: ""
---

## Bó

Cho $X$ là một không gian tôpô, và cho $\mathsf{Sh}(X, \mathsf{Ab})$ là phạm trù các bó nhóm abel trên $X$. Tại mỗi điểm, một bó có một nhóm, là thớ, và ta có thể nhúng mỗi thớ vào một nhóm chia được.

Cho $x \in X$ và cho $E$ là một nhóm abel. Bó chọc trời $x_\ast E$ (@def:shv-skyscraper) có các lát cắt $E$ trên các tập mở chứa $x$, và $0$ trên các tập mở khác. Với một bó $\mathcal{F}$ có một đẳng cấu tự nhiên
$$ \operatorname{Hom}(\mathcal{F}, x_\ast E) \cong \operatorname{Hom}(\mathcal{F}_x, E) . $$ {#eq:resl-skyscraper-adjoint}
Thật vậy, một cấu xạ $\mathcal{F} \to x_\ast E$ là một họ đồng cấu $\mathcal{F}(U) \to E$, mỗi tập mở $U \ni x$ một đồng cấu, tương thích với các phép hạn chế. Một họ như vậy là một đồng cấu từ thớ $\mathcal{F}_x$, theo tính chất phổ dụng của thớ (@def:shv-stalk). Vậy $x_\ast$ là liên hợp phải của hàm tử thớ, và hàm tử thớ là khớp (@thm:shv-abelian).

::: theorem thm:resl-sheaves (Các bó có đủ vật nội xạ) {lean="none: phát biểu dùng phạm trù các bó nhóm abel trên một không gian như một phạm trù abel với các hàm tử dẫn xuất của nó, mà Mathlib không có"}
Cho $X$ là một không gian tôpô. Mỗi bó nhóm abel trên $X$ có một đơn cấu vào một bó nội xạ có dạng $\prod_{x \in X} x_\ast E_x$ với các nhóm chia được $E_x$.
:::

::: proof
Cho $\mathcal{F}$ là một bó. Với mỗi $x$ chọn một đơn cấu $j_x\colon \mathcal{F}_x \to E_x$ vào một nhóm chia được (@thm:injf-enough-injectives, với $R = \mathbb{Z}$, và @thm:injf-pid-divisible). Bó $x_\ast E_x$ là nội xạ theo @prop:resl-adjoint. Giới hạn của các bó được lấy trên các lát cắt, nên tích $\mathcal{I} = \prod_x x_\ast E_x$ là bó với $\mathcal{I}(U) = \prod_{x \in U} E_x$, và nó là nội xạ vì là một tích các vật nội xạ (@exr:resl-product). Theo @eq:resl-skyscraper-adjoint, các $j_x$ cho một cấu xạ $\mathcal{F} \to \mathcal{I}$. Nó gửi một lát cắt $s \in \mathcal{F}(U)$ đến họ các $j_x(s_x)$ với $x \in U$. Nếu mọi $j_x(s_x)$ bằng $0$, thì mọi mầm của $s$ bằng $0$, và $s = 0$ (@prop:shv-germs-equal). Vậy cấu xạ này là đơn ánh trên các lát cắt, và nó là đơn cấu.
:::

Một lát cắt của $\mathcal{I}$ là một lựa chọn bất kỳ của một phần tử cho mỗi điểm, như trong @fig:resl-skyscrapers. Trong chương này ta viết $\mathbb{Z}$ cho bó hằng $\underline{\mathbb{Z}}$ (@def:shv-constant).

::: figure fig:resl-skyscrapers {fig=a10-resl-skyscrapers width=0.95}
Bó hằng $\mathbb{Z}$ trên một đường thẳng, bên trong tích các bó chọc trời $x_\ast\mathbb{Q}$. Trái: một lát cắt của $\mathbb{Z}$ trên một khoảng mở có cùng một giá trị tại mọi điểm. Phải: một lát cắt của tích có một giá trị hữu tỉ bất kỳ tại mỗi điểm.
:::

::: example ex:resl-sierpinski (Không gian Sierpiński)
Cho $S = \{0, 1\}$, trong đó các tập mở là $\varnothing$, $\{1\}$ và $S$. Một bó nhóm abel trên $S$ là một đồng cấu $\mathcal{F}(S) \to \mathcal{F}(\{1\})$ (@prop:shv-sierpinski). Thớ tại $0$ là $\mathcal{F}(S)$ và thớ tại $1$ là $\mathcal{F}(\{1\})$. Các bó chọc trời là $0_\ast E = (E \to 0)$ và $1_\ast E = (E \xrightarrow{1} E)$, và bó hằng là $\mathbb{Z} = (\mathbb{Z} \xrightarrow{1} \mathbb{Z})$. Do đó $0 \to \mathbb{Z} \to 1_\ast\mathbb{Q} \to 1_\ast(\mathbb{Q}/\mathbb{Z}) \to 0$ là một giải thức nội xạ: trên mỗi thớ nó là dãy của @ex:resl-z-injective.

Chứng minh của @thm:resl-sheaves với $E_0 = E_1 = \mathbb{Q}$ cho bó lớn hơn $\mathcal{I} = 0_\ast\mathbb{Q} \times 1_\ast\mathbb{Q}$, tức là $(\mathbb{Q}^2 \to \mathbb{Q})$ với $(a, b) \mapsto b$. Một số nguyên $n$ đi đến $(n, n)$ trên $S$ và đến $n$ trên $\{1\}$. Ánh xạ $(a, b) \mapsto (a - b,\ b + \mathbb{Z})$ cho thấy thương $\mathcal{I}/\mathbb{Z}$ là $0_\ast\mathbb{Q} \times 1_\ast(\mathbb{Q}/\mathbb{Z})$. Nó là nội xạ, nên ta có một giải thức thứ hai có độ dài $1$. Theo @cor:resl-unique hai giải thức này tương đương đồng luân với nhau. Giải thức thứ hai có thêm một hạng tử $0_\ast\mathbb{Q}$ trong cả hai số hạng.
:::

## Quá ít vật xạ ảnh

::: proposition prop:resl-no-projectives (Quá ít bó xạ ảnh) {lean="none: phát biểu dùng phạm trù các bó nhóm abel trên một không gian như một phạm trù abel với các hàm tử dẫn xuất của nó, mà Mathlib không có"}
Bó hằng $\mathbb{Z}$ trên không gian $\mathbb{R}$ không là thương của một bó xạ ảnh nào. Vậy $\mathsf{Sh}(\mathbb{R}, \mathsf{Ab})$ không có đủ vật xạ ảnh.
:::

Với một tập mở $U \subseteq \mathbb{R}$, cho $\mathbb{Z}_U$ là bó con của $\mathbb{Z}$ có các lát cắt trên $W$ là các $s \in \mathbb{Z}(W)$ với $s_x = 0$ với mọi $x \in W \setminus U$. Đây là một điều kiện trên các mầm, nên $\mathbb{Z}_U$ là một bó. Thớ của nó là $\mathbb{Z}$ tại các điểm của $U$. Tại một điểm $x \notin U$ mọi mầm của $\mathbb{Z}_U$ bằng $0$, nên thớ là $0$. @fig:resl-no-projective cho thấy các tập mở mà ta cần.

::: figure fig:resl-no-projective {fig=a10-resl-no-projective width=0.95}
Các tập $V$ và $\mathbb{R} \setminus \{0\}$ phủ đường thẳng. Khoảng $W$ chứa $0$, điểm không thuộc tập thứ hai, và một điểm $w$, không thuộc $V$.
:::

::: proof
Cho $\pi\colon \mathcal{P} \to \mathbb{Z}$ là một cấu xạ từ một bó xạ ảnh. Ta chỉ ra rằng $\pi_0$, ánh xạ trên thớ tại điểm $0$, bằng $0$. Khi đó $\pi$ không là toàn cấu, vì thớ của $\mathbb{Z}$ tại $0$ là $\mathbb{Z}$.

Cho $W$ là một khoảng mở với $0 \in W$. Chọn $w \in W$ với $w \neq 0$, và một khoảng mở $V$ với $0 \in V$ và $w \notin V$. Mỗi điểm của $\mathbb{R}$ thuộc $V$ hoặc thuộc $U = \mathbb{R} \setminus \{0\}$. Vậy cấu xạ $\mathbb{Z}_V \oplus \mathbb{Z}_U \to \mathbb{Z}$ với $(s, t) \mapsto s + t$ là toàn ánh trên mỗi thớ, và nó là toàn cấu. Vì $\mathcal{P}$ là xạ ảnh, $\pi = \alpha + \beta$ với $\alpha\colon \mathcal{P} \to \mathbb{Z}_V$ và $\beta\colon \mathcal{P} \to \mathbb{Z}_U$.

Cho $q \in \mathcal{P}(W)$. Các lát cắt của $\mathbb{Z}$ trên tập liên thông $W$ là các hàm hằng. Lát cắt $\alpha(q)$ bằng $0$ tại $w$, nên $\alpha(q) = 0$. Lát cắt $\beta(q)$ bằng $0$ tại điểm $0$, nên $\beta(q) = 0$. Do đó $\pi(q) = 0$ với mỗi $q \in \mathcal{P}(W)$. Các khoảng mở quanh $0$ là một cơ sở lân cận của $0$, nên $\pi_0 = 0$.
:::

Trên một không gian hữu hạn, mỗi điểm có một lân cận nhỏ nhất, và có đủ vật xạ ảnh (@exr:resl-finite-space).

## Một định lý cho tất cả

Các môđun và các bó có đủ vật nội xạ vì một lý do chung. Một *vật sinh* của một phạm trù $\mathcal{A}$ là một vật $G$ tách các cấu xạ: với $f \neq g$ từ $A$ đến $B$ có $h\colon G \to A$ với $fh \neq gh$.

::: definition def:resl-grothendieck-category (Phạm trù Grothendieck)
Một **phạm trù Grothendieck** là một phạm trù abel có mọi đối tích, trong đó các đối giới hạn lọc là khớp, và có một vật sinh.
:::

::: lean def:resl-grothendieck-category
:::

Với các môđun trên một vành $R$, môđun $R$ là một vật sinh. Với các bó trên $X$, tổng trực tiếp của các bó $\mathbb{Z}_U$ trên mọi tập mở $U$ là một vật sinh, vì $\operatorname{Hom}(\mathbb{Z}_U, \mathcal{F}) \cong \mathcal{F}(U)$. Điều này đúng với mọi tập mở $U$ của mọi không gian: một cấu xạ được cho bởi ảnh của lát cắt $1$ trên $U$, như trong lời giải của @exr:resl-finite-space. Các đối giới hạn lọc của các bó là khớp, vì chúng giao hoán với các thớ và là khớp với các nhóm abel.

::: theorem thm:resl-grothendieck (Grothendieck, phát biểu)
Mỗi phạm trù Grothendieck có đủ vật nội xạ [@grothendieck1957].
:::

::: lean thm:resl-grothendieck
:::

::: check chk:resl-enough-injectives
1. Cho $X$ có một điểm. @thm:resl-sheaves và chứng minh của nó nói gì?
2. Bước nào trong chứng minh của @prop:resl-no-projectives không còn đúng trên một không gian rời rạc?
3. Tìm một giải thức nội xạ của bó $(0 \to \mathbb{Z})$ trên không gian Sierpiński.
:::
