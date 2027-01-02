---
title: Tóm tắt
source: content/G10-homotopy-theory/01-higher-homotopy-groups/summary.md
source_hash: "fd372f2f"
translator: agent
reviewed_by: ""
---

- Ánh xạ Hopf $\eta \colon S^3 \to S^2$ bằng không trên đồng điều rút gọn, nhưng nó không đồng luân với một ánh xạ hằng (@sec:hhgp-opening).
- $\pi_n(X, x_0)$ là tập các lớp của các ánh xạ $(I^n, \partial I^n) \to (X, x_0)$, và cũng là tập các lớp bảo toàn điểm gốc của các ánh xạ $(S^n, s_0) \to (X, x_0)$ (@def:hhgp-homotopy-group, @lem:hhgp-cube-sphere). Nó là một nhóm với $n \ge 1$ và là nhóm abel với $n \ge 2$, và các ánh xạ bảo toàn điểm gốc cảm sinh các đồng cấu (@prop:hhgp-abelian, @prop:hhgp-induced).
- $\pi_i(S^n)$ có một phần tử với $i < n$, và bậc gửi $\pi_n(S^n)$ lên $\mathbb{Z}$ (@prop:hhgp-spheres).
- Một đường $\gamma$ từ $x_0$ đến $x_1$ cho một đẳng cấu $\beta_\gamma \colon \pi_n(X, x_1) \to \pi_n(X, x_0)$ chỉ phụ thuộc vào lớp của $\gamma$. Vậy $\pi_1$ tác động lên $\pi_n$, và với $n = 1$ tác động là phép liên hợp (@prop:hhgp-change-basepoint). Một tương đương đồng luân cảm sinh các đẳng cấu trên mọi $\pi_n$ (@prop:hhgp-homotopy-invariance).
- Với một phức CW $Z$ và một không gian liên thông đường $X$, các lớp tự do $[Z, X]$ là các quỹ đạo của $\pi_1(X, x_0)$ trên các lớp bảo toàn điểm gốc $[Z, X]_*$ (@prop:hhgp-free-classes).
- $\pi_n$ biến tích thành tích, và một phép phủ cảm sinh các đẳng cấu trên $\pi_n$ với $n \ge 2$ (@prop:hhgp-product, @prop:hhgp-covering). Vậy $\pi_n(S^1) = \pi_n(T^2) = 0$ và $\pi_n(\mathbb{R}P^m) \cong \pi_n(S^m)$ với $n \ge 2$, và $\mathbb{R}P^2$ không phải là một không gian abel (@ex:hhgp-circle-torus-rp, @ex:hhgp-rp2-action).
- Các bậc trên các mặt cầu của phủ phổ dụng gửi $\pi_2(S^1 \vee S^2)$ lên $\mathbb{Z}[t, t^{-1}]$ (@ex:hhgp-wedge-pi2).
- Các nhóm tương đối $\pi_n(X, A, x_0)$ thỏa mãn tiêu chuẩn nén và nằm trong dãy khớp dài của một cặp (@def:hhgp-relative, @prop:hhgp-compression-criterion, @thm:hhgp-pair-sequence).
- $[\Sigma X, Y]_* \cong [X, \Omega Y]_*$ và $\pi_n(\Omega X) \cong \pi_{n+1}(X)$ (@thm:hhgp-suspension-loop, @cor:hhgp-loop-shift). Với một phức CW, phép treo rút gọn và phép treo không rút gọn có cùng kiểu đồng luân (@prop:hhgp-reduced-unreduced).
- Trong một H-không gian, $\pi_1$ tác động như ánh xạ đồng nhất lên các lớp bảo toàn điểm gốc, và tổng của $\pi_n$ là tích qua $\mu$ (@prop:hhgp-h-space-action, @lem:hhgp-eckmann-hilton, @cor:hhgp-h-space-sum).
- $S^k \wedge S^l \cong S^{k+l}$, và ánh xạ dán của ô cao nhất của $S^k \times S^l$ cho tích Whitehead $[\alpha, \beta] \in \pi_{k+l-1}(X)$ (@prop:hhgp-smash-spheres, @def:hhgp-whitehead-product).
- Bất biến Hopf $H \colon \pi_{2n-1}(S^n) \to \mathbb{Z}$ là một đồng cấu, và $H([\iota_n, \iota_n]) = \pm 2$ với $n$ chẵn. Vậy $\pi_{2n-1}(S^n)$ có một hạng tử trực tiếp $\mathbb{Z}$ (@prop:hhgp-hopf-homomorphism, @prop:hhgp-whitehead-hopf, @cor:hhgp-z-summand). Ánh xạ $(z, w) \mapsto [z^a : w^b]$ có bất biến Hopf $ab$ (@lem:hhgp-hopf-composite, @ex:hhgp-hopf-ab).
- Bậc của một ánh xạ đơn hình giữa các mặt cầu là một phép đếm có dấu các nghịch ảnh của một đơn hình (@prop:hhgp-simplicial-degree). Gói Go `degrees` tính nó, và gói này tính số móc nối của hai thớ (@alg:hhgp-simplicial-degree, @alg:hhgp-linking).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I^n$, $\partial I^n$ | hình lập phương đơn vị và biên của nó | @sec:hhgp-groups |
| $\pi_n(X, x_0)$ | nhóm đồng luân thứ $n$ của $X$ tại $x_0$ | @sec:hhgp-groups |
| $f + g$ | tổng của hai ánh xạ từ $I^n$ dọc theo tọa độ thứ nhất | @sec:hhgp-groups |
| $\varphi_n$, $s_0$ | ánh xạ cố định $I^n \to S^n$ và điểm gốc của $S^n$ | @sec:hhgp-groups |
| $\iota_n$ | lớp của ánh xạ đồng nhất trong $\pi_n(S^n, s_0)$ | @sec:hhgp-groups |
| $\varphi_*$ | đồng cấu mà một ánh xạ bảo toàn điểm gốc $\varphi$ cảm sinh | @sec:hhgp-groups |
| $\beta_\gamma$ | phép đổi điểm gốc dọc theo một đường $\gamma$ | @sec:hhgp-basepoint |
| $\gamma \cdot a$ | tác động của $[\gamma] \in \pi_1(X, x_0)$ lên $a \in \pi_n(X, x_0)$ | @sec:hhgp-basepoint |
| $[Z, X]_*$ | các lớp đồng luân bảo toàn điểm gốc của các ánh xạ bảo toàn điểm gốc $Z \to X$ | @sec:hhgp-basepoint |
| $J^{n-1}$ | bao đóng của các mặt của $I^n$ khác mặt $s_n = 0$ | @sec:hhgp-relative |
| $\pi_n(X, A, x_0)$ | nhóm đồng luân tương đối thứ $n$ | @sec:hhgp-relative |
| $\Omega X$ | không gian vòng của $X$ tại điểm gốc của nó | @sec:hhgp-loops |
| $\Sigma X$, $t \wedge x$ | phép treo rút gọn của $X$ và các điểm của nó | @sec:hhgp-loops |
| $E$ | đồng cấu treo $\pi_i(X) \to \pi_{i+1}(\Sigma X)$ | @sec:hhgp-loops |
| $f \odot g$ | tích qua $\mu$ của hai ánh xạ vào một H-không gian | @sec:hhgp-h-spaces |
| $X \wedge Y$, $x \wedge y$ | tích smash của $X$ và $Y$ và các điểm của nó | @sec:hhgp-whitehead-product |
| $[\alpha, \beta]$ | tích Whitehead của hai lớp đồng luân | @sec:hhgp-whitehead-product |
| $H(f)$ | bất biến Hopf có dấu của một ánh xạ $(I^{2n-1}, \partial I^{2n-1}) \to (S^n, s_0)$ | @sec:hhgp-whitehead-product |
| $g_{a,b}$ | ánh xạ $(z, w) \mapsto [z^a : w^b]$ từ $S^3$ vào $S^2$ | @sec:hhgp-whitehead-product |
