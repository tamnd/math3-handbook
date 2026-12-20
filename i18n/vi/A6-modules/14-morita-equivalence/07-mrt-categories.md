---
title: Tương đương phạm trù
source: content/A6-modules/14-morita-equivalence/07-mrt-categories.md
source_hash: "21f1b80b"
translator: agent
reviewed_by: ""
---

## Tương đương phạm trù {#sec:mrt-link-f6 link=F6}

Mục tùy chọn này nối lý thuyết Morita với [[equivalence-of-categories|tương đương phạm trù]] của F6 (@def:eqv-equivalence).

**Tiêu chuẩn.** Theo @thm:eqv-criterion, một hàm tử là một phần của một tương đương khi và chỉ khi nó [[fully-faithful-functor|đầy đủ và trung thành]] (@def:fnt-full-faithful) và [[essentially-surjective-functor]] (@def:eqv-essentially-surjective). Một tương đương giữa các phạm trù môđun là cộng tính ngay cả khi ta không đòi hỏi điều đó. Các phương trình của tổng trực tiếp của hai môđun nói rằng một môđun cùng bốn ánh xạ là một tích và một đối tích. Theo @thm:adj-adjoint-equivalence, một tương đương $F$ vừa là liên hợp trái vừa là liên hợp phải, nên nó bảo toàn tích và đối tích theo @thm:adj-preserves-limits. Bây giờ $f + g$ là hợp thành của ánh xạ đường chéo $M \to M \oplus M$, rồi $f \oplus g$, rồi ánh xạ tổng $M' \oplus M' \to M'$. Vậy $F(f + g) = F(f) + F(g)$.

**Phép liên hợp.** Cho một môđun sinh xạ ảnh $P$ và $S = \operatorname{End}_R(P)^{\mathrm{op}}$, @thm:hadj-adjunction cho đẳng cấu
$$ \operatorname{Hom}_R(P \otimes_S N, M) \cong \operatorname{Hom}_S(N, \operatorname{Hom}_R(P, M)) , $$
tự nhiên theo $N$ và $M$. Vậy $T = P \otimes_S -$ là liên hợp trái của $H = \operatorname{Hom}_R(P, -)$, với đơn vị $\nu \colon 1 \Rightarrow HT$ và đối đơn vị $\mu \colon TH \Rightarrow 1$ như trong @eq:mrt-unit-counit. @thm:mrt-morita nói rằng $\nu$ và $\mu$ là các đẳng cấu, nên cặp này là một [[adjoint-equivalence|tương đương liên hợp]] (@def:adj-adjoint-equivalence).

**Phạm trù abel.** Chứng minh của @thm:mrt-keeps dùng ánh xạ, hạt nhân, đối hạt nhân và tổng trực tiếp, chứ không dùng phần tử. Một phạm trù có hạt nhân, đối hạt nhân và tổng trực tiếp hoạt động như trong $R\text{-Mod}$ được gọi là phạm trù abel. Một định lý của Gabriel và Mitchell [@gabriel1962; @mitchell1964] mở rộng @thm:mrt-morita và điều ngược lại của nó cho các phạm trù abel có mọi tổng trực tiếp. Một phạm trù như vậy tương đương với $S\text{-Mod}$ khi và chỉ khi nó có một vật sinh xạ ảnh $P$ sao cho $\operatorname{Hom}(P, -)$ giao hoán với tổng trực tiếp.
