---
title: "Lời giải"
source: content/F14-monoidal-categories/12-deligne-theorem/solutions.md
source_hash: "7b736099"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dlgn-opening
1. Các số ấy là $\frac{1}{2}(-2)(-1) = 1$ và $\frac{1}{2}(-2)(-3) = 3$. Một siêu không gian với hai vectơ cơ sở lẻ có các số này.
2. Với $k \geq 4$, và tích chứa nhân tử $t - 3$ với cùng các $k$ ấy.
3. Cả hai đều là $1_X$: $v_i \mapsto v_i \otimes v_i \mapsto v_i$, và $v_j \mapsto \sum_i v_i \otimes v_j \mapsto v_j$.
:::

::: answer chk:dlgn-permutations
1. Các chu trình là $(1 \ 3)$, $(2 \ 5 \ 4)$ và $(6)$, nên vết là $t^3$.
2. Hệ số ấy là $t$. Tích $J_2 J_3 = (1 \ 2)(1 \ 3) + (1 \ 2)(2 \ 3)$ có hệ số 1 tại cả hai 3-chu trình, và nhân tử còn lại duy nhất là $t + J_1 = t$.
3. Ở bước 2, cho vết của một tích tensor các tự đồng cấu.
:::

::: answer chk:dlgn-schur
1. Các nội dung là $0, 1, -1, 0$ và các độ dài móc là $3, 2, 2, 1$. Vậy số chiều là $\frac{1}{12} t^2 (t^2 - 1)$. Số chiều này bằng $0$ với $t \in \{0, 1, -1\}$.
2. Ô bị bỏ đi có nội dung $1$ hoặc $-1$, và đó là các giá trị riêng. Một tabloid có hình dạng này được cho bởi số nằm trong hàng thứ hai của nó. Ta viết $[3], [2], [1]$ cho các tabloid ấy. Khi đó $e_{12|3} = [3] - [1]$ và $e_{13|2} = [2] - [1]$. Với $J_3 = (1 \ 3) + (2 \ 3)$, ta được $J_3 e_{13|2} = e_{13|2}$ và $J_3 e_{12|3} = - e_{12|3} + e_{13|2}$. Vectơ riêng ứng với $-1$ là $2 e_{12|3} - e_{13|2}$.
3. Chỉ có $(2, 2)$. Ô $(2, 2)$ phải thuộc $\lambda$.
:::

::: answer chk:dlgn-growth
1. Tổng là $1 + 3 + 2 + 3 + 1 = 10$, và $\sqrt{24} < 5$.
2. Số ứng với $n = 6$ là $76 > 2^6 = 64$. Vậy $S_\lambda(X) = 0$ với một $\lambda$ nào đó có 6 ô, và với mỗi biểu đồ chứa nó. Với $n \leq 5$, các số ấy nhiều nhất là $2^n$, và ta không thu được gì.
3. Số chiều của $S_{(2, 2)}(X)$ là $0$, nên $\dim X \in \{0, 1, -1\}$. Cả ba giá trị đều xuất hiện: một siêu không gian có số chiều $1|1$, một đường thẳng và một đường thẳng lẻ.
:::

::: answer chk:dlgn-theorem
1. Đó là phạm trù các không gian hữu hạn chiều: $\varepsilon = 1$, và không có vectơ lẻ nào. Với $\mathbb{Z}/4$, các đường thẳng lẻ là hai đường thẳng mà trên đó phần tử sinh tác động như $i$ và $-i$.
2. Ta có $D(Dv \otimes w) = (-1)^{\lvert v \rvert + 1} Dv \otimes Dw$ và $D((-1)^{\lvert v \rvert} v \otimes Dw) = (-1)^{\lvert v \rvert} Dv \otimes Dw$. Tổng là $0$. Nếu không có dấu thì tổng là $2 \, Dv \otimes Dw$.
3. Mọi điều kiện, trừ vật sinh tensor. Nhóm của phạm trù này là $\mathbb{G}_a \times D(K^\times)$ theo @thm:tnag-integers. Nhóm này không phải là nhóm đại số, vì $K^\times$ không hữu hạn sinh, nên theo @prop:tnag-algebraic không có vật sinh tensor nào. Các điều kiện 2 và 3 của định lý cũng đúng.
:::

