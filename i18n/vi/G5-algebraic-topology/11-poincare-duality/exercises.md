---
title: "Bài tập"
source: content/G5-algebraic-topology/11-poincare-duality/exercises.md
source_hash: "b378771f"
translator: agent
reviewed_by: ""
---

::: exercise exr:pdual-torus-form {level=1}
Cho $\alpha$, $\beta$ là cơ sở của $H^1(T)$ trong @prop:cup-surfaces, sao cho $Q_T$ có ma trận $\left( \begin{smallmatrix} 0 & 1 \\ -1 & 0 \end{smallmatrix} \right)$. Hãy tính $Q_T(2 \alpha + \beta, \alpha + \beta)$ và $Q_T(\alpha + \beta, \alpha + \beta)$. Hãy tìm ma trận của $Q_T$ trong cơ sở $\alpha + \beta$, $\beta$, và kiểm tra rằng định thức của nó bằng $1$.
:::

::: exercise exr:pdual-three-manifold {level=1}
Cho $M$ là một đa tạp đóng liên thông định hướng được $3$ chiều. Giả sử $H_1(M) \cong \mathbb{Z}^2$. Hãy tìm $H_k(M)$ và $H^k(M)$ với mọi $k$. Sau đó hãy làm tương tự khi $H_1(M) \cong \mathbb{Z}^2 \oplus \mathbb{Z}/3$.
:::

::: exercise exr:pdual-cpn-betti {level=1}
Hãy viết các số Betti của $\mathbb{C}P^2$ và của $\mathbb{C}P^3$ từ @prop:cell-cpn, và kiểm tra tính đối xứng của @cor:pdual-betti-symmetry. Hãy tính $\chi(\mathbb{C}P^n)$ với mọi $n$.
:::

::: exercise exr:pdual-lean-det {level=1 lean=true}
Hãy chứng minh trong Lean rằng ma trận của dạng giao của mặt xuyến có định thức bằng $1$. Hãy dùng `Matrix.det_fin_two_of`.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic

example : Matrix.det !![(0 : ℤ), 1; -1, 0] = 1 := by
  sorry
