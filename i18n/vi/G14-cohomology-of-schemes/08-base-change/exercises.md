---
title: "Bài tập"
source: content/G14-cohomology-of-schemes/08-base-change/exercises.md
source_hash: "9f0d2a15"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $k$ là một trường, và $h^i(y)$ là số chiều của đối đồng điều của một thớ như trong @eq:cohb-numbers.

::: exercise exr:cohb-sum {level=1}
Cho $A$ là một vành Noether và $a, b \in \mathbb{Z}$. Tìm một phức $K^\bullet$ như trong @thm:cohb-complex cho $\mathcal{O}(a) \oplus \mathcal{O}(b)$ trên $\mathbb{P}^1_A$, và ma trận $d^0$ của nó. Với những $a, b$ nào thì cả $K^0$ và $K^1$ đều khác không?
:::

::: exercise exr:cohb-constant {level=1}
Cho $X_0$ là một lược đồ riêng trên $k$, $\mathcal{F}_0$ là một bó mạch lạc trên $X_0$ và $Y$ là một lược đồ Noether địa phương trên $k$. Gọi $f : X_0 \times_k Y \to Y$ là phép chiếu và $\mathcal{F}$ là kéo lùi của $\mathcal{F}_0$. Tìm $R^if_\ast\mathcal{F}$ và các số $h^i(y)$.
:::

::: exercise exr:cohb-plane-normal {level=1}
Cho $C \subset \mathbb{P}^2_k$ là một đường cong phẳng bậc $d$, không nhất thiết trơn. Tìm $\mathcal{N}_{C/\mathbb{P}^2}$ và $h^0(\mathcal{N}_{C/\mathbb{P}^2})$, và so sánh với số tham số của các đường cong phẳng bậc $d$.
:::

::: exercise exr:cohb-projective-rigid {level=1}
Tính $h^i(\mathbb{P}^n_k, \mathcal{T}_{\mathbb{P}^n})$ với $n \geq 1$ và mọi $i$. Kết quả này nói gì về các biến dạng của $\mathbb{P}^n$?
:::

::: exercise exr:cohb-stein-finite {level=1}
Cho $Y$ là một lược đồ Noether địa phương, $g : Z \to Y$ là một cấu xạ hữu hạn và $r \geq 1$. Tìm phân tích Stein của $\mathbb{P}^r_Z \to Z \to Y$.
:::

::: exercise exr:cohb-double-covers {level=2}
Cho $k$ là đóng đại số và có đặc số $\neq 2$, và cho $C$ là phủ kép $w^2 = q(t)$ của $\mathbb{P}^1$ như trong @ex:cech-double-cover, với $g = 2$ và một đa thức $q$ bậc $5$ không có nghiệm bội. Khi đó $C$ là một đường cong trơn. Nó có một điểm $\infty$ trên $t = \infty$. Tại đó $t$ có một cực điểm cấp $2$ và $w$ có một cực điểm cấp $5$.

1. Tìm các cơ sở của $H^0(C, \mathcal{O}_C(m\infty))$ với $0 \leq m \leq 5$.
2. Chỉ ra rằng $h^0(C, \mathcal{O}_C(Q + \infty))$ bằng $2$ với $Q = \infty$ và bằng $1$ với mọi điểm đóng $Q$ khác.
3. Các bó $\mathcal{O}_C(Q + \infty)$ là các thớ của một phân thớ đường trên $C \times C$. Trong họ này, $\chi$ và $h^1$ là gì?
:::

::: exercise exr:cohb-not-flat {level=2}
Cho $b : X \to \mathbb{A}^2_k$ là phép nổ tại gốc tọa độ, với các phân thớ đường $\mathcal{O}(m)$ của $X = \operatorname{Proj} \bigoplus_n (x, y)^n$. Tính $h^0(y)$ và $h^1(y)$ của $\mathcal{O}(m)$ với mọi $y \in \mathbb{A}^2_k$ và $m \in \mathbb{Z}$. Với những $m$ nào thì $h^0$ không nửa liên tục? Giả thiết nào của @thm:cohb-semicontinuity không đúng?
:::

::: exercise exr:cohb-plane-family {level=2}
Cho $A$ là một vành Noether, $d \geq 1$, và cho $F \in A[x, y, z]$ là thuần nhất bậc $d$, sao cho các hệ số của nó sinh ra iđêan $A$. Đặt $X = V_+(F) \subset \mathbb{P}^2_A$. Chỉ ra rằng $X$ là phẳng trên $A$. Chỉ ra rằng $H^1(X, \mathcal{O}_X)$ là một $A$-môđun tự do, cho một cơ sở, và chỉ ra rằng nó giao hoán với mọi phép đổi cơ sở.
:::

