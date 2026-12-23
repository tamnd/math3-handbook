---
title: "Bài tập"
source: content/G9-differential-topology/07-handle-decompositions/exercises.md
source_hash: "6754605d"
translator: agent
reviewed_by: ""
---

::: exercise exr:hndl-annulus-mobius {level=1}
1. Hãy tìm phân tích quai có số quai nhỏ nhất của hình vành khăn $S^1 \times [0, 1]$ và của dải Möbius.
2. Hãy tìm các phân tích như thế của hình vành khăn tương đối với một đường tròn biên, và tương đối với cả hai đường tròn biên.
:::

::: exercise exr:hndl-extreme-index {level=1}
Hãy mô tả mặt cầu dán và mặt cầu đai của một quai chỉ số $0$ và của một quai chỉ số $n$. Trong mỗi trường hợp, số thành phần của biên trên thay đổi ra sao? Trường hợp $n = 1$ có gì đặc biệt?
:::

::: exercise exr:hndl-count {level=1}
Gọi $c_\lambda$ là số quai chỉ số $\lambda$ trong một phân tích.

1. Một 3-đa tạp đóng liên thông có một phân tích với một 0-quai, năm 1-quai và một 3-quai. Phân tích này có bao nhiêu 2-quai?
2. Một 4-đa tạp đóng có một phân tích với một 0-quai, $b$ quai chỉ số $2$ và một 4-quai. Hãy tìm $\chi$ và mọi nhóm đồng điều.
3. Một mặt đóng có định hướng có giống $g$ cần ít nhất bao nhiêu quai?
:::

::: exercise exr:hndl-dual-projective {level=1}
Lấy phân tích của $\mathbb{R}P^2$ có đúng một quai với mỗi chỉ số $0$, $1$, $2$.

1. Hãy mô tả phân tích đối ngẫu và các ma trận của nó.
2. Hãy thay các ma trận này vào @eq:hndl-dual-matrix. Vì sao công thức không đúng? Công thức đúng với các hệ số nào?
:::

::: exercise exr:hndl-sphere-product {level=2}
Cho $p, q \geq 1$.

1. Hãy tìm một phân tích của $S^p \times S^q$ với bốn quai có các chỉ số $0$, $p$, $q$ và $p + q$. Các mặt cầu dán của hai quai ở giữa là gì, và chúng nằm như thế nào trong biên $S^{p+q-1}$ của 0-quai?
2. Hãy chứng tỏ rằng mọi ma trận $D_\lambda$ của phân tích này đều bằng $0$, và tìm đồng điều.
:::

::: exercise exr:hndl-torus-slope {level=2}
Gắn một 2-quai vào xuyến đặc $V = S^1 \times D^2$ dọc theo một đường cong thẳng trên mặt xuyến $\partial V$. Đường cong này chạy $p \geq 0$ lần dọc theo $V$ và $q$ lần theo hướng kinh tuyến, trong đó $p$ và $q$ nguyên tố cùng nhau. Gọi kết quả là $W$.

1. Hãy chứng tỏ rằng $\partial W$ là một mặt cầu.
2. Hãy tính $\pi_1(W)$ và $H_2(W)$.
3. Hãy chứng tỏ rằng $W$ là một quả cầu khi $p = 1$. Hãy mô tả $W$ bằng một đa tạp đóng khi $p = 0$ và khi $p \geq 2$.
:::

::: exercise exr:hndl-surface-one-disc {level=2}
Hãy chứng minh @prop:hndl-one-zero-handle cho các mặt đóng liên thông mà không xem lại bài. Hãy vẽ một hình cho mỗi bước: một đĩa với một dải dẫn đến một đĩa khác, đồ thị của mọi đĩa và mọi dải, và các hình cho những bước tương tự khi phân tích được đọc từ trên xuống.
:::

::: exercise exr:hndl-simply-connected {level=2}
1. Dùng @thm:hndl-surfaces, hãy chứng tỏ rằng một mặt đóng liên thông có nhóm cơ bản tầm thường thì vi phôi với $S^2$.
2. Cho $F$ là một mặt compact liên thông có biên khác rỗng, và giả sử $\pi_1(F)$ tầm thường. Hãy chứng tỏ rằng $F$ vi phôi với $D^2$.
:::

::: exercise exr:hndl-boundary-sum {level=2}
Cho $W$ và $W'$ là các $4k$-đa tạp compact liên thông có định hướng và có biên, $k \geq 1$. Hãy chứng tỏ rằng dạng giao của tổng liên thông theo biên $W \natural W'$ là tổng trực giao $Q_W \oplus Q_{W'}$, và $\sigma(W \natural W') = \sigma(W) + \sigma(W')$. Vòng móc có khung pháp nào cho $W_L \natural W_{L'}$?
:::

