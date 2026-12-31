---
title: Lời giải
source: content/S22-statistics/11-mistakes/solutions.md
source_hash: "d7143371"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mis-graphs
1. Các độ dài được vẽ là $80 - 70 = 10$ và $90 - 70 = 20$, với tỉ số 2. Tỉ số thật là $\frac{90}{80} = 1.125$.
2. Chiều cao cho thấy tỉ số 3. Theo @prop:mis-area, diện tích cho thấy $3^2 = 9$.
3. Không, nếu trục có nhãn rõ ràng. Một đồ thị đường biểu diễn các giá trị bằng các điểm so với trục, nên nó không cần bắt đầu từ 0. Giá tăng $\frac{0.40}{2.00} = 20\%$, và người đọc có thể đọc điều này từ các nhãn.
:::

::: answer chk:mis-simpson
1. $0.8 \cdot 90\% + 0.2 \cdot 75\% = 72\% + 15\% = 87\%$, lớn hơn 82% của phòng khám Q.
2. Không. Tính chung cả hai môn, tỉ lệ của nam là một trung bình có trọng số của 70% và 70%, tức là 70%, và tỉ lệ của nữ là một trung bình có trọng số của 60% và 60%, tức là 60%. Các trọng số không thể thay đổi trung bình của các số bằng nhau.
3. $\frac{512 + 89}{825 + 108} = \frac{601}{933} \approx 64.4\%$.
:::

::: answer chk:mis-cause
1. Đau lưng thường tự đỡ trong vài ngày. Bà đến gặp thầy lang vào ngày tệ nhất, nên theo hiệu ứng hồi quy, những ngày sau nhiều khả năng vẫn sẽ tốt hơn.
2. Theo @prop:mis-regression, $\frac{5 + 3}{2} = 4$.
3. Với $t = 3$, mọi năng lực từ 1 đến 5 đều có thể có, với $\ell_1 = 3 - s$ từ $-2$ đến 2. Vì vậy nhóm có mọi năng lực với số lần như nhau, với trung bình 3, và trung bình của $\ell_2$ là 0.
:::

::: answer chk:mis-pvalue
1. Các hiệu ứng thật cho $0.8 \cdot 500 = 400$ kết quả có ý nghĩa, và các giả thuyết không đúng cho $0.05 \cdot 500 = 25$. Phần đó là $\frac{25}{425} \approx 0.059$.
2. $\frac{0.05}{50} = 0.001$.
3. Giá trị p bằng 0.01 là xác suất của các kết quả ít nhất cực đoan như các kết quả này, nếu thuốc không có tác dụng. Nó không phải là xác suất để thuốc không có tác dụng. Xác suất đó còn phụ thuộc vào việc các loại thuốc cùng loại được kiểm định thường có tác dụng đến mức nào (@prop:mis-false-share).
:::

::: answer chk:mis-percent
1. Một mức giảm 6 điểm phần trăm, và một phần trăm thay đổi $\frac{24 - 30}{30} = -20\%$.
2. $40 \cdot 1.25 = 50$ euro, rồi $50 \cdot 0.75 = 37.50$ euro.
3. Dân số phải tăng $\frac{0.2}{0.8} = 25\%$, vì $0.8 \cdot 1.25 = 1$.
:::

## Bài tập

::: solution exr:mis-bars
Các độ dài được vẽ là 2 và 6, với tỉ số 3. Tỉ số thật là $\frac{44}{40} = 1.1$.
:::

::: solution exr:mis-circle
Các diện tích có tỉ số $3^2 = 9$. Để có một tỉ số diện tích trung thực bằng 3, các bán kính phải có tỉ số $\sqrt{3} \approx 1.73$.
:::

::: solution exr:mis-points
Mức tăng là 1 điểm phần trăm, và phần trăm thay đổi là $\frac{1}{5} = 20\%$. Các tiêu đề: “Thất nghiệp tăng 1 điểm phần trăm, lên 6%” và “Thất nghiệp tăng một phần năm, từ 5% lên 6%”.
:::

::: solution exr:mis-updown
$100 \cdot 1.3 \cdot 0.7 = 91$ euro. Thay đổi tổng cộng là $-9\%$, như @cor:mis-up-down cho: $1 - 0.3^2 = 0.91$.
:::

