---
title: Giới hạn và các kết quả về sau
source: content/D4-probabilistic-method/06-dependent-random-choice/07-drch-limits.md
source_hash: "f27b39f5"
translator: agent
reviewed_by: ""
---

## Đồ thị hai phía suy biến

Một đồ thị là [[degenerate-graph|$r$-suy biến]] nếu mỗi đồ thị con của nó có một đỉnh bậc không quá $r$ (@def:vcol-degenerate). Một đồ thị hai phía trong đó mọi đỉnh ở một phần có bậc không quá $r$ là $r$-suy biến. Cho $H'$ là một đồ thị con của nó. Nếu $H'$ có một đỉnh thuộc phần này thì đỉnh đó có bậc không quá $r$ trong $H'$. Nếu không, $H'$ không có cạnh nào. Chiều ngược lại sai: hai hình sao $K_{1,3}$ rời nhau, với tâm nằm ở hai phần khác nhau, tạo thành một rừng 1-suy biến.

Năm 1967, Erdős phỏng đoán rằng $\operatorname{ex}(n, H) = O(n^{2 - 1/r})$ với mọi đồ thị hai phía $r$-suy biến $H$ [@erdos1967]. @thm:drch-turan-bipartite chứng minh điều này khi các đỉnh ở một phần có bậc không quá $r$. Với trường hợp tổng quát, Alon, Krivelevich và Sudakov dùng lựa chọn ngẫu nhiên phụ thuộc để chứng minh $\operatorname{ex}(n, H) \le h^{1/(2r)} n^{2 - 1/(4r)}$, trong đó $h$ là số đỉnh của $H$ [@alonkrivelevichsudakov2003]. Bài tổng quan của Fox và Sudakov cho $\operatorname{ex}(n, H) < n^{2 - 1/(8r)}$ khi $n > h^{10}$ [@foxsudakov2011, Theorem 7.5]. Số mũ $2 - 1/r$ vẫn còn là bài toán mở.

Erdős và Simonovits phỏng đoán rằng với mỗi đồ thị hai phía $H$ có chu trình, $\operatorname{ex}(n, H)$ có cấp $n^{\alpha}$ với một số hữu tỉ $\alpha$ thỏa $1 < \alpha < 2$. Phương pháp chỉ cho các cận trên, còn cận dưới cần những cách dựng như các đồ thị chuẩn của @sec:drch-turan.

## Số Ramsey của đồ thị suy biến

Burr và Erdős cũng phỏng đoán rằng $r(H) \le c(r) \, n$ với mỗi đồ thị $r$-suy biến $H$ có $n$ đỉnh [@burrerdos1975]. Giả thuyết này mạnh hơn giả thuyết cho bậc bị chặn ở @sec:drch-ramsey, vì một đồ thị có bậc lớn nhất $\Delta$ là $\Delta$-suy biến. Kostochka và Rödl chứng minh cận đa thức đầu tiên, $r(H) \le c(r) \, n^2$. Kostochka và Sudakov chứng minh $r(H) \le c(r, \varepsilon) \, n^{1 + \varepsilon}$ với mỗi $\varepsilon > 0$ cố định, và Fox và Sudakov đạt tới $r(H) \le 2^{c(r) \sqrt{\log n}} \, n$ [@foxsudakov2011, Section 7.2].

Lee chứng minh giả thuyết của Burr và Erdős năm 2017 [@lee2017]. Chứng minh của ông dùng lựa chọn ngẫu nhiên phụ thuộc như một trong các công cụ. Hình lập phương $Q_d$ là $d$-suy biến, nên định lý của Lee cho $r(Q_d) \le c(d) \, 2^d$. Nhưng $c(d)$ tăng theo $d$, nên điều này không chứng minh giả thuyết $r(Q_d) = O(2^d)$ của @sec:drch-ramsey.

## Phương pháp dừng ở đâu

Bổ đề cần nhiều cạnh. Cho $r = 2$, cho $n \ge 6$, và giả sử $d < \sqrt{n}$. Với $t \ge 2$, số hạng thứ nhất của @eq:drch-condition không quá $d^2/n < 1$. Với $t = 1$, số hạng thứ hai ít nhất là $(n - 1)/2$, lớn hơn $d$. Vậy điều kiện không thỏa với mọi $t$, và bổ đề không nói gì về các đồ thị có ít hơn $n^{3/2}/2$ cạnh.

Tập $U$ cũng nhỏ. Trong @thm:drch-lemma, cỡ của $U$ và số $m$ đỉnh kề chung không thể cùng lúc tuyến tính theo $n$. Kostochka và Sudakov đưa ra những đồ thị có $n$ đỉnh và ít nhất $n (n - 2)/4$ cạnh, trong đó mỗi tập có cỡ tuyến tính đều có một cặp với $o(n)$ đỉnh kề chung [@foxsudakov2011, Proposition 4.1]. Các đỉnh của chúng là các từ nhị phân độ dài $\log_2 n$, và hai từ kề nhau khi chúng khác nhau ở không quá một nửa số vị trí.

Bài tổng quan của Fox và Sudakov [@foxsudakov2011] có thêm nhiều ứng dụng của phương pháp: các bài toán Ramsey-Turán, tập tổng trong tổ hợp cộng tính, và các phiên bản cho siêu đồ thị.

::: check chk:drch-limits
1. Hãy chỉ ra rằng $C_6$ là 2-suy biến, và cho biết định lý nào của chương này chặn $\operatorname{ex}(n, C_6)$.
2. Vì sao một đồ thị có bậc lớn nhất $\Delta$ không có đồ thị con nào có bậc nhỏ nhất lớn hơn $\Delta$?
3. @cor:drch-cube cho cận nào với $Q_6$? Vì sao định lý của Lee không chứng minh $r(Q_d) = O(2^d)$?
:::
