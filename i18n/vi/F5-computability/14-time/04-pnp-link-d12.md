---
title: "Liên kết: P và NP trong D12"
source: content/F5-computability/14-time/04-pnp-link-d12.md
source_hash: "00246139"
translator: agent
reviewed_by: ""
---

## Các lớp của D12 {#sec:pnp-link-classes link=D12}

Mục này liên kết chương với D12, Chương 11 và 12. P là [[complexity-class-p|lớp P]] của D12 (@def:npc-class-p). Một bộ kiểm chứng theo @def:pnp-np là một [[np-verifier|bộ kiểm chứng]] của D12 (@def:npc-verifier) với đầu vào $x \# y$, nên NP là [[complexity-class-np|lớp NP]] (@def:npc-class-np). $\le_p$ là [[polynomial-time-reduction|phép quy dẫn thời gian đa thức]] của @def:npc-reduction, và khái niệm [[np-complete|NP-đầy đủ]] mang nghĩa của @def:npc-complete.

Trong bảng của @fig:pnp-opening, P tương ứng với các tập quyết định được, NP tương ứng với các tập c.e. theo @prop:pnp-np-sigma-one, và [[complexity-class-conp|lớp coNP]] tương ứng với các tập có phần bù c.e. [[cook-levin-theorem|Định lý Cook-Levin]] (@thm:ckl-cook-levin) tương ứng với tính đầy đủ của $K$ (@exr:rice-k-complete). Nhưng phép chéo hóa chứng minh rằng $K$ không quyết định được, còn [[p-versus-np|bài toán P và NP]] vẫn còn mở.

Cận của Fischer và Rabin vẫn đúng cho các máy được phép đoán [@fischer1974], nên số học Presburger không thuộc NP (@fig:pnp-classes).

::: figure fig:pnp-classes {fig=f5-pnp-classes width=1.0}
P nằm trong NP, NP nằm trong các tập quyết định được, và các tập này nằm trong các tập c.e. Các xâu đối xứng và $\mathrm{BH}$ thuộc P. SAT là NP-đầy đủ. Số học Presburger quyết định được và không thuộc NP. $K$ là c.e. và không quyết định được, và phần bù của nó không c.e.
:::
