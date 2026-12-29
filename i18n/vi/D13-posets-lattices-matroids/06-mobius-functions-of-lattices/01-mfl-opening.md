---
title: "Một tổng dài với một đáp số ngắn"
source: content/D13-posets-lattices-matroids/06-mobius-functions-of-lattices/01-mfl-opening.md
source_hash: "84f4e052"
translator: agent
reviewed_by: ""
---

Trong chương này mỗi dàn đều hữu hạn. Vậy nó có một phần tử nhỏ nhất $\hat{0}$ và một phần tử lớn nhất $\hat{1}$, và [[mobius-function-poset|hàm Möbius]] $\mu = \zeta^{-1}$ của Chương 9 của D2 được định nghĩa trên nó (@def:mob-mobius). Các giá trị $\mu(s, t)$ được cho với $s \le t$, và ta làm việc trên các số hữu tỉ. Mục này tính một giá trị theo hai cách, một cách dài và một cách ngắn.

## Hệ thức truy hồi trên các phân hoạch của bốn điểm

Lấy [[partition-lattice|dàn phân hoạch]] $\Pi_4$ của tập $\{1, 2, 3, 4\}$, sắp theo quan hệ mịn hơn (@def:mob-partition-lattice). Ta gọi tên một phân hoạch bằng các khối có nhiều hơn một phần tử của nó. Vậy $12$ là phân hoạch $\{\{1, 2\}, \{3\}, \{4\}\}$, và $13|24$ có hai khối $\{1, 3\}$ và $\{2, 4\}$. Phần tử dưới cùng $\hat{0}$ là phân hoạch thành các điểm đơn lẻ, và phần tử trên cùng $\hat{1}$ là phân hoạch $1234$ có một khối. @fig:mfl-partitions vẽ 15 phân hoạch.

Dạng thứ nhất của @eq:mob-recursion cho $\mu(\hat{0}, x)$ bằng số đối của tổng các giá trị nằm dưới $x$. Ta đi lên từng hạng một.

- Ở dưới cùng, $\mu(\hat{0}, \hat{0}) = 1$.
- Mỗi phân hoạch trong sáu phân hoạch có một cặp, chẳng hạn $12$, chỉ phủ $\hat{0}$. Vậy giá trị của nó là $-1$.
- Dưới một khối ba phần tử, chẳng hạn $123$, có $\hat{0}$ và ba cặp $12$, $13$, $23$. Vậy $\mu(\hat{0}, 123) = -(1 - 3) = 2$. Có bốn phân hoạch như vậy.
- Dưới hai cặp, chẳng hạn $12|34$, có $\hat{0}$, $12$ và $34$. Vậy $\mu(\hat{0}, 12|34) = -(1 - 2) = 1$. Có ba phân hoạch như vậy.
- Dưới $\hat{1}$ có tất cả 14 phân hoạch còn lại, và

