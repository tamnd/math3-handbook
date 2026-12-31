---
title: "Bài tập"
source: content/G27-dimension-and-continua/03-stone-cech-compactification/exercises.md
source_hash: "fc64893d"
translator: agent
reviewed_by: ""
---

::: exercise exr:stch-zero-g-delta {level=1}
Cho $f \colon X \to \mathbb{R}$ liên tục. Chỉ ra rằng $Z(f)$ là giao của các tập mở $\{ x : \lvert f(x) \rvert < \frac1n \}$, $n \ge 1$. Vậy mỗi tập không điểm là một tập $G_\delta$ đóng, và mỗi tập đối không điểm là một hợp đếm được của các tập đóng.
:::

::: exercise exr:stch-metric-zero {level=1}
Cho $(X, d)$ là một không gian mêtric và $F \subseteq X$ là một tập đóng khác rỗng. Chỉ ra rằng $x \mapsto d(x, F)$ liên tục và có tập không điểm là $F$. Suy ra rằng mỗi tập đóng của $X$ là một tập không điểm, và hai tập đóng khác rỗng rời nhau $A, B$ được tách hoàn toàn bởi $h(x) = d(x, A) / (d(x, A) + d(x, B))$.
:::

::: exercise exr:stch-compact {level=1}
Cho $X$ là một không gian Hausdorff compact. Chỉ ra rằng $(X, \mathrm{id})$ là một compact hóa Stone-Čech của $X$, và mỗi compact hóa $(K, e)$ của $X$ có $e(X) = K$.
:::

::: exercise exr:stch-n-in-r {level=1}
Chỉ ra rằng $\mathbb{N}$ nhúng C trong $\mathbb{R}$: mỗi hàm $a \colon \mathbb{N} \to \mathbb{R}$ là thu hẹp của một hàm liên tục trên $\mathbb{R}$. Suy ra rằng bao đóng của $\mathbb{N}$ trong $\beta \mathbb{R}$ là một compact hóa Stone-Čech của $\mathbb{N}$.
:::

::: exercise exr:stch-discrete-z {level=2}
Cho $X$ là một không gian rời rạc. Chỉ ra rằng mỗi tập con của $X$ là một tập không điểm, các z-siêu lọc trên $X$ chính là các siêu lọc, và $p_x$ là siêu lọc chính của $x$. Sau đó chỉ ra rằng tôpô của @thm:stch-z-construction trên $\beta_z \mathbb{N}$ là tôpô của @thm:tych-beta-n.
:::

::: exercise exr:stch-beta-q {level=2}
Cho $j \colon \mathbb{Q} \to \beta \mathbb{R}$ là thu hẹp của phép nhúng của $\mathbb{R}$. Chỉ ra rằng $(\beta \mathbb{R}, j)$ là một compact hóa của $\mathbb{Q}$ nhưng không phải là một compact hóa Stone-Čech của $\mathbb{Q}$. Hãy dùng hàm $f(q) = 0$ với $q < \sqrt{2}$ và $f(q) = 1$ với $q > \sqrt{2}$.
:::

::: exercise exr:stch-wallman-n {level=2}
Cho $\mathbb{N}$ rời rạc. Từ @def:stch-wallman, chỉ ra rằng $w \mathbb{N}$ là tập các siêu lọc trên $\mathbb{N}$, rằng $F^w = \hat{F}$, và tôpô của $w \mathbb{N}$ là tôpô của @thm:tych-beta-n.
:::

::: exercise exr:stch-countable-discrete {level=2}
1. Cho $\mathbb{N} = P_1 \cup P_2 \cup \cdots$ là một phân hoạch thành các tập vô hạn, và chọn $d_n \in \hat{P}_n \cap \mathbb{N}^*$. Chỉ ra rằng $D = \{ d_1, d_2, \dots \}$ là một không gian con rời rạc vô hạn đếm được của $\mathbb{N}^*$.
2. Cho $D = \{ d_1, d_2, \dots \} \subseteq \mathbb{N}^*$ là một không gian con rời rạc vô hạn đếm được bất kỳ, với $d_n \ne d_m$ khi $n \ne m$. Chỉ ra rằng $\overline{D}$, cùng với ánh xạ $n \mapsto d_n$, là một compact hóa Stone-Čech của $\mathbb{N}$. Trước hết, hãy tìm các tập rời nhau $B_n \in d_n$.
3. Suy ra rằng $\mathbb{N}^*$ chứa một bản sao của $\beta \mathbb{N}$.
:::

::: exercise exr:stch-independent-kappa {level=2}
Cho $\kappa$ là một bản số vô hạn. Chỉ ra rằng có một họ độc lập gồm $2^\kappa$ tập con của $\kappa$, và trên $\kappa$ có đúng $2^{2^\kappa}$ siêu lọc. Trước hết, hãy chỉ ra rằng $\kappa$ có đúng $\kappa$ tập con hữu hạn.
:::

::: exercise exr:stch-first-countable {level=2}
Chỉ ra rằng $\beta \mathbb{N}$ không đếm được thứ nhất tại bất kỳ điểm $p$ nào của $\mathbb{N}^*$. Hãy biến một cơ sở lân cận đếm được tại $p$ thành một dãy giảm các tập $\hat{A}_n$, và dựng một dãy số hội tụ về $p$.
:::

