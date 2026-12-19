---
title: Lời giải
source: content/A6-modules/07-injective-flat/solutions.md
source_hash: "9e50990e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:injf-injective
1. Đặt $\mathbb{Z}/3$ vào trong $\mathbb{Z}/9$ bằng $1 \mapsto 3$. Một phần bù $C$ sẽ có cấp $3$ và giao $\{0, 3, 6\}$ tại $0$. Nhưng $\{0, 3, 6\}$ là nhóm con cấp $3$ duy nhất của nhóm cyclic $\mathbb{Z}/9$. Vậy đơn ánh này không chẻ ra.
2. Một mở rộng $g$ thỏa $3g(1) = g(3) = 1$, nên $g(1) = 1/3$. Có đúng một mở rộng, là $g(x) = x/3$.
3. Ánh xạ đồng nhất của $E$ mở rộng thành $r: B \to E$ với $r(e) = e$ cho $e \in E$. Khi đó $fr$ là một đồng cấu $B \to M$ mở rộng $f$.
:::

::: answer chk:injf-baer
1. Các iđêan của $R = \mathbb{Z}/9$ là $0$, $3R = \{0, 3, 6\}$ và $R$. Với $I = 3R$ và một ánh xạ tuyến tính $f: I \to R$, đặt $c = f(3)$. Khi đó $3c = f(9) = 0$, nên $c = 3d$ với một $d$ nào đó, và $g(x) = dx$ mở rộng $f$. Với $I = 0$ và $I = R$ thì không có gì phải chứng minh.
2. $\mathbb{Z} \oplus \mathbb{Q}$ không chia được, vì $2y = (1, 0)$ vô nghiệm. $\mathbb{Q}/\mathbb{Z} \oplus \mathbb{Q}$ chia được, nên nó nội xạ. Trong $\mathbb{Z}[1/2]$, $3y = 1$ vô nghiệm. Vậy chỉ môđun thứ hai là nội xạ.
3. $n = 2$ và $d = 1$: các bội của $2$ trong $\mathbb{Z}/6$ là $0$, $2$ và $4$.
:::

::: answer chk:injf-divisible
1. $H_2 = \{0, 1/9, 2/9, \dots, 8/9\}$. Các nghiệm của $3y = 1/3$ là $1/9$, $4/9$ và $7/9$.
2. $1/12 = 3/4 + 1/3$ trong $\mathbb{Q}/\mathbb{Z}$, vì $3/4 + 1/3 = 13/12$.
3. Đặt $\varphi(a, b) = b/6$. Ánh xạ này xác định tốt, vì $6 \cdot 1/6 = 0$ trong $\mathbb{Q}/\mathbb{Z}$, và $\varphi(0, 3) = 1/2$.
:::

::: answer chk:injf-flat
1. Phép nhân với $3$ trên $\mathbb{Z}$ là đơn ánh. Sau khi tensor với $\mathbb{Z} \oplus \mathbb{Z}/3$ nó là phép nhân với $3$ trên $\mathbb{Z} \oplus \mathbb{Z}/3$, ánh xạ này gửi $(0, 1)$ về $0$.
2. $\mathbb{Z}[1/2]$ và $\mathbb{Z}^3 \oplus \mathbb{Q}$ không xoắn, nên chúng phẳng theo @thm:injf-flat-torsion-free. $\mathbb{Q}/\mathbb{Z}$ có xoắn, nên nó không phẳng.
3. Theo @prop:tnsm-unit, $\mathbb{Z}/4 \otimes \mathbb{Z}/2 \cong \mathbb{Z}/2$, và $\mathbb{Z}/2 \otimes \mathbb{Z}/2 \cong \mathbb{Z}/2$ khác $0$. Ánh xạ gửi $1 \otimes 1$ về $2 \otimes 1 = 1 \otimes 2 = 0$. Vậy nó bằng $0$ trên một nhóm khác không, và $\mathbb{Z}/2$ không phải là một $\mathbb{Z}/4$-môđun phẳng.
:::

