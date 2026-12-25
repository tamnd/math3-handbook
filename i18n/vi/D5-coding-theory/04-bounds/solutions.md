---
title: "Lời giải"
source: content/D5-coding-theory/04-bounds/solutions.md
source_hash: "4f41b138"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cbd-opening
1. Ta có $A_3(2, 2) = 3$, vì $d = n$. Theo phần thứ ba của bổ đề, $A_2(3, 2) = A_2(2, 1) = 4$.
2. Ta có $A_2(10, 4) = A_2(9, 3) = 40$ và $A_2(10, 6) = A_2(9, 5) = 6$.
3. Cộng một từ mã vào mọi từ mã không làm thay đổi khoảng cách nào, và nó đưa từ mã này về 0.
:::

::: answer chk:cbd-singleton
1. Ta có $k \le 10 - 4 + 1 = 7$. Không mã tuyến tính nhị phân nào đạt được số này, vì một mã MDS nhị phân với $2 \le k \le n - 1$ có $d = 2$.
2. Chẳng hạn các hàng $1011$ và $0112$. Hai cột bất kỳ trong các cột $(1, 0)$, $(0, 1)$, $(1, 1)$, $(1, 2)$ đều độc lập.
3. Nếu mọi tập $k$ vị trí đều là tập thông tin thì $C$ là mã MDS theo @prop:cbd-mds-columns. Nhưng một mã MDS tuyến tính nhị phân có $k = 1$, $k = n - 1$ hoặc $k = n$.
:::

::: answer chk:cbd-hamming
1. Ta có $V_2(9, 1) = 10$, nên cận là $\lfloor 512/10 \rfloor = 51$. Giá trị đúng là 40.
2. Với $t = 0$, tức là với $d = 1$ và $d = 2$.
3. Ta có $V_3(4, 1) = 1 + 4 \cdot 2 = 9$, và $9 \cdot 9 = 81 = 3^4$.
:::

::: answer chk:cbd-plotkin
1. Ở đây $\theta n = 8/3$, nên cận là $3/(1/3) = 9$. Tetracode đạt cận này.
2. Không. Cận là $12/(12 - 10) = 6$.
3. Ở bước cuối, khi ta chia cho $d - \theta n$. Khi $d \le \theta n$, bất đẳng thức $M (d - \theta n) \le d$ đúng với mọi $M$.
:::

::: answer chk:cbd-gv
1. Ta có $V_2(7, 2) = 1 + 7 + 21 = 29$ và $128/29 \approx 4.4$, nên cận là 5. Giá trị đúng là 16.
2. Điều kiện là $V_2(n - 1, 1) = n < 2^{n - k}$. Với $r = n - k$, độ dài lớn nhất là $2^r - 1$, chính là độ dài của mã Hamming. Vậy với $d = 3$, định lý cho các mã Hamming.
3. Việc chọn dừng lại khi mỗi từ có khoảng cách nhiều nhất $d - 1$ đến một từ mã. Vậy các quả cầu bán kính $d - 1$ phủ không gian. Các quả cầu có bán kính nhỏ hơn thì rời nhau, và chúng không nhất thiết phủ không gian.
:::

::: answer chk:cbd-asymptotic
1. Có, vì $1 - h(0.2) \approx 0.278 > 0.25$, và cận dưới đúng với mọi độ dài. Với tốc độ $0.55$ thì không, vì $\alpha_2(0.2) \le 1 - h(0.1) \approx 0.531$.
2. Không. Khoảng cách tương đối bằng 1, nhưng tốc độ $1/n$ dần tới 0.
3. Khi $\delta > \theta$, hàm $h_q$ giảm, và $1 - h_q(\delta)$ dương. Nhưng ở đó cận Plotkin cho $\alpha_q(\delta) = 0$. Vậy khẳng định sẽ sai.
:::

::: answer chk:cbd-explicit
1. Không, vì $\delta = 101/n$ dần tới 0.
2. Với $q = 4$, nó bằng 0, và với $q = 9$, nó bằng $1/2$. Trên $\mathbb{F}_4$, đường thẳng này không nói gì, vì mọi mã đều có $R + \delta > 0$.
3. Không. Tốc độ $1 - 1/n$ dần tới 1, nhưng $\delta = 2/n$ dần tới 0.
:::

