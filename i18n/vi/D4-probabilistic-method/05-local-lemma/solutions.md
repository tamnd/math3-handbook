---
title: Lời giải
source: content/D4-probabilistic-method/05-local-lemma/solutions.md
source_hash: "98d945e7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lll-opening
1. Khi không có cạnh nào, mỗi $J_i$ là $[n] \setminus \{i\}$. Nếu các biến cố độc lập toàn phần thì $\mathbb{P}(A_i \cap \bigcap_{j \in K} C_j) = \mathbb{P}(A_i) \prod_{j \in K} \mathbb{P}(C_j) = \mathbb{P}(A_i) \, \mathbb{P}(\bigcap_{j \in K} C_j)$ theo @prop:cp-independent-complements. Ngược lại, nếu mỗi $A_i$ độc lập toàn phần với các biến cố còn lại thì với $T = \{i_1, \dots, i_r\}$ ta có $\mathbb{P}(\bigcap_{j \in T} A_j) = \mathbb{P}(A_{i_1}) \, \mathbb{P}(\bigcap_{j \in T \setminus \{i_1\}} A_j)$, và quy nạp theo $r$ cho ta tích.
2. $A_1$ ứng với hàng trên. Nó có chung điểm với hai cột và đường chéo, và không có chung điểm với hàng nào khác. Vậy $A_1$ độc lập toàn phần với $\{A_2, A_6\}$.
3. Bốn cạnh phủ 8 điểm trên biên, và hai cạnh liên tiếp có chung một góc. Vậy cả bốn cạnh đều đơn sắc khi và chỉ khi 8 điểm có cùng một màu, với xác suất $2 \cdot 2^{-8} = 2^{-7}$. Tích bằng $(1/4)^4 = 2^{-8}$, bằng một nửa xác suất đó. Các biến cố không độc lập toàn phần.
:::

::: answer chk:lll-statement
1. Cận hợp cần $100/40 < 1$, mà $100/40 = 2.5$, nên nó không dùng được. @cor:lll-symmetric cần $e \cdot (1/40) \cdot 9 \le 1$, và $9e/40 \approx 0.61$, nên nó áp dụng được.
2. Trong chứng minh (b), ta chia cho các thừa số $1 - x_j$, nên chúng phải dương. Cũng các thừa số đó cho $\mathbb{P}(C_S) > 0$ trong (a), để các xác suất có điều kiện trong (b) được xác định. Dòng cuối dùng điều này cho bất đẳng thức ngặt trong @eq:lll-product.
3. Khi đó $\mathbb{P}(A \cup B) = 0.6$, nên $\mathbb{P}(A \cap B) = 0$. Lấy 10 điểm đồng khả năng, $A = \{1, 2, 3\}$ và $B = \{4, 5, 6\}$. Với các trọng số bằng nhau $x$, điều kiện là $0.3 \le x (1 - x)$, nhưng $x (1 - x) \le 1/4$. Vậy @thm:lll-general không cho gì, dù $\mathbb{P}(A^c \cap B^c) = 0.4$.
:::

::: answer chk:lll-property-b
1. $e(d + 1) \le 32$ nghĩa là $d + 1 \le 11.77$, nên $d \le 10$.
2. Mệnh đề tuyển bị vi phạm khi mỗi literal trong $k$ literal của nó đều sai. Mỗi literal sai với xác suất $1/2$, và $k$ biến khác nhau, nên các biến cố này độc lập. Một mệnh đề tuyển chứa $x_1$ và $\neg x_1$ thì luôn đúng, nên có thể bỏ nó đi.
3. Cận hợp cần ít hơn $2^{4} = 16$ cạnh, nên @thm:fmm-property-b-lower không áp dụng được. @thm:lll-property-b cần $e \cdot 5 \approx 13.6 \le 16$, nên nó áp dụng được.
:::