::: answer chk:injf-localization
1. Số $2$ không nằm trong $3\mathbb{Z}$ và triệt tiêu $9$. Không có số nào nguyên tố cùng nhau với $3$ triệt tiêu một phần tử khác không nào khác. Vậy $\ker \lambda = \{0, 9\}$, và $(\mathbb{Z}/18)_{(3)} \cong \mathbb{Z}/9$, đúng như @eq:injf-zp-zn cho.
2. Tại $2$ nó là $\mathbb{Z}/2 \oplus \mathbb{Z}/4$, và tại $3$ nó là $\mathbb{Z}/9$.
3. Theo @thm:injf-localization-tensor nhóm này là $S^{-1}(\mathbb{Z}/6)$. Số $2$ triệt tiêu $\{0, 3\}$, nên đây là hạt nhân của $\lambda$. Mỗi lũy thừa của $2$ khả nghịch modulo $3$, nên $\lambda$ là toàn ánh như trong @ex:injf-z12, và nhóm này là $\mathbb{Z}/6 / \{0, 3\} \cong \mathbb{Z}/3$.
:::

::: answer chk:injf-local
1. $f_{(2)}$ là phép nhân với $2$ trên $\mathbb{Z}/4$, ánh xạ này triệt tiêu $2$. $f_{(3)}$ là phép nhân với $2$ trên $\mathbb{Z}/3$, ánh xạ này song ánh. Tại các số nguyên tố khác cả hai vế đều bằng $0$. Vậy $p = 2$ là số nguyên tố duy nhất.
2. Số $p \neq q$ nằm trong $S = \mathbb{Z} \setminus q\mathbb{Z}$ và triệt tiêu $\mathbb{Z}/p$. Vậy $M_{(q)} \cong (\mathbb{Z}/q)_{(q)} \cong \mathbb{Z}/q$.
3. Tại $p = 2$ và $p = 3$, số $6$ không phải là phần tử khả nghịch của $\mathbb{Z}_{(p)}$, nên $1$ không nằm trong ảnh. Tại các số nguyên tố khác $6$ khả nghịch, và $f_{(p)}$ là toàn ánh. Theo @thm:injf-local-global, $f$ không phải là toàn ánh.
:::

## Bài tập

::: solution exr:injf-q-mod-z
1. $y = a/(nb)$.
2. Các nghiệm sai khác $1/30$ một nghiệm của $10y = 0$, tức là một $i/10$. Vậy chúng là $(1 + 3i)/30$ với $i = 0, \dots, 9$: $1/30$, $2/15$, $7/30$, $1/3$, $13/30$, $8/15$, $19/30$, $11/15$, $5/6$ và $14/15$.
3. Chỉ $1/3$ có cấp là một lũy thừa của $3$. Trong @alg:injf-prufer, $p = 3$, $k = 1$, $j = 0$ và $m = 10$, với $m' = 1$, nên $y_0 = 1/3$ là nghiệm duy nhất.
:::

::: solution exr:injf-z-not-divisible
1. Một mở rộng $g$ sẽ cho $2g(1) = g(2) = 1$, nhưng $2g(1) = 0$ trong $\mathbb{Z}/2$.
2. Lấy $x = (1, 0)$. Với $y = (a, q)$, $ny = (na, nq) = (0, nq)$, và phần tử này khác $x$, vì $1 \neq 0$ trong $\mathbb{Z}/n$.
3. $n = 3$ và $x = 1$. Nếu $y = a/2^k$, thì $3a = 2^k$, điều này không thể xảy ra.
:::

