---
title: "Lời giải"
source: content/A9-lie-algebras/02-sl2-representations/solutions.md
source_hash: "383a73ba"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sltw-opening
1. Theo @eq:sltw-on-monomials với $m = 5$ và $i = 1$, $e(x^4y) = x^5$, $h(x^4y) = 3x^4y$ và $f(x^4y) = 4x^3y^2$.
2. Chỉ các bội của $x^3$. Ảnh của $x^2y$, $xy^2$, $y^3$ là $x^3$, $2x^2y$, $3xy^2$, chúng độc lập tuyến tính.
3. Không. Các hằng số tạo thành một môđun con, và các đa thức bậc $1$ cũng vậy.
:::

::: answer chk:sltw-weights
1. Trọng của $f^3v$ là $5 - 6 = -1$. Trọng của $e^2fv$ là $5 - 2 + 4 = 7$.
2. Không, vì $e(x^2y) = x^3 \ne 0$. Toán tử $e$ triệt tiêu $x^3 + x^2$, nhưng $h(x^3 + x^2) = 3x^3 + 2x^2$ không phải là một bội của nó. Vậy nó không nguyên thủy.
3. Theo @eq:sltw-ef-primitive, $ef^4v = 4(3 - 4 + 1)f^3v = 0$.
:::

::: answer chk:sltw-irreducible
1. $e$ có các hàng $(0, 1), (0, 0)$ và $f$ có các hàng $(0, 0), (1, 0)$. Chúng là các ma trận của @eq:lalg-efh.
2. Không. Các trọng của $V(m)$ là $m, m - 2, \dots, -m$, tất cả có cùng tính chẵn lẻ.
3. Số chiều ít nhất là $7$, vì vectơ này sinh ra một bản sao của $V(6)$.
:::

::: answer chk:sltw-weight-diagrams
1. $a_4 = 1$, $a_2 = 2 - 1 = 1$ và $a_0 = 2 - 2 = 0$. Môđun là $V(4) \oplus V(2)$.
2. Không. Ở đây $n_1 = 2$ và $n_{-1} = 1$, nhưng $n_{-1} = n_1$ theo @prop:sltw-symmetric.
3. Ba. Trọng $0$ xuất hiện hai lần, mỗi $V(4)$ một lần, và trọng $1$ xuất hiện trong $V(5)$ một lần, nên $\dim V_0 + \dim V_1 = 2 + 1 = 3$.
:::

::: answer chk:sltw-triples
1. Với $t = E_{11} - E_{33}$, $[t, E_{13}] = (1 + 1)E_{13} = 2E_{13}$ và $[t, E_{31}] = -2E_{31}$. Ngoài ra $[E_{13}, E_{31}] = E_{11} - E_{33} = t$.
2. Không, vì $[2E_{12}, 2E_{21}] = 4(E_{11} - E_{22})$. Bộ ba $(2E_{12}, E_{11} - E_{22}, \tfrac12 E_{21})$ là một bộ ba sl2.
3. Không. Nếu $L$ abel, thì $t = [x, y] = 0$, $2x = [t, x] = 0$ và $2y = -[t, y] = 0$. Nhưng ba phần tử không cùng bằng $0$.
:::

::: answer chk:sltw-tensor
1. $V(4) \otimes V(1) = V(5) \oplus V(3)$, với $5 \cdot 2 = 10 = 6 + 4$.
2. Có $4$ hạng tử: $V(10)$, $V(8)$, $V(6)$ và $V(4)$. Hạng tử nhỏ nhất là $V(4)$.
3. $(V(2) \oplus V(0)) \otimes V(1) = V(3) \oplus V(1) \oplus V(1)$. Vậy $V(3)$ xuất hiện một lần và $V(1)$ hai lần.
:::

::: answer chk:sltw-casimir
1. Trên $V(8)$, $c = 8 \cdot 10/2 = 40$. Để $c = 5$ ta cần $m(m + 2) = 10$. Nhưng $2 \cdot 4 = 8$ và $3 \cdot 5 = 15$, nên không có $m$ nào như vậy.
2. Vết là $3 \cdot 4 + 2 \cdot \tfrac32 = 15$.
3. Trong $f^mv \ne 0$, vì $f^mv = m!\, v_m$, và ở cuối, khi ta chia cho $m + 1$.
:::

