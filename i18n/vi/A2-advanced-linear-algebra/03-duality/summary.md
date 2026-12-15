---
title: Tóm tắt
source: content/A2-advanced-linear-algebra/03-duality/summary.md
source_hash: "e47f3c58"
translator: agent
reviewed_by: ""
---

- Một phiếm hàm tuyến tính trên $V$ là một ánh xạ tuyến tính $V \to F$. Các phiếm hàm tạo thành không gian đối ngẫu $V^{*} = \operatorname{Hom}(V, F)$. Trên $F^n$ một phiếm hàm là một hàng, và phép lấy giá trị tại một điểm, tích phân và vết là các phiếm hàm. Một phiếm hàm khác không có hạt nhân đối chiều 1.
- Một cơ sở $b_1, \dots, b_n$ của $V$ có một cơ sở đối ngẫu $\varphi_1, \dots, \varphi_n$ với $\varphi_i(b_j) = \delta_{ij}$, nên $\dim V^{*} = \dim V$ (@thm:dual-basis). Các $\varphi_i$ đọc ra tọa độ, và trong $F^n$ chúng là các hàng của $B^{-1}$ (@alg:dual-basis). Mỗi $\varphi_i$ phụ thuộc vào toàn bộ cơ sở.
- Sai khác một hệ số, vết là phiếm hàm duy nhất trên các ma trận có $f(XY) = f(YX)$ (@prop:dual-trace-unique).
- Ánh xạ lấy giá trị $E(v) = \operatorname{ev}_v$ từ $V$ vào không gian song đối ngẫu $V^{**}$ là đơn ánh với số chiều bất kỳ. Nó không cần cơ sở, và trong trường hợp hữu hạn chiều nó là một đẳng cấu (@thm:dual-double-dual). Trong trường hợp vô hạn chiều nó không là toàn ánh.
- Linh hóa tử $W^0$ của một không gian con $W$ là tập các phiếm hàm bằng không trên $W$. Nó là đối ngẫu của $V/W$, và $\dim W + \dim W^0 = \dim V$ (@thm:dual-annihilator-dimension). Ánh xạ $W \mapsto W^0$ cho tương ứng các không gian con của $V$ với các không gian con của $V^{*}$ và đảo ngược quan hệ bao hàm.
- Ánh xạ đối ngẫu của $T \colon V \to W$ là $T'(\psi) = \psi \circ T$, từ $W^{*}$ vào $V^{*}$. Ma trận của nó trong các cơ sở đối ngẫu là ma trận chuyển vị (@thm:dual-map-matrix), và $(ST)' = T'S'$.
- $\ker T' = (\operatorname{im} T)^0$ và $\operatorname{im} T' = (\ker T)^0$. Vậy $\operatorname{rank} T' = \operatorname{rank} T$, chính là đẳng thức giữa hạng hàng và hạng cột (@thm:dual-map-rank).
- Các không gian con có đối chiều 1 là hạt nhân của các phiếm hàm khác không. Tập nghiệm của $m$ phương trình thuần nhất độc lập có số chiều $n - m$.
- Với các nút phân biệt $t_0, \dots, t_n$, cơ sở Lagrange của $\mathcal{P}_n$ có các phép lấy giá trị $\operatorname{ev}_{t_i}$ làm cơ sở đối ngẫu (@prop:dual-lagrange). Vậy $p = \sum_i p(t_i) l_i$, và mọi phiếm hàm, chẳng hạn tích phân, đều là $\sum_i \Lambda(l_i) \operatorname{ev}_{t_i}$. Điều này cho các trọng số của các công thức cầu phương, chẳng hạn $\frac16, \frac23, \frac16$ cho công thức Simpson.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V^{*}$ | không gian đối ngẫu của một không gian vectơ | @sec:dual-functionals |
| $\operatorname{ev}_{t}$ | phép lấy giá trị tại một điểm hay một vectơ, như một phiếm hàm | @sec:dual-functionals |
| $V^{**}$ | không gian song đối ngẫu của một không gian vectơ | @sec:dual-double-dual |
| $W^0$ | linh hóa tử của một không gian con | @sec:dual-annihilators |
| $T'$ | ánh xạ đối ngẫu của một ánh xạ tuyến tính | @sec:dual-map |
