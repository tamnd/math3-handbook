---
title: "Bài tập"
source: content/G14-cohomology-of-schemes/03-projective-space/exercises.md
source_hash: "504b8ea8"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $k$ là một trường.

::: exercise exr:cpsp-table-space {level=1}
Viết bảng của $h^i(\mathbb{P}^3_k, \mathcal{O}(m))$ với $-7 \leq m \leq 2$, và so sánh các tổng đan dấu với $\binom{m+3}{3}$.
:::

::: exercise exr:cpsp-basis-line {level=1}
Đưa ra một cơ sở của $H^1(\mathbb{P}^1_k, \mathcal{O}(-5))$. Tìm ma trận và hạt nhân của phép nhân với $x_0x_1$ từ không gian này vào $H^1(\mathbb{P}^1_k, \mathcal{O}(-3))$. Phép nhân này là chuyển vị của ánh xạ nào giữa các dạng thuần nhất?
:::

::: exercise exr:cpsp-cubic {level=1}
Cho $C \subseteq \mathbb{P}^2_k$ là một đường cong phẳng bậc ba. Tính $h^0$ và $h^1$ của $\mathcal{O}_C(m)$ với mọi $m$.
:::

::: exercise exr:cpsp-type-product {level=1}
Tìm kiểu phân rã của $(\mathcal{O}(1) \oplus \mathcal{O}(-2)) \otimes (\mathcal{O} \oplus \mathcal{O}(3))$ trên $\mathbb{P}^1_k$, cùng với $h^0$ và $h^1$ của phân thớ này.
:::

::: exercise exr:cpsp-characteristic {level=1}
Đặt $\chi_n(m) = \sum_i (-1)^ih^i(\mathbb{P}^n_k, \mathcal{O}(m))$, với $\mathbb{P}^0_k = \operatorname{Spec} k$. Dùng dãy của một siêu phẳng để chỉ ra rằng $\chi_n(m) - \chi_n(m - 1) = \chi_{n-1}(m)$ với $n \geq 1$. Từ quy tắc này và $\chi_n(0) = 1$, hãy suy ra $\chi_n(m) = \binom{m+n}{n}$ với mọi $m$ mà không dùng cơ sở của các nhóm.
:::

::: exercise exr:cpsp-top-module {level=2}
Cho $A \neq 0$ là một vành, $n \geq 1$, và xét $E = \bigoplus_{m \in \mathbb{Z}} H^n(\mathbb{P}^n_A, \mathcal{O}(m))$ như một môđun phân bậc trên $S = A[x_0, \dots, x_n]$.

1. Mô tả môđun con sinh bởi lớp của $\frac{1}{x^b}$, với $b_j \geq 1$.
2. Chỉ ra rằng mỗi phần tử của $E$ bị một lũy thừa của iđêan $(x_0, \dots, x_n)$ triệt tiêu, và rằng $E$ không hữu hạn sinh.
3. Chỉ ra rằng các phần tử bị mọi $x_j$ triệt tiêu là các bội của $\eta$.
:::

::: exercise exr:cpsp-disjoint {level=2}

1. Dùng @prop:cpsp-hypersurface, chỉ ra rằng hai đường cong phẳng $V_+(F)$ và $V_+(G)$ trong $\mathbb{P}^2_k$ luôn cắt nhau.
2. Cho $C, C' \subseteq \mathbb{P}^3_k$ là hai lược đồ con đóng khác rỗng, rời nhau, có số chiều $1$. Chỉ ra rằng $C \cup C'$ không phải là giao đầy đủ. Tìm các phần tử sinh của iđêan trong trường hợp hai đường thẳng $V_+(x_0, x_1)$ và $V_+(x_2, x_3)$.
:::

::: exercise exr:cpsp-trivial-canonical {level=2}
Cho $X = V_+(F_1, \dots, F_c) \subseteq \mathbb{P}^n_k$ là một giao đầy đủ kiểu $(d_1, \dots, d_c)$, có số chiều $D \geq 1$. Giả sử $V_+(F_1, \dots, F_i)$ trơn trên $k$ với mỗi $i \leq c$. Chỉ ra rằng $\omega_X \cong \mathcal{O}_X(d_1 + \dots + d_c - n - 1)$. Tìm mọi kiểu có $d_i \geq 2$ và $d_1 + \dots + d_c = n + 1$ với $D = 1, 2, 3$. Đối với các kiểu đó, $h^D(\mathcal{O}_X)$ bằng bao nhiêu?
:::

::: exercise exr:cpsp-rational-quartic {level=2}
Cho $C \subseteq \mathbb{P}^3_k$ là ảnh của $\mathbb{P}^1_k$ qua ánh xạ $(s : t) \mapsto (s^4 : s^3t : st^3 : t^4)$. Chỉ ra rằng ánh xạ này là một phép nhúng đóng. Chỉ ra rằng $C$ không phải là giao đầy đủ, và rằng có đúng một mặt bậc hai chứa $C$.
:::