::: answer chk:sltw-limits
1. Hệ số $5$ của $f(x^5) = 5x^4y$ và của $e(y^5) = 5xy^4$. Các hệ số khác là $1, 2, 3, 4$ và khác $0$.
2. Có, vì $-2$ không phải là một số nguyên $\ge 0$. Theo $c = 2fe + h + \tfrac12h^2$ trên $v_0$, vô hướng là $-2 + 2 = 0$.
3. $L_k$ tác động lên $\mathbb{C}^3$ như $w \mapsto \mathbf{e}_k \times w$. Vectơ $v = \mathbf{e}_1 + i\mathbf{e}_2$ có $e'v = v \times v = \mathbf{0}$ và $h'v = 2i\, \mathbf{e}_3 \times v = 2i(\mathbf{e}_2 - i\mathbf{e}_1) = 2v$. Vậy nó nguyên thủy có trọng $2$.
:::

::: answer chk:sltw-link-d2
1. Các phân hoạch là $\emptyset$; $(1)$; $(2)$ và $(1, 1)$; $(2, 1)$; $(2, 2)$. Vậy các trọng $4, 2, 0, -2, -4$ có các bội $1, 1, 2, 1, 1$, và $S^2V(2) = V(4) \oplus V(0)$.
2. Trọng $ab$. Vectơ nguyên thủy là $v_0^a$.
3. Trong hộp $2 \times 4$ các kích thước $0, 1, 2, 3, 4$ có $1, 1, 2, 2, 3$ phân hoạch. Vậy $S^2V(4) = V(8) \oplus V(4) \oplus V(0)$, có số chiều $15 = 9 + 5 + 1$.
:::

## Bài tập

::: solution exr:sltw-v3-matrices
Theo @eq:sltw-action với $\lambda = 3$, $ev_1 = 3v_0$, $ev_2 = 2v_1$, $ev_3 = v_2$, và $fv_0 = v_1$, $fv_1 = 2v_2$, $fv_2 = 3v_3$. Vậy
$$ e = \begin{bmatrix} 0 & 3 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix}, \qquad f = \begin{bmatrix} 0 & 0 & 0 & 0 \\ 1 & 0 & 0 & 0 \\ 0 & 2 & 0 & 0 \\ 0 & 0 & 3 & 0 \end{bmatrix}, \qquad h = \operatorname{diag}(3, 1, -1, -3) . $$
Các tích là $ef = \operatorname{diag}(3 \cdot 1, 2 \cdot 2, 1 \cdot 3, 0) = \operatorname{diag}(3, 4, 3, 0)$ và $fe = \operatorname{diag}(0, 3, 4, 3)$. Hiệu là $\operatorname{diag}(3, 1, -1, -3) = h$.
:::

::: solution exr:sltw-weights-of-tensor
Các trọng của hai nhân tử là $2, 0, -2$ và $1, -1$. Sáu tổng là $3, 1, 1, -1, -1, -3$. Vậy $n_3 = 1$ và $n_1 = 2$, và @eq:sltw-multiplicity cho $a_3 = 1$ và $a_1 = 1$. Môđun là $V(3) \oplus V(1)$, có số chiều $4 + 2 = 6$.
:::

::: solution exr:sltw-adjoint
Vectơ $v_0 = e$ có $[h, e] = 2e$ và $[e, e] = 0$, nên nó nguyên thủy có trọng $2$. Khi đó $v_1 = [f, e] = -h$ và $v_2 = \tfrac12[f, -h] = \tfrac12[h, f] = -f$. Theo @thm:sltw-classification ba vectơ này tuân theo @eq:sltw-action với $\lambda = 2$, và chúng tạo thành một cơ sở của $\mathfrak{sl}_2$. Vậy ánh xạ tuyến tính đưa cơ sở chuẩn $x^2, 2xy, y^2$ của $V(2)$ đến $e, -h, -f$ là một đẳng cấu môđun. Để kiểm tra, $[e, v_1] = -[e, h] = 2e = 2v_0$ và $[e, v_2] = -[e, f] = -h = v_1$, như @eq:sltw-action nói.
:::

::: solution exr:sltw-read-multiplicities
Theo @eq:sltw-multiplicity, $a_4 = 1$, $a_3 = 2$, $a_2 = 2 - 1 = 1$, $a_1 = 2 - 2 = 0$ và $a_0 = 3 - 2 = 1$. Môđun là $V(4) \oplus 2V(3) \oplus V(2) \oplus V(0)$. Số chiều là $5 + 8 + 3 + 1 = 17$. Số các hạng tử là $5 = n_0 + n_1$.
:::

