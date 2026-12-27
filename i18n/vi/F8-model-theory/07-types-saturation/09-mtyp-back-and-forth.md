---
title: "Tiến lùi giữa các mô hình bão hòa"
source: content/F8-model-theory/07-types-saturation/09-mtyp-back-and-forth.md
source_hash: "acb8579a"
translator: agent
reviewed_by: ""
---

Mục 7.4 đã đưa việc khử lượng từ về các kiểu. Trong các mô hình $\aleph_0$-bão hòa, một kiểu trên một tập hữu hạn được thực hiện ngay khi kiểu ấy phi mâu thuẫn. Tính chất này biến cách rút gọn trên thành một phương pháp: mở rộng một ánh xạ giữa hai bộ hữu hạn, mỗi lần thêm một phần tử. Ta áp dụng phương pháp này cho các thứ tự rời rạc, và tìm mọi mô hình của chúng.

## Phương pháp

::: theorem thm:mtyp-back-and-forth (Khử lượng từ bằng tiến lùi)
Cho $T$ là một $\mathcal{L}$-lý thuyết. Giả sử điều kiện sau đúng với mọi mô hình $\aleph_0$-bão hòa $\mathfrak{M}$ và $\mathfrak{N}$ của $T$, với mỗi $n \geq 0$, và với mọi $a \in M^n$ và $b \in N^n$ thỏa mãn $\operatorname{qftp}(a) = \operatorname{qftp}(b)$: với mỗi $c \in M$, có một $d \in N$ thỏa mãn $\operatorname{qftp}(a, c) = \operatorname{qftp}(b, d)$. Khi đó $T$ có tính chất khử lượng từ.
:::

::: proof
*Khẳng định.* Nếu $\mathfrak{M}, \mathfrak{N}$ là các mô hình $\aleph_0$-bão hòa của $T$ và $\operatorname{qftp}(a) = \operatorname{qftp}(b)$, thì $\operatorname{tp}(a) = \operatorname{tp}(b)$. Bằng quy nạp theo $\varphi(x)$, ta chỉ ra rằng $\mathfrak{M} \models \varphi(a)$ khi và chỉ khi $\mathfrak{N} \models \varphi(b)$, đồng thời với mọi $\mathfrak{M}, \mathfrak{N}, a, b$ như vậy. Với các công thức nguyên tử, khẳng định đúng theo giả thiết, và với các phép nối, khẳng định suy ra từ giả thiết quy nạp. Cho $\varphi = \exists y \, \psi(x, y)$ và $\mathfrak{M} \models \psi(a, c)$. Giả thiết cho ta một $d$ thỏa mãn $\operatorname{qftp}(a, c) = \operatorname{qftp}(b, d)$, và theo giả thiết quy nạp, $\mathfrak{N} \models \psi(b, d)$. Chiều còn lại cũng như vậy khi đổi chỗ $\mathfrak{M}$ và $\mathfrak{N}$, vì giả thiết đúng với mọi cặp.

*Các bộ trong những mô hình bất kỳ.* Cho $a$ và $b$ là hai bộ có độ dài $n \geq 1$, lần lượt trong hai mô hình $\mathfrak{M}'$ và $\mathfrak{N}'$ của $T$, có cùng kiểu không có lượng từ. Theo @cor:mtyp-saturated-size, hai mô hình này có các mở rộng sơ cấp $\aleph_0$-bão hòa $\mathfrak{M}$ và $\mathfrak{N}$. Các kiểu không có lượng từ và các kiểu của $a$ và $b$ không đổi, nên khẳng định trên cho ta $\operatorname{tp}(a) = \operatorname{tp}(b)$. Theo @cor:mtyp-elimination, mỗi công thức có $n \geq 1$ biến tự do tương đương modulo $T$ với một công thức không có lượng từ.