::: exercise exr:cpsp-exterior-square {level=2}
Cho $\mathcal{E}$ trên $\mathbb{P}^1_k$ có kiểu phân rã $(a_1, \dots, a_r)$. Tìm kiểu phân rã của $\Lambda^2\mathcal{E}$, sai khác thứ tự. Chỉ ra rằng $\Lambda^2\mathcal{E}$ xác định $\mathcal{E}$ với $r = 3$. So sánh các kiểu phân rã $(2, 0, 0, 0)$ và $(1, 1, 1, -1)$.
:::

::: exercise exr:cpsp-lattices {level=2}
Đặt $W = k[t, t^{-1}]^r$. Xét các cặp $(L_0, L_1)$, trong đó $L_0$ là một $k[t]$-môđun con và $L_1$ là một $k[t^{-1}]$-môđun con của $W$, mỗi môđun con được sinh bởi một cơ sở của $W$.

1. Chỉ ra rằng các lớp đẳng cấu của các bó tự do địa phương hạng $r$ trên $\mathbb{P}^1_k$ tương ứng với các cặp như vậy, sai khác tác động của $\operatorname{GL}_r(k[t, t^{-1}])$.
2. Chỉ ra rằng $H^0(\mathcal{E}) \cong L_0 \cap L_1$ và $H^1(\mathcal{E}) \cong W/(L_0 + L_1)$.
3. Cho $L_0 = k[t]^2$, và cho $L_1$ có cơ sở $(t^{-1}, 0)$, $(1, t)$. Tìm một cơ sở của $L_0 \cap L_1$, và chỉ ra rằng đó là một cơ sở của $L_0$ và của $L_1$.
:::

::: exercise exr:cpsp-null-correlation {level=2}
Trên $P = \mathbb{P}^3_k$, đặt $s = x_0\,dx_1 - x_1\,dx_0 + x_2\,dx_3 - x_3\,dx_2$, một lát cắt của $\Omega^1(2)$. Chỉ ra rằng $s$ không bằng $0$ tại điểm nào. Vậy $\mathcal{N} = (\Omega^1(2)/\mathcal{O}s) \otimes \mathcal{O}(-1)$ là một bó tự do địa phương hạng $2$. Nó được gọi là một phân thớ null-correlation. Chỉ ra rằng $\det\mathcal{N} \cong \mathcal{O}$ và $H^1(\mathcal{N}(-1)) \cong k$, và $H^1(\mathcal{N}(m)) = 0$ với $m \neq -1$. Phân thớ $\mathcal{N}$ có phải là một tổng các phân thớ đường không? Tính $h^0(\mathcal{N})$ và $h^0(\mathcal{N}(1))$.
:::

::: exercise exr:cpsp-end-tangent {level=2}
Cho $n \geq 2$ và gọi $\mathcal{T}$ là bó tiếp xúc của $\mathbb{P}^n_k$. Tính $h^i(\mathcal{T} \otimes \mathcal{T}^\vee)$ với mọi $i$. Kết luận rằng $\mathcal{T}$ không phải là tổng trực tiếp của hai bó khác không.
:::

::: exercise exr:cpsp-random-types {level=2 compute=true}
Cho $f = \sum_{e=-2}^{2} c_et^e$ với $c_e \in \mathbb{F}_7$, và gọi $\mathcal{E}_f$ là phân thớ trên $\mathbb{P}^1$ có ma trận $\begin{pmatrix} t^{-3} & f \\ 0 & t^3 \end{pmatrix}$. Tính các kiểu phân rã đối với $100$ đa thức Laurent $f$ ngẫu nhiên, rồi đối với cả $7^5$ đa thức như vậy. Chỉ ra rằng kiểu phân rã là $(3 - \rho, \rho - 3)$, trong đó $\rho$ là hạng của ma trận $(c_{j-i})$ với $0 \leq i, j \leq 2$.
:::

::: exercise exr:cpsp-family {level=3}
Đặt $A = k[s]$, và gọi $\mathcal{E}$ là bó tự do địa phương trên $\mathbb{P}^1_A$ có ma trận chuyển $\begin{pmatrix} t^{-1} & s \\ 0 & t \end{pmatrix}$. Với $c \in k$, gọi $\mathcal{E}_c$ là phân thớ trên $\mathbb{P}^1_k$ ứng với $s = c$.

1. Tìm kiểu phân rã của $\mathcal{E}_c$ với mỗi $c$.
2. Tính các $A$-môđun $H^0(\mathbb{P}^1_A, \mathcal{E}(-1))$ và $H^1(\mathbb{P}^1_A, \mathcal{E}(-1))$. So sánh $H^i(\mathbb{P}^1_A, \mathcal{E}(-1)) \otimes_A A/(s)$ với $H^i(\mathbb{P}^1_k, \mathcal{E}_0(-1))$ khi $i = 0, 1$.
:::

