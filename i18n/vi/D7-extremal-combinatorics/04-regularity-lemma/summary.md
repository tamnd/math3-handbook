---
title: "Tóm tắt"
source: content/D7-extremal-combinatorics/04-regularity-lemma/summary.md
source_hash: "b0d9f61f"
translator: agent
reviewed_by: ""
---

- Một cặp $(A, B)$ là $\varepsilon$-chính quy nếu $\lvert d(X, Y) - d(A, B) \rvert \le \varepsilon$ với mọi $X \subseteq A$ và $Y \subseteq B$ chứa ít nhất tỉ lệ $\varepsilon$ số đỉnh (@def:szrl-regular-pair).
- Các phần lớn của một cặp $\varepsilon$-chính quy là chính quy với một tham số yếu hơn và có mật độ gần như cũ (@lem:szrl-slicing). Hầu hết các đỉnh của $A$ có số đỉnh kề điển hình trong mỗi tập lớn $Y \subseteq B$ (@lem:szrl-degrees).
- Năng lượng của một phân hoạch nằm trong $[0, 1]$ và không giảm khi làm mịn (@lem:szrl-energy-pair). Nếu một phân hoạch có $k$ phần và không $\varepsilon$-chính quy thì có một phân hoạch mịn hơn nó, có không quá $k \, 2^{k+1}$ phần và có năng lượng tăng thêm hơn $\varepsilon^5$ (@lem:szrl-energy-boost).
- Bổ đề chính quy Szemerédi: với mỗi phân hoạch thành không quá $m_0$ phần, có một phân hoạch $\varepsilon$-chính quy mịn hơn với không quá $M(\varepsilon, m_0)$ phần (@thm:szrl-regularity). Có một dạng với các phần bằng nhau (@thm:szrl-equitable, @cor:szrl-equitable-weights).
- Đồ thị rút gọn giữ lại các cặp chính quy có mật độ ít nhất $\delta$. Chỉ một số ít cạnh của đồ thị bị mất đi (@prop:szrl-cleaning).
- Chứng minh cho một tháp các số 2 với chiều cao khoảng $\varepsilon^{-5}$ (@prop:szrl-tower), và cần phải có một tháp. Với đồ thị nửa, mọi phân hoạch thành ít phần đều có cặp không chính quy (@prop:szrl-half-graph).
- Bổ đề chính quy yếu cần không quá $4^{1/\varepsilon^2}$ phần và cho mọi số $e(X, Y)$ với sai số không quá $\varepsilon n^2$ (@thm:szrl-weak). Tổng của không quá $\frac{1}{\varepsilon^2}$ hình chữ nhật cũng làm được điều đó (@prop:szrl-rectangles).
- Với các đồ thị có $2e(G_n) = pn^2 + o(n^2)$, năm tính chất tương đương với nhau: độ lệch nhỏ, và các giá trị đúng của số đồ thị con, của số chu trình 4 đỉnh, của các số đỉnh kề chung và của các trị riêng (@thm:szrl-quasirandom). Các đồ thị Paley có các tính chất này (@prop:szrl-paley).
- Các số đỉnh kề chung cho thấy một cặp là chính quy, hoặc cho một nhân chứng với một tham số yếu hơn (@prop:szrl-codegree-test). Điều này biến bổ đề thành một thuật toán (@alg:szrl-partition).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e(A, B)$ | số cặp $(a, b)$ với $a \in A$, $b \in B$ mà $ab$ là một cạnh | @sec:szrl-regular-pairs |
| $d(A, B)$ | mật độ của cặp $(A, B)$ | @sec:szrl-regular-pairs |
| $N(v)$ | tập các đỉnh kề của đỉnh $v$ | @sec:szrl-regular-pairs |
| $q(\mathcal{P})$ | năng lượng của một phân hoạch | @sec:szrl-energy |
| $t(j)$ | hàm tháp, $t(0) = 1$ và $t(j + 1) = 2^{t(j)}$ | @sec:szrl-bounds |
| $e_{\mathcal{P}}(X, Y)$ | số $e(X, Y)$ mà một phân hoạch dự đoán | @sec:szrl-weak |
| $\hom(H, G)$ | số ánh xạ từ $H$ đến $G$ biến cạnh thành cạnh | @sec:szrl-quasirandom |
| $\sigma(A, B)$ | tổng các độ lệch của các số đỉnh kề chung | @sec:szrl-computing |
