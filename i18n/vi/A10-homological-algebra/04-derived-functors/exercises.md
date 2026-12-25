---
title: "Bài tập"
source: content/A10-homological-algebra/04-derived-functors/exercises.md
source_hash: "e925e97e"
translator: agent
reviewed_by: ""
---

::: exercise exr:drvf-exact {level=1}
Cho $F(M) = M \otimes_{\mathbb{Z}} \mathbb{Q}$ trên các nhóm abel. Tính mọi $R^iF(\mathbb{Z})$ từ giải thức $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$, và so sánh với quy tắc chung cho các hàm tử khớp.
:::

::: exercise exr:drvf-injective {level=1}
Cho $F$ khớp trái.

1. Tính $R^iF(I)$ với một vật nội xạ $I$ từ định nghĩa.
2. Cho $A \oplus A'$ là $F$-acyclic. Chỉ ra rằng $A$ là $F$-acyclic.
:::

::: exercise exr:drvf-constant-tower {level=1}
Cho $M$ là một môđun. Tìm $\lim$ và $R^1\lim$ của tháp với mọi $M_n = M$, trước hết với mọi ánh xạ chuyển tiếp là $1$ và sau đó với mọi ánh xạ chuyển tiếp là $0$.
:::

::: exercise exr:drvf-flasque-sections {level=1}
Cho $\mathcal{F}$ là một bó nhão trên $X$.

1. Cho $U \subseteq V$ là các tập mở. Chỉ ra rằng $\mathcal{F}(V) \to \mathcal{F}(U)$ là toàn ánh.
2. Cho $s \in \mathcal{F}(U)$ và $t \in \mathcal{F}(V)$ trùng nhau trên $U \cap V$. Chỉ ra rằng có một lát cắt trên $X$ mở rộng cả hai.
:::

::: exercise exr:drvf-hom {level=2}
Cho $n \geq 1$ và $F(M) = \operatorname{Hom}(\mathbb{Z}/n \oplus \mathbb{Z}, M)$ trên các nhóm abel. Tìm mọi $R^iF(M)$.
:::

::: exercise exr:drvf-shifting {level=2}
Chứng minh @prop:drvf-shifting.
:::