::: answer chk:dlgn-partitions
1. Có 5 biểu đồ, đó là các phân hoạch của 3 điểm. Với $n = 2$, hàm tử này triệt tiêu $x_\pi$ duy nhất có 3 khối.
2. Khối dưới của $b$ thứ nhất và khối trên của $b$ thứ hai tạo thành một thành phần bị mất. Vậy $b \circ b = t b$. Với $t \neq 0$, bội $\frac{1}{t} b$ là một lũy đẳng. Với $t = 0$, không có bội khác $0$ nào là lũy đẳng.
3. Hàm tử này không trung thành, nên cận $\dim \operatorname{End}(X^{\otimes n}) \leq N^{2n}$ không còn đúng. Chứng minh lấy tính trung thành từ tính nửa đơn trong @thm:dlgn-generic, và định lý này không bao gồm trường hợp $t = 3$.
:::

::: answer chk:dlgn-negligible
1. Điều đó cho ta $R \subseteq \mathcal{N}(X, X)$. Vậy các đại số tự đồng cấu của phạm trù thương là các thương của các đại số nửa đơn $A / R$. Phần 3 dùng điều đó một lần nữa.
2. Đặt $f(1) = x - 1$. Một cấu xạ $g \colon J_2 \to J_1$ bằng $0$ trên $x - 1$, vì $g((x - 1) v) = (x - 1) g(v) = 0$. Vậy $g f = 0$ với mọi $g$. Hàm tử này không khớp: dãy khớp $0 \to J_1 \to J_2 \to J_1 \to 0$ đi đến một dãy trong đó cả hai ánh xạ đều là $0$, nhưng $L_1 \neq 0$.
3. Ta có $J_4 \otimes J_4 \cong J_1 \oplus J_5^3$, nên $L_4 \otimes L_4 \cong I$. Số chiều là $4 = -1$, và như trong chứng minh cho $p = 3$, phép đối xứng của $L_4 \otimes L_4$ là $-1$. Vậy $L_4$ hành xử như đường thẳng lẻ.
:::

## Bài tập

::: solution exr:dlgn-shapes-of-three
Theo @ex:dlgn-three-factors, các số chiều là $\frac{4 \cdot 5 \cdot 6}{6} = 20$, $\frac{4 \cdot 5 \cdot 3}{3} = 20$ và $\frac{4 \cdot 3 \cdot 2}{6} = 4$. Phép kiểm tra là $20 + 2 \cdot 20 + 4 = 64 = 4^3$.
:::

::: solution exr:dlgn-powers-of-a-cycle
Ta đánh số các vị trí bằng $\mathbb{Z}/n$ sao cho $c$ là $i \mapsto i + 1$. Khi đó $c^k$ là $i \mapsto i + k$. Các chu trình của nó là các lớp kề của nhóm con của $\mathbb{Z}/n$ sinh bởi $k$, và có $\gcd(n, k)$ lớp như thế. Theo @prop:dlgn-cycles, vết là $t^{\gcd(n, k)}$.
:::

::: solution exr:dlgn-composites
Với $\sigma_1$, các điểm ở giữa 2 và 3 là một thành phần không có điểm ngoài. Vậy $\sigma_1 \circ \pi = t \, \{1, 1'\}\{2\}$. Với $\sigma_2$, điểm ở giữa 1 được nối với điểm trên 1, còn các điểm ở giữa 2 và 3 được nối với điểm dưới. Không có gì bị mất, và $\sigma_2 \circ \pi = \{1\}\{2\}\{1'\}$.
:::

