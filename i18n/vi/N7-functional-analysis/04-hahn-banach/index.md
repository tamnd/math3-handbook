---
title: Định lý Hahn-Banach
source: content/N7-functional-analysis/04-hahn-banach/index.md
source_hash: "01f73c9a"
translator: agent
reviewed_by: ""
---

Trên mặt phẳng, cho $M$ là trục thứ nhất và cho $f(t, 0) = t$. Với mỗi chuẩn $\lVert \cdot \rVert_1$, $\lVert \cdot \rVert_2$ và $\lVert \cdot \rVert_\infty$, ta có $\lVert (t, 0) \rVert = |t|$, nên $f$ có chuẩn $1$ trên $M$. Những phiếm hàm $F(x, y) = x + c y$ nào trên toàn mặt phẳng mở rộng $f$ với cùng chuẩn $1$? Câu trả lời phụ thuộc vào chuẩn. @fig:hahn-opening minh họa điều này.

::: figure fig:hahn-opening {fig=n7-hahn-opening width=0.95}
Các hình cầu đơn vị của $\lVert \cdot \rVert_1$, $\lVert \cdot \rVert_2$ và $\lVert \cdot \rVert_\infty$, cùng các đường thẳng $x + c y = 1$ qua $(1, 0)$ để hình cầu nằm về một phía. Với $\lVert \cdot \rVert_1$, mỗi $c \in [-1, 1]$ cho một đường thẳng như vậy. Với hai chuẩn còn lại, chỉ có $c = 0$. Các đường màu xám là $c = \pm\frac12$.
:::

Phiếm hàm $F$ có chuẩn $1$ đúng khi đường thẳng $F = 1$ chạm hình cầu đơn vị tại $(1, 0)$ và không cắt qua nó. Một góc của hình cầu cho phép cả một đoạn các giá trị $c$. Trong mỗi trường hợp, có ít nhất một mở rộng.

Chương này chứng minh rằng một mở rộng với cùng chuẩn luôn tồn tại, trên mỗi không gian con của mỗi không gian định chuẩn. Đây là định lý Hahn-Banach. Định lý có một dạng giải tích, mở rộng một phiếm hàm nằm dưới một phiếm hàm dưới tuyến tính, và một dạng hình học, tách hai tập lồi bằng một siêu phẳng đóng. Hai dạng này cho phần lớn lý thuyết đối ngẫu của các chương sau. Chúng cho thấy một không gian định chuẩn có đủ phiếm hàm để tách các điểm của nó, một không gian nằm đẳng cự trong song đối ngẫu của nó, và $\ell^\infty$ có một phiếm hàm mà $\ell^1$ không cho.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm mọi mở rộng với cùng chuẩn của một phiếm hàm trong một không gian hữu hạn chiều, bằng khoảng của một bước mở rộng;
- chứng minh định lý Hahn-Banach bằng bổ đề Zorn, và không cần bổ đề này trong một không gian khả li;
- tìm một phiếm hàm đạt chuẩn của một vectơ, và tính khoảng cách tới một không gian con đóng từ linh hóa tử của nó;
- nhúng đẳng cự một không gian định chuẩn vào song đối ngẫu của nó, và nhận bổ sung đầy đủ của nó là một bao đóng trong đó;
- tính phiếm hàm Minkowski của một tập lồi, và tách hai tập lồi bằng một siêu phẳng đóng;
- dựng một giới hạn Banach, và dùng nó để chứng minh rằng đối ngẫu của $\ell^\infty$ lớn hơn $\ell^1$.

## Kiến thức cần có

Từ A2 bạn cần bổ đề Zorn (@thm:fld-zorn), không gian đối ngẫu và ánh xạ lấy giá trị vào không gian song đối ngẫu (@def:dual-space, @def:dual-evaluation-map), và linh hóa tử (@def:dual-annihilator). Từ N3 bạn cần không gian định chuẩn, ánh xạ tuyến tính bị chặn và chuẩn toán tử (@def:nsp-normed-space, @def:nsp-bounded-operator, @def:nsp-operator-norm). Bạn cũng cần các sự kiện về hữu hạn chiều trong @cor:nsp-finite-dim. Từ Chương 1 bạn cần các không gian $\ell^p$, $c$ và $c_0$, bổ sung đầy đủ (@thm:bsp-completion) và các không gian con bù được (@def:bsp-complemented). Từ Chương 3 bạn cần đối ngẫu $X^*$ của một không gian định chuẩn (@def:bop-dual) và đối ngẫu của $\ell^1$, $\ell^p$ và $c_0$.

Các vô hướng là số thực, như trong các chương trước, trừ phần về không gian phức trong Mục 4.2. Một phiếm hàm trên một không gian định chuẩn nghĩa là một phiếm hàm tuyến tính, và ta nói rõ khi nó bị chặn.
