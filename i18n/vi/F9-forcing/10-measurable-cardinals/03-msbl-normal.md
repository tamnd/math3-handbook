---
title: "Siêu lọc chuẩn tắc"
source: content/F9-forcing/10-measurable-cardinals/03-msbl-normal.md
source_hash: "305de627"
translator: agent
reviewed_by: ""
---

Bổ đề Fodor (@thm:club-fodor) nói rằng một hàm lùi là hàm hằng trên một tập dừng. Với một siêu lọc tốt trên một bản số đo được, ta có nhiều hơn: một hàm như vậy là hàm hằng trên một tập *lớn*. Mục này tìm một siêu lọc như thế, rồi dùng nó cho một định lý về phân hoạch.

## Các hàm nằm dưới hàm đồng nhất

::: definition def:msbl-normal (Siêu lọc chuẩn tắc)
Cho $\kappa$ là một bản số không đếm được. Một **siêu lọc chuẩn tắc** trên $\kappa$ là một siêu lọc không chính $\kappa$-đầy đủ $U$ trên $\kappa$ có tính chất sau: nếu $f : \kappa \to \kappa$ và $\{\alpha < \kappa : f(\alpha) < \alpha\} \in U$, thì có một $\gamma < \kappa$ với $\{\alpha < \kappa : f(\alpha) = \gamma\} \in U$.
:::

Vậy “không chính” và “$\kappa$-đầy đủ” là các phần của định nghĩa. Nếu $f$ là hàm lùi theo nghĩa của @def:club-regressive, thì $f(\alpha) < \alpha$ với mọi $\alpha > 0$, và các $\alpha$ này tạo thành một tập lớn. @fig:msbl-normal cho thấy định nghĩa đòi hỏi điều gì. Đồ thị của $f$ nằm dưới đường chéo, và trên một tập lớn, đồ thị nằm trên một đường nằm ngang.

::: figure fig:msbl-normal {fig=f9-msbl-normal width=0.6}
Một hàm $f$ nằm dưới hàm đồng nhất. Với một siêu lọc chuẩn tắc, hàm này nhận cùng một giá trị $\gamma$ trên một tập lớn. Các vạch đậm trên trục là các điểm của tập này.
:::

Có một dạng tương đương dùng các tập thay cho các hàm. Ta nhắc lại [[diagonal-intersection|giao chéo]] của các tập $X_\alpha \subseteq \kappa$: đó là tập mọi $\xi < \kappa$ sao cho $\xi \in X_\alpha$ với mỗi $\alpha < \xi$.

::: proposition prop:msbl-diagonal (Tính chuẩn tắc và giao chéo)
Cho $U$ là một siêu lọc không chính $\kappa$-đầy đủ trên một bản số không đếm được $\kappa$. Khi đó $U$ là chuẩn tắc khi và chỉ khi giao chéo của mỗi dãy $(X_\alpha)_{\alpha < \kappa}$ các tập thuộc $U$ cũng thuộc $U$.
:::

::: proof
Cho $U$ là chuẩn tắc, cho $X_\alpha \in U$ với mỗi $\alpha < \kappa$, và cho $X$ là giao chéo. Giả sử $X \notin U$. Với $\xi \notin X$, cho $f(\xi)$ là số $\alpha < \xi$ nhỏ nhất với $\xi \notin X_\alpha$. Với $\xi \in X$, đặt $f(\xi) = 0$. Khi đó $f(\xi) < \xi$ với mọi $\xi$ trong tập lớn $\kappa \setminus X$. Vậy có một $\gamma$ sao cho $\{\xi : f(\xi) = \gamma\}$ là tập lớn. Giao của tập này với $\kappa \setminus X$ là tập lớn, và giao đó rời với $X_\gamma$. Vậy $X_\gamma \notin U$, và đây là một mâu thuẫn.

Ngược lại, cho $U$ đóng với các giao chéo, và cho $A = \{\alpha : f(\alpha) < \alpha\} \in U$. Giả sử không có tập $\{\alpha : f(\alpha) = \gamma\}$ nào là tập lớn. Khi đó $X_\gamma = \{\alpha : f(\alpha) \ne \gamma\} \in U$ với mỗi $\gamma < \kappa$. Giao chéo $X$ của các tập này là tập lớn, nên có một $\alpha \in A \cap X$. Với mỗi $\gamma < \alpha$, ta có $\alpha \in X_\gamma$, nên $f(\alpha) \ne \gamma$. Vậy $f(\alpha) \ge \alpha$, trái với $\alpha \in A$.
:::

