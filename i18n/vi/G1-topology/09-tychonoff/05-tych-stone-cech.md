---
title: Compact hóa Stone-Čech
source: content/G1-topology/09-tychonoff/05-tych-stone-cech.md
source_hash: "e4e4abf2"
translator: agent
reviewed_by: ""
---

Compact hóa một điểm của @def:tcpt-one-point thêm càng ít điểm càng tốt vào một không gian Hausdorff compact địa phương. Mục này thêm càng nhiều càng tốt. Theo @thm:ury-cube-embedding, một không gian chính quy hoàn toàn $X$ nằm trong một khối lập phương $[0, 1]^J$. Khối lập phương này compact theo @thm:tych-tychonoff, nên bao đóng của $X$ trong nó là một không gian Hausdorff compact chứa $X$ như một không gian con trù mật. Bao đóng này có một tính chất phổ dụng.

::: definition def:tych-stone-cech (Compact hóa Stone-Čech)
Cho $X$ là một không gian chính quy hoàn toàn. Một **compact hóa Stone-Čech** của $X$ là một không gian Hausdorff compact $\beta X$ cùng với một phép nhúng $\iota \colon X \to \beta X$ có ảnh trù mật, và có tính chất mở rộng sau. Với mỗi ánh xạ liên tục $f \colon X \to K$ tới một không gian Hausdorff compact $K$, có duy nhất một ánh xạ liên tục $\bar{f} \colon \beta X \to K$ với $\bar{f} \circ \iota = f$.
:::

::: lean def:tych-stone-cech
:::

::: theorem thm:tych-stone-cech (Sự tồn tại và tính duy nhất) {lean="none: thư viện này chỉ có sự tồn tại, chưa có tính duy nhất"}
Mỗi không gian chính quy hoàn toàn $X$ có một compact hóa Stone-Čech. Nếu $(\beta X, \iota)$ và $(\beta' X, \iota')$ là hai compact hóa như vậy thì có một phép đồng phôi $h \colon \beta X \to \beta' X$ với $h \circ \iota = \iota'$.
:::

::: proof
Trước hết là một nhận xét về tính duy nhất của các ánh xạ. Cho $g_1, g_2 \colon Z \to K$ liên tục, với $K$ là một không gian Hausdorff. Nếu $g_1(z) \ne g_2(z)$ thì các tập mở rời nhau quanh $g_1(z)$ và $g_2(z)$ cho một tập mở quanh $z$ mà trên đó $g_1 \ne g_2$. Vậy tập nơi $g_1 = g_2$ là đóng. Nếu nó trù mật thì $g_1 = g_2$.

Sự tồn tại. Cho $J$ là tập các ánh xạ liên tục $X \to [0, 1]$, và cho $e \colon X \to [0, 1]^J$ là phép nhúng $e(x) = (u(x))_{u \in J}$ của @thm:ury-cube-embedding. Đặt $\beta X$ là bao đóng của $e(X)$ và $\iota = e$. Khối lập phương compact theo @thm:tych-tychonoff và là một không gian Hausdorff theo @prop:tych-hausdorff-product. Vậy $\beta X$ là một không gian Hausdorff compact theo @thm:tcpt-closed-subset, và $e(X)$ trù mật trong nó.

Cho $f \colon X \to K$ liên tục, với $K$ Hausdorff compact. Không gian $K$ chuẩn tắc theo @thm:sax-compact-normal, nên nó chính quy hoàn toàn. Cho $I$ là tập các ánh xạ liên tục $K \to [0, 1]$, và cho $e_K \colon K \to [0, 1]^I$ là phép nhúng của nó. Với $g \in I$, ánh xạ $g \circ f$ thuộc $J$. Định nghĩa $\varphi \colon [0, 1]^J \to [0, 1]^I$ bởi $\varphi(t)_g = t_{g \circ f}$. Mỗi tọa độ của $\varphi$ là một phép chiếu, nên $\varphi$ liên tục theo @thm:spq-product-universal. Với $x \in X$, ta có $\varphi(e(x)) = (g(f(x)))_{g \in I} = e_K(f(x))$.

Tập $e_K(K)$ compact theo @thm:tcpt-image, nên nó đóng trong khối lập phương theo @thm:tcpt-compact-closed. Nó chứa $\varphi(e(X))$, và $\varphi$ liên tục, nên nó chứa $\varphi(\beta X)$. Đặt $\bar{f} = e_K^{-1} \circ \varphi$ trên $\beta X$. Nó liên tục, vì $e_K$ là một phép nhúng, và $\bar{f}(e(x)) = f(x)$. Theo nhận xét, $\bar{f}$ là duy nhất.