::: exercise exr:cohb-projective-fibres {level=2}
Cho $Y$ là một lược đồ Noether địa phương, $\mathcal{E}$ là một bó tự do địa phương hạng $r \geq 2$ và $\pi : \mathbb{P}(\mathcal{E}) \to Y$. Chỉ dùng đối đồng điều của các không gian xạ ảnh trên các trường và Mục 8.4, chỉ ra rằng $\operatorname{Sym}^m\mathcal{E} \to \pi_\ast\mathcal{O}(m)$ là một đẳng cấu với $m \geq 0$.
:::

::: exercise exr:cohb-curve-line {level=2}
Cho $C$ là một đường cong xạ ảnh, nguyên và trơn trên $k$, với các phép chiếu $p : C \times_k \mathbb{P}^1_k \to C$ và $q$ lên $\mathbb{P}^1_k$. Chỉ ra rằng mỗi phân thớ đường trên $C \times_k \mathbb{P}^1_k$ là $p^\ast\mathcal{M} \otimes q^\ast\mathcal{O}(m)$ với $\mathcal{M} \in \operatorname{Pic} C$ và $m$ duy nhất, và tìm $h^0$ của nó. Những $\mathcal{M}$ và $m$ nào ứng với đường chéo khi $C = \mathbb{P}^1_k$, và với đồ thị của một cấu xạ $\varphi : C \to \mathbb{P}^1_k$?
:::

::: exercise exr:cohb-conic {level=2}
Cho $C \subset \mathbb{P}^3_k$ là một đường conic trong một mặt phẳng, $C = V_+(l, q)$ với một dạng tuyến tính $l$ và một dạng bậc hai $q$ không phải là bội của $l$. Chỉ ra rằng $\mathcal{N}_{C/\mathbb{P}^3} \cong \mathcal{O}_C(1) \oplus \mathcal{O}_C(2)$ và $h^0(\mathcal{N}_{C/\mathbb{P}^3}) = 8$. Đếm số tham số của các đường conic trong không gian.
:::

::: exercise exr:cohb-quartic-surface {level=2}
Cho $X \subset \mathbb{P}^3_k$ là một mặt bậc bốn trơn. Chỉ ra rằng $h^0(\mathcal{N}_{X/\mathbb{P}^3}) = 34$. Dãy $0 \to \mathcal{T}_X \to \mathcal{T}_{\mathbb{P}^3}|_X \to \mathcal{N}_{X/\mathbb{P}^3} \to 0$ cho ta một ánh xạ $H^0(\mathcal{N}_{X/\mathbb{P}^3}) \to H^1(X, \mathcal{T}_X)$. Chỉ ra rằng ảnh của nó có số chiều $19 + h^0(\mathcal{T}_X)$, và đối hạt nhân của nó có số chiều không quá $1$. Ánh xạ này có ý nghĩa gì đối với các biến dạng?
:::

::: exercise exr:cohb-torsion {level=2 compute=true}
Cho $E$ là đường bậc ba $y^2z = x^3 - xz^2$ trên $\mathbb{F}_7$ với điểm $O = (0 : 1 : 0)$. Viết một chương trình tìm mọi điểm $P \in E(\mathbb{F}_7)$ và tính $h^0$ của $\mathcal{O}_E(nP - nO)$ với $n = 1, 2, 3, 4$ bằng đại số tuyến tính. Giải thích kết quả bằng luật nhóm. Trước hết chỉ ra rằng các lát cắt này là các hàm trong $H^0(E, \mathcal{O}_E(nO))$ triệt tiêu tại $-P$ với cấp ít nhất $n$, khi $P \neq O$.
:::

::: exercise exr:cohb-complex-flat {level=3}
Cho $A$ là một vành Noether và $M$ là một $A$-môđun hữu hạn sinh, xem như một bó $\mathcal{F}$ trên $X = \operatorname{Spec} A$.

1. Cho $A = k[t]$ và $M = k[t]/(t)$. Chỉ ra rằng không có phức bị chặn nào gồm các môđun xạ ảnh hữu hạn sinh thỏa mãn @eq:cohb-universal với mọi $A \to B$.
2. Cho $A$ và $M$ là tùy ý. Giả sử một phức bị chặn $K^\bullet$ gồm các $A$-môđun xạ ảnh hữu hạn sinh thỏa mãn @eq:cohb-universal với mọi $i \in \mathbb{Z}$ và mọi $A \to B$, trong đó các bậc âm cũng được phép. Chỉ ra rằng $M$ là phẳng.
:::

::: exercise exr:cohb-node {level=3}
Cho $\operatorname{char} k \neq 2$, cho $C$ là đường cong afin $y^2 = x^2(x + 1)$ với điểm nút $p = (0, 0)$, và cho $\nu : \mathbb{A}^1_k \to C$, $s \mapsto (s^2 - 1, s(s^2 - 1))$, là chuẩn hóa của nó.

