---
title: "Tóm tắt"
source: content/F5-computability/14-time/summary.md
source_hash: "caf86a08"
translator: agent
reviewed_by: ""
---

- $t_M(n)$ là một trường hợp xấu nhất; các chương trình thanh ghi có chi phí đơn vị và chi phí lôgarit (@def:pnp-time).
- P không phụ thuộc vào mô hình, nhưng chi phí đơn vị khi có $\mathrm{mul}$ không phải là đa thức (@thm:pnp-multitape, @thm:pnp-register-cost, @prop:pnp-unit-cost).
- Bài toán dừng bị chặn thuộc P trong hệ đơn phân và không thuộc P trong hệ nhị phân, và số học Presburger cần thời gian mũ kép (@prop:pnp-bounded-halting-decidable, @thm:pnp-fischer-rabin).
- NP là lớp các tập $\Sigma_1$ bị chặn đa thức (@prop:pnp-np-sigma-one).
- Một lần chạy $T$ bước là một công thức CNF với $O(T^2)$ mệnh đề tuyển, và điều này chứng minh định lý Cook-Levin (@thm:pnp-bounded-tableau).
- Phép chéo hóa tương đối hóa được, và có các lời sấm ở cả hai phía của câu hỏi P và NP (@thm:pnp-baker-gill-solovay).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $t_M(n)$ | số bước nhiều nhất của $M$ trên một đầu vào độ dài $n$ | @sec:pnp-time |
| $\ell(x)$ | số chữ số nhị phân của $x$ | @sec:pnp-time |
| $\mathrm{TIME}(t)$ | các tập được quyết định trong thời gian $O(t(n))$ trên một băng | @sec:pnp-invariance |
| $\mathrm{BH}$, $\mathrm{BH}_2$ | bài toán dừng bị chặn, với cận trong hệ đơn phân và trong hệ nhị phân | @sec:pnp-feasible |
| $z_{t, x, \sigma}$ | ô $x$ chứa $\sigma$ sau $t$ bước | @sec:pnp-cook-levin |
| $\mathrm{P}^A$, $\mathrm{NP}^A$ | $\mathrm{P}$ và $\mathrm{NP}$ với lời sấm $A$ | @sec:pnp-relativize |