## Bài tập

::: solution exr:cbd-singleton-743
Cận là $k + d \le 8$, và mã có $k + d = 7$. Với $k = 4$, cận cho phép $d = 4$. Một mã nhị phân $[7, 4, 4]$ sẽ là một mã MDS với $2 \le k \le n - 1$. Theo @prop:cbd-binary-mds, nó sẽ là mã trọng số chẵn, nhưng mã này có $k = 6$.
:::

::: solution exr:cbd-hamming-ten
Cả ba đều có $t = 2$. Từ $V_2(10, 2) = 56$ ta được $\lfloor 1024/56 \rfloor = 18$. Từ $V_2(11, 2) = 1 + 11 + 55 = 67$ ta được $\lfloor 2048/67 \rfloor = 30$. Từ $V_3(10, 2) = 1 + 20 + 180 = 201$ ta được $\lfloor 59049/201 \rfloor = 293$. Vì $A_2(10, 5) = A_2(11, 6)$ nên cả 18 và 30 đều là cận trên của nó, và 18 tốt hơn.
:::

::: solution exr:cbd-plotkin-eight
Ở đây $\theta n = 4$, nên $A_2(8, 5) \le 5/(5 - 4) = 5$. Theo @lem:cbd-change-length, $A_2(8, 5) = A_2(9, 6) \le 6/(6 - 4.5) = 4$. Các từ $00000000$, $11111000$, $00011111$ và $11100111$ có các khoảng cách 5, 5, 6, 6, 5 và 5. Vậy $A_2(8, 5) = 4$.
:::

::: solution exr:cbd-exact-distance
Cho $C$ có $A_q(n, d) \ge q \ge 2$ từ với mọi khoảng cách ít nhất là $d$, và gọi $e$ là khoảng cách tối thiểu của nó. Nếu $e = d$ thì ta đã xong. Nếu $e > d$, lấy các từ mã $c$ và $c'$ cách nhau $e$. Tại một vị trí mà chúng khác nhau, đổi chữ cái của $c$ thành chữ cái của $c'$. Bây giờ khoảng cách từ $c$ đến $c'$ là $e - 1$, và mọi khoảng cách khác từ $c$ giảm nhiều nhất 1. Vậy mọi khoảng cách đều ít nhất là $e - 1 \ge d$. Mã mới có cùng kích thước và khoảng cách tối thiểu $e - 1$. Sau $e - d$ bước, khoảng cách tối thiểu bằng $d$.
:::

::: solution exr:cbd-singleton
Áp dụng phần thứ nhất của bổ đề $d - 1$ lần. Ta được $A_q(n, d) \le A_q(n - d + 1, 1) = q^{n - d + 1}$.

Cho $C$ là một mã tuyến tính $[n, k, d]_q$ với $1 \le k \le n - 1$. Ma trận kiểm tra của nó có $n - k$ hàng, nên $n - k + 1$ cột bất kỳ đều phụ thuộc. Theo @thm:lcod-columns, $d \le n - k + 1$. Với $k = n$, ta có $d = 1$.
:::

::: solution exr:cbd-hamming
Các quả cầu bán kính $t$ quanh $M$ từ mã đôi một rời nhau, nên hợp của chúng có $M \, V_q(n, t)$ từ. Số này bằng $q^n$ khi và chỉ khi mọi từ đều nằm trong một quả cầu, và khi đó nó chỉ nằm trong một quả cầu.

Cho $C$ là một mã như vậy với $M \ge 2$, và cho $c$ là một từ mã. Một từ mã khác có khoảng cách ít nhất $2t + 1$ đến $c$, nên $n \ge 2t + 1$. Chọn một từ $y$ có khoảng cách $t + 1$ đến $c$. Nó nằm trong quả cầu của một từ mã $c' \ne c$. Vậy $d(c, c') \le (t + 1) + t = 2t + 1$, và khoảng cách tối thiểu là $2t + 1$.
:::