$$ \mu(\hat{0}, \hat{1}) = -(1 - 6 + 4 \cdot 2 + 3 \cdot 1) = -6 . $$ {#eq:mfl-long-sum}

Vậy cách dài cần 14 giá trị và một tổng gồm 14 hạng tử. Kết quả khớp với @thm:mob-partition-lattice, định lý này cho $(-1)^3 \, 3! = -6$.

## Một tổng có năm hạng tử

Bây giờ cố định cặp $a = 12$. Hội $x \vee a$ trong $\Pi_4$ là phân hoạch nhận được từ $x$ khi ta gộp khối chứa $1$ và khối chứa $2$. Vậy $x \vee a = \hat{1}$ khi và chỉ khi $x = \hat{1}$, hoặc $x$ có hai khối, một khối chứa $1$ và một khối chứa $2$. Ngoài $\hat{1}$ có bốn phân hoạch như vậy: $134$, $234$, $13|24$ và $14|23$. Đó là các phần tử được đánh dấu ở nửa trên của @fig:mfl-partitions. Giá trị của chúng là $2$, $2$, $1$ và $1$. Bây giờ xét tổng của $\mu(\hat{0}, x)$ trên năm phân hoạch $x$ có $x \vee a = \hat{1}$:

$$ \mu(\hat{0}, \hat{1}) + 2 + 2 + 1 + 1 = -6 + 6 = 0 . $$

Nếu ta biết trước rằng tổng này bằng $0$, thì ta được $\mu(\hat{0}, \hat{1}) = -6$ từ bốn giá trị chứ không phải từ mười bốn giá trị. Giá trị $\mu(\hat{0}, 134)$ và các giá trị kia là giá trị trong các dàn nhỏ hơn, đó là các đoạn $[\hat{0}, x]$. Vậy một quy tắc như thế cho phép ta tính $\mu$ bằng quy nạp với ít hạng tử.

Vì sao tổng này bằng $0$? Ở đây dàn phân hoạch không có gì đặc biệt. Trong @sec:mfl-weisner ta chứng minh rằng với mỗi dàn hữu hạn và mỗi $a \ne \hat{0}$, tổng các giá trị $\mu(\hat{0}, x)$ trên các phần tử $x$ thỏa mãn $x \vee a = \hat{1}$ bằng $0$. Đó là định lý Weisner. Với $a = \hat{0}$ quy tắc này sai: chỉ có $x = \hat{1}$ thỏa mãn $x \vee \hat{0} = \hat{1}$, và $\mu(\hat{0}, \hat{1}) = -6$ khác $0$.

## Kế hoạch của chương

1. @sec:mfl-mobius-algebra dựng một đại số từ dàn, trong đó hàm Möbius cho một cơ sở gồm các lũy đẳng.
2. @sec:mfl-weisner dùng đại số này để chứng minh định lý Weisner, và tìm được $\mu$ của dàn Boole trong vài dòng.
3. @sec:mfl-signs chứng minh rằng trong một dàn nửa môđula, dấu của $\mu$ đổi luân phiên theo hạng.
4. @sec:mfl-crosscuts viết $\mu(\hat{0}, \hat{1})$ thành một phép đếm có dấu các tập gồm các nguyên tử. Vậy $\mu(\hat{0}, \hat{1}) = 0$ khi $\hat{1}$ không phải là một hội của các nguyên tử.
5. @sec:mfl-crapo viết $\mu(\hat{0}, \hat{1})$ thành một tổng trên các phần bù của một phần tử. Vậy $\mu(\hat{0}, \hat{1}) = 0$ khi một phần tử nào đó không có phần bù.
6. @sec:mfl-closures chuyển $\mu$ qua một toán tử bao đóng, tìm $\mu$ trên dàn các tập dưới, và chứng minh luật thuận nghịch của đa thức thứ tự.
7. @sec:mfl-determinant tính một định thức bằng $\mu$.

Gói Go `examples/D13/mobiuslat` tính $\mu$ của một dàn theo bốn cách: bằng hệ thức truy hồi, bằng định lý Weisner, bằng các tập gồm các nguyên tử và bằng định lý của Crapo. Các phép thử của nó so sánh bốn kết quả trên tất cả 78 dàn có nhiều nhất 7 phần tử, và trên $\Pi_n$ với $n \le 7$. Mỗi định lý của chương này đã được kiểm tra theo cách đó trước khi chứng minh của nó được viết ra.

::: check chk:mfl-opening

1. Tính $\mu(\hat{0}, \hat{1})$ trong $\Pi_3$ bằng hệ thức truy hồi. Sau đó tính nó bằng tổng ngắn với $a = 12$.
2. Trong $\Pi_4$, cho $a = 12|34$. Liệt kê các phân hoạch $x$ có $x \vee a = \hat{1}$, và chỉ ra rằng các giá trị $\mu(\hat{0}, x)$ của chúng có tổng bằng $0$.
:::
