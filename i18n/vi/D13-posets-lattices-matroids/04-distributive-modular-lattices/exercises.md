---
title: "Bài tập"
source: content/D13-posets-lattices-matroids/04-distributive-modular-lattices/exercises.md
source_hash: "6e55287e"
translator: agent
reviewed_by: ""
---

::: exercise exr:dml-five-distributive {level=1}
Trong năm dàn có năm phần tử ở @fig:dml-five, những dàn nào là dàn phân phối? Hãy chứng minh câu trả lời bằng @thm:dml-diamond. Dùng sự kiện rằng một dàn con có năm phần tử của một dàn có năm phần tử là toàn bộ dàn đó.
:::

::: exercise exr:dml-chain {level=1}
Chỉ ra rằng mỗi xích là một dàn phân phối, theo hai cách: xét các trường hợp $x \le y \le z$, $y \le x \le z$, và tương tự, trong luật @eq:dml-distributive, và dùng @thm:dml-diamond.
:::

::: exercise exr:dml-divisors {level=1}
Chứng minh rằng dàn ước $D_n$ là dàn phân phối với mỗi $n \ge 1$. Viết $D_n$ thành một tích của các xích, mỗi số nguyên tố chia hết $n$ cho một xích, và dùng @exr:dml-chain cùng với sự kiện rằng một tích của các dàn phân phối là dàn phân phối.
:::

::: exercise exr:dml-m3-modular {level=1}
Kiểm tra bằng tay rằng hình thoi $M_3$ là dàn môđula: với mỗi cặp $x \le z$ và mỗi $y$, chỉ ra rằng hai vế của luật môđula bằng nhau. Bạn phải xét những cặp $x \le z$ nào?
:::

::: exercise exr:dml-n5-complements {level=1}
Tìm mọi phần bù của mỗi phần tử của ngũ giác $N_5$. Chỉ ra rằng $N_5$ là dàn có phần bù, rằng có một phần tử có hai phần bù, và giải thích vì sao điều này chứng minh lại rằng $N_5$ không phải là dàn phân phối.
:::

::: exercise exr:dml-sublattice {level=2}
1. Chỉ ra rằng một dàn con của một dàn phân phối là dàn phân phối.
2. Chỉ ra rằng ảnh $f(L)$ của một dàn phân phối $L$ qua một đồng cấu dàn $f$ là một dàn con phân phối.
3. Tìm một tập con của $B_3$ là một dàn theo thứ tự của $B_3$ nhưng không phải là dàn phân phối. Vì sao điều này không mâu thuẫn với phần 1?
:::

::: exercise exr:dml-median {level=2}
Cho $L$ là một dàn. Với $x, y, z \in L$, đặt

$$ m = (x \wedge y) \vee (y \wedge z) \vee (z \wedge x) , \qquad m' = (x \vee y) \wedge (y \vee z) \wedge (z \vee x) . $$

1. Chỉ ra rằng $m \le m'$ trong mỗi dàn.
2. Chỉ ra rằng $m = m'$ với mọi $x, y, z$ nếu $L$ là dàn phân phối.
3. Tính $m$ và $m'$ cho ba phần tử ở giữa của $M_3$, và cho $a$, $b$, $c$ trong $N_5$. Suy ra rằng $L$ là dàn phân phối khi và chỉ khi $m = m'$ với mọi $x, y, z$.
:::

::: exercise exr:dml-affine-plane {level=2}
Mặt phẳng $\mathbb{F}_2^2$ có bốn điểm. Gọi mỗi tập gồm hai điểm là một *đường thẳng*. Cho $L$ là họ gồm tập $\emptyset$, bốn điểm, sáu đường thẳng và toàn bộ mặt phẳng, sắp thứ tự theo quan hệ bao hàm.

1. Chỉ ra rằng $L$ là một hệ tập đóng, do đó là một dàn có 12 phần tử. Tìm giao và hội của nó.
2. Chỉ ra rằng $L$ phân bậc, và rằng nó là dàn nửa môđula, bằng @thm:dml-semimodular.
3. Tìm hai đường thẳng mà với chúng @eq:dml-rank-inequality là ngặt, và một ngũ giác $N_5$ trong $L$. Vậy $L$ không phải là dàn môđula.
:::

