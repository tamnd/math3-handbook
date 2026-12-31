---
title: Bổ sung đầy đủ Rezk
source: content/F11-homotopy-type-theory/11-structure-identity-principle/08-sipr-rezk.md
source_hash: "74398f7d"
translator: agent
reviewed_by: ""
---

Tiền phạm trù $\mathcal{F}$ có đúng các cấu xạ nhưng có quá ít đường, và $\mathsf{FinSet}$ sửa điều đó. Mọi tiền phạm trù đều có một cách sửa như vậy. Mục này dựng nó bên trong các tiền bó, với bổ đề Yoneda làm công cụ.

Cố định một tiền phạm trù $\mathcal{A}$ có các vật và các cấu xạ đều nằm trong $\mathcal{U}_i$. Một *tiền bó* trên $\mathcal{A}$ là một hàm tử $\mathcal{A}^{\mathrm{op}} \to \mathsf{Set}_i$. Các tiền bó tạo thành tiền phạm trù $\mathrm{PSh}(\mathcal{A}) := \mathrm{Fun}(\mathcal{A}^{\mathrm{op}}, \mathsf{Set}_i)$. Các vật của nó nằm trong $\mathcal{U}_{i+1}$, vì các vật của $\mathsf{Set}_i$ nằm ở đó, và các cấu xạ của nó nằm trong $\mathcal{U}_i$. Theo @thm:sipr-sets-univalent và @thm:sipr-functors-univalent, nó là một phạm trù đơn trị; điều này dùng tiên đề đơn trị cho $\mathcal{U}_i$ và cho $\mathcal{U}_{i+1}$.

## Bổ đề Yoneda

Với $a : \mathcal{A}_0$, tiền bó $\mathsf{y}(a)$ đưa $c$ tới tập hợp $\mathrm{hom}(c, a)$ và đưa một cấu xạ $f : \mathrm{hom}(c, d)$ của $\mathcal{A}$ tới ánh xạ $g \mapsto g \circ f$ từ $\mathrm{hom}(d, a)$ tới $\mathrm{hom}(c, a)$. Một cấu xạ $k : \mathrm{hom}(a, b)$ cho phép biến đổi tự nhiên $\mathsf{y}(k)$ với các thành phần $g \mapsto k \circ g$. Các luật của hàm tử đúng nhờ tính kết hợp, các luật đơn vị và tính ngoại diên của hàm. Đây là *phép nhúng Yoneda* $\mathsf{y} : \mathcal{A} \to \mathrm{PSh}(\mathcal{A})$.

::: lemma lem:sipr-yoneda (Bổ đề Yoneda) {lean="none: Mathlib has it as CategoryTheory.yonedaEquiv and proves that CategoryTheory.yoneda is fully faithful; no tie in math3-lean yet"}
Cho $P$ là một tiền bó trên $\mathcal{A}$ và $a : \mathcal{A}_0$.

1. Ánh xạ $\gamma \mapsto \gamma_a(1_a)$ từ $\mathrm{hom}(\mathsf{y}(a), P)$ tới $P(a)$ là một tương đương.
2. Hàm tử $\mathsf{y}$ đầy đủ và trung thành.

Chứng minh dùng tính ngoại diên của hàm cho $\mathcal{U}_i$.
:::

::: proof
Phần 1. Với $x : P(a)$, định nghĩa $\theta(x)$ bởi $\theta(x)_c(f) := P(f)(x)$ với $f : \mathrm{hom}(c, a)$. Nó là tự nhiên: với $g : \mathrm{hom}(d, c)$, ta có $\theta(x)_d(f \circ g) = P(f \circ g)(x) = P(g)(P(f)(x))$, theo luật hàm tử của $P$, luật này đảo ngược thứ tự. Ta chỉ ra rằng $\theta$ là một nghịch đảo cùng với hai đồng luân. Thứ nhất, $\theta(x)_a(1_a) = P(1_a)(x) = x$. Thứ hai, cho $\gamma : \mathrm{hom}(\mathsf{y}(a), P)$ và $f : \mathrm{hom}(c, a)$. Tính tự nhiên của $\gamma$ tại $f$, áp dụng cho $1_a$, cho
$$ P(f)(\gamma_a(1_a)) = \gamma_c(1_a \circ f) = \gamma_c(f). $$
Vậy $\theta(\gamma_a(1_a))$ và $\gamma$ có các thành phần bằng nhau, và chúng bằng nhau theo tính ngoại diên của hàm. Phần 2 của @lem:eqvt-biinv-inverse kết thúc phần 1.

