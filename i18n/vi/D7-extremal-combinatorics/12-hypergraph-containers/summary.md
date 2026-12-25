---
title: "Tóm tắt"
source: content/D7-extremal-combinatorics/12-hypergraph-containers/summary.md
source_hash: "f953cc6b"
translator: agent
reviewed_by: ""
---

- Ta đếm các tập không chứa mẫu cấm nào. Các mẫu là các cạnh của một siêu đồ thị, và các tập được đếm là các tập độc lập của nó (@def:hcon-independent).
- Giả sử một danh sách chỉ gồm các đồ thị không chứa tam giác, và mỗi đồ thị không chứa tam giác trên $[n]$ nằm trong một thành viên của danh sách. Khi đó danh sách có ít nhất $2^{n^2/8}$ thành viên (@prop:hcon-many-maximal). Một danh sách các đồ thị có ít tam giác thì có thể ngắn.
- Thuật toán của Kleitman và Winston tìm một phần nhỏ $S$ của một tập độc lập $I$ trong một đồ thị (@alg:hcon-graph-container). Container của $I$ chỉ phụ thuộc vào $S$ (@lem:hcon-graph-container).
- Có không quá $2^{C n^{3/2}}$ đồ thị trên $[n]$ không chứa chu trình độ dài 4 (@thm:hcon-c4-free).
- Bổ đề container cần một siêu đồ thị có các cạnh trải đều: đó là các cận @eq:hcon-condition cho các bậc chung lớn nhất. Khi đó mỗi tập độc lập có một dấu vân tay gồm không quá $(k-1) b$ phần tử và một container bỏ sót ít nhất $\delta r$ đỉnh (@lem:hcon-container).
- Chứng minh có không quá $k$ vòng. Mỗi vòng hoặc loại nhiều đỉnh, hoặc cho một siêu đồ thị có các cạnh nhỏ hơn mà vẫn có nhiều cạnh (@lem:hcon-round).
- Ta dùng bổ đề nhiều lần cho đến khi container có ít cạnh (@cor:hcon-iterate). Với các đồ thị không chứa $H$, các dấu vân tay có không quá $C n^{2 - 1/m_2(H)}$ cạnh, và các container có ít hơn $\varepsilon n^{v(H)}$ bản sao của $H$ (@thm:hcon-containers). Theo tính siêu bão hòa, các container cũng có ít cạnh (@cor:hcon-few-edges).
- Có $2^{\operatorname{ex}(n, H) + o(n^2)}$ đồ thị trên $[n]$ không chứa bản sao nào của $H$ (@thm:hcon-count). Hầu hết các đồ thị không chứa tam giác trở thành đồ thị hai phía nếu ta xóa không quá $\varepsilon n^2$ cạnh thích hợp (@thm:hcon-typical).
- Với $p \ge C n^{-1/m_2(H)}$, với xác suất gần 1, đồ thị con lớn nhất không chứa $H$ của $G(n, p)$ có không quá $(\pi(H) + \varepsilon) p \binom n2$ cạnh (@thm:hcon-random-turan). Với $p = c\, n^{-1/m_2(H)}$ và $c > 0$ nhỏ, khẳng định này sai (@prop:hcon-sharp).
- Tập $[n]$ có $2^{n/2 + o(n)}$ tập con không chứa tổng (@thm:hcon-sum-free).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $F_n(H)$ | số đồ thị trên $[n]$ không chứa $H$ | @sec:hcon-counting |
| $S(I)$ | dấu vân tay của tập độc lập $I$ | @sec:hcon-graphs |
| $A(I)$ | tập các đỉnh còn mở khi thuật toán dừng lại | @sec:hcon-graphs |
| $R$ | số đỉnh còn mở mà tại đó thuật toán dừng lại | @sec:hcon-graphs |
| $f(S)$ | container ứng với dấu vân tay $S$ | @sec:hcon-lemma |
| $V(\mathcal{H})$, $e(\mathcal{H})$ | tập đỉnh và số cạnh của siêu đồ thị $\mathcal{H}$ | @sec:hcon-lemma |
| $\mathcal{H}[U]$ | siêu đồ thị gồm các cạnh của $\mathcal{H}$ nằm trong $U$ | @sec:hcon-lemma |
| $d_{\mathcal{H}}(T)$ | số cạnh của $\mathcal{H}$ chứa tập $T$ | @sec:hcon-lemma |
| $\Delta_\ell(\mathcal{H})$ | số lớn nhất các cạnh cùng chứa một tập gồm $\ell$ đỉnh | @sec:hcon-lemma |
| $\mathcal{T}_n$ | siêu đồ thị của các tam giác trong $K_n$; các đỉnh của nó là các cặp trong $[n]$ | @sec:hcon-lemma |
| $b$, $r$ | hai số trong điều kiện của bổ đề container | @sec:hcon-lemma |
| $\delta$ | hằng số $2^{-k(k+1)}$ của bổ đề container | @sec:hcon-lemma |
| $D_\ell^{(i)}$ | cận cho các bậc trong vòng $i$ của chứng minh | @sec:hcon-proof |
| $m_2(H)$ | 2-mật độ của đồ thị $H$ | @sec:hcon-main |
| $\pi(H)$ | mật độ Turán của $H$ | @sec:hcon-main |
| $V_p$ | tập con ngẫu nhiên của $V$ chứa mỗi phần tử với xác suất $p$ | @sec:hcon-random-turan |
