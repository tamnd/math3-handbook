---
title: "RHom và tích tensor dẫn xuất"
source: content/A10-homological-algebra/13-total-derived-functors/04-tdrf-hom-tensor.md
source_hash: "0578cb38"
translator: agent
reviewed_by: ""
---

## Hom dẫn xuất

Cho $R$ là một vành. Viết $\mathsf{K}(R)$ và $\mathsf{D}(R)$ cho các phạm trù của các phức $R$-môđun trái. Với một phức $A$, hàm tử $\operatorname{Hom}^\bullet_R(A, -)$ giữ các phép dịch chuyển và các nón mà không thêm dấu, nên nó là một hàm tử tam giác $\mathsf{K}(R) \to \mathsf{D}(\mathbb{Z})$.

::: definition def:tdrf-rhom (Hom dẫn xuất) {lean="none: Mathlib không có Hom dẫn xuất của các phức môđun"}
**Hom dẫn xuất** $\mathbf{R}\operatorname{Hom}_R(A, B)$ là giá trị tại $B$ của hàm tử dẫn xuất toàn phần phải của $\operatorname{Hom}^\bullet_R(A, -)$. Vậy nó là $\operatorname{Hom}^\bullet_R(A, I)$, trong đó $B \to I$ là một tựa đẳng cấu đến một phức K-nội xạ.
:::

::: proposition prop:tdrf-rhom (Hai cách tính) {lean="none: phát biểu dùng Hom dẫn xuất của các phức môđun, mà Mathlib không có"}
1. $H^n(\mathbf{R}\operatorname{Hom}_R(A, B)) \cong \operatorname{Hom}_{\mathsf{D}(R)}(A, B[n])$. Với các môđun, đây là $\operatorname{Ext}^n_R(A, B)$.
2. Cho $P \to A$ là một tựa đẳng cấu với $P$ là K-xạ ảnh. Khi đó $\mathbf{R}\operatorname{Hom}_R(A, B) \cong \operatorname{Hom}^\bullet_R(P, B)$. Vậy $\mathbf{R}\operatorname{Hom}_R$ là một hàm tử của cả hai biến trên $\mathsf{D}(R)$.
:::

::: proof
1. Theo @thm:chcx-hom-cohomology, vế trái là $\operatorname{Hom}_{\mathsf{K}(R)}(A, I[n])$. Đây là $\operatorname{Hom}_{\mathsf{D}(R)}(A, I[n])$, vì $I$ là K-nội xạ. Với các môđun, dùng @thm:dcat-ext.
2. Các ánh xạ $\operatorname{Hom}^\bullet_R(P, B) \to \operatorname{Hom}^\bullet_R(P, I) \leftarrow \operatorname{Hom}^\bullet_R(A, I)$ là các tựa đẳng cấu. Các nón của chúng, sai khác một phép dịch chuyển, là $\operatorname{Hom}^\bullet_R(P, X)$ và $\operatorname{Hom}^\bullet_R(Y, I)$ với các phức acyclic $X$ và $Y$.
:::

## Tích tensor dẫn xuất

Cho $A$ là một phức $R$-môđun phải và $B$ là một phức $R$-môđun trái.

::: lemma lem:tdrf-flat (Các phức K-xạ ảnh là phẳng) {lean="none: phát biểu dùng tích tenxơ của các phức, mà Mathlib không có"}
Cho $P$ là một phức $R$-môđun phải K-xạ ảnh, và cho $X$ là một phức $R$-môđun trái acyclic. Khi đó $P \otimes_R X$ là acyclic. Điều tương tự đúng khi đổi chỗ trái và phải.
:::

::: proof
Với một phức $C$ các nhóm abel, đặt $C^+ = \operatorname{Hom}^\bullet_{\mathbb{Z}}(C, \mathbb{Q}/\mathbb{Z})$. Vì $\mathbb{Q}/\mathbb{Z}$ là nội xạ, $H^n(C^+) \cong \operatorname{Hom}(H^{-n}(C), \mathbb{Q}/\mathbb{Z})$. Nhóm này là $0$ chỉ khi $H^{-n}(C) = 0$. Vậy $C$ là acyclic đúng khi $C^+$ là acyclic. Theo phần 1 của @thm:chcx-adjunction
$$ (P \otimes_R X)^+ \cong \operatorname{Hom}^\bullet_R(P, X^+) . $$
Ở đây $X^+$ là một phức $R$-môđun phải acyclic và $P$ là K-xạ ảnh, nên vế phải là acyclic. Với một phức $P$ các $R$-môđun trái, dùng phần 2.
:::