Tính duy nhất. Áp dụng tính chất của $\beta X$ cho $\iota'$ và tính chất của $\beta' X$ cho $\iota$. Điều này cho các ánh xạ liên tục $h \colon \beta X \to \beta' X$ và $k \colon \beta' X \to \beta X$ với $h \circ \iota = \iota'$ và $k \circ \iota' = \iota$. Khi đó $k \circ h$ và ánh xạ đồng nhất trùng nhau trên tập trù mật $\iota(X)$, nên $k \circ h$ là ánh xạ đồng nhất theo nhận xét. Tương tự, $h \circ k$ là ánh xạ đồng nhất, và $h$ là một phép đồng phôi.
:::

Năm 1937, E. Čech đã dựng $\beta X$ theo cách này, như một bao đóng trong một khối lập phương [@cech1937]. Cùng năm đó, M. H. Stone tìm ra nó bằng một phương pháp khác, làm việc với các tập đóng và các đại số Boole [@stone1937].

## Không gian các siêu lọc trên các số tự nhiên

Với một không gian rời rạc, compact hóa Stone-Čech có một dạng cụ thể. Ta làm điều này cho $\mathbb{N}$. Cho $\beta \mathbb{N}$ là tập mọi siêu lọc trên $\mathbb{N}$. Với $A \subseteq \mathbb{N}$, đặt $\hat{A} = \{ \mathcal{U} \in \beta \mathbb{N} : A \in \mathcal{U} \}$. Với $n \in \mathbb{N}$, cho $\iota(n)$ là siêu lọc chính gồm các tập chứa $n$.

::: theorem thm:tych-beta-n (Các siêu lọc trên các số tự nhiên)
1. Các tập $\hat{A}$ tạo thành một cơ sở của một tôpô trên $\beta \mathbb{N}$, và mỗi $\hat{A}$ vừa mở vừa đóng.
2. Với tôpô này, $\beta \mathbb{N}$ là một không gian Hausdorff compact, và $\iota$ là một phép nhúng của không gian rời rạc $\mathbb{N}$ có ảnh trù mật.
3. Cho $f \colon \mathbb{N} \to K$ là một ánh xạ tới một không gian Hausdorff compact $K$. Với $\mathcal{U} \in \beta \mathbb{N}$, cho $\bar{f}(\mathcal{U})$ là giới hạn của siêu lọc ảnh $f(\mathcal{U})$. Khi đó $\bar{f}$ liên tục và $\bar{f} \circ \iota = f$.

Vậy $(\beta \mathbb{N}, \iota)$ là compact hóa Stone-Čech của $\mathbb{N}$.
:::

::: proof
1. Một siêu lọc chứa $A \cap B$ khi và chỉ khi nó chứa $A$ và $B$, nên $\hat{A} \cap \hat{B} = \widehat{A \cap B}$. Ngoài ra $\hat{\mathbb{N}} = \beta \mathbb{N}$. Vậy các tập $\hat{A}$ tạo thành một cơ sở. Mỗi siêu lọc chứa đúng một trong hai tập $A$ và $\mathbb{N} \setminus A$, nên phần bù của $\hat{A}$ là tập mở $\widehat{\mathbb{N} \setminus A}$.

2. Nếu $\mathcal{U} \ne \mathcal{V}$ thì có một tập $A$ thuộc $\mathcal{U}$ và không thuộc $\mathcal{V}$, nên $\mathbb{N} \setminus A \in \mathcal{V}$. Các tập mở rời nhau $\hat{A}$ và $\widehat{\mathbb{N} \setminus A}$ tách $\mathcal{U}$ và $\mathcal{V}$. Về tính compact, gửi $\mathcal{U}$ tới hàm chỉ thị $\chi_{\mathcal{U}}$ của nó trong khối lập phương Cantor $\{ 0, 1 \}^{\mathcal{P}(\mathbb{N})}$. Ánh xạ này là đơn ánh. Một hàm $\chi$ trên $\mathcal{P}(\mathbb{N})$ là hàm chỉ thị của một siêu lọc khi và chỉ khi $\chi(\varnothing) = 0$ và, với mọi $A$ và $B$, $\chi(A \cap B) = \min(\chi(A), \chi(B))$ và $\chi(A) + \chi(\mathbb{N} \setminus A) = 1$. Mỗi điều kiện chỉ liên quan đến hữu hạn tọa độ, nên nó đúng trên một tập đóng. Do đó ảnh của $\beta \mathbb{N}$ là đóng, và nó compact theo @thm:tych-cantor-cube và @thm:tcpt-closed-subset. Các tập mở tiền cơ sở $\chi(A) = 1$ và $\chi(A) = 0$ của khối lập phương giao với ảnh theo đúng ảnh của $\hat{A}$ và $\widehat{\mathbb{N} \setminus A}$. Vậy ánh xạ này là một phép đồng phôi lên ảnh của nó, và $\beta \mathbb{N}$ compact. Tiếp theo, $\widehat{\{ n \}} = \{ \iota(n) \}$, nên các điểm $\iota(n)$ là cô lập và $\iota$ là một phép nhúng của không gian rời rạc $\mathbb{N}$. Một tập $\hat{A}$ khác rỗng có $A \ne \varnothing$, và nó chứa $\iota(a)$ với mỗi $a \in A$. Vậy $\iota(\mathbb{N})$ trù mật.