::: exercise exr:dml-n5-semimodular {level=2}
1. Tìm $x$, $y$ trong $N_5$ với $x \wedge y \lessdot x$ và $y \not\lessdot x \vee y$.
2. Chỉ ra rằng $N_5$ đẳng cấu với đối ngẫu của nó. Suy ra rằng $N_5$ cũng không phải là dàn nửa môđula dưới.
3. Tìm dàn có 7 phần tử là dàn nửa môđula nhưng không phải là dàn môđula. Chương trình của @exr:dml-count cho biết có đúng một dàn như vậy.
:::

::: exercise exr:dml-closure-count {level=2}
1. Chỉ ra rằng một họ $\mathcal{C}$ các tập con của $\{1, 2, 3\}$ chứa $\{1, 2, 3\}$ là một hệ tập đóng khi và chỉ khi $C \cap D \in \mathcal{C}$ với mọi $C, D \in \mathcal{C}$.
2. Đếm các hệ tập đóng trên $\{1, 2, 3\}$. Xếp chúng theo số tập hai phần tử mà chúng chứa. Bạn sẽ tìm được 61 hệ.
3. Trong 61 dàn tập đóng, những dàn nào đẳng cấu với $B_3$? Những dàn nào là xích có bốn phần tử?
:::

::: exercise exr:dml-convex {level=2}
Cho $E = \{1, 2, \dots, n\}$, và gọi một tập con của $E$ là *lồi* nếu nó rỗng hoặc có dạng $\{i, i + 1, \dots, j\}$ với $i \le j$.

1. Chỉ ra rằng các tập lồi lập thành một hệ tập đóng có $1 + n(n + 1)/2$ phần tử, và tìm hội của hai tập lồi.
2. Chỉ ra rằng dàn này là dàn nguyên tử và phân bậc, với hạng là kích thước của tập.
3. Chỉ ra rằng $\rho(x) + \rho(y) \le \rho(x \vee y) + \rho(x \wedge y)$ với mọi $x, y$, nên đối ngẫu là dàn nửa môđula. Chỉ ra rằng chính dàn này không phải là dàn nửa môđula khi $n \ge 3$.
4. Chỉ ra rằng khi $n \ge 3$, tập $\{2\}$ không có phần bù. Phần nào của @prop:dml-atomistic không đúng, và vì sao điều này không mâu thuẫn với mệnh đề đó?
:::

::: exercise exr:dml-count {level=2 compute=true}
1. Dùng `All` của `examples/D13/lattice` để đếm các dàn có $n$ phần tử, sai khác một phép đẳng cấu, với $n = 1, \dots, 7$. Kiểm tra rằng các số đếm là $1, 1, 1, 2, 5, 15, 53$.
2. Dùng `IsDistributive`, `IsModular` và `IsSemimodular` để đếm trong số đó các dàn phân phối, các dàn môđula và các dàn nửa môđula.
3. Tìm bằng tay 2 dàn có bốn phần tử và 5 dàn có năm phần tử, và kiểm tra các số đếm của phần 2 với $n \le 5$.
:::

::: exercise exr:dml-lean {level=2 lean=true}
Trong Lean, chứng minh rằng mỗi dàn phân phối thỏa mãn luật môđula. Sau đó áp dụng kết quả cho các số tự nhiên với $\max$ và $\min$. Đây là các số mũ của một số nguyên tố $p$ trong $\operatorname{lcm}$ và $\gcd$, nên kết quả là luật môđula cho các ước $p^a$, $p^b$, $p^c$ của một số. Định lý `sup_inf_left` của Mathlib là luật $a \sqcup b \sqcap c = (a \sqcup b) \sqcap (a \sqcup c)$.

