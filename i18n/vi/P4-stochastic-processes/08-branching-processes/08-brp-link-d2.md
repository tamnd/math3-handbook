---
title: "Liên kết: cây ngẫu nhiên trong D2 và mô hình SIR trong N4"
source: content/P4-stochastic-processes/08-branching-processes/08-brp-link-d2.md
source_hash: "40fa7c57"
translator: agent
reviewed_by: ""
---

Mục này so sánh các kết quả của chương này với hai chương thuộc các tập khác. Không có phần nào về sau phụ thuộc vào nó.

## Cây Galton-Watson và công thức nghịch đảo Lagrange {#sec:brp-trees-link link=D2}

Chương 12 của D2 nhìn cùng các dòng đó như những cây phẳng ngẫu nhiên, tức [[galton-watson-tree|các cây Galton-Watson]]. Một cây phẳng hữu hạn $t$ có xác suất $\prod_v p_{c(v)}$, trong đó $c(v)$ là số con của nút $v$ (@eq:lgi-gw-probability). Đây là tích trong chứng minh của @lem:brp-spine, cho cả một cây hữu hạn.

Đặt $G(x) = \sum_n \mathbb{P}(N = n) x^n$. Cá thể gốc được đếm là 1, và mỗi con có tổng độc lập của riêng nó, nên
$$ G(x) = x f(G(x)) . $$ {#eq:brp-progeny-gf}
D2 viết $\phi$ thay cho $f$ và $T$ thay cho $G$. Công thức Lagrange (@thm:lgi-lagrange-inversion) giải phương trình này theo hệ số: $[x^n] G$ bằng $\frac1n$ nhân với hệ số của $w^{n-1}$ trong $f(w)^n$. Hệ số này là $\mathbb{P}(S_n = n - 1)$, nên công thức này chính là @prop:brp-dwass, và D2 phát biểu nó thành @thm:lgi-dwass. Hai chứng minh dùng những sự kiện khác nhau. Ở đây các $\xi_i$ hoán đổi được, và đúng một phép dịch vòng là tốt. Ở D2, ta so sánh các hệ số của một chuỗi lũy thừa.

Liên kết này đi theo cả hai chiều. Với phân phối hình học $p_k = 2^{-k-1}$, một cây phẳng với $n$ nút có $n - 1$ cạnh, nên xác suất của nó là $2^{-(n-1) - n}$. Số này chỉ phụ thuộc vào $n$. Vậy khi biết $N = n$, cây có phân phối đều trên mọi cây phẳng với $n$ nút, và một câu hỏi về số các cây trở thành một câu hỏi về một quá trình phân nhánh.

## Mô hình SIR {#sec:brp-sir-link link=N4}

Chương 9 của N4 mô tả một dịch bệnh bằng các phương trình vi phân cho các tỉ lệ $S$, $I$ và $R$ của những người dễ nhiễm, đang nhiễm và đã hồi phục (@eq:lzn-sir). Ở đó cũng vậy, một con số quyết định: với $\rho = \gamma/\beta$, tỉ lệ đang nhiễm tăng chừng nào $S > \rho$. Lúc đầu $S \approx 1$, nên điều kiện là $1/\rho > 1$, và $1/\rho = \beta/\gamma$ là số ca lây nhiễm trung bình do một người gây ra. Đó chính là $R_0$.

Tích phân đầu của @ex:lzn-sir cho $S_\infty - \rho \ln S_\infty = 1 - \rho \ln S_0$ với tỉ lệ cuối cùng $S_\infty$. Với một khởi đầu gần như không có người đang nhiễm, $S_0 \to 1$, đẳng thức này trở thành $S_\infty = e^{-(1 - S_\infty)/\rho}$. Với $z = 1 - S_\infty$, đó chính là @eq:brp-final-size. Với $\rho = \frac13$ và $S_0 = 0.99$, N4 tìm được $S_\infty = 0.0588$, còn xác suất tuyệt chủng với $R_0 = 3$ là $0.0595$.

Vậy hai mô hình thống nhất với nhau về một đợt bùng phát lớn. Chúng khác nhau ở giai đoạn đầu. Các phương trình vi phân cho tỉ lệ đang nhiễm tăng từ bất kỳ giá trị dương nhỏ nào nếu $R_0 > 1$ và gần như mọi người khác đều dễ nhiễm. Chúng mô tả các giá trị trung bình trên nhiều người đang nhiễm. Khi chỉ có vài người, may rủi quyết định, và với xác suất $q$ dịch bệnh kết thúc trước khi các phương trình trở thành một mô tả tốt.
