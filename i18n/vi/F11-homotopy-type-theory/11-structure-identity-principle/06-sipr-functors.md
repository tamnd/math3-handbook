---
title: Phạm trù hàm tử
source: content/F11-homotopy-type-theory/11-structure-identity-principle/06-sipr-functors.md
source_hash: "f3fd37ba"
translator: agent
reviewed_by: ""
---

Các hàm tử giữa hai tiền phạm trù tạo thành một tiền phạm trù, với các phép biến đổi tự nhiên làm các cấu xạ. Nếu đích là đơn trị thì tiền phạm trù này cũng đơn trị, dù nguồn là gì. Chứng minh là một phép tính trực tiếp với phép vận chuyển, và @sec:sipr-rezk dùng kết quả này cho các tiền bó.

## Tiền phạm trù các hàm tử

Cho $\mathcal{A}$ và $\mathcal{B}$ là các tiền phạm trù, và cho $\mathcal{U}$ là một vũ trụ chứa các kiểu vật và các kiểu cấu xạ của chúng. Tiền phạm trù $\mathrm{Fun}(\mathcal{A}, \mathcal{B})$ có các hàm tử $F : \mathcal{A} \to \mathcal{B}$ làm các vật và các phép biến đổi tự nhiên $F \Rightarrow G$ làm các cấu xạ (@def:sipr-functor). Cấu xạ đồng nhất $1_F$ có các thành phần $1_{F(a)}$, và $(\delta \circ \gamma)_a := \delta_a \circ \gamma_a$.

Một phép biến đổi tự nhiên là một họ các cấu xạ trong $\prod_{a} \mathrm{hom}(F(a), G(a))$, một tập hợp theo phần 4 của @thm:ntyp-closure, cùng với tính tự nhiên là một mệnh đề. Vậy $\mathrm{hom}(F, G)$ là một tập hợp, và hai phép biến đổi tự nhiên bằng nhau khi các thành phần của chúng bằng nhau, theo @prop:ntyp-subtype-paths và tính ngoại diên của hàm. Các luật của $\mathrm{Fun}(\mathcal{A}, \mathcal{B})$ suy ra từ các luật của $\mathcal{B}$, từng thành phần một. Trong mục này, tính ngoại diên của hàm được dùng cho $\mathcal{U}$, và do đó tiên đề đơn trị cho $\mathcal{U}$ cũng được dùng.

Tiền phạm trù *đối* $\mathcal{A}^{\mathrm{op}}$ có cùng các vật, $\mathrm{hom}_{\mathcal{A}^{\mathrm{op}}}(a, b) := \mathrm{hom}_{\mathcal{A}}(b, a)$, và các cấu xạ hợp thành của $\mathcal{A}$ theo thứ tự ngược lại. Một hàm tử $\mathcal{A}^{\mathrm{op}} \to \mathcal{B}$ đảo chiều các cấu xạ của $\mathcal{A}$.

::: lemma lem:sipr-natural-iso (Đẳng cấu tự nhiên) {lean="none: Mathlib has one direction as CategoryTheory.NatIso.isIso_of_isIso_app and the other as an instance; no tie in math3-lean yet"}
Một phép biến đổi tự nhiên $\gamma : F \Rightarrow G$ là một đẳng cấu trong $\mathrm{Fun}(\mathcal{A}, \mathcal{B})$ khi và chỉ khi mỗi thành phần $\gamma_a$ là một đẳng cấu trong $\mathcal{B}$.
:::

::: proof
Nếu $\delta$ là một nghịch đảo của $\gamma$ thì $\delta_a$ là một nghịch đảo của $\gamma_a$, nhờ các thành phần của hai đường. Ngược lại, đặt $\delta_a := \gamma_a^{-1}$. Với $f : \mathrm{hom}(a, b)$, tính tự nhiên của $\gamma$ cho $\gamma_b \circ F(f) = G(f) \circ \gamma_a$. Hợp thành với $\delta_b$ ở bên trái và với $\delta_a$ ở bên phải, ta được $F(f) \circ \delta_a = \delta_b \circ G(f)$, đó là tính tự nhiên của $\delta$. Hai đường $\delta \circ \gamma = 1_F$ và $\gamma \circ \delta = 1_G$ đúng ở mỗi thành phần, nên chúng đúng.
:::

