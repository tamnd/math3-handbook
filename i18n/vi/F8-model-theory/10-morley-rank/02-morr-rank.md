---
title: "Hạng"
source: content/F8-model-theory/10-morley-rank/02-morr-rank.md
source_hash: "51d0ab63"
translator: agent
reviewed_by: ""
---

Quy tắc của Mục 10.1 trở thành một định nghĩa khi ta đếm trong một mô hình $\aleph_0$-bão hòa và cho phép đếm chạy qua các số thứ tự. Trong chương này, *định nghĩa được* nghĩa là định nghĩa được với tham số, và một tập định nghĩa được là một tập con của một $M^n$ nào đó.

## Định nghĩa

::: definition def:morr-rank (Hạng Morley)
Cho $\mathfrak{M}$ là một cấu trúc $\aleph_0$-bão hòa, và cho $X$ là một tập định nghĩa được trong $\mathfrak{M}$. Với mỗi số thứ tự $\alpha$, ta định nghĩa khi nào $\operatorname{MR}(X) \geq \alpha$, bằng đệ quy theo $\alpha$.

1. Ta có $\operatorname{MR}(X) \geq 0$ nếu $X$ khác rỗng.
2. Ta có $\operatorname{MR}(X) \geq \alpha + 1$ nếu có các tập định nghĩa được đôi một rời nhau $X_0, X_1, X_2, \dots \subseteq X$ sao cho $\operatorname{MR}(X_i) \geq \alpha$ với mỗi $i \in \mathbb{N}$.
3. Với một số thứ tự giới hạn $\lambda$, ta có $\operatorname{MR}(X) \geq \lambda$ nếu $\operatorname{MR}(X) \geq \alpha$ với mỗi $\alpha < \lambda$.

**Hạng Morley** $\operatorname{MR}(X)$ là số thứ tự $\alpha$ sao cho $\operatorname{MR}(X) \geq \alpha$ mà không có $\operatorname{MR}(X) \geq \alpha + 1$. Nếu $\operatorname{MR}(X) \geq \alpha$ với mỗi số thứ tự $\alpha$, thì $\operatorname{MR}(X) = \infty$. Với tập rỗng, ta đặt $\operatorname{MR}(\emptyset) = -\infty$.

Cho $\varphi(x, a)$ là một công thức với tham số $a$ trong một cấu trúc $\mathfrak{M}$ bất kỳ. Hạng $\operatorname{MR}(\varphi(x, a))$ của công thức này là hạng của tập mà nó định nghĩa trong một mở rộng sơ cấp $\aleph_0$-bão hòa của $\mathfrak{M}$ (@cor:mtyp-saturated-size).
:::

Ta dùng thứ tự $-\infty < \alpha < \infty$ với mọi số thứ tự $\alpha$. Ta nói rằng $X$ *có hạng* nếu $\operatorname{MR}(X) \neq \infty$.

Ta kiểm tra rằng có một số thứ tự như vậy. Thứ nhất, nếu $X \subseteq Y$ và $\operatorname{MR}(X) \geq \alpha$, thì $\operatorname{MR}(Y) \geq \alpha$. Với $\alpha = 0$, đây là phần 1. Tại một số thứ tự kế tiếp, chính các tập $X_i$ ấy cũng dùng được cho $Y$, và từ đó suy ra trường hợp giới hạn. Thứ hai, nếu $\operatorname{MR}(X) \geq \alpha$ và $\beta \leq \alpha$, thì $\operatorname{MR}(X) \geq \beta$. Ta quy nạp theo $\alpha$. Nếu $\alpha = \gamma + 1$ và $\beta \leq \gamma$, thì $X$ chứa một $X_0$ nào đó có hạng ít nhất là $\gamma$. Theo giả thiết quy nạp, $X_0$ có hạng ít nhất là $\beta$, và do đó $X$ cũng vậy. Trường hợp giới hạn là phần 3. Vậy các số thứ tự $\alpha$ với $\operatorname{MR}(X) \geq \alpha$ tạo thành một đoạn đầu đóng đối với các giới hạn. Nếu $X \neq \emptyset$, đoạn đầu này gồm mọi số thứ tự hoặc có một phần tử lớn nhất.

@fig:morr-rank cho thấy một tập có hạng $2$, hạng này được tính trong @ex:morr-classes.

::: figure fig:morr-rank {fig=f8-morr-rank width=0.72}
Một tập với một quan hệ tương đương có vô hạn lớp vô hạn. Mỗi hàng là một lớp có hạng $1$, và có vô hạn hàng rời nhau. Hình vẽ cho thấy năm hàng và dừng mỗi hàng sau chín điểm.
:::

