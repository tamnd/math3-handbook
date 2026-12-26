---
title: "Bài tập"
source: content/A7-commutative-algebra/09-hilbert-samuel/exercises.md
source_hash: "3925ebfa"
translator: agent
reviewed_by: ""
---

::: exercise exr:hsam-plane {level=1}
Chứng minh rằng hàm Hilbert của $k[x, y]$ là $n + 1$, và tìm đa thức Hilbert cùng chuỗi Hilbert. Làm tương tự cho iđêan $(x, y)$ của $k[x, y]$, xem như một môđun phân bậc.
:::

::: exercise exr:hsam-two-lines {level=1}
Chứng minh rằng chuỗi Hilbert của $k[x, y]/(xy)$ là $(1 + t)/(1 - t)$. Hàm Hilbert khác đa thức Hilbert tại những $n$ nào?
:::

::: exercise exr:hsam-extra-point {level=1}
Chứng minh rằng hàm Hilbert của $k[x, y]/(x^2, xy)$ là $1, 2, 1, 1$ rồi bằng $1$ trong mọi bậc. Tìm một iđêan thuần nhất của $k[x, y]$ có thương với hàm $1, 2, 2, 1, 1, \dots$.
:::

::: exercise exr:hsam-cone {level=2}
Chứng minh rằng $k[x, y, z]/(xz - y^2)$ có hàm Hilbert $2n + 1$ theo hai cách khác với @eq:hsam-cone-basis: bằng dãy khớp của phép nhân với $xz - y^2$, và bằng phép đệ quy @eq:hsam-numerator cho $(y^2)$. Với cách thứ hai, hãy nói vì sao các thương theo $(xz - y^2)$ và theo $(y^2)$ có cùng một hàm.
:::

::: exercise exr:hsam-node-cusp {level=2}
Cho $A$ là vành địa phương tại gốc tọa độ của đường cong nút hoặc của đường cong lùi.

1. Không dùng @lem:hsam-lowest-form, chứng minh rằng $\mathfrak{m}^n = (x^n, x^{n - 1}y)$ với $n \ge 1$.
2. Chứng minh rằng $\ell(\mathfrak{m}^n/\mathfrak{m}^{n + 1}) = 2$ với $n \ge 1$, rồi suy ra $\ell(A/\mathfrak{m}^n) = 2n - 1$ với $n \ge 1$.
:::

::: exercise exr:hsam-independent {level=2}
Chứng minh @prop:hsam-independent, và trả lời thêm hai câu hỏi.

1. Cho các đa thức $F, G \in \mathbb{Q}[n]$ có hệ số cao nhất dương và $F(n) \le G(n)$ với $n$ đủ lớn. Chứng minh rằng $\deg F \le \deg G$. Dùng điều đó để chứng minh mệnh đề.
2. Trong $k[x, y]_{(x, y)}$, cho $\mathfrak{q} = (x^2, y^2)$. Tìm $N$ nhỏ nhất với $\mathfrak{m}^N \subseteq \mathfrak{q}$.
3. Tính $\ell(A/\mathfrak{q}^n)$ với $\mathfrak{q}$ này. Các đa thức $\chi_{\mathfrak{q}, A}$ và $\chi_{\mathfrak{m}, A}$ có cùng hệ số cao nhất không?
:::

::: exercise exr:hsam-d-le-delta {level=2}
Chứng minh trực tiếp @prop:hsam-d-le-delta, không dùng định lý Hilbert. Cho $r$ phần tử sinh ra iđêan định nghĩa $\mathfrak{q}$. Chặn trên $\ell(\mathfrak{q}^i/\mathfrak{q}^{i + 1})$ bởi $\ell(A/\mathfrak{q})$ nhân với số đơn thức bậc $i$, rồi lấy tổng.
:::

::: exercise exr:hsam-cone-parameters {level=2}
Cho $A$ là vành địa phương của mặt nón $xz = y^2$ tại gốc tọa độ.

1. Chứng minh rằng $(x, z)$ là một hệ tham số còn $(x, y)$ thì không.
2. Chứng minh rằng $\mathfrak{q} = (x, z)$ thỏa mãn $\mathfrak{m}^{n + 1} = \mathfrak{q}\mathfrak{m}^n$ với $n \ge 1$, rồi suy ra $e(\mathfrak{q}, A) = e(A)$.
:::

::: exercise exr:hsam-powers {level=2}
Cho $\mathfrak{q}$ là một iđêan định nghĩa của $A$, đặt $d = \dim A$ và cho $a \ge 1$. Chứng minh rằng $e(\mathfrak{q}^a, M) = a^d e(\mathfrak{q}, M)$. Suy ra $e(\mathfrak{q}, A) \le N^d e(A)$ nếu $\mathfrak{m}^N \subseteq \mathfrak{q}$.
:::

::: exercise exr:hsam-hilbert {level=3}
Chứng minh @thm:hsam-hilbert theo cách thứ hai, không dùng chuỗi. Dùng @eq:hsam-difference và quy nạp theo số phần tử sinh $r$ để chứng minh rằng $H_M$ là một đa thức với $n$ đủ lớn, có bậc nhiều nhất $r - 1$. Chứng minh dùng việc các phần tử sinh có bậc $1$ ở chỗ nào? Điều gì đúng với $k[x, y]$ khi $x$ có bậc $1$ và $y$ có bậc $2$?
:::