Một siêu lọc có được từ @def:msbl-measurable không nhất thiết là chuẩn tắc (câu hỏi kiểm tra 1). Nhưng ta luôn có thể sửa nó.

## Mỗi bản số đo được có một siêu lọc chuẩn tắc

Ta xét các hàm $f : \kappa \to \kappa$. Các hàm hằng là nhỏ. Hàm đồng nhất không nhỏ: so với mỗi hàm hằng, nó lớn hơn trên một tập lớn. Ý tưởng là lấy một hàm *nhỏ nhất* nằm trên mọi hàm hằng, và coi hàm đó như hàm đồng nhất.

::: theorem thm:msbl-normal (Các siêu lọc chuẩn tắc tồn tại)
Mỗi bản số đo được có một siêu lọc chuẩn tắc.
:::

::: proof
Cho $U$ là một siêu lọc không chính $\kappa$-đầy đủ trên $\kappa$. Với $f, g : \kappa \to \kappa$, ta viết $f <_U g$ nếu $\{\xi : f(\xi) < g(\xi)\} \in U$. Theo Mục 10.1, không có dãy vô hạn $f_0 >_U f_1 >_U f_2 >_U \dots$ nào, vì $U$ là đầy đủ đếm được.

*Hàm $h$.* Cho $\mathcal{F}$ là tập mọi $f : \kappa \to \kappa$ sao cho $\{\xi : f(\xi) > \gamma\} \in U$ với mỗi $\gamma < \kappa$. Hàm đồng nhất thuộc $\mathcal{F}$, vì $\{\xi : \xi \le \gamma\}$ có ít hơn $\kappa$ phần tử. Vậy có một $h \in \mathcal{F}$ sao cho không $g \in \mathcal{F}$ nào thỏa mãn $g <_U h$. Nếu không, ta có thể chọn từng bước một dãy giảm vô hạn trong $\mathcal{F}$.

