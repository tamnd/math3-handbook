---
title: "Tóm tắt"
source: content/D7-extremal-combinatorics/05-counting-removal/summary.md
source_hash: "d8dfb8bc"
translator: agent
reviewed_by: ""
---

- Một tập các bộ ba sao cho không có 6 điểm nào chứa 3 bộ ba của nó là tuyến tính, nếu bỏ đi không quá $\frac{n}{4}$ bộ ba. Các bộ ba của nó là các tam giác của một đồ thị trong đó mỗi cạnh nằm trong đúng một tam giác (@lem:rmvl-linear và @prop:rmvl-triangles).
- Một tập $A$ gồm các thặng dư modulo một số lẻ $m$, không có ba số hạng lập thành cấp số cộng, cho $m \lvert A \rvert$ bộ ba như vậy trên $3m$ điểm (@prop:rmvl-construction).
- Ba cặp chính quy với các mật độ ít nhất $2 \varepsilon$ chứa nhiều tam giác, và gần nhiều như trong một đồ thị ngẫu nhiên nếu $\varepsilon$ nhỏ so với các mật độ (@lem:rmvl-triangle-counting). Với một đồ thị $H$ tổng quát, số đếm khác con số của đồ thị ngẫu nhiên không quá $\varepsilon \, e(H)$ lần số tất cả các bộ (@thm:rmvl-counting).
- Các cặp chính quy chứa một bản sao của $H$ nếu $\varepsilon$ nhỏ so với $d^{\Delta(H)}$, và điều này đúng cả với $H$ lớn (@lem:rmvl-embedding).
- Một đồ thị có không quá $\delta n^h$ bản sao của $H$ trở thành đồ thị không chứa $H$ sau khi xóa không quá $\varepsilon n^2$ cạnh (@thm:rmvl-triangle-removal cho tam giác, @thm:rmvl-graph-removal cho mọi $H$). Số $\delta$ không thể là một lũy thừa của $\varepsilon$ (@ex:rmvl-power).
- Ta có $f(n; 6, 3) = o(n^2)$ (@thm:rmvl-ruzsa-szemeredi), nhưng các tập của Behrend cho nhiều hơn $n^{2 - \gamma}$ bộ ba với mỗi $\gamma > 0$ và mọi $n$ đủ lớn (@prop:rmvl-lower).
- Các tập con dày của lưới chứa góc (@thm:rmvl-corners), và điều này cho định lý Roth $r_3(n) = o(n)$ (@cor:rmvl-roth).
- Một đồ thị không chứa $H$ có gần $t_r(n)$ cạnh, trong đó $\chi(H) = r + 1$, thì gần $T_r(n)$ (@thm:rmvl-stability).
- Đẳng thức $\operatorname{ex}(n, H) = t_r(n)$ đúng với mọi $n$ đủ lớn khi và chỉ khi $H$ có một cạnh tới hạn (@thm:rmvl-critical). Các chu trình lẻ và các bánh xe có vành là chu trình lẻ là những ví dụ.
- Một số lượng cố định các đỉnh ngẫu nhiên phân biệt được các đồ thị không có tam giác với các đồ thị $\varepsilon$-xa tính chất không có tam giác (@thm:rmvl-tester). Số cạnh cũng có thể kiểm tra được, nhưng chỉ với sai lầm hai phía (@prop:rmvl-sample và @exr:rmvl-edge-test).
- Một phép tìm kiếm dùng các giá trị với những số nhỏ hơn tìm ra $r_3(n)$ với $n \le 24$, chẳng hạn $r_3(9) = 5$ và $r_3(24) = 10$ (@alg:rmvl-progression-free).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f(n; v, e)$ | số lớn nhất các bộ ba trên $n$ điểm sao cho không có tập nào gồm không quá $v$ điểm chứa $e$ bộ ba | @sec:rmvl-opening |
| $G_S$ | đồ thị của các bộ ba của $S$ | @sec:rmvl-opening |
| $r_3(n)$ | kích thước của tập con lớn nhất của $\{1, \dots, n\}$ không có ba số hạng lập thành cấp số cộng | @sec:rmvl-ruzsa-szemeredi |
| $[n]^2$ | lưới gồm các điểm $(x, y)$ với $1 \le x, y \le n$ | @sec:rmvl-corners |
| $K_r^+(t)$ | đồ thị $K_r(t)$ thêm một cạnh nằm bên trong một phần | @sec:rmvl-critical |
