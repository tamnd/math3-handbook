---
title: "Định lý Mantel và định lý Turán"
source: content/D3-graph-theory/08-turan/index.md
source_hash: "fe0cac27"
translator: agent
reviewed_by: ""
---

Một đồ thị trên $n$ đỉnh có thể có bao nhiêu cạnh nếu nó không có tam giác? Chia các đỉnh thành hai nửa và nối mỗi đỉnh của nửa này với mỗi đỉnh của nửa kia. Đồ thị này có $n^2/4$ cạnh và không có tam giác, và năm 1907 Mantel đã chứng minh rằng không đồ thị nào làm tốt hơn. Turán đặt cùng câu hỏi đó cho $K_{r+1}$ thay cho tam giác. Câu trả lời là đồ thị của @fig:tur-opening và các đồ thị họ hàng của nó: chia các đỉnh thành $r$ phần có kích thước gần bằng nhau, và nối mỗi cặp đỉnh nằm ở hai phần khác nhau.

::: figure fig:tur-opening {fig=d3-tur-opening width=0.42}
Đồ thị Turán $T_3(9)$: ba phần, mỗi phần ba đỉnh, với đủ 27 cạnh giữa các phần khác nhau. Nó không có $K_4$, và mọi đồ thị trên chín đỉnh có nhiều cạnh hơn đều chứa một đồ thị con như vậy.
:::

Hai định lý này mở đầu lý thuyết đồ thị cực trị. Với một đồ thị cố định $H$, số cực trị $\operatorname{ex}(n, H)$ là số cạnh lớn nhất của một đồ thị trên $n$ đỉnh không chứa bản sao nào của $H$. Chương này tìm $\operatorname{ex}(n, K_{r+1})$ theo năm cách, rồi hỏi điều gì xảy ra gần các đồ thị cực trị, và với các đồ thị $H$ khác. Câu trả lời phụ thuộc vào sắc số của $H$. Nếu $\chi(H) \ge 3$, định lý Erdős-Stone cho $\operatorname{ex}(n, H)$ với sai số $o(n^2)$. Nếu $H$ là đồ thị hai phía, số cực trị là $o(n^2)$, và bậc thực sự của nó thường chưa được biết.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh định lý Mantel theo ba cách, kèm trường hợp đẳng thức, và đếm số tam giác khi vượt quá cận;
- tính đồ thị Turán $T_r(n)$ và số cạnh $t_r(n)$ của nó, và chứng minh định lý Turán bằng quy nạp và bằng phép đối xứng hóa Zykov;
- chứng minh chặn Caro-Wei bằng một thứ tự ngẫu nhiên, và suy ra định lý Turán từ nó và từ định lý Motzkin-Straus;
- chứng minh rằng một đồ thị không có tam giác và có bậc nhỏ nhất lớn hơn $2n/5$ là đồ thị hai phía;
- chặn $\operatorname{ex}(n, K_{s,t})$ bằng cách đếm hai cách, và dựng các đồ thị không có chu trình 4 đỉnh từ một mặt phẳng xạ ảnh;
- phát biểu định lý Erdős-Stone và dùng nó để tìm $\operatorname{ex}(n, H)$ với sai số $o(n^2)$.

## Kiến thức cần có

Từ D1 bạn cần [[subgraph|các đồ thị con]], [[clique|các clique]] và [[independent-set|các tập độc lập]] cùng $\omega(G)$ và $\alpha(G)$ (@def:col-clique-independent), phần bù của một đồ thị (@def:complement-graph), [[complete-bipartite-graph|các đồ thị hai phía đầy đủ]] (@def:graph-complete-bipartite) và phép kiểm tra chu trình lẻ cho đồ thị hai phía (@thm:bipartite-odd-cycle). Bạn cũng cần kỳ vọng của một biến ngẫu nhiên, tính tuyến tính của nó, và nguyên lý mômen thứ nhất (@thm:linearity-expectation-finite, @prop:dp-first-moment). Từ A1 bạn cần bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz), các dạng toàn phương (@def:quadratic-form) và các trường (@def:field). Từ Chương 5 bạn cần các đồ thị không có tam giác với nhiều màu (@cor:vcol-triangle-free) để đối chiếu với định lý ổn định.
