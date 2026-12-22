---
title: Nhìn lại các chứng minh song ánh
source: content/D2-combinatorics/01-involutions/01-invol-bijections.md
source_hash: "261c846b"
translator: agent
reviewed_by: ""
---

D1 đã chứng minh nhiều sự kiện đếm theo hai cách, một lần bằng đại số và một lần bằng một ánh xạ giữa các tập hữu hạn. Mục này nhắc lại cách thứ hai và hỏi nó cho điều gì mà cách thứ nhất không cho. Sau đó mục gắn một trọng số cho mỗi phần tử của một tập, để một song ánh chứng minh được cả một đẳng thức của các hàm sinh.

## Chứng minh bằng một ánh xạ

Để chứng minh $\lvert A \rvert = \lvert B \rvert$ bằng một [[bijective-proof|chứng minh song ánh]], bạn đưa ra một ánh xạ $f: A \to B$ và chỉ ra rằng nó là một [[bijective|song ánh]]. D1 đã dùng phương pháp này nhiều lần. Phép lấy phần bù $S \mapsto [n] \setminus S$ ghép các tập con $k$ phần tử của $[n]$ với các tập con $(n - k)$ phần tử, nên $\binom{n}{k} = \binom{n}{n-k}$ (@prop:bin-symmetry). Một tập con $S$ của $[n]$ cũng chính là từ nhị phân có chữ thứ $i$ bằng 1 khi $i \in S$, nên có $2^n$ tập con. Một ủy ban gồm $k$ người chọn từ $m$ phụ nữ và $n$ nam giới có $j$ phụ nữ và $k - j$ nam giới với một $j$ nào đó, điều này chứng minh [[vandermonde-identity|đẳng thức Vandermonde]] (@thm:vandermonde). Và số Catalan $C_n$ đếm các cây nhị phân có $n$ nút, các đường Dyck độ dài $2n$, các cách đặt dấu ngoặc cho $n + 1$ thừa số và các phép tam giác phân của một đa giác có $n + 2$ đỉnh, với các ánh xạ tường minh giữa chúng (@sec:catalan-numbers).

Mỗi sự kiện này cũng có một chứng minh bằng đại số. Định lý nhị thức cho đẳng thức Vandermonde từ $(1 + x)^m(1 + x)^n = (1 + x)^{m+n}$, và một hàm sinh đã cho các số Catalan. Một chứng minh như vậy cho bạn biết hai số bằng nhau. Một song ánh cho bạn biết nhiều hơn, theo ba cách.

- Nó giải thích đẳng thức. Phép lấy phần bù giải thích tính đối xứng của tam giác Pascal theo một cách mà công thức $n!/(k!(n-k)!)$ không làm được.
- Nó giữ lại nhiều thông tin hơn. Một song ánh gửi mỗi đối tượng tới một đối tác, nên mỗi tính chất của các đối tượng mà ánh xạ tôn trọng cho thêm một đẳng thức mịn hơn mà không tốn công.
- Nó là một thuật toán. Một song ánh giữa đường Dyck và cây nhị phân biến một chương trình liệt kê hay lấy mẫu các đường thành một chương trình liệt kê hay lấy mẫu các cây.

Hình mở đầu cho thấy điểm thứ hai. Cắt một đường Dyck $P$ nửa độ dài $n$ tại lần trở về trục đầu tiên của nó, như trong chứng minh của @prop:gf-dyck-count: $P = U P_1 D P_2$ với các đường Dyck $P_1$ và $P_2$ nửa độ dài $k$ và $n - 1 - k$. Vậy số đường có lần trở về đầu tiên tại $2k + 2$ là $C_k C_{n-1-k}$. Với $n = 4$ các số này là $5, 2, 2, 5$, bốn lớp màu của @fig:invol-opening. Danh sách này đối xứng, và công thức cho thấy điều đó: tích $C_k C_{n-1-k}$ không đổi khi $k$ thành $n - 1 - k$. Một song ánh cho thấy nhiều hơn. Ánh xạ
$$ U P_1 D P_2 \longmapsto U P_2 D P_1 $$
là một song ánh từ các đường có lần trở về đầu tiên tại $2k + 2$ lên các đường có lần trở về đầu tiên tại $2(n - 1 - k) + 2$. Nó là nghịch đảo của chính nó, và nó là lý do của tính đối xứng.

## Tập có trọng

Một hàm sinh ghi lại cả một dãy số đếm cùng một lúc. Để chứng minh một đẳng thức của các hàm sinh bằng một ánh xạ, ta gán cho mỗi đối tượng một kích thước.

