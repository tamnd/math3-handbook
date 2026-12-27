---
title: "Bài tập"
source: content/D14-computational-complexity/12-hardness-of-approximation/exercises.md
source_hash: "977f50ea"
translator: agent
reviewed_by: ""
---

::: exercise exr:inap-half-cut {level=1}
Lấy các đỉnh của một đồ thị không có khuyên theo một thứ tự nào đó. Đặt mỗi đỉnh vào phía cắt được ít nhất một nửa số cạnh nối đỉnh ấy với các đỉnh đã đặt trước. (a) Chỉ ra rằng lát cắt có ít nhất một nửa số cạnh của đồ thị. (b) Tìm một đồ thị có lát cắt lớn nhất gồm $4$ cạnh, một thứ tự và một cách chọn tại mỗi lần hòa sao cho quy tắc này chỉ cắt $2$ cạnh.
:::

::: exercise exr:inap-vertex-cover-two {level=1}
Lấy lần lượt các cạnh của một đồ thị, chừng nào còn một cạnh không có đầu mút chung với các cạnh đã lấy. Đưa ra cả hai đầu mút của mọi cạnh được chọn. Chỉ ra rằng kết quả là một phủ đỉnh có số đỉnh nhiều nhất gấp hai lần số đỉnh ít nhất có thể, và tìm các đồ thị có thừa số này đúng bằng $2$.
:::

::: exercise exr:inap-random-assignment {level=1}
Mỗi mệnh đề tuyển trong $m$ mệnh đề tuyển có đúng ba literal trên các biến khác nhau. (a) Chỉ ra rằng một phép gán ngẫu nhiên trung bình thỏa mãn $\frac78 m$ mệnh đề tuyển. (b) Đưa ra một thuật toán không có bit ngẫu nhiên thỏa mãn ít nhất $\frac78 m$ mệnh đề tuyển trong thời gian đa thức. (c) Suy ra rằng một công thức như vậy với $m \leq 7$ là thỏa được.
:::

::: exercise exr:inap-subset-sum {level=1}
Cho $a_1, \dots, a_n$ và $B$ là các số nguyên dương. Cần tìm một tập chỉ số có tổng lớn nhất có thể, nhưng nhiều nhất là $B$. (a) Chỉ ra rằng bài toán này có một sơ đồ với thời gian đa thức theo độ dài của đầu vào và theo $1/\varepsilon$. (b) Với những $\varepsilon$ nào thì câu trả lời là chính xác? Vì sao điều này không chỉ ra rằng $\mathrm{P} = \mathrm{NP}$?
:::

::: exercise exr:inap-metric-tsp {level=2}
Giả sử các khoảng cách là đối xứng, ít nhất là $0$, và thỏa mãn bất đẳng thức tam giác, với $n \geq 3$ thành phố. (a) Từ một [[minimum-spanning-tree|cây khung nhỏ nhất]], tìm một lộ trình có độ dài nhiều nhất gấp hai lần độ dài nhỏ nhất. (b) Cải thiện tỉ số thành $\frac32$. (Gợi ý: gọi $D$ là tập các thành phố có bậc lẻ trong cây. Thêm một cặp ghép hoàn hảo có độ dài nhỏ nhất trên $D$; có thể tìm cặp ghép này trong thời gian đa thức [@edmonds1965a].)
:::

::: exercise exr:inap-small-values {level=2}
Cho $P$ là một bài toán cực đại hóa có các giá trị nguyên và $\mathrm{opt}(x) \leq p(|x|)$ với một đa thức $p$. Giả sử một thuật toán với thời gian đa thức theo $|x|$ và theo $1/\varepsilon$ là một sơ đồ cho $P$. Chỉ ra rằng có thể tìm chính xác giá trị tối ưu trong thời gian đa thức. Suy ra được điều gì cho tập độc lập lớn nhất? Vì sao lập luận này không dùng được cho bài toán cái túi?
:::

::: exercise exr:inap-compose {level=2}
Giả sử có một phép L-quy dẫn từ $P$ về $Q$ với các hằng số $\alpha_1$, $\beta_1$, và một phép L-quy dẫn từ $Q$ về $R$ với các hằng số $\alpha_2$, $\beta_2$. Chỉ ra rằng có một phép L-quy dẫn từ $P$ về $R$ với các hằng số $\alpha_1 \alpha_2$ và $\beta_1 \beta_2$.
:::

::: exercise exr:inap-clique-product {level=2}
Đồ thị $G^{(k)}$ có các đỉnh là các danh sách gồm $k$ đỉnh của $G$. Hai danh sách khác nhau được nối nếu tại mỗi vị trí, hai phần tử bằng nhau hoặc được nối trong $G$. Gọi $\omega$ là kích thước của một clique lớn nhất. (a) Chỉ ra rằng $\omega(G^{(k)}) = \omega(G)^k$. (b) Giả sử một thuật toán xấp xỉ cho clique lớn nhất có tỉ số hằng số $\rho$ với $0 < \rho < 1$. Chỉ ra rằng khi đó bài toán có một sơ đồ.
:::

::: exercise exr:inap-sqrt-colours {level=2}
Một đồ thị có $n$ đỉnh có một phép tô màu hợp lệ với ba màu, nhưng ta không biết phép tô màu đó. Tìm trong thời gian đa thức một phép tô màu hợp lệ với nhiều nhất $3 \lceil \sqrt n \, \rceil$ màu. (Gợi ý: có thể tô các đỉnh kề của một đỉnh bằng hai màu.)
:::

