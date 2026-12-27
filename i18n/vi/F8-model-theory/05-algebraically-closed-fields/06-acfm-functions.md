---
title: "Hàm định nghĩa được"
source: content/F8-model-theory/05-algebraically-closed-fields/06-acfm-functions.md
source_hash: "e1446f3c"
translator: agent
reviewed_by: ""
---

Ta mô tả mỗi tập định nghĩa được bằng các đa thức. Mục này chỉ ra rằng ta mô tả được mỗi hàm định nghĩa được bằng các hàm hữu tỉ, trên từng mảnh một, sai khác một lũy thừa bậc $p$ ở đặc số $p$. Chứng minh là một lập luận compact dựa trên @thm:acfm-closure.

Trong mục này $K$ là một trường đóng đại số có đặc số $p \geq 0$, và $k$ là một trường con của $K$. Ở đặc số $0$, ta đọc $p^e$ là $1$ với mỗi $e$. Một tập hay một hàm là *trên* $k$ nếu một công thức có tham số trong $k$ định nghĩa tập ấy hay định nghĩa đồ thị của hàm ấy.

::: theorem thm:acfm-functions (Hàm định nghĩa được là hữu tỉ từng mảnh)
Cho $X \subseteq K^n$ và $f \colon X \to K$ định nghĩa được trên $k$. Khi đó có một số $e \geq 0$, các tập $X_1, \dots, X_s$ và các đa thức $g_i, h_i \in k[x_1, \dots, x_n]$ có các tính chất sau.

1. Các tập $X_i$ rời nhau, hợp của chúng là $X$, và mỗi $X_i$ được định nghĩa bởi một công thức không có lượng từ với tham số trong $k$.
2. Ta có $h_i(a) \neq 0$ và $f(a)^{p^e} = g_i(a) / h_i(a)$ với mỗi $i$ và mỗi $a \in X_i$.
:::

Một hàm $f \colon X \to K^m$ là $m$ hàm vào $K$, nên định lý áp dụng được cho từng tọa độ.

::: proof
Nếu $X$ rỗng thì không có gì phải chứng minh. Vậy giả sử $X \neq \emptyset$. Cho $\varphi(x)$ là một công thức định nghĩa $X$ và $\gamma(x, y)$ là một công thức định nghĩa đồ thị của $f$, cả hai trên $k$. Với $g, h \in k[x]$ và $e \geq 0$, đặt
$$ \psi_{g, h, e}(x) \ = \ h(x) \neq 0 \ \wedge \ \forall y \, \bigl( \gamma(x, y) \rightarrow h(x) \, y^{p^e} = g(x) \bigr) . $$
Ta dùng tính compact trong bốn bước.

*Các ký hiệu mới.* Gọi $\mathcal{L}_k$ là $\mathcal{L}_{\mathrm{ring}}$ cùng với một hằng cho mỗi phần tử của $k$, và gọi $K_k$ là $K$ với các hằng này. Thêm các hằng mới $c = (c_1, \dots, c_n)$.

*Các câu.* Gọi $\Sigma$ là tập gồm mọi $\mathcal{L}_k$-câu đúng trong $K_k$, cùng với $\varphi(c)$ và mọi câu $\neg \psi_{g, h, e}(c)$. Ta chỉ ra rằng $\Sigma$ không có mô hình. Giả sử $\mathfrak{N} \models \Sigma$. Khi đó $N$ là một trường đóng đại số. Các hằng cho $k$ gọi tên các phần tử của một trường con $k'$ của $N$, vì các phương trình giữa chúng là những câu của $\Sigma$. Câu “$\gamma$ là đồ thị của một hàm trên tập $\varphi$” đúng trong $K_k$, nên đúng trong $\mathfrak{N}$. Gọi $a$ là giá trị của $c$ trong $N$. Khi đó $N \models \varphi(a)$, và có đúng một $b \in N$ sao cho $N \models \gamma(a, b)$. Vậy $b \in \operatorname{dcl}(k' \cup \{a_1, \dots, a_n\})$ trong $N$. Theo phần 2 của @thm:acfm-closure, áp dụng trong $N$, có một lũy thừa $b^{p^e}$ nằm trong trường sinh bởi $k'$ và $a$. Vậy $b^{p^e} = g(a) / h(a)$ với $g, h \in k[x]$ và $h(a) \neq 0$, và $N \models \psi_{g, h, e}(a)$. Điều này không thể đúng trong một mô hình của $\Sigma$.