::: solution exr:cbd-mds-dual
Cho $C$ là mã MDS, và cho $x \in C^{\perp}$ khác không với $\operatorname{wt}(x) \le k$. Chọn một tập $S$ gồm $k$ vị trí chứa giá của $x$. Theo @prop:cbd-mds-columns, $S$ là một tập thông tin. Vậy với một vị trí $i$ mà $x_i \ne 0$, có một từ mã $c$ với $c_i = 1$ và $c_j = 0$ với các $j \in S$ còn lại. Khi đó $x \cdot c = x_i \ne 0$, mâu thuẫn. Vậy $C^{\perp}$ có khoảng cách tối thiểu ít nhất $k + 1$. Số chiều của nó là $n - k$, nên cận Singleton cho nhiều nhất $k + 1$, và $C^{\perp}$ là mã MDS. Chiều ngược lại suy ra từ $(C^{\perp})^{\perp} = C$.
:::

::: solution exr:cbd-binary-mds
Ba từ nhị phân độ dài $d + 1$ có tổng các khoảng cách nhiều nhất là $2(d + 1)$, vì mỗi tọa độ tách 0 hoặc 2 trong ba cặp. Nếu mọi khoảng cách đều ít nhất là $d$ thì $3d \le 2d + 2$, điều này sai khi $d \ge 3$. Vậy $A_2(d + 1, d) = 2$. Áp dụng phần thứ hai của @lem:cbd-change-length $n - d - 1$ lần, ta được $A_2(n, d) \le 2^{n - d - 1} \cdot 2 = 2^{n - d}$.
:::

::: solution exr:cbd-plotkin-even
Cho $C$ có $M$ từ. Với $M \le 2$, khẳng định đúng, vì $d \le n$ cho $d/(2d - n) \ge 1$. Cho $M \ge 3$. Một cột có $m$ chữ số 1 tách $m(M - m)$ cặp. Số này nhiều nhất là $M^2/4$, và nhiều nhất là $(M^2 - 1)/4$ khi $M$ lẻ. Tổng các khoảng cách trên $M(M - 1)/2$ cặp ít nhất là $dM(M - 1)/2$.

Nếu $M$ chẵn thì $dM(M - 1)/2 \le nM^2/4$, nên $M(2d - n) \le 2d$ và $M/2 \le d/(2d - n)$. Vì $M/2$ là số nguyên nên ta có thể làm tròn xuống. Nếu $M$ lẻ thì $dM(M - 1)/2 \le n(M - 1)(M + 1)/4$. Vậy $2dM \le n(M + 1)$, điều này tương đương với $(M + 1)(2d - n) \le 2d$. Số nguyên $(M + 1)/2$ không vượt quá $d/(2d - n)$, và $M < M + 1 \le 2 \lfloor d/(2d - n) \rfloor$.

Với $(7, 5)$, cận là $2 \lfloor 5/3 \rfloor = 2$, và với $(8, 6)$, cận là $2 \lfloor 6/4 \rfloor = 2$. Luôn có hai từ như vậy, nên cả hai giá trị đều bằng 2.
:::

::: solution exr:cbd-clique
Các cận được làm tròn xuống. Với $n = 6$ và $n = 7$, ta có $d \le n/2$, và cận Plotkin không áp dụng được.

| $n$ | $A_2(n, 3)$ | Singleton | Hamming | Plotkin |
|:--|:--|:--|:--|:--|
| 3 | 2 | 2 | 2 | 2 |
| 4 | 2 | 4 | 3 | 3 |
| 5 | 4 | 8 | 5 | 6 |
| 6 | 8 | 16 | 9 | |
| 7 | 16 | 32 | 16 | |

Bây giờ $A_2(n, 3) = A_2(n + 1, 4)$. Với $n + 1 = 4, 5, 6, 7$, bài tập cho $2 \lfloor 4/(8 - n - 1) \rfloor = 2, 2, 4, 8$. Với $n + 1 = 8 = 2d$, mệnh đề cho $4d = 16$.
:::