::: answer chk:lll-ramsey
1. Với $k = 4$ và $n \ge 4$, ta có $\binom{n}{2} \ge 6$, nên vế trái của @eq:lll-ramsey ít nhất là $e \cdot 37 \cdot 2^{-5} \approx 3.1 > 1$.
2. Có $N = \binom{n}{k}$ biến cố $B_S$, và mỗi biến cố kề với gần như tất cả chúng. Thừa số $(1 - z)^N$ gần với $e^{-zN}$, nên nó chỉ không gần 0 khi $z$ có cỡ $1/N$ hoặc nhỏ hơn. Các biến cố $B_S$ hiếm đến mức trọng số nhỏ này vẫn đủ.
3. Một cấp số có công sai $r$ có $n - (k - 1) r$ cách chọn số hạng đầu. Với $R = \lfloor (n - 1)/(k - 1) \rfloor$, số cấp số là $f(R) = R n - (k - 1) R (R + 1)/2$. Xem như một hàm của $R$ thực, $f$ đạt giá trị lớn nhất tại $R = n/(k - 1) - 1/2$, và giá trị lớn nhất là $(n - (k - 1)/2)^2/(2(k - 1)) = n^2/(2(k - 1)) - n/2 + (k - 1)/8$. Với $n > (k - 1)/4$, giá trị này nhỏ hơn $n^2/(2(k - 1))$. Vậy số trung bình các cấp số đơn sắc nhỏ hơn $n^2 2^{1 - k}/(2(k - 1)) = n^2/((k - 1) 2^k)$. Với $n = \lfloor \sqrt{(k - 1) 2^k} \rfloor$, số này nhỏ hơn 1, nên có một cách tô $[n]$ không có cấp số đơn sắc nào, và $W(k) > n$. Vì $W(k)$ là số nguyên nên $W(k) > \sqrt{(k - 1) 2^k}$.
:::

::: answer chk:lll-colorings
1. $|L(v)| \ge 6e \approx 16.3$, nên các danh sách 17 màu là đủ.
2. Xóa cung không làm tăng các bậc vào, và có thể làm cho mỗi bậc ra đúng bằng $\delta$. Một chu trình trong đồ thị nhỏ hơn là một chu trình của $D$.
3. Cả hai biến cố đều phụ thuộc vào màu của $u$. Nếu $\delta = 1$, $N^+(v) = \{u\}$ và $N^+(u) = \{v\}$ thì $A_v$ và $A_u$ là cùng một biến cố “$u$ và $v$ cùng màu”, với xác suất $1/2$, và $\mathbb{P}(A_v \cap A_u) = 1/2 \ne 1/4$.
:::

::: answer chk:lll-moser-tardos
1. Với $x_i = 1/21$, cận @eq:lll-moser-tardos là trung bình $5000 \cdot (1/21)/(20/21) = 5000/20 = 250$ lần lấy mẫu lại.
2. $A_4$ gần gốc $A_3$, nên bước 7 trở thành một con của gốc ở độ sâu 1. Phần còn lại của cây cũng thay đổi: bước 4 giờ nằm bên dưới đỉnh mới này, ở độ sâu 2.
3. Hai nhãn bằng nhau thì gần nhau, vì $i \in \Gamma(i) \cup \{i\}$. Theo sự kiện 2, các đỉnh cùng độ sâu có nhãn không gần nhau.
:::

::: answer chk:lll-beyond
1. Một biến cố ứng với hai ô không độc lập toàn phần với các biến cố ở xa nó, nên một đồ thị phụ thuộc của các biến cố phải nối hai biến cố bất kỳ. Bậc của nó quá lớn.
2. Có: $(100 - 1)/(4e) \approx 9.1 \ge 9$.
3. Các giá trị $\pi(1), \dots, \pi(n)$ của một hoán vị ngẫu nhiên không phải là các biến độc lập, mà @def:lll-resampling cần các biến độc lập.
:::

## Bài tập

