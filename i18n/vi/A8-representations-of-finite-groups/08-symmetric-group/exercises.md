---
title: "Bài tập"
source: content/A8-representations-of-finite-groups/08-symmetric-group/exercises.md
source_hash: "737ce032"
translator: agent
reviewed_by: ""
---

::: exercise exr:symr-five-classes {level=1}
Viết mỗi phân hoạch của $5$ thành kiểu chu trình của một hoán vị trong $S_5$, và cho biết cỡ của mỗi lớp bằng @prop:symr-centralizer-order. Những lớp nào nằm trong $A_5$?
:::

::: exercise exr:symr-z-221 {level=1}
Tính $z_{(2, 2, 1)}$. Liệt kê các phần tử của tâm hóa tử của $(1\ 2)(3\ 4)$ trong $S_5$, và tìm cỡ của lớp của nó.
:::

::: exercise exr:symr-dim-m32 {level=1}
Chứng minh rằng $\dim M^{(3, 2)} = 10$. Tính $\xi^{(3, 2)}$ trên bảy lớp của $S_5$ bằng cách đếm các tabloid bất động.
:::

::: exercise exr:symr-incomparable {level=1}
Chứng minh rằng hai phân hoạch bất kỳ của $5$ đều so sánh được theo thứ tự trội. Tìm tất cả các cặp phân hoạch của $6$ không so sánh được.
:::

::: exercise exr:symr-centralizer-count {level=2}
Chứng minh @prop:symr-centralizer-order theo một cách khác. Viết các chu trình của một hoán vị kiểu $\lambda$ thành các cặp ngoặc có độ dài $\lambda_1, \lambda_2, \dots$, và điền $1, \dots, n$ vào các cặp ngoặc theo tất cả $n!$ cách. Chứng minh rằng mỗi hoán vị kiểu $\lambda$ sinh ra từ đúng $z_\lambda$ cách điền.
:::

::: exercise exr:symr-transpose-min {level=2}
Chứng minh @prop:symr-dominance-transpose theo một cách khác. Chứng minh rằng $\lambda'_1 + \dots + \lambda'_j = \min_{r \ge 0}\left(rj + \sum_{i > r}\lambda_i\right)$, và dùng công thức này để so sánh $\lambda'$ với $\mu'$.
:::

::: exercise exr:symr-hook-character {level=2}
Chứng minh rằng $\chi^{(2, 1^{n - 2})} = \varepsilon(\pi - 1)$, trong đó $\pi$ là đặc trưng hoán vị trên $n$ điểm. Tính các giá trị của đặc trưng này tại một phép chuyển vị và tại một chu trình độ dài $n$.
:::

::: exercise exr:symr-rational-powers {level=2}
Chứng minh @cor:symr-rational theo một cách khác. Cho $\sigma \in S_n$ có cấp $m$. Chứng minh rằng $\sigma^k$ liên hợp với $\sigma$ với mỗi $k$ nguyên tố cùng nhau với $m$. Lấy trung bình $\chi(\sigma^k)$ trên các $k$ này, và chứng minh rằng $\chi(\sigma)$ hữu tỉ với mọi đặc trưng $\chi$.
:::

::: exercise exr:symr-sum-z {level=2}
Chứng minh rằng $\sum_\lambda 1/z_\lambda = 1$ và, với $n \ge 2$, $\sum_\lambda \varepsilon(\lambda)/z_\lambda = 0$, với các tổng lấy trên các phân hoạch của $n$. Ở đây $\varepsilon(\lambda)$ là dấu của một hoán vị có kiểu chu trình $\lambda$.
:::

::: exercise exr:symr-s4-matrices {level=2}
Tính $\langle \xi^\lambda, \xi^\mu \rangle$ với mọi phân hoạch $\lambda$ và $\mu$ của $4$ bằng cách đếm ma trận (@prop:symr-gram). Dùng @prop:symr-triangular để viết mỗi $\xi^\lambda$ thành một tổng của các $\chi^\mu$.
:::

::: exercise exr:symr-lean-inverse {level=2 lean=true}
Mathlib viết kiểu chu trình của một hoán vị $\sigma$ là `σ.cycleType`, và `Equiv.Perm.isConj_iff_cycleType_eq` nói rằng hai hoán vị liên hợp với nhau khi và chỉ khi chúng có cùng kiểu chu trình. Dùng nó để chứng minh rằng mọi hoán vị đều liên hợp với nghịch đảo của nó, nên các đặc trưng của $S_n$ là thực.

```lean
import Mathlib.GroupTheory.Perm.Cycle.Type

example {n : ℕ} (σ : Equiv.Perm (Fin n)) : IsConj σ σ⁻¹ := by
  sorry
```
:::

::: lean exr:symr-lean-inverse
:::

::: exercise exr:symr-s6-table {level=2 compute=true}
Dùng @alg:symr-gram-schmidt để tính bảng của $S_6$ từ các đặc trưng $\xi^\lambda$. Kiểm tra rằng các hàng là trực chuẩn, rằng các bậc là $1, 5, 9, 10, 5, 16, 10, 5, 9, 5, 1$, và rằng chỉ có $\chi^{(3, 2, 1)}$ triệt tiêu tại mọi hoán vị lẻ.
:::