::: solution exr:sltw-commutation
1. Cả hai đúng với $k = 1$: $[h, e] = 2e$ và $[f, e] = -h$. Nếu chúng đúng với $k$, thì $[h, e^{k+1}] = [h, e^k]e + e^k[h, e] = 2ke^{k+1} + 2e^{k+1} = 2(k + 1)e^{k+1}$. Với quy tắc thứ hai dùng $he = e(h + 2)$:
$$ \begin{aligned} [f, e^{k+1}] &= [f, e^k]e + e^k[f, e] = -ke^{k-1}(h + k - 1)e - e^kh \\ &= -ke^k(h + k + 1) - e^kh = -(k + 1)e^k(h + k) . \end{aligned} $$
Đây là quy tắc cho $k + 1$.
2. Theo @eq:sltw-ef-primitive, $ef^kv = k(\lambda - k + 1)f^{k-1}v$. Áp dụng $e$ lần nữa với $k - 1$ thay cho $k$, và cứ thế tiếp tục. Sau $k$ bước,
$$ e^kf^kv = k!\, \lambda(\lambda - 1) \cdots (\lambda - k + 1)\, v . $$
Vậy $s$ là tích $k!\, \lambda(\lambda - 1) \cdots (\lambda - k + 1)$.
:::

::: solution exr:sltw-c-scalar
Theo @eq:sltw-action với $\lambda = m$, $efv_i = (i + 1)(m - i)v_i$, $fev_i = i(m - i + 1)v_i$ và $h^2v_i = (m - 2i)^2v_i$. Vậy $cv_i = s_iv_i$ với
$$ \begin{aligned} s_i &= (im - i^2 + m - i) + (im - i^2 + i) + \tfrac12(m^2 - 4im + 4i^2) \\ &= m + \tfrac12m^2 = \tfrac12m(m + 2) . \end{aligned} $$
Mọi số hạng chứa $i$ triệt tiêu, nên $c$ là vô hướng này. Vết là $(m + 1) \cdot \tfrac12m(m + 2) = \tfrac12m(m + 1)(m + 2)$.
:::

::: solution exr:sltw-count
1. Theo @prop:sltw-complete-reducibility, $V$ là một tổng trực tiếp của các môđun $V(m_j)$, và $\ker e$ là tổng trực tiếp của các hạt nhân trong các hạng tử. Trong $V(m)$, $ev_0 = 0$ và $ev_i = (m - i + 1)v_{i-1}$, với một hệ số khác $0$, cho $1 \le i \le m$. Vậy ở đó $\ker e$ sinh bởi $v_0$ và có số chiều $1$. Vậy $\dim \ker e$ là số các hạng tử.
2. Chỉ cần chứng minh điều này cho $V = V(m)$. Cho $\lambda \ge -1$. Nếu $\lambda + 2$ không phải là một trọng của $V(m)$, không có gì phải chỉ ra. Nếu nó là một trọng, $V_{\lambda+2}$ sinh bởi một $v_i$ nào đó với $m - 2i = \lambda + 2 \ge 1$. Vậy $i < m$, và $ev_{i+1} = (m - i)v_i$ với $m - i \ne 0$ chỉ ra rằng $e$ là toàn ánh.
3. Vì $h(ev) = (\lambda + 2)ev$ với $v \in V_\lambda$, một vectơ nằm trong $\ker e$ khi và chỉ khi các thành phần của nó trong các không gian trọng cũng vậy. Vậy $\dim \ker e$ là tổng theo $\lambda$ của số chiều của hạt nhân của $e$ trên $V_\lambda$. Với $\lambda < 0$ hạt nhân này bằng $0$, vì trọng của một vectơ nguyên thủy ít nhất là $0$. Với $\lambda \ge 0$ số chiều của nó là $\dim V_\lambda - \dim V_{\lambda+2}$ theo phần 2. Trong tổng trên $\lambda = 0, 1, 2, \dots$ mọi số hạng triệt tiêu trừ $\dim V_0 + \dim V_1$.
:::

