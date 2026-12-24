---
title: "Tóm tắt"
source: content/G5-algebraic-topology/11-poincare-duality/summary.md
source_hash: "6b5ecb8e"
translator: agent
reviewed_by: ""
---

- Các ô đối ngẫu của một mặt được tam giác phân tạo thành một cấu trúc ô thứ hai, mà phức xích của nó là phức đối xích của cấu trúc thứ nhất, với các bậc bị đảo ngược. Trên $\mathbb{Z}$, điều này cần các tam giác được định hướng nhất quán (@def:pdual-dual-cells, @prop:pdual-dual-surface, @eq:pdual-dual-matrices, @alg:pdual-dual-complex).
- Một định hướng địa phương là một phần tử sinh của $H_n(M \mid x) \cong \mathbb{Z}$, và một định hướng là một cách chọn chúng nhất quán địa phương. Các định hướng địa phương tạo thành một phủ hai tầng $\hat{M}$, và một $M$ liên thông là định hướng được khi $\hat{M}$ không liên thông. Mỗi đa tạp có duy nhất một định hướng $\mathbb{Z}/2$ (@def:pdual-local-orientation, @def:pdual-orientation, @def:pdual-r-orientation, @prop:pdual-orientation-cover, @prop:pdual-z2-orientable).
- Một đa tạp $n$ chiều đóng, liên thông có $H_n(M) \cong \mathbb{Z}$ nếu nó định hướng được và $H_n(M) = 0$ nếu không, và $H_k(M) = 0$ với $k > n$. Một định hướng cho lớp cơ bản $[M]$, lớp này hạn chế thành định hướng địa phương tại mỗi điểm (@lem:pdual-compact, @thm:pdual-top-homology, @def:pdual-fundamental-class, @thm:pdual-fundamental-class, @alg:pdual-orient).
- Tích cap $\varphi \frown \sigma = \varphi(\sigma \vert [v_0, \ldots, v_p]) \, \sigma \vert [v_p, \ldots, v_n]$ thỏa mãn một quy tắc Leibniz, có tính tự nhiên, và cho $\langle b, a \frown x \rangle = \langle a \smile b, x \rangle$ (@def:pdual-cap, @eq:pdual-cap-boundary, @prop:pdual-cap-cup).
- Đối đồng điều với giá compact là giới hạn thuận của $H^k(M \mid K)$ theo các tập compact $K$. Với một đa tạp đã $R$-định hướng có số chiều $n$, ánh xạ $D_M \colon H^k_c(M; R) \to H_{n-k}(M; R)$ là một đẳng cấu. Chứng minh đi từ các tập lồi tới mọi đa tạp bằng Mayer-Vietoris và giới hạn thuận (@def:pdual-direct-limit, @def:pdual-compact-supports, @def:pdual-duality-map, @lem:pdual-mv, @thm:pdual-duality).
- Với một đa tạp đóng đã $R$-định hướng, $a \mapsto a \frown [M]$ là một đẳng cấu $H^k(M; R) \to H_{n-k}(M; R)$, và với $\mathbb{Z}/2$ điều này đúng cho mọi đa tạp đóng (@thm:pdual-closed).
- Phép ghép cặp tích cup không suy biến trên một trường và đơn môđula theo môđun phần xoắn trên $\mathbb{Z}$. Vậy $b_k = b_{n-k}$, phần xoắn của $H_k$ và của $H_{n-k-1}$ trùng nhau, và các đa tạp đóng có số chiều lẻ có $\chi = 0$ (@thm:pdual-pairing, @cor:pdual-betti-symmetry, @prop:pdual-odd-euler).
- Dạng giao của một đa tạp đóng đã định hướng $2m$ chiều là đơn môđula, đối xứng khi $m$ chẵn và thay phiên khi $m$ lẻ. Đối ngẫu cho các vành của $\mathbb{C}P^n$ và của $\mathbb{R}P^n$ với $\mathbb{Z}/2$, và chứng tỏ rằng $S^2 \vee S^4$ không có kiểu đồng luân của đa tạp đóng nào (@def:pdual-intersection-form, @alg:pdual-pairing, @prop:pdual-cpn, @prop:pdual-wedge).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[M]$ | lớp cơ bản của một đa tạp đóng đã định hướng $M$ | @sec:pdual-fundamental-class |
| $\varphi \frown \sigma$, $a \frown x$ | tích cap của một đối xích và một xích, hoặc của một lớp đối đồng điều và một lớp đồng điều | @sec:pdual-cap |
| $\varinjlim$ | giới hạn thuận của một hệ thuận các nhóm abel | @sec:pdual-duality |
| $H^k_c(M; R)$ | đối đồng điều với giá compact $H^k_c(M; R)$ của một đa tạp $M$ | @sec:pdual-duality |
| $D_M$ | ánh xạ đối ngẫu Poincaré từ $H^k_c(M; R)$ tới $H_{n-k}(M; R)$ của một đa tạp đã định hướng $M$ | @sec:pdual-duality |
| $Q_M$ | dạng giao của một đa tạp đóng đã định hướng $M$ có số chiều chẵn | @sec:pdual-consequences |
