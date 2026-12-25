---
title: "Liên kết: không gian étalé"
source: content/G6-riemann-surfaces/02-branched-coverings/08-brc-link-f6.md
source_hash: "d522659a"
translator: agent
reviewed_by: ""
---

F6 đã dựng từ mỗi bó một không gian nằm trên không gian nền, đó là không gian étalé của bó. Mục này chứng tỏ rằng các mặt của thác triển giải tích là các mảnh của một không gian như vậy. Các chương sau không phụ thuộc vào mục này.

## Không gian étalé của các mầm chỉnh hình {#sec:brc-link-etale link=F6}

Các hàm chỉnh hình trên các tập mở của $\mathbb{C}$ tạo thành một bó $\mathcal{O}$. Một mầm tại $z_0$ là một chuỗi lũy thừa theo $z - z_0$ có bán kính hội tụ dương. Không gian étalé $\operatorname{Et}(\mathcal{O})$ của bó là tập mọi mầm, với ánh xạ $\pi$ vào $\mathbb{C}$ và tôpô của @def:shv-etale. Một tập mở cơ bản là tập các mầm của một hàm $f$ trên một đĩa $U$, và $\pi$ biến nó đồng phôi lên $U$.

Không gian này là Hausdorff. Hai mầm phía trên hai điểm khác nhau được tách bởi $\pi$. Cho $[f]_{z_0} \ne [g]_{z_0}$, với $f$ và $g$ chỉnh hình trên một đĩa $U$ quanh $z_0$. Nếu các tập cơ bản của $f$ và $g$ phía trên $U$ giao nhau, thì $f$ và $g$ sẽ trùng nhau gần một điểm nào đó của $U$. Theo định lý đồng nhất (@thm:cif-identity), chúng sẽ trùng nhau trên $U$, và hai mầm sẽ bằng nhau. Vì $\pi$ là một đồng phôi địa phương, các bản đồ $\pi$ trên các tập cơ bản biến mỗi thành phần của $\operatorname{Et}(\mathcal{O})$ thành một mặt Riemann. Việc một thành phần có cơ sở đếm được là định lý Poincaré-Volterra, mà ta dùng không chứng minh. Trên thành phần đó, ánh xạ lấy giá trị $[f]_z \mapsto f(z)$ là chỉnh hình, vì trên một tập cơ bản nó là $f \circ \pi$.

Một đường đi trong $\operatorname{Et}(\mathcal{O})$ nằm phía trên một đường đi trong $\mathbb{C}$, và các mầm dọc theo nó tạo thành một thác triển giải tích dọc đường đi đó (@def:gz-continuation-path). Ngược lại, mỗi thác triển dọc một đường đi là một đường đi của các mầm. Vậy thành phần của một mầm là tập mọi thác triển của nó, tức là mặt Riemann của mầm theo nghĩa của Weierstrass, với $\pi$ và ánh xạ lấy giá trị là hai hàm $x$ và $y$.

Với một mầm của hàm lôgarit tại $1$, các thác triển là các mầm của các nhánh của $\log$ trên các đĩa trong $\mathbb{C} \setminus \{ 0 \}$. Ánh xạ lấy giá trị biến thành phần đó song ánh lên $\mathbb{C}$, và khi đó $\pi$ là $\exp$. Vậy thành phần đó là mặt phẳng, nằm trên $\mathbb{C} \setminus \{ 0 \}$ qua ánh xạ phủ $\exp$, như F6, Mục 12.7 đã nói.

Với một $F(x, y)$ bất khả quy như trong @eq:brc-algebraic, lấy mầm của một nghiệm $y_j(x)$ tại một điểm $x_0 \notin S$. Phía trên $\mathbb{C} \setminus S$, ánh xạ $[y_j]_x \mapsto (x, y_j(x))$ đồng nhất các thác triển của nó với đường cong $X_0$ của Mục 2.5. Theo tính liên thông trong @thm:brc-algebraic-function, cả $n$ nghiệm nằm trong cùng một thành phần (@fig:brc-etale). Thành phần đó có thể chứa các mầm phía trên một số điểm của $S$, tại đó một nghiệm là chỉnh hình. Nhưng nó bỏ sót các điểm mà tại đó $y$ có một cực điểm hoặc một điểm rẽ nhánh. Ở đó $y$ không phải là một hàm chỉnh hình của $x$, nên không có mầm nào của $\mathcal{O}$ nằm ở đó. Không gian étalé cho $X$ bỏ đi hữu hạn điểm, và các bản đồ $t$ của Mục 2.5 lấp chúng lại.

Theo @thm:shv-etale-equivalence, mỗi đồng phôi địa phương là không gian étalé của bó các lát cắt của nó. Vậy phép phủ $X \setminus f^{-1}(B) \to Y \setminus B$ của @prop:brc-covering-off-branch là không gian étalé của bó các lát cắt địa phương của nó, tức là các nghịch đảo địa phương của $f$.

::: figure fig:brc-etale {fig=g6-brc-etale width=0.8}
Các mầm của $\sqrt{z}$ phía trên đường tròn $|z| = 1$. Phía trên mỗi điểm, hai chấm biểu diễn hai mầm; các cung nối những mầm là thác triển của nhau dọc đường tròn. Đi một vòng quanh $0$ mang mỗi mầm tới mầm kia, nên hai lá tạo thành một thành phần phía trên mặt phẳng thủng.
:::
