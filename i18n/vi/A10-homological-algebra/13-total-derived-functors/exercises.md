---
title: "Bài tập"
source: content/A10-homological-algebra/13-total-derived-functors/exercises.md
source_hash: "04887d88"
translator: agent
reviewed_by: ""
---

::: exercise exr:tdrf-integers {level=1}
Chỉ ra rằng $\mathbf{R}\operatorname{Hom}(\mathbb{Z}, C) \cong C$ với mỗi phức nhóm abel $C$.
:::

::: exercise exr:tdrf-coprime {level=1}
Chỉ ra rằng $\mathbb{Z}/2 \otimes^{\mathbf{L}} \mathbb{Z}/3 = 0$ và $\mathbf{R}\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/3) = 0$.
:::

::: exercise exr:tdrf-exact {level=1}
Cho $F\colon \mathcal{A} \to \mathcal{B}$ là khớp. Chỉ ra rằng mọi phức lập thành một lớp tương thích với $F$, và tìm $\mathbf{R}F$ và $\eta$.
:::

::: exercise exr:tdrf-dual-free {level=1}
Tìm đối ngẫu của môđun trái $R^n$ ở bậc $0$, và đối ngẫu của $Re$ với một phần tử $e$ của $R$ thỏa $e^2 = e$.
:::

::: exercise exr:tdrf-rational {level=2}
Cho $C$ là một phức nhóm abel. Chỉ ra rằng $H^i(\mathbb{Q} \otimes^{\mathbf{L}} C) \cong \mathbb{Q} \otimes H^i(C)$. Khi nào $C \to \mathbb{Q} \otimes^{\mathbf{L}} C$ là một đẳng cấu trong $\mathsf{D}(\mathbb{Z})$?
:::

::: exercise exr:tdrf-profinite {level=2}
Chỉ ra rằng $\mathbf{R}\operatorname{Hom}(\mathbb{Q}/\mathbb{Z}, \mathbb{Z}) \cong \widehat{\mathbb{Z}}[-1]$, trong đó $\widehat{\mathbb{Z}}$ là giới hạn của các nhóm $\mathbb{Z}/n$.
:::

::: exercise exr:tdrf-adjoint-check {level=2}
Cho $F = \mathbb{Z}/2 \otimes -$ và $G = \operatorname{Hom}(\mathbb{Z}/2, -)$ trên các nhóm abel. Tính cả hai vế của @eq:tdrf-adjoint-pair với $A = \mathbb{Z}/2$ và $B = \mathbb{Z}/2$, và với $A = \mathbb{Z}/2$ và $B = \mathbb{Z}/2[1]$.
:::

::: exercise exr:tdrf-base-change {level=2}
Chứng minh @prop:tdrf-base-change. (Gợi ý cho phần 3: lấy $E \to N$ với $E$ là K-xạ ảnh trên $S$ và $Q \to E$ với $Q$ là K-xạ ảnh trên $R$, và một giải thức tự do của $R$-môđun $R'$.)
:::

::: exercise exr:tdrf-progenerator {level=2}
Chỉ ra rằng $R^n$ với $n \geq 1$ là một môđun nghiêng. Tìm $S$ và $\Phi$.
:::

::: exercise exr:tdrf-k0 {level=2}
Chỉ ra rằng các vành tương đương dẫn xuất có các nhóm $K_0$ của các phức hoàn hảo đẳng cấu với nhau. Chỉ ra rằng nhóm này là $\mathbb{Z}^n$ với một đại số hữu hạn chiều có $n$ môđun đơn.
:::

::: exercise exr:tdrf-center {level=3}
Cho $T$ là một môđun nghiêng trên $R$ và $S = \operatorname{End}_R(T)^{\mathrm{op}}$. Chỉ ra rằng tâm của $R$ và tâm của $S$ đẳng cấu với nhau. (Gợi ý: trước hết chỉ ra rằng $R$ là vành các tự đồng cấu $S$-tuyến tính của $T$, bằng cách áp dụng $\operatorname{Hom}_R(-, T)$ cho điều kiện 3 của @def:tdrf-tilting.)
:::

::: exercise exr:tdrf-five {level=3}
Cho $R$ là đại số của @ex:tdrf-opening. Chỉ ra rằng $\operatorname{Ext}^1_R([i, j], [i', j']) = k$ nếu $i' \leq i - 1 \leq j' < j$, và nó là $0$ nếu không. Suy ra rằng $R$ có đúng năm môđun nghiêng là tổng của các môđun không phân tích được khác nhau. Tìm các đại số tự đồng cấu của chúng.
:::

::: exercise exr:tdrf-duality-groups {level=3}
Cho $C$ là một phức nhóm abel có đối đồng điều hữu hạn sinh, với chỉ hữu hạn nhóm khác $0$. Chỉ ra rằng $C \cong C^{\vee\vee}$ và $H^n(C^\vee) \cong \operatorname{Hom}(H^{-n}(C), \mathbb{Z}) \oplus \operatorname{Ext}^1(H^{1-n}(C), \mathbb{Z})$.
:::

::: exercise exr:tdrf-global-dimension {level=3}
Cho $R$ và $S$ là các $k$-đại số hữu hạn chiều có một tương đương dẫn xuất $k$-tuyến tính. Chỉ ra rằng $\operatorname{gl.dim} R$ hữu hạn khi và chỉ khi $\operatorname{gl.dim} S$ hữu hạn. (Gợi ý: những $X$ nào có $\sum_n \dim \operatorname{Hom}(P, X[n]) < \infty$ với mọi $P$ hoàn hảo?)
:::

::: exercise exr:tdrf-broue {level=4 source=broue1990}
Cho $G$ là một nhóm hữu hạn có một $p$-nhóm con Sylow abel $P$. Giả thuyết Broué nói rằng các khối chính của $G$ và của chuẩn hóa tử của $P$ có các phạm trù dẫn xuất tương đương, trên một trường lớn có đặc số $p$. Cho $G = A_5$ và $p = 2$, nên chuẩn hóa tử là $A_4$. Đếm các môđun đơn của hai khối chính, và so sánh với @exr:tdrf-k0.
:::

::: exercise exr:tdrf-two-enhancements {level=4 source=rizzardovandenbergh2019}
Cho $K$ là một trường chứa trường $k$, và cho $F = K[t, t^{-1}]$ với $t$ ở một bậc chẵn $n > 0$. Cho $\mathcal{T}$ là phạm trù các $F$-môđun phân bậc có hạng hữu hạn. Chỉ ra rằng mọi môđun trong $\mathcal{T}$ là tự do, và rằng $\mathcal{T}$ chỉ có một cấu trúc tam giác với phép dịch chuyển thông thường. Bài báo được trích dẫn tìm hai nâng cấp khác nhau của $\mathcal{T}$ tuyến tính trên $k$, với một $K$ nào đó. Các phức tự đồng cấu của $F$ trong hai nâng cấp có gì chung?
:::

::: exercise exr:tdrf-dimensions {level=2 compute=true}
Dùng @alg:tdrf-quiver để tìm các số chiều của $\operatorname{Ext}^i(M, N)$ cho mọi cặp trong sáu môđun trên $R$, và trong năm môđun trên $R/ke_{13}$. Kiểm tra từ bảng thứ nhất rằng $T$ thỏa điều kiện 2.
:::

::: exercise exr:tdrf-lean {level=2 lean=true}
Phát biểu và chứng minh trong Lean với Mathlib rằng hai hàm tử dẫn xuất toàn phần phải của $F$ đẳng cấu với nhau. Dùng lớp `Functor.IsRightDerivedFunctor`.
:::

::: lean exr:tdrf-lean
:::
