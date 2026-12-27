---
title: "Tóm tắt"
source: content/C7-combinatorial-optimization/09-submodular-functions/summary.md
source_hash: "8e551e2c"
translator: agent
reviewed_by: ""
---

- Một hàm trên các tập hợp là dưới môđun nếu giá trị tăng thêm của một phần tử không tăng khi tập lớn lên (@def:subm-submodular, @prop:subm-diminishing). Lát cắt, hàm phủ, hạng và entropy là các ví dụ (@ex:subm-families).
- Thuật toán tham lam tìm $wx$ lớn nhất trên đa diện cơ sở. Các góc của đa diện này đến từ các thứ tự của các phần tử, và chúng nguyên nếu $f$ nguyên (@thm:subm-greedy).
- Mở rộng Lovász lồi khi và chỉ khi $f$ dưới môđun, và giá trị nhỏ nhất của nó trên hình lập phương bằng giá trị nhỏ nhất của $f$ trên các tập (@thm:subm-convex).
- Giá trị $f(S)$ nhỏ nhất là $x^-(E)$ lớn nhất trên đa diện cơ sở. Vậy một điểm $x$ chứng minh được rằng một tập có giá trị nhỏ nhất (@thm:subm-min-max). Có thể tìm một tập có giá trị nhỏ nhất trong thời gian đa thức, theo một định lý được phát biểu kèm nguồn (@prop:subm-polynomial).
- Dấu của các tọa độ của điểm có chuẩn nhỏ nhất cho tập bé nhất và tập lớn nhất trong các tập có giá trị nhỏ nhất (@thm:subm-minimum-norm).
- Từ một điểm gần nó, các tọa độ đã sắp xếp cho một tập có giá trị lớn hơn giá trị nhỏ nhất không quá $\sqrt{n \varepsilon / 2}$ (@prop:subm-rounding). Với các số nguyên, điều này cho một phương pháp chính xác (@alg:subm-minimum-norm).
- Với hai hàm dưới môđun, tổng chung lớn nhất là giá trị nhỏ nhất của $f_1(S) + f_2(E \setminus S)$ (@thm:subm-polymatroid-intersection).
- Giữa một hàm dưới môđun và một hàm trên môđun nhỏ hơn có một hàm môđun, và hàm này nguyên nếu cả hai hàm nguyên (@thm:subm-discrete-separation).
- Giá trị lớn nhất với nhiều nhất $k$ phần tử thì khó tìm (@prop:subm-coverage-hard). Với một hàm $f$ đơn điệu, cách chọn tham lam đạt ít nhất $1 - 1/e$ lần giá trị này (@thm:subm-greedy-max).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P(f)$ | các vectơ $x$ có $x(S) \le f(S)$ với mọi $S$ | @sec:subm-base |
| $B(f)$ | đa diện cơ sở của $f$: các $x$ trong $P(f)$ có $x(E) = f(E)$ | @sec:subm-base |
| $E_i$ | tập gồm $i$ phần tử đầu tiên của một thứ tự của $E$ | @sec:subm-base |
| $\hat f$ | mở rộng Lovász của $f$ | @sec:subm-lovasz-extension |
| $x^-(S)$ | tổng của các $x_e$ âm với $e \in S$ | @sec:subm-minimization |
| $x^*$ | điểm có chuẩn nhỏ nhất của $B(f)$ | @sec:subm-minimum-norm |
| $\varepsilon$ | khe đối ngẫu của một điểm của $B(f)$ | @sec:subm-minimum-norm |
| $\operatorname{opt}$ | giá trị $f(S)$ lớn nhất với nhiều nhất $k$ phần tử trong $S$ | @sec:subm-maximization |