::: exercise exr:drvf-mittag-leffler {level=2}
Chứng minh @prop:drvf-mittag-leffler. (Gợi ý: cho $M'_n \subseteq M_n$ là ảnh của $M_k$ với $k$ lớn. Xét lần lượt các tháp $M'$ và $M/M'$.)
:::

::: exercise exr:drvf-skyscraper {level=2}
Chỉ ra rằng một bó chọc trời $x_\ast E$ là nhão. Suy ra $H^i(X, x_\ast E)$ với mọi $i$, cả khi điểm $x$ không đóng.
:::

::: exercise exr:drvf-irreducible {level=2}
Một không gian khác rỗng là bất khả quy khi hai tập con mở khác rỗng bất kỳ giao nhau. Chỉ ra rằng một bó hằng trên một không gian bất khả quy là nhão. $H^i(X, A)$ là gì?
:::

::: exercise exr:drvf-discrete {level=2}
Cho $X$ là một không gian rời rạc. Tìm $H^i(X, \mathcal{F})$ với mọi bó $\mathcal{F}$ các nhóm abel.
:::

::: exercise exr:drvf-figure-eight {level=3}
Cho $X \subseteq \mathbb{R}^2$ là hợp của hai đường tròn gặp nhau tại một điểm. Tính $H^i(X, \mathbb{Z})$ với mọi $i$. Câu trả lời là gì với $n$ đường tròn đi qua một điểm và không gặp nhau ở nơi nào khác?
:::

::: exercise exr:drvf-finite-dimensional {level=3}
1. Chỉ ra rằng một tháp các không gian vectơ hữu hạn chiều có $R^1\lim = 0$, với các ánh xạ tuyến tính bất kỳ.
2. Cho $C$ là một tháp các phức không gian vectơ với các ánh xạ chuyển tiếp là toàn ánh, và cho mọi $H^i(C_n)$ hữu hạn chiều. Chỉ ra rằng $H^i(\lim C_n) \cong \lim H^i(C_n)$.
3. Tìm một tháp các không gian vectơ có số chiều đếm được với các ánh xạ đơn ánh và $R^1\lim \neq 0$.
:::

::: exercise exr:drvf-extension-by-zero {level=3}
Cho $U \subseteq X$ là tập mở với phần bù đóng $i\colon Z \to X$, và cho $\mathcal{F}$ là một bó nhóm abel trên $X$. Cho $j_!(\mathcal{F}|_U)$ là hạt nhân của $\mathcal{F} \to i_\ast(\mathcal{F}|_Z)$.

1. Chỉ ra rằng $0 \to j_!(\mathcal{F}|_U) \to \mathcal{F} \to i_\ast(\mathcal{F}|_Z) \to 0$ là khớp, và tìm các thớ của bó thứ nhất.
2. Viết dãy khớp dài của nó với các nhóm $H^n(X, \mathcal{F})$ và $H^n(Z, \mathcal{F})$.
3. Cho $X = [0, 1]$, $U = (0, 1)$ và $\mathcal{F} = \underline{\mathbb{Z}}$. Chỉ ra rằng $H^1(X, j_!(\mathcal{F}|_U)) \cong \mathbb{Z}$, và so sánh với $H^1(U, \mathbb{Z})$.
:::

::: exercise exr:drvf-products {level=3}
Cho $\mathcal{A}$ và $\mathcal{B}$ có các tích, cho các tích là khớp trong cả hai, và cho $\mathcal{A}$ có đủ vật nội xạ. Cho $F\colon \mathcal{A} \to \mathcal{B}$ khớp trái, và giả sử $F$ giao hoán với các tích. Chỉ ra rằng $R^iF(\prod_j A_j) \cong \prod_j R^iF(A_j)$. Bước nào hỏng nếu các tích không khớp trong $\mathcal{A}$?
:::

::: exercise exr:drvf-countable {level=4 source=gray1966}
Cho $M$ là một tháp các nhóm abel đếm được không thỏa điều kiện Mittag-Leffler.

1. Chỉ ra rằng có một nhóm đếm được $G$ và một dây chuyền giảm $G \supseteq A_1 \supseteq A_2 \supseteq \cdots$ các nhóm con không bao giờ trở thành hằng, sao cho $R^1\lim M_n$ đi toàn ánh lên $R^1\lim A_k$.
2. Chỉ ra rằng $R^1\lim A_k$ là đối hạt nhân của $G \to \lim G/A_k$, và rằng nó không đếm được. Vậy $R^1\lim$ của một tháp các nhóm abel đếm được là $0$ hoặc không đếm được.
3. Dự án. Định nghĩa $R^1\lim$ như một tập hợp cho các tháp gồm các nhóm không nhất thiết giao hoán, là các quỹ đạo của một tác động của $\prod G_n$ lên chính nó. Phần nào của chứng minh còn lại?
:::

::: exercise exr:drvf-directed {level=4 source=mitchell1973}
Cho $I$ là một tập định hướng. Một hệ ngược trên $I$ là một hàm tử $M\colon I^{\mathrm{op}} \to \mathsf{Ab}$. Các hệ như vậy có đủ vật nội xạ.

1. Cho $I$ có một phần tử lớn nhất. Chỉ ra rằng $R^i\lim = 0$ với $i > 0$.
2. Cho $i_0 \leq i_1 \leq \cdots$ là một dãy trong $I$ sao cho mỗi phần tử của $I$ ở dưới một $i_n$ nào đó. Chỉ ra rằng phép thu hẹp về dãy này là khớp và có một liên hợp trái khớp. Suy ra rằng $R^i\lim = 0$ với $i \geq 2$.
3. Dự án. Mitchell chỉ ra rằng bậc cuối cùng mà tại đó $R^i\lim$ có thể khác không phụ thuộc như thế nào vào lực lượng nhỏ nhất $\aleph_n$ của một tập con giống như dãy trong phần 2. Đọc chứng minh của ông. Nó nói gì về các tập chỉ số có lực lượng continuum?
:::

::: exercise exr:drvf-compute-finite {level=2 compute=true}
Tính $H^i(X, \mathbb{F}_2)$ với mọi không gian tôpô $X$ có không quá bốn điểm. Trước hết, chỉ ra rằng hai điểm có cùng các lân cận mở có thể được thay bằng một điểm. Sau đó liệt kê các thứ tự bộ phận và dùng @alg:drvf-finite-space. Với các không gian nào thì có một nhóm bậc dương khác $0$?
:::

::: exercise exr:drvf-lean-zero {level=2 lean=true}
Mathlib viết $R^iF$ là `F.rightDerived i`. Chỉ ra rằng $R^0F$ là $F$ với một hàm tử khớp trái.

```lean
import Mathlib

open CategoryTheory

example {C D : Type*} [Category C] [Category D] [Abelian C] [Abelian D]
    [EnoughInjectives C] (F : C ⥤ D) [F.Additive]
    [Limits.PreservesFiniteLimits F] :
    Nonempty (F.rightDerived 0 ≅ F) := by
  sorry
```
:::

::: lean exr:drvf-lean-zero
:::
