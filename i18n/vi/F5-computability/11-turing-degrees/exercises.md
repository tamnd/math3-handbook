---
title: "Bài tập"
source: content/F5-computability/11-turing-degrees/exercises.md
source_hash: "26e22e55"
translator: agent
reviewed_by: ""
---

::: exercise exr:tdeg-antisymmetric {level=1}
Quan hệ $\le_m$ có phản đối xứng trên các tập không: $A \le_m B$ và $B \le_m A$ có kéo theo $A = B$ không?
:::

::: exercise exr:tdeg-k-join {level=1}
Hãy chứng tỏ rằng $K \oplus K \equiv_m K$, và rằng $K \oplus \overline{K}$ không phải là tập c.e. và phần bù của nó cũng không phải là tập c.e.
:::

::: exercise exr:tdeg-finite-simple {level=1}
Một tập hữu hạn có đơn không? Một tập quyết định được có phần bù vô hạn có đơn không?
:::

::: exercise exr:tdeg-zero-degree {level=1}
Hãy chứng tỏ rằng $\emptyset$, $\mathbb{N}$ và tập các số chẵn đều nằm trong $\mathbf{0}$, mặc dù các bậc m của chúng khác nhau.
:::

::: exercise exr:tdeg-m-not-one {level=2}
Hãy chứng tỏ rằng $\{ 0 \} \equiv_m \{ 0, 1 \}$ nhưng không có $\{ 0, 1 \} \le_1 \{ 0 \}$. Vậy các bậc $1$ tách một số bậc m.
:::

::: exercise exr:tdeg-diagonal-creative {level=2}
Hãy chứng tỏ rằng $\{ e : \varphi_e(e) = 0 \}$ là sáng tạo.
:::

::: exercise exr:tdeg-productive {level=2}
Hãy chứng tỏ rằng $\overline{K}$, $E = \{ e : W_e = \emptyset \}$ và $\mathrm{Tot}$ là sản sinh, bằng cách dùng @prop:tdeg-k-creative.
:::

::: exercise exr:tdeg-join-lub {level=2}
Hãy chứng tỏ rằng $\deg(A \oplus B)$ là cận trên nhỏ nhất của $\deg(A)$ và $\deg(B)$ trong các bậc Turing.
:::

::: exercise exr:tdeg-simple-intersection {level=2}
Cho $S_1$ và $S_2$ là các tập đơn. Hãy chứng tỏ rằng $S_1 \cap S_2$ là đơn.
:::

::: exercise exr:tdeg-above-uncountable {level=2}
Hãy chứng tỏ rằng phía trên mỗi bậc $\mathbf{a}$ có không đếm được bậc.
:::

::: exercise exr:tdeg-injury-bound {level=3}
Hãy chứng tỏ rằng trong @alg:tdeg-friedberg-muchnik, yêu cầu $R_i$ hành động nhiều nhất $2^i$ lần.
:::

::: exercise exr:tdeg-independent {level=3}
Hãy dựng các tập $A_0, A_1, A_2, \dots \le_T \emptyset'$ với $A_i \not\le_T A_j$ với mọi $i \ne j$. Hãy dùng các mở rộng hữu hạn với một xâu cho mỗi tập.
:::

::: exercise exr:tdeg-relative {level=3}
Hãy chứng tỏ rằng với mỗi tập $C$ có các tập $A, B$ với $C \le_T A$, $C \le_T B$, $A, B \le_T C'$, $A \not\le_T B$ và $B \not\le_T A$.
:::

::: exercise exr:tdeg-effective-inseparable {level=3}
Cho $A = \{ e : \varphi_e(e) = 0 \}$ và $B = \{ e : \varphi_e(e) = 1 \}$. Hãy tìm một hàm toàn phần tính được $q$ sao cho $q(a, b) \notin W_a \cup W_b$ mỗi khi $A \subseteq W_a$, $B \subseteq W_b$ và $W_a \cap W_b = \emptyset$. Hãy suy ra lại @thm:cenum-inseparable.
:::

::: exercise exr:tdeg-post1944 {level=4 source=post1944}
Hãy đọc bài diễn văn của Post. Ông gọi một tập c.e. $S$ có phần bù vô hạn là *siêu đơn* nếu không có dãy tính được nào gồm các tập hữu hạn đôi một rời nhau $D_0, D_1, \dots$ mà tất cả đều giao với $\overline{S}$. Ở đây một chương trình trên đầu vào $n$ xuất ra danh sách của $D_n$. Hãy chứng tỏ rằng một tập siêu đơn là đơn. Post đã loại trừ những phép quy dẫn nào từ $K$ về một tập siêu đơn?
:::

::: exercise exr:tdeg-friedberg1957 {level=4 source=friedberg1957}
Hãy đọc ghi chú của Friedberg. Hãy so sánh cách dựng của ông với @alg:tdeg-friedberg-muchnik: ông chọn các nhân chứng như thế nào, và ông bảo vệ một phép tính như thế nào?
:::

::: exercise exr:tdeg-compute {level=2 compute=true}
Hãy dùng gói Go `examples/F5/priority`.

1. Hãy chạy `FriedbergMuchnik(First(50), 300)`. Hãy đếm số lần hành động, tìm lần cuối cùng, và kiểm tra rằng không yêu cầu nào bị tổn thương. Hãy giải thích vì sao.
2. Hãy chạy lại với `Wait` đặt trước `First(49)`. Những yêu cầu nào bị tổn thương, và bao nhiêu lần?
:::

::: exercise exr:tdeg-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng hai hàm đệ quy bộ phận $f, g \colon \mathbb{N} \rightharpoonup \mathbb{N}$ là tương đương Turing, `f ≡ᵀ g`, bằng cách dùng `partrec_iff_forall_turingReducible`. Điều này nói gì về `TuringDegree` của một hàm đệ quy bộ phận?
:::

::: lean exr:tdeg-lean
:::