::: solution exr:lll-symmetric-numbers
Ở đây $e \cdot 101/2^9 \approx 0.536 \le 1$. Định lý cho phép $d + 1 \le 2^9/e \approx 188.4$, nên $d \le 187$. Với $k = 11$, $d + 1 \le 2^{10}/e \approx 376.7$, nên $d \le 375$.
:::

::: solution exr:lll-3sat-dependencies
@eq:lll-ksat đòi hỏi $e(d + 1) \le 8$, nên $d + 1 \le 2.94$ và $d \le 1$. Nếu mỗi mệnh đề tuyển có chung biến với không quá một mệnh đề tuyển khác thì các mệnh đề tuyển chia thành các nhóm một hoặc hai mệnh đề tuyển, và các nhóm khác nhau không có biến chung. Với một mệnh đề tuyển, làm cho một literal của nó đúng. Với hai mệnh đề tuyển $C$ và $C'$, làm cho một literal của $C$ đúng. Việc này cố định một biến, và $C'$ có ba biến khác nhau, nên một literal của nó nằm trên một biến còn tự do; làm cho literal đó đúng. Các lựa chọn cho các nhóm khác nhau không ảnh hưởng lẫn nhau.
:::

::: solution exr:lll-union-fails
Cận hợp cần $m \, 2^{1 - k} < 1$, nhưng $m \, 2^{1 - k} \ge 1$. Với bổ đề địa phương, $e (2^{k - 3} + 1) \le 2^{k - 1}$ nghĩa là $e (1/4 + 2^{1 - k}) \le 1$, và với $k \ge 5$, vế trái không vượt quá $e (1/4 + 1/16) \approx 0.85$. Với $d = 2^{k - 2}$, ta được $e (2^{k - 2} + 1)/2^{k - 1} > e/2 > 1$.
:::

::: solution exr:lll-ramsey-numbers
Tìm kiếm trực tiếp cho $n = 96$ với $k = 10$ và $n = 7739$ với $k = 20$. @ex:lll-ramsey-twenty cho 104 và 7753. Số đếm $\binom{k}{2} \binom{n}{k - 2}$ đếm một tập có chung $i$ đỉnh với tập đã cho $\binom{i}{2}$ lần. Vậy nó lớn hơn $d$ chính xác, và $n$ lớn nhất nhỏ hơn.
:::

::: solution exr:lll-even-cycle-regular
Điều kiện là $e (\delta^2 + 1) 2^{-\delta} \le 1$. Với $\delta = 8$, vế trái là $e \cdot 65/256 \approx 0.69$. Với $\delta = 7$, nó là $e \cdot 50/128 \approx 1.06$, và với $\delta = 1, \dots, 6$, các giá trị là $2.72$, $3.40$, $3.40$, $2.89$, $2.21$ và $1.57$. Vậy $\delta$ nhỏ nhất là 8.
:::

::: solution exr:lll-erdos-lovasz-condition
Vì $d \ge 1$ nên $p \le 1/4$ và $x = 2p \le 1/2 < 1$. Mỗi $\Gamma(i)$ có không quá $d$ phần tử, nên theo bất đẳng thức Bernoulli
$$ x \prod_{j \in \Gamma(i)} (1 - x) \ge 2p (1 - 2p)^d \ge 2p (1 - 2pd) \ge 2p \cdot \frac{1}{2} = p \ge \mathbb{P}(A_i) . $$
Vậy @eq:lll-general đúng, và @thm:lll-general cho khẳng định cần chứng minh.
:::

::: solution exr:lll-property-b-degree
Mỗi đỉnh trong $k$ đỉnh của một cạnh nằm trong không quá $\Delta - 1$ cạnh khác, nên mỗi cạnh gặp không quá $k(\Delta - 1)$ cạnh khác. Áp dụng @thm:lll-property-b với $d = k (\Delta - 1)$. Với $k = 10$, điều kiện là $10 \Delta - 9 \le 512/e \approx 188.4$, nên $\Delta \le 19$.
:::

