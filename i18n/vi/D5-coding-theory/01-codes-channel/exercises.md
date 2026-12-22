---
title: "Bài tập"
source: content/D5-coding-theory/01-codes-channel/exercises.md
source_hash: "ce6c4ad1"
translator: agent
reviewed_by: ""
---

::: exercise exr:chan-distances-five {level=1}
Cho $C = \{10110, 01101, 11000, 00011\}$. Tính sáu khoảng cách, các trọng số, $d(C)$, tốc độ và khoảng cách tương đối. $C$ sửa được bao nhiêu lỗi? Chứng minh rằng phép đếm của @ex:chan-no-six không loại trừ một mã $(5, 5, 3)$, mặc dù phép tìm kiếm của `MaxCode` không tìm thấy mã nào.
:::

::: exercise exr:chan-ball-small {level=1}
Liệt kê 8 từ của $B(0000000, 1)$ trong $\{0, 1\}^7$ và 9 từ của $B(0000, 1)$ trong $\{0, 1, 2\}^4$. Kiểm tra $V_2(7, 1) = 8$, $V_3(4, 1) = 9$ và $V_2(10, 2) = 56$ bằng @eq:chan-ball-volume. Chứng minh rằng $2^4 \cdot V_2(7, 1) = 2^7$ và $3^2 \cdot V_3(4, 1) = 3^4$.
:::

::: exercise exr:chan-six {level=1}
Một mã có khoảng cách tối thiểu 6. Nó phát hiện được bao nhiêu lỗi, và phép giải mã theo từ mã gần nhất sửa được bao nhiêu lỗi? Bộ giải mã trả về từ mã cách $y$ không quá 2 nếu có, và báo lỗi trong trường hợp ngược lại. Chứng minh rằng nó sửa được đến 2 lỗi và báo mọi kiểu gồm 3 lỗi.
:::

::: exercise exr:chan-entropy-values {level=1}
Tính $h(0.01)$, $h(0.1)$ và $h(0.25)$ đến ba chữ số, và các số $1 - h(p)$ với $p = 0.01$ và $0.1$. Chứng minh rằng $h(x) = h(1 - x)$. Tìm $p < 1/2$ với $1 - h(p) = 1/2$, đến hai chữ số.
:::

::: exercise exr:chan-metric-equality {level=2}
Cho $x, y, z \in A^n$ với một bảng chữ cái $A$ bất kỳ. Chứng minh rằng $d(x, z) = d(x, y) + d(y, z)$ khi và chỉ khi $y_i \in \{x_i, z_i\}$ với mọi $i$. Suy ra rằng đúng $2^{d(x, z)}$ từ $y$ cho dấu bằng. Với $A = \{0, 1\}$, giải thích số này bằng các đường đi ngắn nhất trong khối lập phương $Q_n$.
:::

::: exercise exr:chan-ml-qary {level=2}
Kênh $q$-phân đối xứng với xác suất lỗi $p$ giữ nguyên mỗi chữ cái với xác suất $1 - p$ và thay nó bằng mỗi chữ cái trong $q - 1$ chữ cái còn lại với xác suất $p/(q - 1)$, một cách độc lập. Tìm $\mathbb{P}(y \mid x)$ theo $d(x, y)$. Chứng minh rằng giải mã hợp lý cực đại chính là giải mã theo từ mã gần nhất khi $0 < p < 1 - 1/q$. Kênh làm gì khi $p = 1 - 1/q$?
:::

::: exercise exr:chan-correct-sharp {level=2}
Cho $C$ là một mã có khoảng cách tối thiểu $d$, và cho $c, c' \in C$ là hai từ mã với $d(c, c') = d$. Chứng minh rằng $C$ không phát hiện được $d$ lỗi. Với $2t \ge d$, tìm $y$ với $d(y, c) \le t$ sao cho $c$ không phải là từ mã duy nhất gần $y$ nhất. Vậy @thm:chan-correct-detect là chặt.
:::

::: exercise exr:chan-hamming-fail {level=2}
Tính xác suất thất bại $1 - (1 - p)^7 - 7p(1 - p)^6$ của mã Hamming với $p = 0.01$ và $p = 0.001$. Chứng minh rằng nó bằng $21 p^2 + O(p^3)$ khi $p \to 0$, giải thích số 21, và so sánh với $1 - (1 - p)^4$ cho 4 bit khi không dùng mã.
:::

::: exercise exr:chan-weight-parity {level=2}
Với $x, y \in \mathbb{F}_2^n$, gọi $x \wedge y$ là từ có chữ số 1 đúng ở những chỗ mà cả $x$ và $y$ có chữ số 1. Chứng minh rằng $\operatorname{wt}(x + y) = \operatorname{wt}(x) + \operatorname{wt}(y) - 2 \operatorname{wt}(x \wedge y)$. Suy ra rằng một mã nhị phân có mọi trọng số chẵn thì có mọi khoảng cách chẵn. Thêm vào mỗi từ của mã Hamming một bit làm cho trọng số của nó chẵn, và chứng minh rằng kết quả là một mã $(8, 16, 4)$.
:::

