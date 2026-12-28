---
title: "Bài tập"
source: content/G14-cohomology-of-schemes/01-sheaf-cohomology/exercises.md
source_hash: "1b167c99"
translator: agent
reviewed_by: ""
---

::: exercise exr:shfc-double-points {level=1}
Cho $Z$ là lược đồ con đóng $x^2y^2 = 0$ của $\mathbb{P}^1_k$. Tìm $\dim_k \Gamma(Z, \mathcal{O}_Z)$. Đồng nhất $\mathcal{O}(d)|_Z$ với $\mathcal{O}_Z$ bằng cơ sở $x^d$ trên $x \neq 0$ và cơ sở $y^d$ trên $y \neq 0$. Với $d = 0, 1, 2, 3$, tìm số chiều mà các dạng bậc $d$ thiếu. Với $d = 0$ và $d = 1$, viết các điều kiện để một lát cắt của $\mathcal{O}_Z$ đến từ một dạng.
:::

::: exercise exr:shfc-stalks {level=1}
Cho $X = \mathbb{A}^1_k = \operatorname{Spec} k[t]$, cho $U$ là $X$ bỏ đi gốc tọa độ và $j : U \to X$ là phép bao hàm. So sánh các bó $j_!\mathcal{O}_U \subseteq \mathcal{O}_X \subseteq j_\ast\mathcal{O}_U$: tìm thớ tại gốc tọa độ và các lát cắt toàn cục của mỗi bó. Bó nào trong ba bó này là tựa mạch lạc?
:::

::: exercise exr:shfc-flasque {level=1}
Cho $X = \mathbb{A}^1_k$ với trường hàm $K$, và cho $U$ là $X$ bỏ đi gốc tọa độ. Trong các bó $\mathcal{O}_X$, $\underline{\mathbb{Z}}$, $\underline{K}$ và $j_!\underline{\mathbb{Z}}_U$, bó nào là nhão? Chỉ ra rằng $j_!\underline{\mathbb{Z}}_U$ có $H^i = 0$ với mọi $i \geq 0$.
:::

::: exercise exr:shfc-skyscraper {level=1}
Cho $x$ là một điểm, đóng hoặc không đóng, của một không gian $X$, và $A$ là một nhóm abel. Tính $H^i(X, x_\ast A)$ với mọi $i$. Với $X = \mathbb{P}^1_k$ và $x$ là điểm tổng quát, bó $x_\ast A$ là bó nào?
:::

::: exercise exr:shfc-restriction {level=1}
Cho $\mathcal{I}$ là một $\mathcal{O}_X$-môđun nội xạ và $U \subseteq X$ là mở. Chỉ ra rằng $\mathcal{I}|_U$ là một $\mathcal{O}_U$-môđun nội xạ. Dùng phần 2 của @exr:shfc-adjoint.
:::

::: exercise exr:shfc-connecting {level=2}
Cho $X$ là đường thẳng afin trên một trường, $Y = \{0, 1\}$ và $U = X \setminus Y$. Tìm hai bó không gian vectơ trên $\mathbb{F}_2$ trên $X$ có một bộ lọc với các tầng $j_!(\mathbb{F}_2)_U$ và $i_\ast(\mathbb{F}_2)_Y$. Cấu xạ nối giữa hai tầng phải bằng $0$ đối với một bó và khác $0$ đối với bó kia. So sánh số chiều của $H^0$ và của $H^1$ với cận của @lem:shfc-filtration.
:::

::: exercise exr:shfc-adjoint {level=2}
Cho $j : U \to X$ là phép bao hàm của một tập mở trong một không gian vành.

