---
title: "Khôi phục chính xác"
source: content/C6-signal-processing/10-compressed-sensing/04-cpsr-exact.md
source_hash: "a8928692"
translator: agent
reviewed_by: ""
---

Bây giờ ta chứng minh cột mốc. Giả thiết nói về độ dài của các vectơ thưa, còn kết luận nói về chuẩn 1. Tính chất không gian null nối hai điều này với nhau.

::: theorem thm:cpsr-exact-recovery (Khôi phục chính xác bằng theo đuổi cơ sở) {lean="none: the exact recovery from delta_2k needs the null space property from the isometry constant with a split of the null vector into blocks of k entries, which has no short proof from Mathlib"}
Cho $A$ là một ma trận $m \times N$ trên $\mathbb{K}$ và $2k \le N$. Nếu $\delta_{2k} < \frac13$, thì mọi vectơ $k$-thưa $x \in \mathbb{K}^N$ là nghiệm duy nhất của theo đuổi cơ sở đối với $y = Ax$.
:::

Ý tưởng của chứng minh như sau. Một vectơ $h$ của không gian null không thưa, nên hằng số $\delta_{2k}$ không nói gì về chính $h$. Ta cắt $h$ thành các khối gồm $k$ thành phần, theo thứ tự độ lớn của chúng (@fig:cpsr-blocks). Mỗi khối là thưa, và hai khối gộp lại là $2k$-thưa. Tổng các ảnh của các khối bằng $0$. Nếu khối đầu quá lớn, các ảnh của những khối khác không thể triệt tiêu ảnh của nó, vì chúng gần như trực giao với ảnh này.

::: figure fig:cpsr-blocks {fig=c6-cpsr-blocks width=0.85}
Độ lớn các thành phần của một vectơ $h$ theo thứ tự giảm dần, được cắt thành các khối gồm $k = 4$ thành phần. Trong mỗi khối sau khối đầu, các thành phần không vượt quá trung bình của khối đứng trước, được vẽ bằng đường đứt nét.
:::

::: proof
Cho $Ah = 0$ với $h \ne 0$, và viết $\delta = \delta_{2k}$. Cho $S_0$ là tập chỉ số của $k$ thành phần lớn nhất của $h$, $S_1$ là tập chỉ số của $k$ thành phần lớn nhất tiếp theo, và cứ thế tiếp tục. Tập cuối có thể nhỏ hơn. Theo @thm:cpsr-null-space, chỉ cần chứng tỏ rằng
$$ \lVert h_{S_0} \rVert_1 < \tfrac12 \lVert h \rVert_1 , $$
vì không tập nào khác gồm nhiều nhất $k$ chỉ số có tổng lớn hơn.

