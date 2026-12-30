---
title: "Một đường cong lấp đầy hình vuông"
source: content/G27-dimension-and-continua/01-peano-curves/01-pean-opening.md
source_hash: "f9b03e90"
translator: agent
reviewed_by: ""
---

Năm 1878 Cantor chứng minh rằng đoạn $I$ và hình vuông $I^2$ có số điểm như nhau [@cantor1878]: có một song ánh từ $I$ lên $I^2$. Điều này đặt ra một câu hỏi. Chiều của một không gian, tức là số tọa độ của nó, có được giữ nguyên bởi các ánh xạ liên tục không?

Năm 1890 Peano trả lời bằng một điều bất ngờ [@peano1890b]. Ông đưa ra một ánh xạ liên tục từ $I$ lên $I^2$. Viết $t \in I$ trong cơ số $3$ dưới dạng $t = 0.t_1 t_2 t_3 \dots$, và đặt $k(d) = 2 - d$ với mỗi chữ số $d$. Đường cong Peano có thể viết là $P(t) = (0.a_1 a_2 \dots, \, 0.b_1 b_2 \dots)$ trong cơ số $3$, với

$$ \begin{aligned} a_j &= k^{t_2 + t_4 + \dots + t_{2j-2}}(t_{2j-1}), \\ b_j &= k^{t_1 + t_3 + \dots + t_{2j-1}}(t_{2j}). \end{aligned} $$

Ở đây $k^m$ là $k$ áp dụng $m$ lần, nên $k^m(d)$ bằng $d$ khi $m$ chẵn và bằng $2 - d$ khi $m$ lẻ. Peano kiểm tra rằng giá trị không phụ thuộc vào cách chọn khai triển của $t$, và rằng $P$ liên tục. Các $2n$ chữ số đầu của $t$ xác định $n$ chữ số đầu của cả hai tọa độ. Vậy $P$ ánh xạ mỗi khoảng có độ dài $9^{-n}$ của lưới tam phân vào một hình vuông cạnh $3^{-n}$. Chương trình trong `curves` kiểm tra với $n \le 4$ rằng các hình vuông đến theo thứ tự của @fig:pean-opening. Ta không dùng đường cong Peano ngoài mục này và hai bài tập. Mục 1.2 dựng một đường cong cùng loại, do Hilbert đưa ra, và chứng minh đầy đủ các tính chất của nó.

Cho $n \ge 2$. Một ánh xạ liên tục từ $I$ lên một tập con của $\mathbb{R}^n$ có phần trong khác rỗng là một **đường cong lấp đầy**. Đường cong Peano và đường cong Hilbert là các đường cong lấp đầy trong $\mathbb{R}^2$. Không đường cong lấp đầy nào là đơn ánh. Với $I^2$, ta chứng minh điều này ở @prop:pean-no-bijection, và @exr:pean-no-injection mở rộng nó. Vậy song ánh của Cantor không thể liên tục. Một ánh xạ liên tục có thể làm tăng số tọa độ, nhưng một song ánh liên tục thì không. Đây là dấu hiệu đầu tiên cho thấy chiều là một khái niệm tôpô tinh tế hơn việc đếm tọa độ.

Cuốn sách hỏi chiều của một không gian là gì, nếu nó không phải là số tọa độ. Các Chương 4 và 5 đưa ra ba câu trả lời, một bằng các phủ và hai bằng các biên, và chứng minh rằng chúng trùng nhau trên các không gian mêtric khả li. Chương này chuẩn bị nền móng. Nó tìm mọi ảnh liên tục của $I$ (@thm:pean-hahn-mazurkiewicz) và chứng minh định lý bất biến miền bằng một phép đếm nhãn (@thm:pean-domain). Chương 6 dùng bổ đề KKM của Mục 1.6 để chỉ ra rằng không thể phủ một hình vuông bằng các tập đóng nhỏ sao cho không điểm nào nằm trong ba tập.

## Các quy ước của cuốn sách

Một ánh xạ là một hàm liên tục. Một compactum là một không gian mêtric compact. Một continuum là một không gian mêtric compact, liên thông, khác rỗng, và nó không suy biến khi nó có nhiều hơn một điểm. Ta viết $I = [0, 1]$, $I^n$ cho khối lập phương, $D^n$ cho quả cầu đơn vị đóng của $\mathbb{R}^n$ và $S^{n-1}$ cho mặt cầu biên của nó. Tập Cantor là $C$, như trong N3. Khối lập phương Hilbert là $Q = I^{\mathbb{N}}$ với mêtric $d(s, t) = \sum_{n \ge 1} 2^{-n} \lvert s_n - t_n \rvert$. Tôpô của nó là tôpô tích, và ánh xạ $s \mapsto (s_n / n)_n$ là một phép đồng phôi từ $Q$ lên khối lập phương của @def:cpt-hilbert-cube trong $\ell^2$.

::: check chk:pean-opening
1. Dùng công thức của $P$ để tìm các chữ số tam phân đầu tiên $a_1, b_1$ của $P(t)$ với $t = 0.12\dots$ trong cơ số $3$, và tìm hình vuông cạnh $\tfrac13$ chứa $P(t)$.
2. Theo @prop:pean-no-bijection, một song ánh từ $I$ lên $I^2$ không bao giờ liên tục. Ánh xạ ngược của nó, một song ánh từ $I^2$ lên $I$, có thể liên tục không?
:::
