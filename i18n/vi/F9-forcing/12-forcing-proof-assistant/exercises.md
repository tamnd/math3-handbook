---
title: "Bài tập"
source: content/F9-forcing/12-forcing-proof-assistant/exercises.md
source_hash: "7adc9262"
translator: agent
reviewed_by: ""
---

Nếu không nói gì thêm, $\mathbb{B}$ là một đại số Boole đầy đủ với $0 \ne 1$, và $\sigma$, $\tau$ là các tên của @ex:fpax-membership.

::: exercise exr:fpax-tree-three {level=1}
Vẽ cây của số thứ tự $3 = \{0, 1, 2\}$ mà trong đó mỗi phần tử của mỗi tập có đúng một nhánh. Cây này có bao nhiêu điểm? Đoán số điểm cho số thứ tự $n$, và chứng minh điều bạn đoán.
:::

::: exercise exr:fpax-tree-one {level=1}
Tìm hai cây cho tập $\{0\}$ có kiểu chỉ số khác nhau ở gốc. Dùng định nghĩa để chứng minh rằng hai cây này bằng nhau như các tập hợp.
:::

::: exercise exr:fpax-reflexive {level=1}
Cho $\rho = \{(\emptyset, a), (\check{1}, b)\}$ trên đại số $\{0, a, b, 1\}$. Tính $\lVert \emptyset \in \rho \rVert$ và $\lVert \check{1} \in \rho \rVert$. Sau đó tính $\lVert \rho = \rho \rVert$ từ định nghĩa.
:::

::: exercise exr:fpax-pairing-data {level=1}
Viết tiên đề cặp bằng các số, đếm từ trong ra. Sau đó viết tiên đề này chỉ với $\forall$, $\neg$, $\leftrightarrow$ và $\vee$, tức là không có $\exists$. Tiên đề có bao nhiêu lượng từ?
:::

::: exercise exr:fpax-tree-ext {level=2}
Chứng minh tiên đề ngoại diên cho các cây. Nếu mỗi cây $z$ là một phần tử của $x$ khi và chỉ khi nó là một phần tử của $y$, thì $x$ và $y$ bằng nhau như các tập hợp.
:::

::: exercise exr:fpax-three-atoms {level=2}
Cho $\mathbb{B}$ là đại số mọi tập con của $\{1, 2, 3\}$. Đặt $\sigma = \{(\emptyset, \{1\})\}$ và $\tau = \{(\emptyset, \{1, 2\}), (\sigma, \{2, 3\})\}$. Tính $\lVert \sigma \in \tau \rVert$ và $\lVert \emptyset \in \tau \rVert$. Kiểm tra kết quả trong mỗi thế giới của ba thế giới.
:::

::: exercise exr:fpax-eight-names {level=2}
Lấy tám tên của Mục 5.1 với các phần tử của $\{0, a, b, 1\}$ ở vị trí của các điều kiện: với $S \subseteq \{1, a, b\}$, đặt $\sigma_S = \{(\emptyset, s) : s \in S\}$, và đặt $\bar{S} = \bigvee S$. Chỉ ra rằng $\lVert \sigma_S = \sigma_T \rVert$ bằng $(\bar{S} \Rightarrow \bar{T}) \wedge (\bar{T} \Rightarrow \bar{S})$. Kiểm tra các phần 1 đến 3 của @prop:fpax-bvm-equality cho các tên này. Với bao nhiêu cặp trong $64$ cặp thì giá trị là $1$?
:::

::: exercise exr:fpax-bounded {level=2}
Chứng minh công thức thứ hai của @lem:fpax-bounded. Sau đó tính $\lVert \forall x \in \tau\ (x \in \sigma) \rVert$.
:::

::: exercise exr:fpax-supremum {level=2}
Chứng minh @prop:fpax-forcing-values. Trước hết, với $S \subseteq \mathbb{B}$ và $v, w \in \mathbb{B}$, chỉ ra rằng:

1. bất đẳng thức $e(p) \le \bigvee S$ đúng khi và chỉ khi tập mọi $q$ sao cho $e(q) \le s$ với một $s \in S$ nào đó trù mật dưới $p$;
2. bất đẳng thức $e(p) \le (v \Rightarrow w)$ đúng khi và chỉ khi mỗi $q \le p$ với $e(q) \le v$ đều có $e(q) \le w$.
:::

::: exercise exr:fpax-union {level=2}
Chứng minh rằng tên của hợp trong @thm:fpax-bvm-zfc là đúng. Bạn dùng luật nào của các đại số Boole đầy đủ?
:::

::: exercise exr:fpax-maximum {level=2}
Chứng minh nguyên lý cực đại, @lem:fpax-maximum. Viết các giá trị $\lVert \varphi(\tau) \rVert$ thành một danh sách $(v_\xi)_{\xi < \lambda}$, và xét $a_\xi = v_\xi \wedge \neg \bigvee_{\eta < \xi} v_\eta$.
:::

