---
title: Tóm tắt
source: content/D4-probabilistic-method/06-dependent-random-choice/summary.md
source_hash: "040089fd"
translator: agent
reviewed_by: ""
---

- Lựa chọn ngẫu nhiên phụ thuộc lấy lân cận chung $A$ của vài đỉnh ngẫu nhiên. Một tập $S$ nằm trong $A$ với xác suất $(\lvert N(S) \rvert / n)^t$, nên các tập có ít đỉnh kề chung hiếm khi nằm trong $A$.
- Nếu $d^t / n^{t-1} - \binom{n}{r} (m/n)^t \ge a$ thì một đồ thị có $n$ đỉnh và bậc trung bình $d$ có một tập $U$ gồm ít nhất $a$ đỉnh trong đó mỗi $r$ đỉnh có ít nhất $m$ đỉnh kề chung. Chứng minh xóa một đỉnh khỏi mỗi tập xấu trong $A$.
- Nếu mỗi $r$ đỉnh của một tập $U$ với $\lvert U \rvert \ge \max(a, r)$ có $a + b$ đỉnh kề chung thì một ánh xạ tham lam nhúng được $H$. Ở đây $H$ là đồ thị hai phía với hai phần có $a$ và $b$ đỉnh, và mỗi đỉnh của phần thứ hai có không quá $r$ đỉnh kề.
- Một đồ thị hai phía $H$ như vậy có $h$ đỉnh thì $\operatorname{ex}(n, H) < h \, n^{2 - 1/r}$. Với $K_{s,t}$, bổ đề cho cận của Kővári, Sós và Turán sai khác một thừa số hằng khoảng 2.
- Mỗi đồ thị hai phía $H$ có $n$ đỉnh và bậc lớn nhất $\Delta$ có $r(H) \le \Delta \, 2^{\Delta + 3} n$. Chứng minh giữ lại các tập xấu và lái phép nhúng tránh chúng. Với các hình lập phương, $r(Q_d) \le d \, 2^{2d+3}$.
- Một đồ thị có $n$ đỉnh và $\varepsilon n^2$ cạnh chứa phép chia nhỏ bậc 1 của $K_k$ với mỗi $k \le \varepsilon^{3/2} \sqrt{n}$. Alon, Krivelevich và Sudakov đạt tới cấp $\varepsilon \sqrt{n}$.
- Với $r = 2$, bổ đề không cho gì với các đồ thị có ít hơn $n^{3/2}/2$ cạnh. Cận của Erdős cho đồ thị suy biến và cận $r(Q_d) = O(2^d)$ là các giả thuyết.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N(S)$ | lân cận chung của một tập đỉnh $S$ | @sec:drch-opening |
| $r(H)$ | số Ramsey của một đồ thị $H$ | @sec:drch-ramsey |
| $Q_d$ | hình lập phương chiều $d$, có $2^d$ đỉnh | @sec:drch-ramsey |
