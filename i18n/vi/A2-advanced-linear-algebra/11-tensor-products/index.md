---
title: Tích tensor
source: content/A2-advanced-linear-algebra/11-tensor-products/index.md
source_hash: "f998dcf4"
translator: agent
reviewed_by: ""
---

Tích vô hướng, tích của hai ma trận và tích của hai đa thức đều tuyến tính theo từng thừa số khi thừa số kia được cố định. Một ánh xạ như vậy là song tuyến tính, và nó không phải là một ánh xạ tuyến tính trên các cặp: nếu bạn nhân đôi cả hai thừa số thì tích tăng lên bốn lần.

Tích tensor khắc phục điều này. Với hai không gian $V$ và $W$, nó cho một không gian mới $V \otimes W$ và một ánh xạ song tuyến tính $(v, w) \mapsto v \otimes w$ sao cho mọi ánh xạ song tuyến tính trên $V \times W$ trở thành một ánh xạ tuyến tính trên $V \otimes W$. Nếu $V$ có một cơ sở $e_1, \dots, e_m$ và $W$ có một cơ sở $f_1, \dots, f_n$, thì $mn$ tensor $e_i \otimes f_j$ lập thành một cơ sở của $V \otimes W$, và một phần tử của $V \otimes W$ là một bảng gồm $mn$ số. @fig:tp-opening cho thấy chín tensor cơ sở với $m = n = 3$, và bảng của một tensor $v \otimes w$.

::: figure fig:tp-opening {fig=a2-tp-opening width=0.95}
(a) Chín tensor cơ sở $e_i \otimes f_j$ của $F^3 \otimes F^3$: hàng $i$ ứng với $e_i$ và cột $j$ ứng với $f_j$. (b) Các hệ số của $v \otimes w$ với $v = (1, 2, -1)$ và $w = (2, 0, 3)$: ô $(i, j)$ chứa $v_i w_j$. Mỗi hàng là một bội của $w$ và mỗi cột là một bội của $v$, nên bảng là một ma trận hạng 1. Các ô đậm hơn chứa các số lớn hơn.
:::

Chủ đề thứ nhất của chương là hạng của một tensor, số nhỏ nhất các số hạng $v \otimes w$ có tổng bằng nó. Với các bảng hai chỉ số, đó là hạng của một ma trận. Với các bảng ba chỉ số, nó là một số khó hơn, và nó đo chi phí của một ánh xạ song tuyến tính. Tích của hai ma trận $2 \times 2$ có một tensor hạng 7, không phải 8, và đây là cách Strassen nhân các ma trận $n \times n$ với khoảng $n^{2.81}$ phép tính vào năm 1969.

Chủ đề thứ hai là tích tensor thống nhất các cách xây dựng của cuốn sách này. Một ánh xạ tuyến tính từ $V$ vào $W$ là một tensor trong $V^{*} \otimes W$, và tích Kronecker của hai ma trận là ma trận của một tích tensor các ánh xạ. Tích tensor với $\mathbb{C}$ biến một không gian thực thành một không gian phức.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu tính chất phổ dụng của tích tensor, xây dựng $V \otimes W$ như một thương của một không gian tự do, và chứng minh rằng nó duy nhất sai khác một đẳng cấu duy nhất;
- tính toán với cơ sở $e_i \otimes f_j$, đọc một tensor trong $V \otimes W$ như một ma trận, và tìm hạng của nó;
- lập tích Kronecker của hai ma trận, và tính định thức, vết, nghịch đảo và các trị riêng của nó từ các đại lượng tương ứng của các thừa số;
- viết lại $AXB = C$ hoặc $AX + XB = C$ thành một hệ tuyến tính với một ma trận Kronecker;
- đồng nhất $V^{*} \otimes W$ với $\operatorname{Hom}(V, W)$, và tính vết như một phép co;
- lập phức hóa của một không gian thực và của một toán tử thực, và tìm các mặt phẳng bất biến thực mà các trị riêng phức của nó cho ra;
- viết tích của hai ma trận $2 \times 2$ bằng bảy phép nhân, và giải thích hạng của một tensor chặn số mũ $\omega$ như thế nào.

## Kiến thức cần có

Từ Chương 1 bạn cần [[vector-space|không gian vectơ]] trên một [[field|trường]], [[basis|cơ sở]] và [[dimension|số chiều]]. Bạn cũng cần không gian $\operatorname{Hom}(V, W)$ các [[linear-map|ánh xạ tuyến tính]] cùng số chiều của nó (@prop:fld-dim-hom), và sự kiện một ánh xạ tuyến tính có thể nhận giá trị bất kỳ trên một cơ sở (@thm:fld-free-on-basis). @sec:tp-construction dựng tích tensor như một không gian thương, với tính chất phổ dụng của thương từ Chương 2 (@def:quo-quotient-space, @thm:quo-universal). @sec:tp-bases và @sec:tp-hom dùng không gian đối ngẫu và cơ sở đối ngẫu của Chương 3 (@def:dual-space, @thm:dual-basis). Từ Chương 4 bạn cần dạng tam giác của một ma trận phức (@thm:inv-triangularization) và các mặt phẳng bất biến của một toán tử thực (@prop:inv-real-invariant).

Từ A1 bạn cần [[matrix-product|tích các ma trận]] và phép nhân theo khối (@prop:block-product), [[rank-of-matrix|hạng]] của một ma trận, [[determinant|định thức]] với quy tắc tích (@thm:det-product), [[trace|vết]], [[permutation-matrix|ma trận hoán vị]], và các trị riêng phức của một ma trận thực (@prop:eig-conjugate). @sec:tp-rank đếm số phép tính bằng ký hiệu O lớn của D1 và giải một hệ thức truy hồi thuộc loại mà phương pháp chia để trị sinh ra.
