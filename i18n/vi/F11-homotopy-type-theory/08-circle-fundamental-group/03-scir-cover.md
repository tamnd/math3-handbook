---
title: "Phủ phổ dụng"
source: content/F11-homotopy-type-theory/08-circle-fundamental-group/03-scir-cover.md
source_hash: "f1667bd3"
translator: agent
reviewed_by: ""
---

Cầu thang xoắn của @sec:scir-opening trở thành một họ kiểu trên đường tròn. Thớ của nó ở phía trên $\mathrm{base}$ là $\mathbb{Z}$, và phép vận chuyển dọc theo $\mathrm{loop}$ là hàm liền sau. Theo bổ đề làm phẳng của Chương 6, không gian toàn phần của nó là một bộ đối cân bằng. Ta chỉ ra rằng bộ đối cân bằng này co rút được: cầu thang, xem như một kiểu, là một đường thẳng. Trước hết ta cần các quy tắc của một bộ đối cân bằng ở dạng tính được trên các điểm.

## Các quy tắc cho bộ đối cân bằng

Cho $f, g : E \to V$ là các ánh xạ trong $\mathcal{U}_i$, và cho $\iota$ và $\kappa$ như trong @def:hits-coequalizer. Vậy $\mathrm{coeq}(f, g)$ là đối tích thớ của $V \xleftarrow{[f, g]} E + E \xrightarrow{\nabla} E$, và $\kappa(e) \equiv \mathrm{glue}(\mathrm{inl}(e)) \bullet \mathrm{glue}(\mathrm{inr}(e))^{-1}$.

::: lemma lem:scir-coeq-rules (Đệ quy và quy nạp trên một bộ đối cân bằng) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Đặt $Q := \mathrm{coeq}(f, g)$.

1. Cho $Y : \mathcal{U}_j$, $h : V \to Y$ và $w : \prod_{e : E} h(f(e)) = h(g(e))$. Có một ánh xạ $t : Q \to Y$ với $t(\iota(v)) \equiv h(v)$ và một đường $\mathrm{ap}_t(\kappa(e)) = w(e)$ với mỗi $e$.
2. Cho $P : Q \to \mathcal{U}_j$, $h : \prod_{v : V} P(\iota(v))$ và $d : \prod_{e : E} h(f(e)) =^P_{\kappa(e)} h(g(e))$. Có một lát cắt $s : \prod_{x : Q} P(x)$ với $s(\iota(v)) \equiv h(v)$.
:::

::: proof
Phần 2 là @cor:hits-coequalizer-induction.

Phần 1. Viết $a := \mathrm{glue}(\mathrm{inl}(e))$ và $b := \mathrm{glue}(\mathrm{inr}(e))$, nên $\kappa(e) \equiv a \bullet b^{-1}$. Phép đệ quy trên đối tích thớ, với $h$ trên $\mathrm{inl}$, với $e \mapsto h(f(e))$ trên $\mathrm{inr}$, với $\mathrm{refl}$ trên $\mathrm{glue}(\mathrm{inl}(e))$ và với $w(e)^{-1}$ trên $\mathrm{glue}(\mathrm{inr}(e))$, cho $t$, và $t(\iota(v)) \equiv h(v)$. Phần 1 của @prop:pths-ap-laws, phần 2 của cùng mệnh đề đó và các đường cho quy tắc tính trên glue cho
$$ \mathrm{ap}_t(\kappa(e)) = \mathrm{ap}_t(a) \bullet \mathrm{ap}_t(b)^{-1} = \mathrm{refl} \bullet (w(e)^{-1})^{-1} = w(e) . $$
:::

## Phủ

Theo @ex:eqvt-successor, $\mathrm{succ}$ là một tương đương $\mathbb{Z} \simeq \mathbb{Z}$. Ta dùng họ $P_{(X, e)}$ của @sec:hits-flattening với $X := \mathbb{Z}$ và $e := \mathrm{succ}$.

::: definition def:scir-cover (Phủ phổ dụng) {lean="none: Lean has no higher inductive types and no univalence, so this family has no counterpart there"}
**Phủ phổ dụng của kiểu đường tròn** là họ
$$ \mathrm{code} := P_{(\mathbb{Z}, \mathrm{succ})} \equiv \mathrm{rec}_{S^1}(\mathbb{Z}, \mathrm{ua}(\mathrm{succ})) : S^1 \to \mathcal{U}_0 . $$
Thớ của nó ở phía trên $\mathrm{base}$ là $\mathrm{code}(\mathrm{base}) \equiv \mathbb{Z}$.
:::