*Các câu.* Nếu $\mathcal{L}$ có một ký hiệu hằng, thì @cor:mtyp-elimination kết thúc chứng minh. Nếu $\mathcal{L}$ không có ký hiệu hằng, thì các bộ rỗng của hai mô hình bất kỳ có cùng kiểu không có lượng từ, vì các câu không có lượng từ chỉ có thể được tạo thành từ $\bot$. Khẳng định trên với $n = 0$ chỉ ra rằng mọi mô hình $\aleph_0$-bão hòa của $T$ thỏa mãn cùng các câu, và do đó mọi mô hình của $T$ cũng vậy. Vậy $T$ đầy đủ hoặc không có mô hình, và @cor:mtyp-elimination lại áp dụng được.
:::

Trường hợp $n = 0$ giải thích @ex:qelm-empty. Khi không có ký hiệu hằng, giả thiết với $n = 0$ đòi hỏi mỗi phần tử của $\mathfrak{M}$ có một phần tử tương ứng trong $\mathfrak{N}$ với cùng kiểu không có lượng từ. Trong ví dụ ấy, một mô hình có mọi phần tử thuộc $P$ và một mô hình không có phần tử nào thuộc $P$ làm hỏng điều kiện này.

## Các thứ tự rời rạc

Cho $\mathcal{L} = \{<, S, S^{-1}\}$ với các ký hiệu hàm $S$ và $S^{-1}$. Cho $T_{\mathrm{dis}}$ là lý thuyết nói rằng $<$ là một thứ tự tuyến tính, rằng $S(S^{-1}(x)) = x = S^{-1}(S(x))$, rằng $x < S(x)$, và rằng không $y$ nào nằm hẳn giữa $x$ và $S(x)$. Viết $S^k$ cho $S$ được áp dụng $k$ lần, và $S^{-k}$ cho $S^{-1}$ được áp dụng $k$ lần. Mỗi hạng thức tương đương modulo $T_{\mathrm{dis}}$ với một $S^k(x)$ nào đó, trong đó $k \in \mathbb{Z}$.

Trong một mô hình, $S$ là tăng: nếu $x < y$, thì $S(x) \leq y < S(y)$, vì không có gì nằm giữa $x$ và $S(x)$. *Khoảng cách* từ $a$ tới $b$ là $k$ nếu $b = S^k(a)$, và là $\infty$ nếu không có $k$ như vậy. Viết $a \sim b$ nếu khoảng cách là hữu hạn. Lớp của $a$ là $\{S^k(a) : k \in \mathbb{Z}\}$, được sắp thứ tự như $\mathbb{Z}$. Lớp này là lồi: nếu $a < z < S^k(a)$ với $k \geq 1$, thì $z = S^j(a)$ với $0 < j < k$, bằng quy nạp theo $k$. Vậy các lớp được sắp thứ tự như sau: $[a] < [b]$ nếu $a < b$ và $a \not\sim b$. Với một thứ tự tuyến tính $I$, tập $I \times \mathbb{Z}$ với thứ tự từ điển và với $S(i, k) = (i, k + 1)$ là một mô hình.

::: theorem thm:mtyp-discrete-orders (Các thứ tự rời rạc không có điểm đầu mút)

1. Lý thuyết $T_{\mathrm{dis}}$ có tính chất khử lượng từ và là đầy đủ. Vậy lý thuyết này là một hệ tiên đề cho $\operatorname{Th}(\mathbb{Z}, <, S, S^{-1})$.
2. Mỗi mô hình của $T_{\mathrm{dis}}$ đẳng cấu với $I \times \mathbb{Z}$, trong đó $I$ là một thứ tự tuyến tính không rỗng, chính là thứ tự của các lớp.
3. Mô hình $I \times \mathbb{Z}$ là $\aleph_0$-bão hòa khi và chỉ khi $I$ trù mật và không có điểm đầu mút. Mô hình bão hòa đếm được là $\mathbb{Q} \times \mathbb{Z}$.
4. Cấu trúc $\mathbb{Z}$, xem là bản sao thứ nhất trong $\mathbb{Z} + \mathbb{Z} = \{0, 1\} \times \mathbb{Z}$, là một cấu trúc con sơ cấp.
:::

