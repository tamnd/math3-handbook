---
title: Bài tập
source: content/F6-category-theory/10-monoidal-closed/exercises.md
source_hash: "21142aec"
translator: agent
reviewed_by: ""
---

::: exercise exr:mcc-set-sum {level=1}
Chứng minh rằng $(\mathsf{Set}, +, \varnothing)$ là một phạm trù monoidal, trong đó $A + B = (\{0\} \times A) \cup (\{1\} \times B)$. Hãy viết phép kết hợp và các phép đơn vị trên các phần tử, và kiểm tra tam giác trên các phần tử của $(A + \varnothing) + B$.
:::

::: exercise exr:mcc-set-monoid {level=1}
Trên $M = \{0, 1, 2\}$, đặt $\mu(a, b) = \max(a, b)$ và $\eta(\ast) = 0$. Hãy kiểm tra ba phương trình của @def:mcc-monoid-object trong $(\mathsf{Set}, \times, 1)$ trên các phần tử. Sau đó chứng minh rằng $\mu(a, b) = \min(a, b)$ với $\eta(\ast) = 0$ không thỏa mãn một trong số chúng.
:::

::: exercise exr:mcc-set-hom {level=1}
Trong phạm trù đóng Descartes $\mathsf{Set}$, chứng minh rằng $B^1 \cong B$, $1^A \cong 1$ và $B^{\varnothing} \cong 1$. $B^A$ có bao nhiêu phần tử khi $|A| = 2$ và $|B| = 3$? Hãy tìm $\operatorname{ev}(g, 1)$ cho ánh xạ $g$ với $g(0) = 2$ và $g(1) = 0$.
:::

::: exercise exr:mcc-discrete {level=1}
Cho $(M, \cdot, e)$ là một vị nhóm. Chứng minh rằng phạm trù rời rạc trên $M$ với $m \otimes n = m \cdot n$ và $I = e$ là một phạm trù monoidal ngặt. Chứng minh rằng trên nó tồn tại một phép bện khi và chỉ khi $M$ giao hoán, và khi đó phép bện là duy nhất.
:::

::: exercise exr:mcc-set-pentagon {level=2}
Trong $(\mathsf{Set}, \times, 1)$, đặt $\alpha$ là ánh xạ $((a, b), c) \mapsto (a, (b, c))$. Chứng minh rằng $\alpha$ là tự nhiên, và nó là phép biến đổi tự nhiên duy nhất từ $(- \times -) \times -$ tới $- \times (- \times -)$. Gợi ý: hãy tìm thành phần tại ba tập một phần tử, và dùng các ánh xạ từ một tập một phần tử. Suy ra ngũ giác theo cùng cách đó.
:::

::: exercise exr:mcc-matrix-algebra {level=2}
Cho $M_2(K)$ là không gian các ma trận $2 \times 2$, với cơ sở gồm các ma trận đơn vị cơ sở $E_{ij}$. Hãy tìm ánh xạ tuyến tính $\mu \colon M_2(K) \otimes M_2(K) \to M_2(K)$ của phép nhân ma trận trên cơ sở $E_{ij} \otimes E_{kl}$, và ánh xạ $\eta \colon K \to M_2(K)$. Kiểm tra các luật đơn vị của @def:mcc-monoid-object trên cơ sở.
:::

::: exercise exr:mcc-cat-ccc {level=2}
Chứng minh rằng $\mathsf{Cat}$ là đóng Descartes, với $\mathcal{B}^{\mathcal{A}} = [\mathcal{A}, \mathcal{B}]$. Hãy định nghĩa $\operatorname{ev} \colon [\mathcal{A}, \mathcal{B}] \times \mathcal{A} \to \mathcal{B}$ trên vật và trên cấu xạ, và kiểm tra rằng nó là một hàm tử nhờ luật hoán đổi (@thm:fnt-interchange). Với một hàm tử $F \colon \mathcal{X} \times \mathcal{A} \to \mathcal{B}$, hãy định nghĩa $\hat{F}$.
:::

::: exercise exr:mcc-sign-unique {level=2}
Cho $c$ là một phần tử khác không của $K$. Trên các không gian vectơ phân bậc, đặt $\sigma_{V, W}(v \otimes w) = c^{|v| |w|} \, w \otimes v$ với $v$ và $w$ thuần nhất. Chứng minh rằng $\sigma$ là một đẳng cấu tự nhiên, và các lục giác đúng khi và chỉ khi $c^2 = 1$. Gợi ý: các bậc cộng theo modulo $2$.
:::

::: exercise exr:mcc-zero-initial {level=2}
Cho $\mathcal{C}$ là một phạm trù đóng Descartes có một vật đầu $0$. Chứng minh trực tiếp từ @eq:mcc-closed rằng $0 \times X$ là vật đầu với mỗi $X$. Suy ra mỗi cấu xạ $f \colon X \to 0$ là một đẳng cấu.
:::

::: exercise exr:mcc-prove-vect-closed {level=3}
Chứng minh @thm:mcc-vect-closed cho các không gian hữu hạn chiều có cơ sở. Đặt $\dim U = m$, $\dim V = n$ và $\dim W = p$. Chứng minh rằng ma trận của $h \colon U \otimes V \to W$ là một ma trận $p \times m n$, ma trận của $\varphi(h) \colon U \to \operatorname{Hom}(V, W)$ là một ma trận $p n \times m$, và $\varphi$ chuyển các phần tử của ma trận này sang ma trận kia.
:::

