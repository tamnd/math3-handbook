---
title: Hội tụ điểm
source: content/G1-topology/12-function-spaces/01-fsp-pointwise.md
source_hash: "e77a7bbc"
translator: agent
reviewed_by: ""
---

Cho $X$ là một tập và $Y$ là một không gian tôpô. Tập $Y^X$ gồm mọi ánh xạ $X \to Y$ là tích của các bản sao của $Y$, mỗi bản sao ứng với một điểm của $X$, và phép chiếu lên thừa số tại $x$ là ánh xạ $f \mapsto f(x)$. Vậy $Y^X$ có tôpô tích của @def:spq-product.

::: definition def:fsp-pointwise (Tôpô hội tụ điểm)
**Tôpô hội tụ điểm** trên $Y^X$ là tôpô tích. Các tập mở tiền cơ sở của nó là các tập $\{ f : f(x) \in U \}$ với $x \in X$ và $U$ mở trong $Y$. Khi $X$ và $Y$ là các không gian tôpô, tập $C(X, Y)$ gồm các ánh xạ liên tục mang tôpô con.
:::

::: lean def:fsp-pointwise
:::

Một lân cận cơ sở của $f$ cố định hữu hạn điểm $x_1, \dots, x_k$ và các tập mở $U_i \ni f(x_i)$. Nó chứa các ánh xạ $g$ có $g(x_i) \in U_i$ với mọi $i$. Đồ thị của $g$ phải đi qua $k$ cửa sổ, và ở các chỗ khác nó tự do (@fig:fsp-pointwise).

::: figure fig:fsp-pointwise {fig=g1-fsp-pointwise width=0.7}
Một lân cận cơ sở của $f$ trong tôpô hội tụ điểm trên $\mathbb{R}^{[0, 1]}$. Nó cố định ba điểm $x_1, x_2, x_3$ và một khoảng mở quanh mỗi giá trị $f(x_i)$. Ánh xạ $g$ đi qua ba cửa sổ, nên nó nằm trong lân cận này, dù giữa các cửa sổ nó ở xa $f$.
:::

Tên gọi đến từ mệnh đề sau, chính là @lem:tych-projection cho lưới thay cho bộ lọc.

::: proposition prop:fsp-pointwise-product (Hội tụ trong tích)
Một lưới $(f_i)$ trong $Y^X$ hội tụ về $f$ theo tôpô hội tụ điểm khi và chỉ khi $f_i(x) \to f(x)$ trong $Y$ với mỗi $x \in X$.
:::

::: lean prop:fsp-pointwise-product
:::

@exr:fsp-pointwise-product yêu cầu chứng minh mệnh đề này. Giới hạn từng điểm của các ánh xạ liên tục có thể không liên tục, nên nói chung $C(X, Y)$ không phải là một tập con đóng của $Y^X$. Các ánh xạ $f_n(x) = x^n$ trên $[0, 1]$ là ví dụ của N3 (@ex:nsp-two-failures). Chúng hội tụ từng điểm về ánh xạ bằng $0$ trên $[0, 1)$ và bằng $1$ tại $1$ (@fig:fsp-power).

::: figure fig:fsp-power {fig=g1-fsp-power width=0.55}
Các ánh xạ $x^n$ trên $[0, 1]$ với $n = 1, 2, 4, 8, 16$. Tại mỗi điểm $x < 1$ các giá trị dần về $0$, còn tại $x = 1$ chúng đều bằng $1$. Giới hạn từng điểm có bước nhảy tại $1$. Không đồ thị nào của dãy nằm trong khoảng cách $1/4$ quanh giới hạn trên cả khoảng.
:::

Với tôpô này, không gian $\mathbb{R}^{[0, 1]}$ không đếm được thứ nhất, và dãy không tìm ra các tập đóng của nó. Trong luận án của mình, Baire chứng minh rằng giới hạn từng điểm của một dãy hàm liên tục trên $[0, 1]$ liên tục tại các điểm của một tập trù mật [@baire1899]. Hàm bằng $1$ trên $\mathbb{Q}$ và bằng $0$ ở chỗ khác không liên tục tại điểm nào, nên không dãy nào trong $C([0, 1], \mathbb{R})$ hội tụ từng điểm về nó. Tuy vậy, nó nằm trong bao đóng của $C([0, 1], \mathbb{R})$, vì bao đóng này là toàn bộ $\mathbb{R}^{[0, 1]}$ (@exr:fsp-closure-dense). Theo @thm:fil-closure-nets, có một lưới các hàm liên tục hội tụ về nó. Vậy trong các không gian hàm, ta cần đến các lưới của Chương 8.

::: check chk:fsp-pointwise
1. Trong $\mathbb{R}^{\mathbb{R}}$ với tôpô hội tụ điểm, dãy $f_n(x) = x/n$ có hội tụ không? Hội tụ về đâu?
2. Dãy $f_n = n \cdot \mathbf{1}_{\{ 1/n \}}$, bằng $n$ tại $1/n$ và bằng $0$ ở chỗ khác, có hội tụ từng điểm trên $[0, 1]$ không?
3. Tập $\{ f \in \mathbb{R}^{[0, 1]} : f(0) \le f(1) \}$ có đóng trong tôpô hội tụ điểm không?
:::