::: solution exr:cbd-lean-singleton
```lean
import Mathlib.InformationTheory.Hamming
import Mathlib.Data.Fintype.CardEmbedding
import Mathlib.Data.Fintype.BigOperators

theorem singleton_bound {q n d : ℕ} (hd : 1 ≤ d) (hdn : d ≤ n)
    (C : Finset (Fin n → Fin q))
    (hC : ∀ x ∈ C, ∀ y ∈ C, x ≠ y → d ≤ hammingDist x y) :
    C.card ≤ q ^ (n - d + 1) := by
  let f : C → (Fin (n - d + 1) → Fin q) :=
    fun x i => x.1 (Fin.castLE (by omega) i)
  have hf : Function.Injective f := by
    intro x y hxy
    by_contra hne
    have hdist := hC x.1 x.2 y.1 y.2 (fun h => hne (Subtype.ext h))
    have hsub : (Finset.univ.filter fun i => x.1 i ≠ y.1 i) ⊆
        Finset.univ.filter fun i : Fin n => n - d + 1 ≤ i.1 := by
      intro i hi
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hi ⊢
      by_contra hlt
      exact hi (congrFun hxy ⟨i.1, by omega⟩)
    have hcard : (Finset.univ.filter fun i : Fin n => n - d + 1 ≤ i.1).card ≤ d - 1 := by
      rw [← Finset.card_map Fin.valEmbedding]
      calc _ ≤ (Finset.Ico (n - d + 1) n).card := by
            apply Finset.card_le_card
            intro j hj
            simp only [Finset.mem_map, Finset.mem_filter, Finset.mem_univ, true_and] at hj
            obtain ⟨i, hi, rfl⟩ := hj
            simp [Finset.mem_Ico, hi, i.2]
        _ = d - 1 := by simp; omega
    have := Finset.card_le_card hsub
    unfold hammingDist at hdist
    omega
  simpa using Fintype.card_le_of_injective f hf
```
Nếu hai từ mã có cùng ảnh thì chúng chỉ khác nhau tại các vị trí $i \ge n - d + 1$. Có $d - 1$ vị trí như vậy, điều này mâu thuẫn với `hdist`. Phần số học được giao cho `omega`.
:::

::: solution exr:cbd-plotkin
Trong chứng minh của @thm:cbd-plotkin, ta có $M(M - 1) d \le S \le \theta n M^2$. Giả thiết nói rằng $M(d - \theta n) = d$, nên $M(M - 1) d = \theta n M^2$, và cả hai bất đẳng thức đều là đẳng thức. Tổng $S$ có $M(M - 1)$ số hạng, mỗi số hạng ít nhất là $d$, nên mọi số hạng đều bằng $d$. Tại mỗi tọa độ, số cặp có thứ tự khác nhau phải bằng $\theta M^2$, nên $\sum_a (m_a - M/q)^2 = 0$. Điều này có nghĩa là $m_a = M/q$ với mọi chữ cái $a$.
:::

::: solution exr:cbd-varshamov
Áp dụng @thm:cbd-varshamov cho độ dài $n - 1$ và khoảng cách $d - 1$. Ở đây $1 \le k \le (n - 1) - 1$ và $2 \le d - 1 \le n - 1$, và điều kiện chính là điều kiện đã cho. Ta được một mã $[n - 1, k]$ với khoảng cách tối thiểu ít nhất $d - 1$. Thêm một bit làm cho mỗi trọng số chẵn. Mã mới tuyến tính và có số chiều $k$. Các trọng số khác không của nó chẵn và ít nhất là $d - 1$, một số lẻ, nên chúng ít nhất là $d$.

Như trong @eq:cbd-ball-split, $V_2(n - 1, d - 2) = V_2(n - 2, d - 2) + V_2(n - 2, d - 3) \ge 2 V_2(n - 2, d - 3)$. Vậy $V_2(n - 1, d - 2) < 2^{n - k}$ kéo theo điều kiện mới. Với $n = 8$ và $k = d = 4$, điều kiện cũ là $V_2(7, 2) = 29 < 16$, và điều này sai. Điều kiện mới là $V_2(6, 1) = 7 < 8$, và điều này đúng. Vậy có một mã $[8, 4, 4]$.
:::

