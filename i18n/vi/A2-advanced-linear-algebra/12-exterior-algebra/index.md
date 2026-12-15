---
title: Đại số đa tuyến tính và đại số ngoài
source: content/A2-advanced-linear-algebra/12-exterior-algebra/index.md
source_hash: "c15a311d"
translator: agent
reviewed_by: ""
---

Hai vectơ $u$ và $v$ trong mặt phẳng căng ra một hình bình hành, và $\det[u \; v]$ là diện tích có dấu của nó. Hai vectơ trong không gian cũng căng ra một hình bình hành, nhưng không định thức nào của A1 cho diện tích của nó. Chương này dựng một đối tượng $u \wedge v$, tích ngoài của $u$ và $v$, ghi lại hình bình hành đó: mặt phẳng của nó, diện tích của nó và chiều quay của nó. @fig:wedge-opening cho thấy đối tượng này trong mặt phẳng, nơi $u \wedge v$ bằng số $\det[u \; v]$ nhân với một phần tử cố định $e_1 \wedge e_2$.

::: figure fig:wedge-opening {fig=a2-wedge-opening width=0.95}
Tích ngoài của hai vectơ phẳng. (a) $u = (2, 0.5)$ và $v = (0.7, 1.6)$ căng ra một hình bình hành có diện tích $2.85$, và chiều quay từ $u$ sang $v$ ngược chiều kim đồng hồ, nên $u \wedge v = 2.85\, e_1 \wedge e_2$. (b) Theo thứ tự kia, chiều quay thuận chiều kim đồng hồ, và $v \wedge u = -u \wedge v$.
:::

Tích ngoài tuân theo các quy tắc của định thức: nó đa tuyến tính và thay phiên. Lũy thừa ngoài $\Lambda^k V$ đối với các ánh xạ thay phiên cũng như tích tensor của Chương 11 đối với các ánh xạ song tuyến tính. Các phần tử của nó là các tổng của các tích ngoài $v_1 \wedge \dots \wedge v_k$, và nó có số chiều $\binom{n}{k}$ khi $\dim V = n$.

Với $k = n$, không gian $\Lambda^n V$ là một đường thẳng, và một ánh xạ tuyến tính $T$ tác động lên nó bằng phép nhân với số $\det T$. Điều này định nghĩa định thức mà không cần tọa độ. Một không gian con $k$ chiều được mô tả, sai khác một thừa số, bởi một phần tử của $\Lambda^k V$, mà các tọa độ của nó là các tọa độ Plücker. Một tích trong trên $V$ cho một tích trong trên $\Lambda^k V$, trong đó độ dài của một tích ngoài là một thể tích, và toán tử sao Hodge chứa tích có hướng của A1. Mục cuối dựng các lũy thừa đối xứng, mà các phần tử là các đa thức.

## Mục tiêu

Học xong chương này, bạn có thể:

- làm việc với các ánh xạ đa tuyến tính thay phiên và với tính chất phổ dụng của $\Lambda^k V$;
- viết $v_1 \wedge \dots \wedge v_k$ trong cơ sở $e_S$ bằng các định thức con $k \times k$ của $[v_1 \; \cdots \; v_k]$;
- định nghĩa định thức của một toán tử qua tác động của nó lên $\Lambda^n V$, và dùng nó để chứng minh quy tắc tích và công thức Cauchy-Binet;
- kiểm tra tính độc lập của các vectơ bằng một tích ngoài, và kiểm tra một 2-vectơ bằng các hệ thức Plücker;
- tính các thể tích $k$ chiều và toán tử sao Hodge trong $\mathbb{R}^n$;
- lập các lũy thừa đối xứng của một không gian và tìm số chiều của chúng.

## Kiến thức cần có

Từ Chương 11 bạn cần tích tensor và tính chất phổ dụng của nó (@def:tp-tensor-product, @thm:tp-universal) và cơ sở của nó (@thm:tp-basis). Từ Chương 2 bạn cần không gian thương và tính chất phổ dụng của nó (@def:quo-quotient-space, @thm:quo-universal), và từ Chương 3 bạn cần không gian đối ngẫu (@def:dual-space). Từ Chương 1 bạn cần [[basis|cơ sở]] và [[dimension|số chiều]] trên một [[field|trường]] bất kỳ, và sự kiện một ánh xạ tuyến tính có thể nhận giá trị bất kỳ trên một cơ sở (@thm:fld-free-on-basis).

Từ A1 bạn cần [[determinant|định thức]]: các quy tắc của nó (@def:determinant), công thức với các hoán vị (@thm:det-formula) và quy tắc tích (@thm:det-product). Bạn cũng cần [[permutation-sign|dấu của một hoán vị]] (@def:permutation-sign), [[cross-product|tích có hướng]] (@def:cross-product), [[inner-product|tích trong]] và [[orthonormal-basis|cơ sở trực chuẩn]], và thể tích tính từ $A^{\mathsf T} A$ (@prop:lsq-gram-determinant).