1. Tìm thớ $\nu^{-1}(p)$ và một đa thức $e_2(s)$ là phần tử lũy đẳng modulo $(s^2 - 1)^2$ và tách hai điểm của thớ này.
2. Giả thiết nào của @thm:cohb-connected không đúng? Vì sao $e_2$ không đến từ đầy đủ hóa của $\mathcal{O}_{C,p}$?
3. Với điểm lùi $y^2 = x^3$ và $s \mapsto (s^2, s^3)$, chỉ ra rằng mọi thớ là liên thông hình học, nhưng $\mathcal{O} \to \nu_\ast\mathcal{O}$ không là đẳng cấu.
:::

::: exercise exr:cohb-birational {level=3}
Cho $Y$ là một lược đồ Noether nguyên chuẩn tắc, $X$ là một lược đồ nguyên, và cho $f : X \to Y$ là tựa xạ ảnh có các thớ hữu hạn. Giả sử $f$ biến điểm tổng quát thành điểm tổng quát và $K(Y) \to K(X)$ là một đẳng cấu. Chỉ ra rằng $f$ là một phép nhúng mở. Nói riêng, $f$ là một đẳng cấu nếu nó hữu hạn.
:::

::: exercise exr:cohb-reduced-fibres {level=3}
Cho $Y$ là một lược đồ Noether địa phương và $f : X \to Y$ là một cấu xạ riêng phẳng có các thớ khác rỗng, liên thông hình học và rút gọn hình học.

1. Chỉ ra rằng $h^0(X_y, \mathcal{O}_{X_y}) = 1$ với mọi $y \in Y$.
2. Chỉ ra rằng $\mathcal{O}_Y \to f_\ast\mathcal{O}_X$ là một đẳng cấu, và điều này vẫn đúng sau mọi phép đổi cơ sở.
3. Bằng một ví dụ, chỉ ra rằng phần 1 không còn đúng nếu chỉ một thớ không rút gọn.
:::

::: exercise exr:cohb-obstructed {level=4}
Cho $Z \subset \mathbb{P}^3_k$ là lược đồ con với iđêan $I = (xy, xz, yz, z^2)$ trong $k[w, x, y, z]$. Nó là giới hạn của các cặp đường thẳng chéo nhau trong Mục 8.8.

1. Chỉ ra rằng $u(xy) = -wz$, $u(xz) = -wx$, $u(yz) = 0$, $u(z^2) = -wz$ xác định một lát cắt toàn cục $u$ của $\mathcal{N}_{Z/\mathbb{P}^3}$.
2. Chỉ ra rằng họ tương ứng trên $k[t]/(t^2)$ không phải là thu hẹp của một họ phẳng gồm các lược đồ con đóng trên $k[t]/(t^3)$.
3. Chỉ ra rằng lát cắt này là tổng của hai lát cắt đến từ các họ phẳng trên $\mathbb{A}^1_k$. Thành viên tổng quát của một họ là một cặp đường thẳng chéo nhau, và thành viên tổng quát của họ kia là một đường conic và một điểm nằm ngoài mặt phẳng của nó.
4. Tính $h^0(\mathcal{N}_{Z/\mathbb{P}^3})$, và so sánh nó với số tham số của cả hai loại lược đồ.
:::

::: exercise exr:cohb-lean {level=2 lean=true}
Chứng minh trong Lean 4 phần cốt lõi đại số của tính nửa liên tục trên một đường thẳng: với một ma trận trên $k[t]$, hạng của các giá trị tại $t = 0$ không vượt quá hạng trên $k(t)$. Phát biểu thứ nhất là một bước trợ giúp.

```lean
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.FieldTheory.RatFunc.Basic

open Polynomial

variable {k : Type*} [Field k] {m n : Type*}

theorem linearIndependent_of_eval_zero {ι : Type*} [Fintype ι] (v : ι → m → k[X])
    (h : LinearIndependent k fun i a => (v i a).eval 0) : LinearIndependent k[X] v := by
  sorry

theorem rank_eval_zero_le [Fintype m] [Fintype n] (M : Matrix m n k[X]) :
    (M.map (eval 0)).rank ≤ (M.map (algebraMap k[X] (RatFunc k))).rank := by
  sorry
```
:::

## Cùng trao đổi

1. Một lát cắt trên một thớ có thể không thác triển được lên một lân cận. Những kết quả nào của chương này bảo đảm rằng nó thác triển được, và chúng đòi hỏi điều gì?
2. Các nhóm $H^0$, $H^1$ và $H^2$ của một bó đếm các tự đẳng cấu, các biến dạng và các cản trở. Hãy so sánh điều này với các mở rộng của môđun hoặc của nhóm.
3. Những kết quả nào cần một họ phẳng, những kết quả nào cần một cơ sở rút gọn, và những kết quả nào không cần cả hai?

Dự án: bổ sung vào chương trình các mở rộng của $\mathcal{O}(b)$ bởi $\mathcal{O}(a)$ có lớp phụ thuộc vào hai tham số. Vẽ trong mặt phẳng của các tham số các đường cong mà trên đó $h^0$ nhảy, và tìm các phân thớ có bước nhảy lớn nhất.
