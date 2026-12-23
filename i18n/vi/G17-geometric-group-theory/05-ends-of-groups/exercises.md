---
title: "Bài tập"
source: content/G17-geometric-group-theory/05-ends-of-groups/exercises.md
source_hash: "61da0402"
translator: agent
reviewed_by: ""
---

::: exercise exr:gend-comb {level=1}
*Đồ thị lược* có các đỉnh $(m, j)$ với các số nguyên $m, j \geq 0$. Các cạnh nối $(m, 0)$ với $(m + 1, 0)$ và $(m, j)$ với $(m, j + 1)$. Tìm mọi đầu của đồ thị lược. Những đầu nào là điểm cô lập của không gian các đầu?
:::

::: exercise exr:gend-prism {level=1}
Dùng các tập đỉnh hữu hạn, và không dùng định lý nào của chương này, chứng tỏ rằng $\mathbb{Z} \times \mathbb{Z}/5$ có hai đầu.
:::

::: exercise exr:gend-free-parts {level=1}
Cho $X$ là đồ thị Cayley của $F_r$ với một cơ sở có $r \geq 2$ phần tử. Đồ thị $X$ có bao nhiêu thành phần liên thông sau khi ta bỏ mọi đỉnh có độ dài không quá $n$? Với $F_2$, chứng tỏ rằng số này là $4 \cdot 3^n$. Số này là bao nhiêu nếu ta chỉ bỏ các đỉnh có độ dài nhỏ hơn $n$, với $n \geq 1$?
:::

::: exercise exr:gend-ladder {level=1}
Cho $A$ là một lát cắt của đồ thị thang, tức là đồ thị của $\mathbb{Z} \times \mathbb{Z}/2$ trong @ex:gend-narrow. Chứng tỏ rằng $A$ không hẹp nếu có một bậc thang nằm trong $\partial A$. Tìm mọi lát cắt hẹp.
:::

::: exercise exr:gend-finite-normal {level=2}
Cho $N$ là một nhóm con chuẩn tắc hữu hạn của nhóm hữu hạn sinh $G$. Chứng tỏ rằng $\operatorname{Ends}(G)$ và $\operatorname{Ends}(G/N)$ đồng phôi với nhau, và mỗi phần tử của $N$ cố định mỗi đầu của $G$.
:::

::: exercise exr:gend-no-group {level=2}
Tìm một đồ thị hữu hạn địa phương có hai đầu mà không có nhóm nào tác động lên nó với hữu hạn quỹ đạo đỉnh.
:::

::: exercise exr:gend-torsion {level=2}
Chứng tỏ rằng một nhóm hữu hạn sinh vô hạn trong đó mỗi phần tử có cấp hữu hạn thì không có hai đầu. Bây giờ cho $G$ có hai đầu. Chứng tỏ rằng các phần tử cấp hữu hạn tạo thành một nhóm con khi và chỉ khi $G$ cố định cả hai đầu.
:::

::: exercise exr:gend-hyperbolic-plane {level=2}
Chứng tỏ rằng $\mathbb{H}^2$ có một đầu.
:::

::: exercise exr:gend-bs {level=3}
Chứng tỏ rằng $BS(1, 2)$ có một đầu. Dùng các cặp $(k, d)$ của @sec:wmet-gallery và các tập hữu hạn $Q_n$ gồm các cặp với $|k| \leq n$, $|d| \leq n$ và $2^nd \in \mathbb{Z}$.
:::

::: exercise exr:gend-free-product {level=3}
Cho $G_1$ và $G_2$ là các nhóm hữu hạn sinh không tầm thường và không phải cả hai đều có cấp $2$. Chứng tỏ rằng $G_1 * G_2$ có vô số đầu.
:::

::: exercise exr:gend-normal {level=3}
Cho $G$ là một nhóm hữu hạn sinh với một nhóm con chuẩn tắc hữu hạn sinh $N$, trong đó $N$ vô hạn và có chỉ số vô hạn. Chứng tỏ rằng $G$ có một đầu.
:::

::: exercise exr:gend-dunwoody {level=4 source=dunwoody1982}
Cho $X$ là một đồ thị liên thông mà các đỉnh có thể có vô số cạnh. Giả sử có một tập đỉnh $A$ sao cho $\partial A$ hữu hạn và cả $A$ lẫn $A^*$ đều chứa một tia. Chứng tỏ rằng có một tập $A$ như vậy lồng nhau với mọi tập $gA$, trong đó $g$ là một tự đẳng cấu của $X$. Suy ra rằng các cặp $\{ gA, gA^* \}$ là các cạnh của một cây mà các tự đẳng cấu của $X$ tác động lên.
:::

::: exercise exr:gend-extra-generator {level=2 compute=true}
Lấy $\mathbb{Z}/2 * \mathbb{Z}/3$ với các phần tử sinh $c$, $u$ và $cu$. Tính các lát cắt hẹp qua mỗi cạnh tại $1$ trong hình cầu $B(9)$. Sau đó tìm $k$ và mọi lát cắt hẹp của đồ thị vô hạn, kèm một chứng minh.
:::

::: exercise exr:gend-lean-corners {level=2 lean=true}
Chứng minh bất đẳng thức của @lem:gend-corners trong Lean cho hai tập đỉnh của một đồ thị hữu hạn.
:::

## Cùng trao đổi

1. Hãy giải thích mà không dùng công thức vì sao một nhóm không thể có đúng ba đầu, mặc dù một đồ thị thì có thể.
2. Một bản đồ đường bộ có những chỗ mà chỉ ít con đường cắt ngang một đường vạch. Một đường vạch như vậy có những tính chất nào của các lát cắt hẹp, và những tính chất nào có thể không đúng trong một bản đồ hữu hạn?
