---
title: Tóm tắt
source: content/A3-groups/07-products/summary.md
source_hash: "39e87495"
translator: agent
reviewed_by: ""
---

- Tích trực tiếp $G \times H$ nhân các cặp theo từng vị trí, và $(g, h)$ có cấp $\operatorname{lcm}(|g|, |h|)$ (@prop:sdp-order-lcm). Với $\gcd(m, n) = 1$, $\mathbb{Z}/mn \cong \mathbb{Z}/m \times \mathbb{Z}/n$ (@thm:sdp-crt) và $U(mn) \cong U(m) \times U(n)$ (@cor:sdp-units-crt).
- Một nhóm là tích trực tiếp trong của các nhóm con chuẩn tắc $H$ và $K$ với $H \cap K = \{e\}$ và $HK = G$, và khi đó $G \cong H \times K$ (@thm:sdp-internal-direct). Chẳng hạn $D_6 \cong S_3 \times \mathbb{Z}/2$ (@prop:sdp-hexagon).
- Một tác động $\varphi \colon H \to \operatorname{Aut}(N)$ cho tích nửa trực tiếp $N \rtimes_\varphi H$ với $(n_1, h_1)(n_2, h_2) = (n_1 \varphi_{h_1}(n_2), h_1 h_2)$ (@thm:sdp-semidirect-group). Một nhóm có nhóm con chuẩn tắc $N$ và phần bù $H$ là $N \rtimes H$ với $H$ tác động bằng phép liên hợp (@thm:sdp-internal-semidirect).
- Ví dụ: $D_n \cong \mathbb{Z}/n \rtimes \mathbb{Z}/2$ (@prop:sdp-dihedral), $S_n \cong A_n \rtimes \mathbb{Z}/2$, nhóm afin $\mathbb{Z}/p \rtimes U(p)$, và nhóm các phép đẳng cự $\mathbb{R}^2 \rtimes \mathrm{O}(2)$ của mặt phẳng.
- Các phép xoắn liên hệ với nhau bởi các tự đẳng cấu của $N$ và $H$ cho các tích đẳng cấu (@prop:sdp-isomorphic-twists). Với các số nguyên tố $p < q$, có một nhóm cấp $pq$ khi $p \nmid q - 1$, và hai nhóm khi $p \mid q - 1$ (@prop:sdp-order-pq).
- Một mở rộng của $N$ bởi $Q$ là một nhóm $G$ với $N \trianglelefteq G$ và $G/N \cong Q$. Nó chẻ ra khi $N$ có một phần bù (@def:sdp-split). $\mathbb{Z}/4$ và $Q_8$ không chẻ ra (@prop:sdp-q8-non-split). Một nhóm con chuẩn tắc có cấp nguyên tố cùng nhau với chỉ số của nó luôn có một phần bù (@thm:sdp-schur-zassenhaus).
- Tích vòng hoa $G \wr H = G^n \rtimes H$ cho $H \leq S_n$ xáo trộn $n$ bản sao của $G$ (@def:sdp-wreath). Các phép đối xứng của hình lập phương $[-1, 1]^n$ lập thành $\mathbb{Z}/2 \wr S_n$, có cấp $2^n n!$ (@prop:sdp-hyperoctahedral-order). Nhóm Rubik là nhóm con chỉ số 12 trong $(\mathbb{Z}/3 \wr S_8) \times (\mathbb{Z}/2 \wr S_{12})$ được xác định bởi ba bất biến.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N \rtimes_\varphi H$ | tích nửa trực tiếp của $N$ và $H$ theo tác động $\varphi$ | @sec:sdp-semidirect |
| $G \wr H$ | tích vòng hoa của $G$ bởi một nhóm $H$ các hoán vị | @sec:sdp-wreath |
