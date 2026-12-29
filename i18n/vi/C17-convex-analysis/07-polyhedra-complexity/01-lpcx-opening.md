---
title: "Hai góc có thể cách nhau bao xa?"
source: content/C17-convex-analysis/07-polyhedra-complexity/01-lpcx-opening.md
source_hash: "5736b2b1"
translator: agent
reviewed_by: ""
---

Xét khối lập phương $[0, 1]^d$. Nó được cho bởi $2d$ bất đẳng thức $x_i \ge 0$ và $x_i \le 1$, và mỗi bất đẳng thức cho một mặt tối đa. Các đỉnh của nó là $2^d$ vectơ gồm các số $0$ và $1$. Hai đỉnh được nối bởi một cạnh khi và chỉ khi chúng khác nhau ở đúng một tọa độ. Một hành trình từ $0$ đến $\mathbf{1} = (1, \dots, 1)$ cần bao nhiêu cạnh?

Mỗi cạnh đổi một tọa độ, và cả $d$ tọa độ đều phải đổi. Vậy mỗi hành trình từ $0$ đến $\mathbf{1}$ có ít nhất $d$ cạnh. Hành trình $0, e_1, e_1 + e_2, \dots, \mathbf{1}$ có đúng $d$ cạnh (@fig:lpcx-cube). Với hai đỉnh $u$ và $w$ khác nhau ở $k$ tọa độ, cùng lập luận đó cho khoảng cách $k$. Vậy khoảng cách lớn nhất giữa hai đỉnh của khối lập phương là $d$.

## Vì sao khoảng cách quan trọng

Ở mỗi phép xoay, phương pháp đơn hình đi từ một đỉnh sang một đỉnh kề. Nếu đỉnh xuất phát và đỉnh tối ưu cách nhau $k$ cạnh, thì mọi quy tắc xoay đều cần ít nhất $k$ phép xoay. Vậy khoảng cách lớn nhất giữa hai đỉnh là một cận dưới cho số phép xoay của quy tắc tốt nhất từ điểm xuất phát xấu nhất. Khối lập phương có số chiều $d$ và $n = 2d$ mặt tối đa, và khoảng cách đó là $n - d$.

**Giả thuyết Hirsch** phát biểu rằng hai đỉnh bất kỳ của một [[polytope|đa diện lồi]] số chiều $d$ có $n$ mặt tối đa được nối bởi một hành trình có nhiều nhất $n - d$ cạnh. Santos viết rằng Hirsch đã báo giả thuyết này cho Dantzig năm 1957 và đã kiểm tra nó với $n - d \le 4$. Dantzig đưa nó vào cuốn sách năm 1963 của mình [@santos2012, Section 1; @dantzig1963, p. 160].

Câu hỏi ban đầu không phân biệt các [[polyhedron-convex|tập đa diện]] bị chặn và không bị chặn. Klee và Walkup tìm ra một tập đa diện không bị chặn số chiều $4$ với $8$ mặt tối đa và hai đỉnh cách nhau một khoảng $5$ (@exr:lpcx-klee-walkup). Santos tìm ra một đa diện lồi vượt quá cận này (@sec:lpcx-spindles). Cận $n - d$ đúng khi số chiều bằng $2$ (@thm:lpcx-diameter) và đúng cho các đa diện lồi có các đỉnh trong $\{0, 1\}^d$ (@prop:lpcx-zero-one).

Một hành trình theo các cạnh không giống một đường đi ngắn trong không gian. Trong khối lập phương, đoạn thẳng từ $0$ đến $\mathbf{1}$ nằm trong đa diện lồi, nhưng nó không phải là một cạnh: điểm $\frac12 \mathbf{1}$ thỏa mãn cả $2d$ bất đẳng thức một cách ngặt. Khoảng cách chỉ đếm các cạnh.

## Kế hoạch của chương

@sec:lpcx-faces mô tả các mặt bằng các bất đẳng thức chặt và chứng minh bổ đề Farkas dạng afin. @sec:lpcx-hoffman chặn khoảng cách tới một tập đa diện, và @sec:lpcx-bits chặn các số trong các đỉnh của nó. Với các cận này, @sec:lpcx-ellipsoid chứng minh rằng phương pháp ellipsoid giải các quy hoạch tuyến tính trong thời gian đa thức. @sec:lpcx-diameter chứng minh cận trên cho các khoảng cách, và @sec:lpcx-spindles dựng phản ví dụ của Santos. @sec:lpcx-strongly-polynomial liệt kê những gì đã biết về các phương pháp có số bước chỉ phụ thuộc vào $m$ và $n$.

::: check chk:lpcx-opening
1. Trong $[0, 1]^4$, khoảng cách từ $(1, 0, 0, 1)$ đến $(0, 1, 0, 1)$ là bao nhiêu?
2. Có bao nhiêu đỉnh của $[0, 1]^d$ cách $0$ một khoảng đúng bằng $k$?
3. Với hình vuông $[0, 1]^2$, hãy so sánh khoảng cách $n - d$ với số cạnh của hành trình dài nhất không đi qua đỉnh nào hai lần.
:::
