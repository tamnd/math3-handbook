---
title: "Quay và co giãn: dạng lượng giác"
source: content/S23-vectors-and-complex-numbers/08-polar-form/index.md
source_hash: "dda70158"
translator: agent
reviewed_by: ""
---

Lấy tam giác có các đỉnh $1$, $2$ và $2 + i$, rồi nhân mỗi đỉnh với $1 + i$. Các đỉnh mới là $1 + i$, $2 + 2i$ và $1 + 3i$ (@fig:polar-opening). Tam giác mới có cùng hình dạng với tam giác cũ. Đó chính là tam giác cũ được quay quanh $0$ một góc $\pi/4$, tức là $45^\circ$, rồi được giãn ra theo hệ số $\sqrt{2}$.

::: figure fig:polar-opening {fig=s23-polar-opening width=0.5}
Tam giác $T$ và ảnh $(1 + i)T$ của nó. Phép nhân với $1 + i$ quay mỗi điểm quanh $0$ một góc $\pi/4$ và nhân khoảng cách từ điểm đó đến $0$ với $\sqrt{2}$.
:::

Ở Chương 7, tổng của hai số phức là tổng của hai vectơ, như ở Chương 1. Còn tích thì chưa có hình ảnh nào. Chương này cho tích một hình ảnh. Ta mô tả mỗi số phức bằng khoảng cách từ nó đến $0$ và hướng của nó. Theo cách mô tả này, phép nhân là quay và co giãn, như tam giác trên cho thấy.

## Mục tiêu

Học xong chương này, bạn có thể:

1. tìm các acgumen và acgumen chính của một số phức khác $0$;
2. viết một số phức dưới dạng lượng giác, và đổi một dạng lượng giác về dạng $a + bi$;
3. nhân và chia các số phức ở dạng lượng giác, và giải thích tích như một phép quay kèm một phép co giãn;
4. quay một điểm quanh một tâm bất kỳ một góc cho trước, và tìm các đỉnh của hình vuông và tam giác đều;
5. tránh ba cái bẫy của acgumen chính: miền giá trị của nó, hàm arctan, và acgumen của một tích.

## Kiến thức cần có

Bạn cần Chương 6 và Chương 7: [[complex-number|số phức]], [[complex-plane|mặt phẳng phức]], [[complex-conjugate|số phức liên hợp]] và [[modulus|môđun]]. Từ các tập trước, bạn cần sin và côsin của một góc bất kỳ, góc đo bằng radian, và các công thức cộng
$$ \cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta, \qquad \sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta. $$ {#eq:polar-addition}
Trong chương này góc đo bằng radian, nên $\pi$ là $180^\circ$. Đôi khi ta ghi thêm số đo bằng độ.

::: note {for=teachers}
Mục 1 định nghĩa acgumen là một góc bất kỳ chỉ hướng của số phức, rồi chọn một giá trị trong $(-\pi, \pi]$. Đây là quy ước của Mathlib và của phần lớn máy tính cầm tay, nhưng một số sách giáo khoa dùng $[0, 2\pi)$. Học sinh đã học theo miền kia cần @pit:polar-arg-range và @exr:polar-arg-traps. Lấy arctan của $b/a$ ở sai góc phần tư là lỗi thường gặp nhất trong các bài kiểm tra. Mục 3 là trọng tâm của chương: các công thức cộng chứng minh rằng phép nhân là quay và co giãn. Mục 4 dùng điều này cho các phép quay, và chuẩn bị cho các đa giác đều ở Chương 10.
:::