::: solution exr:mis-library
Đó là ngụy biện post hoc (@def:mis-post-hoc): sự giảm đến sau việc mở thư viện, nhưng điều đó không cho thấy một nguyên nhân. Các lý do khác: có thêm các đội tuần tra của cảnh sát, một thay đổi trong nền kinh tế, tội phạm giảm trong thời gian dài trên cả nước, hoặc sự trở lại bình thường sau một năm có nhiều vụ trộm.
:::

::: solution exr:mis-grid
Các hiệu ứng thật: $0.5 \cdot 400 = 200$. Các giả thuyết không đúng: $0.05 \cdot 1600 = 80$. Phần đó là $\frac{80}{280} = \frac{2}{7} \approx 0.29$.
:::

::: solution exr:mis-cut
Ta cần $\frac{60 - c}{50 - c} = 3$, nên $60 - c = 150 - 3c$ và $c = 45$. Với tỉ số 6, $60 - c = 300 - 6c$ cho $c = 48$.
:::

::: solution exr:mis-berkeley
(a) $\frac{22 + 24}{373 + 341} = \frac{46}{714} \approx 6.4\%$.

(b) Nam: $\frac{825 + 560}{2691} \approx 51.5\%$. Nữ: $\frac{108 + 25}{1835} \approx 7.2\%$.

(c) Tỉ lệ chung của nam là một trung bình có trọng số với khoảng một nửa trọng số đặt vào A và B, là những khoa nhận hơn 60% số người nộp đơn. Tỉ lệ chung của nữ đặt gần như toàn bộ trọng số vào các khoa nhận khoảng 35% hoặc ít hơn.
:::

::: solution exr:mis-make
Một bảng: cách điều trị S chữa khỏi 9 trên 10 bệnh nhân ở nhóm 1 (90%) và 30 trên 90 bệnh nhân ở nhóm 2 (33.3%), nên tổng cộng là 39 trên 100. Cách điều trị T chữa khỏi 80 trên 90 ở nhóm 1 (88.9%) và 3 trên 10 ở nhóm 2 (30%), nên tổng cộng là 83 trên 100. S tốt hơn trong mỗi nhóm, còn T tốt hơn khi tính tổng cộng. Theo @prop:mis-rate-weights, S có các trọng số 0.1 và 0.9, và $0.1 \cdot 0.9 + 0.9 \cdot 0.333 = 0.39$. T có các trọng số 0.9 và 0.1, và $0.9 \cdot 0.889 + 0.1 \cdot 0.3 = 0.83$.
:::

::: solution exr:mis-top
Các điểm thứ nhất 5, 6 và 7 có 15, 10 và 5 học sinh, nên có 30 học sinh. Trung bình điểm thứ nhất của họ là $\frac{15 \cdot 5 + 10 \cdot 6 + 5 \cdot 7}{30} = \frac{170}{30} = \frac{17}{3} \approx 5.67$. Theo @prop:mis-regression, trung bình điểm thứ hai của họ là $\frac{15 \cdot 4 + 10 \cdot 4.5 + 5 \cdot 5}{30} = \frac{130}{30} = \frac{13}{3} \approx 4.33$.
:::

::: solution exr:mis-back
(a) $0.8 \cdot (1 + b) = 1$ cho $1 + b = 1.25$, một mức tăng 25%.

(b) Ta cần $(1 - a)(1 + b) = 1$, nên $1 + b = \frac{1}{1 - a}$ và $b = \frac{1}{1 - a} - 1 = \frac{a}{1 - a}$.
:::

::: solution exr:mis-fifty
(a) $1 - 0.95^{50} \approx 0.92$. (b) Mỗi kiểm định dùng mức $\frac{0.05}{50} = 0.001$, và $1 - 0.999^{50} \approx 0.049$, dưới 0.05 như @prop:mis-bonferroni nói.
:::

::: hint exr:mis-mix
So sánh cả hai tỉ lệ chung với $a q_m + (1 - a) q_s$.
:::

::: solution exr:mis-mix
Theo @prop:mis-rate-weights, P có tỉ lệ chung $a p_m + (1 - a) p_s$. Vì $p_m > q_m$ và $p_s > q_s$, tỉ lệ này lớn hơn $a q_m + (1 - a) q_s$. Tỉ lệ chung của Q là $b q_m + (1 - b) q_s = q_s + b(q_m - q_s)$. Vì $q_m - q_s \geq 0$ và $a \geq b$, ta có $q_s + a(q_m - q_s) \geq q_s + b(q_m - q_s)$, tức là $a q_m + (1 - a) q_s \geq b q_m + (1 - b) q_s$. Vì vậy tỉ lệ chung của P lớn hơn tỉ lệ chung của Q. Trong @ex:mis-clinics, các ca nhẹ khỏi bệnh thường xuyên hơn, nên một sự đảo chiều cần $a < b$: phòng khám tốt hơn trong mỗi nhóm phải chữa một phần ca nhẹ nhỏ hơn.
:::