*Siêu lọc $D$.* Cho $D$ là ảnh của $U$ qua $h$:
$$ D = \{X \subseteq \kappa : h^{-1}(X) \in U\} . $$ {#eq:msbl-image}
Phép lấy nghịch ảnh giữ các giao và các phần bù, nên $D$ là một siêu lọc $\kappa$-đầy đủ trên $\kappa$. Với $\gamma < \kappa$, tập $h^{-1}(\{\gamma\})$ rời với tập lớn $\{\xi : h(\xi) > \gamma\}$. Vậy $\{\gamma\} \notin D$, và $D$ không chính.

*Siêu lọc $D$ chuẩn tắc.* Cho $f : \kappa \to \kappa$ với $\{\alpha : f(\alpha) < \alpha\} \in D$. Theo định nghĩa của $D$, điều này có nghĩa là $\{\xi : f(h(\xi)) < h(\xi)\} \in U$, tức là $f \circ h <_U h$. Theo cách chọn $h$, hàm $f \circ h$ không thuộc $\mathcal{F}$. Vậy có một $\gamma < \kappa$ với $\{\xi : f(h(\xi)) \le \gamma\} \in U$, và điều này có nghĩa là $\{\alpha : f(\alpha) \le \gamma\} \in D$. Tập này là hợp của các tập $\{\alpha : f(\alpha) = \delta\}$ với $\delta \le \gamma$. Đây là ít hơn $\kappa$ tập, nên một trong các tập đó thuộc $D$.
:::

Chứng minh đã dùng tính $\kappa$-đầy đủ trong bước cuối, và dùng tính đầy đủ đếm được để tìm $h$. Ta sẽ gặp lại hàm $h$. Trong Mục 10.5, siêu lọc $U$ cho một siêu lũy thừa của vũ trụ, và ở đó $h$ đại diện cho số thứ tự $\kappa$.

Các tập thuộc một siêu lọc chuẩn tắc trông như thế nào? Cho $C$ là một [[club-set|tập club]] trong $\kappa$. Khi đó $C$ thuộc mỗi siêu lọc chuẩn tắc trên $\kappa$ (@exr:msbl-club). Vậy mỗi tập thuộc một siêu lọc chuẩn tắc đều giao với mỗi tập club, tức là tập đó là một tập dừng.

## Các tập thuần nhất

Với một tập $A$ và một số $n$, cho $[A]^n$ là tập mọi tập con của $A$ có đúng $n$ phần tử, và cho $[A]^{<\omega}$ là tập mọi tập con hữu hạn của $A$. Một *phép tô màu* là một hàm trên $[A]^n$ hoặc trên $[A]^{<\omega}$, và các giá trị của hàm này được gọi là các màu. Một tập $H \subseteq A$ là *thuần nhất* đối với một phép tô màu của $[A]^n$ nếu mọi phần tử của $[H]^n$ có cùng một màu. Định lý Ramsey (@thm:club-ramsey) cho một tập thuần nhất vô hạn khi ta tô các cặp số tự nhiên bằng hữu hạn màu.

Một tập không đếm được có các tập con thuần nhất không đếm được hay không? Nói chung là không, ngay cả với hai màu.

::: example ex:msbl-sierpinski (Một phép tô màu các cặp số thứ tự đếm được)
Chọn $\aleph_1$ số thực khác nhau $r_\alpha$ với $\alpha < \omega_1$. Với $\alpha < \beta < \omega_1$, tô cặp $\{\alpha, \beta\}$ màu *trắng* nếu $r_\alpha < r_\beta$, và màu *đen* nếu $r_\alpha > r_\beta$. Vậy một cặp trắng nói rằng hai thứ tự khớp nhau, và một cặp đen nói rằng chúng không khớp nhau. Ta khẳng định rằng không có tập không đếm được $H \subseteq \omega_1$ nào là thuần nhất.

Giả sử $H$ không đếm được và mọi cặp của $H$ đều trắng. Khi đó $\alpha \mapsto r_\alpha$ là hàm tăng trên $H$. Với $\alpha \in H$, cho $\alpha'$ là phần tử tiếp theo của $H$. Các khoảng mở $(r_\alpha, r_{\alpha'})$ với $\alpha \in H$ khác rỗng và đôi một rời nhau. Mỗi khoảng chứa một số hữu tỉ, và các số hữu tỉ này khác nhau. Vậy $H$ đếm được, và đây là một mâu thuẫn. Nếu mọi cặp đều đen, ta dùng các số $-r_\alpha$ theo cùng cách đó.
:::

Phép tô màu này là của Wacław Sierpiński [@sierpinski1933]. Nó dùng được cho các cặp của bất kỳ tập nào có không quá $2^{\aleph_0}$ số thứ tự. Vậy một bản số có một tính chất phân hoạch tốt phải lớn. Với một bản số đo được, tính chất tốt nhất mà ta có thể hy vọng là đúng, và tập thuần nhất thậm chí còn thuộc siêu lọc.

::: theorem thm:msbl-rowbottom (Rowbottom)
Cho $U$ là một siêu lọc chuẩn tắc trên $\kappa$, và cho $\gamma < \kappa$.

1. Cho $n \ge 1$ và $F : [\kappa]^n \to \gamma$. Khi đó có một tập $H \in U$ thuần nhất đối với $F$.
2. Cho $F : [\kappa]^{<\omega} \to \gamma$. Khi đó có một tập $H \in U$ sao cho với mỗi $n$, mọi phần tử của $[H]^n$ có cùng một màu. Màu của một tập con hữu hạn của $H$ chỉ phụ thuộc vào số phần tử của tập con đó.
:::

::: proof
Đây là chứng minh khó nhất của mục này. Khi đọc lần đầu, bạn có thể bỏ qua nó.

*Phần 1.* Ta dùng quy nạp theo $n$, với $U$ cố định và với mọi hàm $F$. Với $n = 1$, hàm $F$ cắt $\kappa$ thành không quá $|\gamma|$ phần. Số này nhỏ hơn $\kappa$, nên có một phần là tập lớn.