::: solution exr:lll-ksat-variable-degree
Cho mỗi biến xuất hiện trong không quá $\ell \le 2^k/(ek)$ mệnh đề tuyển. Mỗi biến trong $k$ biến của một mệnh đề tuyển nằm trong không quá $\ell - 1$ mệnh đề tuyển khác, nên $d \le k (\ell - 1)$. Khi đó $e (d + 1) \le e \, k \ell \le 2^k$, và @thm:lll-ksat áp dụng được. Với $k = 2$ và $k = 3$, cận $2^k/(ek)$ nhỏ hơn 1, nên không biến nào xuất hiện và công thức không có mệnh đề tuyển nào; nó thỏa được.
:::

::: solution exr:lll-vdw-colors
Cho $n$ là số nguyên ở vế phải, và tô $[n]$ bằng $r$ màu, một cách độc lập và đều. Một cấp số đơn sắc với xác suất $r \cdot r^{-k} = r^{1 - k}$. Phép đếm trong chứng minh của @prop:lll-van-der-waerden không phụ thuộc vào các màu, nên $d + 1 < k^2 n/(k - 1)$, và
$$ e \, r^{1 - k} (d + 1) < \frac{e k^2 n}{r^{k - 1} (k - 1)} \le 1 . $$
@cor:lll-symmetric cho một cách tô $[n]$ không có cấp số $k$ số hạng đơn sắc nào.
:::

::: solution exr:lll-sharpness
Lấy xác suất đều trên $[d + 1]$ và $A_i = \{i\}$. Đồ thị đầy đủ trên $[d + 1]$ là một đồ thị phụ thuộc của các biến cố với bậc lớn nhất $d$, và $\mathbb{P}(A_i) = 1/(d + 1)$. Luôn có một biến cố xảy ra, nhưng $p (d + 1) = 1$. Vậy điều kiện $p (d + 1) \le 1$ là không đủ.
:::

::: solution exr:lll-resample-compute
Phép kiểm thử `TestResampleScan` trong `examples/D4/locallemma/locallemma_test.go` thực hiện phép tính này. Với mỗi $m$, nó dựng một siêu đồ thị bằng `RandomHypergraph(2m, m, 8, 6, rng)` với bộ sinh `rand.NewPCG(m, 0)`. Nó chạy `ColorHypergraph` với các bộ sinh `rand.NewPCG(seed, 0)` cho các hạt giống từ 1 đến 100. Nó kiểm tra rằng $d \le 40$, để $e \cdot 2^{-7} (d + 1) \le e \cdot 41/128 \approx 0.87 \le 1$, rằng mỗi cách tô đều đúng, và rằng trung bình nằm dưới $m/d$. Kết quả như sau.

| $m$ | $d$ | trung bình | $m/128$ | $m/d$ |
| --- | --- | --- | --- | --- |
| 100 | 34 | 0.90 | 0.78 | 2.94 |
| 200 | 35 | 1.77 | 1.56 | 5.71 |
| 400 | 37 | 3.08 | 3.13 | 10.81 |
| 800 | 38 | 6.34 | 6.25 | 21.05 |
| 1600 | 40 | 13.71 | 12.50 | 40.00 |

Trung bình gần với $m/128$, số trung bình các cạnh đơn sắc lúc bắt đầu, và vào khoảng một phần ba cận. @fig:lll-resample-count dùng các số ngẫu nhiên của Python, nên các siêu đồ thị và các trung bình của nó hơi khác.
:::

::: solution exr:lll-lean-exp
Mathlib có `Real.one_sub_le_exp_neg`. Với $x = -1/d$, nó cho $1 + 1/d \le e^{1/d}$. Cả hai vế đều dương, nên lũy thừa bậc $d$ giữ thứ tự, và $(e^{1/d})^d = e$.

