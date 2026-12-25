---
title: Đại số trên một đơn tử
source: content/F6-category-theory/08-monads/03-mnd-algebras.md
source_hash: "b0f62857"
translator: agent
reviewed_by: ""
---

Một phần tử của $T(X)$ là một biểu thức hình thức theo các phần tử của $X$: một danh sách, một tập con, một giá trị có thể bị thiếu. Một đại số tính giá trị các biểu thức này trong $X$. Mục này chỉ ra rằng các đại số trên đơn tử danh sách là các vị nhóm, và các đại số trên đơn tử tập lũy thừa là các dàn đầy đủ.

## Định nghĩa

::: definition def:mnd-algebra (Đại số trên một đơn tử)
Cho $(T, \eta, \mu)$ là một đơn tử trên $\mathcal{C}$. Một **đại số** trên $T$ là một cặp $(X, a)$ gồm một vật $X$ và một cấu xạ $a \colon T(X) \to X$, gọi là ánh xạ cấu trúc, sao cho
$$ a \circ \eta_X = 1_X , \qquad a \circ \mu_X = a \circ T(a) . $$
Một cấu xạ đại số $f \colon (X, a) \to (Y, b)$ là một cấu xạ $f \colon X \to Y$ với $f \circ a = b \circ T(f)$.
:::

::: lean def:mnd-algebra
:::

Luật thứ nhất nói rằng tính giá trị của một phần tử đơn lẻ thì được lại chính phần tử đó. Luật thứ hai nói rằng ta có thể tính giá trị một biểu thức lồng nhau theo hai cách: làm phẳng nó bằng $\mu_X$ rồi tính giá trị, hoặc tính giá trị các biểu thức bên trong rồi đến biểu thức bên ngoài. @fig:mnd-algebra lần theo cả hai luật cho phép cộng trên $\mathbb{Z}/3\mathbb{Z}$.

::: figure fig:mnd-algebra {fig=f6-mnd-algebra width=0.95}
Hai luật của một đại số trên đơn tử danh sách, lần theo cho nhóm $\mathbb{Z}/3\mathbb{Z}$ với phép cộng làm ánh xạ cấu trúc. Ánh xạ cấu trúc $a$ gửi một danh sách các phần tử của $\mathbb{Z}/3\mathbb{Z}$ đến tổng của chúng. Bên trái: luật đơn vị $a \circ \eta = 1$, trên phần tử $2$, mà $\eta$ gửi đến danh sách $[2]$. Bên phải: luật kết hợp $a \circ \mu = a \circ T(a)$, trên danh sách các danh sách $[[1, 2], [\,], [2, 2]]$. Dọc theo $T(a)$, các phần tử có tổng lần lượt cho $[0, 0, 1]$, và dọc theo $\mu$, danh sách phẳng $[1, 2, 2, 2]$ có tổng $7 = 1$ trong $\mathbb{Z}/3\mathbb{Z}$, nên cả hai đường đều cho $1$. Chương trình kiểm tra luật đơn vị trên $3$ phần tử và luật kết hợp trên $65641$ danh sách các danh sách có không quá $3$ phần tử, mỗi phần tử có độ dài không quá $3$.
:::

Sau đây là bốn ví dụ. Hai ví dụ cuối được chứng minh trong @exr:mnd-maybe-algebras và @exr:mnd-action-algebras.

1. *Đại số tự do.* Với mỗi vật $X$, cặp $(T(X), \mu_X)$ là một đại số. Hai luật của nó là luật đơn vị trái và luật kết hợp của đơn tử. Với $f \colon X \to Y$, ánh xạ $T(f)$ là một cấu xạ đại số $(T(X), \mu_X) \to (T(Y), \mu_Y)$, theo tính tự nhiên của $\mu$.
2. *Phần tử đóng.* Với một toán tử bao đóng $c$ trên một tập sắp thứ tự bộ phận, một đại số là một phần tử $x$ với $c(x) \le x$, nên $c(x) = x$. Các đại số là các phần tử đóng. Trong @fig:mnd-closure, chúng là $5$ tập đóng.
3. *Tập có điểm gốc.* Một đại số trên đơn tử maybe là một ánh xạ $a \colon X + 1 \to X$. Luật đơn vị buộc $a(x) = x$ với $x \in X$, nên $a$ được xác định bởi điểm $a(\ast)$. Một cấu xạ đại số là một ánh xạ bảo toàn các điểm này.
4. *Tập có tác động.* Một đại số trên $G \times -$ là một ánh xạ $a \colon G \times X \to X$ với $a(e, x) = x$ và $a(gh, x) = a(g, a(h, x))$. Đây là một [[group-action|tác động nhóm]] của $G$ lên $X$. Một cấu xạ đại số là một ánh xạ $f$ với $f(g x) = g f(x)$.

## Danh sách và vị nhóm