::: solution exr:injf-zp-tensor
1. $\mathbb{Z}/p^k$ theo @eq:injf-zp-zn, và $0$, vì $q^k$ là một phần tử khả nghịch của $\mathbb{Z}_{(p)}$ triệt tiêu $\mathbb{Z}/q^k$.
2. Theo @prop:tnsm-direct-sums và @eq:injf-zp-zn nó là $\mathbb{Z}/3 \oplus \mathbb{Z}_{(3)}$.
3. Số $4$ triệt tiêu $\{0, 3, 6, 9\}$, và không có phần tử $(x, n)$ nào với $n \neq 0$ bị triệt tiêu bởi một số nguyên khác không. Hạt nhân là $\{(x, 0) : x \in \{0, 3, 6, 9\}\}$.
:::

::: solution exr:injf-quotient-divisible
1. Cho $\pi: D \to D/H$ và $\pi(x)$. Chọn $y$ với $ny = x$; khi đó $n\pi(y) = \pi(x)$. Trong một tổng hay một tích, ta chia theo từng tọa độ.
2. $\mathbb{R}$ chia được, nên thương $\mathbb{R}/\mathbb{Z}$ của nó cũng vậy. Trong $\mathbb{C}^\times$, viết $z = re^{i\theta}$. Khi đó $w = r^{1/n} e^{i\theta/n}$ thỏa $w^n = z$.
3. $\mathbb{Z} \subseteq \mathbb{Q}$.
:::

::: solution exr:injf-prufer-index
1. Giả sử $H$ có chỉ số $n$. Khi đó $nx \in H$ với mọi $x$, nên $n\mathbb{Z}(p^\infty) \subseteq H$. Nhưng $n\mathbb{Z}(p^\infty) = \mathbb{Z}(p^\infty)$, vì nhóm này chia được.
2. Ánh xạ $x \mapsto p^k x$ là toàn ánh, vì nhóm này chia được. Hạt nhân của nó là tập các $x$ có cấp chia hết $p^k$, tức là $H_k$.
3. Chứng minh của phần 1 áp dụng cho mọi nhóm chia được, nên cho cả $\mathbb{Q}$. Nhóm con $\mathbb{Z}$ có chỉ số vô hạn, vì $\mathbb{Q}/\mathbb{Z}$ vô hạn.
:::

::: solution exr:injf-z6
1. $(\mathbb{Z}/6)_{(2)} \cong \mathbb{Z}/2$ với hạt nhân $\{0, 2, 4\}$, bị triệt tiêu bởi $3$. $(\mathbb{Z}/6)_{(3)} \cong \mathbb{Z}/3$ với hạt nhân $\{0, 3\}$, bị triệt tiêu bởi $2$. $(\mathbb{Z}/6)_{(5)} = 0$, vì $6$ nằm trong $S$, và hạt nhân là $\mathbb{Z}/6$.
2. Số $3$ triệt tiêu $\{0, 2, 4\}$, và mỗi lũy thừa của $3$ khả nghịch modulo $2$. Như trong @ex:injf-z12, $S^{-1}(\mathbb{Z}/6) \cong \mathbb{Z}/2$, với hạt nhân $\{0, 2, 4\}$.
3. Mỗi $m/s$ bằng $6m/(6s) = 0$. Theo @prop:tnsm-direct-sums, $S^{-1}(\mathbb{Z}/6 \oplus \mathbb{Z}) \cong S^{-1}\mathbb{Z} = \mathbb{Z}[1/6]$, tức là các phân số $a/6^k$.
:::

::: solution exr:injf-products
1. Cho $i: A \to B$ là đơn ánh và $f: A \to \prod_k E_k$. Mỗi tọa độ $f_k = \pi_k f$ mở rộng thành $g_k: B \to E_k$. Ánh xạ $g = (g_k)$ thỏa $gi = f$.
2. Cho $E = E' \oplus E''$, với phép bao hàm $\iota$ và phép chiếu $\pi$ ứng với $E'$. Với $f: A \to E'$, mở rộng $\iota f$ thành $g: B \to E$. Khi đó $\pi g$ mở rộng $f$.
3. $(\mathbb{Q}/\mathbb{Z})^{\mathbb{N}}$ là một tích của các môđun nội xạ. Nếu $\mathbb{Q} \oplus \mathbb{Z}$ nội xạ, thì hạng tử $\mathbb{Z}$ của nó sẽ nội xạ theo phần 2.
:::

