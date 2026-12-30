---
title: "Sắp xếp Shi"
source: content/D13-posets-lattices-matroids/13-zaslavsky-theorem/08-zsl-shi.md
source_hash: "ff7fb9db"
translator: agent
reviewed_by: ""
---

Theo @eq:zsl-shi-regions, sắp xếp Shi $\mathcal{S}_n$ có $(n + 1)^{n-1}$ miền. Với $n = 3$, số này bằng $16$. Mục này tìm thấy cùng số đó ở hai nơi khác: ở những chiếc xe đỗ trên một phố một chiều, và ở các cây. Sau đó mục này phát biểu một cách gán nhãn các miền bằng các hàm đỗ xe.

## Hàm đỗ xe

::: definition def:zsl-parking (Hàm đỗ xe) {lean="none: Mathlib has `List.SortedLE` and `Finset.card` but no parking functions; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Cho $n \ge 1$. Một **hàm đỗ xe** độ dài $n$ là một dãy $(a_1, \dots, a_n)$ gồm các số nguyên dương sao cho khi xếp lại dãy theo thứ tự tăng thành $b_1 \le b_2 \le \dots \le b_n$, ta có $b_i \le i$ với $1 \le i \le n$. Tập các hàm đỗ xe độ dài $n$ được ký hiệu là $\mathrm{PF}_n$.
:::

Vậy $b_1 = 1$, và mỗi số hạng của dãy đều không vượt quá $n$. Tập $\mathrm{PF}_1$ có một phần tử duy nhất là $(1)$, và $\mathrm{PF}_2 = \{ (1, 1), (1, 2), (2, 1) \}$. Ta viết các dãy của $\mathrm{PF}_3$ dưới dạng các từ:
$$ 111, \ 112, \ 121, \ 211, \ 113, \ 131, \ 311, \ 122, \ 212, \ 221, \ 123, \ 132, \ 213, \ 231, \ 312, \ 321 . $$
Đó là $16$ từ. Các bài giảng của Stanley liệt kê cùng các từ này [@stanley2007, Definition 6.15].

Tên gọi đến từ một con phố. Một phố một chiều có các chỗ đỗ $1, \dots, n$ theo thứ tự này, và $n$ xe lần lượt đến. Xe $i$ chạy tới chỗ $a_i$ và đỗ ở chỗ trống đầu tiên kể từ đó trở đi. Mọi xe đều đỗ được khi và chỉ khi $(a_1, \dots, a_n)$ là một hàm đỗ xe [@stanley2007, Section 6.2]. Ta không dùng dạng này. Chứng minh dưới đây cho các xe đỗ trên một bãi đỗ hình tròn, ở đó mỗi xe đều tìm được một chỗ.

::: theorem thm:zsl-parking (Số hàm đỗ xe) {lean="none: Mathlib has `Finset.card` but no parking functions; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Với mỗi $n \ge 1$, ta có $\lvert \mathrm{PF}_n \rvert = (n + 1)^{n-1}$.
:::

::: proof
Chứng minh này là của Pollak [@stanley2007, Proposition 6.20]. Đặt $n + 1$ chỗ $1, \dots, n + 1$ trên một đường tròn, theo thứ tự này, với chỗ $1$ nằm sau chỗ $n + 1$. Cho $w = (w_1, \dots, w_n)$ với mỗi $w_i \in \{1, \dots, n + 1\}$; có $(n + 1)^n$ dãy như vậy. Các xe $1, \dots, n$ đến theo thứ tự này. Xe $i$ chạy tới chỗ $w_i$, đi tiếp vòng quanh đường tròn, và đỗ ở chỗ trống đầu tiên mà nó gặp. Số chỗ nhiều hơn số xe, nên mỗi xe đều đỗ được, và cuối cùng có chính xác một chỗ trống. Gọi chỗ đó là $e(w)$.

Bước 1: phép quay. Với $k \in \mathbb{Z}$, gọi $w + k$ là dãy các số $w_i + k$, mỗi số được lấy theo modulo $n + 1$ trong $\{1, \dots, n + 1\}$. Phép quay đường tròn đi $k$ chỗ biến mỗi bước của quá trình đỗ xe với $w$ thành bước tương ứng với $w + k$. Vậy $e(w + k) = e(w) + k$ theo modulo $n + 1$. Các dãy $w + k$ với $0 \le k \le n$ là $n + 1$ dãy khác nhau, vì các số hạng đầu tiên của chúng khác nhau. Vậy $(n + 1)^n$ dãy chia thành các lớp gồm $n + 1$ dãy, và trong mỗi lớp có chính xác một dãy có $e = n + 1$. Vậy có chính xác $(n + 1)^{n-1}$ dãy có $e(w) = n + 1$.

Bước 2: nếu $e(w) = n + 1$, thì $w$ là một hàm đỗ xe. Một xe tới được chỗ $n + 1$ thì đỗ ở đó, vì chỗ này không bao giờ bị chiếm. Vậy không xe nào tới được chỗ đó. Vậy mỗi $w_i \le n$, và mỗi xe đỗ ở một chỗ $\ge w_i$. Như vậy $n$ xe lấp đầy các chỗ $1, \dots, n$. Với mỗi $i$, các chỗ $1, \dots, i$ chứa $i$ xe, và mỗi xe trong số đó có $w \le i$. Vậy có ít nhất $i$ số hạng của $w$ không vượt quá $i$, tức là $b_i \le i$.

Bước 3: nếu $w$ là một hàm đỗ xe, thì $e(w) = n + 1$. Mỗi số hạng đều không vượt quá $n$. Giả sử có một xe tới được chỗ $n + 1$, và gọi $c$ là xe đầu tiên như vậy. Cho tới lúc đó, mỗi xe đều đi từ chỗ $w_i$ của nó lên phía trên, bên trong $\{1, \dots, n\}$. Khi xe $c$ tới $n + 1$, các chỗ $w_c, \dots, n$ đều đã đầy. Gọi $j$ là số nhỏ nhất sao cho các chỗ $j, \dots, n$ đều đầy tại thời điểm này. Khi đó $j \le w_c$. Nếu $j = 1$, thì $n$ xe đã đỗ và xe $c$ là thêm một xe nữa, đây là một mâu thuẫn. Cho $j \ge 2$. Chỗ $j - 1$ còn trống, và trước đó nó cũng trống. Vậy không xe nào đỗ ở một chỗ $\ge j$ lại đến từ một chỗ $< j$. Vậy $n - j + 1$ xe này và xe $c$ có các số hạng $\ge j$. Khi đó có nhiều nhất $j - 2$ số hạng không vượt quá $j - 1$, nên $b_{j-1} \ge j$. Điều này mâu thuẫn với $b_{j-1} \le j - 1$.

Theo Bước 2 và Bước 3, $\mathrm{PF}_n$ là tập các dãy $w$ có $e(w) = n + 1$. Bước 1 đếm các dãy đó.
:::

Số này được Konheim và Weiss tìm ra đầu tiên, như các bài giảng của Stanley ghi lại [@stanley2007, Section 6.2]. Theo @thm:cayley-formula, với mỗi $n \ge 1$, cũng có $(n + 1)^{n-1}$ cây có tập đỉnh $\{0, 1, \dots, n\}$. Vậy ba họ có cùng kích thước: các miền của $\mathcal{S}_n$, các hàm đỗ xe độ dài $n$, và các cây này. Người ta đã biết nhiều song ánh giữa các hàm đỗ xe và các cây [@stanley2007, Section 6.2]; ta không cần đến chúng.

## Cách gán nhãn của Pak và Stanley

Một song ánh giữa các miền và các hàm đỗ xe giải thích đẳng thức thứ nhất. Gọi $R_0$ là miền của $\mathcal{S}_n$ có
$$ x_1 > x_2 > \dots > x_n > x_1 - 1 , $$
nên $0 < x_i - x_j < 1$ với mọi $i < j$ trên $R_0$. Một siêu phẳng *tách* hai miền nếu hai miền đó nằm ở hai phía khác nhau của nó. Với một miền $R$ của $\mathcal{S}_n$, gọi $\lambda(R) = (\lambda_1, \dots, \lambda_n)$ là dãy ta nhận được từ $(0, \dots, 0)$ theo cách sau. Mỗi siêu phẳng $x_i = x_j$ với $i < j$ mà tách $R$ khỏi $R_0$ thì cộng $1$ vào $\lambda_j$. Mỗi siêu phẳng $x_i - x_j = 1$ với $i < j$ mà tách $R$ khỏi $R_0$ thì cộng $1$ vào $\lambda_i$. Vậy $\lambda(R_0) = (0, \dots, 0)$.

::: theorem thm:zsl-pak-stanley (Cách gán nhãn của Pak và Stanley) {lean="none: stated here and proved in an exercise of this chapter; Mathlib has no arrangements"}
Với mỗi $n \ge 1$, ánh xạ $R \mapsto \lambda(R) + (1, \dots, 1)$ là một song ánh từ tập các miền của $\mathcal{S}_n$ lên $\mathrm{PF}_n$.
:::

Dạng này là Theorem 6.23 trong các bài giảng của Stanley [@stanley2007]. Cách gán nhãn này do Pak đề xuất [@stanley1998, Section 2]. Stanley phát biểu định lý lần đầu mà không có chứng minh [@stanley1996, Theorem 5.1], với vai trò của $i$ và $j$ đổi cho nhau và với các chỗ đỗ bắt đầu từ $0$. Sau đó ông chứng minh nó, cả cho các sắp xếp có các siêu phẳng $x_i - x_j = -k + 1, \dots, k$ [@stanley1998, Theorem 2.1]. Mục này phát biểu định lý; @exr:zsl-pak-stanley dẫn dắt qua một chứng minh. @fig:zsl-shi cho thấy các nhãn với $n = 3$, được một chương trình tạo ra.

::: figure fig:zsl-shi {fig=d13-zsl-shi width=0.8}
Sắp xếp Shi $\mathcal{S}_3$ trong mặt phẳng $x_1 + x_2 + x_3 = 0$. Các đường thẳng đậm là $x_i = x_j$, và các đường thẳng mảnh là $x_i - x_j = 1$. Mỗi miền $R$ mang từ $\lambda(R) + (1, 1, 1)$. Tất cả $16$ từ đó chính là các hàm đỗ xe độ dài $3$. Có $4$ miền được tô màu, và đó là các miền bị chặn tương đối.
:::

Trong hình, miền $R_0$ mang $111$. Một bước đi qua một tường, theo hướng ra xa $R_0$, cộng $1$ vào một chữ cái. Tổng các chữ cái của $\lambda(R)$ bằng số siêu phẳng tách $R$ khỏi $R_0$.

::: check chk:zsl-shi

1. Tìm ba miền của $\mathcal{S}_2$ trong $\mathbb{R}^2$ và các nhãn $\lambda(R) + (1, 1)$ của chúng.
2. Thực hiện phép đỗ xe vòng tròn trong chứng minh của @thm:zsl-parking với $n = 2$ và $w = (3, 3)$. Chỗ nào còn trống, và $k$ nào làm $w + k$ thành một hàm đỗ xe?
:::