::: proof
1. Ta kiểm tra giả thiết của @thm:mtyp-back-and-forth. Cho $\operatorname{qftp}(a) = \operatorname{qftp}(b)$ trong hai mô hình $\aleph_0$-bão hòa $\mathfrak{M}, \mathfrak{N}$, và cho $c \in M$. Kiểu $\operatorname{qftp}(a)$ xác định các khoảng cách giữa các $a_i$ và thứ tự của các phần tử $S^k(a_i)$, nên các lớp của các $b_i$ nằm theo cùng thứ tự như các lớp của các $a_i$.

*Phần tử $c$ ở khoảng cách hữu hạn tới một $a_i$,* chẳng hạn $c = S^k(a_i)$. Đặt $d = S^k(b_i)$. Một công thức không có lượng từ $\theta(x, y)$ trở thành $\theta(x, S^k(x_i))$, một công thức không có lượng từ theo $x$, nên $\operatorname{qftp}(a, c) = \operatorname{qftp}(b, d)$.

*Phần tử $c$ ở khoảng cách vô hạn tới mọi $a_i$.* Lớp của $c$ nằm trên lớp của một số $a_i$ và nằm dưới lớp của các $a_i$ còn lại. Gọi $\Sigma(y)$ là tập công thức nói rằng $S^k(b_i) < y$ với mọi $k$ và với các $b_i$ mà $[a_i] < [c]$, và rằng $y < S^k(b_j)$ với mọi $k$ và với các $b_j$ mà $[c] < [a_j]$. Mỗi phần hữu hạn của $\Sigma$ đều có nghiệm. Giả sử $b_i$ thuộc lớp lớn nhất ở phía dưới và $b_j$ thuộc lớp nhỏ nhất ở phía trên. Khi đó $S^m(b_i)$ với $m$ đủ lớn là một nghiệm, vì $b_j$ nằm trên toàn bộ lớp của $b_i$. Nếu không có lớp nào ở phía dưới, ta dùng $S^{-m}(b_j)$, và nếu $n = 0$, ta dùng một phần tử $d$ bất kỳ. Vậy $\Sigma$ là một kiểu bộ phận trên một tập hữu hạn, và có một $d \in N$ thực hiện $\Sigma$ (@lem:mtyp-one-variable). Mỗi công thức nguyên tử có $y$ so sánh $S^m(y)$ với một $S^l(x_i)$ nào đó, hoặc với một $S^l(y)$, và có cùng chân trị tại $(a, c)$ và tại $(b, d)$.

Vậy $T_{\mathrm{dis}}$ có tính chất khử lượng từ. Vì $\mathcal{L}$ không có ký hiệu hằng, chứng minh của @thm:mtyp-back-and-forth chỉ ra rằng $T_{\mathrm{dis}}$ là đầy đủ. Chương 4 đã chứng minh việc khử này bằng tay trong @exr:qelm-integer-order.

2. Chọn một phần tử $e_i$ trong mỗi lớp $i$, nhờ tiên đề chọn. Ánh xạ $S^k(e_i) \mapsto (i, k)$ là toàn ánh lên $I \times \mathbb{Z}$, và bảo toàn $<$ và $S$ nhờ tính lồi.