::: exercise exr:hsam-dim-le-d {level=3}
Chứng minh @prop:hsam-dim-le-d cho một miền nguyên $A$ với $d(A) = 1$, viết ra từng bước, để thấy các iđêan nguyên tố chỉ là $0$ và $\mathfrak{m}$. Sau đó trình bày bước quy nạp cho một $A$ tổng quát. Vì sao ta phải chuyển sang $A/\mathfrak{p}_0$ trước khi chia cho $x$?
:::

::: exercise exr:hsam-dimension {level=3}
Chứng minh @thm:hsam-dimension từ @prop:hsam-d-le-delta, @prop:hsam-dim-le-d và @thm:kpit-converse. Sau đó chứng minh rằng định lý này cho lại @thm:kpit-height: nếu một iđêan nguyên tố $\mathfrak{p}$ của một vành Noether $B$ là tối tiểu trên một iđêan với $n$ phần tử sinh, thì $\operatorname{ht}(\mathfrak{p}) \le n$.
:::

::: exercise exr:hsam-order {level=3}
Cho $f \in k[x, y]$ khác không, có cấp $s \ge 1$, và đặt $R = k[x, y]_{(x, y)}$ và $A = R/(f)$. Chứng minh rằng $e(A) = s$ mà không dùng vành phân bậc liên kết. Chứng minh rằng với $n \ge s$, phép nhân với $f$ cho một dãy khớp
$$ 0 \longrightarrow R/\mathfrak{M}^{n - s} \longrightarrow R/\mathfrak{M}^n \longrightarrow A/\mathfrak{m}^n \longrightarrow 0 , $$
rồi tính các độ dài.
:::

::: exercise exr:hsam-associativity {level=3}
Cho $A$ có số chiều $d$, cho $\mathfrak{q}$ là một iđêan định nghĩa và $M$ là một $A$-môđun hữu hạn sinh. Chứng minh rằng
$$ e(\mathfrak{q}, M) = \sum_{\mathfrak{p}} \ell_{A_{\mathfrak{p}}}(M_{\mathfrak{p}})\, e(\mathfrak{q}, A/\mathfrak{p}) , $$
trong đó $\mathfrak{p}$ chạy qua hữu hạn iđêan nguyên tố với $\dim A/\mathfrak{p} = d$. Dùng xích của @prop:pdec-ass-finite. Thử công thức trên $k[x, y]/(x^2 y)$ tại gốc tọa độ.
:::

::: exercise exr:hsam-samuel-theory {level=4 source=samuel1951}
Samuel xây dựng lý thuyết giao trên các số $e(\mathfrak{q}, A)$. Hãy đọc cách ông so sánh một iđêan định nghĩa với các iđêan sinh bởi các hệ tham số. Cho $k$ vô hạn. Chứng minh rằng có một tham số $u$ thỏa mãn $e((u), A) = e(A)$, trước hết bằng một ví dụ của riêng bạn, rồi tổng quát cho vành địa phương của các đường cong phẳng.
:::

::: exercise exr:hsam-serre {level=4 source=serre1965}
Dành cho bạn đọc đã biết phức Koszul từ A10. Cho $x_1, \dots, x_d$ là một hệ tham số, $\mathfrak{q}$ là iđêan của nó, và $H_i$ là đồng điều của phức Koszul của $x_1, \dots, x_d$ trên $M$. Serre chỉ ra rằng $e(\mathfrak{q}, M) = \sum_i (-1)^i \ell(H_i)$. Chứng minh điều này với $d = 1$. Sau đó đọc chứng minh tổng quát, và tìm xem bổ đề Artin-Rees tham gia ở chỗ nào.
:::

::: exercise exr:hsam-compute {level=2 compute=true}
Tính hàm Hilbert của $k[x, y, z, w]$ modulo các định thức con $xz - y^2$, $xw - yz$, $yw - z^2$ đến bậc $6$, và đối chiếu nó với $3n + 1$. Làm một lần bằng đại số tuyến tính: trong bậc $n$, tìm hạng của các tích giữa các định thức con và các đơn thức bậc $n - 2$. Làm lại một lần nữa bằng @alg:hsam-monomial cho $(y^2, yz, z^2)$.
:::

::: exercise exr:hsam-lean {level=2 lean=true}
Chuỗi $p(t)/(1 - t)^d$ có các hệ số trùng với một đa thức duy nhất với $n$ đủ lớn. Chứng minh điều này trong Lean với Mathlib, trong đó `invOneSubPow F d` là $1/(1 - t)^d$.

```lean
import Mathlib

example (F : Type*) [Field F] [CharZero F] (p : Polynomial F) (d : ℕ) :
    ∃! h : Polynomial F, ∃ N : ℕ, ∀ n > N,
      PowerSeries.coeff n (p * PowerSeries.invOneSubPow F d : PowerSeries F)
        = h.eval (n : F) := by
  sorry
```
:::

::: lean exr:hsam-lean
:::