::: exercise exr:hndl-free-group {level=2}
1. Một đa tạp compact liên thông $W$ có số chiều $n \geq 2$ có một phân tích với một 0-quai và $g$ quai chỉ số $1$. Hãy chứng tỏ rằng $\pi_1(W)$ là nhóm tự do với $g$ phần tử sinh.
2. Hãy chứng tỏ rằng mặt xuyến dày $T^2 \times [0, 1]$ và các 3-đa tạp đóng không có phân tích nào thuộc loại này.
:::

::: exercise exr:hndl-lens-sum {level=2}
Cho $M = L(p, q) \# L(p', q')$ với $p, p' \geq 2$.

1. Hãy tìm một phân tích của $M$ với một 0-quai và một 3-quai, các ma trận của phân tích này và đồng điều của $M$.
2. Cho $p = 2$ và $p' = 3$. Hãy tìm một danh sách các phép biến đổi cột và hàng thuộc loại của @eq:hndl-slide-action để biến $D_2$ thành một ma trận với các phần tử $1$ và $6$. Hãy so sánh đồng điều của $M$ với đồng điều của $L(6, 1)$.
3. Hai đa tạp $M$ và $L(6, 1)$ có tương đương đồng luân không?
:::

::: exercise exr:hndl-heegaard-genus {level=3}
1. Hãy chứng tỏ rằng mỗi 3-đa tạp đóng liên thông, dù định hướng được hay không, có $\chi = 0$. Hãy dùng một mặt chia đa tạp này thành hai phần.
2. Giả sử $M$ có một phép tách Heegaard có giống $g$. Hãy chứng tỏ rằng $\pi_1(M)$ có $g$ phần tử sinh. Vậy $g \geq 3$ với xuyến $T^3$.
3. Hãy tìm một phép tách Heegaard của $T^3$ có giống $3$.
:::

::: exercise exr:hndl-hopf-attaching {level=3}
Đặt $p_2 = [0, 0, 1] \in \mathbb{C}P^2$ và gọi $W$ là $\mathbb{C}P^2$ bỏ đi một quả cầu mở nhỏ quanh $p_2$.

1. Hãy chứng tỏ rằng đường thẳng $\mathbb{C}P^1 = \{ z_2 = 0 \}$ là một co rút biến dạng của $W$. Hãy chứng tỏ rằng hợp thành của ánh xạ dán của 4-quai và phép co rút này là ánh xạ Hopf $h \colon S^3 \to \mathbb{C}P^1$, $h(z_0, z_1) = [z_0, z_1]$.
2. Xét ánh xạ dán $\varphi_1$ của 2-quai trong @eq:hndl-unknot-framing, tức là $\varphi_1(z, y)$ với $y$ cố định. Hãy chứng tỏ rằng các đường tròn này là các thớ của $h$. Vậy hai thớ bất kỳ của $h$ móc vào nhau một lần.
3. Hãy chứng tỏ rằng $h$ không đồng luân với một ánh xạ hằng.
:::

::: exercise exr:hndl-surgery-product {level=3}
Cho $p \geq 0$ và $q \geq 1$, và cho $S^p \times D^q \subset S^{p+q}$ là ống chuẩn của mặt cầu $S^p \subset \mathbb{R}^{p+1} \times 0$.

1. Hãy chứng tỏ rằng phẫu thuật trên ống này cho $S^{p+1} \times S^{q-1}$.
2. Dán một quả cầu vào vết của phẫu thuật dọc theo $S^{p+q} \times 0$. Kết quả là đa tạp nào?
3. Cho $A \colon S^p \to \mathrm{SO}(q)$ là một ánh xạ trơn và dùng khung pháp $(x, y) \mapsto (x, A(x)y)$. Hãy chứng tỏ rằng kết quả của phẫu thuật là không gian toàn phần của một phân thớ trên $S^{p+1}$ với thớ $S^{q-1}$.
:::

::: exercise exr:hndl-unimodular {level=3}
1. Hãy chứng tỏ rằng mỗi ma trận nguyên đối xứng $Q$ là ma trận móc nối của một vòng móc có khung pháp.
2. Với những $Q$ nào thì biên của 4-đa tạp có đồng điều của $S^3$? Hãy tìm mọi ma trận như thế với hai hàng.
3. Với mỗi nhóm cyclic hữu hạn, hãy tìm một vòng móc có khung pháp gồm hai thành phần, có số móc nối $1$ và các khung pháp $n_1$, $n_2$, sao cho $H_1(\partial W_L)$ là nhóm này.
:::

::: exercise exr:hndl-poincare-sphere {level=4 source=gompfstipsicz1999}
Cho $M = \partial W$ là biên của 4-đa tạp trong @ex:hndl-e8. Gọi $P$ là một mặt cầu $S^2$ bỏ đi ba đĩa mở.

