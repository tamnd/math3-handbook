---
title: "Lớp BQP"
source: content/D14-computational-complexity/08-quantum/04-bqpc-class.md
source_hash: "0f9bb14b"
translator: agent
reviewed_by: ""
---

## Định nghĩa

::: definition def:bqpc-bqp (Lớp BQP) {lean="none: Mathlib chưa có các lớp định nghĩa bằng thời gian và chưa có mạch lượng tử"}
Một tập $A \subseteq \{0, 1\}^*$ thuộc $\mathrm{BQP}$ nếu có một máy tất định chạy trong thời gian đa thức viết ra, với mỗi $n \geq 0$ và từ đầu vào $1^n$,

1. một từ $1^w$, cho số $w \geq 0$ các *qubit làm việc*,
2. một mạch $Q_n$ gồm các cổng Hadamard và các cổng Toffoli trên $m = n + w + 2$ qubit,
3. số thứ tự của một qubit, gọi là *qubit đầu ra*,

với tính chất sau. Với mỗi $x \in \{0, 1\}^n$, bắt đầu với trạng thái $\lvert x \rangle \lvert 0^w \rangle \lvert 11 \rangle$, áp dụng $Q_n$ rồi đo qubit đầu ra. Nếu $x \in A$, kết quả là $1$ với xác suất ít nhất là $\frac23$. Nếu $x \notin A$, kết quả là $1$ với xác suất không quá $\frac13$.
:::

Đây là [[complexity-class-bqp|**lớp BQP**]]. Các chữ cái là viết tắt của bounded error (sai số bị chặn), quantum (lượng tử) và polynomial time (thời gian đa thức). Ta nói mạch *chấp nhận* $x$ nếu kết quả là $1$, và $\Pr[Q_n(x) = 1]$ là xác suất của điều đó. Ba nhận xét:

- Máy chỉ thấy $1^n$. Vậy mọi từ có độ dài $n$ dùng chung một mạch, và $x$ đi vào dưới dạng một trạng thái cơ sở. Máy viết trong thời gian đa thức, nên $w$ và cỡ của $Q_n$ không vượt quá một đa thức theo $n$.
- Có một phép đo, ở cuối. Thay cho một phép đo ở giữa, một cổng NOT có điều khiển sao chép qubit đó sang một qubit mới, mà không cổng nào về sau chạm tới. Các xác suất cuối cùng vẫn như vậy.
- Các biên độ là số thực, và mọi cổng đều thuộc một tập gồm hai cổng. Theo @thm:bqpc-shi, hai cổng này xấp xỉ được mỗi cổng trực giao.

## Đồng xu

::: theorem thm:bqpc-bpp (Đồng xu là cổng lượng tử) {lean="none: Mathlib chưa có các lớp định nghĩa bằng thời gian và chưa có mạch lượng tử"}
$\mathrm{BPP} \subseteq \mathrm{BQP}$.
:::

::: proof
Cho $M$ là một máy cho $A \in \mathrm{BPP}$ dùng $p = p(n)$ đồng xu, và cho $D = \{ \langle x, r \rangle : |r| = p(|x|) , \; M(x, r) \text{ chấp nhận} \}$. Khi đó $D \in \mathrm{P}$. Lấy mạch $Q$ của @thm:bqpc-classical, và đặt một cổng Hadamard lên mỗi qubit trong $p$ qubit của $r$ trước nó. Bắt đầu với $r = 0^p$ và $b = 0$. Sau các cổng Hadamard, trạng thái là
$$ 2^{-p/2} \sum_{r \in \{0, 1\}^p} \lvert x \rangle \lvert r \rangle \lvert 0 \rangle \lvert 0^w \rangle \lvert 11 \rangle . $$
Sau đó $Q$ ghi bit $d$ của $\langle x, r \rangle$ đè lên qubit $b$. Qubit đầu ra là $b$. Xác suất của kết quả $1$ là $2^{-p}$ nhân với số các $r$ có $\langle x, r \rangle \in D$. Đó là $\Pr[M(x) \text{ chấp nhận}]$.
:::

Với $p = 0$, chứng minh cho thấy $\mathrm{P} \subseteq \mathrm{BQP}$, với một mạch gồm các cổng Toffoli và không có sai số. Các qubit của $r$ vẫn khác nhau trên các đường đi khác nhau, nên không có gì triệt tiêu.

## Sai số nhỏ

Bây giờ giả sử các cổng có sai số nhỏ. Với một ma trận $M$, gọi $\lVert M \rVert$ là độ dài lớn nhất của $M v$ với các vectơ $v$ có độ dài $1$. Với các ma trận trực giao, $\lVert M \rVert = 1$.

::: lemma lem:bqpc-errors (Các sai số cộng dồn) {lean="none: một tổng các chuẩn dọc theo một tích; Mathlib chưa có mệnh đề như vậy về các cổng"}
Cho $U_1, \dots, U_s$ và $V_1, \dots, V_s$ là các ma trận trực giao có $2^m$ hàng với $\lVert U_i - V_i \rVert \leq \varepsilon_i$.

1. $\lVert U_s \cdots U_1 - V_s \cdots V_1 \rVert \leq \varepsilon_1 + \dots + \varepsilon_s$.
2. Cho $\lvert \psi \rangle$ và $\lvert \varphi \rangle$ là hai trạng thái có hiệu với độ dài không quá $\varepsilon$. Với mỗi phép đo, và với mỗi tập $S$ các kết quả, các xác suất để kết quả thuộc $S$ sai khác nhau không quá $2 \varepsilon$.
:::