```lean
import Mathlib.Analysis.Complex.Exponential

open Real

example (x : ℝ) : 1 - x ≤ exp (-x) :=
  one_sub_le_exp_neg x

example (d : ℕ) (hd : 0 < d) : (1 + 1 / (d : ℝ)) ^ d ≤ exp 1 := by
  have h : 1 + 1 / (d : ℝ) ≤ exp (1 / d) := by
    simpa using one_sub_le_exp_neg (-(1 / (d : ℝ)))
  calc (1 + 1 / (d : ℝ)) ^ d ≤ exp (1 / d) ^ d := by gcongr
    _ = exp 1 := by
      rw [← exp_nat_mul]
      congr 1
      field_simp
```

Mã này đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: hint exr:lll-conditional
Cho $R = [n] \setminus T$, và viết $C_S$ như trong chứng minh của @thm:lll-general. Khi đó $\mathbb{P}(B \mid C_{[n]}) \le \mathbb{P}(B \cap C_R)/\mathbb{P}(C_{[n]}) = \mathbb{P}(B) \, \mathbb{P}(C_R)/\mathbb{P}(C_{[n]})$. Chặn dưới $\mathbb{P}(C_{[n]} \mid C_R)$ bằng quy tắc nhân và khẳng định (b) của chứng minh.
:::

::: hint exr:lll-list-coloring-resampling
Dùng các biến cố trong chứng minh của @thm:lll-list-coloring, với các danh sách được cắt còn $\ell = \lceil 2ed \rceil$ màu. Có không quá $n \ell d/2$ biến cố, và mỗi biến cố có không quá $D = 2\ell d - 2$ đỉnh kề. Với $x_i = 1/(D + 1)$, @eq:lll-moser-tardos cho trung bình không quá $(n \ell d/2)/D$ lần lấy mẫu lại, và $\ell d \ge 2$ cho $D \ge \ell d$.
:::

::: hint exr:lll-even-cycle-mod-k
Tô các đỉnh bằng $\mathbb{Z}_k$, và cho $A_v$ là biến cố không đỉnh ra kề nào của $v$ có màu $c(v) + 1$. Biến cố này có xác suất $(1 - 1/k)^\delta$, và đồ thị phụ thuộc trong chứng minh của @prop:lll-even-cycle vẫn dùng được. Nếu không $A_v$ nào xảy ra, đi theo các cung mà trên đó màu tăng thêm 1. Một chu trình của đường đi này có độ dài chia hết cho $k$.
:::

::: hint exr:lll-witness-path
Không có biến cố nào khác, nên $\tau(t)$ là một đường đi gồm $t$ đỉnh mang nhãn $A$. Mỗi lần lấy mẫu lại rút các giá trị mới, nên số lần lấy mẫu lại $N$ có $\mathbb{P}(N \ge r) = p^r$, và $\mathbb{E} N = p/(1 - p)$. Với $x = p$, điều kiện @eq:lll-general đúng, và cận $x/(1 - x)$ trùng với giá trị này. Với hai biến cố trên các biến rời nhau, các lần lấy mẫu lại của biến cố này không làm thay đổi biến cố kia, và cận lại chính xác.
:::

::: hint exr:lll-erdos-lovasz-paper
Dạng của @exr:lll-erdos-lovasz-condition, $4 p d \le 1$, với $p = 2^{1 - k}$ cho $d \le 2^{k - 3}$. @thm:lll-property-b cho phép $d \le 2^{k - 1}/e - 1$, lớn hơn một thừa số gần $4/e$.
:::

::: hint exr:lll-moser-tardos-paper
Các chứng minh của @lem:lll-witness-tree và @thm:lll-moser-tardos không dùng quy tắc chọn, chỉ dùng việc nó không nhìn vào các lần rút trong tương lai. Ở dạng song song, mỗi vòng lấy mẫu lại một tập cực đại các biến cố đang xảy ra, không có hai biến cố nào gần nhau. Chứng minh rằng một biến cố được lấy mẫu lại ở vòng $t$ có một cây chứng kiến độ sâu ít nhất $t - 1$. Khi đó một điều kiện có chút dư làm cho các cây có độ sâu lớn khó xuất hiện.
:::