::: solution exr:injf-z6-ring
1. Các iđêan là $0$, $2R = \{0, 2, 4\}$, $3R = \{0, 3\}$ và $R$. Khi đó $R = 2R \oplus 3R$, vì $1 = 4 + 3$, và $R = 0 \oplus R$.
2. Cho $M$ là một $R$-môđun, $I$ là một iđêan với $R = I \oplus J$, và $f: I \to M$ tuyến tính. Đặt $g(i + j) = f(i)$. Khi đó $g$ tuyến tính và mở rộng $f$. Vậy điều kiện của @thm:injf-baer thỏa mãn với $M$.
3. Có, theo phần 2. Không, vì $\mathbb{Z}/2$ không chia được.
:::

::: solution exr:injf-local-groups
1. Trong $\mathbb{Q}$, không có $s \neq 0$ nào triệt tiêu một phần tử khác không, nên $\lambda$ là đơn ánh. Ngoài ra $x/s = (x/s)/1$, nên $\lambda$ là toàn ánh. Trong $\mathbb{Z}(q^\infty)$, mỗi phần tử bị triệt tiêu bởi một lũy thừa của $q$, mà lũy thừa này nằm trong $S$. Vậy địa phương hóa bằng $0$.
2. Theo @thm:injf-localization-tensor và @prop:tnsm-direct-sums, phép địa phương hóa bảo toàn tổng trực tiếp. Cùng với phần 3 của @prop:injf-prufer và phần 1, $(\mathbb{Q}/\mathbb{Z})_{(p)} \cong \mathbb{Z}(p^\infty)_{(p)}$. Trên $\mathbb{Z}(p^\infty)$, mỗi $s$ nguyên tố cùng nhau với $p$ không triệt tiêu phần tử khác không nào. Theo @alg:injf-prufer với $j = 0$, $sy = x$ có một nghiệm $y$, nên $x/s = y/1$. Vậy $\lambda$ là song ánh.
3. Dãy khớp $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ vẫn khớp tại mọi vị trí sau khi địa phương hóa. Cùng với phần 1, điều này cho dãy khớp $0 \to \mathbb{Z}_{(p)} \to \mathbb{Q} \to (\mathbb{Q}/\mathbb{Z})_{(p)} \to 0$, và phần 2 kết thúc chứng minh.
:::

::: solution exr:injf-zp-not-projective
1. Cho $f: \mathbb{Z}_{(p)} \to \mathbb{Z}$ và $a = f(1)$. Với mỗi $n$ nguyên tố cùng nhau với $p$, $n f(1/n) = a$, nên mọi $n$ như vậy đều chia hết $a$, và $a = 0$. Khi đó $s f(r/s) = f(r) = ra = 0$, nên $f(r/s) = 0$. Với $\mathbb{Z}[1/2]$, dùng $n = 2^k$ với mọi $k$ theo cùng cách.
2. Nó phẳng theo phần 2 của @prop:injf-localization-exact. Giả sử nó xạ ảnh. Theo @thm:proj-equivalent nó là một hạng tử trực tiếp của một nhóm tự do, và một hàm tọa độ nào đó của nhóm tự do ấy khác không trên nó. Điều này cho một ánh xạ khác không vào $\mathbb{Z}$, mâu thuẫn với phần 1. Chứng minh tương tự áp dụng cho $\mathbb{Z}[1/2]$.
3. $py = 1$ vô nghiệm: $y = a/s$ với $p \nmid s$ sẽ cho $pa = s$. Vậy $\mathbb{Z}_{(p)}$ không chia được, và phần 1 của @thm:injf-pid-divisible kết thúc chứng minh.
:::