1. Hãy chứng tỏ rằng $M$ là hợp của $P \times S^1$ và ba xuyến đặc $T_1$, $T_2$, $T_3$. Hãy chứng tỏ rằng trong $H_1(T_1)$, $H_1(T_2)$ và $H_1(T_3)$, lớp của đường tròn $t = x \times S^1$ lần lượt là $\pm 2$, $\pm 3$ và $\pm 5$ lần một phần tử sinh.
2. Hãy tìm một phép tách Heegaard của $M$ có giống $2$. (Hãy nối $T_1$ và $T_2$ bằng một ống.)
3. Hãy chứng tỏ rằng có một toàn cấu từ $\pi_1(M)$ lên nhóm thay phiên $A_5$. Vậy $M$ có đồng điều của $S^3$, nhưng $M$ không tương đương đồng luân với $S^3$.
:::

::: exercise exr:hndl-random-links {level=2 compute=true}
Chọn ngẫu nhiên $100$ ma trận đối xứng có bốn hàng và có các phần tử từ $-s$ đến $s$. Theo @exr:hndl-unimodular, mỗi ma trận này ứng với một vòng móc có khung pháp gồm bốn thành phần.

1. Với mỗi ma trận, hãy tính $H_1$ của biên bằng @alg:hndl-homology. Hãy kiểm tra cấp của mỗi nhóm hữu hạn bằng định thức.
2. Với $s = 1$ và $s = 3$, hãy đếm số nhóm hữu hạn và số nhóm tầm thường. Với $s = 1$, hãy tính thêm tỉ lệ chính xác trên tất cả các ma trận. Bạn dự đoán gì khi $s$ lớn?
:::

::: exercise exr:hndl-lean-matrices {level=2 lean=true}
Hãy chứng minh hai sự kiện đại số trong Lean. Nếu định thức của một ma trận nguyên $A$ là $\pm 1$ thì mỗi vectơ nguyên có dạng $Aw$ với một vectơ nguyên $w$, nên đối hạt nhân bằng $0$. Với một phức hữu hạn gồm các không gian vectơ hữu hạn chiều trên $\mathbb{Q}$, tổng đan dấu của các số chiều bằng tổng đan dấu của các số chiều của đồng điều. Trong mã nguồn, không gian `C (k + 1)` đứng ở vị trí $k$, phức kết thúc ở vị trí $n$, và các ánh xạ ở hai đầu bằng $0$.

```lean
example {n : ℕ} (A : Matrix (Fin n) (Fin n) ℤ) (h : A.det = 1 ∨ A.det = -1)
    (v : Fin n → ℤ) : ∃ w, A.mulVec w = v := by
  sorry

/-- The dimension of the homology at `B` for `A → B → C`. -/
noncomputable def homologyDim {A B C : Type} [AddCommGroup A] [Module ℚ A]
    [AddCommGroup B] [Module ℚ B] [AddCommGroup C] [Module ℚ C]
    (f : A →ₗ[ℚ] B) (g : B →ₗ[ℚ] C) : ℕ :=
  finrank ℚ (LinearMap.ker g ⧸ (LinearMap.range f).submoduleOf (LinearMap.ker g))

example (C : ℕ → Type) [∀ k, AddCommGroup (C k)] [∀ k, Module ℚ (C k)]
    [∀ k, FiniteDimensional ℚ (C k)] (d : ∀ k, C (k + 1) →ₗ[ℚ] C k)
    (hd : ∀ k, d k ∘ₗ d (k + 1) = 0) (n : ℕ) (h0 : d 0 = 0) (hn : d (n + 1) = 0) :
    ∑ k ∈ Finset.range (n + 1), (-1 : ℤ) ^ k * finrank ℚ (C (k + 1)) =
      ∑ k ∈ Finset.range (n + 1), (-1 : ℤ) ^ k * homologyDim (d (k + 1)) (d k) := by
  sorry
```
:::

## Cùng trao đổi

- Một người bạn nói: "Các ma trận cho tôi biết mọi điều về đa tạp." Những ví dụ nào của chương này chứng tỏ rằng câu này sai? Các ma trận cho bạn biết điều gì, và điều gì chỉ có trong các hình vẽ?
- Hãy cắt một dải giấy dài, xoắn dải vài vòng trọn vẹn rồi dán hai đầu lại. Làm thế nào để đo số vòng xoắn bằng một sợi chỉ đặt dọc theo mép? Số này có liên quan gì đến một khung pháp?
- Bạn có một quả cầu đất sét, vài thanh đất sét và vài tấm đất sét. Bạn sẽ dựng một mặt xuyến rỗng theo thứ tự nào, và một người thợ gốm dựng nó theo thứ tự nào? Hãy so sánh hai thứ tự này với thứ tự của các quai theo chỉ số.

*Dự án.* Hãy chọn một ngôi nhà nhỏ hoặc một chi tiết máy, và mô tả bề mặt của nó như biên của một vật thể đặc có các quai. Hãy đếm số 0-quai, số 1-quai và số 2-quai của vật thể đặc, và từ các số này hãy tính giống của mỗi mặt biên. Sau đó hãy viết các ma trận, chạy chương trình của @sec:hndl-computing, và so sánh đồng điều với những gì bạn thấy.
