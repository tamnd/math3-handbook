---
title: "Lời giải"
source: content/G9-differential-topology/03-intersection-mod-2/solutions.md
source_hash: "a03eb2e5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mint-opening
1. Các đường cong này đóng, nên số giao điểm là số chẵn nếu mọi điểm chung đều là chỗ hai đường cong cắt qua nhau. Hoặc có người đã đếm nhầm, hoặc một điểm chung là điểm mà hai đường cong tiếp xúc với nhau, hoặc một đỉnh của tam giác chạm vào đường tròn từ một phía.
2. Các tam giác $T_i$ và điểm $\mathbf{o}$ nằm trong mặt phẳng, và tổng các biên của chúng là $P$. Trên mặt xuyến, tam giác cuối cùng không khép kín: sau một lượt đi dọc theo vĩ tuyến, điểm $\mathbf{o}$ đã chuyển sang một điểm nâng khác.
3. Mỗi giao điểm theo chiều tăng của $x$ thêm một vòng, nên đường cong đi vòng quanh ba lần. Số giao modulo $2$ là $1$, nên không thể đẩy đường cong ra khỏi kinh tuyến.
:::

::: answer chk:mint-number
1. $3 \cdot 2 - 5 \cdot 1 = 1$, nên số giao là $1$, và các vòng thẳng cắt nhau một lần.
2. Tập $Z$ đóng, và $f$ chỉ gặp nó khi $\mathbf{u} = \mathbf{p}$, tại đó các hướng tiếp tuyến khác nhau. Vậy $I_2(f, Z) = 1$, và theo @thm:mint-boundary, $f$ không mở rộng được lên đĩa. Đa tạp $S^1 \times \mathbb{R}$ không compact, nhưng điều này không quan trọng.
3. Biên của $L$ được đọc ra từ $\partial H$. Nếu $\partial H$ chỉ gần $g_0$ và $g_1$ thì phép đếm cho số điểm của các ánh xạ khác, trong khi khẳng định nói về $g_0$ và $g_1$.
:::

::: answer chk:mint-degree
1. Lấy $y$ trên xích đạo, tức là $\varphi = 0$. Ở gần hai nghịch ảnh của $y$, $f$ trơn với đạo hàm khả nghịch. Vậy $\deg_2 f \equiv 2 \equiv 0$. Ánh xạ này không trơn tại các cực, nhưng ta có thể đếm với chính $f$, vì nó trơn ở gần các nghịch ảnh.
2. Không. Một không gian co rút được thì liên thông đường: đồng luân từ ánh xạ đồng nhất đến ánh xạ hằng nối mỗi điểm với cùng một điểm.
3. Số $M \cdot \{p\} = 1$ vẫn đúng. Nhưng $\{p\} \times N$ là một điểm và không có số chiều dương. Phép bao hàm của $M \times \{q\} = M$ là ánh xạ đồng nhất của một mặt cầu, và nó không đồng luân với một ánh xạ hằng.
:::

::: answer chk:mint-self
1. Không. Trong đĩa và một phần nhỏ bên ngoài đĩa có một đường cong chạy bên cạnh đường tròn, ví dụ một đường tròn lớn hơn một chút, và không gặp đường tròn. Vậy $C \cdot C = 0$, và $C$ là đường cong hai phía.
2. Không. Nếu chúng hoành với nhau, số điểm chung là số lẻ theo @prop:mint-bezout, vì $3 \cdot 3 = 9$.
3. Lấy $t \mapsto [t, 1]$ với $0 \leq t \leq 4\pi$. Đường cong này khép kín sau hai vòng, và nó không gặp lõi, vì $v = 1 \neq 0$. Trường $\partial/\partial v$ dọc theo đường cong giữ nguyên dấu sau hai vòng, nên đây là đường cong hai phía. Nếu nó là biên của một đĩa trong $E_1$ thì nó sẽ đồng luân với một vòng hằng. Nhưng hình chiếu của nó lên lõi là $z \mapsto z^2$, có lớp trong $\pi_1(S^1) = \mathbb{Z}$ là $2$. Vậy nó không đồng luân với một ánh xạ hằng.
:::

::: answer chk:mint-separation
1. Ánh xạ $z \mapsto z^2$ có bậc $0$ modulo $2$, nên $W_2 = 0$ tại $\mathbf{0}$. Nhưng $\mathbf{0}$ nằm trong thành phần bị chặn. Vậy $W_2 = 0$ không nói rằng một điểm nằm bên ngoài.
2. Không. Theo @prop:mint-sphere, số giao của một vòng và mặt xuyến là $0$.
3. Bước "ít nhất là hai". Có một vòng cắt $L$ đúng một lần, nhưng $\mathbb{R}P^2$ không đơn liên, nên vòng này không nhất thiết đồng luân với một ánh xạ hằng. Bước "nhiều nhất là hai" vẫn đúng.
:::

::: answer chk:mint-borsuk-ulam
1. Ánh xạ thứ nhất không tồn tại theo @thm:mint-odd-map. Ánh xạ thứ hai tồn tại: đó là phép bao hàm của xích đạo.
2. Ta giả sử rằng bề mặt trái đất là một mặt cầu theo nghĩa tôpô, cùng với ánh xạ xuyên tâm đối của nó, và rằng nhiệt độ và áp suất không khí là các hàm liên tục theo vị trí. Khi đó khẳng định là phần 3 của @cor:mint-common-zero với $n = 2$.
3. Nếu đạo hàm của $\varphi$ là $0$ tại một không điểm thì $\varphi$ không nhất thiết đổi dấu tại đó. Ví dụ, $\varphi$ có thể đi xuống từ $1$, chạm vào $0$, đi lên, rồi đi qua $0$ xuống $-1$. Khi đó có hai không điểm.
:::

