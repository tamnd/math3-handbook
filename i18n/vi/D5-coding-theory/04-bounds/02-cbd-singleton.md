---
title: "Cận Singleton"
source: content/D5-coding-theory/04-bounds/02-cbd-singleton.md
source_hash: "d611d3b3"
translator: agent
reviewed_by: ""
---

Cận đầu tiên so sánh các từ mã sau khi xóa đi một phần của mỗi từ. Nó đúng với mọi bảng chữ cái.

::: theorem thm:cbd-singleton (Cận Singleton)
Với $1 \le d \le n$ và $q \ge 2$,
$$ A_q(n, d) \le q^{n - d + 1} . $$ {#eq:cbd-singleton}
Vậy mọi mã $[n, k, d]_q$ với $k \ge 1$ đều có $k + d \le n + 1$. Đây là **cận Singleton**.
:::

::: proof
Cho $C$ là một mã độ dài $n$ trong đó hai từ bất kỳ có khoảng cách ít nhất là $d$. Xóa $d - 1$ tọa độ cuối của mọi từ mã (@fig:cbd-singleton). Nếu hai từ mã khác nhau trở thành bằng nhau thì chúng chỉ khác nhau ở $d - 1$ tọa độ đã bị xóa, và khoảng cách giữa chúng nhỏ hơn $d$. Vậy các từ đã rút gọn là những từ đôi một khác nhau có độ dài $n - d + 1$, và có nhiều nhất $q^{n - d + 1}$ từ như vậy. Một mã tuyến tính có $q^k$ từ, nên $k \le n - d + 1$.
:::

::: lean thm:cbd-singleton
:::

::: figure fig:cbd-singleton {fig=d5-cbd-singleton width=1}
Chín từ của tetracode, một mã $[4, 2, 3]_3$, viết thành các cột. Sau khi xóa $d - 1 = 2$ tọa độ, các từ vẫn đôi một khác nhau. Ở đây mỗi cặp trên $\mathbb{F}_3$ xuất hiện đúng một lần, nên mã đạt cận.
:::

Mã Hamming của A1 có $k + d = 4 + 3 = 7$, còn cận cho phép 8. Với các mã nhị phân, cận này yếu. Nó cho $A_2(10, 5) \le 64$, trong khi giá trị đúng là 12 [@best1978].

## Các mã đạt cận

::: definition def:cbd-mds (Mã MDS)
Một mã $(n, M, d)_q$ với $M = q^{n - d + 1}$ được gọi là mã tách được khoảng cách cực đại, hay **mã MDS**. Một mã tuyến tính $[n, k, d]_q$ với $k \ge 1$ là mã MDS khi và chỉ khi $d = n - k + 1$.
:::

::: lean def:cbd-mds
:::

Toàn bộ không gian $\mathbb{F}_q^n$, với $d = 1$, là mã MDS. Mã lặp $[n, 1, n]_q$ cũng vậy. Với $n \ge 2$, các từ có tổng các tọa độ bằng 0 tạo thành một mã MDS $[n, n - 1, 2]_q$. Ba họ này tồn tại với mọi $q$, và ta gọi chúng là các mã MDS tầm thường. Tetracode là một ví dụ khác. Trong Chương 7, các mã Reed-Solomon cho những mã MDS có độ dài đến $q$ với mọi số chiều.

::: proposition prop:cbd-mds-columns (Mã MDS và các cột) {lean="none: bốn điều kiện về các cột, các tập thông tin và ma trận kiểm tra cần một chuỗi dài các phép tương đương"}
Cho $C$ là một mã $[n, k]_q$ với $1 \le k \le n$ và ma trận sinh $G$. Các mệnh đề sau là tương đương.

1. Mã $C$ là một mã MDS.
2. Mọi $k$ cột của $G$ đều độc lập tuyến tính.
3. Mọi tập $k$ vị trí đều là một tập thông tin của $C$.

Nếu $k \le n - 1$ và $H$ là một ma trận kiểm tra của $C$ thì chúng cũng tương đương với mệnh đề sau.

4. Mọi $n - k$ cột của $H$ đều độc lập tuyến tính.
:::

::: proof
Cho $S$ là một tập $k$ vị trí, và cho $G_S$ là ma trận cỡ $k \times k$ gồm các cột của $G$ nằm trong $S$. Từ mã $mG$ có các phần tử $m G_S$ trên $S$. Các cột trong $S$ độc lập khi và chỉ khi $G_S$ khả nghịch, và đó chính là định nghĩa của một tập thông tin. Vậy 2 và 3 tương đương.

Theo cận Singleton, $C$ là mã MDS khi và chỉ khi $d \ge n - k + 1$. Điều này có nghĩa là không từ mã khác không nào có $k$ số không trở lên. Vậy $C$ là mã MDS khi và chỉ khi, với mọi tập $S$ gồm $k$ vị trí, ta chỉ có $m G_S = 0$ khi $m = 0$. Điều đó nói rằng mọi $G_S$ đều khả nghịch, nên 1 và 2 tương đương.

Theo @thm:lcod-columns, $d$ là số nhỏ nhất các cột phụ thuộc của $H$. Vậy $d \ge n - k + 1$ khi và chỉ khi mọi $n - k$ cột của $H$ đều độc lập, và 1 và 4 tương đương.
:::

Vậy $k$ ký hiệu bất kỳ của một từ mã của một mã MDS xác định $n - k$ ký hiệu còn lại. Nếu $n - k$ ký hiệu bị xóa, ở những vị trí bất kỳ, ta có thể tính lại chúng. Các hệ thống lưu trữ dùng tính chất này.

::: proposition prop:cbd-mds-dual (Mã đối ngẫu của một mã MDS) {lean="none: dựa trên prop:cbd-mds-columns"}
Cho $1 \le k \le n - 1$. Mã $C$ có tham số $[n, k]_q$ là mã MDS khi và chỉ khi $C^{\perp}$ là mã MDS.
:::

::: proof
Mã đối ngẫu là một mã $[n, n - k]_q$, và $1 \le n - k \le n - 1$. Một ma trận kiểm tra $H$ của $C$ là một ma trận sinh của $C^{\perp}$. Theo mệnh đề 4 của @prop:cbd-mds-columns, $C$ là mã MDS khi và chỉ khi mọi $n - k$ cột của $H$ đều độc lập. Theo mệnh đề 2 áp dụng cho mã $C^{\perp}$ có số chiều $n - k$, cùng điều kiện đó nói rằng $C^{\perp}$ là mã MDS.
:::

Điều kiện về $k$ là cần thiết, vì với $k = n$ thì mã đối ngẫu là $\{0\}$, và mã này không có khoảng cách tối thiểu.

::: proposition prop:cbd-binary-mds (Các mã MDS nhị phân) {lean="none: dựa trên thm:lcod-systematic"}
Cho $n \ge 1$. Các mã MDS tuyến tính nhị phân độ dài $n$ là mã lặp $[n, 1, n]$, toàn bộ không gian $[n, n, 1]$ và, khi $n \ge 2$, mã trọng số chẵn $[n, n - 1, 2]$.
:::

::: proof
Ta đã thấy các mã này là MDS. Với $n = 1$, mã duy nhất có $k \ge 1$ là $\mathbb{F}_2$, vừa là mã lặp vừa là toàn bộ không gian. Cho $n \ge 2$, và cho $C$ là một mã MDS có số chiều $k$.

Nếu $k = 1$ thì từ mã khác không có trọng số $d = n$, nên $C$ là mã lặp. Nếu $k = n$ thì $C = \mathbb{F}_2^n$. Cho $2 \le k \le n - 1$. Tập $k$ vị trí đầu tiên là một tập thông tin, nên $C$ có một ma trận sinh $[\, I_k \mid A \,]$. Mỗi hàng có trọng số ít nhất $d = n - k + 1$. Hàng đó chỉ có một chữ số 1 trong $k$ vị trí đầu, nên cả $n - k$ phần tử của nó trong $A$ đều bằng 1. Tổng của hai hàng đầu là một từ mã khác không có trọng số 2. Vậy $n - k + 1 \le 2$, và chỉ còn lại $k = n - 1$. Khi đó $A$ là một cột toàn số 1, mọi hàng có trọng số 2, và $C$ nằm trong mã trọng số chẵn. Cả hai mã đều có số chiều $n - 1$, nên chúng bằng nhau.
:::

Với $n = 2$, mã lặp và mã trọng số chẵn là cùng một mã $\{00, 11\}$.

## Một mã MDS có thể dài đến đâu?

Với $q$ và $k$ cố định, độ dài của một mã MDS bị chặn. Giả thuyết MDS bắt nguồn từ một câu hỏi của B. Segre năm 1955. Giả thuyết nói rằng một mã MDS tuyến tính trên $\mathbb{F}_q$ với $2 \le k \le q$ có độ dài nhiều nhất là $q + 1$, trừ khi $q$ chẵn và $k = 3$ hoặc $k = q - 1$. Trong các trường hợp ngoại lệ, độ dài nhiều nhất là $q + 2$. Với $k = 1$, độ dài không bị chặn, vì có các mã lặp. Một phần lớn của giả thuyết là một định lý của S. Ball.

::: proposition prop:cbd-ball-mds (Định lý Ball, chỉ phát biểu) {lean="none: Mathlib không có định lý của Ball về mã MDS; chứng minh dài"}
Cho $q = p^h$ với $p$ nguyên tố và $h \ge 1$, và cho $2 \le k \le p$. Mọi mã MDS tuyến tính có số chiều $k$ trên $\mathbb{F}_q$ đều có độ dài nhiều nhất là $q + 1$.
:::

Với $q = p$, định lý này bao gồm mọi $k$ với $2 \le k \le q$, nên giả thuyết đúng trên các trường nguyên tố [@ball2012]. Chứng minh nằm ngoài các phương pháp của tập sách này. Phần ghi chú nói thêm về các trường khác.

::: check chk:cbd-singleton
1. Với $n = 10$ và $d = 4$, số $k$ lớn nhất mà cận Singleton cho phép là bao nhiêu? Có mã tuyến tính nhị phân nào đạt được nó không?
2. Tìm một mã MDS với các tham số $[4, 2, 3]$ trên $\mathbb{F}_5$, cho bởi ma trận sinh của nó.
3. Cho $C$ là một mã nhị phân $[n, k]$ với $2 \le k \le n - 2$. Vì sao có một tập $k$ vị trí không phải là tập thông tin?
:::