```lean
import Mathlib

theorem modular_of_distrib {α : Type*} [DistribLattice α] {x z : α} (y : α) (h : x ≤ z) :
    x ⊔ (y ⊓ z) = (x ⊔ y) ⊓ z := by
  sorry

example (a b c : ℕ) (h : a ≤ c) : max a (min b c) = min (max a b) c := by
  sorry
```
:::

::: exercise exr:dml-chains-length {level=3}
Bài tập này chứng minh lại Phần 1 của @thm:dml-semimodular, bằng quy nạp theo độ dài của một xích tối đại. Cho $L$ là một dàn nửa môđula có một phần tử nhỏ nhất $\hat{0}$ và một phần tử lớn nhất $\hat{1}$, có thể vô hạn, và cho $\hat{0} = c_0 \lessdot c_1 \lessdot \dots \lessdot c_n = \hat{1}$ là một xích tối đại có độ dài $n$. Trong phần 1, giả sử $n \ge 1$.

1. Cho $d_0 < d_1 < \dots < d_m$ là một xích hữu hạn bất kỳ của $L$. Chỉ ra rằng các phần tử $d_i \vee c_1$ lập thành một xích trong $[c_1, \hat{1}]$, và rằng $d_i \vee c_1 = d_{i+1} \vee c_1$ đúng với nhiều nhất một $i$. Dùng điều kiện về quan hệ phủ cho $c_1$ và $d_i$.
2. Bằng quy nạp theo $n$, chỉ ra rằng mỗi xích của $L$ có nhiều nhất $n + 1$ phần tử.
3. Suy ra rằng mỗi xích tối đại của $L$ là hữu hạn và có độ dài $n$.
:::

::: exercise exr:dml-two-chains {level=3}
Cho $L$ là một dàn môđula, và cho $C$ và $D$ là hai xích trong $L$. Chứng minh rằng dàn con sinh bởi $C \cup D$ là dàn phân phối. Chìa khóa là đẳng thức