::: answer chk:mint-computing
1. Lưới này không đóng, nên không áp dụng được @prop:mint-mesh. Nhưng tia đi ra theo một hướng gần $(1, 0, 0)$. Nó không đi qua mặt trên đang để hở, nên câu trả lời giống như với hình lập phương đóng. Nếu mặt để hở là mặt ở phía $x$ tăng thì tia từ mỗi điểm bên trong đi qua mặt đó, và câu trả lời "bên ngoài" là sai.
2. Không có điểm nào. Mỗi cạnh thuộc về một số tam giác gấp đôi trước đây, nên danh sách này là một lưới đóng. Mỗi tia gặp một số chẵn tam giác.
3. $\mathbf{n} = (0 \cdot 1 - 0 \cdot 0, \ 0 \cdot 2 - 1 \cdot 1, \ 0) = (0, -1, 0)$, nên dấu cần tìm là dấu của $-\varepsilon$, tức là $-1$.
:::

## Bài tập

::: solution exr:mint-great-circles
1. Các mặt phẳng $E_1 \neq E_2$ của hai đường tròn cắt nhau theo một đường thẳng đi qua $\mathbf{0}$, và đường thẳng này cắt $S^2$ tại hai điểm xuyên tâm đối $\pm\mathbf{u}$. Tiếp tuyến của $C_i$ tại $\mathbf{u}$ là $E_i \cap \mathbf{u}^\perp$. Hai tiếp tuyến này khác nhau, vì $E_i$ sinh bởi $\mathbf{u}$ và tiếp tuyến tương ứng. Vậy hai đường tròn hoành với nhau, và $C_1 \cdot C_2 = 0$. Một đường tròn lớn đồng luân với một đường tròn lớn khác qua một phép quay, nên ta cũng có $C_1 \cdot C_1 = C_1 \cdot C_2 = 0$.
2. Các điểm $\mathbf{u}$ và $-\mathbf{u}$ là cùng một điểm của $\mathbb{R}P^2$. Vậy hai đường thẳng gặp nhau một lần, và số giao là $1$. @prop:mint-sphere chỉ nói về $S^2$. Trong $\mathbb{R}P^2$, chứng minh của mệnh đề đó thất bại, vì $\mathbb{R}P^2$ bỏ đi một điểm là một dải Möbius và không co rút được.
:::

::: solution exr:mint-circle-plane
Gọi $E$ là mặt phẳng đã cho và $F$ là mặt phẳng chứa đường tròn. Nếu $F = E$, mọi điểm của đường tròn đều là điểm chung. Nếu $F$ và $E$ song song và khác nhau, không có điểm chung nào. Trong các trường hợp còn lại, $F \cap E$ là một đường thẳng trong $F$, và đường tròn gặp nó tại $0$, $1$ hoặc $2$ điểm. Đường tròn hoành với $E$ tại một điểm chung khi và chỉ khi tiếp tuyến của nó tại đó không nằm trong $E$. Tiếp tuyến nằm trong $F$, nên điều này nói rằng tiếp tuyến không phải là đường thẳng $F \cap E$. Vậy đường tròn và mặt phẳng hoành với nhau khi và chỉ khi chúng có $0$ hoặc $2$ điểm chung. Điều này phù hợp với ví dụ: số điểm chung trong trường hợp hoành là số chẵn. Khi có một điểm chung, đường tròn tiếp xúc với mặt phẳng, và một dịch chuyển nhỏ cho $0$ hoặc $2$ điểm.
:::

::: solution exr:mint-torus-self
1. Công thức trong @prop:mint-torus-loops cho $2 \cdot 1 - 1 \cdot 2 = 0$. Cho $f(t) = t(2, 1)$ và tịnh tiến nó theo $(0, \frac14)$. Một điểm chung của hai đường cong sẽ cho $r(2, 1) + (0, \frac14) \in \mathbb{Z}^2$ với một số thực $r$. Khi đó $2r = k$ là một số nguyên, và $r + \frac14 = \frac{2k + 1}{4}$ cũng là một số nguyên. Nhưng $2k + 1$ là số lẻ. Vậy đường cong đã tịnh tiến không gặp $f$.
2. Theo cùng công thức đó, số giao là $2d - c$ modulo $2$. Vậy số giao là $1$ khi và chỉ khi $c$ lẻ.
3. Một vòng thuộc lớp $(a, b)$ có số giao $-b \equiv b$ với $(1, 0)$ và $a$ với $(0, 1)$. Nếu cả hai số này là $0$ modulo $2$ thì $a$ và $b$ chẵn. Trong trường hợp này, $ad - bc$ chẵn với mọi $c$ và $d$. Vậy đó đúng là các vòng có $a$ và $b$ chẵn.
:::

::: solution exr:mint-two-colours
*Quy tắc.* Tô điểm $\mathbf{y}$ màu đỏ nếu $W_2(f, \mathbf{y}) = 1$ và màu xanh nếu số này là $0$. Theo @prop:mint-winding, số này là hằng trên mỗi miền.