::: exercise exr:fpax-con {level=2}
Lean chứng minh rằng ZFC phi mâu thuẫn, bằng mô hình `ZFSet.{0}`. Mô hình này ở trong vũ trụ nào? Vì sao điều này không mâu thuẫn với @thm:inc-second? Định lý đó nói gì về một chứng minh cho tính phi mâu thuẫn của Lean ở bên trong Lean?
:::

::: exercise exr:fpax-atomic {level=3}
Cho $\mathbb{B}$ là đại số mọi tập con của một tập khác rỗng $I$. Với $i \in I$ và một tên $\sigma$, đặt $\sigma_i = \{\pi_i : (\pi, A) \in \sigma,\ i \in A\}$. Chỉ ra rằng với mỗi công thức $\varphi$, ta có $i \in \lVert \varphi(\sigma) \rVert$ khi và chỉ khi $\varphi(\sigma_i)$ đúng. Giá trị của CH là gì? Vì sao một đại số như vậy không giúp gì cho tính độc lập?
:::

::: exercise exr:fpax-foundation {level=3}
Chứng minh rằng tiên đề chính quy có giá trị $1$.
:::

::: exercise exr:fpax-ultrafilter {level=3}
Cho $U$ là một siêu lọc trên $\mathbb{B}$. Với các tên, viết $\sigma \sim \tau$ nếu $\lVert \sigma = \tau \rVert \in U$, và viết $\sigma \mathrel{E} \tau$ nếu $\lVert \sigma \in \tau \rVert \in U$. Chỉ ra rằng một câu đúng trong cấu trúc $(\mathbf{V}^{\mathbb{B}}, \sim, E)$ khi và chỉ khi giá trị của câu đó thuộc $U$. Bạn dùng nguyên lý cực đại ở đâu? Quan hệ $E$ có nhất thiết bị chặn dưới tốt không?
:::

::: exercise exr:fpax-replacement {level=4 source=werner1997}
Bài tập này là một cuộc thảo luận có hướng dẫn. Cho $f$ là một hàm từ các tập trên $\mathcal{U}$ đến các tập trên $\mathcal{U}$, và cho $x$ là tập của cây $(x_i)_{i : \alpha}$.

1. Giả sử $f$ đến từ một hàm $F$ trên các cây, và $F$ tương thích với quan hệ bằng nhau. Chứng minh rằng ảnh của $x$ là một tập trên $\mathcal{U}$, mà không dùng tiên đề chọn.
2. Giả sử lý thuyết kiểu có tiên đề chọn cho các họ với kiểu chỉ số trong $\mathcal{U}$. Chứng minh rằng ảnh của $x$ là một tập với *mỗi* $f$.
3. Lập luận trong phần 2 dừng ở đâu nếu không có tiên đề chọn?
4. Tìm một tiên đề yếu hơn mà vẫn đủ. Tiên đề đó phải chọn những gì?
:::

::: exercise exr:fpax-table {level=2 compute=true}
Lấy đại số $\{0, a, b, 1\}$. Cho $N_1$ là tập các tên $\{(\emptyset, v)\}$ với $v \in \mathbb{B}$, và cho $N_2$ là tập các hàm từ $N_1$ đến $\mathbb{B}$, đọc như các tên. Vậy $N_2$ có $256$ tên. Tính $\lVert \sigma = \tau \rVert$ cho mọi cặp trong $N_2$. Mỗi giá trị xuất hiện bao nhiêu lần? Quan hệ $\lVert \sigma = \tau \rVert = 1$ chia $N_2$ thành bao nhiêu lớp? Giải thích con số này.
:::

::: exercise exr:fpax-delta-pairs {level=2 lean=true}
Chứng minh bổ đề hệ Δ cho một họ không đếm được gồm các tập có hai phần tử, trước hết trên giấy rồi trong Lean. Không dùng `delta_system`.
:::

## Cùng trao đổi

- *Giải thích cho một người bạn.* Máy tính kiểm tra những gì khi nó kiểm tra một chứng minh, và con người vẫn phải đọc những gì?
- Một người phản biện nhận được một bài báo có một chứng minh dài 80 trang và một tệp Lean biên dịch được. Người phản biện nên làm gì?
- *Dạy lại.* Lấy $\mathbb{B} = \{0, a, b, 1\}$ và một lớp học có hai nhóm. Một nhóm làm việc trong thế giới $a$, và nhóm kia trong thế giới $b$. Đưa cho cả hai nhóm các tên giống nhau, và để họ so sánh các tập của mình.
- Bạn sẽ chọn con đường nào trong hai con đường để chứng minh định lý Easton trong một trợ lý chứng minh, và vì sao?