Phần 2. Lấy $P := \mathsf{y}(b)$, và gọi ánh xạ của phần 1 là $Y$. Với $k : \mathrm{hom}(a, b)$, ta được $Y(\mathsf{y}(k)) = k \circ 1_a = k$. Vậy $Y \circ \mathsf{y}_{a,b}$ đồng luân với ánh xạ đồng nhất. Vì $Y$ và ánh xạ đồng nhất là các tương đương nên $\mathsf{y}_{a,b}$ cũng vậy, theo @lem:eqvt-homotopic-equivalence và phần 2 của @prop:eqvt-two-of-three.
:::

## Bổ sung đầy đủ

::: proposition prop:sipr-rezk (Bổ sung đầy đủ Rezk) {lean="none: the statement is about univalent categories, which the proof irrelevant equality of Lean cannot express; no tie in math3-lean yet"}
Cho $\widehat{\mathcal{A}}$ là phạm trù con đầy của $\mathrm{PSh}(\mathcal{A})$ trên các tiền bó $P$ có $\| \sum_{a : \mathcal{A}_0} (\mathsf{y}(a) \cong P) \|$. Khi đó:

1. $\widehat{\mathcal{A}}$ là một phạm trù đơn trị, với các vật trong $\mathcal{U}_{i+1}$ và các cấu xạ trong $\mathcal{U}_i$;
2. hàm tử $I : \mathcal{A} \to \widehat{\mathcal{A}}$ với $I(a) := (\mathsf{y}(a), |(a, 1_{\mathsf{y}(a)})|)$ và $I(k) := \mathsf{y}(k)$ là đầy đủ và trung thành, đồng thời toàn ánh cốt yếu.

Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_i$ và cho $\mathcal{U}_{i+1}$.
:::

::: proof
Phần 1. Việc đẳng cấu theo nghĩa tồn tại thuần túy với một $\mathsf{y}(a)$ nào đó là một mệnh đề, theo @def:trnc-propositional. Vậy @lem:sipr-full-subcategory áp dụng được cho phạm trù đơn trị $\mathrm{PSh}(\mathcal{A})$.

Phần 2. Các cấu xạ của $\widehat{\mathcal{A}}$ là các cấu xạ của $\mathrm{PSh}(\mathcal{A})$, nên $I$ đầy đủ và trung thành theo phần 2 của @lem:sipr-yoneda. Cho $(P, s)$ là một vật của $\widehat{\mathcal{A}}$. Đích $\| \sum_a (I(a) \cong (P, s)) \|$ là một mệnh đề. Theo @cor:trnc-recursion áp dụng cho $s$, chỉ cần đưa mỗi $(a, h)$ với $h : \mathsf{y}(a) \cong P$ tới $|(a, h)|$. Ở đây $h$ là một đẳng cấu $I(a) \cong (P, s)$, vì các cấu xạ là như nhau.
:::