*Các khối sau.* Với $j \ge 1$, mỗi thành phần trong $S_j$ có độ lớn không vượt quá mỗi thành phần trong $S_{j-1}$, nên cũng không vượt quá trung bình $\frac1k \lVert h_{S_{j-1}} \rVert_1$ của chúng. Có nhiều nhất $k$ thành phần trong $S_j$, nên
$$ \lVert h_{S_j} \rVert \le \frac{1}{\sqrt k} \lVert h_{S_{j-1}} \rVert_1 , \qquad \text{và} \qquad \sum_{j \ge 1} \lVert h_{S_j} \rVert \le \frac{1}{\sqrt k} \lVert h \rVert_1 . $$ {#eq:cpsr-blocks}

*Khối đầu.* Từ $Ah = 0$ ta có $A h_{S_0} = - \sum_{j \ge 1} A h_{S_j}$. Vectơ $h_{S_0}$ là $k$-thưa và $\delta_k \le \delta$, nên @lem:cpsr-disjoint cho
$$ (1 - \delta) \lVert h_{S_0} \rVert^2 \le \lVert A h_{S_0} \rVert^2 = - \sum_{j \ge 1} \langle A h_{S_0}, A h_{S_j} \rangle \le \delta \, \lVert h_{S_0} \rVert \sum_{j \ge 1} \lVert h_{S_j} \rVert . $$
Ta chia cho $\lVert h_{S_0} \rVert$, số này khác $0$, và dùng @eq:cpsr-blocks:
$$ \lVert h_{S_0} \rVert \le \frac{\delta}{1 - \delta} \cdot \frac{\lVert h \rVert_1}{\sqrt k} . $$ {#eq:cpsr-first-block}

*Chuẩn 1.* Bất đẳng thức Cauchy-Schwarz cho $\lVert h_{S_0} \rVert_1 \le \sqrt k \, \lVert h_{S_0} \rVert \le \frac{\delta}{1 - \delta} \lVert h \rVert_1$. Với $\delta < \frac13$, thừa số $\frac{\delta}{1 - \delta}$ nhỏ hơn $\frac12$.
:::

Một ma trận phục vụ cho mọi tín hiệu. Sau khi ta đã kiểm tra $A$ một lần, hoặc đã chứng minh rằng một ma trận $A$ ngẫu nhiên là tốt với xác suất cao, định lý đúng với mọi $x$ $k$-thưa. Ta không cần biết $k$ hay giá khi giải quy hoạch tuyến tính.

## So sánh với độ kết hợp

@prop:cpsr-coherence nói rằng $\delta_{2k} \le (2k - 1) \mu$. Vậy $\delta_{2k} < \frac13$ đúng với $k < \frac12 \big(1 + \frac{1}{3\mu}\big)$. Chứng minh trực tiếp của @thm:sprs-basis-pursuit đã cho giới hạn tốt hơn $\frac12 \big( 1 + \frac1\mu \big)$. Với một ma trận mà ta chỉ biết độ kết hợp, định lý mới yếu hơn định lý cũ.

::: example ex:cpsr-simplex (Một đơn hình đều)
Cho $a_1, \dots, a_{11}$ là các đỉnh của một đơn hình đều có tâm $0$ trong $\mathbb{R}^{10}$, được đổi tỉ lệ thành các vectơ đơn vị. Hai đỉnh bất kỳ có tích vô hướng $-\frac{1}{10}$, và tổng của các đỉnh là $0$. Như trong @ex:cpsr-tetrahedron, $\delta_s = \frac{s - 1}{10}$ với $s \ge 2$. Vậy $\delta_4 = 0.3 < \frac13$ và $\delta_6 = 0.5$, và cột mốc chứng minh rằng mọi vectơ $2$-thưa được khôi phục.

Không gian null sinh bởi $(1, \dots, 1)$. Một tập gồm $k$ thành phần chiếm phần $\frac{k}{11}$ của chuẩn 1, nên tính chất không gian null đúng khi và chỉ khi $k \le 5$. Độ kết hợp $\mu = \frac{1}{10}$ cho $k < 5.5$, và ở đây đó là toàn bộ sự thật.
:::

Lợi ích đến với các ma trận ngẫu nhiên. Với ma trận $64 \times 256$ của vectơ xuyên suốt, độ kết hợp, tính sau khi chuẩn hóa các cột, là $0.568$. Khi đó $\frac12 \big( 1 + \frac1\mu \big) = 1.38$, và định lý cũ chỉ áp dụng được cho các vectơ có một thành phần khác không. Ngay cả độ kết hợp nhỏ nhất mà cận Welch cho phép, $\mu = 0.108$, cũng chỉ cho $k \le 5$. Một hằng số đẳng cự nhỏ có thể có được với $k$ gần như tỉ lệ với $m$. Ta chứng minh điều này trong @sec:cpsr-random.

::: check chk:cpsr-exact
1. Chứng minh dùng ở đâu việc $S_0$ chứa các thành phần *lớn nhất* của $h$?
2. Định lý nói gì nếu $\delta_2 = 0.3$?
3. Giả sử $\delta_{2k} = \frac12$. Chứng minh cho cận nào của $\lVert h_{S_0} \rVert_1$, và vì sao nó vô ích?
:::
