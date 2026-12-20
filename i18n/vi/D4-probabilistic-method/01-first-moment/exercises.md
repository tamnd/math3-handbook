---
title: Bài tập
source: content/D4-probabilistic-method/01-first-moment/exercises.md
source_hash: "0c716118"
translator: agent
reviewed_by: ""
---

::: exercise exr:fmm-triangles-k6 {level=1}
Tô 15 cạnh của $K_6$ màu đỏ hoặc xanh bằng các đồng xu cân đối. Hãy tìm kỳ vọng của số tam giác đơn sắc. Kỳ vọng này có chứng minh được rằng mọi phép tô màu của $K_6$ đều có một tam giác đơn sắc không?
:::

::: exercise exr:fmm-three-players {level=1}
Trong một giải đấu ngẫu nhiên trên $n$ đấu thủ, hãy tìm xác suất để một tập cố định gồm 3 đấu thủ không có người thắng chung. Với $n = 19$, hãy tìm kỳ vọng của số tập 3 phần tử không có người thắng chung. Giải đấu $Q_{19}$ có tính chất $S_3$. Điều này nói gì về cận hợp?
:::

::: exercise exr:fmm-count-ksets {level=1}
Chứng minh rằng một tập $n$ phần tử có $\binom{n}{k}$ tập con $k$ phần tử, và $\binom{n}{k} \le n^k/k! \le (en/k)^k$. Hãy tính cả hai cận với $n = 21$ và $k = 2$.
:::

::: exercise exr:fmm-ramsey-ten {level=1}
Hãy tính cận của @prop:fmm-ramsey-sharper với $k = 10$, và so sánh nó với cận $2^{k/2}$ của @thm:erdos-lower-bound.
:::

::: exercise exr:fmm-size-sk {level=2}
Cho $T$ là một giải đấu trên $n$ đấu thủ có tính chất $S_k$, $k \ge 2$. Chọn một đấu thủ $v$ bị nhiều nhất $(n-1)/2$ đấu thủ thắng, và gọi $W$ là tập các đấu thủ thắng $v$. Chứng minh rằng giải đấu trên $W$ có tính chất $S_{k-1}$. Từ đó suy ra một giải đấu có $S_k$ có ít nhất $2^{k+1} - 1$ đấu thủ.
:::

::: exercise exr:fmm-r-colors {level=2}
Cho $r \ge 2$. Chứng minh rằng mọi siêu đồ thị $k$-đều có ít hơn $r^{k-1}$ cạnh đều có một cách tô các điểm của nó bằng $r$ màu mà không có cạnh đơn sắc nào. Điều này mở rộng @thm:fmm-property-b-lower.
:::

::: exercise exr:fmm-m-k-strict {level=2}
Chứng minh rằng $m(k) \ge 2^{k-1} + 1$ với $k \ge 2$. *Gợi ý:* nếu $|E| = 2^{k-1}$, kỳ vọng của số cạnh đơn sắc là 1; hãy xét phép tô màu mà mọi điểm đều màu đỏ.
:::

::: exercise exr:fmm-cyclic-triangles {level=2}
Một tam giác vòng của một giải đấu là một tập 3 đấu thủ trong đó mỗi đấu thủ thắng một trong hai đấu thủ còn lại. Dùng phương pháp của @prop:fmm-szele để chứng minh rằng có một giải đấu trên $n$ đấu thủ có ít nhất $\binom{n}{3}/4$ tam giác vòng.
:::

::: exercise exr:fmm-bipartite-half {level=2}
Chứng minh rằng mọi đồ thị có $m$ cạnh đều có một đồ thị con hai phía có ít nhất $m/2$ cạnh. So sánh chứng minh của bạn với @prop:large-cut.
:::

::: exercise exr:fmm-sum-free-real {level=2}
Hãy cho một chứng minh thứ hai cho một phiên bản của @thm:fmm-sum-free bằng một số thực ngẫu nhiên. Chọn $\alpha$ ngẫu nhiên đều trong $[0, 1)$, và giữ lại các $b \in B$ mà phần lẻ của $\alpha b$ nằm trong khoảng mở $(1/3, 2/3)$. Chứng minh rằng có một $\alpha$ cho một tập con không chứa tổng có ít nhất $n/3$ phần tử.
:::