::: exercise exr:mcc-prove-set-ccc {level=3}
Chứng minh @thm:mcc-set-ccc từ @def:mcc-cartesian-closed. Với $f \colon X \times A \to B$, chứng minh rằng $\hat{f}(x)(a) = f(x, a)$ thỏa mãn @eq:mcc-transpose, và nó là ánh xạ duy nhất thỏa mãn điều đó.
:::

::: exercise exr:mcc-prove-presheaf {level=3}
Hãy hoàn thành chứng minh của @thm:mcc-presheaf-ccc. Chứng minh rằng $G^F$ là một tiền bó, $\operatorname{ev}$ là tự nhiên, $\hat{h}$ và $\check{g}$ là các phép biến đổi tự nhiên, và chúng là nghịch đảo của nhau. Sau đó tìm $G^F$ khi $\mathcal{C}$ là phạm trù $0 \to 1$ với một cấu xạ không phải là cấu xạ đồng nhất.
:::

::: exercise exr:mcc-prove-monads {level=3}
Chứng minh rằng một cấu xạ giữa các vật vị nhóm $\theta \colon (T, \mu, \eta) \to (T', \mu', \eta')$ trong $([\mathcal{C}, \mathcal{C}], \circ, 1_{\mathcal{C}})$ là một phép biến đổi tự nhiên với $\theta_X \circ \mu_X = \mu'_X \circ T'(\theta_X) \circ \theta_{T(X)}$ và $\theta_X \circ \eta_X = \eta'_X$. Với các vị nhóm $M$ và $N$, chứng minh rằng mỗi đồng cấu $M \to N$ cho một cấu xạ như vậy từ $M \times -$ tới $N \times -$.
:::

::: exercise exr:mcc-prove-distributive {level=3}
Chứng minh @prop:mcc-distributive bằng bổ đề Yoneda. Hãy tìm các song ánh, tự nhiên theo $X$,
$$ \mathcal{C}((A + B) \times C, X) \cong \mathcal{C}(A \times C, X) \times \mathcal{C}(B \times C, X) \cong \mathcal{C}((A \times C) + (B \times C), X) , $$
và kiểm tra rằng hợp thành của chúng đến từ cấu xạ trong phát biểu.
:::

::: exercise exr:mcc-coherence {level=4 source=maclane1963natural}
Chứng minh phần thứ nhất của @thm:mcc-coherence cho các từ không có $I$. Chứng minh rằng hai đường đi gồm các bước bằng $\alpha$ từ một từ tới từ đặt ngoặc về bên phải cho cùng một cấu xạ. Dùng quy nạp theo một độ đo của từ mà mỗi bước làm giảm. Dùng ngũ giác cho các bước chồng lên nhau.
:::

::: exercise exr:mcc-lambek-scott {level=4 source=lambek1986}
Cho $\mathcal{T}$ là phạm trù có các vật là các kiểu của @sec:mcc-lambda và các cấu xạ $A \to B$ là các số hạng $x : A \vdash t : B$ sai khác các phương trình. Chứng minh rằng $\mathcal{T}$ là đóng Descartes, với $B^A = A \to B$. Sau đó chứng minh rằng phép diễn giải $[-]$ trong một phạm trù đóng Descartes $\mathcal{C}$ là hàm tử duy nhất $\mathcal{T} \to \mathcal{C}$ bảo toàn cấu trúc và nhận các giá trị đã chọn trên các kiểu cơ sở.
:::

::: exercise exr:mcc-compute {level=2 compute=true}
Với gói `monoidal`, hãy lấy các ma trận ngẫu nhiên $a$, $b$ và $c$ có các phần tử hữu tỉ nhỏ và cỡ tới $3 \times 3$. Kiểm tra tính tự nhiên $\alpha \circ ((a \otimes b) \otimes c) = (a \otimes (b \otimes c)) \circ \alpha$ bằng `Kron`, `Mul` và `Assoc`, tính tự nhiên của phép đổi chỗ bằng `Natural`, và ngũ giác cùng các lục giác với các số chiều phân bậc ngẫu nhiên. Sau đó kiểm tra $|Z^{X \times Y}| = |(Z^Y)^X|$ với mọi tập có nhiều nhất $3$ phần tử, bằng `Curry`.
:::

::: exercise exr:mcc-lean {level=2 lean=true}
Trong Mathlib, một phạm trù monoidal đóng có hom trong `ihom A`, một liên hợp phải của `tensorLeft A`, tức hàm tử $A \otimes -$, và `ihom.adjunction A` là phép liên hợp. Hãy chứng minh song ánh của @eq:mcc-closed ở dạng này.

```lean
import Mathlib.CategoryTheory.Monoidal.Closed.Basic
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] [MonoidalClosed C] (A X Y : C) :
    (A ⊗ X ⟶ Y) ≃ (X ⟶ (ihom A).obj Y) := by
  sorry
```
:::

::: lean exr:mcc-lean
:::

## Cùng trao đổi

- Phép kết hợp của $\mathsf{Set}$ là “hiển nhiên”, vậy mà định nghĩa vẫn đòi nó như một dữ liệu. Hãy thảo luận điều gì sai nếu một cuốn sách đồng nhất $(A \times B) \times C$ với $A \times (B \times C)$ như các tập hợp.
- Câu “một đơn tử là một vị nhóm trong phạm trù các tự hàm tử” là một câu đùa nổi tiếng. Hãy giải thích nó cho một người bạn biết vị nhóm và đơn tử danh sách, và nói rõ mỗi từ nghĩa là gì.
- Một dự án nhỏ: với gói `monoidal`, hãy dựng bện ba sợi $s_1 s_2 s_1$ như một tích các phép bện trên $V \otimes V \otimes V$ theo quy tắc dấu, và so sánh nó với $s_2 s_1 s_2$.
