---
title: "Bài tập"
source: content/D13-posets-lattices-matroids/01-chains-and-antichains/exercises.md
source_hash: "5c7e9605"
translator: agent
reviewed_by: ""
---

::: exercise exr:dlw-divisors-36 {level=1}
Sắp thứ tự chín ước của $36$ theo quan hệ chia hết. Tìm độ rộng và chiều cao. Nêu một phân hoạch thành $w$ xích, một phản xích có $w$ phần tử và các tầng.
:::

::: exercise exr:dlw-subsets-three {level=1}
Tìm độ rộng và chiều cao của dàn Boole $B_3$ gồm các tập con của $\{1, 2, 3\}$. Nêu một phủ bằng ba xích.
:::

::: exercise exr:dlw-ten-elements {level=1}
Chỉ ra rằng mỗi tập sắp thứ tự có mười phần tử có một xích với bốn phần tử hoặc một phản xích với bốn phần tử. Cho một ví dụ về tập sắp thứ tự có chín phần tử không có xích nào và cũng không có phản xích nào như vậy.
:::

::: exercise exr:dlw-minimal {level=1}
Chỉ ra rằng, trong một tập sắp thứ tự hữu hạn, các phần tử không phủ phần tử nào lập thành một phản xích. Điều tương tự có đúng cho các phần tử không bị phần tử nào phủ không?
:::

::: exercise exr:dlw-two-level-partitions {level=1}
Tính các tầng của các số từ 1 đến 10 cho thứ tự đảo ngược, như trong @sec:dlw-mirsky. Chỉ ra rằng phân hoạch thành phản xích này khác với @eq:dlw-four-antichains. Chỉ ra rằng, với mỗi tập sắp thứ tự hữu hạn, hai phân hoạch có cùng số thành viên.
:::

::: exercise exr:dlw-one-to-2n {level=2}
Cho $n \ge 1$. Chỉ ra rằng các số $1, 2, \dots, 2n$ với quan hệ chia hết có độ rộng $n$. Dùng các số $n + 1, \dots, 2n$ và, với mỗi số lẻ $m \le 2n$, xích $m, 2m, 4m, \dots$.
:::

::: exercise exr:dlw-infinite-width {level=2}
Nêu một ví dụ về tập sắp thứ tự vô hạn trong đó mỗi phản xích đều hữu hạn, nhưng tập đó không phải là hợp của hữu hạn xích. Sau đó cho $P$ là một tập sắp thứ tự đếm được trong đó không phản xích nào có nhiều hơn $w$ phần tử. Chỉ ra rằng $P$ là hợp của nhiều nhất $w$ xích.
:::

::: exercise exr:dlw-product {level=2}
Cho $a, b \ge 1$, và sắp thứ tự các cặp $(i, j)$ với $1 \le i \le a$ và $1 \le j \le b$ bằng cách đặt $(i, j) \le (i', j')$ khi $i \le i'$ và $j \le j'$. Chỉ ra rằng độ rộng là $\min(a, b)$ và chiều cao là $a + b - 1$.
:::

::: exercise exr:dlw-hall {level=2}
Suy ra định lý Hall (@thm:hall) từ định lý Dilworth. Cho $G$ là một đồ thị hai phía với hai phía $X$ và $Y$, và $\lvert N(S) \rvert \ge \lvert S \rvert$ với mỗi $S \subseteq X$. Dùng tập sắp thứ tự của @prop:dlw-konig, và trước hết chỉ ra rằng độ rộng của nó là $\lvert Y \rvert$.
:::

::: exercise exr:dlw-two-chains {level=2}
Cho $P$ là hợp rời của một xích có $a$ phần tử và một xích có $b$ phần tử, với $a, b \ge 1$. Chỉ ra rằng $P$ có đúng $ab$ phản xích cực đại, và rằng $\mathfrak{A}(P)$ là tích của một xích có $a$ phần tử và một xích có $b$ phần tử.
:::