## Hạng không phụ thuộc vào mô hình

::: proposition prop:morr-rank-invariant (Tính bất biến của hạng)
Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các $\mathcal{L}$-cấu trúc $\aleph_0$-bão hòa, và cho $a$ trong $M$ và $b$ trong $N$ là hai bộ hữu hạn thỏa mãn cùng các $\mathcal{L}$-công thức. Khi đó với mỗi $\mathcal{L}$-công thức $\varphi(x, y)$, ta có
$$ \operatorname{MR}(\varphi(\mathfrak{M}, a)) = \operatorname{MR}(\varphi(\mathfrak{N}, b)) . $$
Nói riêng, hạng của một công thức với tham số trong một cấu trúc $\mathfrak{K}$ là như nhau trong mọi mở rộng sơ cấp $\aleph_0$-bão hòa của $\mathfrak{K}$.
:::

::: proof
Do tính đối xứng, chỉ cần chỉ ra khẳng định sau bằng quy nạp theo $\alpha$, đồng thời cho mọi $\varphi$, $a$ và $b$: nếu $\operatorname{MR}(\varphi(\mathfrak{M}, a)) \geq \alpha$, thì $\operatorname{MR}(\varphi(\mathfrak{N}, b)) \geq \alpha$.

Với $\alpha = 0$, bộ $a$ thỏa mãn $\exists x \, \varphi(x, y)$, và do đó bộ $b$ cũng vậy. Tại một số thứ tự giới hạn, khẳng định suy ra từ các số thứ tự nhỏ hơn. Giả sử $\operatorname{MR}(\varphi(\mathfrak{M}, a)) \geq \alpha + 1$. Có các công thức $\varphi_i(x, y_i)$ và các bộ $c_i$ trong $M$ sao cho các tập $\varphi_i(\mathfrak{M}, c_i)$ là các tập con đôi một rời nhau của $\varphi(\mathfrak{M}, a)$, có hạng ít nhất là $\alpha$. Ánh xạ $a \mapsto b$ là sơ cấp bộ phận. Theo @lem:mtyp-extend-one, ta mở rộng ánh xạ này tới các phần tử của $c_0$, rồi tới các phần tử của $c_1$, và cứ thế tiếp tục. Bổ đề áp dụng được với $\kappa = \aleph_0$, vì ở mỗi bước miền xác định là hữu hạn. Ta được các bộ $d_0, d_1, \dots$ trong $N$ sao cho với mỗi $k$, hai bộ $(a, c_0, \dots, c_k)$ và $(b, d_0, \dots, d_k)$ thỏa mãn cùng các $\mathcal{L}$-công thức. Vậy các tập $\varphi_i(\mathfrak{N}, d_i)$ là các tập con đôi một rời nhau của $\varphi(\mathfrak{N}, b)$. Theo giả thiết quy nạp cho $\varphi_i$, $c_i$ và $d_i$, các tập này có hạng ít nhất là $\alpha$. Vậy $\operatorname{MR}(\varphi(\mathfrak{N}, b)) \geq \alpha + 1$. Với khẳng định thứ hai, lấy $a = b$ trong $\mathfrak{K}$.
:::

::: pitfall pit:morr-saturated (Không đếm hạng trong một mô hình nhỏ)
Trong ví dụ của Mục 10.1 có một lớp với mỗi cỡ hữu hạn, không có hai tập định nghĩa được rời nhau nào cùng vô hạn, nhưng hạng ít nhất là $2$. Thật vậy, cho $c_1, \dots, c_k$ là các phần tử của một mở rộng $\aleph_0$-bão hòa, với $k \geq 0$. Các điều kiện “$x$ không có quan hệ $E$ với $c_1, \dots, c_k$, và lớp của nó có nhiều hơn $m$ phần tử” với $m \geq 1$ tạo thành một kiểu bộ phận. Vậy có một phần tử thỏa mãn tất cả các điều kiện này. Bằng cách đó, ta tìm được vô hạn lớp vô hạn.
:::

## Các quy tắc

::: proposition prop:morr-rank-rules (Các quy tắc cho hạng)
Cho $X$ và $Y$ là các tập định nghĩa được trong một cấu trúc $\aleph_0$-bão hòa $\mathfrak{M}$.