Một phạm trù đơn trị $\widehat{\mathcal{A}}$ cùng với một hàm tử đầy đủ và trung thành, đồng thời toàn ánh cốt yếu, từ $\mathcal{A}$ là một **bổ sung đầy đủ Rezk** (Rezk completion) của $\mathcal{A}$. Một hàm tử như vậy được gọi là một *tương đương yếu*. Bổ sung đầy đủ có một tính chất phổ dụng; ở đây ta chỉ phát biểu mà không chứng minh nó [@hottbook2013, Section 9.9]. Cho $\mathcal{B}$ là một phạm trù đơn trị. Khi đó phép hợp thành với $I$ cho một hàm tử $\mathrm{Fun}(\widehat{\mathcal{A}}, \mathcal{B}) \to \mathrm{Fun}(\mathcal{A}, \mathcal{B})$ là một tương đương trên các vật và trên mỗi tập hợp các cấu xạ. Vậy mỗi hàm tử từ $\mathcal{A}$ tới một phạm trù đơn trị mở rộng được tới $\widehat{\mathcal{A}}$ theo một cách duy nhất. Ahrens, Kapulkin và Shulman đã chứng minh các kết quả này [@ahrens2015].

Hai ví dụ cho thấy bổ sung đầy đủ thêm vào những gì.

1. *Các tập hữu hạn.* Hàm tử $J : \mathcal{F} \to \mathsf{FinSet}$ của @sec:sipr-equivalences là một tương đương yếu vào một phạm trù đơn trị. Vậy $\mathsf{FinSet}$ là một bổ sung đầy đủ Rezk của $\mathcal{F}$, và theo tính chất phổ dụng, nó trùng với $\widehat{\mathcal{F}}$ sai khác một tương đương tiền phạm trù.
2. *Một nhóm.* Cho $G$ là một nhóm có tập nền trong $\mathcal{U}_i$. Một tiền bó trên $\mathbf{B}G$ là một tập hợp cùng với một tác động phải của $G$. Tiền bó $\mathsf{y}(\star)$ là tập nền của $G$, trên đó $G$ tác động bằng phép nhân phải. Các vật của $\widehat{\mathbf{B}G}$ là các $G$-tập đẳng cấu với nó theo nghĩa tồn tại thuần túy. Hai vật bất kỳ bằng nhau theo nghĩa tồn tại thuần túy, và các vòng tại $I(\star)$ ứng với các tự đẳng cấu của $\mathsf{y}(\star)$. Theo @lem:sipr-yoneda, đó là các cấu xạ $\star \to \star$, tức là các phần tử của $G$. @fig:sipr-rezk so sánh $\mathbf{B}G$ với bổ sung đầy đủ của nó.

::: figure fig:sipr-rezk {fig=f11-sipr-rezk width=0.85}
Tiền phạm trù $\mathbf{B}G$ với $G = \mathbb{Z}/3$ và bổ sung đầy đủ Rezk của nó. Bên trái là một vật với ba đẳng cấu $0, 1, 2$ và không có vòng nào khác $\mathrm{refl}$. Bên phải là vật $I(\star)$ với ba vòng, mỗi vòng ứng với một đẳng cấu, trong đó $0$ cho $\mathrm{refl}$. Hàm tử $I$ biến các đẳng cấu thành các đường.
:::

Trong ví dụ thứ hai, bổ sung đầy đủ có cùng các cấu xạ như $\mathbf{B}G$, và kiểu các vật của nó chỉ có một điểm, sai khác các đường theo nghĩa tồn tại thuần túy, với các vòng là $G$. Bổ sung đầy đủ đã biến các đẳng cấu của $\mathbf{B}G$ thành các đường. Phép dựng này nâng bậc vũ trụ của các vật lên một, từ $\mathcal{U}_i$ lên $\mathcal{U}_{i+1}$. Cuốn sách [@hottbook2013, Section 9.9] cho một phép dựng thứ hai bằng một kiểu quy nạp bậc cao, phép dựng này vẫn nằm trong vũ trụ của $\mathcal{A}$.

::: check chk:sipr-rezk

1. Vì sao nói chung $I_0 : \mathcal{A}_0 \to \widehat{\mathcal{A}}_0$ không phải là một tương đương?
2. Cho $\mathcal{A}$ đơn trị. @thm:sipr-fully-faithful nói gì về $I$?
3. Trong ví dụ thứ hai, vì sao một vòng tại $I(\star)$ cho một phần tử của $G$?
:::