::: exercise exr:dlw-hundred {level=2 compute=true}
Dùng `Divisibility`, `ChainCover` và `Height` của `examples/D13/chaincover` để tính một phủ nhỏ nhất bằng xích của các số từ 1 đến 100 với quan hệ chia hết, và một phản xích có cùng kích thước. Chương trình tìm được bao nhiêu xích, và chiều cao bằng bao nhiêu? Kiểm tra cả hai con số bằng tay nhờ @exr:dlw-one-to-2n và nhờ các lũy thừa của $2$.
:::

::: exercise exr:dlw-finite-height {level=2}
Cho $P$ là một tập sắp thứ tự, có thể vô hạn, trong đó mỗi xích có nhiều nhất $h$ phần tử. Chỉ ra rằng $P$ là hợp của $h$ phản xích. Chứng minh của @thm:dlw-mirsky dùng việc $P$ hữu hạn ở chỗ nào, và vì sao ở đây không cần dùng điều đó?
:::

::: exercise exr:dlw-six {level=3}
Tìm một tập sắp thứ tự có sáu phần tử trong đó không phủ nhỏ nhất bằng xích nào chứa một xích dài nhất. Vậy quy tắc tham lam “bỏ đi một xích dài nhất rồi lặp lại” có thể thất bại. Một chương trình không tìm được tập sắp thứ tự nào như vậy với năm phần tử trở xuống; hãy chứng minh điều này cho các tập sắp thứ tự khác rỗng có bốn phần tử trở xuống.
:::

::: exercise exr:dlw-not-a-grid {level=3}
Cho $P$ là một tập sắp thứ tự có $ab$ phần tử, chiều cao $a$ và độ rộng $b$.

1. Chỉ ra rằng mỗi phân hoạch của $P$ thành $b$ xích chỉ gồm các xích có $a$ phần tử. Cũng chỉ ra rằng mỗi phân hoạch thành $a$ phản xích chỉ gồm các phản xích có $b$ phần tử.
2. Chỉ ra rằng $P$ không nhất thiết là hợp rời của $b$ xích có $a$ phần tử. Tìm cả ba tập sắp thứ tự $P$ có thể có khi $a = b = 2$, sai khác một phép đẳng cấu.
:::

::: exercise exr:dlw-square-free {level=3}
Cho $n$ là tích của $k$ số nguyên tố khác nhau, và sắp thứ tự các ước của nó theo quan hệ chia hết.

1. Chỉ ra rằng tập sắp thứ tự này đẳng cấu với $B_k$.
2. Tìm phản xích cực đại lớn nhất và phản xích cực đại nhỏ nhất theo thứ tự $\preceq$. Dùng lập luận của @cor:dlw-sperner cho cả phản xích nhỏ nhất.
3. Chỉ ra rằng với $k$ chẵn, phản xích cực đại là duy nhất, và với $k$ lẻ, có ít nhất hai phản xích cực đại.
:::

::: exercise exr:dlw-gallai-milgram {level=4 source=diestel2025}
Bài tập này chứng minh định lý của T. Gallai và A. N. Milgram [@diestel2025, Theorem 2.5.1], và từ đó suy ra định lý Dilworth, như trong [@diestel2025, Corollary 2.5.2]. Cho $D$ là một đồ thị có hướng hữu hạn. Một *đường đi* là một đường đi có hướng, có thể chỉ có một đỉnh. Một *phủ bằng đường đi* là một tập các đường đi rời nhau cùng nhau chứa mọi đỉnh. Với một phủ bằng đường đi $\mathcal{P}$, gọi $T(\mathcal{P})$ là tập các đỉnh cuối của các đường đi của nó. Một tập đỉnh là *độc lập* nếu không có cung nào nối hai đỉnh của nó.