$$ c_0 \vee \bigvee_{s=1}^{p} (c_s \wedge \delta_s) = c_p \wedge \bigwedge_{s=1}^{p} (c_{s-1} \vee \delta_s) $$ {#eq:dml-staircase}

với các phần tử $c_0 \le c_1 \le \dots \le c_p$ và $\delta_1 \ge \delta_2 \ge \dots \ge \delta_p$ của $L$, trong đó $p \ge 1$.

1. Chỉ ra rằng chỉ cần xét các xích hữu hạn $o = c_0 \le c_1 \le \dots \le c_p = i$ và $o = d_0 \le d_1 \le \dots \le d_q = i$ có chung hai đầu mút.
2. Chứng minh @eq:dml-staircase bằng quy nạp theo $p$. Dùng luật môđula hai lần trong bước quy nạp.
3. Gọi $H$ là tập các hàm $h \colon \{1, \dots, p\} \to \{0, \dots, q\}$ với $h(1) \ge h(2) \ge \dots \ge h(p)$, sắp thứ tự theo giá trị. Chỉ ra rằng $H$ là một dàn phân phối. Gọi $\varphi(h)$ là giá trị chung của hai vế của @eq:dml-staircase khi $\delta_s = d_{h(s)}$. Chỉ ra rằng $\varphi$ là một đồng cấu dàn, và rằng ảnh của nó chứa mỗi $c_s$ và mỗi $d_t$.
4. Kết luận bằng @exr:dml-sublattice.
:::

::: exercise exr:dml-relative {level=3}
Cho $L$ là một dàn nửa môđula hữu hạn và là dàn nguyên tử. Chứng minh rằng $L$ là dàn có phần bù tương đối. Với $x \le z \le y$, lấy $w \in [x, y]$ tối đại với $z \wedge w = x$. Nếu $z \vee w < y$, lấy một nguyên tử $p \le y$ với $p \not\le z \vee w$, và chỉ ra rằng $w \vee p$ mâu thuẫn với cách chọn $w$.
:::

::: exercise exr:dml-dilworth {level=4 source=dilworth1954}
Cho $L$ là một dàn môđula hữu hạn, và gọi $M(L)$ là tập các phần tử bất khả quy đối với giao của nó. Theo @prop:dml-irreducible-join, $\operatorname{Irr}(L)$ là tập các phần tử phủ đúng một phần tử. Theo phát biểu đối ngẫu, $M(L)$ là tập các phần tử bị phủ bởi đúng một phần tử. Bài tập này chứng minh $|\operatorname{Irr}(L)| = |M(L)|$. Năm 1954, R. P. Dilworth chứng minh nhiều hơn: với mỗi $k$, số phần tử phủ đúng $k$ phần tử bằng số phần tử bị phủ bởi đúng $k$ phần tử [@dilworth1954].

Cho $A$ là ma trận có các hàng $j \in \operatorname{Irr}(L) \cup \{\hat{0}\}$ và các cột $m \in M(L) \cup \{\hat{1}\}$, với phần tử bằng 1 nếu $j \le m$ và bằng 0 trong trường hợp còn lại. Bạn sẽ chỉ ra rằng các hàng của $A$ độc lập tuyến tính trên $\mathbb{Q}$. Cho $c_j \in \mathbb{Q}$ là các số với $g(m) = 0$ cho mỗi cột $m$, trong đó $g(x) = \sum_{j \le x} c_j$ là một tổng theo các hàng $j$.

1. Chỉ ra rằng chỉ cần chứng minh $g(x) = 0$ với mọi $x \in L$. Lấy một hàng tối tiểu $j$ với $c_j \ne 0$.
2. Cho $a$ là một nguyên tử. Chỉ ra rằng $j \mapsto j \vee a$ cho mỗi hàng $j$ tương ứng với một phần tử của $\operatorname{Irr}([a, \hat{1}]) \cup \{a\}$. Dùng @thm:dml-transposition. Chỉ ra rằng $M([a, \hat{1}]) = M(L) \cap [a, \hat{1}]$.
3. Dùng quy nạp theo $|L|$ để chỉ ra rằng $g(x) = 0$ với mỗi $x \ne \hat{0}$.
4. Chỉ ra rằng $g(\hat{0}) = c_{\hat{0}} = 0$. Nếu $L$ có một nguyên tử, thì $\hat{0} \in M(L)$. Nếu $L$ có hai nguyên tử $a \ne b$, hãy xét đoạn $[\hat{0}, a \vee b]$ và $t \ge 2$ nguyên tử của nó.
5. Suy ra $|\operatorname{Irr}(L)| \le |M(L)|$, rồi suy ra $|\operatorname{Irr}(L)| = |M(L)|$ từ dàn đối ngẫu.
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao các ước của 60 và các tập con của một tập tuân theo cùng một luật phân phối, và vì sao các không gian con của một mặt phẳng thì không. Dùng ba đường thẳng và các số 4, 6 và 10.
- Ngũ giác cản trở luật môđula, và ngũ giác cùng hình thoi cản trở luật phân phối. Có một danh sách các dàn nhỏ cản trở luật nửa môđula theo cùng cách đó không? Hãy nhớ rằng $\Pi_4$ là dàn nửa môđula và có một dàn con $N_5$ (@ex:dml-pi-four).
- Trong @thm:dml-kurosh-ore, số các hạng tử không đổi, và trong một dàn phân phối chính các hạng tử không đổi. Hãy so sánh điều này với phép phân tích một số nguyên thành thừa số, và với một cơ sở của một không gian vectơ.
- *Dạy lại cho người khác.* Giải thích chứng minh của @thm:dml-pentagon trên bảng đen. Bắt đầu từ $x \le z$ với hai vế của luật khác nhau, vẽ @fig:dml-pentagon, và hỏi người nghe những phần tử nào trong năm phần tử có thể bằng nhau.
- Dự án: Với mỗi $n \le 8$, đếm các dàn có $n$ phần tử, và trong số đó đếm các dàn phân phối, các dàn môđula, các dàn nửa môđula và các dàn có phần bù. Mở rộng chương trình của @exr:dml-count, và kiểm tra chương trình của bạn với các số đếm của bài tập đó khi $n \le 7$.