*Một phần hữu hạn.* Theo @thm:lsk-compactness, có một phần hữu hạn của $\Sigma$ không có mô hình. Vậy có hữu hạn bộ ba $(g_i, h_i, e_i)$, với $i = 1, \dots, s$, sao cho các câu đúng trong $K_k$ cùng với $\varphi(c)$ và $\neg \psi_{g_i, h_i, e_i}(c)$ với $i \leq s$ không có mô hình.

*Một mô hình của phần hữu hạn.* Nếu có $a \in X$ không thỏa mãn công thức $\psi_{g_i, h_i, e_i}$ nào, thì $K_k$ với $c$ được đọc là $a$ là một mô hình như thế. Vậy mỗi $a \in X$ thỏa mãn một công thức $\psi_{g_i, h_i, e_i}(x)$ nào đó.

Bây giờ đặt $e = \max_i e_i$. Nếu $h_i(a) f(a)^{p^{e_i}} = g_i(a)$, thì $h_i(a)^{q} f(a)^{p^e} = g_i(a)^{q}$ với $q = p^{e - e_i}$. Vậy ta có thể thay $g_i$ bằng $g_i^q$ và $h_i$ bằng $h_i^q$, và giả sử $e_i = e$. Gọi $Y_i$ là tập các $a \in X$ thỏa mãn $\psi_{g_i, h_i, e}$, và đặt $X_i = Y_i \setminus (Y_1 \cup \dots \cup Y_{i - 1})$. Các tập này rời nhau, hợp của chúng là $X$, và chúng định nghĩa được trên $k$. Theo @thm:acfm-elimination, mỗi $X_i$ được định nghĩa bởi một công thức không có lượng từ với tham số trong $k$. Trên $X_i \subseteq Y_i$ ta có $h_i \neq 0$ và $f^{p^e} = g_i / h_i$.
:::

Chứng minh dùng tính compact để biến vô hạn trường hợp thành hữu hạn trường hợp. Phần đại số nằm trọn trong @thm:acfm-closure: một phần tử $b$ mà điểm $a$ xác định thì thuần túy không tách được trên $k(a)$. Định lý đi từ một điểm đến một phát biểu đều cho mọi điểm.

::: example ex:acfm-functions (Ba hàm định nghĩa được)
1. Đặt $f(x) = x^{-1}$ với $x \neq 0$ và $f(0) = 0$. Khi đó $X_1 = \{x \neq 0\}$ với $g_1 = 1$, $h_1 = x$, và $X_2 = \{x = 0\}$ với $g_2 = 0$, $h_2 = 1$. Ở đây $e = 0$.
2. Ánh xạ $(x, y) \mapsto (x, xy)$ là một song ánh từ $\{x \neq 0\}$ lên $\{u \neq 0\}$. Ánh xạ ngược $(u, v) \mapsto (u, v / u)$ định nghĩa được trên $\mathbb{Q}$, và chỉ cần một mảnh.
3. Ở đặc số $p$, ánh xạ $x \mapsto x^{1/p}$ định nghĩa được trên $\mathbb{F}_p$, bởi $y^p = x$, và là một hàm, vì $y^p - a = (y - b)^p$ nếu $b^p = a$. Định lý cho ta $e = 1$, $g = x$ và $h = 1$. Không thể lấy $e = 0$. Thật vậy, có một mảnh $X_i$ có phần bù hữu hạn, theo @cor:acfm-line. Nếu $f = g / h$ trên mảnh này, thì $g(a)^p = a \, h(a)^p$ với vô hạn $a$, nên hai đa thức $g^p$ và $x h^p$ bằng nhau. Bậc của vế trái là một bội của $p$, còn bậc của vế phải thì không.
:::

Vậy ở đặc số $0$, một hàm định nghĩa được là một hàm hữu tỉ trên từng mảnh, với các mảnh được cho bởi các đa thức. Mục 5.9 dùng kết quả này trong chứng minh của @thm:acfm-inverse. Ở đặc số $p$, ánh xạ ngược của ánh xạ Frobenius là trở ngại, và phần 3 của ví dụ cho thấy rằng định lý không thể mạnh hơn.

::: check chk:acfm-functions
1. Cho $f \colon \mathbb{C} \to \mathbb{C}$ định nghĩa được trên $\mathbb{Q}$. Chỉ ra rằng $f$ trùng với một hàm hữu tỉ trên $\mathbb{Q}$ ở bên ngoài một tập hữu hạn.
2. Trong chứng minh, tính chất $\mathfrak{N}$ đóng đại số được dùng ở chỗ nào?
3. Viết hàm $f(x, y) = x$ nếu $y = 0$ và $f(x, y) = y^{-1}$ nếu $y \neq 0$ theo dạng của định lý.
:::