::: solution exr:sltw-square-of-v2
1. Sáu tích $v_iv_j$ với $i \le j$ tạo thành một cơ sở của $S^2V(2)$, và các trọng của chúng là $4, 2, 0, 0, -2, -4$. Vậy $a_4 = 1$, $a_2 = 1 - 1 = 0$ và $a_0 = 2 - 1 = 1$, điều này cho $V(4) \oplus V(0)$. Các tích $v_0 \wedge v_1$, $v_0 \wedge v_2$, $v_1 \wedge v_2$ tạo thành một cơ sở của $\Lambda^2V(2)$, với các trọng $2, 0, -2$. Vậy $\Lambda^2V(2) \cong V(2)$.
2. Trọng $0$ là của $v_1^2$ và $v_0v_2$. Với $ev_1 = 2v_0$ và $ev_2 = v_1$ ta được $e(v_1^2) = 2v_1 \cdot 2v_0 = 4v_0v_1$ và $e(v_0v_2) = v_0v_1$. Vậy $v_1^2 - 4v_0v_2$ nguyên thủy có trọng $0$. Nó là biệt thức của đa thức bậc hai với các hệ số $v_0, v_1, v_2$.
:::

::: solution exr:sltw-sl3
1. Gọi $U_i$ là môđun con sinh bởi $u_i$. Theo @thm:sltw-classification nó bất khả quy, và nó có một cơ sở chuẩn bắt đầu bằng $u_i$. Trong cơ sở này $e$ chỉ triệt tiêu các bội của $u_i$. Gọi $N$ là hạt nhân của ánh xạ $U_1 \oplus \dots \oplus U_r \to V$ cộng các thành phần. Nếu $N \ne 0$, thì $N$ chứa một vectơ nguyên thủy $(w_1, \dots, w_r)$, theo @prop:sltw-primitive-exists. Mỗi $w_i \in U_i$ bị $e$ triệt tiêu, nên $w_i = b_iu_i$ với một vô hướng $b_i$. Khi đó $b_1u_1 + \dots + b_ru_r = 0$, nên mọi $b_i$ bằng $0$, một mâu thuẫn. Vậy $N = 0$ và tổng là trực tiếp.
2. Với bộ ba @eq:sltw-root-triple, $\operatorname{ad} E_{12}$ triệt tiêu $E_{12}$, $E_{13}$, $E_{32}$ và $\operatorname{diag}(1, 1, -2)$. Các trọng của chúng là $2, 1, 1, 0$. Chúng độc lập tuyến tính, nên theo phần 1 chúng sinh ra $V(2) \oplus V(1) \oplus V(1) \oplus V(0)$, có số chiều $3 + 2 + 2 + 1 = 8 = \dim \mathfrak{sl}_3$. Với bộ ba @eq:sltw-principal-triple, $[x', E_{13}] = 0$ và $[x', x'] = 0$, với các trọng $4$ và $2$. Vậy $E_{13}$ và $x'$ sinh ra $V(4) \oplus V(2)$, có số chiều $5 + 3 = 8$. Trong cả hai trường hợp tổng là toàn bộ $\mathfrak{sl}_3$.
:::

::: solution exr:sltw-dual
Môđun đối ngẫu có $(z\varphi)(v) = -\varphi(zv)$. Ta tính giá trị tại $v_j$ bằng @eq:sltw-action, trong đó $\varphi_{-1} = \varphi_{m+1} = 0$. Trước hết, $(h\varphi_i)(v_j) = -(m - 2j)\varphi_i(v_j)$, nên $h\varphi_i = -(m - 2i)\varphi_i$. Tiếp theo, $(e\varphi_i)(v_j) = -(m - j + 1)\varphi_i(v_{j-1})$ chỉ khác $0$ với $j = i + 1$, nên $e\varphi_i = -(m - i)\varphi_{i+1}$. Cuối cùng, $(f\varphi_i)(v_j) = -(j + 1)\varphi_i(v_{j+1})$ chỉ khác $0$ với $j = i - 1$, nên $f\varphi_i = -i\varphi_{i-1}$.

Vậy $e\varphi_m = 0$ và $h\varphi_m = m\varphi_m$, và $\varphi_m$ nguyên thủy có trọng $m$. Theo @thm:sltw-classification nó sinh ra một bản sao của $V(m)$, bản sao này có số chiều $m + 1 = \dim V(m)^*$ nên là toàn bộ $V(m)^*$. Đẳng cấu đưa $v_k$ đến
$$ \frac{1}{k!}f^k\varphi_m = \frac{(-1)^k}{k!}m(m - 1) \cdots (m - k + 1)\, \varphi_{m-k} = (-1)^k\binom{m}{k}\varphi_{m-k} . $$
:::

::: solution exr:sltw-triple-product
Lời gọi Go `Tensor(Tensor(Irreducible(4), Irreducible(3)), Irreducible(2))` cho một môđun có số chiều $60$. Các bội của các trọng $9, 7, 5, 3, 1$ là $1, 3, 6, 9, 11$. Hàm `Summands` trả về
$$ V(9) \oplus 2V(7) \oplus 3V(5) \oplus 3V(3) \oplus 2V(1) . $$
Các số chiều cộng lại thành $10 + 16 + 18 + 12 + 4 = 60 = 5 \cdot 4 \cdot 3$. Số các hạng tử là $1 + 2 + 3 + 3 + 2 = 11$. Mọi trọng đều lẻ, nên $\dim V_0 + \dim V_1 = 0 + 11$, như @cor:sltw-count nói.
:::

::: solution exr:sltw-lean
```lean
import Mathlib.Algebra.Lie.Sl2

example (K L V : Type*) [Field K] [CharZero K] [LieRing L] [LieAlgebra K L]
    [AddCommGroup V] [Module K V] [LieRingModule L V] [LieModule K L V]
    [FiniteDimensional K V] {h e f : L} (t : IsSl2Triple h e f) (v : V) (μ : K)
    (P : t.HasPrimitiveVectorWith v μ) : ∃ n : ℕ, μ = n := by
  exact P.exists_nat
```

Tên `exists_nat` là phần $\lambda = m$ của @thm:sltw-classification. Mathlib phát biểu nó cho một vành các vô hướng không có ước của không, có đặc số $0$, và cho một môđun Noether không xoắn. Một không gian vectơ hữu hạn chiều trên $K$ có các tính chất này, và Lean tìm ra chúng.
:::

::: solution exr:sltw-clebsch-gordan-vectors
1. Theo @eq:sltw-action, $e(v_i \otimes w_{s-i}) = (m - i + 1)v_{i-1} \otimes w_{s-i} + (n - s + i + 1)v_i \otimes w_{s-i-1}$. Hệ số của $v_i \otimes w_{s-1-i}$ trong $eu_s$ là
$$ c_{i+1}(m - i) + c_i(n - s + i + 1) \qquad (0 \le i \le s - 1) . $$
Với $i \le s - 1 < m$ ta có $m - i \ne 0$. Vậy $eu_s = 0$ khi và chỉ khi $c_{i+1} = -c_i(n - s + i + 1)/(m - i)$ với mọi $i$ này. Vậy $c_0$ xác định mọi $c_i$, và các nghiệm là các bội của
$$ c_i = (-1)^i(n - s + i)!\,(m - i)! \qquad (0 \le i \le s) . $$
2. Mọi $c_i$ khác không, nên $u_s \ne 0$. Nó là một vectơ nguyên thủy có trọng $m + n - 2s$. Các trọng ứng với $s = 0, \dots, n$ khác nhau, nên các $u_s$ độc lập tuyến tính. Theo phần 1 của @exr:sltw-sl3 tổng của các môđun con mà chúng sinh ra là trực tiếp, và $u_s$ sinh ra một bản sao của $V(m + n - 2s)$. Số chiều của tổng là
$$ \sum_{s=0}^{n}(m + n - 2s + 1) = (n + 1)(m + n + 1) - n(n + 1) = (n + 1)(m + 1) , $$
tức số chiều của $V(m) \otimes V(n)$. Vậy tổng là toàn bộ môđun.
3. Ở đây $m = 3$, $n = 2$ và $s = 1$, nên $c_0 = 1! \cdot 3! = 6$ và $c_1 = -2! \cdot 2! = -4$. Sau khi chia cho $2$, $u_1 = 3v_0 \otimes w_1 - 2v_1 \otimes w_0$. Để kiểm tra, $eu_1 = 3 \cdot 2\, v_0 \otimes w_0 - 2 \cdot 3\, v_0 \otimes w_0 = 0$.
:::

::: solution exr:sltw-second-proof
1. Thương $V/W$ có số chiều $1$, nên nó là $V(0)$ và $\mathfrak{sl}_2$ tác động lên nó bằng $0$. Cho $W \cong V(m)$.

   Nếu $m \ge 1$, thì $c$ bằng $0$ trên $V/W$, nên $cV \subseteq W$. Trên $W$ nó là vô hướng $m(m + 2)/2 \ne 0$, nên $cV = W$ và $W \cap \ker c = 0$. Hạt nhân của $c$ có số chiều $\dim V - \dim W = 1$, và nó là một môđun con vì $c$ là trung tâm. Vậy $V = W \oplus \ker c$.

   Nếu $m = 0$, mỗi phần tử của $\mathfrak{sl}_2$ đưa $V$ vào $W$ và đưa $W$ đến $0$. Vậy một tích của hai trong các toán tử bằng $0$. Khi đó $h = ef - fe = 0$, và $2e = [h, e] = 0$ và $2f = -[h, f] = 0$. Tác động bằng $0$, và mọi đường thẳng khác $W$ là một phần bù.
2. Nếu $W = 0$ hoặc $W$ bất khả quy, ta xong nhờ phần 1. Nếu không, lấy một môđun con $W'$ với $0 \ne W' \ne W$. Trong $V/W'$ môđun con $W/W'$ có đối chiều $1$ và số chiều nhỏ hơn $W$. Theo quy nạp nó có một phần bù $V'/W'$, với $V' + W = V$, $V' \cap W = W'$ và $\dim V' = \dim W' + 1$. Vì $\dim W' < \dim W$, theo quy nạp $V' = W' \oplus X$ với một môđun con $X$ có số chiều $1$. Khi đó $X \cap W \subseteq X \cap V' \cap W = X \cap W' = 0$. Vậy $V = W \oplus X$.
3. Các ánh xạ tuyến tính $V \to W$ tạo thành một môđun, vì trong $z(z'\varphi) - z'(z\varphi)$ các số hạng $z\varphi(z'v)$ và $z'\varphi(zv)$ triệt tiêu. Phần còn lại là $[z, z']\varphi(v) - \varphi([z, z']v)$.

   Gọi $A$ là không gian các ánh xạ $\varphi$ là một vô hướng trên $W$, và $B$ là không gian các ánh xạ bằng $0$ trên $W$. Nếu $\varphi$ là vô hướng $a$ trên $W$, thì $(z\varphi)(w) = z(aw) - a(zw) = 0$ với $w \in W$. Vậy $zA \subseteq B$, và $A$ và $B$ là các môđun con. Số chiều của $A$ là $\dim B + 1$, vì $W \ne 0$ và một phép chiếu tuyến tính của $V$ lên $W$ nằm trong $A$ mà không nằm trong $B$. Theo phần 2, $A = B \oplus \mathbb{C}\psi$ với một môđun con $\mathbb{C}\psi$. Ta nhân $\psi$ với một số sao cho nó là ánh xạ đồng nhất trên $W$. Một môđun có số chiều $1$ là tầm thường, nên $z\psi = 0$, tức là $z\psi(v) = \psi(zv)$. Vậy $\psi : V \to W$ là một đồng cấu môđun với $\psi(w) = w$ cho $w \in W$. Hạt nhân của nó là một môđun con, và $V = W \oplus \ker \psi$.

Bây giờ quy nạp theo $\dim V$ cho mệnh đề: nếu $V$ khác $0$ và không bất khả quy, nó là $W \oplus W'$ với hai môđun con khác không nhỏ hơn.
:::

::: solution exr:sltw-char-three
1. Trong $K$ các trị riêng của $h$ trên $x^3, x^2y, xy^2, y^3$ là $0, 1, -1, 0$, và $1 \ne -1$. Giả sử $V = T \oplus C$ với một môđun con $C$. Vì $h$ chéo hóa được trên $V$, nó chéo hóa được trên $C$. Trên $V/T \cong C$ nó có trị riêng $1$, nên $C$ chứa một vectơ riêng ứng với $1$. Không gian riêng ứng với $1$ trong $V$ là $Kx^2y$, nên $x^2y \in C$. Khi đó $e(x^2y) = x^3 \in C \cap T = 0$, một mâu thuẫn. Trong một môđun nửa đơn mỗi môđun con có một phần bù (@thm:ssm-equivalent), nên $V$ không nửa đơn.
2. Các toán tử $e$, $h$, $f$ triệt tiêu $T$, nên mọi không gian con của $T$ là một môđun con. Cho $W$ là một môđun con không chứa trong $T$. Nó là tổng của các giao của nó với các không gian riêng của $h$. Vậy nó chứa $x^2y$ hoặc $xy^2$. Vì $f(x^2y) = 2xy^2$ và $e(xy^2) = 2x^2y$ với $2 \ne 0$ trong $K$, nó chứa cả hai. Khi đó $e(x^2y) = x^3$ và $f(xy^2) = y^3$ nằm trong $W$, và $W = V$. Vậy các môđun con là $V$ và các không gian con của $T$.
:::

::: solution exr:sltw-verma
1. Theo @eq:sltw-action, $efv_i = (i + 1)(\lambda - i)v_i$ và $fev_i = i(\lambda - i + 1)v_i$. Phép tính trong lời giải của @exr:sltw-c-scalar với $\lambda$ thay cho $m$ cho $cv_i = (\lambda + \tfrac12\lambda^2)v_i$ với mọi $i$.
2. Ở đây $ev_{m+1} = 0$, nên $N$ ổn định dưới $e$, và nó ổn định dưới $h$ và $f$. Cho $W$ là một môđun con khác $0$ và $M_m$. Các $v_i$ là các vectơ riêng của $h$ với các trị riêng khác nhau, nên $W$ sinh bởi các $v_i$ mà nó chứa. Gọi $i$ là chỉ số nhỏ nhất với $v_i \in W$. Theo công thức cho $f$, $v_j \in W$ với mọi $j \ge i$. Vì $W \ne M_m$, $i \ge 1$. Khi đó $ev_i = (m - i + 1)v_{i-1} \in W$ và $v_{i-1} \notin W$, nên $i = m + 1$ và $W = N$.

   Vectơ $v_{m+1}$ nguyên thủy có trọng $m - 2(m + 1) = -m - 2$. Các vectơ $f^jv_{m+1}/j!$ với $j \ge 0$ là các bội khác không của $v_{m+1+j}$, nên chúng tạo thành một cơ sở của $N$. Theo @thm:sltw-classification, phần 1, chúng tuân theo @eq:sltw-action với $-m - 2$ thay cho $\lambda$. Vậy $N \cong M_{-m-2}$. Vì $N$ là môđun con duy nhất ngoài $0$ và $M_m$, nó không có phần bù.
3. Các trọng của $M_\lambda$ là $\lambda, \lambda - 2, \dots$. Mỗi trọng trừ $\lambda$ trở thành một trọng khi cộng thêm $2$, nên $M_\lambda$ xác định $\lambda$. Vậy $M_\lambda \not\cong M_\mu$ với $\lambda \ne \mu$. Các vô hướng bằng nhau khi $\lambda(\lambda + 2) = \mu(\mu + 2)$, tức là $(\lambda - \mu)(\lambda + \mu + 2) = 0$. Vậy với $\lambda \ne \mu$ chúng bằng nhau khi và chỉ khi $\mu = -\lambda - 2$, như với $M_m$ và môđun con $N$ của nó.
:::

::: solution exr:sltw-partitions-in-a-box
1. Cho $v_\pi = v_{i_1} \cdots v_{i_a}$, trong đó $\pi$ có các phần $i_1 \ge \dots \ge i_a \ge 0$. Theo @eq:sltw-symmetric-action, $f$ thay từng nhân tử $v_i$ một bằng $(i + 1)v_{i+1}$, hoặc bằng $0$ nếu $i = b$. Nếu chỉ số $i < b$ xuất hiện $q_i$ lần, thì $q_i$ phép thay cho cùng một tích. Vậy
$$ fv_\pi = \sum_{i < b,\ q_i > 0} q_i(i + 1)\, v_{\pi'_i} , $$
trong đó $\pi'_i$ có được từ $\pi$ khi một phần $i$ trở thành $i + 1$. Trên biểu đồ điều này thêm một ô vào hàng đầu tiên có độ dài $i$. Đó là mọi cách thêm một ô vào $\pi$ bên trong hộp, và các hệ số là các số nguyên dương.
2. Không gian sinh bởi $P_s$ là không gian trọng ứng với $\lambda = ab - 2s > 0$, theo @eq:sltw-box-weight. Môđun là một tổng trực tiếp của các môđun $V(k)$. Trong $V(k)$ toán tử $f$ chỉ triệt tiêu các bội của $v_k$, có trọng $-k \le 0$. Vậy $f$ là đơn ánh trên mọi không gian trọng có trọng dương. Nó đưa không gian sinh bởi $P_s$ vào không gian sinh bởi $P_{s+1}$, nên $p(s) \le p(s + 1)$.
3. Ma trận của $f$ từ không gian sinh bởi $P_s$ đến không gian sinh bởi $P_{s+1}$ có hạng $p(s)$. Vậy nó có một ma trận con vuông cỡ $p(s)$ với định thức khác $0$. Trong khai triển của định thức này có một tích các phần tử khác $0$. Tích đó chọn cho mỗi $\pi \in P_s$ một $\pi' \in P_{s+1}$ khác nhau với phần tử khác không. Theo phần 1, $\pi'$ là $\pi$ thêm một ô.
4. Đặt $M = \lfloor ab/2 \rfloor$. Với $s < M$ ta có $2s < ab$, và phần 3 cho một đơn ánh $P_s \to P_{s+1}$. Phép lấy phần bù trong hộp biến $P_s$ thành $P_{ab-s}$ và đảo ngược quan hệ bao hàm. Nếu $s \ge M$, thì $2(ab - s - 1) < ab$. Vậy phần 3 cho kích thước $ab - s - 1$ cho một đơn ánh $P_{s+1} \to P_s$ bỏ đi một ô.

   Nối mỗi phân hoạch với ảnh của nó dưới các ánh xạ này. Dưới kích thước $M$ mỗi phân hoạch được nối với đúng một phân hoạch có kích thước lớn hơn kế tiếp, và với không quá một phân hoạch có kích thước nhỏ hơn kế tiếp, vì các ánh xạ là đơn ánh. Trên $M$ điều tương tự đúng khi đổi chỗ lớn hơn và nhỏ hơn. Vậy các phân hoạch trong hộp tách thành các xích rời nhau đối với quan hệ bao hàm, và mỗi xích chứa đúng một phần tử của $P_M$. Có $p(M)$ xích. Một phản xích có không quá một phần tử trong mỗi xích, nên có không quá $p(M)$ phần tử.
:::

::: solution exr:sltw-spin
1. Mọi ma trận phức $z$ có vết $0$ là $a + ib$ với $a = \tfrac12(z - z^*)$ và $b = \tfrac{1}{2i}(z + z^*)$ trong $\mathfrak{su}_2$. Hai phần là duy nhất, vì $i\,\mathfrak{su}_2$ gồm các ma trận với $z^* = z$ và vết $0$. Vậy $\mathfrak{sl}_2(\mathbb{C}) = \mathfrak{su}_2 \oplus i\,\mathfrak{su}_2$. Nếu $\mathfrak{su}_2$ tác động lên $V$ bởi các ánh xạ tuyến tính phức, đặt $(a + ib)v = av + i(bv)$. Quy tắc môđun đúng cho $\mathfrak{su}_2$ và cả hai vế song tuyến tính phức, nên nó đúng cho $\mathfrak{sl}_2(\mathbb{C})$. Theo chiều ngược lại ta thu hẹp tác động. Các không gian con phức ổn định là như nhau đối với cả hai đại số. Vậy các môđun bất khả quy là các $V(m)$, một môđun cho mỗi số chiều $m + 1 = 2j + 1$, với $j = m/2$.
2. $J_k = iu_k = \tfrac12\sigma_k$. Vậy $J_1 = \tfrac12(e + f)$, $J_2 = \tfrac12(-ie + if)$ và $J_3 = \tfrac12h$. Như các toán tử trên một môđun,
$$ J_1^2 + J_2^2 = \tfrac14(e + f)^2 - \tfrac14(e - f)^2 = \tfrac12(ef + fe), \qquad J_3^2 = \tfrac14h^2 . $$
Tổng là $\tfrac12(ef + fe + \tfrac12h^2) = \tfrac12c$. Trên $V(2j)$ các trị riêng của $J_3$ là $j, j - 1, \dots, -j$. Toán tử $\tfrac12c$ là vô hướng $\tfrac14 \cdot 2j(2j + 2) = j(j + 1)$.
3. $V(1) \otimes V(1) = V(2) \oplus V(0)$, nên spin toàn phần là $1$ hoặc $0$. Với cơ sở $x, y$ của $V(1)$, spin $1$ có các trạng thái sinh bởi $x \otimes x$, $x \otimes y + y \otimes x$, $y \otimes y$, và spin $0$ có trạng thái $x \otimes y - y \otimes x$.
4. $u_3 = -iJ_3 = -\tfrac{i}{2}h$ tác động lên $v_k$ bởi $-\tfrac{i}{2}(m - 2k)$. Vậy $e^{2\pi u_3}$ tác động lên $v_k$ bởi $e^{-\pi i(m - 2k)} = (-1)^{m - 2k} = (-1)^m$. Trong $SU(2)$ ma trận $e^{2\pi u_3}$ là $-I$, và nó ứng với một vòng quay trọn quanh trục thứ ba. Với spin $\tfrac12$, $m = 1$, và một vòng quay trọn nhân vectơ trạng thái với $-1$. Hai vòng quay trọn cho phép biến đổi đồng nhất.
:::