1. Nếu $X \subseteq Y$, thì $\operatorname{MR}(X) \leq \operatorname{MR}(Y)$.
2. Ta có $\operatorname{MR}(X) = 0$ khi và chỉ khi $X$ hữu hạn và khác rỗng.
3. Ta có $\operatorname{MR}(X \cup Y) = \max(\operatorname{MR}(X), \operatorname{MR}(Y))$.
4. Cho $k \geq 1$, và cho $Y_0, Y_1, \dots \subseteq Y$ là các tập định nghĩa được có hạng ít nhất là $\alpha$ sao cho không điểm nào thuộc nhiều hơn $k$ tập trong số đó. Khi đó $\operatorname{MR}(Y) \geq \alpha + 1$.
5. Nếu $f \colon X \to Y$ định nghĩa được và là toàn ánh, thì $\operatorname{MR}(X) \geq \operatorname{MR}(Y)$.
6. Nếu $f \colon X \to Y$ định nghĩa được, là toàn ánh và mỗi thớ $f^{-1}(y)$ hữu hạn, thì $\operatorname{MR}(X) = \operatorname{MR}(Y)$. Nói riêng, một song ánh định nghĩa được giữ nguyên hạng.
:::

::: proof
*Phần 1* đã được chỉ ra sau định nghĩa.

*Phần 2.* Một tập hữu hạn không chứa vô hạn tập khác rỗng rời nhau. Một tập vô hạn chứa vô hạn tập chỉ gồm một điểm, và các tập này định nghĩa được.

*Phần 3.* Theo phần 1, chỉ cần chỉ ra điều sau bằng quy nạp theo $\alpha$: nếu $\operatorname{MR}(X \cup Y) \geq \alpha$, thì $X$ hoặc $Y$ có hạng ít nhất là $\alpha$. Khẳng định này đúng với $\alpha = 0$. Giả sử $\operatorname{MR}(X \cup Y) \geq \alpha + 1$, với các tập rời nhau $Z_i \subseteq X \cup Y$ có hạng ít nhất là $\alpha$. Theo giả thiết quy nạp, $Z_i \cap X$ hoặc $Z_i \cap Y$ có hạng ít nhất là $\alpha$. Một trong hai trường hợp xảy ra với vô hạn $i$, chẳng hạn trường hợp thứ nhất. Khi đó các tập $Z_i \cap X$ ứng với các $i$ này cho thấy $\operatorname{MR}(X) \geq \alpha + 1$. Cho $\alpha$ là một số thứ tự giới hạn. Với mỗi $\beta < \alpha$, tập $X$ hoặc tập $Y$ có hạng ít nhất là $\beta$. Một trong hai tập có tính chất đó với một tập các số thứ tự $\beta$ không có cận trên nào nhỏ hơn $\alpha$, nên có tính chất đó với mọi $\beta < \alpha$.

*Phần 4.* Ta quy nạp theo $k$. Với $k = 1$, các tập rời nhau. Cho $k \geq 2$. Trước hết, giả sử có một $Y_i$ với một tập vô hạn $J$ gồm các chỉ số $j \neq i$ sao cho $\operatorname{MR}(Y_i \cap Y_j) \geq \alpha$. Một điểm của $Y_i$ thuộc nhiều nhất $k - 1$ tập $Y_j$ với $j \in J$. Theo giả thiết quy nạp, áp dụng cho các tập $Y_i \cap Y_j$ trong $Y_i$, ta được $\operatorname{MR}(Y_i) \geq \alpha + 1$.

Trong trường hợp còn lại, với mỗi $i$ chỉ có hữu hạn $j$ như vậy. Khi đó ta lần lượt chọn các chỉ số $i_0 < i_1 < \cdots$ sao cho $\operatorname{MR}(Y_{i_r} \cap Y_{i_s}) \geq \alpha$ không đúng với bất kỳ $r < s$ nào. Đặt $Z_s = Y_{i_s} \setminus (Y_{i_0} \cup \dots \cup Y_{i_{s-1}})$. Tập $Y_{i_s}$ là hợp của $Z_s$ và của $s$ tập không có hạng ít nhất là $\alpha$. Theo phần 3, $\operatorname{MR}(Z_s) \geq \alpha$. Các tập $Z_s$ rời nhau, nên $\operatorname{MR}(Y) \geq \alpha + 1$.

*Phần 5.* Ta chỉ ra bằng quy nạp theo $\alpha$ rằng $\operatorname{MR}(Y) \geq \alpha$ kéo theo $\operatorname{MR}(X) \geq \alpha$. Với $\alpha = 0$ và với các số thứ tự giới hạn, điều này suy ra trực tiếp. Nếu các tập rời nhau $Y_i \subseteq Y$ có hạng ít nhất là $\alpha$, thì theo giả thiết quy nạp, các tập rời nhau $f^{-1}(Y_i)$ có hạng ít nhất là $\alpha$. Vậy $\operatorname{MR}(X) \geq \alpha + 1$.