::: exercise exr:stch-patterns-compute {level=2 compute=true}
Trong examples/G27/independent, `Pairs(n)` liệt kê, với $0 \le n \le 3$, các cặp $(F, \mathcal{A})$ của Mục 3.5 với $F \subseteq \{ 0, \dots, n - 1 \}$. `Patterns(sets, pairs)` đếm số mẫu khác nhau, trong đó mẫu của một cặp là danh sách các câu trả lời cho câu hỏi “cặp đó có thuộc $X_A$ không?” với các tập $A$. `Witness(in, out)` trả về cặp $(F_0, \mathcal{A})$ trong chứng minh của @thm:stch-beta-n-size, phần 1.

1. Chạy `Pairs(n)` với $n = 0, 1, 2, 3$, và giải thích số các cặp bằng công thức $\sum_{k} \binom{n}{k} 2^{2^k}$.
2. Chạy `Patterns` với tất cả $2^n$ tập con $A$ của $\{ 0, \dots, n - 1 \}$ và các cặp của `Pairs(n)`. Chương trình tìm thấy đủ cả $2^{2^n}$ mẫu. Cặp nào cho một mẫu đã cho?
3. Tìm `Witness` với $A = \{ 0 \}$ và $B = \{ 1 \}$ ở bên trong và $C = \{ 0, 1 \}$ ở bên ngoài, và kiểm tra kết quả bằng tay.
4. Chỉ ra rằng một tập hữu hạn có một họ độc lập gồm $m$ tập thì có ít nhất $2^m$ điểm, và $2^m$ điểm là đủ. So sánh với $318$ cặp mang $8$ tập của phần 2 khi $n = 3$.
:::

::: exercise exr:stch-two-components {level=2}
Cho $\mathbb{R}^* = \beta \mathbb{R} \setminus \mathbb{R}$. Chỉ ra rằng $\mathbb{R}^*$ có đúng hai thành phần liên thông: các bao đóng của $[1, \infty)$ và của $(-\infty, -1]$ giao $\mathbb{R}^*$ theo hai bản sao rời nhau của $H^*$.
:::

::: exercise exr:stch-connected {level=3}
Cho $X$ là một không gian Tychonoff.

1. Chỉ ra rằng $\beta X$ liên thông khi và chỉ khi $X$ liên thông. Với chiều suy ra khó hơn, hãy mở rộng hàm chỉ thị của một tập vừa mở vừa đóng.
2. Chỉ ra rằng mỗi compact hóa của một không gian liên thông là liên thông.
3. Tìm một không gian không liên thông nhưng có một compact hóa liên thông. Vì sao lập luận của phần 1 không áp dụng được cho không gian đó?
:::

::: exercise exr:stch-no-g-delta {level=3}
Cho $G = U_1 \cap U_2 \cap \cdots$ là một giao khác rỗng của các tập mở của $\mathbb{N}^*$. Chỉ ra rằng $G$ chứa một tập mở khác rỗng của $\mathbb{N}^*$. Hãy chọn các tập $A_1 \supseteq A_2 \supseteq \cdots$ với $\hat{A}_n \cap \mathbb{N}^* \subseteq U_n$, và một tập vô hạn $B$ sao cho $B \setminus A_n$ hữu hạn với mỗi $n$. Suy ra rằng không có điểm nào của $\mathbb{N}^*$ là một tập $G_\delta$ của $\mathbb{N}^*$ hay của $\beta \mathbb{N}$.
:::

::: exercise exr:stch-sine-fibres {level=3}
Cho $H = [0, \infty)$, $f(t) = \sin t$, và cho $\bar{f} \colon \beta H \to [-1, 1]$ là mở rộng của $f$. Chỉ ra rằng với mỗi $r \in [-1, 1]$, tập $\bar{f}^{-1}(r) \cap H^*$ chứa một bản sao đóng của $\mathbb{N}^*$. Suy ra rằng $H^*$ là hợp của $\mathfrak{c}$ tập đóng khác rỗng đôi một rời nhau, mỗi tập có $2^{\mathfrak{c}}$ điểm.
:::

::: exercise exr:stch-extend-lean {level=2 lean=true}
Một dãy $a$ có giá trị trong $[-M, M]$ là một ánh xạ từ $\mathbb{N}$ vào một không gian Hausdorff compact, nên nó mở rộng được lên `StoneCech ℕ`. Chứng minh trong Lean rằng mở rộng đó nhận giá trị $a_n$ tại điểm $n$.

```lean
import Mathlib

example (M : ℝ) (a : ℕ → Set.Icc (-M) M) (n : ℕ) :
    stoneCechExtend (continuous_of_discreteTopology (f := a)) (stoneCechUnit n) = a n := by
  sorry
```

Hãy tìm bổ đề nói rằng `stoneCechExtend` trùng với ánh xạ đã cho trên ảnh của `stoneCechUnit`.
:::

## Cùng trao đổi

- Compact hóa một điểm thêm một điểm, còn $\beta \mathbb{N}$ thêm $2^{\mathfrak{c}}$ điểm. Hãy giải thích cho một người bạn vì sao một dãy bị chặn cần nhiều giới hạn như vậy, bằng dãy $(-1)^n$ và các chữ số nhị phân của $n$.
- *Dạy lại cho người khác.* Vẽ tám cặp của @fig:stch-independent lên bảng. Cho cả lớp thêm một tập thứ tư và tìm một cặp thuộc hai trong bốn tập và không thuộc hai tập còn lại.