::: exercise exr:inap-greedy-cover {level=2}
Lấy $2$ hàng, mỗi hàng gồm $2^k - 1$ điểm, với $k \geq 2$. Chia các cột thành các khối có $2^{k-1}, \dots, 2, 1$ cột. Các tập là hai hàng và $k$ khối. Chỉ ra rằng quy tắc tham lam lấy $k$ tập, tuy $2$ tập là đủ. So sánh tỉ số với $\ln n$, trong đó $n$ là số điểm.
:::

::: exercise exr:inap-label-trivial {level=2}
Với mỗi thể hiện của bài toán phủ nhãn, tìm trong thời gian đa thức một cách gán nhãn thỏa mãn ít nhất tỉ lệ $1/|\Sigma_V|$ các cạnh. Điều này nói gì về các bảng chữ cái trong @cor:inap-label-cover?
:::

::: exercise exr:inap-full-program {level=2}
Giả sử mọi trọng số đều dương. (a) Chỉ ra rằng $\mathrm{sdp}(G) = w(E)$ khi và chỉ khi đồ thị là hai phía, nghĩa là có một lát cắt chứa mọi cạnh. (b) Giả sử các vectơ đơn vị cho bài toán quy hoạch một giá trị ít nhất là $(1 - \varepsilon) w(E)$. Chỉ ra rằng mặt phẳng ngẫu nhiên trung bình cắt ít nhất $(1 - \sqrt\varepsilon) w(E)$. (Gợi ý: $\sin t \geq \frac{2t}{\pi}$ với $0 \leq t \leq \frac\pi2$.)
:::

::: exercise exr:inap-unique-perfect {level=2}
Cho $\Gamma$ là một trò chơi duy nhất với $k$ nhãn. Trong thời gian đa thức, quyết định xem có $\mathrm{val}(\Gamma) = 1$ hay không, và tìm một cách gán nhãn thỏa mãn mọi cạnh nếu có. Đồ thị không nhất thiết liên thông.
:::

::: exercise exr:inap-max-two-sat {level=3}
Trong MAX-2SAT, mỗi mệnh đề tuyển có một hoặc hai literal trên các biến khác nhau. Chỉ ra rằng MAX-2SAT là APX-khó. (Gợi ý: thay $a \vee b \vee c$ bằng mười mệnh đề tuyển $a$, $b$, $c$, $w$, $\bar a \vee \bar b$, $\bar b \vee \bar c$, $\bar c \vee \bar a$, $a \vee \bar w$, $b \vee \bar w$, $c \vee \bar w$ với một biến mới $w$.)
:::

::: exercise exr:inap-steiner {level=3}
Cho trước một đồ thị có độ dài trên các cạnh và một tập đỉnh, gọi là các *đỉnh đầu cuối*. Một cây Steiner là một cây trong đồ thị chứa mọi đỉnh đầu cuối, và ta muốn tìm một cây như vậy có độ dài nhỏ nhất. Chỉ ra rằng bài toán này là APX-khó, ngay cả khi mọi độ dài đều bằng $1$. (Gợi ý: bắt đầu với một bài toán phủ đỉnh có bậc bị chặn. Các đỉnh đầu cuối là các cạnh cũ. Nối mỗi đỉnh đầu cuối với hai đầu mút của cạnh đó, và nối mọi đỉnh cũ với nhau.)
:::

::: exercise exr:inap-two-sat-vectors {level=4}
Tìm một thuật toán xấp xỉ với các bit ngẫu nhiên cho MAX-2SAT có giá trị trung bình ít nhất là $0.878\,\mathrm{opt}$. Dùng một vectơ đơn vị $v_i$ cho mỗi biến và thêm một vectơ $v_0$ cho giá trị “đúng”. Giả sử có thể giải bài toán quy hoạch của bạn như trong @eq:inap-accuracy, với số $m$ các mệnh đề tuyển thay cho $w(E)$. (Gợi ý: viết giá trị của một mệnh đề tuyển thành một tổng các số hạng $\frac{1 \pm \langle v_i, v_j \rangle}{2}$ với các hệ số dương.)
:::

::: exercise exr:inap-descent {level=2 compute=true}
Dùng `Vectors` và `Round` cho các chu trình có $3$, $5$, $7$ và $9$ đỉnh, các đồ thị đầy đủ có $4$, $5$ và $6$ đỉnh và đồ thị Petersen. (a) So sánh giá trị của các vectơ với cận @eq:inap-eigenvalue-bound. (b) Tìm lát cắt lớn nhất bằng một phép tìm kiếm trên mọi lát cắt, và tính thương. (c) Trung bình của $10\,000$ mặt phẳng ngẫu nhiên là bao nhiêu?
:::

::: exercise exr:inap-lean-cut {level=2 lean=true}
Chứng minh trong Lean rằng mỗi đồ thị không có khuyên có một lát cắt chứa ít nhất một nửa số cạnh. Tập $E$ gồm các cặp đỉnh, và hàm $s$ cho mỗi đỉnh một phía.

```lean
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic

open Finset

theorem exists_large_cut {n : ℕ} (E : Finset (Fin n × Fin n)) (h : ∀ e ∈ E, e.1 ≠ e.2) :
    ∃ s : Fin n → Bool, E.card ≤ 2 * (E.filter fun e => s e.1 ≠ s e.2).card := by
  sorry
```
:::