::: exercise exr:cpsp-hypersurface-pairing {level=3}
Cho $n \geq 2$, cho $Y = V_+(F) \subseteq \mathbb{P}^n_k$ là một siêu mặt bậc $d$, và đặt $R = S/(F)$, $e = d - n - 1$.

1. Xây dựng một đẳng cấu $H^{n-1}(\mathcal{O}_Y(m)) \cong \operatorname{Hom}_k(R_{e-m}, k)$ với mỗi $m$.
2. Chỉ ra rằng tích $H^0(\mathcal{O}_Y(m)) \times H^{n-1}(\mathcal{O}_Y(e - m)) \to H^{n-1}(\mathcal{O}_Y(e)) \cong k$ là hoàn hảo.
3. Với $n = 2$, ta suy ra tính đối xứng nào của các số? Kiểm tra tính đối xứng đó cho một đường cong bậc ba bằng @exr:cpsp-cubic.
:::

::: exercise exr:cpsp-general-line {level=4}
Cho $d \geq 1$. Trên $\mathbb{P}^2_k$, gọi $\mathcal{E}$ là đối hạt nhân của $\mathcal{O}(-d) \to \mathcal{O}^3$, $g \mapsto (gx_0^d, gx_1^d, gx_2^d)$. Với một đường thẳng $L$, gọi $(a_1, a_2)$ là kiểu phân rã của $\mathcal{E}|_L$.

1. Chỉ ra rằng $\mathcal{E}$ là tự do địa phương hạng $2$, rằng $a_1 + a_2 = d$ và $a_2 \geq 0$. Chỉ ra rằng $a_2$ là bậc nhỏ nhất của một bộ ba khác không $(A, B, C)$ gồm các dạng thuần nhất trên $L$ sao cho $Ax_0^d + Bx_1^d + Cx_2^d = 0$ trên $L$.
2. Cho $L$ là đường thẳng $u_0x_0 + u_1x_1 + u_2x_2 = 0$ với $u_0u_1u_2 = 0$. Chỉ ra rằng kiểu phân rã là $(d, 0)$.
3. Giả sử $k$ có đặc số $0$ và $u_0u_1u_2 \neq 0$. Chỉ ra rằng $a_2 = \lfloor d/2 \rfloor$. Với một hệ thức như trong phần 1, hãy dùng dạng thuần nhất $W = f_xg_y - f_yg_x$ với $f = Ax_0^d$, $g = Bx_1^d$ và các tọa độ $x, y$ trên $L$.
4. Các kiểu phân rã là gì nếu $k$ có đặc số $p$ và $d = p$?
:::

::: exercise exr:cpsp-lean {level=2 lean=true}
Chứng minh trong Lean 4 rằng có $\binom{m+n}{n}$ đơn thức bậc $m$ theo $n + 1$ biến, và rằng trong nhóm bậc cao nhất cũng có đúng bấy nhiêu lớp $\frac{1}{x^b}$ có bậc $-m - n - 1$.

```lean
import Mathlib.Data.Sym.Card
import Mathlib.Data.Finsupp.Multiset
import Mathlib.SetTheory.Cardinal.Finite

theorem card_monomials (n m : ℕ) :
    Nat.card {a : Fin (n + 1) → ℕ // ∑ i, a i = m} = (m + n).choose n := by
  sorry

theorem card_top_classes (n m : ℕ) :
    Nat.card {b : Fin (n + 1) → ℕ // (∀ i, 1 ≤ b i) ∧ ∑ i, b i = m + n + 1} =
      (m + n).choose n := by
  sorry
```
:::

## Cùng trao đổi

1. Những kết quả nào của chương này đúng trên mọi vành, những kết quả nào cần một trường, và những kết quả nào phụ thuộc vào đặc số?
2. Kiểu phân rã của một phân thớ trên $\mathbb{P}^1$ được tìm bằng các phép biến đổi hàng, giống như một dạng chuẩn tắc của ma trận trên một miền iđêan chính. Có gì giống nhau, và có gì khác nhau?
3. Một nhóm $H^i$ khác không thường nói rằng một điều gì đó không thể xảy ra. Hãy thu thập các ví dụ như vậy trong chương này.

Dự án: mở rộng chương trình cho các phân thớ trên $\mathbb{P}^1$ có hạng $3$ mà ma trận là tam giác trên với các phần tử ngẫu nhiên. Tìm xem những kiểu phân rã nào xuất hiện, và với tần suất bao nhiêu. So sánh kiểu xuất hiện nhiều nhất với bậc.