::: solution exr:injf-compute
1. $360 = 2^3 \cdot 3^2 \cdot 5$, nên các địa phương hóa là $\mathbb{Z}/8$, $\mathbb{Z}/9$ và $\mathbb{Z}/5$, và $8 \cdot 9 \cdot 5 = 360$.
2. Các nhân tử bất biến là $12 \mid 360 \mid 2520$. Tại $2$: $\mathbb{Z}/4 \oplus \mathbb{Z}/8 \oplus \mathbb{Z}/8$. Tại $3$: $\mathbb{Z}/3 \oplus \mathbb{Z}/9 \oplus \mathbb{Z}/9$. Tại $5$: $\mathbb{Z}/5 \oplus \mathbb{Z}/5$. Tại $7$: $\mathbb{Z}/7$. Các cấp là $256$, $243$, $25$ và $7$, với tích $10886400 = 12 \cdot 360 \cdot 2520$. `TestLocalize` kiểm tra điều này.
3. Với $12y = 1/8$: $j = 2$, $m = 3$ và $m' = 11$ modulo $32$, nên $y_0 = 11/32$. Các nghiệm là $3/32$, $11/32$, $19/32$ và $27/32$. Với $12y = 1/9$: $j = 1$, $m = 4$ và $m' = 7$ modulo $27$. Các nghiệm là $7/27$, $16/27$ và $25/27$. `TestDivide` kiểm tra cả hai.
:::

::: solution exr:injf-lean
Lấy $r = q/n$. Sau `nsmul_eq_mul` mục tiêu là `n * (q / n) = q`, và `field_simp` đóng nó lại khi nó biết rằng `(n : ℚ) ≠ 0`.

```lean
example : ∀ (q : ℚ) (n : ℕ), n ≠ 0 → ∃ r : ℚ, n • r = q := by
  intro q n hn
  have h : (n : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr hn
  refine ⟨q / n, ?_⟩
  rw [nsmul_eq_mul]
  field_simp
```
:::

::: solution exr:injf-reduced
1. Cho $x = x_1 + \dots + x_r$ với $x_i$ thuộc một nhóm con chia được $D_i$, và cho $n \geq 1$. Chọn $y_i \in D_i$ với $ny_i = x_i$. Khi đó $y = y_1 + \dots + y_r$ nằm trong $dA$ và $ny = x$.
2. $dA$ nội xạ theo @thm:injf-pid-divisible, nên phép bao hàm $dA \to A$ chẻ ra theo @prop:injf-injective-forms, và $A = dA \oplus C$. Một nhóm con chia được của $C$ nằm trong $dA \cap C = 0$.
3. Với $\mathbb{Q} \oplus \mathbb{Z}/4$: một nhóm con chia được $D$ chiếu xuống một nhóm con chia được hữu hạn của $\mathbb{Z}/4$, nhóm này là $0$ (@exr:injf-z-not-divisible). Vậy $D \subseteq \mathbb{Q}$, $dA = \mathbb{Q}$ và $C = \mathbb{Z}/4$. Theo cùng cách, $dA = \mathbb{Z}(2^\infty)$ và $C = \mathbb{Z}$ trong trường hợp thứ hai, vì $\mathbb{Z}$ không có nhóm con chia được nào khác $0$.
:::

::: solution exr:injf-hom-local
1. Nếu $f/s = f'/s'$, thì $u(s'f - sf') = 0$ với một $u \in S$ nào đó. Khi đó $u(s'f(m) - sf'(m)) = 0$, nên $f(m)/(st) = f'(m)/(s't)$. Nếu $m/t = m'/t'$ với $v(t'm - tm') = 0$, áp dụng $f$ để được $f(m)/(st) = f(m')/(st')$. Ánh xạ tuyến tính theo cùng cách.
2. Cả hai vế đều cộng tính theo $M$, và $\theta$ tương thích với tổng hữu hạn, nên chỉ cần xét $M = R$. Khi đó $\operatorname{Hom}_R(R, N) \cong N$ qua $f \mapsto f(1)$, và $\operatorname{Hom}_{S^{-1}R}(S^{-1}R, S^{-1}N) \cong S^{-1}N$ theo cùng cách. Qua các đẳng cấu này, $\theta$ là ánh xạ đồng nhất của $S^{-1}N$.
3. $\operatorname{Hom}(\mathbb{Q}, \mathbb{Z}) = 0$, nên vế trái bằng $0$. Với $S = \mathbb{Z} \setminus \{0\}$, $S^{-1}\mathbb{Q} = \mathbb{Q}$, vì mỗi $s$ đã khả nghịch trong $\mathbb{Q}$. Vậy vế phải là $\operatorname{Hom}_{\mathbb{Q}}(\mathbb{Q}, \mathbb{Q}) \cong \mathbb{Q}$.
:::

