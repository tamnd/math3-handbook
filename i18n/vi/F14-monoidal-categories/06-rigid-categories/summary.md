---
title: Tóm tắt
source: content/F14-monoidal-categories/06-rigid-categories/summary.md
source_hash: "07ef37a3"
translator: agent
reviewed_by: ""
---

- Một vật đối ngẫu trái $X^*$ của $X$ được cho bởi hai chỗ quay thỏa các đẳng thức zigzag. Nó là duy nhất, sai khác đúng một đẳng cấu tương thích (@prop:rgpv-dual-unique), và nó làm cho $- \otimes X^*$ trở thành liên hợp phải của $- \otimes X$ (@thm:rgpv-dual-adjunction).
- Mỗi cấu xạ $f \colon X \to Y$ có một đối tác $f^* \colon Y^* \to X^*$, với $(gf)^* = f^* g^*$ (@prop:rgpv-mates).
- Một môđun trên một vành giao hoán có đối ngẫu khi và chỉ khi nó là hữu hạn sinh và xạ ảnh (@thm:rgpv-dualizable-modules). Trong phạm trù các quan hệ, mỗi tập hợp là vật đối ngẫu của chính nó (@prop:rgpv-sets-relations).
- Một phép biến đổi tự nhiên monoidal giữa các hàm tử monoidal mạnh là khả nghịch trên mỗi vật có đối ngẫu (@thm:rgpv-transformation-iso).
- Trong một phạm trù abel cứng với $\otimes$ cộng tính, tích tensor là khớp (@prop:rgpv-exact). Nếu $\operatorname{End}(I)$ là một trường thì $I$ là vật đơn (@prop:rgpv-unit-simple).
- Một phạm trù abel $K$-tuyến tính có các không gian cấu xạ hữu hạn chiều và có một vật sinh xạ ảnh là một phạm trù các môđun (@lem:rgpv-generator).
- Viễn tải lượng tử là một đẳng thức zigzag kèm một phép hiệu chỉnh (@prop:rgpv-teleportation).
- Một phạm trù đóng compact có một vết chính tắc (@thm:rgpv-symmetric-pivotal). Các vết thỏa $\operatorname{tr}(gf) = \operatorname{tr}(fg)$, và trong một phạm trù cầu, $\operatorname{tr}(f \otimes g) = \operatorname{tr}(f) \operatorname{tr}(g)$ (@prop:rgpv-trace-rules).
- Đại số Temperley-Lieb có số chiều $C_n$ và ba loại quan hệ (@thm:rgpv-temperley-lieb). Với $\delta = -A^2 - A^{-2}$, các phần tử $A + A^{-1} e_i$ thỏa các quan hệ bện (@prop:rgpv-bracket).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $X^*$, ${}^*X$ | vật đối ngẫu trái và vật đối ngẫu phải của $X$ | @sec:rgpv-duals |
| $\operatorname{ev}_X$, $\operatorname{coev}_X$ | phép lấy giá trị và phép đối lấy giá trị | @sec:rgpv-duals |
| $f^*$ | đối tác của $f$ | @sec:rgpv-duals |
| $a_X$ | thành phần $X \to X^{**}$ của một cấu trúc pivotal | @sec:rgpv-trace |
| $\widetilde{\operatorname{ev}}_X$, $\widetilde{\operatorname{coev}}_X$ | các chỗ quay theo chiều ngược lại | @sec:rgpv-trace |
| $\operatorname{tr}_r$, $\operatorname{tr}_l$, $\operatorname{tr} f$ | vết phải, vết trái, vết | @sec:rgpv-trace |
| $\dim_r$, $\dim_l$, $\dim X$ | các số chiều của một vật | @sec:rgpv-trace |
| $\mathsf{TL}(\delta)$, $\mathrm{TL}_n(\delta)$ | phạm trù và đại số Temperley-Lieb | @sec:rgpv-temperley-lieb |
| $e_i$, $b_j$ | cặp ghép có các cung ở $i$ và $i + 1$, tích $e_{n-1} e_{n-2} \cdots e_j$ | @sec:rgpv-temperley-lieb |