3. Nếu $I$ có một phần tử lớn nhất $i$, thì tập $\{S^k((i, 0)) < y : k \in \mathbb{Z}\}$ là một kiểu bộ phận trên $\{(i, 0)\}$, và $I \times \mathbb{Z}$ bỏ qua kiểu này. Trường hợp có phần tử nhỏ nhất cũng như vậy. Nếu có $i < j$ trong $I$ mà không phần tử nào nằm giữa, thì $I \times \mathbb{Z}$ bỏ qua $\{S^k((i, 0)) < y < S^k((j, 0)) : k \in \mathbb{Z}\}$, và tập này là một kiểu bộ phận như trong phần 1. Ngược lại, cho $I$ trù mật và không có điểm đầu mút, $A$ hữu hạn và $p \in S_1(A)$, và giả sử $c$ thực hiện $p$ trong một mở rộng sơ cấp. Nếu $c = S^k(a)$ với $a \in A$, thì $c$ thuộc $I \times \mathbb{Z}$. Trong trường hợp còn lại, lớp của $c$ nằm giữa hai lớp của các phần tử của $A$, hoặc nằm ngoài tất cả các lớp ấy. Vì $I$ trù mật và không có điểm đầu mút, có một $(i, 0)$ nằm ở cùng vị trí. Theo tính toán của phần 1, $(i, 0)$ và $c$ có cùng kiểu không có lượng từ trên $A$, nên có cùng kiểu, nhờ tính chất khử lượng từ. Theo @thm:dfn-cantor, mỗi thứ tự trù mật đếm được không có điểm đầu mút đẳng cấu với $\mathbb{Q}$.

4. Bản sao thứ nhất đóng đối với $S$ và $S^{-1}$, nên là một cấu trúc con, và cũng là một mô hình. Vì $T_{\mathrm{dis}}$ có tính chất khử lượng từ, bản sao này là một cấu trúc con sơ cấp (@prop:qelm-elementary).
:::

@fig:mtyp-discrete cho thấy một mô hình $\aleph_0$-bão hòa.

::: figure fig:mtyp-discrete {fig=f8-mtyp-discrete width=0.95}
Mô hình $\mathbb{Q} \times \mathbb{Z}$: các bản sao của $\mathbb{Z}$ xếp thành một hàng, mỗi số hữu tỉ ứng với một bản sao. Giữa hai bản sao và ở phía ngoài mỗi bản sao còn có những bản sao khác. Hình vẽ cho thấy năm bản sao và vài điểm của mỗi bản sao.
:::

::: example ex:mtyp-z-plus-z (Thứ tự Z + Z không thuần nhất)
Đặt $\mathfrak{M} = \mathbb{Z} + \mathbb{Z}$. Một công thức không có lượng từ theo một biến $x$ so sánh các hạng thức $S^k(x)$ và $S^l(x)$, và chân trị của công thức này không phụ thuộc vào $x$. Nhờ tính chất khử lượng từ, mọi phần tử có cùng kiểu trên $\emptyset$. Vậy ánh xạ $f \colon (0, 0) \mapsto (1, 0)$ là sơ cấp bộ phận. Lấy $b = (1, 0)$. Một phần tử tương ứng $c$ sao cho $f \cup \{(b, c)\}$ là sơ cấp bộ phận phải thỏa mãn $S^k((1, 0)) < c$ với mọi $k$, vì $S^k((0, 0)) < (1, 0)$ với mọi $k$. Không phần tử nào của $\mathfrak{M}$ thỏa mãn điều kiện này. Vì $\lvert \{(0, 0)\} \rvert < \lvert M \rvert$, mô hình này không thuần nhất, và không tự đẳng cấu nào đưa $(0, 0)$ tới $(1, 0)$.
:::

::: check chk:mtyp-back-and-forth

1. Kiểu $\operatorname{qftp}((0, 3), (0, 5))$ chứa những công thức nguyên tử nào theo $x$ và $y$ trong $\mathbb{Z} + \mathbb{Z}$? Nêu một $d$ thỏa mãn $\operatorname{qftp}((0, 3), (1, 2)) = \operatorname{qftp}((0, 3), d)$ và $d \neq (1, 2)$.
2. Mô hình $\mathbb{Z} + \mathbb{Z}$ có phải là $\aleph_0$-bão hòa không? Mô hình $\mathbb{R} \times \mathbb{Z}$ có phải là $\aleph_0$-bão hòa không?
3. Vì sao $(\mathbb{Z}, <)$, không có $S$ và $S^{-1}$, không có tính chất khử lượng từ?
:::