## Định lý

Viết $F_0$ cho ánh xạ trên các vật của một hàm tử $F$, và $\mathrm{ap}_0$ cho $\mathrm{ap}$ của $F \mapsto F_0$. Ta cũng viết $\mathrm{idtoiso}$ cho các ánh xạ của cả $\mathcal{B}$ lẫn $\mathrm{Fun}(\mathcal{A}, \mathcal{B})$. Trước hết là hai sự kiện về các đường. Không sự kiện nào dùng việc $\mathcal{B}$ đơn trị.

::: lemma lem:sipr-functor-paths (Đường giữa các hàm tử) {lean="none: in Lean the equality of functors is a proposition, so these computations with paths have no content there; no tie in math3-lean yet"}
Cho $F, G : \mathcal{A} \to \mathcal{B}$ là các hàm tử và $q : F = G$.

1. Với mỗi $a : \mathcal{A}_0$, có một đường $\mathrm{idtoiso}(q)_a = \mathrm{idtoiso}(\mathrm{happly}(\mathrm{ap}_0(q))(a))$.
2. Cho $K_0 : \mathcal{A}_0 \to \mathcal{B}_0$ và $r : F_0 = K_0$. Cho $\Phi(K_0)$ là kiểu các ánh xạ trên các cấu xạ nằm trên $K_0$. Khi đó với $f : \mathrm{hom}(a, b)$, có một đường
$$ \mathrm{transport}^{\Phi}(r, F_1)(f) = \mathrm{idtoiso}(r_b) \circ F(f) \circ \mathrm{idtoiso}(r_a)^{-1}, $$
trong đó $F_1$ là ánh xạ trên các cấu xạ của $F$ và $r_a := \mathrm{happly}(r)(a)$.
3. Nếu $q' : F = G$ là một đường với $\mathrm{happly}(\mathrm{ap}_0(q'))(a) = \mathrm{happly}(\mathrm{ap}_0(q))(a)$ với mọi $a$, thì $q' = q$.
:::

::: proof
Phần 1. Bằng quy nạp đường có gốc theo $q$, lấy $q \equiv \mathrm{refl}_F$. Cả hai vế đều là $1_{F(a)}$, vì $\mathrm{ap}_0(\mathrm{refl}) \equiv \mathrm{refl}$ và $\mathrm{happly}(\mathrm{refl}) \equiv \lambda a.\, \mathrm{refl}$.

Phần 2. Bằng quy nạp đường có gốc theo $r$, lấy $r \equiv \mathrm{refl}_{F_0}$. Vế trái là $F(f)$ và vế phải là $1 \circ F(f) \circ 1$, mà các luật đơn vị biến thành $F(f)$.

