---
title: "Tóm tắt"
source: content/G9-differential-topology/08-cobordism/summary.md
source_hash: "d8bb2cc5"
translator: agent
reviewed_by: ""
---

- Hai $n$-đa tạp đóng cobordant với nhau nếu chúng cùng nhau là biên của một đa tạp compact (@def:cobd-cobordism). Các lớp tạo thành các nhóm $\mathfrak{N}_n$, trong đó $2x = 0$, và các nhóm $\Omega_n$ khi có định hướng. Với phép nhân, chúng tạo thành các vành phân bậc (@thm:cobd-group). Lớp của một tổng liên thông là tổng của các lớp (@eq:cobd-sum).
- Ta có $\mathfrak{N}_0 = \mathbb{Z}/2$, $\mathfrak{N}_1 = 0$, $\mathfrak{N}_2 = \mathbb{Z}/2$ với phần tử sinh $[\mathbb{R}P^2]$, $\Omega_0 = \mathbb{Z}$ và $\Omega_1 = \Omega_2 = 0$ (@prop:cobd-low).
- Hai đa tạp cobordant với nhau khi và chỉ khi hữu hạn phẫu thuật đưa đa tạp này đến đa tạp kia (@thm:cobd-surgery). Với số chiều $m \geq 4$, mỗi lớp có định hướng chứa một đa tạp đơn liên (@prop:cobd-simply-connected).
- Các lớp đồng luân của các ánh xạ $M \to S^k$ là các lớp cobordism có khung pháp của các đa tạp con có khung pháp với đối chiều $k$ (@thm:cobd-pontryagin). Lớp của một ánh xạ là nghịch ảnh của một giá trị chính quy với khung pháp của nghịch ảnh đó. Ánh xạ ứng với một đa tạp con có khung pháp biến phần bù của một ống thành một điểm.
- Bất biến Hopf của $f \colon S^{2n-1} \to S^n$ là số móc nối của hai thớ (@prop:cobd-hopf-linking).
- Ta có $\pi_3(S^2) = \mathbb{Z}$ theo số móc nối $\operatorname{lk}(K, K^+)$, và ánh xạ Hopf là một phần tử sinh. Với $n \geq 3$, ta có $\pi_{n+1}(S^n) = \mathbb{Z}/2$ theo số vòng quay của khung pháp (@thm:cobd-hopf-classes).
- Với $k \geq n + 2$ và $N \geq n + k + 1$, tập các lớp đồng luân của các ánh xạ từ $S^{n+k}$ vào không gian Thom của các $k$-phẳng trong $\mathbb{R}^N$ là $\mathfrak{N}_n$ (@thm:cobd-thom).
- Phát biểu không chứng minh: $\mathfrak{N}_*$ là một vành đa thức trên $\mathbb{F}_2$ với một phần tử sinh trong mỗi bậc không có dạng $2^j - 1$. Vành $\Omega_* \otimes \mathbb{Q}$ là vành đa thức theo các $[\mathbb{C}P^{2k}]$ (@thm:cobd-ring).
- Nếu $M$ là biên thì $\chi(M)$ chẵn (@prop:cobd-euler). Nếu $M$ là biên có định hướng thì $\sigma(M) = 0$, vì các lớp mở rộng được lên $W$ tạo thành một không gian con đẳng hướng có số chiều bằng một nửa (@lem:cobd-half). Ký số có tính cộng và tính nhân (@thm:cobd-signature).
- Phát biểu không chứng minh: các số Stiefel-Whitney quyết định lớp trong $\mathfrak{N}_n$, và cùng với các số Pontryagin, chúng quyết định lớp trong $\Omega_n$ (@thm:cobd-numbers).
- Ký số của một dạng nguyên được tính bằng một phép rút gọn chính xác với các phần tử trụ hữu tỉ (@alg:cobd-signature). Cỡ của các nhóm được tính bằng cách đếm các đơn thức (@alg:cobd-ranks).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathfrak{N}_n$ | nhóm các $n$-đa tạp đóng sai khác một cobordism | @sec:cobd-groups |
| $\Omega_n$ | nhóm các $n$-đa tạp đóng có định hướng sai khác một cobordism có định hướng | @sec:cobd-groups |
| $\mathfrak{N}_*$ | vành cobordism không có định hướng | @sec:cobd-groups |
| $\Omega_*$ | vành cobordism có định hướng | @sec:cobd-groups |
| $H(f)$ | bất biến Hopf của một ánh xạ $f \colon S^{2n-1} \to S^n$ | @sec:cobd-framed |
| $\pi_n(X)$ | các lớp đồng luân của các ánh xạ $S^n \to X$, ở đây với $X$ là các mặt cầu | @sec:cobd-framed |
| $\delta(K, v)$ | số trong $\mathbb{Z}/2$ của một vòng móc $K$ với khung pháp $v$ | @sec:cobd-framed |
| $\mathrm{Th}(E)$ | không gian Thom của một phân thớ vectơ $E$ | @sec:cobd-thom |
| $T_{k,N}$ | không gian Thom của các $k$-phẳng trong $\mathbb{R}^N$ | @sec:cobd-thom |
| $c_M$ | ánh xạ vào không gian Thom sinh ra từ một đa tạp con $M$ | @sec:cobd-thom |
| $Q_M$ | dạng trên đối đồng điều bậc giữa của một đa tạp đóng có định hướng $M$ | @sec:cobd-numbers |
| $\sigma(M)$ | ký số của một đa tạp đóng có định hướng $M$ | @sec:cobd-numbers |