3. Ảnh $f(\mathcal{U})$ là một siêu lọc trên $K$ theo @prop:fil-image-ultrafilter. Nó hội tụ theo @thm:fil-compact-ultrafilters, và giới hạn của nó là duy nhất vì $K$ là một không gian Hausdorff. Vậy $\bar{f}$ được định nghĩa tốt. Ảnh của $\iota(n)$ là siêu lọc chính tại $f(n)$, nó hội tụ tới $f(n)$. Tính liên tục của $\bar{f}$ là @exr:tych-beta-n-extension.

Mỗi ánh xạ từ không gian rời rạc $\mathbb{N}$ đều liên tục, nên các phần 2 và 3 cho tính chất của @def:tych-stone-cech. Tính duy nhất của $\bar{f}$ suy ra từ nhận xét trong chứng minh của @thm:tych-stone-cech.
:::

@fig:tych-beta-n cho thấy tập mở cơ sở $\hat{A}$ ứng với các số chẵn. Các siêu lọc chính thì ít: chỉ có đếm được siêu lọc như vậy. Mỗi điểm khác của $\beta \mathbb{N}$ là một siêu lọc tự do, và sự tồn tại của nó cần bổ đề siêu lọc, @thm:club-ultrafilter-exists. Có rất nhiều siêu lọc như vậy.

::: proposition prop:tych-beta-n-size (Kích thước của $\beta \mathbb{N}$)
Không gian $\beta \mathbb{N}$ có $2^{\mathfrak{c}}$ điểm, với $\mathfrak{c}$ là lực lượng của $\mathbb{R}$.
:::

Cận trên thì dễ, vì một siêu lọc là một tập con của $\mathcal{P}(\mathbb{N})$, và $\mathcal{P}(\mathcal{P}(\mathbb{N}))$ có $2^{\mathfrak{c}}$ phần tử. Ta không chứng minh cận dưới; Engelking đưa ra một chứng minh [@engelking1989].

::: figure fig:tych-beta-n {fig=g1-tych-beta-n width=0.9}
Không gian $\beta \mathbb{N}$. Các điểm $\iota(0), \iota(1), \dots$ nằm trên một đường thẳng và là cô lập; các siêu lọc tự do tạo thành tập đóng ở bên phải. Tập $\hat{A}$ ứng với tập $A$ các số chẵn được tô bóng. Nó chứa các điểm $\iota(n)$ với $n$ chẵn và các siêu lọc tự do chứa $A$. Phần bù của nó, tập ứng với các số lẻ, cũng mở.
:::

Một dãy bị chặn $(x_n)$ các số thực là một ánh xạ từ $\mathbb{N}$ tới một đoạn compact. Theo phần 3, nó mở rộng được lên $\beta \mathbb{N}$. Giá trị của mở rộng này tại một siêu lọc tự do $\mathcal{U}$ là một giới hạn của $(x_n)$ dọc theo $\mathcal{U}$, và nó tồn tại với mỗi dãy bị chặn. Những giới hạn như vậy cho một cách gán một giới hạn cho mỗi dãy bị chặn, trùng với giới hạn thông thường trên các dãy hội tụ.

::: check chk:tych-stone-cech
1. Compact hóa Stone-Čech của một không gian Hausdorff compact $X$ là gì?
2. Tập $\hat{A}$ ứng với tập hữu hạn $A = \{ 0, 1, 2 \}$ có hữu hạn không?
3. Cho $x_n = (-1)^n$, và cho $\mathcal{U}$ là một siêu lọc tự do chứa các số chẵn. Giá trị $\bar{x}(\mathcal{U})$ là gì?
:::
