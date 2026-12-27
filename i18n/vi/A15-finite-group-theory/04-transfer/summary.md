---
title: "Tóm tắt"
source: content/A15-finite-group-theory/04-transfer/summary.md
source_hash: "e6d12ffc"
translator: agent
reviewed_by: ""
---

- Với một nhóm con $H$ có chỉ số hữu hạn trong $G$, tích của các phần tử hiệu chỉnh $h_i$ trong $gt_i = t_{i'}h_i$ là một đồng cấu $G \to H/H'$, gọi là phép chuyển. Nó không phụ thuộc vào các phần tử đại diện (@thm:tnsf-homomorphism).
- Phép chuyển của $g$ là một tích, trong đó mỗi chu trình của $g$ trên các lớp kề cho một nhân tử $s_j^{-1}g^{r_j}s_j$ (@lem:tnsf-evaluation).
- Phép chuyển đến một nhóm con chỉ số $n$ nằm trong tâm là $g \mapsto g^n$. Nếu tâm có chỉ số hữu hạn, thì nhóm con hoán tử hữu hạn. Bổ đề Gauss về các bình phương modulo $p$ so sánh hai cách tính một phép chuyển (@thm:tnsf-center, @thm:tnsf-schur, @prop:tnsf-gauss).
- Các phần tử của $Z(P)$ liên hợp trong $G$ thì liên hợp trong $N_G(P)$. Nếu $P$ nằm trong tâm của $N_G(P)$, thì $G$ có một $p$-phần bù chuẩn tắc (@lem:tnsf-burnside-fusion, @thm:tnsf-burnside).
- Một nhóm con Sylow cyclic cho số nguyên tố nhỏ nhất có một phần bù chuẩn tắc. Cấp của một nhóm đơn không abel có cấp chẵn chia hết cho 8 hoặc 12 (@cor:tnsf-smallest-prime, @cor:tnsf-eight-or-twelve).
- Nếu mọi nhóm con Sylow của $G$ đều cyclic, thì $G$ là một tích nửa trực tiếp của hai nhóm cyclic có cấp nguyên tố cùng nhau. Có một công thức cho số các nhóm có một cấp không có ước chính phương (@thm:tnsf-metacyclic, @thm:tnsf-holder).
- Một nhóm con Sylow abel là $P = (P \cap G') \times (P \cap Z(N))$ với $N = N_G(P)$, và $P \cap G' = P \cap N'$ (@thm:tnsf-abelian-sylow).
- Một cái sàng với năm phép thử để lại 21 số không quá 1000 có thể là cấp của các nhóm đơn, và năm số trong đó thực sự xuất hiện. Một nhóm đơn không abel có cấp dưới 168 là $A_5$ (@alg:tnsf-sieve, @thm:tnsf-below-168).
- Trong một nhóm hữu hạn, cho một nhóm con của tâm nằm trong nhóm con hoán tử. Giao của nó với một nhóm con Sylow $P$ là một nhóm con của $P'$. Một nhóm hoàn hảo hữu hạn có một mở rộng tâm phổ dụng hữu hạn. Với $A_5$, đó là $\mathrm{SL}_2(5)$ (@thm:tnsf-stem, @thm:tnsf-universal, @prop:tnsf-a5-cover).
- Ảnh của phép chuyển đến một $p$-nhóm con Sylow là thương lớn nhất trong các thương là $p$-nhóm abel. Một chương trình tìm thương này từ các phần tử đại diện của các lớp kề (@prop:tnsf-largest-quotient, @alg:tnsf-transfer).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V_{G \to H}$ | phép chuyển từ $G$ đến $H/H'$ | @sec:tnsf-transfer |
| $h_i(g)$, $\sigma_g$ | phần tử hiệu chỉnh và hoán vị của các lớp kề trong $gt_i = t_{\sigma_g(i)}h_i(g)$ | @sec:tnsf-transfer |
| $f(n)$ | số các nhóm cấp $n$, với $n$ không có ước chính phương | @sec:tnsf-cyclic-sylow |
| $c_d(p)$ | số các ước nguyên tố $q$ của $d$ thỏa mãn $p \mid q - 1$ | @sec:tnsf-cyclic-sylow |
| $n_p$ | số các $p$-nhóm con Sylow | @sec:tnsf-sieve |
| $\hat G$ | nhóm của mở rộng tâm phổ dụng của một nhóm hoàn hảo $G$ | @sec:tnsf-multiplier |
| $M(G)$ | nhân tử Schur của $G$ | @sec:tnsf-multiplier |
| $O^p(G)$ | nhóm con sinh bởi các phần tử có cấp nguyên tố cùng nhau với $p$ | @exr:tnsf-kernel |