::: theorem thm:mnd-list-monoids (Đại số danh sách là vị nhóm)
Cho $(X, a)$ là một đại số trên đơn tử danh sách. Khi đó $X$ với phần tử đơn vị $e = a([\,])$ và phép nhân $x y = a([x, y])$ là một vị nhóm, và $a([x_1, \dots, x_n]) = x_1 x_2 \cdots x_n$. Mỗi vị nhóm đều nảy sinh theo cách này từ đúng một đại số. Các cấu xạ đại số là các đồng cấu vị nhóm.
:::

::: proof
Chứng minh dùng luật kết hợp $a(\mu_X(L)) = a(T(a)(L))$ với các danh sách các danh sách $L$, và luật đơn vị $a([x]) = x$. Lấy $L = [[x, y], [z]]$. Khi đó $\mu_X(L) = [x, y, z]$ và $T(a)(L) = [x y, z]$, nên $a([x, y, z]) = (x y) z$. Với $L = [[x], [y, z]]$, các bước tương tự cho $a([x, y, z]) = x (y z)$. Vậy phép nhân có tính kết hợp. Với $L = [[\,], [x]]$, ta được $a([x]) = a([e, x])$, nên $x = e x$. Tương tự, $L = [[x], [\,]]$ cho $x = x e$.

Với $n \ge 1$, lấy $L = [[x_1, \dots, x_{n-1}], [x_n]]$. Luật cho $a([x_1, \dots, x_n]) = a([x_1, \dots, x_{n-1}]) \, x_n$. Bằng quy nạp theo $n$, $a$ gửi mỗi danh sách đến tích các phần tử của nó, và gửi danh sách rỗng đến $e$. Vậy đại số được xác định bởi vị nhóm của nó. @exr:mnd-list-monoids chỉ ra rằng ánh xạ tích của một vị nhóm thỏa mãn hai luật.

Cho $f \colon (X, a) \to (Y, b)$ là một cấu xạ đại số. Phương trình $f \circ a = b \circ T(f)$ tại $[\,]$ và tại $[x, y]$ cho $f(e) = e$ và $f(x y) = f(x) f(y)$. Ngược lại, một đồng cấu vị nhóm bảo toàn tích của $n$ phần tử, nên $f(a(w)) = b(T(f)(w))$ với mỗi danh sách $w$.
:::

::: lean thm:mnd-list-monoids
:::

Vậy phạm trù các đại số trên đơn tử danh sách là phạm trù $\mathsf{Mon}$ các vị nhóm, sai khác một đẳng cấu phạm trù. Sau đây là ba ví dụ.

1. $\mathbb{Z}/3\mathbb{Z}$ với phép cộng cho ánh xạ cấu trúc của @fig:mnd-algebra.
2. Tập $\{0, 1\}$ với phép nhân cho ánh xạ gửi một danh sách đến $1$ khi mọi phần tử của nó bằng $1$. Danh sách rỗng đi đến $1$.
3. Với một tập $S$, đại số tự do $(S^\ast, \mu_S)$ là vị nhóm tự do, với phép ghép nối làm phép nhân.

## Tập con và dàn đầy đủ

Với đơn tử tập lũy thừa, luật kết hợp của một đại số $a \colon \mathcal{P}(X) \to X$ có dạng
$$ a\Bigl(\bigcup \mathcal{A}\Bigr) = a(\{a(A) : A \in \mathcal{A}\}) $$
với mỗi tập $\mathcal{A}$ gồm các tập con của $X$. Luật đơn vị có dạng $a(\{x\}) = x$.

::: proposition prop:mnd-power-set-algebras (Đại số tập lũy thừa là dàn đầy đủ) {lean="none: thứ tự sinh từ ánh xạ đại số, các cận trên nhỏ nhất, chiều ngược lại và các cấu xạ đều cần một lập luận riêng với luật kết hợp trên các họ tập hợp, tổng cộng hơn 150 dòng"}
Cho $(X, a)$ là một đại số trên đơn tử tập lũy thừa. Đặt $x \le y$ khi $a(\{x, y\}) = y$. Khi đó $\le$ là một thứ tự bộ phận trên $X$, và $a(A)$ là cận trên nhỏ nhất của $A$, nên $X$ là một dàn đầy đủ. Ngược lại, mỗi dàn đầy đủ với $a(A) = \sup A$ là một đại số. Các cấu xạ đại số là các ánh xạ bảo toàn mọi cận trên nhỏ nhất.
:::

::: proof
Ta chứng minh phần thứ nhất. Quan hệ này phản xạ, vì $a(\{x, x\}) = a(\{x\}) = x$. Nó phản đối xứng, vì $x \le y$ và $y \le x$ cho $y = a(\{x, y\}) = x$. Với tính bắc cầu, cho $x \le y$ và $y \le z$. Áp dụng luật kết hợp cho hai tập $\{\{x, y\}, \{z\}\}$ và $\{\{x\}, \{y, z\}\}$, cả hai đều có hợp là $\{x, y, z\}$:
$$ a(\{a(\{x, y\}), z\}) = a(\{x, y, z\}) = a(\{x, a(\{y, z\})\}) . $$
Vế trái là $a(\{y, z\}) = z$ và vế phải là $a(\{x, z\})$. Vậy $x \le z$.