::: solution exr:injf-flat-local
1. Cho $N$ không xoắn và $a \cdot x/s = 0$ với $a \neq 0$. Khi đó $uax = 0$ với một $u \in S$ nào đó, và $ua \neq 0$, nên $x = 0$. Ngược lại, cho $T$ là nhóm con xoắn của $N$. Theo @prop:injf-localization-exact, $T_{(p)}$ là một nhóm con của $N_{(p)}$. Mỗi $t/s$ bị triệt tiêu bởi cấp của $t$, nên $T_{(p)}$ xoắn và do đó bằng $0$. Theo @thm:injf-local-global, $T = 0$.
2. Trên $\mathbb{Z}$, phẳng nghĩa là không xoắn (@thm:injf-flat-torsion-free), và phần 1 áp dụng được.
3. $(\mathbb{Q}/\mathbb{Z})_{(p)} \cong \mathbb{Z}(p^\infty)$ xoắn tại mọi số nguyên tố $p$. Với $N = \mathbb{Z}/2$, $N_{(p)} = 0$ khi $p \neq 2$, và $N_{(2)} \cong \mathbb{Z}/2$ không phẳng.
:::

::: solution exr:injf-eckmannschopf1953
1. Một nhóm con khác không của $\mathbb{Q}$ chứa một $a/b \neq 0$ nào đó, và khi đó $a = b \cdot a/b$ là một số nguyên khác không nằm trong nó. Một nhóm con khác không của $\mathbb{Z}(p^\infty)$ chứa $H_1$ theo phần 2 của @prop:injf-prufer, và $H_1 \subseteq H_n$, ảnh của $\mathbb{Z}/p^n$.
2. $\mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$ nằm trong $\mathbb{Z}(2^\infty) \oplus \mathbb{Z}(3^\infty)$, nhóm này chia được. Một nhóm con khác không chứa một phần tử cấp $2$ hoặc $3$, và các phần tử như vậy chỉ là các phần tử của $H_1 \oplus H_1 \cong \mathbb{Z}/6$. Nhóm con $\mathbb{Z}(5^\infty)$ của $\mathbb{Q}/\mathbb{Z}$ giao ảnh của $\mathbb{Z}/6$ tại $0$.
3. Hợp của một xích các môđun con mà trong đó $M$ cốt yếu lại là một môđun con như vậy, nên bổ đề Zorn cho $K$. Chọn $L \subseteq E$ tối đại với $L \cap K = 0$, cũng theo bổ đề Zorn. Khi đó $K \to E/L$ là đơn ánh, và ảnh của nó cốt yếu, theo cách chọn $L$. Vì $E$ nội xạ, phép bao hàm $K \to E$ mở rộng thành $h: E/L \to E$. Hạt nhân của $h$ giao ảnh của $K$ tại $0$, nên $h$ là đơn ánh. Ảnh $h(E/L)$ chứa $K$, và $M$ cốt yếu trong nó. Theo cách chọn $K$, $h(E/L) = K$. Vậy $E \to E/L \to K$ là ánh xạ đồng nhất trên $K$, và $K$ là một hạng tử trực tiếp của $E$. Theo @exr:injf-products, $K$ nội xạ.
:::

