---
title: "Tóm tắt"
source: content/T6-class-field-theory/01-tate-cohomology/summary.md
source_hash: "6a9e75b7"
translator: agent
reviewed_by: ""
---

- Chuẩn $N_G$ cho một ánh xạ $M_G \to M^G$ với đối hạt nhân $\widehat{H}^0(G, M)$ và hạt nhân $\widehat{H}^{-1}(G, M)$ (@def:tcoh-tate-low). Chúng nối đồng điều và đối đồng điều (@prop:tcoh-norm-sequence).
- Một giải thức đầy đủ nối một giải thức tự do $P$ và đối ngẫu của nó tại $\mathbb{Z}$ (@prop:tcoh-standard). Nó cho $\widehat{H}^q(G, M)$ với mọi $q$ (@def:tcoh-tate): $H^q$ với $q \geq 1$, $H_{-q-1}$ với $q \leq -2$ (@prop:tcoh-agree), với một dãy khớp dài duy nhất (@thm:tcoh-long-exact).
- Các môđun cảm sinh không có nhóm Tate khác $0$ (@prop:tcoh-induced-trivial). Vậy $I_G$ và $J_G$ dịch chuyển số chiều (@prop:tcoh-shift), và $\lvert G \rvert$ triệt tiêu mỗi nhóm Tate (@cor:tcoh-killed). Nhóm cộng của một mở rộng Galois là cảm sinh (@thm:tcoh-normal-basis).
- $\operatorname{cor} \circ \operatorname{res} = [G : H]$ ở mọi bậc (@prop:tcoh-cor-res). Ánh xạ hạn chế ở bậc $-2$ là đồng cấu chuyển (@thm:tcoh-transfer).
- Các nhóm Tate của một nhóm cyclic có chu kỳ $2$ (@thm:tcoh-periodic). Thương Herbrand có tính nhân, bằng $1$ với các môđun hữu hạn, và với một dàn, chỉ phụ thuộc vào $M_{\mathbb{R}}$ (@thm:tcoh-herbrand-lattice).
- Nếu $H^1$ và $H^2$ bằng $0$ với mọi nhóm con, thì mọi nhóm Tate bằng $0$ với mọi nhóm con (@thm:tcoh-vanishing).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N_G$ | phần tử chuẩn $\sum_{g \in G} g$ của $\mathbb{Z}[G]$, và ánh xạ nó cảm sinh | @sec:tcoh-opening |
| $\widehat{H}^q(G, M)$ | nhóm đối đồng điều Tate bậc $q \in \mathbb{Z}$ | @sec:tcoh-degrees-zero |
| $J_G$ | môđun $\mathbb{Z}[G]/\mathbb{Z}N_G$ | @sec:tcoh-induced |
| $N_{G/H}$ | chuẩn tương đối $\sum_{gH \in G/H} g$ trên $M^H$ | @sec:tcoh-res-cor |
| $\operatorname{Ver}$ | đồng cấu chuyển $G^{\mathrm{ab}} \to H^{\mathrm{ab}}$ | @sec:tcoh-res-cor |
| $h(M)$ | thương Herbrand của một môđun trên một nhóm cyclic | @sec:tcoh-herbrand |