*Phần 6.* Cỡ của các thớ có một cận hữu hạn $k$. Nếu không, các công thức “$y$ có ít nhất $m$ nghịch ảnh qua $f$” với $m \geq 1$ tạo thành một kiểu bộ phận trên một tập hữu hạn. Theo @lem:mtyp-one-variable, có một bộ trong $\mathfrak{M}$ thực hiện kiểu này, và thớ của nó sẽ vô hạn. Theo phần 5, chỉ cần chỉ ra bằng quy nạp theo $\alpha$ rằng $\operatorname{MR}(X') \geq \alpha$ kéo theo $\operatorname{MR}(f(X')) \geq \alpha$ với mỗi tập định nghĩa được $X' \subseteq X$. Với $\alpha = 0$ và với các số thứ tự giới hạn, điều này suy ra trực tiếp. Cho $X_0, X_1, \dots \subseteq X'$ là các tập rời nhau có hạng ít nhất là $\alpha$. Theo giả thiết quy nạp, các tập $f(X_i)$ có hạng ít nhất là $\alpha$. Một điểm $y$ thuộc nhiều nhất $k$ tập trong số đó, vì nó có nhiều nhất $k$ nghịch ảnh. Theo phần 4, $\operatorname{MR}(f(X')) \geq \alpha + 1$.
:::

## Ba phép tính

::: example ex:morr-plane (Các đường cong và mặt phẳng)
Trường $\mathbb{C}$ là $\aleph_0$-bão hòa. Thật vậy, cho $A \subseteq \mathbb{C}$ hữu hạn. Tập này sinh ra một trường đếm được $k$, và mỗi kiểu trên $A$ mở rộng được thành một kiểu trên $k$. Theo @prop:mtyp-prime-ideals, một kiểu trong $S_1(k)$ được cho bởi một iđêan nguyên tố của $k[x]$. Một nghiệm của phần tử sinh bất khả quy của iđêan ấy thực hiện kiểu này, còn với iđêan $0$, một số siêu việt trên $k$ thực hiện kiểu ấy.

*Đường thẳng.* Tập $\mathbb{C}$ vô hạn, và các tập con định nghĩa được của nó hữu hạn hoặc có phần bù hữu hạn (@cor:acfm-line). Vậy không có hai tập con định nghĩa được vô hạn nào rời nhau, và $\operatorname{MR}(\mathbb{C}) = 1$.

*Các đường cong.* Cho $f \in \mathbb{C}[x, y]$ là một đa thức khác hằng, và cho $V(f)$ là tập các không điểm của nó trong $\mathbb{C}^2$. Viết $f = \sum_j c_j(x) y^j$. Nếu $a \in \mathbb{C}$ không phải là nghiệm chung của mọi $c_j$, thì đa thức $f(a, y)$ khác $0$, và $V(f)$ có hữu hạn điểm ở trên $a$. Chỉ có hữu hạn nghiệm chung $a$, và với các $a$ này, $V(f)$ chứa đường thẳng $\{a\} \times \mathbb{C}$. Vậy $V(f)$ là hợp của hữu hạn đường thẳng, có hạng $1$, và của một tập có các thớ hữu hạn trên một tập con của $\mathbb{C}$. Theo phần 3 và phần 6, hạng của $V(f)$ không vượt quá $1$. Tập $V(f)$ vô hạn, vì $\mathbb{C}$ đóng đại số. Vậy $\operatorname{MR}(V(f)) = 1$.

*Mặt phẳng.* Các đường thẳng rời nhau $\{a\} \times \mathbb{C}$ cho ta $\operatorname{MR}(\mathbb{C}^2) \geq 2$. Theo @thm:acfm-elimination, một tập con định nghĩa được của $\mathbb{C}^2$ là một hợp hữu hạn của các tập cho bởi các phương trình $f_1 = \dots = f_m = 0$ và một điều kiện $g \neq 0$. Nếu có một $f_i$ khác đa thức $0$, thì một tập như vậy là tập con của một đường cong hoặc là tập rỗng, nên hạng của nó không vượt quá $1$. Nếu không có $f_i$ nào như vậy, thì tập ấy là tập rỗng, hoặc là phần bù của một đường cong hay của tập rỗng. Vậy mỗi tập định nghĩa được $X \subseteq \mathbb{C}^2$ có hạng không vượt quá $1$, hoặc chứa một tập $\{g \neq 0\}$ với $g$ khác đa thức $0$. Hai tập $\{g \neq 0\}$ và $\{h \neq 0\}$ có điểm chung, vì đa thức khác không $gh$ không triệt tiêu tại mọi điểm. Vậy không có hai tập định nghĩa được rời nhau nào cùng có hạng ít nhất là $2$, và $\operatorname{MR}(\mathbb{C}^2) = 2$.
:::

::: example ex:morr-classes (Vô hạn lớp vô hạn)
Cho $E$ là một quan hệ tương đương trên một tập đếm được $M$ có vô hạn lớp, và mọi lớp đều vô hạn. Cấu trúc này là $\aleph_0$-bão hòa. Thật vậy, cho $p \in S_1(A)$ với $A \subseteq M$ hữu hạn. Theo @prop:mtyp-realize, có một mở rộng sơ cấp đếm được $\mathfrak{N}$ thực hiện $p$. Mở rộng này cũng có vô hạn lớp, và mọi lớp đều vô hạn. Vậy ta có thể ánh xạ các lớp lên các lớp và tìm được một đẳng cấu từ $\mathfrak{N}$ tới $M$ giữ cố định mỗi phần tử của $A$. Đẳng cấu này đưa phần tử thực hiện $p$ vào $M$.

*Mỗi lớp có hạng 1.* Cho $C$ là một lớp và $X \subseteq C$ định nghĩa được trên một tập hữu hạn $A$. Có một tự đẳng cấu đổi chỗ hai phần tử cho trước của $C \setminus A$ và giữ cố định mọi phần tử khác. Vậy $X$ chứa toàn bộ $C \setminus A$ hoặc không chứa phần tử nào của tập này, và $X$ hữu hạn hoặc có phần bù hữu hạn trong $C$. Vậy $\operatorname{MR}(C) = 1$.

*Tập $M$ có hạng 2.* Các lớp là vô hạn tập rời nhau có hạng $1$, nên $\operatorname{MR}(M) \geq 2$. Cho $X$ và $Y$ là hai tập định nghĩa được rời nhau, đều định nghĩa được trên một tập hữu hạn $A$. Gọi $O$ là hợp của các lớp không có phần tử nào của $A$. Với hai phần tử bất kỳ của $O$, có một tự đẳng cấu giữ cố định mỗi phần tử của $A$ và đưa phần tử này tới phần tử kia. Vậy $O$ là tập con của $X$ hoặc rời với $X$, và điều tương tự đúng với $Y$. Một trong hai tập $X$ và $Y$, chẳng hạn $X$, rời với $O$. Khi đó $X$ là tập con của hợp của hữu hạn lớp, và $\operatorname{MR}(X) \leq 1$. Vậy $\operatorname{MR}(M) = 2$.
:::

::: example ex:morr-dense-order (Một thứ tự trù mật không có hạng)
Cho $\mathfrak{M}$ là một thứ tự tuyến tính trù mật không có điểm đầu mút và $\aleph_0$-bão hòa. Ta chỉ ra bằng quy nạp theo $\alpha$ rằng mỗi khoảng $(a, b)$ với $a < b$ có hạng ít nhất là $\alpha$. Khoảng này khác rỗng, và trường hợp giới hạn suy ra trực tiếp. Khoảng ấy chứa các phần tử $c_0 < c_1 < c_2 < \cdots$, và theo giả thiết quy nạp, các khoảng rời nhau $(c_i, c_{i+1})$ có hạng ít nhất là $\alpha$. Vậy $\operatorname{MR}((a, b)) \geq \alpha + 1$. Do đó mỗi khoảng có hạng $\infty$. Theo phần 3, một tập con định nghĩa được của $M$ hữu hạn hoặc có hạng $\infty$, vì nó là một hợp hữu hạn của các điểm và các khoảng (@thm:dfn-dlo-qe).
:::

::: check chk:morr-rank

1. Cho $X \subseteq Y$ với $\operatorname{MR}(Y) = \alpha$ là một số thứ tự. Chỉ ra rằng $X$ hoặc $Y \setminus X$ có hạng $\alpha$. Cả hai tập có thể cùng có hạng $\alpha$ không?
2. Tìm hạng của tập $\{(x, y) \in \mathbb{C}^2 : xy = 1 \text{ hoặc } x = 0\}$.
3. Cho $\operatorname{MR}(X) = \alpha$ là một số thứ tự và $\beta < \alpha$. Chỉ ra rằng $X$ chứa một tập định nghĩa được có hạng $\beta$. Gợi ý: nếu không, thì mỗi tập con định nghĩa được của $X$ có hạng ít nhất là $\beta$ sẽ có hạng ít nhất là $\beta + 1$.
:::
