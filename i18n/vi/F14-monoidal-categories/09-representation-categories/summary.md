---
title: "Tóm tắt"
source: content/F14-monoidal-categories/09-representation-categories/summary.md
source_hash: "9eb2c3aa"
translator: agent
reviewed_by: ""
---

- Các cấu trúc monoidal trên $\mathsf{Mod}_A$ ứng với tích tensor của các không gian vectơ là các cấu trúc song đại số trên $A$ (@thm:rphf-bialgebra). Ánh xạ đối cực cho ta các vật đối ngẫu trái của các môđun hữu hạn chiều, và ánh xạ ngược của nó cho ta các vật đối ngẫu phải (@prop:rphf-dual).
- Các biểu diễn của một nhóm hữu hạn là các đối môđun trên $K^G$, và các không gian phân bậc theo $G$ là các đối môđun trên $K[G]$ (@ex:rphf-comodules). Các đối môđun trên một đối đại số hữu hạn chiều $C$ là các môđun trên $C^*$ (@prop:rphf-dual-modules).
- Trên một trường, mỗi đối môđun là hợp của các đối môđun con hữu hạn chiều, và mỗi đối đại số là hợp của các đối đại số con hữu hạn chiều (@thm:rphf-finiteness).
- Vành biểu diễn cùng với cơ sở của nó cho cùng thông tin như bảng đặc trưng (@prop:rphf-character-ring). Đối với $S_3$, vành này có $V^2 = 1 + s + V$.
- Phép đổi chỗ tác động lên các phần tử bất biến của $V \otimes V$ với vết $\nu(\chi)$ (@prop:rphf-indicator). Vết này là $1$ đối với mặt phẳng của $D_4$ và là $-1$ đối với mặt phẳng của $Q_8$, nên hai phạm trù monoidal đối xứng không tương đương (@cor:rphf-d4-q8).
- Mỗi môđun Hopf là $M^{\mathrm{co}} \otimes H$ (@thm:rphf-hopf-modules). Do đó một đại số Hopf hữu hạn chiều có một tích phân trái khác 0, duy nhất sai khác một nhân tử, một ánh xạ đối cực song ánh và một dạng Frobenius (@thm:rphf-integrals).
- Một đại số Hopf hữu hạn chiều là nửa đơn khi và chỉ khi $\varepsilon(t) \neq 0$ với một tích phân trái $t$ (@thm:rphf-maschke).
- Các phép bện trên $\mathsf{Mod}_A$ là các R-ma trận phổ dụng (@thm:rphf-braidings), và mỗi R-ma trận phổ dụng là một nghiệm của phương trình Yang-Baxter (@cor:rphf-yang-baxter). Một R-ma trận phổ dụng trên $K[\mathbb{Z}/2]$ cho các siêu không gian vectơ (@prop:rphf-super).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathsf{Mod}_A$ | phạm trù các $A$-môđun trái | @sec:rphf-modules |
| $\rho$ | đối tác động của một đối môđun phải, với $\rho(v) = \sum v_0 \otimes v_1$ | @sec:rphf-comodules |
| $c_{ij}$ | các hệ số ma trận của một đối môđun | @sec:rphf-comodules |
| $R(G)$ | vành biểu diễn | @sec:rphf-fusion |
| $N_{ij}^l$ | bội của $V_l$ trong $V_i \otimes V_j$ | @sec:rphf-fusion |
| $\nu(\chi)$ | chỉ số Frobenius-Schur | @sec:rphf-indicators |
| $M^{\mathrm{co}}$ | không gian các phần tử đối bất biến của một môđun Hopf | @sec:rphf-integrals |
| $t$, $\lambda$ | các tích phân trái của $H$ và của $H^*$ | @sec:rphf-integrals |
| $R$, $R_{12}$, $R_{13}$, $R_{23}$, $R_{21}$ | một R-ma trận phổ dụng, và các bản sao của nó trong $A^{\otimes 3}$ và $A^{\otimes 2}$ | @sec:rphf-r-matrices |
| $\Delta^{\mathrm{op}}$ | phép đối nhân ngược | @sec:rphf-r-matrices |