Giả sử khẳng định đúng với $n$, và cho $F : [\kappa]^{n + 1} \to \gamma$. Với mỗi $\alpha < \kappa$, ta định nghĩa một phép tô màu $F_\alpha$ của các tập $x \in [\kappa]^n$ bởi
$$ F_\alpha(x) = F(\{\alpha\} \cup x) \quad \text{nếu mọi phần tử của } x \text{ lớn hơn } \alpha, $$ {#eq:msbl-slice}
và $F_\alpha(x) = 0$ với các $x$ khác. Theo giả thiết quy nạp, có một tập $H'_\alpha \in U$ thuần nhất đối với $F_\alpha$. Đặt $H_\alpha = \{\xi \in H'_\alpha : \xi > \alpha\}$. Tập này cũng thuộc $U$. Cho $c(\alpha)$ là màu của $F_\alpha$ trên $[H_\alpha]^n$.

Hàm $c : \kappa \to \gamma$ cắt $\kappa$ thành ít hơn $\kappa$ phần. Vậy có một màu $c_0$ và một tập $A \in U$ với $c(\alpha) = c_0$ với mọi $\alpha \in A$. Cho $X$ là giao chéo của các tập $H_\alpha$, và đặt $H = A \cap X$. Theo @prop:msbl-diagonal, tập $H$ thuộc $U$.

Ta chỉ ra rằng $H$ thuần nhất đối với $F$. Cho $\alpha < \alpha_1 < \dots < \alpha_n$ là các phần tử của $H$. Với mỗi $i$, ta có $\alpha_i \in X$ và $\alpha < \alpha_i$, nên $\alpha_i \in H_\alpha$. Vậy
$$ F(\{\alpha, \alpha_1, \dots, \alpha_n\}) = F_\alpha(\{\alpha_1, \dots, \alpha_n\}) = c(\alpha) = c_0 , $$
vì $\alpha \in A$.

*Phần 2.* Với mỗi $n \ge 1$, phần 1 cho một tập $H_n \in U$ thuần nhất đối với thu hẹp của $F$ trên $[\kappa]^n$. Đặt $H = \bigcap_{n \ge 1} H_n$. Vì $U$ là đầy đủ đếm được, $H \in U$. Trường hợp $n = 0$ chỉ nói về tập rỗng.
:::

@fig:msbl-rowbottom cho thấy bước đi từ các điểm đến các cặp. Với mỗi $\alpha$, siêu lọc chọn một tập lớn $H_\alpha$ ở bên phải $\alpha$, và trên tập này $\alpha$ chỉ thấy một màu. Giao chéo kết hợp tất cả các lựa chọn này.

::: figure fig:msbl-rowbottom {fig=f9-msbl-rowbottom width=0.9}
Ta làm cho một phép tô màu các cặp trở thành hằng, từng bước một. Hàng của $\alpha$ đánh dấu các điểm của $H_\alpha$, và các cặp gồm $\alpha$ và một điểm trong số đó có cùng một màu. Một điểm $\beta$ của giao chéo được đánh dấu trong mọi hàng $\alpha < \beta$. Trong bước cuối, ta chỉ giữ lại các điểm mà hàng của chúng có cùng một màu.
:::

Trong $\mathbf{L}$ không có bản số nào như vậy, như ta sẽ thấy trong Mục 10.6. Thật ra, để kết luận như thế, một tính chất phân hoạch yếu hơn đã đủ: có một tập thuần nhất không đếm được đối với mỗi phép tô màu như trong phần 2. Đó là cách Frederick Rowbottom cải tiến định lý Scott [@rowbottom1971].

::: check chk:msbl-normal
1. Cho $U$ là một siêu lọc chuẩn tắc trên $\kappa$. Đặt $f(\alpha) = \alpha + 1$, và cho $D$ là ảnh của $U$ qua $f$. Chỉ ra rằng $D$ không chính, $\kappa$-đầy đủ và không chuẩn tắc. (Hàm nào là hàm lùi trên một tập thuộc $D$?)
2. Trong chứng minh của @thm:msbl-normal, $h$ là hàm nào nếu $U$ đã là chuẩn tắc?
3. Chứng minh của @thm:msbl-rowbottom không còn đúng ở chỗ nào với phép tô màu của @ex:msbl-sierpinski?
4. Có thể có vô hạn màu trong @thm:msbl-rowbottom không? Có thể có $\kappa$ màu không?
:::
