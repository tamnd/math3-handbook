---
title: "Tóm tắt"
source: content/C7-combinatorial-optimization/08-matroids/summary.md
source_hash: "9a80fb49"
translator: agent
reviewed_by: ""
---

- Hàm hạng của một matroid cho kích thước lớn nhất của một tập con độc lập (@def:mati-rank). Ba tiên đề mô tả các hàm như vậy, và tiên đề thứ ba là tính dưới môđun (@thm:mati-rank-axioms).
- Một tập độc lập thêm một phần tử chứa nhiều nhất một mạch. Các phần tử của mạch này là những phần tử mà ta có thể trao đổi (@lem:mati-unique-circuit).
- Các phần bù của các cơ sở là các cơ sở của matroid đối ngẫu (@thm:mati-dual). Với một đồ thị phẳng đã vẽ, liên thông, đó là matroid của đồ thị đối ngẫu (@prop:mati-planar-dual).
- Các bất đẳng thức $x \ge 0$ và $x(S) \le r(S)$ mô tả đa diện matroid, và thuật toán tham lam cho một nghiệm đối ngẫu nguyên (@thm:mati-polytope).
- Với hai matroid, kích thước lớn nhất của một tập độc lập chung là giá trị nhỏ nhất của $r_1(S) + r_2(E \setminus S)$ (@thm:mati-intersection). Điều này quyết định có hay không một cây có các màu khác nhau (@cor:mati-rainbow).
- Một đường đi ngắn nhất trong đồ thị trao đổi làm cho một tập độc lập chung lớn thêm. Khi không có đường đi nào, lần tìm kiếm cuối cho tập $S$ (@alg:mati-intersection, @thm:mati-algorithm).
- Các hợp của những tập độc lập của nhiều matroid tạo thành một matroid (@thm:mati-union). Điều này cho ta biết một đồ thị có bao nhiêu cây khung rời nhau (@thm:mati-tree-packing) và cần bao nhiêu rừng để phủ nó (@thm:mati-arboricity).
- Các bất đẳng thức của hai matroid gộp lại mô tả các tập độc lập chung của chúng (@thm:mati-intersection-polytope). Với ba matroid, điều này sai (@ex:mati-three-polytopes).
- Một cơ sở chung là nặng nhất khi và chỉ khi có thể tách các trọng số sao cho nó là một cơ sở nặng nhất trong mỗi matroid (@thm:mati-weight-splitting).
- Với ba matroid, bài toán là NP-đầy đủ (@prop:mati-three).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $r(S)$ | hạng của một tập $S$ trong một matroid; $r_1$, $r_2$ cho hai matroid | @sec:mati-rank |
| $S + e$, $S - e$ | tập $S$ sau khi thêm hoặc bỏ phần tử $e$ | @sec:mati-rank |
| $c(S)$ | số thành phần của đồ thị $(V, S)$ | @sec:mati-rank |
| $M^*$ | matroid đối ngẫu của $M$ | @sec:mati-dual |
| $r^*(S)$ | hạng của một tập $S$ trong matroid đối ngẫu | @sec:mati-dual |
| $M \setminus S$ | kết quả của phép xóa các phần tử của $S$ trong matroid $M$ | @sec:mati-dual |
| $M / S$ | kết quả của phép co các phần tử của $S$ trong matroid $M$ | @sec:mati-dual |
| $x(S)$ | tổng của các $x_e$ với $e \in S$ | @sec:mati-polytope |
| $M_1 \vee M_2$ | hợp của hai matroid | @sec:mati-union |
| $E[U]$ | tập các cạnh có cả hai đầu trong $U$ | @sec:mati-union |
