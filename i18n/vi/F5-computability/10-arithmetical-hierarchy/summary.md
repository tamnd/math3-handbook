---
title: "Tóm tắt"
source: content/F5-computability/10-arithmetical-hierarchy/summary.md
source_hash: "449ecc9c"
translator: agent
reviewed_by: ""
---

- Một quan hệ $\Sigma_n$ có $n$ khối lượng từ không bị chặn luân phiên nhau, khối đầu là $\exists$, đứng trước một quan hệ quyết định được. Hàm ghép cặp thu gọn một khối, và các lớp đóng dưới $\wedge$, $\vee$ và các lượng từ bị chặn (@def:ahier-sigma-n, @prop:ahier-contraction, @thm:ahier-closure).
- $\mathrm{Tot}$ là $\Pi_2$-đầy đủ, $\mathrm{Fin}$ là $\Sigma_2$-đầy đủ, và $\mathrm{Cof}$ là $\Sigma_3$-đầy đủ (@thm:ahier-tot, @prop:ahier-fin, @prop:ahier-cof).
- Một lần chạy có lời sấm mà dừng chỉ phụ thuộc vào một phần hữu hạn của lời sấm. $\le_T$ là một tiền thứ tự (@def:ahier-oracle, @prop:ahier-use, @prop:ahier-preorder).
- Bước nhảy $A'$ là c.e. trong $A$, không tính được trong $A$, và là $\le_1$-đầy đủ đối với các tập c.e. trong $A$ (@thm:ahier-jump, @prop:ahier-jump-monotone).
- Định lý Post: các tập $\Sigma_{n + 1}$ chính là các tập c.e. trong $\emptyset^{(n)}$, và các tập $\Delta_{n + 1}$ chính là các tập tính được trong $\emptyset^{(n)}$. Vậy $\Sigma_n \ne \Pi_n$ với $n \ge 1$ (@thm:ahier-post, @thm:ahier-proper).
- Bổ đề giới hạn: $A$ là $\Delta_2$ đúng khi có một dự đoán tính được hội tụ về $\chi_A$ (@thm:ahier-limit, @prop:ahier-expansionary).
- $\mathrm{Tr}_{\Sigma_n}$ là $\Sigma_n$-đầy đủ, và $\mathrm{Tr}$ không phải là tập số học (@prop:ahier-truth).
- Liên kết: bước nhảy được lặp dọc theo các thứ tự tốt tính được (@fig:ahier-ordinals).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Sigma_n$ | các quan hệ có $n$ khối lượng từ luân phiên nhau, khối đầu là lượng từ tồn tại, đứng trước một quan hệ quyết định được | @sec:ahier-classes |
| $\Pi_n$ | các quan hệ có $n$ khối lượng từ luân phiên nhau, khối đầu là lượng từ với mọi, đứng trước một quan hệ quyết định được | @sec:ahier-classes |
| $\Delta_n$ | các quan hệ vừa là $\Sigma_n$ vừa là $\Pi_n$ | @sec:ahier-classes |
| $\mathrm{Cof}$ | các chỉ số có miền xác định đối hữu hạn | @sec:ahier-index-sets |
| $\varphi^A_e$ | hàm bộ phận được tính bởi chương trình có lời sấm $e$ với lời sấm $A$ | @sec:ahier-oracles |
| $W^A_e$ | miền xác định của $\varphi^A_e$ | @sec:ahier-oracles |
| $A \le_T B$ | $A$ khả quy Turing về $B$ | @sec:ahier-oracles |
| $A \equiv_T B$ | $A \le_T B$ và $B \le_T A$, tương đương Turing | @sec:ahier-oracles |
| $A'$ | bước nhảy của $A$, gồm các số $e$ với $\varphi^A_e(e)$ xác định | @sec:ahier-jump |
| $\emptyset^{(n)}$ | bước nhảy thứ $n$ của tập rỗng | @sec:ahier-jump |
| $\mathrm{Tr}_{\Sigma_n}$ | mã của các câu $\Sigma_n$ đúng | @sec:ahier-truth |
