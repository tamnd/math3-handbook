---
title: Bài tập
source: content/F7-type-theory/01-untyped-lambda/exercises.md
source_hash: "11e66156"
translator: agent
reviewed_by: ""
---

::: exercise exr:ulc-free-variables {level=1}
Với mỗi hạng thức, hãy vẽ cây của nó, nối mỗi lần xuất hiện ràng buộc với $\lambda$ của nó như trong @fig:ulc-tree, và tìm các biến tự do và kích thước của nó. Hạng thức nào là đóng?

1. $\lambda x.x y(\lambda y.y x)$
2. $(\lambda x.x x)(\lambda y.y z)x$
3. $x(\lambda x.\lambda y.x z)y$
4. $\lambda x.\lambda y.y(\lambda z.z x)$
:::

::: exercise exr:ulc-reduce-k {level=1}
Hãy rút gọn $(\lambda x.\lambda y.x)a b$ và $(\lambda x.\lambda y.y)a b$ về dạng chuẩn tắc, mỗi lần một bước β. Rồi hãy rút gọn $S K K a$ theo thứ tự chuẩn tắc, với $S$ và $K$ như trong @sec:ulc-beta-eta, và cho biết hạng thức $S K K$ hành xử như hàm nào.
:::

::: exercise exr:ulc-indices {level=1}
1. Hãy dịch $\lambda x.\lambda y.x(\lambda z.z y)$, $\lambda x.(\lambda y.y x)(\lambda z.x z)$ và $Y = \lambda f.(\lambda x.f(x x))(\lambda x.f(x x))$ sang chỉ số de Bruijn.
2. Hãy dịch $\lambda.\lambda.0\,(\lambda.2\,1\,0)$ và $(\lambda.0\,0)(\lambda.\lambda.1)$ trở lại thành các hạng thức có tên.
:::

::: exercise exr:ulc-alpha {level=1}
Hãy xác định cặp nào tương đương α, trước hết bằng @def:ulc-alpha rồi bằng phép dịch của @def:ulc-de-bruijn.

1. $\lambda x.\lambda y.x y(\lambda z.z)$ và $\lambda y.\lambda x.y x(\lambda x.x)$
2. $\lambda x.\lambda y.x y z$ và $\lambda z.\lambda y.z y x$
3. $\lambda x.x(\lambda x.x)$ và $\lambda y.y(\lambda x.y)$
4. $\lambda x.\lambda x.x$ và $\lambda y.\lambda x.x$
:::

::: exercise exr:ulc-rename {level=2}
Hãy tính mỗi phép thế bằng @def:ulc-substitution, và nêu điều kiện áp dụng tại mỗi $\lambda$.

1. $(\lambda y.x y)[x := y z]$
2. $(\lambda x.\lambda y.x y z)[z := x y]$
3. $(\lambda y.y(\lambda x.x y))[x := y]$
:::

::: exercise exr:ulc-develop {level=2}
1. Hãy chứng minh rằng $M \Rightarrow M^*$ với mọi hạng thức $M$.
2. Hãy tính $M^*$ với $M = \Omega$, với $M = (\lambda x.(\lambda y.y x)z)w$, và với $M = (\lambda x.x x x)(\lambda x.x x x)$.
3. Cho $M = (\lambda x.x x)(\lambda y.(\lambda z.z)y)$. Hãy chỉ ra rằng $M^*$ không ở dạng chuẩn tắc, và rằng $M^{**}$ là dạng chuẩn tắc của $M$.
:::

::: exercise exr:ulc-weak-not-strong {level=2}
1. Hãy đưa ra một hạng thức đóng chuẩn hóa yếu và không chuẩn hóa mạnh.
2. Hãy chứng minh rằng mọi hạng thức con của một hạng thức chuẩn hóa mạnh đều chuẩn hóa mạnh.
3. Hãy chỉ ra rằng phần 2 sai với các hạng thức chuẩn hóa yếu.
4. Hãy đưa ra các hạng thức chuẩn hóa mạnh $M$ và $N$ sao cho $M N$ không chuẩn hóa yếu.
:::

::: exercise exr:ulc-eta {level=2}
Hãy chứng minh khẳng định thứ nhất của @prop:ulc-eta-confluent: nếu $M \to_\eta N_1$ và $M \to_\eta N_2$, thì $N_1 = N_2$, hoặc có một $P$ với $N_1 \to_\eta P$ và $N_2 \to_\eta P$. Trước hết hãy chỉ ra rằng một bước η không thay đổi tập các biến tự do.
:::

::: exercise exr:ulc-substitution-lemma-fails {level=2}
Hãy chỉ ra bằng một ví dụ rằng @thm:ulc-substitution-lemma sai khi không có điều kiện $x \notin \operatorname{FV}(L)$, và tìm trường hợp của chứng minh dùng điều kiện đó.
:::

::: exercise exr:ulc-twenty {level=2 compute=true}
Hãy rút gọn bằng tay các hàng 5, 13 và 19 của bảng trong @sec:ulc-strategies, theo thứ tự chuẩn tắc và theo thứ tự áp dụng, và kiểm tra số bước trong bảng. Rồi hãy kiểm tra các phép rút gọn của bạn bằng lệnh `ulc` của gói, lệnh in ra vết chạy của thứ tự chuẩn tắc, và với cờ `-a` thì in ra vết chạy của thứ tự áp dụng.
:::