::: definition def:invol-weighted-set (Tập có trọng)
Một **tập có trọng** là một tập $A$ cùng một hàm $w: A \to \{0, 1, 2, \dots\}$, gọi là [trọng số]{.idx}, sao cho với mỗi $m$ chỉ có hữu hạn $a \in A$ có $w(a) = m$. [Hàm sinh]{.idx} của nó là
$$ A(x) = \sum_{a \in A} x^{w(a)} = \sum_{m \ge 0} a_m x^m , \qquad a_m = \lvert \{ a \in A : w(a) = m \} \rvert . $$ {#eq:invol-weighted-gf}
:::

::: lean def:invol-weighted-set
:::

Điều kiện này làm cho mỗi hệ số $a_m$ hữu hạn, nên $A(x)$ là một [[formal-power-series|chuỗi lũy thừa hình thức]] theo nghĩa của D1. Sau đây là ba tập có trọng mà bạn đã biết.

1. Các tập con của $[n]$, với trọng số $\lvert S \rvert$. Hàm sinh là $(1 + x)^n$, theo @eq:bin-expansion.
2. Mọi cây nhị phân, với số nút làm trọng số. Hàm sinh là chuỗi Catalan $C(x)$ của @prop:gf-catalan-equation.
3. Mọi [[integer-partition|phân hoạch số nguyên]], với trọng số $\lambda_1 + \lambda_2 + \dots$, chính là số được phân hoạch. Hàm sinh là $\prod_{k \ge 1} 1/(1 - x^k)$, theo @sec:integer-partitions.

Hai quy tắc đếm vẫn đúng khi có trọng số. Nếu $A$ và $B$ là các tập có trọng rời nhau, thì trọng số trên $A \cup B$ trùng với cả hai có hàm sinh $A(x) + B(x)$. Trên tích $A \times B$, trọng số $w(a, b) = w(a) + w(b)$ cho $A(x)B(x)$, vì $x^{w(a)}x^{w(b)} = x^{w(a, b)}$. D1 đã dùng cả hai quy tắc mà không gọi tên khi tìm ra $C(x) = 1 + xC(x)^2$: một cây nhị phân hoặc rỗng, hoặc là một gốc có trọng số 1 cùng với một cặp cây nhị phân.

Một song ánh $f: A \to B$ giữa các tập có trọng được gọi là [bảo toàn trọng số]{.idx} khi $w(f(a)) = w(a)$ với mọi $a$. Khi đó với mỗi $m$, $f$ ghép các phần tử có trọng số $m$ của $A$ với các phần tử có trọng số $m$ của $B$, nên $a_m = b_m$ và $A(x) = B(x)$. Một ánh xạ chứng minh được vô số đẳng thức.

::: example
Gán cho mỗi đường Dyck một nửa độ dài của nó làm trọng số, và gán cho mỗi cây nhị phân số nút của nó. Ánh xạ $w(T) = U\,w(L)\,D\,w(R)$ của D1 là một song ánh bảo toàn trọng số, nên cả hai tập có hàm sinh $C(x)$. Giờ thêm một trọng số thứ hai: một nửa $k + 1$ của vị trí trở về đầu tiên của một đường, và $1 + \lvert L \rvert$ cho một cây có cây con trái $L$. Ánh xạ cũng tôn trọng trọng số này, vì lần trở về đầu tiên của $U\,w(L)\,D\,w(R)$ ở tại $2\lvert L \rvert + 2$. Với một biến cho mỗi trọng số, cả hai tập có chuỗi
$$ \sum_{n \ge 1} \sum_{k=0}^{n-1} C_k C_{n-1-k}\, x^n y^{k+1} = x y\, C(x)\, C(xy) , $$
trong đó $y$ đánh dấu trọng số thứ hai. Số hạng $x^4$ là $x^4(5y + 2y^2 + 2y^3 + 5y^4)$, bốn lớp của @fig:invol-opening.
:::

Một trọng số cũng có thể âm hoặc lấy giá trị trong một vành. Mục tiếp theo dùng trường hợp đơn giản nhất như vậy: mỗi phần tử mang một dấu $+1$ hay $-1$, và tổng các dấu thay cho số phần tử.

::: check chk:invol-bijections
1. Viết hàm sinh của các từ nhị phân độ dài $n$ với trọng số "số chữ 1", và giải thích bằng một song ánh vì sao nó bằng $(1 + x)^n$.
2. Áp dụng ánh xạ $U P_1 D P_2 \mapsto U P_2 D P_1$ cho đường $UUDUDDUD$. Lần trở về đầu tiên của đường và của ảnh của nó ở đâu?
:::