::: solution exr:cbd-random-linear
Với $m \ne 0$ cố định, từ $mG$ có phân phối đều trên $\mathbb{F}_q^n$, nên biến cố $\operatorname{wt}(mG) < d_0$ có xác suất $V_q(n, d_0 - 1)/q^n$. Có $q^k - 1$ từ $m \ne 0$. Vậy xác suất cần xét nhiều nhất là $(q^k - 1) V_q(n, d_0 - 1)/q^n$. Nếu số này nhỏ hơn 1 thì có một $G$ với $\operatorname{wt}(mG) \ge d_0 \ge 1$ với mọi $m \ne 0$. Các hàng của nó độc lập, nên nó sinh ra một mã $[n, k]_q$ với khoảng cách tối thiểu ít nhất $d_0$.

Viết $V = V_q(n, d_0 - 1)$. Nếu $(q^k - 1) V < q^n$ thì $(q^k - 1)(V - 1) < q^n - (q^k - 1) \le q^n - 1$. Vậy điều kiện ở đây kéo theo điều kiện của mệnh đề. Đây là điều kiện mạnh hơn, và mệnh đề cho kết quả tốt hơn một chút.
:::

::: solution exr:cbd-asymptotic
Điều kiện về $q$ nói rằng $\delta < \theta$. Theo định nghĩa, $h_q(\delta) = \delta \log_q (q - 1) + h(\delta)/\log_2 q$. Ở đây $\log_q (q - 1) \le 1$ và $h(\delta) \le 1$, nên $h_q(\delta) \le \delta + 1/\log_2 q$. Bây giờ @thm:cbd-asymptotic cho mọi phần của @eq:cbd-large-q. Vì $1/\log_2 q \to 0$ nên giới hạn là $1 - \delta$.

Cho $\delta > \theta$ và $d = \lceil \delta n \rceil$. Hàm $x/(x - \theta n)$ giảm khi $x > \theta n$, nên cận Plotkin cho $A_q(n, d) \le \delta/(\delta - \theta)$. Cận này không phụ thuộc vào $n$, nên $\alpha_q(\delta) = 0$. Với $\delta = \theta$ và mọi $\delta' < \theta$, ta có $\alpha_q(\theta) \le \alpha_q(\delta') \le 1 - \delta'/\theta$, vì $A_q(n, d)$ không tăng theo $d$. Cho $\delta' \to \theta$.
:::

::: solution exr:cbd-singleton-paper
1. Xóa $n - k = d - 1$ vị trí còn lại. Như trong chứng minh của @thm:cbd-singleton, $q^k$ từ mã vẫn đôi một khác nhau, và chỉ có $q^k$ từ độ dài $k$.
2. Cho $k = 2$ và cố định một từ mã $c$. Theo phần 1, mỗi chữ cái xuất hiện tại một vị trí cho trước trong đúng $q$ từ mã. Vậy với mỗi vị trí $i$, có $q - 1$ từ mã khác trùng với $c$ tại $i$. Vì $d = n - 1$, không từ mã nào khác $c$ trùng với $c$ tại hai vị trí, nên $n$ tập này đôi một rời nhau. Điều này cho $n(q - 1) \le q^2 - 1$ và $n \le q + 1$. Cho $k \ge 3$. Theo phần 1, số từ mã có một chữ cái cuối cố định là $q^{k-1}$. Bỏ chữ cái này đi, chúng tạo thành một mã độ dài $n - 1$ với các khoảng cách ít nhất $d = (n - 1) - (k - 1) + 1$, và mã này lại đạt cận Singleton. Sau $k - 2$ bước, ta có $k = 2$ và độ dài $n - k + 2 \le q + 1$.
3. Cho $T$ là một tập $d$ vị trí, và cho $i \in T$. Phần bù của $T$ có $k - 1$ vị trí, và cùng với $i$ nó là một tập thông tin. Vậy có đúng $q$ từ mã bằng không ở ngoài $T$, mỗi từ ứng với một chữ cái tại $i$. Trong số đó, $q - 1$ từ khác không có trọng số ít nhất $d$, nên giá của chúng là $T$. Có $\binom{n}{d}$ tập $T$, và mỗi từ trọng số $d$ thuộc về một trong các tập đó. Tetracode có $\binom{4}{3} \cdot 2 = 8$ từ trọng số 3, và đây là tất cả các từ khác không của nó.
:::