::: proof
*Phần 1.* Thay lần lượt từng ma trận. Hiệu là
$$ \sum_{i=1}^{s} U_s \cdots U_{i+1} \, (U_i - V_i) \, V_{i-1} \cdots V_1 . $$
Mọi thừa số khác $U_i - V_i$ đều trực giao và giữ nguyên độ dài. Vậy số hạng thứ $i$ có chuẩn không quá $\varepsilon_i$.

*Phần 2.* Gọi $P$ là ánh xạ giữ nguyên các biên độ của các từ có kết quả thuộc $S$ và thay các biên độ khác bằng $0$. Hai xác suất là $\bigl| P \lvert \psi \rangle \bigr|^2$ và $\bigl| P \lvert \varphi \rangle \bigr|^2$. Với độ dài $a$ và $b$ của hai vectơ này, ta có $a, b \leq 1$, và $|a - b| \leq \varepsilon$ theo bất đẳng thức tam giác. Vậy $|a^2 - b^2| = |a - b| (a + b) \leq 2 \varepsilon$.
:::

Vậy một mạch có $s$ cổng chịu được sai số $\frac{1}{100 s}$ ở mỗi cổng: xác suất chấp nhận thay đổi không quá $\frac{1}{50}$.

Ta dựng được những cổng nào từ hai cổng này? Định lý sau lấy từ bài báo của Y. Shi [@shi2003, Định lý 1.1]. Ta phát biểu nó mà không chứng minh, và không chứng minh nào trong cuốn sách này dùng nó.

::: theorem thm:bqpc-shi (Shi, chỉ phát biểu) {lean="none: Mathlib chưa có mạch lượng tử; được phát biểu mà không chứng minh"}
Cho $U$ là một ma trận trực giao có $2^k$ hàng, và cho $\varepsilon > 0$. Có $r \geq 0$, một trạng thái $\lvert e \rangle$ của $r$ qubit và một mạch $Q$ gồm các cổng Hadamard và các cổng Toffoli trên $k + r$ qubit với tính chất sau. Với mọi trạng thái $\lvert \psi \rangle$ của $k$ qubit, hiệu của $Q \lvert \psi \rangle \lvert e \rangle$ và $(U \lvert \psi \rangle) \lvert e \rangle$ có độ dài không quá $\varepsilon$. Một mạch gồm cùng hai cổng đó tạo ra $\lvert e \rangle$ từ một trạng thái cơ sở.
:::

Để một tập hữu hạn các cổng khác cho cùng một lớp, ta còn cần một cận cho cỡ của $Q$ và một máy viết ra $Q$. Ta không chứng minh điều này.

## Giảm sai số

::: proposition prop:bqpc-amplify (Giảm sai số) {lean="none: Mathlib chưa có các lớp định nghĩa bằng thời gian và chưa có mạch lượng tử"}
Cho $A \in \mathrm{BQP}$, và cho $q$ là một đa thức có giá trị trong $\{1, 2, \dots\}$. Khi đó có các mạch như trong @def:bqpc-bqp với sai số không quá $2^{-q(n)}$ thay cho $\frac13$, với mọi $n$.
:::

::: proof
Đặt $k = 18 q(n)$. Mạch mới tạo ra $2k$ số một mới, và bằng các cổng NOT có điều khiển nó tạo ra $k$ bản sao của từ $x$ trên các qubit mới. Sau đó nó áp dụng $Q_n$ cho mỗi nhóm trong $k$ nhóm qubit riêng biệt. Mỗi nhóm có một bản sao của $x$, $w$ số không của riêng nó và hai số một. Trạng thái bây giờ là một tích của $k$ trạng thái như trong @eq:bqpc-product, cùng với một số qubit ở các trạng thái cơ sở.

Tập các cặp $\langle x, r \rangle$ sao cho $r$ có nhiều số một hơn số không thuộc $\mathrm{P}$. Vậy theo @thm:bqpc-classical, một mạch gồm các cổng Toffoli xác định xem có hơn $\frac{k}{2}$ trong $k$ qubit đầu ra là $1$ hay không, và ghi câu trả lời vào một qubit mới. Đây là qubit đầu ra mới. Các cổng Toffoli hoán vị các từ. Vậy xác suất của câu trả lời $1$ là tổng của $a_z^2$ theo các từ $z$ trước bước này có đa số là số một. Đó là xác suất để hơn $\frac{k}{2}$ trong $k$ phép đo độc lập cho kết quả $1$.

Mỗi phép đo sai với xác suất không quá $\frac13$. Nếu đa số sai, thì có ít nhất $\frac{k}{2}$ phép đo sai. Số này lớn hơn giá trị trung bình ít nhất $\frac{k}{6}$. Theo bất đẳng thức Hoeffding (@thm:hoeffding), xác suất này không quá
$$ \exp \Bigl( - \frac{2 (k/6)^2}{k} \Bigr) = e^{-k/18} = e^{-q(n)} < 2^{-q(n)} . $$
:::

::: check chk:bqpc-class
1. Với $n = 0$ có một từ $x$, là từ rỗng. Mạch $Q_0$ phải làm gì nếu từ này thuộc $A$?
2. Trong một mạch có $1000$ cổng, mỗi cổng có sai số không quá $10^{-6}$ theo chuẩn. Xác suất chấp nhận có thể thay đổi bao nhiêu?
3. Hãy cho các mạch không có cổng nào cho tập các từ bắt đầu bằng $1$. Bạn làm gì với $n = 0$?
:::