1. Chỉ ra rằng $j_!$ là một hàm tử khớp từ các $\mathcal{O}_U$-môđun đến các $\mathcal{O}_X$-môđun.
2. Chỉ ra rằng $\operatorname{Hom}_{\mathcal{O}_X}(j_!\mathcal{F}, \mathcal{G}) \cong \operatorname{Hom}_{\mathcal{O}_U}(\mathcal{F}, \mathcal{G}|_U)$, một cách tự nhiên theo $\mathcal{F}$ và $\mathcal{G}$.
3. Suy ra $\operatorname{Ext}^i_{\mathcal{O}_X}(j_!\mathcal{O}_U, \mathcal{G}) \cong H^i(U, \mathcal{G})$.
:::

::: exercise exr:shfc-disjoint {level=2}
Cho $X$ là hợp của các tập mở $X_a$ đôi một rời nhau, với $a$ thuộc một tập $S$ bất kỳ. Chỉ ra rằng $H^i(X, \mathcal{F}) \cong \prod_{a \in S} H^i(X_a, \mathcal{F})$.
:::

::: exercise exr:shfc-direct-sum {level=2}
Tìm một không gian $X$ và các bó $\mathcal{F}_n$ với $n \in \mathbb{N}$ sao cho $\bigoplus_n H^1(X, \mathcal{F}_n) \to H^1(X, \bigoplus_n \mathcal{F}_n)$ không là toàn ánh. Dùng các bản sao của không gian gồm bốn điểm trong @ex:drvf-finite-circle.
:::

::: exercise exr:shfc-constant {level=2}
Cho $X$ là một không gian Noether.

1. Chỉ ra rằng $\underline{\mathbb{Z}}$ là nhão trên $X$ khi và chỉ khi các thành phần bất khả quy của $X$ đôi một rời nhau.
2. Cho $X$ là hợp của hai tập con đóng bất khả quy gặp nhau tại một điểm đóng. Chỉ ra rằng $\underline{\mathbb{Z}}$ là acyclic trên $X$.
:::