*Chứng minh.* Cho $\mathbf{p}$ là một điểm của một cung, không phải là điểm tự cắt. Ở gần $\mathbf{p}$, ảnh của $f$ là một cung trơn $\alpha$. Điều này đúng vì $\mathbf{p}$ chỉ có một nghịch ảnh $x_0$ qua $f$ và $f' \neq \mathbf{0}$, còn ảnh của phần còn lại của đường tròn là một tập compact không chứa $\mathbf{p}$. Chọn một đĩa nhỏ $D$ quanh $\mathbf{p}$ mà $\alpha$ cắt thành hai phần. Chọn một điểm $\mathbf{y}$ trong một phần sao cho đoạn thẳng từ $\mathbf{y}$ đến $\mathbf{p}$ cắt $\alpha$ tại $\mathbf{p}$, không theo phương tiếp tuyến. Với mọi hướng $\mathbf{v}$ gần hướng của $\mathbf{p} - \mathbf{y}$, tia từ $\mathbf{y}$ gặp $\alpha \cap D$ một lần và một cách hoành. Theo phần 2 của @prop:mint-winding, ta có thể chọn $\mathbf{v}$ sao cho tia $R$ hoành với $f$. Cho $\mathbf{y}'$ là một điểm của $R \cap D$ ở phía bên kia của $\alpha$. Tia $R'$ từ $\mathbf{y}'$ theo hướng $\mathbf{v}$ là một phần của $R$, nên nó hoành với $f$, và nó có số giao điểm ít hơn đúng một. Vậy $W_2(f, \mathbf{y}') \neq W_2(f, \mathbf{y})$. Các miền chứa $\mathbf{y}$ và $\mathbf{y}'$ là hai miền dọc theo cung tại $\mathbf{p}$.
:::

::: solution exr:mint-lean-parity
1. Với giả thiết này, một đỉnh có bậc $1$ khi và chỉ khi bậc của nó lẻ, và Mathlib có sẵn định lý nói rằng số các đỉnh bậc lẻ là số chẵn. Đây là dạng rời rạc của @prop:pou-one-manifolds: một đồ thị chỉ có các bậc $1$ và $2$ gồm các đường đi và các chu trình.
2. Không có đầu mút trái nào là đầu mút phải: nếu $a_i = b_j$ thì điểm này nằm trong cả hai đoạn, nên $i = j$, mâu thuẫn với $a_i < b_i$. Tương tự, các $a_i$ khác nhau, và các $b_i$ cũng vậy. Vậy có $n + n$ đầu mút.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Order.Interval.Set.Basic

example {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (h : ∀ v, G.degree v = 1 ∨ G.degree v = 2) :
    Even (Finset.univ.filter fun v => G.degree v = 1).card := by
  classical
  have key : (Finset.univ.filter fun v => G.degree v = 1)
      = Finset.univ.filter fun v => Odd (G.degree v) := by
    ext v
    rcases h v with hv | hv <;> simp [hv]
  rw [key]
  exact G.even_card_odd_degree_vertices

example {n : ℕ} (a b : Fin n → ℝ) (hab : ∀ i, a i < b i)
    (hd : Pairwise fun i j => Disjoint (Set.Icc (a i) (b i)) (Set.Icc (a j) (b j))) :
    Even (Finset.univ.image a ∪ Finset.univ.image b).card := by
  have ha i : a i ∈ Set.Icc (a i) (b i) := ⟨le_refl _, (hab i).le⟩
  have hb i : b i ∈ Set.Icc (a i) (b i) := ⟨(hab i).le, le_refl _⟩
  have eq_of {i j : Fin n} {x : ℝ} (hi : x ∈ Set.Icc (a i) (b i))
      (hj : x ∈ Set.Icc (a j) (b j)) : i = j := by
    by_contra hne
    exact Set.disjoint_left.mp (hd hne) hi hj
  have inja : Function.Injective a := fun i j h => eq_of (ha i) (h ▸ ha j)
  have injb : Function.Injective b := fun i j h => eq_of (hb i) (h ▸ hb j)
  have hdis : Disjoint (Finset.univ.image a) (Finset.univ.image b) := by
    rw [Finset.disjoint_left]
    intro x hxa hxb
    obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp hxa
    obtain ⟨j, -, hj⟩ := Finset.mem_image.mp hxb
    have hij : j = i := eq_of (hb j) (hj ▸ ha i)
    subst hij
    exact absurd hj (hab j).ne'
  rw [Finset.card_union_of_disjoint hdis, Finset.card_image_of_injective _ inja,
    Finset.card_image_of_injective _ injb]
  exact ⟨_, rfl⟩
```
:::

::: solution exr:mint-homotopy-point
1. Áp dụng @lem:pou-stack cho $g_0$ và cho $g_1$, ta được một lân cận mở $V$ của $y$ sao cho mỗi $z \in V$ là một giá trị chính quy của cả hai ánh xạ, với $\# g_i^{-1}(z) = \# g_i^{-1}(y)$. Theo @cor:trnv-smooth-homotopy, có một đồng luân trơn $G \colon X \times [0, 1] \to N$ từ $g_0$ đến $g_1$. Theo định lý Sard, có một $z \in V$ là giá trị chính quy của $G$. Nó cũng là giá trị chính quy của $\partial G$, vì $\partial G$ gồm $g_0$ và $g_1$. Theo @thm:trnv-preimage-boundary, $G^{-1}(z)$ là một đa tạp compact có số chiều $1$ với các điểm biên là các điểm của $g_0^{-1}(z)$ và $g_1^{-1}(z)$. Vậy $\# g_0^{-1}(y) + \# g_1^{-1}(y) = \# g_0^{-1}(z) + \# g_1^{-1}(z)$ là số chẵn.
2. Đặt $G(\theta, t) = (4t - 2)\sin\theta$. Khi đó $g_0 = -2\sin\theta$ và $g_1 = 2\sin\theta$ có các không điểm đơn $0$ và $\pi$. Nhưng $G^{-1}(0)$ là hợp của đường tròn $t = \frac12$ và hai đoạn thẳng $\theta = 0$ và $\theta = \pi$. Ở gần $(0, \frac12)$, tập này là một hình chữ thập, và hình chữ thập không phải là một đa tạp: khi bỏ tâm đi, một lân cận liên thông nhỏ của tâm có bốn thành phần chứ không phải hai.
:::

::: solution exr:mint-core-complement
1. Trong $E_1$ ta có $[t, v] = [t + 2\pi, -v]$. Vậy mỗi điểm nằm ngoài lõi là $[t, v]$ với $v > 0$: nếu $v < 0$, dùng cách viết kia. Tập $\mathbb{R} \times (0, \infty)$ liên thông, và ảnh của nó qua ánh xạ liên tục $(t, v) \mapsto [t, v]$ là toàn bộ phần bù.
2. Theo @prop:mint-one-sided, $C$ có một lân cận mở $U$ vi phôi với $E_1$, trong đó $C$ ứng với lõi. Vậy $U \setminus C$ liên thông theo phần 1. Cho $D$ là một thành phần của $N \setminus C$. Bao đóng của $D$ gặp $C$, vì nếu không thì $D$ sẽ vừa mở vừa đóng trong $N$. Vậy $D$ gặp tập mở $U$, và do đó gặp $U \setminus C$. Vì $U \setminus C$ liên thông, $U \setminus C \subset D$. Điều này đúng với mỗi thành phần, mà các thành phần khác nhau thì rời nhau. Vậy chỉ có một thành phần.
:::

::: solution exr:mint-mobius-sphere
1. Cho $\gamma$ là một tham số hóa của $C$ có chu kỳ $2\pi$, và chọn một mêtric trên $S^3$. Dọc theo $C$ có ba phân thớ đường: phân thớ tiếp xúc $TC$, phân thớ pháp $\nu$ của $C$ trong $S$, và hạn chế $\lambda$ của phân thớ pháp của $S$ trong $S^3$. Tổng của chúng là hạn chế của $TS^3$. Chọn một định hướng của $S^3$. Cho $\mathbf{n}(t)$ và $\mathbf{m}(t)$ là các vectơ đơn vị liên tục trong $\nu$ và $\lambda$ tại $\gamma(t)$. Cơ sở $\gamma'(t), \mathbf{n}(t), \mathbf{m}(t)$ giữ nguyên định hướng. Sau một vòng, $\gamma'$ trở lại chính nó, còn $\mathbf{n}$ trở thành $-\mathbf{n}$, vì $C$ là đường cong một phía. Vậy $\mathbf{m}(t + 2\pi) = -\mathbf{m}(t)$.

Theo @lem:trnv-compact-tube, có $c > 0$ và một vi phôi $e$ từ tập các vectơ pháp tuyến của $S$ ngắn hơn $c$ lên một lân cận của $S$. Vòng
$$ \beta(t) = e \left( \tfrac{c}{2} \cos (t/2) \, \mathbf{m}(t) \right) $$
được xác định tốt, vì cả hai nhân tử đều đổi dấu sau một vòng. Nó chỉ gặp $S$ khi $\cos(t/2) = 0$, tức là một lần trong một chu kỳ, tại $t = \pi$. Ở đó nó hoành với $S$, vì đạo hàm của $\cos (t/2)$ là $-\frac12$. Vậy $I_2(\beta, S) = 1$. Điều này mâu thuẫn với @prop:mint-sphere.

2. Đặt
$$ F(t, \varphi) = \left( e^{it}, \ \cos\varphi \, \mathbf{e}_3 + \sin\varphi \, (\cos (t/2)\,\mathbf{e}_1 + \sin (t/2)\,\mathbf{e}_2) \right) \in S^1 \times S^2 . $$
Khi đó $F(t, \varphi + 2\pi) = F(t, \varphi)$ và $F(t + 2\pi, -\varphi) = F(t, \varphi)$. Giả sử $F(t, \varphi) = F(t', \varphi')$. Khi đó $t' = t + 2\pi k$, và các thành phần thứ hai cho $\cos\varphi' = \cos\varphi$ và $(-1)^k \sin\varphi' = \sin\varphi$. Vậy $(t', \varphi')$ nhận được từ $(t, \varphi)$ qua hai phép biến đổi này. Với $x = \varphi/2\pi$ và $y = t/2\pi$, hai phép biến đổi này là các ánh xạ $a$ và $b$ trong @ex:covr-klein. Vậy $F$ cho một ánh xạ đơn ánh của chai Klein. Đây là một phép dìm: đạo hàm theo $\varphi$ là một vectơ đơn vị tiếp xúc với $S^2$, và đạo hàm theo $t$ có một thành phần theo hướng của $S^1$. Chai Klein compact, nên $F$ là một phép nhúng. Điều này không mâu thuẫn với @thm:mint-separation, vì $S^1 \times S^2$ không đơn liên.
:::

::: solution exr:mint-loops
1. Theo @prop:mint-symmetry, ta có thể đổi chỗ $f$ và $g$. Vậy giả sử $f$ đồng luân với một ánh xạ hằng. Nhờ một đồng luân, ta có thể giả sử $g$ trơn. Ảnh của $g$ có độ đo không trong $N$. Vậy $f$ cũng đồng luân với một ánh xạ hằng có giá trị $q$ không nằm trong $g(S^1)$: ta di chuyển giá trị hằng dọc theo một đường đi trong một lân cận liên thông nhỏ. Khi đó ảnh của $f$ và ảnh của $g$ rời nhau, $f \times g$ không gặp đường chéo, và $I_2(f, g) = 0$.
2. Đặt $q(z) = z^2$, và giả sử $f$ đồng luân với $h \circ q$. Cho $\Phi \colon S^1 \times S^1 \to N \times N$ là một ánh xạ trơn, hoành với $\Delta$ và đồng luân với $h \times g$. Ánh xạ $Q(z, w) = (z^2, w)$ là một vi phôi địa phương của $S^1 \times S^1$, trong đó mỗi điểm có hai nghịch ảnh. Vậy $\Phi \circ Q$ hoành với $\Delta$ và có $2 \cdot \# \Phi^{-1}(\Delta)$ điểm trên $\Delta$. Nó đồng luân với $(h \times g) \circ Q = (h \circ q) \times g$, và do đó đồng luân với $f \times g$. Vậy $I_2(f, g) = 0$, trái với giả thiết.
:::

::: solution exr:mint-no-antipode
Giả sử $(1 - t)f(\mathbf{x}) + t\mathbf{x} = \mathbf{0}$ với một $t \in [0, 1]$. Khi đó $(1 - t)f(\mathbf{x}) = -t\mathbf{x}$, và so sánh độ dài, ta được $1 - t = t$. Vậy $f(\mathbf{x}) = -\mathbf{x}$, điều này đã bị loại trừ. Do đó
$$ H(\mathbf{x}, t) = \frac{(1 - t)f(\mathbf{x}) + t\mathbf{x}}{|(1 - t)f(\mathbf{x}) + t\mathbf{x}|} $$
là một đồng luân từ $f$ đến ánh xạ đồng nhất, và $\deg_2 f = \deg_2 \operatorname{id} = 1$.

Điều ngược lại sai. Với $n = 1$, ánh xạ $f(z) = z^3$ có bậc $1$, và $f(i) = -i$.
:::

::: solution exr:mint-antipodal
Ánh xạ xuyên tâm đối $\alpha$ là một vi phôi. Vậy mỗi điểm là một giá trị chính quy có một nghịch ảnh, và $\deg_2 \alpha = 1$. Một ánh xạ hằng có bậc $0$ theo @lem:mint-constant, nên $\alpha$ không đồng luân với một ánh xạ hằng.

Cho $\deg_2 f = 0$. Nếu $f(\mathbf{x}) \neq -\mathbf{x}$ với mọi $\mathbf{x}$ thì $\deg_2 f = 1$ theo @exr:mint-no-antipode, một mâu thuẫn. Nếu $f(\mathbf{x}) \neq \mathbf{x}$ với mọi $\mathbf{x}$ thì $\alpha(f(\mathbf{x})) \neq -\mathbf{x}$ với mọi $\mathbf{x}$. Vậy $\alpha \circ f$ đồng luân với ánh xạ đồng nhất, và $f = \alpha \circ \alpha \circ f$ đồng luân với $\alpha$. Khi đó $\deg_2 f = 1$, lại là một mâu thuẫn.
:::

::: solution exr:mint-square-root
Đặt $q(z) = z^m$. Trước hết ta chứng tỏ $\deg_2 (q \circ s) = \deg_2 q \cdot \deg_2 s$. Nhờ một đồng luân, ta có thể giả sử $s$ trơn. Cho $y$ là một giá trị chính quy của $q \circ s$. Ánh xạ $q$ là một vi phôi địa phương, và $q^{-1}(y)$ có $m$ điểm $w_1, \dots, w_m$. Theo quy tắc dây chuyền, mỗi $w_j$ là một giá trị chính quy của $s$. Vậy số điểm của $q \circ s$ trên $y$ là $\sum_j \# s^{-1}(w_j) \equiv m \deg_2 s$.

Nếu $q \circ s = \operatorname{id}$ thì $1 = \deg_2 \operatorname{id} \equiv m \deg_2 s$. Với $m$ chẵn, điều này không thể xảy ra. Với $m = 3$, ta chỉ được $\deg_2 s = 1$, và đây không phải là mâu thuẫn. Bậc modulo $2$ không thể loại trừ một căn bậc ba trên đường tròn. Bậc nguyên làm được điều này, vì $1 = 3 \deg s$ không có nghiệm nguyên.
:::

::: solution exr:mint-ray-torus
1. Chương trình `examples/G9/intersection` cho các số sau, với một lần chọn các điểm ngẫu nhiên và với các tọa độ tính theo đơn vị $2^{-16}$.

| lưới | số tam giác | $\delta$ | lưới: bên trong | cách $T$ không quá $\delta$ | câu trả lời khác nhau | khoảng cách lớn nhất của các điểm này |
| --- | --- | --- | --- | --- | --- | --- |
| $12 \times 6$ | 144 | 0.3770 | 3113 | 5536 | 852 | 0.2134 |
| $24 \times 12$ | 576 | 0.0943 | 3743 | 1552 | 208 | 0.0556 |
| $48 \times 24$ | 2304 | 0.0236 | 3933 | 364 | 63 | 0.0125 |

Mọi câu trả lời khác nhau đều ứng với các điểm ở gần $T$. Nếu cả hai số của lưới tăng gấp đôi, $\delta$ được chia cho $4$, và khoảng cách lớn nhất giảm theo gần như cùng hệ số đó.

2. Cho $f(u, v) = ((2 + \cos v)\cos u, (2 + \cos v)\sin u, \sin v)$ là phép tham số hóa theo các góc, và gọi $f_M$ là ánh xạ afin trên mỗi tam giác trong mặt phẳng $(u, v)$ và trùng với $f$ tại các đỉnh. Các hình chữ nhật có các cạnh $h = 2\pi/n$ và $l = 2\pi/k$. Ta khẳng định rằng
$$ |f_M - f| \leq \delta = \tfrac18 (3h^2 + 2hl + l^2) . $$
Các đạo hàm cấp hai thỏa mãn $|f_{uu}| \leq 3$, $|f_{uv}| \leq 1$ và $|f_{vv}| \leq 1$. Cho $\mathbf{q} = \sum \lambda_i \mathbf{q}_i$ là một điểm của một tam giác có các đỉnh $\mathbf{q}_i$, với $\lambda_i \geq 0$, $\sum \lambda_i = 1$. Đặt $\mathbf{q}_i - \mathbf{q} = (\xi_i, \eta_i)$. Công thức Taylor tại $\mathbf{q}$ cho $f(\mathbf{q}_i)$ với sai số không vượt quá $\frac12 (3\xi_i^2 + 2|\xi_i\eta_i| + \eta_i^2)$. Các số hạng tuyến tính triệt tiêu trong tổng với các trọng số $\lambda_i$. Các tọa độ thứ nhất của các $\mathbf{q}_i$ nhận hai giá trị cách nhau $h$, nên $\sum \lambda_i \xi_i^2 = \lambda(1 - \lambda)h^2 \leq h^2/4$ với một $\lambda$ nào đó. Tương tự, $\sum \lambda_i\eta_i^2 \leq l^2/4$, và bất đẳng thức Cauchy-Schwarz cho $\sum \lambda_i|\xi_i\eta_i| \leq hl/4$. Điều này chứng minh khẳng định. Chương trình làm tròn các đỉnh đến đơn vị $2^{-16}$, và việc này làm $\delta$ tăng thêm ít hơn $2^{-16}$.

Cho khoảng cách từ $\mathbf{y}$ đến $T$ lớn hơn $\delta$. Khi đó không có đoạn thẳng nào từ $f(u, v)$ đến $f_M(u, v)$ chứa $\mathbf{y}$. Vậy $f$ và $f_M$ đồng luân với nhau trong $\mathbb{R}^3 \setminus \{\mathbf{y}\}$, và $W_2(f, \mathbf{y}) = W_2(f_M, \mathbf{y})$. Theo @prop:mint-mesh, số thứ hai là câu trả lời của phép thử bằng tia. Số thứ nhất là $1$ bên trong $T$ và $0$ bên ngoài. Thật vậy, phần bên ngoài là thành phần không bị chặn của phần bù. Từ một điểm bên trong có $\sqrt{x^2 + y^2} = 2$, $z = 0$, tia thẳng đứng cắt $T$ một lần và một cách hoành, và phần bên trong liên thông. Vậy hai câu trả lời giống nhau tại $\mathbf{y}$.
:::

::: solution exr:mint-diagonal-euler
*Số giao là một phép đếm không điểm.* Phân thớ pháp của $\Delta$ trong $M \times M$ đẳng cấu với $TM$: ánh xạ $(u, w) \mapsto w - u$ từ $T_pM \oplus T_pM$ lên $T_pM$ có hạt nhân $T_{(p,p)}\Delta$. Theo @lem:mint-sections, $\Delta \cdot \Delta$ là số $I_2(s, B_0)$ với mỗi trường vectơ liên tục $s$ trên $M$.

*Số chiều 1.* Mỗi thành phần của $M$ là một đường tròn và có một trường vectơ không có không điểm. Vậy $\Delta \cdot \Delta = 0$, và $\chi(M) = 0$.

*Các không điểm cô lập.* Cho $\dim M = 2$ và cho $s$ là một trường vectơ liên tục có hữu hạn không điểm. Trong một bản đồ quanh một không điểm $p$, trường này là một ánh xạ liên tục $s \colon D \to \mathbb{R}^2$ trên một đĩa đóng $D$, với không điểm duy nhất $p$. Cho $D' \subset D$ là một đĩa nhỏ hơn quanh $p$, và gọi $m > 0$ là giá trị nhỏ nhất của $|s|$ ở ngoài phần trong của $D'$. Có một ánh xạ trơn $g \colon D \to \mathbb{R}^2$ với $|g - s| < m$ nhận $\mathbf{0}$ làm giá trị chính quy: xấp xỉ $s$, rồi trừ đi một giá trị chính quy nhỏ. Cho $\rho$ là một hàm liên tục bằng $1$ trên $D'$ và bằng $0$ ở gần $\partial D$. Trong $D$, thay $s$ bằng $s + \rho(g - s)$. Trường mới không có không điểm ở ngoài $D'$, vì ở đó $|g - s| < m \leq |s|$. Trong $D'$, nó là $g$ và chỉ có các không điểm không suy biến. Theo phần 3 của @prop:mint-winding, số các không điểm này đồng dư với $W_2(g|_{\partial D'}, \mathbf{0}) = W_2(s|_{\partial D'}, \mathbf{0})$. Đây là bậc của $s/|s|$ trên $\partial D'$, và cũng là bậc trên mỗi đường tròn nhỏ hơn quanh $p$. Vậy $\Delta \cdot \Delta$ là tổng của các bậc này theo mọi không điểm của $s$.

*Trường vectơ.* Theo @thm:pou-triangulation, $M$ có một phép tam giác phân trơn, với $V$ đỉnh, $E$ cạnh và $F$ tam giác. Đặt $\sigma = b_0^2 + b_1^2 + b_2^2$ và $\dot b_i = b_i(b_i - \sigma)$. Tổng của các $\dot b_i$ là $\sigma - \sigma = 0$, nên đây là một trường vectơ trên tam giác. Trên cạnh $b_2 = 0$ ta có $\dot b_2 = 0$, nên trường này tiếp xúc với cạnh, và nó chỉ phụ thuộc vào $b_0$ và $b_1$. Do đó các trường của hai tam giác trùng nhau trên cạnh chung của chúng, và chúng cho một trường vectơ liên tục $s$ trên $M$. Tại một không điểm, mọi $b_i$ khác $0$ đều bằng $\sigma$. Vậy các không điểm là các đỉnh, các trung điểm của các cạnh và các trọng tâm của các tam giác.

*Các trọng tâm.* Tại $b_i = \frac13$, đạo hàm của $\dot b_i$ là $\delta b_i (b_i - \sigma) + b_i(\delta b_i - 2 \sum_j b_j \delta b_j) = \frac13 \delta b_i$, vì $\sum_j \delta b_j = 0$. Đạo hàm này khả nghịch, nên bậc là $1$.

*Các đỉnh.* Ở gần $b_0 = 1$, ta có $\dot b_1 = -b_1 + \dots$ và $\dot b_2 = -b_2 + \dots$, sai khác các số hạng bậc cao hơn. Trong một bản đồ của $M$ quanh đỉnh $\mathbf{0}$, mỗi tam giác tại đỉnh này là ảnh của một tam giác phẳng qua một ánh xạ có vi phân đơn ánh. Vậy trong mỗi tam giác, $s(\mathbf{x}) = -\mathbf{x} + o(|\mathbf{x}|)$. Trên một đường tròn nhỏ, $s$ không bao giờ là một bội dương của $\mathbf{x}$. Vậy $s/|s|$ đồng luân với ánh xạ xuyên tâm đối và có bậc $1$.

*Các trung điểm.* Cho $b_2 = 0$ và $b_0 = b_1 = \frac12$. Với $d = b_0 - b_1$, phần tuyến tính là $\dot d = \frac12 d$ và $\dot b_2 = -\frac12 b_2$. Lấy một bản đồ của $M$ mà trong đó cạnh là trục $x$ và trung điểm là $\mathbf{0}$. Trong nửa mặt phẳng trên, phần tuyến tính có vectơ riêng $\mathbf{e}_1$ với giá trị riêng $\frac12$ và một vectơ riêng $\mathbf{u}$ trong nửa mặt phẳng trên mở với giá trị riêng $-\frac12$. Vậy ánh xạ tuyến tính $L$ này biến phần trong của nửa mặt phẳng trên lên phần trong của nửa mặt phẳng dưới. Mỗi hướng trong nửa mặt phẳng dưới đến từ đúng một hướng trong nửa mặt phẳng trên. Tương tự, nửa mặt phẳng dưới được biến lên nửa mặt phẳng trên. Cả hai ánh xạ tuyến tính trùng nhau trên trục $x$. Vậy trên một đường tròn nhỏ, hướng của $L$ nhận mỗi giá trị nằm ngoài trục $x$ đúng một lần, và nó chính quy tại đó. Bậc là $1$. Các số hạng bậc cao hơn không làm thay đổi bậc trên một đường tròn nhỏ, vì $|L(\mathbf{x})| \geq c|\mathbf{x}|$ với một $c > 0$.

Vậy $\Delta \cdot \Delta \equiv V + E + F \equiv V - E + F = \chi(M) \pmod 2$. Chứng minh không dùng định hướng, và nó cũng đúng cho các mặt có nhiều thành phần.
:::

::: solution exr:mint-projective-boundary
Cho $n$ chẵn và giả sử $W$ là một đa tạp compact với $\partial W = \mathbb{R}P^n$. Số chiều của nó là $n + 1$. Gọi $D$ là hợp của hai bản sao $W_1$ và $W_2$ của $W$, được dán dọc theo biên bằng ánh xạ đồng nhất.

*$D$ là một đa tạp đóng.* Cho $\varphi$ là một bản đồ của $W$ ở gần một điểm biên, với các giá trị trong nửa không gian $x_1 \geq 0$. Dùng $\varphi$ trên $W_1$, và dùng $\varphi$ rồi đến $x_1 \mapsto -x_1$ trên $W_2$. Hai ánh xạ trùng nhau trên biên, và ghép lại ta được một phép đồng phôi lên một tập con mở của $\mathbb{R}^{n+1}$. Vậy $D$ là một đa tạp tôpô compact không có biên.

*Đặc trưng Euler của $D$.* Biên có một vành cổ trong $W$, tức là một lân cận mở đồng phôi với $\partial W \times [0, 1)$. Để có một vành cổ, dùng một phân hoạch đơn vị để lập một trường vectơ trên $W$ hướng vào trong dọc theo $\partial W$. Từ các điểm của tập compact $\partial W$, di chuyển dọc theo trường này trong một thời gian ngắn. Vậy $W_1$, $W_2$ và $W_1 \cap W_2 = \partial W$ là các co rút biến dạng của các tập mở như trong phần 2 của @thm:exc-mayer-vietoris. Phép gấp $D$ lên $W_1$ là một phép co rút, nên các nhóm $H_k(W; \mathbb{Z}/2)$ là các hạng tử trực tiếp của các nhóm hữu hạn $H_k(D; \mathbb{Z}/2)$, và do đó chúng cũng hữu hạn. Tổng đan dấu của các số chiều trong dãy khớp Mayer-Vietoris là $0$, nên
$$ \chi(D) = 2\chi(W) - \chi(\mathbb{R}P^n) . $$
Bây giờ $D$ là một đa tạp đóng có số chiều lẻ $n + 1$, nên $\chi(D) = 0$ theo @prop:pdual-odd-euler. Do đó $\chi(\mathbb{R}P^n)$ chẵn. Nhưng $\mathbb{R}P^n$ có một ô trong mỗi số chiều $0, \dots, n$ (@prop:cell-rpn), nên $\chi(\mathbb{R}P^n) = 1$ với $n$ chẵn. Đây là một mâu thuẫn.

*$n = 1$ và $n = 3$.* $\mathbb{R}P^1$ là một đường tròn, tức là biên của $D^2$. $\mathbb{R}P^3$ cũng là một biên. Nó vi phôi với nhóm $SO(3)$, và nhóm này là tập các vectơ tiếp xúc đơn vị của $S^2$: một phép quay có các cột $\mathbf{a}, \mathbf{b}, \mathbf{c}$ tương ứng với vectơ $\mathbf{b}$ tại điểm $\mathbf{a}$. Vậy nó là biên của đa tạp compact gồm mọi vectơ tiếp xúc của $S^2$ có độ dài không vượt quá $1$.
:::

::: solution exr:mint-odd-polynomial
1. Cho $q(x) = a_d x^d + \dots + a_0$ với $d$ lẻ và $a_d \neq 0$. Đặt $p(x, z) = z^d q(x/z) = a_d x^d + a_{d-1}x^{d-1}z + \dots + a_0 z^d$, một đa thức thuần nhất bậc $d$ hai biến. Giả sử $q$ không có nghiệm thực. Khi đó $p$ không có không điểm trong $\mathbb{R}P^1$: với $z \neq 0$ ta có $p(x, z) = z^d q(x/z) \neq 0$, và với $x \neq 0$ ta có $p(x, 0) = a_d x^d \neq 0$. Vậy điều kiện của @prop:mint-bezout được thỏa mãn, vì không có không điểm chung nào phải kiểm tra. Mệnh đề đó nói rằng số không điểm, ở đây là $0$, đồng dư với $d$, nhưng $d$ lẻ.

2. Đặt $p_i(x_1, \dots, x_n, z) = z^{d_i} q_i(x_1/z, \dots, x_n/z)$. Với $z = 0$, đây là phần thuần nhất bậc cao nhất của $q_i$. Theo giả thiết, các phần này không có không điểm chung nào ngoài $\mathbf{0}$, nên $p_1, \dots, p_n$ không có không điểm chung nào trong $\mathbb{R}P^n$ với $z = 0$. Nếu $q_1, \dots, q_n$ không có không điểm chung trong $\mathbb{R}^n$ thì $p_1, \dots, p_n$ không có không điểm chung trong $\mathbb{R}P^n$. Khi đó, theo @prop:mint-bezout, $0 \equiv d_1 \cdots d_n$, nhưng tích này là số lẻ.

3. Với $n = 2$, lấy $q_1 = x$ và $q_2 = x + 1$. Cả hai bậc là $1$, và không có không điểm chung nào. Các phần bậc cao nhất đều là $x$, với không điểm chung $(0, 1)$. Hai đường thẳng này song song, và chúng gặp nhau ở vô cực.
:::

::: solution exr:mint-lusternik
1. Ta chứng minh phát biểu cho $S^n$, với $n \geq 1$: nếu $S^n = F_1 \cup \dots \cup F_{n+1}$ với các tập đóng thì có một $F_i$ chứa hai điểm xuyên tâm đối. Nếu $F_i = \emptyset$, đặt $d_i = 1$, còn nếu không, gọi $d_i(\mathbf{x})$ là khoảng cách từ $\mathbf{x}$ đến $F_i$. Các hàm $d_i$ liên tục, và $d_i(\mathbf{x}) = 0$ khi và chỉ khi $\mathbf{x} \in F_i$, vì $F_i$ đóng. Có $n$ hàm $d_i(\mathbf{x}) - d_i(-\mathbf{x})$, $i = 1, \dots, n$, và chúng đều lẻ. Theo @cor:mint-common-zero, có một $\mathbf{x}$ với $d_i(\mathbf{x}) = d_i(-\mathbf{x})$ với mọi $i \leq n$. Nếu một trong các số này là $0$ thì cả $\mathbf{x}$ và $-\mathbf{x}$ đều nằm trong $F_i$ tương ứng. Nếu không số nào là $0$ thì cả $\mathbf{x}$ và $-\mathbf{x}$ đều không nằm trong $F_1 \cup \dots \cup F_n$. Vậy cả hai nằm trong $F_{n+1}$. Với $n = 2$, đây là khẳng định cho ba tập.

2. Lấy một tứ diện đều có tâm $\mathbf{0}$ và chiếu bốn mặt đóng của nó từ $\mathbf{0}$ lên $S^2$. Các ảnh đóng và phủ $S^2$. Một mặt nằm trong một mặt phẳng $\mathbf{a} \cdot \mathbf{x} = c$ với $c > 0$, nên hình chiếu của nó nằm trong nửa mặt cầu mở $\mathbf{a} \cdot \mathbf{x} > 0$, và nửa mặt cầu này không chứa hai điểm xuyên tâm đối nào.
:::

::: solution exr:mint-necklace
*Cắt qua hạt.* Cho chuỗi có $N$ hạt. Hạt thứ $k$ là đoạn $[k - 1, k]$, và $C_i \subset [0, N]$ là hợp của các hạt có màu $i$, với độ dài $a_i$, một số chẵn. Với $\mathbf{x} = (x_0, \dots, x_m) \in S^m$, chia $[0, N]$ từ trái sang phải thành các đoạn $I_0, \dots, I_m$ có độ dài $N x_0^2, \dots, N x_m^2$. Tên trộm thứ nhất nhận $I_j$ nếu $x_j > 0$, và tên thứ hai nhận nếu $x_j < 0$. Đặt
$$ f_i(\mathbf{x}) = \sum_{j = 0}^{m} \operatorname{sign}(x_j) \, |I_j \cap C_i| , \qquad i = 1, \dots, m , $$
trong đó $|\cdot|$ là độ dài và $\operatorname{sign}(0) = 0$. Các đầu mút của $I_j$ phụ thuộc liên tục vào $\mathbf{x}$, nên $|I_j \cap C_i|$ liên tục. Nó tiến tới $0$ khi $x_j \to 0$, nên $f_i$ cũng liên tục. Điểm $-\mathbf{x}$ cho cùng các đoạn đó với người nhận đổi chỗ cho nhau, nên $f_i$ lẻ. Theo @cor:mint-common-zero, có một $\mathbf{x}$ với $f_1 = \dots = f_m = 0$. Vậy mỗi tên trộm nhận được độ dài $a_i/2$ của mỗi màu, với không quá $m$ nhát cắt.

*Cắt giữa các hạt.* Xét mọi cách chia đều với không quá $m$ nhát cắt, trong đó một nhát cắt là một điểm mà tại đó người nhận thay đổi. Chọn một cách chia có ít nhát cắt nằm bên trong hạt nhất. Giả sử số nhát cắt này khác $0$, và cho $t$ là một nhát cắt nằm bên trong một hạt màu $i$. Tên trộm thứ nhất có độ dài nguyên $a_i/2$ của màu này. Các hạt màu $i$ không có nhát cắt nào bên trong đóng góp một số nguyên. Nếu $t$ là nhát cắt duy nhất nằm bên trong một hạt màu $i$ thì hạt đó đóng góp một độ dài không nguyên. Vậy có một nhát cắt thứ hai $t'$ nằm bên trong một hạt màu $i$, có thể là cùng hạt đó.

Di chuyển $t$ sang phải với tốc độ $1$, và di chuyển $t'$ với tốc độ $1$ theo chiều làm cho độ dài màu $i$ của tên trộm thứ nhất không đổi. Các màu khác không thay đổi chừng nào cả hai nhát cắt còn ở bên trong các hạt của chúng. Dừng lại khi một trong hai nhát cắt đến một đầu của hạt chứa nó, hoặc khi nó gặp một nhát cắt khác. Trong trường hợp thứ nhất, số nhát cắt nằm bên trong hạt giảm đi. Trong trường hợp thứ hai, đoạn giữa hai nhát cắt đã biến mất, và hai đoạn kề nó có cùng người nhận. Vậy hai nhát cắt biến mất, và số nhát cắt nằm bên trong hạt lại giảm đi. Cách chia vẫn đều. Điều này mâu thuẫn với cách chọn. Vậy mọi nhát cắt đều nằm giữa các hạt.
:::