::: solution exr:dlgn-rectangle
Một biểu đồ chứa ô $(p + 1, q + 1)$ thì chứa cả hình chữ nhật có $p + 1$ hàng và $q + 1$ cột. Vậy biểu đồ nhỏ nhất là hình chữ nhật này, với $(p + 1)(q + 1)$ ô. Với $2|1$, đó là $(2, 2, 2)$. Thêm một ô nữa, ta được $(3, 2, 2)$ và $(2, 2, 2, 1)$.
:::

::: solution exr:dlgn-sum-of-dimensions
Ta lấy số chiều của hai vế của @eq:dlgn-schur-decomposition. Vết là cộng tính trên các tổng trực tiếp, nên vế phải có số chiều $\sum_\lambda f^\lambda \dim S_\lambda(X)$. Vế trái có số chiều $t^n$ theo @prop:rgpv-trace-rules.

Theo @eq:dlgn-dimension, cả hai vế là các đa thức theo $t$. Với $t = d$ là một số tự nhiên, không gian $K^d$ cho thấy chúng bằng nhau. Vậy chúng bằng nhau như các đa thức, vì $K$ là vô hạn. Hệ số của $t^n$ trong $\dim S_\lambda$ là $1 / \prod h(i, j) = f^\lambda / n!$ theo công thức độ dài móc. Vậy $\sum_\lambda (f^\lambda)^2 / n! = 1$.
:::

::: solution exr:dlgn-square-of-a-sum
Phép đối xứng của $Z = X \oplus Y$ là tự nhiên. Xét $Z \otimes Z = X \otimes X \oplus Y \otimes Y \oplus (X \otimes Y \oplus Y \otimes X)$. Trên hai phần đầu, phép đối xứng là $\sigma_{X, X}$ và $\sigma_{Y, Y}$, còn trên phần thứ ba nó là phép đổi chỗ $\tau$ với các hệ số $\sigma_{X, Y}$ và $\sigma_{Y, X}$. Ảnh của $\frac{1}{2}(1 + \sigma)$ trên hai phần đầu là $S^2 X$ và $S^2 Y$. Trên phần thứ ba, đặt
$$ \iota = \begin{pmatrix} 1 \\ \sigma_{X, Y} \end{pmatrix} \colon X \otimes Y \to X \otimes Y \oplus Y \otimes X , \qquad \pi = \tfrac{1}{2} (1, \sigma_{Y, X}) . $$
Vì $\sigma_{Y, X} \sigma_{X, Y} = 1$, ta có $\pi \iota = 1$ và $\iota \pi = \frac{1}{2}(1 + \tau)$. Vậy ảnh ở đó là $X \otimes Y$. Với các số chiều $s$ và $t$, ta được đẳng thức
$$ \tfrac{1}{2} (s + t)(s + t + 1) = \tfrac{1}{2} s(s + 1) + \tfrac{1}{2} t(t + 1) + s t . $$
:::