Phép vận chuyển dọc theo $\mathrm{loop}$ là hàm liền sau, chỉ sai khác một đường. Như trong @ex:hits-circle-swap, với $z : \mathbb{Z}$ có các đường
$$ \begin{aligned} \mathrm{transport}^{\mathrm{code}}(\mathrm{loop}, z) &= \mathrm{transport}^{X \mapsto X}(\mathrm{ap}_{\mathrm{code}}(\mathrm{loop}), z) \\ &= \mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{succ}), z) = \mathrm{succ}(z) . \end{aligned} $$
Chúng đến từ phần 3 của @prop:pths-transport-laws, từ $\beta'_{S^1}(\mathbb{Z}, \mathrm{ua}(\mathrm{succ}))$ và từ @lem:uafe-transport-ua. Gọi $\tau(z)$ là đường có được khi nối chúng với nhau. Với vòng nghịch đảo, có một đường $\tau'(z)$:
$$ \begin{aligned} & \mathrm{transport}^{\mathrm{code}}(\mathrm{loop}^{-1}, z) \\ &\quad = \mathrm{transport}^{\mathrm{code}}\bigl(\mathrm{loop}^{-1}, \mathrm{transport}^{\mathrm{code}}(\mathrm{loop}, \mathrm{pred}(z))\bigr) = \mathrm{pred}(z) . \end{aligned} $$ {#eq:scir-tau}
Bước thứ nhất áp dụng $\mathrm{transport}^{\mathrm{code}}(\mathrm{loop}^{-1}, -)$ cho đường $z = \mathrm{succ}(\mathrm{pred}(z))$ của @prop:mltt-int-successor và cho $\tau(\mathrm{pred}(z))^{-1}$. Bước thứ hai là phần 2 của @prop:pths-transport-laws.

Tên gọi này đến từ tôpô. Trong G5, phủ phổ dụng của đường tròn là ánh xạ $\mathbb{R} \to S^1$ quấn đường thẳng quanh đường tròn. Thớ của nó ở phía trên một điểm là một bản sao của $\mathbb{Z}$. Đi một lượt quanh đường tròn dịch thớ đi một đơn vị. Trong lý thuyết kiểu, phủ là một họ chứ không phải là một ánh xạ, và không gian toàn phần đóng vai trò của $\mathbb{R}$.

::: proposition prop:scir-cover-contractible (Không gian toàn phần co rút được) {lean="none: Lean has no higher inductive types and no univalence, so this family has no counterpart there"}
Kiểu $\sum_{x : S^1} \mathrm{code}(x)$ co rút được. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_0$ và tính ngoại diên của hàm.
:::

::: proof
Theo @cor:hits-flattening-circle, không gian toàn phần tương đương với $L := \mathrm{coeq}(\mathrm{id}_{\mathbb{Z}}, \mathrm{succ})$. Một kiểu tương đương với một kiểu co rút được thì co rút được theo phần 2 của @thm:ntyp-closure. Vậy ta chỉ ra rằng $L$ co rút được, với tâm $\iota(\mathrm{zero})$. Ở đây $\kappa(z) : \iota(z) = \iota(\mathrm{succ}(z))$.

Bước 1. Ta định nghĩa các đường $c(z) : \iota(\mathrm{zero}) = \iota(z)$ bằng hàm khử của $\mathbb{Z}$, với đệ quy trên $\mathbb{N}$ ở bên trong:
$$ \begin{aligned} c(\mathrm{zero}) &:= \mathrm{refl}, & c(\mathrm{pos}(0)) &:= \kappa(\mathrm{zero}), & c(\mathrm{pos}(n+1)) &:= c(\mathrm{pos}(n)) \bullet \kappa(\mathrm{pos}(n)), \\ & & c(\mathrm{neg}(0)) &:= \kappa(\mathrm{neg}(0))^{-1}, & c(\mathrm{neg}(n+1)) &:= c(\mathrm{neg}(n)) \bullet \kappa(\mathrm{neg}(n+1))^{-1} . \end{aligned} $$
Các kiểu khớp với nhau theo @eq:mltt-int-succ. Chẳng hạn, $\kappa(\mathrm{neg}(n+1))$ đi từ $\iota(\mathrm{neg}(n+1))$ tới $\iota(\mathrm{succ}(\mathrm{neg}(n+1))) \equiv \iota(\mathrm{neg}(n))$, nên nghịch đảo của nó nối tiếp $c(\mathrm{neg}(n))$.

Bước 2. Ta chỉ ra $c(\mathrm{succ}(z)) = c(z) \bullet \kappa(z)$ với mỗi $z$, theo bốn trường hợp.

- $z \equiv \mathrm{zero}$: vế trái là $\kappa(\mathrm{zero})$, và vế phải là $\mathrm{refl} \bullet \kappa(\mathrm{zero}) = \kappa(\mathrm{zero})$.
- $z \equiv \mathrm{pos}(n)$: cả hai vế đều là $c(\mathrm{pos}(n)) \bullet \kappa(\mathrm{pos}(n))$ theo quy tắc tính.
- $z \equiv \mathrm{neg}(0)$: vế trái là $c(\mathrm{zero}) \equiv \mathrm{refl}$, và vế phải là $\kappa(\mathrm{neg}(0))^{-1} \bullet \kappa(\mathrm{neg}(0)) = \mathrm{refl}$.
- $z \equiv \mathrm{neg}(n+1)$: vế trái là $c(\mathrm{neg}(n))$, và vế phải là $(c(\mathrm{neg}(n)) \bullet \kappa(\mathrm{neg}(n+1))^{-1}) \bullet \kappa(\mathrm{neg}(n+1))$, bằng $c(\mathrm{neg}(n))$ theo các luật grupoit.

Bước 3. Đặt $P(x) := (\iota(\mathrm{zero}) = x)$ với $x : L$. Phần 2 của @thm:pths-transport-paths cho $\mathrm{transport}^P(\kappa(z), c(z)) \equiv c(z) \bullet \kappa(z)$. Vậy nghịch đảo của đường ở bước 2 là một đường $c(z) =^P_{\kappa(z)} c(\mathrm{succ}(z))$. Phần 2 của @lem:scir-coeq-rules với $h := c$ cho $s : \prod_{x : L} \iota(\mathrm{zero}) = x$. Cặp $(\iota(\mathrm{zero}), s)$ là một phần tử của $\mathrm{isContr}(L)$.
:::

Kiểu $L$ là các số nguyên cùng với một đường từ mỗi $z$ tới $z + 1$. Nó là một đường thẳng, giống như $\mathbb{R}$ có đánh dấu các số nguyên, và cuốn sách năm 2013 gọi nó là các số thực đồng luân [@hottbook2013, Section 8.1.5]. Chứng minh này là dạng trong lý thuyết kiểu của chứng minh cổ điển nâng các vòng lên $\mathbb{R}$.

::: example ex:scir-double (Một phủ quay hai lần)
Cho $f := \mathrm{rec}_{S^1}(\mathbf{2}, \mathrm{ua}(\mathrm{exch}))$ là họ của @ex:hits-circle-swap. Phép vận chuyển dọc theo $\mathrm{loop}$ đổi chỗ hai điểm của thớ. Theo @cor:hits-flattening-circle, không gian toàn phần của nó là $\mathrm{coeq}(\mathrm{id}_{\mathbf{2}}, \mathrm{exch})$. Kiểu này có hai điểm $\iota(0_{\mathbf{2}})$ và $\iota(1_{\mathbf{2}})$, một đường $\kappa(0_{\mathbf{2}})$ từ điểm thứ nhất tới điểm thứ hai, và một đường $\kappa(1_{\mathbf{2}})$ quay về. Hai điểm với hai đường giữa chúng tạo thành một đường tròn, như hai chiếc que của Chương 6 tạo thành một chiếc nhẫn. @exr:scir-double-circle chứng minh rằng không gian toàn phần tương đương với $S^1$.

Phép chiếu thứ nhất đi một lượt quanh $S^1$ dọc theo mỗi đường trong hai đường đó. Vậy vòng $\kappa(0_{\mathbf{2}}) \bullet \kappa(1_{\mathbf{2}})$ của không gian toàn phần đi tới một vòng quay hai lần. @fig:scir-double cho thấy hình ảnh này. Đó là phủ hai lá $z \mapsto z^2$ của đường tròn đơn vị trong $\mathbb{C}$. Khác với $\mathrm{code}$, phủ này không co rút được, vì nó là một đường tròn.
:::

::: figure fig:scir-double {fig=f11-scir-double width=0.8}
Không gian toàn phần của họ với thớ $\mathbf{2}$ và phép đổi chỗ. Bên trên đường tròn có hai điểm ở phía trên $\mathrm{base}$. Trong lượt đi thứ nhất quanh đường tròn, một đường đi từ $0$ tới $1$. Trong lượt đi thứ hai, một đường đi từ $1$ về $0$. Cùng nhau, chúng tạo thành một đường tròn quay hai lần quanh đường tròn ở dưới.
:::

::: check chk:scir-cover

1. $\mathrm{code}(\mathrm{base})$ là gì, và đây là một phán đoán hay một đường?
2. Viết đường $c(\mathrm{pos}(2))$ của bước 1 thành phép nối các đường $\kappa(z)$.
3. Vì sao không gian toàn phần của họ với phép đổi chỗ trong @ex:scir-double không co rút được, trong khi không gian toàn phần của $\mathrm{code}$ co rút được?
:::