::: definition def:tdrf-tensor (Tích tensor dẫn xuất) {lean="none: Mathlib không có tích tenxơ dẫn xuất của các phức môđun"}
**Tích tensor dẫn xuất** $A \otimes^{\mathbf{L}}_R B$ là $P \otimes_R B$, trong đó $P \to A$ là một tựa đẳng cấu từ một phức $R$-môđun phải K-xạ ảnh. Nó là giá trị tại $A$ của hàm tử dẫn xuất toàn phần trái của $- \otimes_R B$.
:::

Các phức K-xạ ảnh là một lớp tương thích theo @prop:tdrf-classes. Theo @lem:tdrf-flat, một tựa đẳng cấu $P' \to B$ với $P'$ là K-xạ ảnh cho các tựa đẳng cấu
$$ P \otimes_R B \leftarrow P \otimes_R P' \to A \otimes_R P' . $$ {#eq:tdrf-balance}
Vậy ta có thể lấy giải thức ở phía nào cũng được, và $H^{-n}(A \otimes^{\mathbf{L}}_R B) = \operatorname{Tor}_n^R(A, B)$ với các môđun. Đây là @thm:exto-tor-balance trong một dòng.

::: example ex:tdrf-four-six (Hai nhóm cyclic)
Cho $A = \mathbb{Z}/4$ và $B = \mathbb{Z}/6$. Với $P = (\mathbb{Z} \xrightarrow{4} \mathbb{Z})$ ở các bậc $-1$ và $0$, tích tensor dẫn xuất là $\mathbb{Z}/6 \xrightarrow{4} \mathbb{Z}/6$. Hạt nhân là $\{0, 3\}$ và đối hạt nhân là $\mathbb{Z}/2$. Theo @thm:dcat-hereditary
$$ \mathbb{Z}/4 \otimes^{\mathbf{L}}_{\mathbb{Z}} \mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/2[1] . $$
Tích tensor $\mathbb{Z}/4 \otimes \mathbb{Z}/6 = \mathbb{Z}/2$ chỉ là đối đồng điều của nó ở bậc $0$.
:::

::: example ex:tdrf-koszul (Gốc tọa độ của mặt phẳng)
Cho $R = k[x, y]$, và cho $x$ và $y$ tác động trên $k$ như $0$. Phức Koszul là một giải thức tự do của $k$. Sau $k \otimes_R -$, mọi vi phân của nó là $0$. Vậy với tư cách một phức không gian vectơ
$$ k \otimes^{\mathbf{L}}_R k \cong k \oplus k^2[1] \oplus k[2] . $$
Tích tensor thông thường chỉ thấy hạng tử thứ nhất (@cor:exto-koszul-tor).
:::

::: algorithm alg:tdrf-tensor (Tích tensor dẫn xuất và Hom dẫn xuất trên các số nguyên)
Đầu vào: các phức bị chặn $A$ và $B$ gồm các nhóm tự do hữu hạn sinh. Đầu ra: đối đồng điều của $A \otimes^{\mathbf{L}} B$ và của $\mathbf{R}\operatorname{Hom}(A, B)$.

1. Lập các ma trận của $A \otimes B$ và của $\operatorname{Hom}^\bullet(A, B)$ bằng @alg:chcx-total.
2. Tìm đối đồng điều bằng @alg:chcx-cohomology.

Để đưa một nhóm hữu hạn sinh vào đầu vào, lấy giải thức tự do có hai số hạng của nó.
:::

## Phép liên hợp

::: theorem thm:tdrf-adjunction (Phép liên hợp dẫn xuất) {lean="none: phát biểu dùng tích tenxơ dẫn xuất của các phức môđun, mà Mathlib không có"}
Cho $R$ và $S$ là các vành, $M$ là một phức $(S, R)$-song môđun, $N$ là một phức $R$-môđun trái và $P$ là một phức $S$-môđun trái. Có một đẳng cấu tự nhiên trong $\mathsf{D}(\mathbb{Z})$
$$ \mathbf{R}\operatorname{Hom}_S(M \otimes^{\mathbf{L}}_R N, P) \cong \mathbf{R}\operatorname{Hom}_R(N, \mathbf{R}\operatorname{Hom}_S(M, P)) . $$ {#eq:tdrf-adjunction}
Vậy $M \otimes^{\mathbf{L}}_R -\colon \mathsf{D}(R) \to \mathsf{D}(S)$ là liên hợp trái của $\mathbf{R}\operatorname{Hom}_S(M, -)$.
:::

::: proof
Chọn một tựa đẳng cấu $N' \to N$ với $N'$ là K-xạ ảnh và $P \to I$ với $I$ là K-nội xạ. Theo @eq:tdrf-balance, phức $M \otimes_R N'$ các $S$-môđun trái là $M \otimes^{\mathbf{L}}_R N$. Vậy vế trái là $\operatorname{Hom}^\bullet_S(M \otimes_R N', I)$. Phức $\operatorname{Hom}^\bullet_S(M, I)$ các $R$-môđun trái, với $(rf)(m) = f(mr)$, là $\mathbf{R}\operatorname{Hom}_S(M, P)$. Vì $N'$ là K-xạ ảnh, vế phải là $\operatorname{Hom}^\bullet_R(N', \operatorname{Hom}^\bullet_S(M, I))$. Hai phức đẳng cấu qua ánh xạ
$$ \Phi(f)(y)(m) = (-1)^{|m||y|}f(m \otimes y) $$ {#eq:tdrf-adjunction-sign}
của @thm:chcx-adjunction. Nó là tự nhiên theo $N'$ và $I$. Đối đồng điều ở bậc $0$ cho cặp liên hợp, theo phần 1 của @prop:tdrf-rhom.
:::

@fig:tdrf-adjunction cho thấy vai trò của ba phức.

::: figure fig:tdrf-adjunction {fig=a10-tdrf-adjunction width=0.95}
Phép liên hợp. Song môđun $M$ đứng giữa hai vành. Một cấu xạ đi ra từ $M \otimes^{\mathbf{L}}_R N$ cũng là một cấu xạ từ $N$ vào phức $\mathbf{R}\operatorname{Hom}_S(M, P)$. Chỉ $N$ và $P$ được thay bằng giải thức, không bao giờ là $M$.
:::

Cùng lập luận đó cho một quy tắc cho mọi cặp liên hợp.

::: proposition prop:tdrf-adjoint-pair (Các cặp liên hợp dẫn xuất) {lean="none: Mathlib có phép liên hợp của các hàm tử dẫn xuất tuyệt đối, nhưng không có các hàm tử dẫn xuất trên các phạm trù dẫn xuất bị chặn trên và bị chặn dưới ở dạng này"}
Cho $F\colon \mathcal{A} \to \mathcal{B}$ là liên hợp trái của $G$. Cho $\mathcal{A}$ có đủ vật xạ ảnh và $\mathcal{B}$ có đủ vật nội xạ. Với $A$ trong $\mathsf{D}^-(\mathcal{A})$ và $B$ trong $\mathsf{D}^+(\mathcal{B})$ có một đẳng cấu tự nhiên
$$ \operatorname{Hom}_{\mathsf{D}(\mathcal{B})}(\mathbf{L}F(A), B) \cong \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(A, \mathbf{R}G(B)) . $$ {#eq:tdrf-adjoint-pair}
:::

::: proof
Lấy một phức vật xạ ảnh bị chặn trên $P \to A$ và một phức vật nội xạ bị chặn dưới $B \to J$. Phép liên hợp ở từng bậc là tự nhiên và cộng tính, nên nó phù hợp với các vi phân và các đồng luân. Điều này cho $\operatorname{Hom}_{\mathsf{K}(\mathcal{B})}(F(P), J) \cong \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, G(J))$. Theo @thm:dcat-injectives, vế trái là nhóm các cấu xạ trong $\mathsf{D}(\mathcal{B})$. Theo @prop:dcat-hom cùng với @cor:resl-complex-projective, vế phải là nhóm các cấu xạ trong $\mathsf{D}(\mathcal{A})$.
:::

::: check chk:tdrf-hom-tensor
1. Tính $\mathbf{R}\operatorname{Hom}(\mathbb{Z}/4, \mathbb{Z}/6)$.
2. Cho $C$ là một phức nhóm abel. Mô tả $\mathbb{Z}/n \otimes^{\mathbf{L}}_{\mathbb{Z}} C$ như một nón.
3. $\Phi$ trong @eq:tdrf-adjunction-sign có dấu gì nếu $M$ là một song môđun ở bậc $0$?
:::