::: solution exr:injf-baer1940
1. Nếu $x \in T$ và $ny = x$, thì $y$ có cấp hữu hạn, nên $T$ chia được. Theo @thm:injf-pid-divisible và @prop:injf-injective-forms, $D = T \oplus V$. Nhóm $V \cong D/T$ chia được và không xoắn, nên $ny = x$ có đúng một nghiệm trong $V$. Điều này làm $V$ thành một không gian vectơ trên $\mathbb{Q}$.
2. Chứng minh của phần 3 của @prop:injf-prufer cho $T = \bigoplus_p T_p$ với mọi nhóm xoắn. Nếu $x \in T_p$ và $ny = x$ với $n = p^j m$, thì $y$ xoắn và $y = \sum_q y_q$ với $y_q \in T_q$. So sánh các thành phần, $ny_p = x$, nên $T_p$ chia được.
3. Đặt $E = \bigoplus_B \mathbb{Z}(p^\infty)$, nhóm này chia được, với $E[p] \cong T_p[p]$. Vì $T_p$ nội xạ, ánh xạ $E[p] \to T_p$ mở rộng thành $g: E \to T_p$. Mỗi nhóm con khác không của $E$ có một phần tử cấp $p$, nên $\ker g = 0$. Khi đó $T_p = g(E) \oplus C$, vì $g(E)$ nội xạ. Các phần tử cấp $p$ nằm trong $g(E)$, nên $C$ không có phần tử nào như vậy, và $C = 0$.
4. Các phần 1 đến 3 cho $D \cong \bigoplus_I \mathbb{Q} \oplus \bigoplus_p \bigoplus_{B_p} \mathbb{Z}(p^\infty)$. Lực lượng của $I$ là số chiều của $D/T$ trên $\mathbb{Q}$. Lực lượng của $B_p$ là số chiều của $D[p]$ trên $\mathbb{Z}/p$. Cả hai chỉ phụ thuộc vào $D$.
:::

::: solution exr:injf-lambek1964
1. Theo @thm:hadj-adjunction, $\operatorname{Hom}_R(-, \operatorname{Hom}_R(N, E)) \cong \operatorname{Hom}_R(- \otimes_R N, E)$. Nếu $N$ phẳng, vế phải biến các ánh xạ đơn ánh thành các ánh xạ toàn ánh. Ngược lại, lấy $E = \operatorname{Hom}_{\mathbb{Z}}(R, \mathbb{Q}/\mathbb{Z})$, môđun này nội xạ theo @thm:injf-enough-injectives. Khi đó $\operatorname{Hom}_R(N, E) \cong \operatorname{Hom}_{\mathbb{Z}}(R \otimes_R N, \mathbb{Q}/\mathbb{Z}) \cong N^+$, và @prop:injf-lambek áp dụng được.
2. Với một $R$-môđun phải $A$, ánh xạ $\varphi \mapsto (a \mapsto (n \mapsto \varphi(a \otimes n)))$ là một đẳng cấu $(A \otimes_R N)^+ \cong \operatorname{Hom}_R(A, N^+)$. Chứng minh của nó là chứng minh của @thm:hadj-adjunction với hai bên đổi chỗ cho nhau. Cùng với phần 2 của @prop:injf-character, chứng minh của @prop:injf-lambek khi đó áp dụng được mà không cần thay đổi gì.
3. Một đồng cấu $\mathbb{Z}/2 \to \mathbb{Q}/\mathbb{Z}$ gửi $1$ về $0$ hoặc $1/2$, nên $(\mathbb{Z}/2)^+ \cong \mathbb{Z}/2$. Nó không nội xạ trên $\mathbb{Z}/4$, vì đơn ánh $1 \mapsto 2$ vào $\mathbb{Z}/4$ không chẻ ra: $\{0, 2\}$ là nhóm con cấp $2$ duy nhất. Vậy $\mathbb{Z}/2$ không phẳng, như @chk:injf-flat đã chỉ ra.
:::