::: hint exr:mis-small-luck
Như trong chứng minh của @prop:mis-regression, các học sinh có $t_1 = t$ có mọi năng lực từ $\max(1, t - 1)$ đến $\min(5, t + 1)$, với số lần như nhau.
:::

::: solution exr:mis-small-luck
Năng lực của nhóm có $t_1 = t$ là các số tự nhiên từ $u = \max(1, t - 1)$ đến $v = \min(5, t + 1)$, mỗi năng lực có 3 học sinh, và trung bình của $\ell_2$ là 0. Vì vậy trung bình điểm thứ hai là $\frac{u + v}{2}$. Điều này cho 1, 1.5, 2, 3, 4, 4.5 và 5 với $t = 0, 1, \ldots, 6$. Với $t = 2$, 3 và 4, trung bình điểm thứ hai bằng $t$, nên không có hồi quy. Trong @prop:mis-regression, chỉ $t = 3$ là không có hồi quy. Bây giờ khoảng năng lực quanh $t$ có độ rộng 3, và hai đầu 1 và 5 chỉ cắt nó khi $t \leq 1$ và $t \geq 5$. May rủi càng nhỏ so với năng lực, hồi quy càng yếu.
:::

::: hint exr:mis-falls
Chia tử số và mẫu số cho $(1 - f)\alpha$.
:::

::: solution exr:mis-falls
Phần đó bằng $\dfrac{1}{1 + \frac{w}{\alpha} \cdot \frac{f}{1 - f}}$. Cho $0 < f < g < 1$. Khi đó $f(1 - g) = f - fg < g - fg = g(1 - f)$, nên $\frac{f}{1 - f} < \frac{g}{1 - g}$. Vì $\frac{w}{\alpha} > 0$, mẫu số với $g$ lớn hơn mẫu số với $f$, và phần đó nhỏ hơn.
:::

::: hint exr:mis-bonferroni-lower
Dùng quy nạp theo $k$. Với $B = A_1 \cup \cdots \cup A_{k-1}$, viết $P(B \cup A_k) = P(B) + P(A_k) - P(B \cap A_k)$, và để ý rằng $B \cap A_k$ là hợp của các biến cố $A_i \cap A_k$ với $i < k$.
:::

::: solution exr:mis-bonferroni-lower
Với $k = 1$, không có cặp nào, và cả hai vế đều là $P(A_1)$. Với $k = 2$, bất đẳng thức là một đẳng thức, theo @thm:eql-union.

Giả sử bất đẳng thức đúng với $k - 1$ biến cố, và đặt $B = A_1 \cup \cdots \cup A_{k-1}$. Theo @thm:eql-union,
$$ P(B \cup A_k) = P(B) + P(A_k) - P(B \cap A_k) . $$
Một kết quả nằm trong $B \cap A_k$ khi nó nằm trong $A_k$ và trong một $A_i$ nào đó với $i < k$. Vì vậy $B \cap A_k$ là hợp của các biến cố $A_i \cap A_k$ với $i = 1, \ldots, k - 1$, và theo @prop:mis-union
$$ P(B \cap A_k) \leq \sum_{i=1}^{k-1} P(A_i \cap A_k) . $$
Theo khẳng định cho $k - 1$ biến cố, $P(B) \geq \sum_{i=1}^{k-1} P(A_i) - \sum_{1 \leq i < j \leq k-1} P(A_i \cap A_j)$. Thay hai cận này vào đẳng thức. Tổng của các cặp với $j \leq k - 1$ và tổng của các cặp với $j = k$ cùng nhau cho mọi cặp $i < j \leq k$. Vì vậy
$$ P(A_1 \cup \cdots \cup A_k) \geq \sum_{i=1}^{k} P(A_i) - \sum_{1 \leq i < j \leq k} P(A_i \cap A_j) . $$
Với $k = 3$, nguyên lý bao hàm và loại trừ cho ba tập hợp cho thấy hiệu của hai vế là $P(A_1 \cap A_2 \cap A_3) \geq 0$.
:::