::: exercise exr:symr-row-column-sort {level=3}
Chứng minh phần 1 của @lem:symr-row-column theo một cách khác. Di chuyển các số của $s$ bên trong mỗi cột, từng bước một theo các hàng $i = 1, 2, \dots$ của $t$. Ở bước $i$, đưa các số của $i$ hàng đầu tiên của $t$ vào $i$ hàng đầu tiên của cách điền mới.
:::

::: exercise exr:symr-unique-orbits {level=3}
Chứng minh phần 3 của @thm:symr-unique-common mà không dùng công thức Mackey. Dùng luật thuận nghịch để viết $\langle \xi^\lambda, \varepsilon\xi^{\lambda'} \rangle = \langle \operatorname{Res}_{S_{\lambda'}}\xi^\lambda, \varepsilon \rangle$. Sau đó chứng minh rằng $\varepsilon$ xuất hiện trong đặc trưng hoán vị của một quỹ đạo của $S_{\lambda'}$ trên các tabloid khi và chỉ khi nhóm con ổn định là $1$, và tìm quỹ đạo duy nhất như vậy.
:::

::: exercise exr:symr-split-direct {level=3}
Chứng minh phần 1 và phần 2 của @prop:symr-alternating-split mà không dùng lý thuyết Clifford. Chứng minh rằng $\langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_{A_n} = 1 + \langle \chi, \varepsilon\chi \rangle$. Khi $\chi = \varepsilon\chi$, viết $\operatorname{Res}\chi = \theta_1 + \theta_2$, và chứng minh rằng phép liên hợp bởi $(1\ 2)$ hoán đổi $\theta_1$ và $\theta_2$.
:::

::: exercise exr:symr-s5-gram-schmidt {level=3}
Tính các hàng $\chi^{(2, 2, 1)}$, $\chi^{(2, 1^3)}$ và $\chi^{(1^5)}$ của bảng của $S_5$ bằng quá trình Gram-Schmidt, từ các đặc trưng $\xi^\lambda$ và các hàng đã tìm được trong @sec:symr-tables. Đối chiếu kết quả với @prop:symr-conjugate.
:::

::: exercise exr:symr-frobenius-formula {level=4 source=frobenius1900}
Với một dãy $\alpha = (\alpha_1, \dots, \alpha_k)$ các số nguyên có tổng $n$, đặt $\xi^\alpha = \xi^\mu$ khi các $\alpha_i \ge 0$ sắp lại thành phân hoạch $\mu$, và $\xi^\alpha = 0$ khi có một $\alpha_i < 0$. Cho $\lambda$ có $k$ phần, và đặt $\delta = (k - 1, k - 2, \dots, 0)$.

1. Chứng minh rằng giá trị của $\xi^\alpha$ tại một hoán vị có kiểu chu trình $\rho$ là hệ số của $x_1^{\alpha_1} \cdots x_k^{\alpha_k}$ trong $\prod_j (x_1^{\rho_j} + \dots + x_k^{\rho_j})$.
2. Đặt $\omega_\lambda = \sum_{w \in S_k}\varepsilon(w)\,\xi^{\lambda + \delta - w(\delta)}$, trong đó $w(\delta)_i = \delta_{w(i)}$. Chứng minh rằng số hạng của mỗi $w \ne 1$ có một phân hoạch trội ngặt so với $\lambda$. Suy ra rằng $\omega_\lambda = \chi^\lambda + \sum_{\mu \triangleright \lambda} c_\mu\chi^\mu$ với các số nguyên $c_\mu$.
3. Kiểm tra rằng $\omega_\lambda = \chi^\lambda$ với mọi phân hoạch của $4$. Frobenius đã chứng minh rằng $\omega_\lambda = \chi^\lambda$ trong trường hợp tổng quát.
:::

::: exercise exr:symr-column-sums {level=4 source=young1901}
Với một cách điền $t$ của $(2, 2)$, đặt $e_t = \sum_q \varepsilon(q)\{qt\}$ trong $M^{(2, 2)}$, với tổng lấy trên các hoán vị $q$ biến mỗi cột của $t$ thành chính nó. Cho $t_1$ có các hàng $1, 2$ và $3, 4$, và cho $t_2$ có các hàng $1, 3$ và $2, 4$.

1. Chứng minh rằng $\sigma e_t = e_{\sigma t}$ với $\sigma \in S_4$.
2. Chứng minh rằng $e_{t_1}$ và $e_{t_2}$ sinh ra một môđun con của $M^{(2, 2)}$ có số chiều $2$, và tìm các ma trận của $(1\ 2)$, $(2\ 3)$ và $(3\ 4)$ trong cơ sở này.
3. Chứng minh rằng đặc trưng của nó là $\chi^{(2, 2)}$.
:::