::: exercise exr:ulc-lean-shift {level=2 lean=true}
Hãy định nghĩa trong Lean các hạng thức có chỉ số và không có biến có tên như một kiểu quy nạp `Tm` với các hàm tạo `var`, `lam` và `app`, và phép dịch chuyển $\mathrm{shift}^1_c$ của @def:ulc-shift như một hàm `Tm.shift (c : Nat) : Tm → Tm`. Hãy kiểm tra $\mathrm{shift}^1_0(M) = 1\,(\lambda.0\,2)$ với $M = 0\,(\lambda.0\,1)$ bằng `rfl`. Rồi hãy định nghĩa kích thước của một hạng thức và chứng minh rằng một phép dịch chuyển không thay đổi nó.
:::

::: lean exr:ulc-lean-shift
:::

::: exercise exr:ulc-substitution-alpha {level=3}
Hãy chứng minh hai sự kiện ở đầu chứng minh của @thm:ulc-substitution-lemma.

1. Nếu $x \notin \operatorname{FV}(M)$, thì $M[x := N] = M$, như các cây.
2. Nếu $M =_\alpha M'$, thì $M[x := N] =_\alpha M'[x := N]$.

Hãy chứng minh thêm rằng $\operatorname{FV}(M[x := N]) = (\operatorname{FV}(M) \setminus \{ x \}) \cup \operatorname{FV}(N)$ khi $x \in \operatorname{FV}(M)$.
:::

::: exercise exr:ulc-de-bruijn-proof {level=3}
Hãy chứng minh phần 2 của @thm:ulc-de-bruijn. Hãy chọn các biến ràng buộc của $M$ khác $x$ và khác các biến tự do của $N$. Sau đó hãy chứng minh, bằng quy nạp theo $M$, một phát biểu cho mọi danh sách $\Gamma$ các tên của các biến ràng buộc của $M$, có độ dài $k$: $\ulcorner M[x := N] \urcorner_\Gamma = \ulcorner M \urcorner_{x, \Gamma}[k := \ulcorner N \urcorner]$.
:::

::: exercise exr:ulc-triangle-proof {level=3}
Hãy chứng minh phần 3 của @lem:ulc-parallel: nếu $M \Rightarrow M'$ và $N \Rightarrow N'$, thì $M[x := N] \Rightarrow M'[x := N']$. Trước hết hãy chỉ ra rằng $M \Rightarrow M'$ kéo theo $\operatorname{FV}(M') \subseteq \operatorname{FV}(M)$.
:::

::: exercise exr:ulc-church-rosser-proof {level=3}
Viết $M \downarrow N$ khi $M$ và $N$ có một kết quả rút gọn chung. Hãy chứng minh rằng $\downarrow$ là một quan hệ tương đương, và rằng nó chứa $\to_\beta$. Hãy suy ra phần 1 của @prop:ulc-unique-normal-form. Rồi hãy chứng minh rằng nếu $M =_\beta N$ và $N$ ở dạng chuẩn tắc, thì $M \twoheadrightarrow_\beta N$.
:::

::: exercise exr:ulc-nu {level=3}
1. Một cây trong đó mỗi nút có hữu hạn con và không có đường đi vô hạn nào từ gốc là hữu hạn. Hãy chứng minh điều này.
2. Hãy suy ra rằng $\nu(M)$ tồn tại với mỗi $M \in \mathrm{SN}$, và rằng $\nu(M) > \nu(N)$ khi $M \to_\beta N$.
3. Hãy chỉ ra từ @fig:ulc-opening rằng $\nu((\lambda x.x x)((\lambda y.y)z)) = 3$.
:::

::: exercise exr:ulc-church1941 {level=4 source=church1941}
Trong phép tính λI, $\lambda x.M$ chỉ là một hạng thức khi $x \in \operatorname{FV}(M)$. Phép tính của Church trong những năm 1930 có hạn chế này, và cuốn sách của ông xét phép tính λI bên cạnh phép tính đầy đủ [@church1941].

1. Hãy chỉ ra rằng $K$ không phải một λI-hạng thức, rằng $I$ và $\Omega$ là các λI-hạng thức, và rằng $(\lambda x.y)\,\Omega$ không phải.
2. Hãy chỉ ra rằng một bước β đưa một λI-hạng thức tới một λI-hạng thức, và không thay đổi tập các biến tự do của nó.
3. Hãy chỉ ra rằng trong phép tính λI một bước β không bao giờ xóa một hạng thức con có một bước: nếu $(\lambda x.M) N$ là một λI-hạng thức và $N$ có một phép rút gọn vô hạn, thì $M[x := N]$ cũng vậy.
4. Hạng thức của phần 2 của @prop:ulc-omega và hạng thức của hàng 6 của bảng trong @sec:ulc-strategies chuẩn hóa yếu và không chuẩn hóa mạnh. Hãy giải thích, bằng phần 3, vì sao mỗi hạng thức đó cần một $\lambda$ không được phép trong phép tính λI.
:::

::: exercise exr:ulc-takahashi {level=4 source=takahashi1995}
Phương pháp của Takahashi dùng được cho các hệ quy tắc khác. Các hạng thức của logic tổ hợp được dựng từ các biến và hai hằng $\mathsf{K}$ và $\mathsf{S}$ bằng phép áp dụng, với các bước $\mathsf{K} P Q \to P$ và $\mathsf{S} P Q R \to P R(Q R)$ ở bất kỳ đâu trong một hạng thức. Hãy định nghĩa phép rút gọn song song và khai triển đầy đủ cho các hạng thức này, chứng minh tính chất tam giác, và suy ra rằng các bước là hợp lưu.
:::