1. Chỉ ra rằng $D$ có một phủ bằng đường đi. Chọn một phủ bằng đường đi $\mathcal{P}$ sao cho không phủ bằng đường đi $\mathcal{P}'$ nào có $T(\mathcal{P}') \subsetneq T(\mathcal{P})$.
2. Bạn sẽ chứng minh bằng quy nạp theo số đỉnh rằng một $\mathcal{P}$ như vậy có một tập độc lập với đúng một đỉnh trên mỗi đường đi. Nếu $T(\mathcal{P})$ độc lập, bạn đã xong. Nếu không, có một cung từ $v_2$ đến $v_1$, trong đó $v_1$ là đỉnh cuối của một đường đi $P_1$ và $v_2$ là đỉnh cuối của một đường đi khác $P_2$. Chỉ ra rằng $P_1$ có nhiều hơn một đỉnh.
3. Gọi $v$ là đỉnh đứng trước $v_1$ trên $P_1$. Bỏ $v_1$ khỏi $D$ và khỏi $P_1$. Chỉ ra rằng phủ bằng đường đi mới $\mathcal{P}_0$ của $D - v_1$ có cùng tính chất của cách chọn, trong $D - v_1$. Dùng các cung $v v_1$ và $v_2 v_1$, và đường đi tầm thường $v_1$, để xử lý mỗi phủ bằng đường đi của $D - v_1$ có các đỉnh cuối lập thành một tập con thực sự của $T(\mathcal{P}_0)$.
4. Áp dụng giả thiết quy nạp cho $\mathcal{P}_0$, và chỉ ra rằng tập độc lập của nó dùng được cho $\mathcal{P}$.
5. Suy ra định lý Dilworth: áp dụng kết quả cho đồ thị có hướng trên một tập sắp thứ tự hữu hạn $P$ với một cung từ $x$ đến $y$ cho mỗi cặp $x < y$.
:::

::: exercise exr:dlw-lean-easy {level=2 lean=true}
Trong Lean, phát biểu và chứng minh nửa dễ của định lý Dilworth (@prop:dlw-easy). Một phản xích $A$, cho dưới dạng một tập hữu hạn, có số phần tử không quá số xích của một họ các xích phủ nó, trong đó họ được đánh chỉ số bởi một kiểu hữu hạn. `IsAntichain` và `IsChain` của Mathlib nhận quan hệ làm đối số thứ nhất.

```lean
example {α ι : Type*} [PartialOrder α] [Fintype ι] (A : Finset α)
    (hA : IsAntichain (· ≤ ·) (A : Set α)) (C : ι → Set α)
    (hC : ∀ i, IsChain (· ≤ ·) (C i)) (hcover : ∀ a ∈ A, ∃ i, a ∈ C i) :
    A.card ≤ Fintype.card ι := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao mỗi phủ bằng xích cho một cận trên của độ rộng, và vì sao định lý Dilworth nói rằng cận tốt nhất luôn đạt được. Dùng các số từ 1 đến 10.
- Chứng minh của định lý Mirsky chỉ cần một đoạn văn, còn chứng minh của định lý Dilworth cần một trang. Có phải một định lý khó hơn định lý kia, hay chỉ chứng minh của nó khó hơn? Hãy thảo luận và nhớ tới @sec:dlw-matchings, nơi cả hai đến từ các cặp ghép.
- Một thuật toán trả về một phủ và một phản xích có cùng kích thước thì tự chứng minh đáp số của nó. Bạn biết những thuật toán nào khác trả về một chứng chỉ như vậy?
- *Dạy lại cho người khác.* Giải thích phép quy nạp của Galvin trên bảng đen với hai trường hợp của @fig:dlw-galvin. Hỏi người nghe vì sao $a$ phải là một phần tử tối đại, và điều gì sẽ sai trong Trường hợp 1 nếu nó không như vậy.
- Dự án: Với mỗi $n \le 7$, đếm các tập sắp thứ tự có $n$ phần tử, sai khác một phép đẳng cấu, và xếp loại chúng theo độ rộng và chiều cao. Sau đó tìm các tập sắp thứ tự mà với chúng quy tắc tham lam “bỏ đi một xích dài nhất rồi lặp lại” cho một phủ nhỏ nhất bằng xích, và so sánh các số đếm.