::: exercise exr:shfc-baer {level=2}
Cho $\mathcal{T}$ và $\mathcal{T}'$ là các torsor dưới một bó nhóm abel $\mathcal{F}$. Gọi $\mathcal{T} + \mathcal{T}'$ là bó thương của $\mathcal{T} \times \mathcal{T}'$ theo tác động $(t, t')\cdot f = (t + f, t' - f)$ của $\mathcal{F}$.

1. Chỉ ra rằng $\mathcal{T} + \mathcal{T}'$ là một $\mathcal{F}$-torsor với lớp $c(\mathcal{T}) + c(\mathcal{T}')$.
2. Cho $\mathcal{F}$ là một $\mathcal{O}_X$-môđun, và cho $\xi$ và $\xi'$ là các mở rộng của $\mathcal{O}_X$ bởi $\mathcal{F}$. Tổng Baer $\xi + \xi'$ được lập như trong @def:exto-baer-sum, với bó thương thay cho môđun thương. Chỉ ra rằng torsor của nó là tổng của các torsor của $\xi$ và $\xi'$. Suy ra $\delta_{\xi + \xi'}(1) = \delta_\xi(1) + \delta_{\xi'}(1)$.
:::

::: exercise exr:shfc-two-components {level=2}
Cho $C_1$ và $C_2$ là các đường cong đóng bất khả quy gặp nhau tại hai điểm đóng $P$ và $Q$, đặt $X = C_1 \cup C_2$, và gọi $C$ là hợp rời của $C_1$ và $C_2$.

1. Viết ra mọi nhóm trong góc thấp của dãy phổ Leray cho ánh xạ từ $C$ đến một điểm và bó $\underline{\mathbb{Z}}$.
2. Làm như vậy với ánh xạ tự nhiên $f : C \to X$. Sau đó tính $H^1(X, \mathbb{Z})$ từ dãy $0 \to \underline{\mathbb{Z}} \to f_\ast\underline{\mathbb{Z}} \to \mathcal{Q} \to 0$.
:::

::: exercise exr:shfc-affine-picard {level=2}
Cho $A$ là một vành, $I$ là một iđêan với $I^2 = 0$, $X = \operatorname{Spec} A$ và $X_0 = \operatorname{Spec} A/I$. Không dùng kết quả của các chương sau.

1. Chỉ ra rằng $\operatorname{Pic} X \to \operatorname{Pic} X_0$ là một đẳng cấu. Với phần “toàn ánh”, hãy viết môđun thành ảnh của một ma trận lũy đẳng.
2. Suy ra rằng $H^1(\operatorname{Spec} R, \widetilde{M}) = 0$ với mọi vành $R$ và mọi $R$-môđun $M$. Dùng vành $R \oplus M$ với $M^2 = 0$.
:::

::: exercise exr:shfc-four-points {level=2 compute=true}
Cho $X = \{a, b, c, d\}$ là không gian của @ex:drvf-finite-circle.

1. Chỉ ra rằng một bó không gian vectơ trên $\mathbb{F}_2$ trên $X$ được cho bởi bốn không gian và bốn ma trận $F_c \to F_a$, $F_c \to F_b$, $F_d \to F_a$ và $F_d \to F_b$. Chỉ ra rằng $\dim H^0 - \dim H^1 = \dim F_c + \dim F_d - \dim F_a - \dim F_b$.
2. Có bao nhiêu bó như vậy mà cả bốn không gian đều bằng $0$ hoặc $\mathbb{F}_2$? Với mỗi cặp $(\dim H^0, \dim H^1)$, đếm chúng bằng một chương trình, và kiểm tra $\dim H^1$ lớn nhất bằng tay.
:::

::: exercise exr:shfc-products {level=3}
Cho $\mathcal{F}_a$ với $a \in S$ là các bó nhóm abel trên một không gian $X$, và $\mathcal{F} = \prod_a \mathcal{F}_a$.

1. Chỉ ra rằng một tích các bó nhão là nhão.
2. Dùng torsor, chỉ ra rằng $H^1(X, \mathcal{F}) \to \prod_a H^1(X, \mathcal{F}_a)$ là đơn ánh, và ảnh của nó gồm các họ lớp bằng không trên một phủ mở chung.
3. Tìm một ví dụ mà ánh xạ này không là toàn ánh. Khi đó dãy các tích nào không khớp?
:::

::: exercise exr:shfc-chain {level=3}
Cho $S_n$ là không gian gồm $2n + 2$ điểm $a_0, b_0, \dots, a_n, b_n$. Tập mở nhỏ nhất quanh $a_m$ hoặc $b_m$ gồm điểm này và mọi $a_l$, $b_l$ với $l < m$. Chỉ ra rằng $S_n$ có số chiều $n$, và với $n \geq 1$, các nhóm $H^i(S_n, \mathbb{Z})$ là $\mathbb{Z}$ với $i = 0$ và $i = n$, và là $0$ với mọi $i$ khác. Không gian $S_1$ là không gian nào?
:::

::: exercise exr:shfc-injective-dimension {level=4}
Cho $X$ là một lược đồ Noether nguyên có số chiều $1$ mà các vành địa phương $\mathcal{O}_x$ tại các điểm đóng $x$ là các vành định giá rời rạc với các phần tử đơn trị hóa $t_x$. Gọi $\eta$ là điểm tổng quát và $K$ là trường hàm. Trong các phần từ 1 đến 3, “môđun” nghĩa là một $\mathcal{O}_X$-môđun bất kỳ, tựa mạch lạc hoặc không.

1. Cho $\mathcal{M}$ là một môđun sao cho với mỗi điểm đóng $x$, ánh xạ $\mathcal{M}_x \to \mathcal{M}_\eta$ là toàn ánh và hạt nhân của nó là một $\mathcal{O}_x$-môđun chia được. Chỉ ra rằng $\mathcal{M}$ là nội xạ. Với một môđun con $\mathcal{J} \subseteq j_!\mathcal{O}_V$, hãy thác triển một cấu xạ $\mathcal{J} \to \mathcal{M}$ lên $j_!\mathcal{O}_V$, và dùng bổ đề Zorn.
2. Ngược lại, chỉ ra rằng mọi môđun nội xạ đều có hai tính chất này.
3. Suy ra rằng mỗi thương của một môđun nội xạ là nội xạ. Vậy mọi $\mathcal{O}_X$-môđun đều có một giải thức nội xạ có độ dài nhiều nhất là $1$.
4. Cho $R = k[x, y]/(xy)$ và $X = \operatorname{Spec} R$ với gốc tọa độ $o$. Chỉ ra rằng $o_\ast k$ không có giải thức nội xạ hữu hạn nào trong $\mathsf{Mod}(\mathcal{O}_X)$. Dùng giải thức $\cdots \xrightarrow{y} R \xrightarrow{x} R$ của $R/xR$.
:::

::: exercise exr:shfc-lean {level=2 lean=true}
Một bó nhóm abel trên không gian $\{\eta, s\}$ của @ex:shfc-two-point là một đồng cấu `res : S →+ E`, trong đó `S` là nhóm các lát cắt toàn cục. Đoạn mã dưới đây định nghĩa các cấu xạ và bó thác triển bởi 0 của một nhóm `A` tại $\eta$. Chỉ ra rằng các lát cắt toàn cục của bó thác triển này là $0$, và một cấu xạ từ bó này đến một bó $\mathcal{G}$ cũng chính là một đồng cấu từ `A` đến nhóm các lát cắt của $\mathcal{G}$ trên $\{\eta\}$. Thay mỗi `sorry`.

```lean
import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Algebra.Group.PUnit
import Mathlib.Logic.Equiv.Defs

/-- A sheaf of abelian groups on the space with the points `η` and `s`. -/
structure TwoSheaf where
  S : Type
  E : Type
  [groupS : AddCommGroup S]
  [groupE : AddCommGroup E]
  res : S →+ E

attribute [instance] TwoSheaf.groupS TwoSheaf.groupE

/-- A morphism: two homomorphisms that commute with the restriction. -/
structure TwoSheaf.Hom (F G : TwoSheaf) where
  onS : F.S →+ G.S
  onE : F.E →+ G.E
  comm : ∀ x, onE (F.res x) = G.res (onS x)

/-- The extension by zero of a group `A` at the open point. -/
def extendByZero (A : Type) [AddCommGroup A] : TwoSheaf where
  S := PUnit
  E := A
  res := 0

theorem extendByZero_sections (A : Type) [AddCommGroup A] (x : (extendByZero A).S) :
    x = 0 := by sorry

/-- Morphisms from the extension by zero are homomorphisms at the open point. -/
def extendByZeroEquiv (A : Type) [AddCommGroup A] (G : TwoSheaf) :
    TwoSheaf.Hom (extendByZero A) G ≃ (A →+ G.E) := by sorry
```
:::

::: lean exr:shfc-lean
:::

## Cùng trao đổi

1. “Nhóm $H^1(X, \mathcal{F})$ là tập các bài toán có nghiệm ở gần mọi điểm.” Điều gì đúng trong câu này, và khi nào hai bài toán là một?
2. Những kết quả nào của chương này đúng với mọi bó nhóm abel trên mọi không gian, và những kết quả nào cần đến môđun, không gian Noether hoặc lược đồ?
3. Một bó nhão không có đối đồng điều, và một bó tựa mạch lạc hầu như không bao giờ là nhão. Vì sao ta dùng các bó nhão trong các chứng minh mà không dùng trong các ví dụ?

Dự án: mở rộng chương trình của @exr:shfc-four-points cho các không gian $S_n$ của @exr:shfc-chain. Tính $H^i(S_n, \mathbb{F}_p)$ với $n \leq 3$, rồi đặt các ma trận do bạn chọn lên một số mũi tên của $S_2$. Số chiều $\dim H^2$ có thể lớn đến đâu nếu mọi thớ đều có số chiều nhiều nhất là $1$?