Cho $A \subseteq X$. Với $x \in A$, tập $\{\{x\}, A\}$ có hợp là $A$, nên $a(A) = a(\{x, a(A)\})$ và $x \le a(A)$. Cho $u$ là một cận trên của $A$. Tập $\{\{x, u\} : x \in A\} \cup \{\{u\}\}$ và tập $\{A, \{u\}\}$ đều có hợp là $A \cup \{u\}$. Tập thứ nhất cho $a(A \cup \{u\}) = a(\{u\}) = u$, vì $a(\{x, u\}) = u$. Tập thứ hai cho $a(A \cup \{u\}) = a(\{a(A), u\})$. Vậy $a(\{a(A), u\}) = u$, tức là $a(A) \le u$. Vậy $a(A)$ là cận trên nhỏ nhất của $A$. Một tập sắp thứ tự bộ phận trong đó mỗi tập con có một cận trên nhỏ nhất là một dàn đầy đủ (@prop:lim-complete-lattice). Chiều ngược lại và các cấu xạ là @exr:mnd-power-set-algebras.
:::

@fig:mnd-power-set là đại số tự do trên $\{a, b\}$: dàn $(\mathcal{P}(X), \subseteq)$ với phép hợp làm cận trên nhỏ nhất. Sau đây là ba ví dụ.

1. Xích $\{0 < 1 < 2\}$ với $a(A) = \max A$ và $a(\varnothing) = 0$ là một đại số.
2. Các tập con đóng của $\mathbb{R}$, sắp thứ tự theo bao hàm, tạo thành một dàn đầy đủ $X$. Cận trên nhỏ nhất của nó là bao đóng của hợp, nên $a(\mathcal{A}) = \overline{\bigcup \mathcal{A}}$ với một tập $\mathcal{A}$ gồm các tập đóng.
3. Đường thẳng mở rộng $[-\infty, \infty]$ với $a(A) = \sup A$ và $a(\varnothing) = -\infty$ là một đại số.

## Đếm các đại số trên một tập hữu hạn

Với một đơn tử trên các tập hữu hạn, gói `monad` liệt kê các đại số trên $\{0, \dots, n - 1\}$. Luật đơn vị cố định $a$ trên ảnh của $\eta_X$, nên chỉ các giá trị khác của $a$ là tự do.

::: algorithm alg:mnd-algebras (Các đại số của một đơn tử trên một tập hữu hạn)
1. đặt $t = |T(X)|$, và đặt $a(\eta_X(x)) = x$ với mỗi $x \in X$
2. với mỗi cách chọn các giá trị còn lại của $a \colon T(X) \to X$
3. | tính bảng của $T(a) \colon T(T(X)) \to T(X)$
4. | nếu $a(\mu_X(s)) = a(T(a)(s))$ với mỗi $s \in T(T(X))$, ghi lại $a$
5. trả về các ánh xạ đã ghi lại
:::

::: lean alg:mnd-algebras
:::

Có nhiều nhất $n^{t - n}$ cách chọn ở bước 2, và mỗi cách tốn $O(|T(T(X))|)$ bước. Với đơn tử maybe trên $3$ điểm, thuật toán tìm ra $3$ cách chọn điểm gốc. Với đơn tử tập lũy thừa trên $2$ điểm, nó tìm ra $2$ thứ tự biến tập thành một xích. Với $\mathbb{Z}/2 \times -$ trên $3$ điểm, nó tìm ra $4$ tác động của $\mathbb{Z}/2$ lên một tập $3$ phần tử. Đơn tử danh sách là vô hạn, nên hàm `ListAlgebras` dùng các danh sách có độ dài không quá $3$, và trên $2$ điểm nó tìm ra $4$ vị nhóm. Sau đây là phép thử của bước 4.

```go file=examples/F6/monad/monad.go region=algebras
Ta := T.Map(a, n) // T(a): T(T(X)) → T(X)
for s := range mu {
    if a[mu[s]] != a[Ta[s]] { // a ∘ μ = a ∘ T(a)
        return
    }
}
out = append(out, append([]int{}, a...))
```

::: check chk:mnd-algebras
1. Cấu trúc vị nhóm nào trên $\{0, 1, 2\}$ cho đại số danh sách với $a(w) = \max w$ và $a([\,]) = 0$?
2. Với đơn tử tập lũy thừa, $(\mathbb{N}, \max)$ với $a(\varnothing) = 0$ có phải là một đại số không? Tại sao?
3. Chứng minh rằng các phần tử đóng của một toán tử bao đóng đóng với các cận dưới lớn nhất tồn tại trong tập sắp thứ tự bộ phận.
:::