```
:::

::: lean exr:pdual-lean-det
:::

::: exercise exr:pdual-rp2 {level=2}
Hãy dùng $H_\bullet(\mathbb{R}P^2) = \mathbb{Z}, \mathbb{Z}/2, 0$ và @prop:coh-rpn để chứng tỏ rằng $H^k(\mathbb{R}P^2) \not\cong H_{2-k}(\mathbb{R}P^2)$ với $k = 0$ và với $k = 2$. Sau đó hãy tính các nhóm với hệ số trong $\mathbb{Z}/2$, và kiểm tra @thm:pdual-closed ở mỗi bậc.
:::

::: exercise exr:pdual-odd-euler {level=2}
Hãy tính $\chi$ cho $\mathbb{R}P^3$, cho không gian thấu kính $L(m, r)$ và cho mặt xuyến $3$ chiều $T^3$, có một cấu trúc CW với $1$, $3$, $3$ và $1$ ô. Sau đó hãy cho một đa tạp đóng $4$ chiều với $\chi \ne 0$ và một đa tạp với $\chi = 0$. Vì sao chứng minh của @prop:pdual-odd-euler thất bại với $n = 4$?
:::

::: exercise exr:pdual-cp2-ring {level=2}
Hãy chứng minh trực tiếp, với $n = 2$, kết quả của @prop:pdual-cpn: chứng tỏ rằng $x^2$ sinh ra $H^4(\mathbb{C}P^2)$. Sau đó cho $f \colon \mathbb{C}P^2 \to \mathbb{C}P^2$ là một ánh xạ với $f^* x = d x$. Hãy chứng tỏ rằng $f^* (x^2) = d^2 x^2$ và $f$ có bậc $d^2$. Hãy kết luận rằng không có ánh xạ $\mathbb{C}P^2 \to \mathbb{C}P^2$ nào có bậc $-1$.
:::

::: exercise exr:pdual-z2-class {level=2}
Hãy lấy phép tam giác phân của $\mathbb{R}P^2$ với $6$ đỉnh trong Mục 11.1. Hãy chứng tỏ rằng tổng $10$ tam giác của nó là một chu trình với hệ số trong $\mathbb{Z}/2$, và nó không phải là một chu trình với bất kỳ cách chọn dấu nào trên $\mathbb{Z}$. Hãy giải thích vì sao tổng này là lớp cơ bản của @thm:pdual-fundamental-class với hệ số $\mathbb{Z}/2$. Hãy làm tương tự cho chai Klein xem như một phức Delta với hai tam giác.
:::

::: exercise exr:pdual-noncompact {level=2}
Cho $M$ là một đa tạp liên thông $n$ chiều không compact. Hãy chứng tỏ rằng $H_n(M; R) = 0$ với mỗi vành $R$: bằng @thm:pdual-duality khi $M$ là $R$-định hướng, và trong trường hợp tổng quát bằng @lem:pdual-compact. Sau đó hãy dùng @thm:pdual-duality để tìm $H^k_c(M; \mathbb{Z})$ với $M = S^1 \times \mathbb{R}$ và $M = M_g \setminus \{ x \}$, và $H^k_c(M; \mathbb{Z}/2)$ cho dải Möbius mở.
:::

::: exercise exr:pdual-pairing-compute {level=2 compute=true}
Hãy dùng các hàm `DualComplex`, `FundamentalClass` và `Pairing` của `examples/G5/duality` cho mặt xuyến với $7$ đỉnh, và cho các mặt giống $2$ và $3$ được dựng từ nó bằng `ConnectedSum`. Với mỗi mặt, hãy in số ô của phức đối ngẫu, và ma trận của phép ghép cặp trên $H^1$ cùng định thức của nó. Hãy kiểm tra rằng mỗi ma trận là phản đối xứng với định thức $\pm 1$, và ma trận theo modulo $2$ của $\mathbb{R}P^2$ là $(1)$. Trước tổng thứ hai, hãy đánh số lại các đỉnh sao cho mặt giống $2$ lại có tam giác $\{ 0, 1, 3 \}$.
:::

::: exercise exr:pdual-top-homology-proof {level=3}
Mục 11.3 chứng minh @thm:pdual-top-homology từ @lem:pdual-compact và xử lý phần 3 trong hai dòng. Hãy chứng minh phần 3 một cách chi tiết. Trước hết hãy chứng tỏ rằng $H_k(M \mid x; \mathbb{Z}/2) \cong \mathbb{Z}/2$ với $k = n$ và bằng $0$ trong các trường hợp khác, và mỗi đa tạp có đúng một $\mathbb{Z}/2$-định hướng. Sau đó hãy đi qua chứng minh của @lem:pdual-compact với $\mathbb{Z}/2$ thay cho $\mathbb{Z}$, và cho biết định hướng được dùng ở bước nào.
:::

::: exercise exr:pdual-cap-cup-proof {level=3}
Hãy chứng minh @prop:pdual-cap-cup ở mức đối xích. Hãy chứng tỏ rằng $f_\# (f^\# \varphi \frown \sigma) = \varphi \frown f_\# \sigma$, rằng $\psi(\varphi \frown \sigma) = (\varphi \smile \psi)(\sigma)$, và rằng $(\varphi \smile \psi) \frown \sigma = \psi \frown (\varphi \frown \sigma)$, với mỗi đơn hình kỳ dị $\sigma$ có số chiều thích hợp.
:::

::: exercise exr:pdual-duality-rn {level=3}
Hãy chứng minh trực tiếp @thm:pdual-duality với $M = \mathbb{R}^n$ và với mỗi tập mở lồi $U \subseteq \mathbb{R}^n$. Hãy dùng họ đồng cuối gồm các hình cầu đóng hoặc các tập lồi compact, @lem:pdual-convex và @eq:pdual-cap-top. Phần tử khả nghịch nào của $R$ xuất hiện khi định hướng của $U$ bị đảo ngược?
:::

::: exercise exr:pdual-cp2-sum {level=3}
Với các đa tạp đóng liên thông đã định hướng $4$ chiều $M$ và $N$, hãy chứng tỏ rằng $H^2(M \# N) \cong H^2(M) \oplus H^2(N)$ và $Q_{M \# N}$ là tổng trực giao của $Q_M$ và $Q_N$. Hãy dùng ánh xạ $M \# N \to M \vee N$ co mặt cầu dọc theo đó hai mảnh được dán lại thành một điểm, và @prop:cup-wedge. Sau đó hãy dùng @thm:cup-kunneth để chứng tỏ rằng $Q_{S^2 \times S^2}$ có ma trận $\left( \begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix} \right)$. Hãy chứng tỏ rằng $\mathbb{C}P^2 \# \mathbb{C}P^2$ và $S^2 \times S^2$ không có cùng kiểu đồng luân. Hãy làm tương tự cho $S^2 \times S^2$ và $\mathbb{C}P^2 \# \overline{\mathbb{C}P^2}$, trong đó gạch ngang trên đầu đảo ngược định hướng, hai đa tạp này có cùng ký số.
:::

::: exercise exr:pdual-degree-one {level=3}
Cho $f \colon M \to N$ là một ánh xạ giữa các đa tạp đóng liên thông đã định hướng $n$ chiều với $f_* [M] = [N]$. Hãy chứng tỏ rằng $f_*(f^* a \frown [M]) = a \frown [N]$ với mỗi $a \in H^k(N)$. Hãy suy ra rằng $f_* \colon H_k(M) \to H_k(N)$ là toàn ánh và $f^* \colon H^k(N) \to H^k(M)$ là đơn ánh với mỗi $k$. Hãy chứng tỏ rằng không có ánh xạ $S^2 \to T$ nào với $f_* [S^2] = [T]$.
:::

::: exercise exr:pdual-hc-mv {level=3}
Hãy tính $H^k_c(S^1 \times \mathbb{R}; \mathbb{Z})$ từ @def:pdual-compact-supports, dùng họ đồng cuối $S^1 \times [-r, r]$. Hãy so sánh kết quả với @exr:pdual-noncompact. Sau đó hãy chứng tỏ rằng $H^k_c$ không bất biến qua tương đương đồng luân, và một ánh xạ riêng, tức một ánh xạ mà nghịch ảnh của các tập compact là compact, cảm sinh các ánh xạ trên $H^k_c$.
:::

::: exercise exr:pdual-poincare1899b {level=4 source=poincare1899b}
Trong phần bổ sung thứ nhất của mình, Poincaré đã trả lời phản bác của Heegaard đối với phép đối ngẫu năm 1895 bằng các ô đối ngẫu. Cho $\mathcal{K}$ là một đa tạp đóng định hướng được $n$ chiều được tam giác phân, trong đó ô đối ngẫu của mỗi đơn hình $k$ chiều là một ô có số chiều $n - k$. Hãy chứng tỏ rằng phức xích ô của các ô đối ngẫu đẳng cấu với phức đối xích đơn hình của $\mathcal{K}$, với bậc $k$ được gửi thành $n - k$ và với các dấu thích hợp, như @prop:pdual-dual-surface cho thấy với $n = 2$. Hãy suy ra $H_{n-k}(M) \cong H^k(M)$ và tính đối xứng của các số Betti và của phần xoắn. Giả thiết nào không thỏa mãn với $\mathbb{R}P^2$, và điều gì còn lại với $\mathbb{Z}/2$?
:::

::: exercise exr:pdual-lefschetz1926 {level=4 source=lefschetz1926}
Lefschetz đã định nghĩa số giao của hai chu trình có số chiều bù nhau ở vị trí tổng quát là một tổng các dấu trên các điểm mà chúng cắt nhau. Trên mặt xuyến $\mathbb{R}^2 / \mathbb{Z}^2$, cho $c_1$ và $c_2$ là ảnh của các đường thẳng qua $0$ theo các hướng $(p, q)$ và $(r, s)$, với $\gcd(p, q) = \gcd(r, s) = 1$ và $p s - q r \ne 0$. Hãy chứng tỏ rằng chúng cắt nhau tại đúng $|p s - q r|$ điểm, tất cả cùng một dấu. Cho $a_1$ và $a_2$ là các lớp của $H^1(T)$ với $a_i \frown [T] = [c_i]$. Hãy chứng tỏ rằng $Q_T(a_1, a_2) = \pm (p s - q r)$, sao cho số giao là dạng giao sai khác một dấu được cố định bởi các quy ước.
:::