Phần 3. Một hàm tử là một bộ ba $(F_0, F_1, \lambda)$ với các luật $\lambda$. Với $F_0$ cố định, các cặp $(F_1, \lambda)$ tạo thành một tập hợp: $\Phi(F_0)$ là một tích các kiểu hàm vào các tập hợp, và các luật là các mệnh đề. Theo @thm:pths-sigma-paths, một đường $F = G$ là một cặp gồm một đường $F_0 = G_0$ và một đường trong tập hợp này, và phần thứ hai là duy nhất theo @prop:ntyp-prop-characterization. Vậy $\mathrm{ap}_0(q') = \mathrm{ap}_0(q)$ kéo theo $q' = q$; ở đây phần thứ nhất của cặp là $\mathrm{ap}_0$, theo quy nạp đường. Vì $\mathrm{happly}$ là một tương đương (@thm:uafe-funext), giả thiết cho $\mathrm{ap}_0(q') = \mathrm{ap}_0(q)$.
:::

::: theorem thm:sipr-functors-univalent (Các phạm trù hàm tử là đơn trị) {lean="none: the statement needs univalent categories, which the proof irrelevant equality of Lean cannot express; no tie in math3-lean yet"}
Cho $\mathcal{A}$ là một tiền phạm trù và $\mathcal{B}$ là một phạm trù đơn trị. Khi đó $\mathrm{Fun}(\mathcal{A}, \mathcal{B})$ là một phạm trù đơn trị. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}$, thông qua tính ngoại diên của hàm.
:::

::: proof
Ta dựng một ánh xạ $\mathrm{isotoid}$ theo chiều ngược lại, từ các đẳng cấu tới các đường, và chứng minh cả hai đồng luân. Khi đó $\mathrm{idtoiso}$ có một nghịch đảo cùng với hai đồng luân, và phần 2 của @lem:eqvt-biinv-inverse cho thấy nó là một tương đương.

Ánh xạ. Cho $\gamma : F \cong G$. Mỗi $\gamma_a$ là một đẳng cấu theo @lem:sipr-natural-iso. Đặt $r := \mathrm{funext}(\lambda a.\, \mathrm{isotoid}(\gamma_a)) : F_0 = G_0$, để có $r_a = \mathrm{isotoid}(\gamma_a)$ và $\mathrm{idtoiso}(r_a) = \gamma_a$. Phần 2 của @lem:sipr-functor-paths cho
$$ \mathrm{transport}^{\Phi}(r, F_1)(f) = \gamma_b \circ F(f) \circ \gamma_a^{-1} = G(f), $$
trong đó đường thứ hai là tính tự nhiên, $\gamma_b \circ F(f) = G(f) \circ \gamma_a$, hợp thành với $\gamma_a^{-1}$ ở bên phải. Tính ngoại diên của hàm biến các đường này thành một đường $\mathrm{transport}^{\Phi}(r, F_1) = G_1$. Các luật là các mệnh đề, nên @thm:pths-sigma-paths cho một đường $\mathrm{isotoid}(\gamma) : F = G$ với $\mathrm{ap}_0(\mathrm{isotoid}(\gamma)) = r$.

Đồng luân thứ nhất. Hai đẳng cấu giữa các hàm tử bằng nhau khi các thành phần của chúng bằng nhau. Theo phần 1 của @lem:sipr-functor-paths,
$$ \mathrm{idtoiso}(\mathrm{isotoid}(\gamma))_a = \mathrm{idtoiso}(\mathrm{happly}(r)(a)) = \mathrm{idtoiso}(\mathrm{isotoid}(\gamma_a)) = \gamma_a. $$

Đồng luân thứ hai. Cho $q : F = G$ và $\gamma := \mathrm{idtoiso}(q)$. Theo phần 1 của @lem:sipr-functor-paths, $\gamma_a = \mathrm{idtoiso}(\mathrm{happly}(\mathrm{ap}_0(q))(a))$. Vậy
$$ \mathrm{happly}(\mathrm{ap}_0(\mathrm{isotoid}(\gamma)))(a) = \mathrm{isotoid}(\gamma_a) = \mathrm{happly}(\mathrm{ap}_0(q))(a), $$
vì $\mathrm{isotoid}$ của $\mathcal{B}$ là nghịch đảo của $\mathrm{idtoiso}$. Phần 3 của @lem:sipr-functor-paths cho $\mathrm{isotoid}(\mathrm{idtoiso}(q)) = q$.
:::

Nguồn $\mathcal{A}$ không cần điều kiện nào cả. Chẳng hạn, $\mathrm{Fun}(\mathbf{B}G, \mathsf{Set}_i)$ là đơn trị mặc dù $\mathbf{B}G$ thì không. Các vật của nó là các tập hợp cùng với một tác động của $G$, và các đẳng cấu của nó là các song ánh tôn trọng tác động. Vậy hai $G$-tập bằng nhau đúng khi chúng đẳng cấu.

::: check chk:sipr-functors

1. Trong $\mathrm{Fun}(\mathbf{B}G, \mathsf{Set}_i)$, hãy viết ra một phép biến đổi tự nhiên giữa hai hàm tử là gì.
2. Vì sao chứng minh của @thm:sipr-functors-univalent không cần tính đơn trị của $\mathcal{A}$?
3. Chứng minh dùng tính tự nhiên của $\gamma$ ở đâu?
:::
