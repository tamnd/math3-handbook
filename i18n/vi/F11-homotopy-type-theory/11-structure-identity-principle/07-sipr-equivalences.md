---
title: Tương đương không cần tiên đề chọn
source: content/F11-homotopy-type-theory/11-structure-identity-principle/07-sipr-equivalences.md
source_hash: "9a5782c5"
translator: agent
reviewed_by: ""
---

Trong lý thuyết phạm trù dựa trên tập hợp, một hàm tử đầy đủ và trung thành, đồng thời toàn ánh cốt yếu, có một nghịch đảo chỉ sai khác một đẳng cấu, nhưng chứng minh chọn một tạo ảnh cho mỗi vật. Cuốn sách [@hottbook2013, Section 9.4] ghi nhận rằng ở đó, phát biểu này tương đương với tiên đề chọn. Với các phạm trù đơn trị, không cần chọn: tạo ảnh là duy nhất, nên có thể định nghĩa nó. Mục này chứng minh điều đó, và dùng các tập hữu hạn để chỉ ra rằng tính đơn trị của nguồn là quan trọng.

## Hàm tử đầy đủ và trung thành

Cho $F : \mathcal{A} \to \mathcal{B}$ là một hàm tử giữa các tiền phạm trù.

1. $F$ là *đầy đủ và trung thành* nếu mỗi ánh xạ $F_{a,a'} : \mathrm{hom}(a, a') \to \mathrm{hom}(F(a), F(a'))$ là một tương đương.
2. $F$ là *toàn ánh cốt yếu* nếu với mỗi $b : \mathcal{B}_0$, tồn tại thuần túy một vật $a$ cùng với một đẳng cấu $F(a) \cong b$, nghĩa là $\| \sum_{a : \mathcal{A}_0} (F(a) \cong b) \|$ có một phần tử.

Một hàm tử đầy đủ và trung thành cũng phản ánh đẳng cấu. Nếu $F(f)$ có nghịch đảo $k$ thì $F_{a,a'}^{-1}(k)$ là một nghịch đảo của $f$, vì $F$ đưa cả hai cấu xạ hợp thành tới các cấu xạ đồng nhất, và $F_{a,a}$ và $F_{a',a'}$ là đơn ánh. Vậy $F$ cho một tương đương $(a \cong a') \simeq (F(a) \cong F(a'))$.

::: theorem thm:sipr-fully-faithful (Hàm tử đầy đủ và trung thành, đồng thời toàn ánh cốt yếu) {lean="none: Mathlib has the class CategoryTheory.Functor.IsEquivalence and the noncomputable Functor.asEquivalence, which picks a preimage of each object by choice; the version without choice needs univalent categories; no tie in math3-lean yet"}
Cho $\mathcal{A}$ là một phạm trù đơn trị, $\mathcal{B}$ là một tiền phạm trù và $F : \mathcal{A} \to \mathcal{B}$ là một hàm tử đầy đủ và trung thành, đồng thời toàn ánh cốt yếu. Khi đó $F$ là một tương đương tiền phạm trù (@def:sipr-functor). Chứng minh không dùng tiên đề chọn và không dùng tiên đề nào ngoài tính đơn trị của $\mathcal{A}$.
:::

::: proof
Kế hoạch: chỉ ra rằng mỗi kiểu $E(b) := \sum_{a : \mathcal{A}_0} (F(a) \cong b)$ là một mệnh đề; lấy một phần tử của nó từ tính toàn ánh cốt yếu; dựng hàm tử nghịch đảo từ các phần tử này.

Bước 1. Cho $(a, h)$ và $(a', h')$ là các phần tử của $E(b)$. Đẳng cấu $h'^{-1} \circ h : F(a) \cong F(a')$ là $F(g)$ với một đẳng cấu duy nhất $g : a \cong a'$, vì $F$ đầy đủ và trung thành. Đặt $p := \mathrm{isotoid}(g) : a = a'$; bước này dùng việc $\mathcal{A}$ đơn trị. Theo @thm:pths-sigma-paths, còn phải chỉ ra rằng $\mathrm{transport}^{x \mapsto F(x) \cong b}(p, h) = h'$. Theo phần 2 của @prop:sipr-isomorphism-property, chỉ cần so sánh các cấu xạ. Cấu xạ của đẳng cấu được vận chuyển là kết quả của phép vận chuyển $h$ (phần 4 của @prop:pths-transport-laws, với phép chiếu thứ nhất). Phần 3 của @prop:pths-transport-laws và phần 3 của @lem:sipr-idtoiso-laws cho
$$ \mathrm{transport}^{x \mapsto \mathrm{hom}(F(x), b)}(p, h) = h \circ \mathrm{idtoiso}(\mathrm{ap}_{F_0}(p))^{-1}. $$
Một phép quy nạp đường theo $p$ cho $\mathrm{idtoiso}(\mathrm{ap}_{F_0}(p)) = F(\mathrm{idtoiso}(p))$, vì $F(1_a) = 1_{F(a)}$. Ở đây $F(\mathrm{idtoiso}(p)) = F(g) = h'^{-1} \circ h$. Vậy vế phải là $h \circ h^{-1} \circ h' = h'$. Do đó $E(b)$ là một mệnh đề.

Bước 2. Tính toàn ánh cốt yếu cho một phần tử của $\| E(b) \|$. Theo @cor:trnc-recursion, áp dụng cho ánh xạ đồng nhất của mệnh đề $E(b)$, ta được một phần tử của $E(b)$. Gọi nó là $(G(b), \varepsilon_b)$, với $\varepsilon_b : F(G(b)) \cong b$.

Bước 3. Hàm tử $G$. Với $k : \mathrm{hom}(b, b')$, đặt
$$ G(k) := F_{G(b), G(b')}^{-1}\bigl(\varepsilon_{b'}^{-1} \circ k \circ \varepsilon_b\bigr). $$
Khi đó $F(G(k)) = \varepsilon_{b'}^{-1} \circ k \circ \varepsilon_b$. Cả hai luật của hàm tử đều đúng sau khi áp dụng $F$, và $F$ là đơn ánh trên các cấu xạ, nên chúng đúng. Cùng phép tính đó cho thấy $\varepsilon$ là tự nhiên: $\varepsilon_{b'} \circ F(G(k)) = k \circ \varepsilon_b$.

Bước 4. Phép biến đổi $\eta : 1_{\mathcal{A}} \Rightarrow G F$. Đặt $\eta_a := F_{a, G(F(a))}^{-1}(\varepsilon_{F(a)}^{-1})$. Nó là một đẳng cấu vì $F$ phản ánh đẳng cấu. Với $f : \mathrm{hom}(a, a')$, cả $F(G(F(f)) \circ \eta_a)$ lẫn $F(\eta_{a'} \circ f)$ đều bằng $\varepsilon_{F(a')}^{-1} \circ F(f)$. Vậy $\eta$ là tự nhiên, cũng vì $F$ là đơn ánh trên các cấu xạ.
:::

Chứng minh không bao giờ chọn. Bước 1 là chỗ tính đơn trị phát huy tác dụng: hai tạo ảnh của $b$ được nối bởi một đường, nên “một tạo ảnh” là duy nhất và Bước 2 định nghĩa nó.

## Các tập hữu hạn và khung của chúng

Cho $\mathsf{FinSet}$ là tiền phạm trù có các vật là các tập hợp $X$ trong $\mathcal{U}_0$ cùng với một phần tử của $\| \sum_{n : \mathbb{N}} (X \simeq \mathrm{Fin}(n)) \|$, và có mọi ánh xạ làm các cấu xạ. Nó là đơn trị, theo bổ đề tiếp theo và @thm:sipr-sets-univalent.

::: lemma lem:sipr-full-subcategory (Phạm trù con đầy) {lean="none: Mathlib has CategoryTheory.ObjectProperty.FullSubcategory, whose objects carry proofs of a Prop; the univalence part has no counterpart; no tie in math3-lean yet"}
Cho $\mathcal{A}$ là một phạm trù đơn trị và $Q : \mathcal{A}_0 \to \mathcal{U}$ là một họ các mệnh đề. Cho $\mathcal{A}_Q$ có các vật $\sum_{a} Q(a)$, cùng với các cấu xạ, các cấu xạ đồng nhất và các cấu xạ hợp thành của $\mathcal{A}$. Khi đó $\mathcal{A}_Q$ là một phạm trù đơn trị. Chứng minh không dùng tiên đề nào.
:::

::: proof
Vì $\mathcal{A}_Q$ có các cấu xạ của $\mathcal{A}$, các kiểu $(a, s) \cong (b, t)$ trong $\mathcal{A}_Q$ và $a \cong b$ trong $\mathcal{A}$ là như nhau. Ánh xạ $\mathrm{ap}_{\mathrm{pr}_1}$ từ $(a, s) = (b, t)$ tới $a = b$ là một tương đương theo @prop:ntyp-subtype-paths, và $\mathrm{idtoiso}$ của $\mathcal{A}$ cũng vậy. Bằng quy nạp đường, $\mathrm{idtoiso}$ của $\mathcal{A}_Q$ đồng luân với ánh xạ hợp thành của chúng: tại $\mathrm{refl}$, cả hai đều cho $1_a$. @prop:eqvt-two-of-three và @lem:eqvt-homotopic-equivalence kết thúc chứng minh.
:::

Tiền phạm trù $\mathcal{F}$ của @ex:sipr-precategory-examples có một vật $n$ cho mỗi kích thước. Hàm tử $J : \mathcal{F} \to \mathsf{FinSet}$ đưa $n$ tới $\mathrm{Fin}(n)$ và đưa mỗi ánh xạ tới chính nó. Nó đầy đủ và trung thành, vì các cấu xạ là cùng các ánh xạ đó. Nó là toàn ánh cốt yếu, vì một tương đương $X \simeq \mathrm{Fin}(n)$ cho một đẳng cấu $J(n) \cong X$. Nhưng $\mathcal{F}$ không đơn trị (@ex:sipr-univalent-examples), và kết luận của @thm:sipr-fully-faithful không đúng, như @fig:sipr-skeleton gợi ý.

::: figure fig:sipr-skeleton {fig=f11-sipr-skeleton width=0.85}
Khung $\mathcal{F}$ và các tập hữu hạn. Bên trái là các vật $0, 1, 2, 3$ của $\mathcal{F}$; phép đổi chỗ là một đẳng cấu $2 \cong 2$ nhưng không cho vòng nào tại $2$. Bên phải là các tập hữu hạn; phép đổi chỗ của $\mathrm{Fin}(2)$ cho vòng $\mathrm{ua}(\mathrm{exch})$. Hàm tử $J$ đưa $n$ tới $\mathrm{Fin}(n)$.
:::

::: proposition prop:sipr-skeleton (Khung không có nghịch đảo) {lean="none: the proof uses univalence, which contradicts the proof irrelevant equality of Lean; no tie in math3-lean yet"}
Không có cặp nào gồm một ánh xạ $G_0 : \mathsf{FinSet}_0 \to \mathbb{N}$ và một họ các đẳng cấu $\varepsilon_X : \mathrm{Fin}(G_0(X)) \cong X$. Nói riêng, $J$ không phải là một tương đương tiền phạm trù. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_0$.
:::

::: proof
Cho $G_0$ và $\varepsilon$. Kiểu $\mathbf{2}$ là một tập hợp có một tương đương tới $\mathrm{Fin}(2)$, nên nó cho một vật $\mathbf{2}$ của $\mathsf{FinSet}$. Đường $\mathrm{ua}(\mathrm{exch}) : \mathbf{2} = \mathbf{2}$ cho một vòng $\ell$ tại vật này, theo @prop:ntyp-subtype-paths dùng hai lần. Áp dụng $\mathrm{apd}_\varepsilon$ cho $\ell$, với họ $Y \mapsto (\mathrm{Fin}(G_0(Y)) \to Y)$ của các ánh xạ nền. Theo @prop:pths-transport-functions,
$$ \mathrm{transport}(\ell, \varepsilon_{\mathbf{2}}) = \lambda v.\, \mathrm{transport}^{Y \mapsto Y}\bigl(\ell, \varepsilon_{\mathbf{2}}(\mathrm{transport}^{Y \mapsto \mathrm{Fin}(G_0(Y))}(\ell^{-1}, v))\bigr). $$
Phép vận chuyển bên trong là dọc theo $\mathrm{ap}_{G_0}(\ell^{-1})$, theo phần 3 của @prop:pths-transport-laws, và đường này là $\mathrm{refl}$, vì $\mathbb{N}$ là một tập hợp. Phép vận chuyển bên ngoài là $\mathrm{exch}$ theo @lem:uafe-transport-ua. Vậy $\mathrm{apd}_\varepsilon(\ell)$ cho $\mathrm{exch}(\varepsilon_{\mathbf{2}}(v)) = \varepsilon_{\mathbf{2}}(v)$ với mọi $v$. Lấy $v := \varepsilon_{\mathbf{2}}^{-1}(0_{\mathbf{2}})$. Khi đó $\mathrm{exch}(0_{\mathbf{2}}) = 0_{\mathbf{2}}$ sai khác các đường, nghĩa là $1_{\mathbf{2}} = 0_{\mathbf{2}}$, điều mà @prop:mltt-true-false bác bỏ. Một tương đương tiền phạm trù sẽ cho các $G_0$ và $\varepsilon$ như vậy.
:::

Vậy mỗi tập hữu hạn có một kích thước và một cách đánh số theo nghĩa tồn tại thuần túy, nhưng không thể chọn các cách đánh số cho tất cả cùng một lúc. Trong hai tiền phạm trù này, $\mathsf{FinSet}$ là tiền phạm trù đơn trị; $\mathcal{F}$ có cùng các cấu xạ nhưng có quá ít đường. @sec:sipr-rezk chỉ ra rằng mọi tiền phạm trù đều có một bạn đồng hành đơn trị như vậy.

::: check chk:sipr-equivalences

1. Trong Bước 1 của chứng minh @thm:sipr-fully-faithful, vì sao $g$ là một đẳng cấu chứ không chỉ là một cấu xạ?
2. Vật nào của $\mathsf{FinSet}$ có một vòng khác $\mathrm{refl}$, và vật nào không có vòng như vậy?
3. Chứng minh của @prop:sipr-skeleton có dùng tính tự nhiên của $\varepsilon$ không?
:::
