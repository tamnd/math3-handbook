---
title: Tóm tắt
source: content/A3-groups/05-sylow/summary.md
source_hash: "6b834332"
translator: agent
reviewed_by: ""
---

- Cho $|G| = p^k m$ với $p \nmid m$. Một $p$-nhóm con Sylow là một nhóm con cấp $p^k$, và $n_p$ là số các nhóm con như vậy (@def:syl-sylow-subgroup, @def:syl-number).
- Hệ số nhị thức $\binom{p^k m}{p^k}$ đồng dư với $m$ modulo $p$ (@lem:syl-binomial-mod-p), từ $(1 + x)^{p} \equiv 1 + x^{p}$.
- Định lý thứ nhất: tồn tại một $p$-nhóm con Sylow (@thm:syl-first). Chứng minh của Wielandt cho $G$ tác động lên các tập con cỡ $p^k$ của nó và lấy nhóm con ổn định của một tập trong một quỹ đạo có cỡ nguyên tố cùng nhau với $p$.
- Định lý thứ hai: mọi $p$-nhóm con đều nằm trong một nhóm con liên hợp của một $p$-nhóm con Sylow cho trước, nên mọi $p$-nhóm con Sylow đều liên hợp với nhau (@thm:syl-second).
- Định lý thứ ba: $n_p = [G : N_G(P)]$, $n_p$ chia hết $m$, và $n_p \equiv 1 \pmod p$ (@thm:syl-third). Một nhóm con Sylow chuẩn tắc khi và chỉ khi $n_p = 1$.
- $|\mathrm{GL}_n(\mathbb{F}_p)| = \prod_{i=0}^{n-1} (p^n - p^i)$, và các ma trận tam giác đơn vị trên tạo thành một $p$-nhóm con Sylow $U_n(\mathbb{F}_p)$ cấp $p^{n(n-1)/2}$.
- Nếu $p < q$ và $p \nmid q - 1$ thì mọi nhóm cấp $pq$ đều cyclic. Không có nhóm nào có cấp nhỏ hơn 60 và không phải số nguyên tố là đơn; các chứng minh đếm các nhóm con Sylow và các phần tử của chúng, hoặc cho nhóm tác động lên các nhóm con Sylow.
- Lập luận Frattini: nếu $H$ chuẩn tắc trong $G$ và $P$ là một nhóm con Sylow của $H$ thì $G = H \, N_G(P)$. Chuẩn hóa tử của một nhóm con Sylow là chuẩn hóa tử của chính nó.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Syl}_p(G)$ | tập các $p$-nhóm con Sylow của $G$ | @sec:syl-question |
| $n_p$ | số $p$-nhóm con Sylow | @sec:syl-question |
| $U_n(\mathbb{F})$ | các ma trận tam giác đơn vị trên cỡ $n$ nhân $n$ trên $\mathbb{F}$ | @sec:syl-matrix |