::: exercise exr:chan-repetition-bound {level=2}
Với $p = 0.1$, tính xác suất thất bại $P_5$ của mã lặp độ dài 5 và so sánh nó với cận của @prop:chan-repetition. Dùng máy tính, tìm số lẻ $n$ nhỏ nhất với $P_n < 10^{-6}$. Tốc độ của mã đó là bao nhiêu?
:::

::: exercise exr:chan-compute-bsc {level=2 compute=true}
Với `Simulate` trong `examples/D5/channel`, gửi $10^5$ từ dữ liệu ngẫu nhiên gồm 4 bit (hạt giống 1) qua kênh nhị phân đối xứng với $p = 0.05$, bằng mã lặp và bằng mã Hamming. So sánh các số lần thất bại với các công thức của @sec:chan-channel, tính theo độ lệch chuẩn. Làm lại với $p = 0.01$ và $p = 0.2$. Có $p < 1/2$ nào mà tại đó cách Hamming thất bại ít thường xuyên hơn không?
:::

::: exercise exr:chan-lean-triangle {level=2 lean=true}
Trong Lean 4 với Mathlib, chứng minh rằng khoảng cách Hamming trên `Fin n → ZMod 2` có tính đối xứng và thỏa mãn bất đẳng thức tam giác, bằng `hammingDist_comm` và `hammingDist_triangle`. Chứng minh rằng nó là trọng số của hiệu (`hammingDist_eq_hammingNorm`), và tính khoảng cách giữa hai từ độ dài 5 bằng `decide`.
:::

::: exercise exr:chan-ball-entropy-limit {level=3}
Cho $q \ge 2$ và $0 \le x \le 1 - 1/q$. Chứng minh rằng
$$ \lim_{n \to \infty} \frac{1}{n} \log_q V_q(n, \lfloor xn \rfloor) = h_q(x) . $$
Chứng minh thêm rằng với $1 - 1/q < x \le 1$ thì giới hạn bằng 1.
:::

::: exercise exr:chan-shannon-bec {level=3}
Cho $0 \le p < 1$ và $0 < R < 1 - p$. Chứng minh dạng của @thm:chan-shannon-bsc cho kênh xóa nhị phân với xác suất xóa $p$. Với mọi $n$ đủ lớn, tìm một mã độ dài $n$ với $2^{\lceil Rn \rceil}$ từ mã thất bại với xác suất nhỏ hơn $\varepsilon$ với mọi từ mã. Dùng bộ giải mã trả về từ mã duy nhất trùng với $y$ trên các bit đã đến nơi.
:::

::: exercise exr:chan-bec-linear {level=3}
Cho $H$ là một ma trận cỡ $r \times n$ trên $\mathbb{F}_2$, và cho $C$ là không gian null của nó, như với mã Hamming của A1. Một từ mã $c$ được gửi qua kênh xóa nhị phân, và các vị trí của một tập $E$ bị xóa. Chứng minh rằng các từ mã trùng với $y$ ngoài $E$ là nghiệm của một hệ tuyến tính với các ẩn $c_i$, $i \in E$, và hệ này có đúng một nghiệm khi và chỉ khi các cột của $H$ trong $E$ độc lập tuyến tính. Với mã Hamming, chứng minh rằng mọi 2 ký hiệu bị xóa đều được sửa, tìm một tập gồm 3 ký hiệu bị xóa không sửa được, và tìm một tập sửa được.
:::

::: exercise exr:chan-shannon-words {level=4 source=shannon1948}
Shannon [@shannon1948] phát biểu rằng một nguồn $H$ bit mỗi giây có thể được gửi qua một kênh có dung lượng $C \ge H$ bit mỗi giây với tần số lỗi nhỏ tùy ý. Ví dụ của ông gửi 1000 bit mỗi giây và cứ 100 bit thì có 1 bit sai.

1. Shannon thấy rằng kênh làm mất 81 bit mỗi giây và mang được 919 bit. Tính các số này từ $h$.
2. Tần số lỗi của ông là một trung bình trên các thông điệp. Chứng minh rằng một mã có $2^{k+1}$ từ mã và xác suất thất bại trung bình nhỏ hơn $\varepsilon/2$ chứa $2^k$ từ mã mà mỗi từ thất bại với xác suất nhỏ hơn $\varepsilon$. Vậy dạng trung bình và @thm:chan-shannon-bsc cho cùng các tốc độ.
3. Dùng @thm:chan-shannon-bsc để giải thích cách gửi một nguồn 900 bit mỗi giây qua kênh này với tần số lỗi nhỏ hơn $10^{-9}$, nếu cho phép độ trễ dài.
:::