::: solution exr:dlgn-transpose
Ô $(i, j)$ của $\lambda$ là ô $(j, i)$ của $\lambda'$. Độ dài móc vẫn như cũ, còn nội dung đổi dấu. Vậy
$$ \prod_{\lambda} \frac{- t + c}{h} = \prod_{\lambda'} \frac{- t - c}{h} = (-1)^{\lvert \lambda \rvert} \prod_{\lambda'} \frac{t + c}{h} . $$
Với $t = d$, vật có số chiều $-d$ có thể là một siêu không gian $V$ có số chiều $0|d$. Khi đó $S_\lambda(V)$ và $S_{\lambda'}(K^d)$ có cùng số chiều, sai khác dấu $(-1)^{\lvert \lambda \rvert}$. Mọi vectơ của $V^{\otimes n}$ có bậc $n$ modulo 2, nên số các vectơ cơ sở là như nhau. Theo @cor:dlgn-rows, $S_\lambda(V) \neq 0$ khi và chỉ khi $\lambda$ có nhiều nhất $d$ cột. Đó là quy tắc của Berele và Regev với $p = 0$.
:::

::: solution exr:dlgn-golden
Đặt $d = \dim X$. Số chiều có tính nhân đối với $\otimes$ và có tính cộng đối với các tổng, nên $d^2 = 1 + d$. Với $L_3$, ta có $d = 3$ và $9 = 4$ trong đặc số 5.

Trong đặc số 0, phương trình này không có nghiệm nguyên: từ $d(d - 1) = 1$ suy ra $d$ phải là một ước của 1, và $d = 1$, $d = -1$ lần lượt cho ta $0$ và $2$. Vậy $d$ không phải là số nguyên. Theo @cor:dlgn-integer, $X$ không có tăng trưởng vừa phải. Nhưng trong một phạm trù hợp nhất đối xứng, mọi vật đều có tăng trưởng vừa phải, như ta đã thấy sau @cor:dlgn-fusion.
:::

::: solution exr:dlgn-two-points
Theo @ex:dlgn-standard, đại số này là $K[e] / (e^2 - t e)$.

Với $t = 1$, nó là $K[e] / (e^2 - e) \cong K \times K$. Vậy $X \cong I \oplus X'$ với $\dim X' = 0$ và $\operatorname{End}(X') = K$. Theo phần 3 của @thm:dlgn-semisimplification, $X'$ trở thành $0$, và $X$ trở thành $I$. Trong $\operatorname{Rep}_K(S_1)$, đó là đường thẳng $K^1$. Định lý áp dụng được, vì hàm tử $F$ bảo toàn các vết và các ma trận lũy linh có vết 0.

Với $t = 0$, nó là $K[e] / (e^2)$, tức là $K$ cộng với một iđêan lũy linh. Vậy $X$ không phân tích được với $\dim X = 0$, và nó trở thành $0$. Trong $\operatorname{Rep}_K(S_0)$, đó là không gian $K^0$.
:::

::: solution exr:dlgn-six-points
*Bằng các phân hoạch.* Theo @thm:dlgn-partition-functor, số chiều là số các phân hoạch của 6 điểm có nhiều nhất 3 khối. Có 1 phân hoạch với một khối. Có $2^5 - 1 = 31$ phân hoạch với hai khối. Với ba khối, ta đếm các toàn ánh đến 3 màu rồi chia cho $3!$: $(3^6 - 3 \cdot 2^6 + 3) / 6 = 540 / 6 = 90$. Tổng là $122$.

*Bằng đặc trưng.* Giá trị $\chi(w)$ là số các điểm bất động: 3 với phần tử đơn vị, 1 với ba phép chuyển vị và 0 với hai 3-chu trình. Không gian các ánh xạ là $V^{\otimes 3} \otimes (V^{\otimes 3})^*$, và đặc trưng của nó là $\chi^6$, vì $\chi$ là thực. Số chiều của phần bất biến là $\frac{1}{6}(3^6 + 3 \cdot 1 + 0) = 122$.
:::

::: solution exr:dlgn-lean
Ta tính vết trong cơ sở $b_i \otimes b_j$. Bộ rút gọn đưa vết này về số các cặp có $i = j$.

```lean
import Mathlib.LinearAlgebra.Trace
import Mathlib.LinearAlgebra.TensorProduct.Basis
import Mathlib.LinearAlgebra.Dimension.Free
import Mathlib.LinearAlgebra.FiniteDimensional.Basic

open TensorProduct

example {K M : Type*} [Field K] [AddCommGroup M] [Module K M] [FiniteDimensional K M] :
    LinearMap.trace K (M ⊗[K] M) (TensorProduct.comm K M M).toLinearMap =
      Module.finrank K M := by
  classical
  let b := Module.finBasis K M
  rw [LinearMap.trace_eq_matrix_trace K (b.tensorProduct b), Matrix.trace]
  simp [LinearMap.toMatrix_apply, Fintype.sum_prod_type, Finsupp.single_apply]
```
:::

::: solution exr:dlgn-super-negligible
Cho $f \colon V \to W$ là một cấu xạ giữa các siêu không gian với $f \neq 0$. Cấu xạ này giữ nguyên bậc, nên có một vectơ thuần nhất $v$ với $f(v) \neq 0$, và $f(v)$ có cùng bậc. Ta chọn một cơ sở của $W$ gồm các vectơ thuần nhất và chứa $f(v)$. Cho $g \colon W \to V$ gửi $f(v)$ tới $v$ và gửi các vectơ cơ sở khác tới $0$. Khi đó $g$ giữ nguyên bậc, và $g f$ có hạng 1 với $g f(v) = v$. Vết của nó trên không gian ứng với bậc của $v$ là $1$, và trên không gian kia là $0$. Vậy $\operatorname{tr}(g f) = \pm 1 \neq 0$.

Hàm tử $F$ bảo toàn các vật đối ngẫu và phép đối xứng, nên nó bảo toàn các vết. Nếu $F(f) = 0$ thì $\operatorname{tr}(g f) = \operatorname{tr}(F(g) F(f)) = 0$ với mọi $g$.

Điều ngược lại đúng nếu $F$ đầy đủ: khi đó mỗi cấu xạ $F(Y) \to F(X)$ là một $F(g)$ nào đó, nên $F(f)$ là không đáng kể và do đó là $0$. Nói chung điều ngược lại là sai. Ta lấy hàm tử quên từ $\operatorname{Rep}_K(\mathbb{Z}/p)$ đến các không gian, trong đặc số $p$. Cấu xạ $J_1 \to J_2$ trong phần tự kiểm tra cuối cùng của @sec:dlgn-negligible là không đáng kể, còn hàm tử này là trung thành.
:::

::: solution exr:dlgn-killed-powers
Trong $\operatorname{Rep}(S_t)$, không có $S_\lambda(X)$ nào là $0$. Chứng minh phần 2 của @prop:dlgn-no-fibre cho thấy điều này với mỗi $t$: các hoán vị của $k$ điểm là các biểu đồ độc lập tuyến tính, nên $P \colon K[S_k] \to \operatorname{End}(X^{\otimes k})$ là đơn ánh và $P(e_\lambda) \neq 0$ với $\lambda \vdash k$.

Với $t = n$, phạm trù thương là $\operatorname{Rep}_K(S_n)$ theo @ex:dlgn-natural-quotient, và $X$ đi đến $K^n$. Hàm tử này bảo toàn các hàm tử Schur. Vậy theo @cor:dlgn-rows, các $S_\lambda(X)$ có nhiều hơn $n$ hàng trở thành $0$, và chỉ các vật ấy trở thành $0$.

Không có mâu thuẫn nào. Phần 2 của mệnh đề so sánh sự tăng trưởng và các hàm tử Schur của một vật trong cùng một phạm trù abel. Trong phạm trù thương, $\operatorname{length}(X^{\otimes k}) \leq n^k$, và một số $S_\lambda(X)$ là $0$. Trước khi lấy thương, ta không biết gì về sự tăng trưởng: ta chưa chứng minh rằng $\operatorname{Rep}(S_t)$ là phạm trù abel với $t = n$. Nếu nó là phạm trù abel thì ở đó $X$ không có tăng trưởng vừa phải.
:::

::: solution exr:dlgn-temperley-lieb-one
Ta gửi vật $n$ tới không gian $K$ và gửi mỗi biểu đồ tới số $1$. Một đường tròn khép kín có giá trị $\delta = 1$, nên phép gán này tương thích với phép hợp thành. Nó cũng tương thích với $\otimes$. Ta được một hàm tử monoidal mạnh $K$-tuyến tính $F$ đến các không gian, với $F(\sum_i a_i D_i) = \sum_i a_i$. Một biểu đồ khép kín là một lũy thừa của $\delta$, nên nó có giá trị $1$, và $\operatorname{tr}(D' D) = 1$ với mọi biểu đồ $D$ từ $n$ đến $m$ và $D'$ từ $m$ đến $n$.

Cho $f = \sum_i a_i D_i$ đi từ $n$ đến $m$. Nếu có một biểu đồ từ $n$ đến $m$ thì cũng có một biểu đồ từ $m$ đến $n$, đó là hình phản xạ của nó. Vậy $\operatorname{tr}(D' f) = \sum_i a_i$ với mỗi $D'$, và $f$ là không đáng kể khi và chỉ khi $\sum_i a_i = 0$.

Trong phạm trù thương, mọi biểu đồ từ $n$ đến $m$ đều bằng nhau. Vậy $\operatorname{Hom}(n, m)$ là $K$ nếu $n - m$ là số chẵn và là $0$ trong trường hợp còn lại. Nói riêng, $1 - U$ là không đáng kể với biểu đồ $U$ gồm một chỗ quay nối hai điểm trên và một chỗ quay nối hai điểm dưới, và $X \otimes X \cong I$. Phép hợp thành và $\otimes$ là phép nhân các vô hướng. Nếu thêm vào các tổng trực tiếp hữu hạn, ta được các không gian $\mathbb{Z}/2$-phân bậc hữu hạn chiều với phép kết hợp thông thường.
:::

::: solution exr:dlgn-verlinde-products
*Tích với $J_p$.* Ở đây $J_p = K[\mathbb{Z}/p]$ là biểu diễn chính quy. Với một biểu diễn $V$, ánh xạ $v \otimes h \mapsto h^{-1} v \otimes h$ là một đẳng cấu từ $V \otimes K[\mathbb{Z}/p]$ đến cùng không gian ấy, trong đó $\mathbb{Z}/p$ chỉ tác động lên nhân tử thứ hai: $g v \otimes g h$ đi đến $h^{-1} v \otimes g h$. Vậy $J_2 \otimes J_p$ là một tổng của hai bản sao của $J_p$.

*Phép đệ quy.* Trong nhóm abel tự do với cơ sở $[L_1], \dots, [L_{p - 1}]$, ta định nghĩa $[L_k]$ với mọi $k \in \mathbb{Z}$ bằng $[L_0] = [L_p] = 0$, $[L_{-k}] = - [L_k]$ và $[L_{k + 2p}] = [L_k]$. Vậy $[L_{2p - k}] = - [L_k]$. Phép nhân các lớp, cho bởi $\otimes$, có tính giao hoán. Theo @lem:dlgn-jordan-two,
$$ [L_2][L_k] = [L_{k - 1}] + [L_{k + 1}] $$
với $1 \leq k < p$. Với $k = 0$ và $k = p$, cả hai vế là $0$, và các $k$ khác suy ra từ hai quy tắc về dấu và về chu kỳ. Ta khẳng định rằng với $1 \leq r < p$ và mọi $s$
$$ [L_r][L_s] = \sum_{j = 0}^{r - 1} [L_{s - r + 1 + 2j}] . $$
Điều này đúng với $r = 1$, và với $r = 2$ đó là công thức ngay phía trên. Với $r \geq 2$, ta dùng $[L_{r + 1}] = [L_2][L_r] - [L_{r - 1}]$. Tích $[L_2][L_r][L_s]$ là tổng của các hạng tử ứng với $s - 1$ và các hạng tử ứng với $s + 1$. Đó là các hạng tử với các chỉ số $s - r, \dots, s + r - 2$ và $s - r + 2, \dots, s + r$, theo bước 2. Ta trừ đi các chỉ số $s - r + 2, \dots, s + r - 2$ của $[L_{r - 1}][L_s]$, và còn lại $s - r, s - r + 2, \dots, s + r$.

*Phép triệt tiêu.* Cho $r \leq s$. Các chỉ số đi từ $s - r + 1 \geq 1$ đến $s + r - 1$. Nếu $s + r - 1 < p$ thì không có gì triệt tiêu, và có $r$ hạng tử. Trong trường hợp còn lại, một chỉ số $k > p$ triệt tiêu chỉ số $2p - k$, là chỉ số có cùng tính chẵn lẻ, và $[L_p] = 0$. Chỉ số lớn nhất là $s + r - 1$, nên các chỉ số từ $2p - s - r + 1$ trở đi triệt tiêu. Còn lại các hạng tử từ $s - r + 1$ đến $2p - s - r - 1$, và đó là $p - s$ hạng tử. Vậy số hạng tử là $\min(r, p - s)$. Số này là $m$, vì $r \leq s$ và $p - s \leq p - r$. Các hệ số là số các hạng tử trực tiếp đơn, nên đẳng thức của các lớp cho ta đẳng cấu.
:::

::: solution exr:dlgn-jucys-murphy
*Phần 1.* Gọi $T_i$ là tổng các phép chuyển vị của $S_i$. Khi đó $J_i = T_i - T_{i - 1}$. Phần tử $T_i$ giao hoán với $S_i$, nên nó giao hoán với $T_j$ khi $j \leq i$. Vậy mọi $T_i$ giao hoán với nhau, và các $J_i$ cũng thế.

*Phần 2.* Ta chứng minh bằng quy nạp theo $n$. Với $n = 1$, có một bảng và $J_1 = 0$. Cho $n > 1$. Ta dùng quy tắc rẽ nhánh (@thm:ytab-branching), quy tắc này đúng trên $K$ theo @sec:dlgn-schur. Thu hẹp của $S^\lambda$ về $S_{n - 1}$ là một tổng trực tiếp gồm một bản sao của $S^\mu$ với mỗi $\mu$ mà ta nhận được từ $\lambda$ khi bỏ đi một ô ở góc. Theo @lem:dlgn-contents, $J_n$ tác động lên $S^\mu$ như vô hướng bằng nội dung của ô này. Theo giả thiết quy nạp, $S^\mu$ có một cơ sở $(v_{T'})$ ứng với các bảng chuẩn $T'$ có hình dạng $\mu$. Ta thêm vào $T'$ ô với số $n$ và gọi kết quả là $T$. Mỗi bảng chuẩn có hình dạng $\lambda$ đến từ đúng một cặp $(\mu, T')$, vì $n$ nằm trong một ô ở góc. Ta đặt $v_T = v_{T'}$. Với $i < n$, ta có $J_i \in K[S_{n - 1}]$, và $J_i v_T = c_{T'}(i) v_T = c_T(i) v_T$.

*Phần 3.* Các ô $1, \dots, i$ của $T$ tạo thành một biểu đồ $\lambda_i$. Ta chứng minh bằng quy nạp rằng các nội dung xác định $\lambda_i$. Ô $i$ được thêm vào $\lambda_{i - 1}$. Chỉ có thể thêm một ô ở cuối một đường chéo: ô $(a, b)$ chỉ thêm được nếu mọi ô khác $(a - k, b - k)$ trên đường chéo của nó đều thuộc biểu đồ, còn $(a, b)$ thì không. Vậy mỗi đường chéo có nhiều nhất một ô có thể thêm vào. Nội dung $c_T(i)$ là số thứ tự của đường chéo, nên nó xác định ô ấy.

Vậy các bộ giá trị riêng chung là khác nhau đối với các $T$ khác nhau, kể cả khi hai hình dạng khác nhau. Các $J_i$ tìm ra các cơ sở của mọi $S^\lambda$, sai khác các vô hướng.
:::