::: exercise exr:fmm-property-b-best-v {level=3}
Làm lại chứng minh của @thm:fmm-property-b-upper với một số điểm tùy ý $v \ge 2k$, chẵn hoặc lẻ. Chứng minh rằng $m(k) \le \lfloor v \ln 2/p_v \rfloor + 1$, trong đó $p_v$ là giá trị nhỏ nhất của $\big(\binom{a}{k} + \binom{v-a}{k}\big)/\binom{v}{k}$ trên $0 \le a \le v$. Với $k = 3$, hãy tìm $v \le 12$ cho cận tốt nhất.
:::

::: exercise exr:fmm-critical-graphs {level=3}
Một phủ đỉnh của một đồ thị là một tập đỉnh gặp mọi cạnh. Cho $G$ là một đồ thị mà phủ đỉnh nhỏ nhất có $b + 1$ đỉnh, sao cho bỏ đi bất kỳ cạnh nào cũng để lại một đồ thị có một phủ đỉnh gồm $b$ đỉnh. Dùng @thm:fmm-set-pairs để chứng minh rằng $G$ có nhiều nhất $\binom{b+2}{2}$ cạnh, và tìm một đồ thị mà cận này là chặt.
:::

::: exercise exr:fmm-multipartite {level=3}
Cho $r \ge 2$, và gọi $K_{r \times n}$ là đồ thị $r$-phần đầy đủ có $n$ đỉnh trong mỗi phần. Chứng minh rằng $K_{r \times n}$ là $k$-chọn được khi $r n (1 - 1/r)^k < 1$. Điều này cho gì với $r = 2$?
:::

::: exercise exr:fmm-transitive {level=3}
Chứng minh rằng với mọi $n \ge 2$, có một giải đấu trên $n$ đấu thủ không có giải đấu con bắc cầu nào trên nhiều hơn $2 \log_2 n + 1$ đấu thủ. So sánh với điều sau: mọi giải đấu trên $n$ đấu thủ đều có một giải đấu con bắc cầu trên $\lfloor \log_2 n \rfloor + 1$ đấu thủ.
:::

::: exercise exr:fmm-tournament-constant {level=4}
Hãy làm mạnh phần thứ hai của @thm:fmm-erdos-tournament. Chứng minh rằng với mọi $\varepsilon > 0$ có $k_0$ sao cho với $k \ge k_0$, mọi $n \ge (1 + \varepsilon) (\ln 2) k^2 2^k$ đều thỏa mãn @eq:fmm-tournament-bound. (Nguồn: [@erdos1963].)
:::

::: exercise exr:fmm-local-coloring {level=4}
Cho $H$ là một siêu đồ thị $k$-đều trong đó mỗi cạnh gặp nhiều nhất $d$ cạnh khác, với $e (d + 1) 2^{1-k} \le 1$. Chứng minh rằng $H$ có tính chất B, dù $H$ có thể có số cạnh lớn hơn $2^{k-1}$ rất nhiều. (Nguồn: [@erdoslovasz1975].)
:::

::: exercise exr:fmm-compute-s2 {level=2 compute=true}
Dùng @alg:fmm-tournament-search để kiểm tra rằng không giải đấu nào trong $2^{15}$ giải đấu trên 6 đấu thủ có tính chất $S_2$. Sau đó kiểm tra bằng @alg:fmm-property-sk rằng giải đấu thặng dư bậc hai $Q_7$ có $S_2$ nhưng không có $S_3$, và mỗi cặp đấu thủ của nó có đúng một người thắng chung.
:::

::: exercise exr:fmm-lean-union {level=2 lean=true}
Trong Mathlib, `MeasureTheory.measure_biUnion_finset_le` nói rằng độ đo của một hợp hữu hạn không vượt quá tổng các độ đo. Hãy dùng nó để chứng minh cận hợp ở dạng mà chương này dùng. Nếu mỗi biến cố $A_i$, $i \in s$, có độ đo nhiều nhất $q$, thì hợp của chúng có độ đo nhiều nhất $|s| \, q$.

```lean
open MeasureTheory

example {Ω ι : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (s : Finset ι) (A : ι → Set Ω)
    (q : ENNReal) (h : ∀ i ∈ s, μ (A i) ≤ q) :
    μ (⋃ i ∈ s, A i) ≤ s.card * q := by
  sorry
```
:::
