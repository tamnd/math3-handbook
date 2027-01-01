---
title: "Hàm Schur trong cơ sở cơ bản"
source: content/D6-algebraic-combinatorics/05-quasisymmetric-functions/05-qsym-schur.md
source_hash: "2697c510"
translator: agent
reviewed_by: ""
---

Một hàm Schur lệch là đối xứng, nên nó nằm trong $\operatorname{QSym}$. Mục này tìm khai triển của nó theo cơ sở $F_\alpha$. Có một số hạng cho mỗi bảng Young chuẩn, và chỉ số của số hạng là tập điểm giảm của bảng Young. Chứng minh là một song ánh theo kiểu của bổ đề cơ bản. Song ánh này cắt một bảng Young nửa chuẩn thành một bảng Young chuẩn và một dãy không giảm.

## Điểm giảm của một bảng Young chuẩn

Ta dùng các biểu đồ lệch và các bảng Young lệch của @def:ptab-skew-diagram và @def:ptab-skew-tableau. Ô $(r, c)$ nằm trong hàng $r$ và cột $c$, và các hàng được đếm từ trên xuống. Gọi $\operatorname{SYT}(\lambda/\mu)$ là tập các bảng Young chuẩn có hình dạng $\lambda/\mu$.

::: definition def:qsym-tableau-descent (Điểm giảm của bảng Young chuẩn) {lean="none: Mathlib không có bảng Young lệch"}
Cho $T$ là một bảng Young chuẩn có hình dạng $\lambda/\mu$ với $n$ ô. Một **điểm giảm của bảng Young chuẩn** $T$ là một số $j \in \{1, \dots, n - 1\}$ sao cho $j + 1$ nằm trong một hàng của $T$ thấp hơn hàng của $j$. Tập điểm giảm $\operatorname{Des}(T)$ là tập các điểm giảm của $T$.
:::

Hình dạng $(2, 1)$ có hai bảng Young chuẩn. Bảng Young với các hàng $1\,2 \mid 3$ có tập điểm giảm $\{2\}$, và bảng Young với các hàng $1\,3 \mid 2$ có tập điểm giảm $\{1\}$. Hình dạng $(2, 2)$ cũng có hai bảng Young chuẩn. Bảng Young với các hàng $1\,2 \mid 3\,4$ có tập điểm giảm $\{2\}$, và bảng Young với các hàng $1\,3 \mid 2\,4$ có tập điểm giảm $\{1, 3\}$.

Một bước từ $j$ đến $j + 1$ có thể đi xuống hoặc đi lên trong bảng Young, nhưng không thể đi theo mọi hướng. Bổ đề tiếp theo cho biết bước đó có thể đi đến đâu.

::: lemma lem:qsym-descent-cells (Số tiếp theo nằm ở đâu) {lean="none: Mathlib không có bảng Young lệch"}
Cho $T$ là một bảng Young chuẩn có hình dạng lệch, và giả sử các số $j$ và $j + 1$ nằm trong các ô $(r, c)$ và $(r', c')$.

1. Nếu $j$ là một điểm giảm của $T$, thì $r' > r$ và $c' \le c$: số $j + 1$ nằm thấp hơn hẳn và lệch sang trái hoặc cùng cột.
2. Nếu $j$ không là điểm giảm, thì $r' \le r$ và $c' > c$: số $j + 1$ nằm cao hơn hoặc cùng hàng, và nằm hẳn về bên phải.
:::

::: proof
Trước hết là một sự kiện về hình dạng. Cho $(r_1, c_1)$ và $(r_2, c_2)$ là các ô của $\lambda/\mu$ với $r_1 \le r_2$ và $c_1 \le c_2$. Khi đó mỗi ô $(r, c)$ với $r_1 \le r \le r_2$ và $c_1 \le c \le c_2$ đều nằm trong $\lambda/\mu$. Thật vậy, $(r, c)$ nằm trong $\lambda$, vì nó không nằm thấp hơn và không nằm bên phải $(r_2, c_2) \in \lambda$. Nó không nằm trong $\mu$, vì nó không nằm cao hơn và không nằm bên trái $(r_1, c_1) \notin \mu$.

1. Ở đây $r' > r$. Giả sử $c' > c$. Ô $(r, c')$ nằm trong hình chữ nhật của hai ô, nên nó nằm trong hình dạng. Số trong ô này lớn hơn $j$, vì ô nằm bên phải $j$ trong hàng $r$. Số này nhỏ hơn $j + 1$, vì ô nằm trên $j + 1$ trong cột $c'$. Không có số nguyên nào nằm hẳn giữa $j$ và $j + 1$, nên $c' \le c$.
2. Ở đây $r' \le r$. Nếu $r' = r$, thì các hàng tăng, nên $c' > c$. Giả sử $r' < r$, và giả sử $c' \le c$. Ô $(r', c)$ nằm trong hình chữ nhật của hai ô, nên nó nằm trong hình dạng. Nếu $c' = c$, thì $j + 1$ đứng trên $j$ trong cùng một cột, và điều này trái với tính tăng của các cột. Nếu $c' < c$, thì số trong ô $(r', c)$ lớn hơn $j + 1$, vì ô nằm bên phải $j + 1$ trong hàng của nó. Số này cũng nhỏ hơn $j$, vì ô nằm trên $j$ trong cột của nó. Điều này không thể xảy ra, nên $c' > c$.
:::

## Phép đưa về bảng chuẩn

Một bảng Young nửa chuẩn có thể lặp lại các số. Phép đưa về bảng chuẩn thay các số bằng $1, \dots, n$ và giữ nguyên thứ tự của chúng, với một quy tắc cho các số bằng nhau.

::: definition def:qsym-standardization (Phép đưa về bảng chuẩn) {lean="none: Mathlib không có bảng Young lệch"}
Cho $U$ là một bảng Young lệch có hình dạng $\lambda/\mu$ với $n$ ô. **Phép đưa về bảng chuẩn** cho bảng Young $\operatorname{std}(U)$. Đây là cách điền cùng hình dạng bằng $1, \dots, n$ được lập như sau. Trước hết, đánh số các ô chứa số nhỏ nhất của $U$ từ trái sang phải. Sau đó đánh số các ô chứa số tiếp theo từ trái sang phải, và tiếp tục theo cách này.
:::

Theo @lem:ptab-strips, các ô của $U$ chứa cùng một số $v$ tạo thành một dải ngang, nên không có hai ô nào trong số đó nằm trong cùng một cột. Do đó “từ trái sang phải” là một thứ tự toàn phần trên các ô này, và $\operatorname{std}(U)$ được xác định tốt.

@fig:qsym-standardization cho một ví dụ. Cho $U$ có hình dạng $(4, 3)/(2)$, với các hàng $\cdot\,\cdot\,1\,2 \mid 1\,1\,3$. Ba ô chứa số $1$ là $(2, 1)$, $(2, 2)$ và $(1, 3)$, theo thứ tự từ trái sang phải. Chúng nhận các số $1, 2, 3$. Ô chứa $2$ nhận $4$, và ô chứa $3$ nhận $5$. Vậy $T = \operatorname{std}(U)$ có các hàng $\cdot\,\cdot\,3\,4 \mid 1\,2\,5$. Điểm giảm duy nhất của nó là $4$. Các số của $U$ trong các ô chứa $1, 2, \dots, 5$ của $T$ là $1, 1, 1, 2, 3$. Chúng không giảm, và chúng tăng ngặt từ chỗ $4$ đến chỗ $5$.

::: figure fig:qsym-standardization {fig=d6-qsym-standardization width=0.97}
Bên trái: một bảng Young lệch $U$ có hình dạng $(4, 3)/(2)$; hai ô có viền nét đứt thuộc về $\mu$. Bên phải: bảng Young $T$ nhận được từ $U$ bằng phép đưa về bảng chuẩn. Ba số $1$ của $U$ trở thành $1, 2, 3$ theo thứ tự từ trái sang phải, số $2$ trở thành $4$, và số $3$ trở thành $5$.
:::

Gói sắp xếp các ô theo số trong ô, và với các số bằng nhau thì sắp xếp theo cột.

```go file=examples/D6/quasi/quasi.go region=standardize
sort.Slice(cs, func(a, b int) bool {
    if u[cs[a]] != u[cs[b]] {
        return u[cs[a]] < u[cs[b]]
    }
    return cs[a][1] < cs[b][1]
})
```

## Khai triển

::: theorem thm:qsym-schur (Hàm Schur lệch trong cơ sở F) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Cho $\mu \subseteq \lambda$ là các phân hoạch và $n = \lvert \lambda/\mu \rvert$. Xét các cặp $(T, i)$ gồm một bảng Young $T \in \operatorname{SYT}(\lambda/\mu)$ và một dãy số nguyên dương $i_1 \le \dots \le i_n$ sao cho $i_j < i_{j+1}$ với mọi $j \in \operatorname{Des}(T)$. Các cặp này tương ứng song ánh với các bảng Young lệch $U$ có hình dạng $\lambda/\mu$. Song ánh đặt $T = \operatorname{std}(U)$, và $i_j$ là số của $U$ trong ô chứa $j$ của $T$. Do đó

$$ s_{\lambda/\mu} = \sum_{T \in \operatorname{SYT}(\lambda/\mu)} F_{n, \operatorname{Des}(T)} . $$ {#eq:qsym-schur}
:::

::: proof
Từ $U$ đến một cặp. Đặt $T = \operatorname{std}(U)$ và gọi $i_j$ là số của $U$ trong ô chứa $j$.

1. $T$ là bảng Young chuẩn. Trong một hàng, các số của $U$ không giảm. Vậy một ô nằm bên phải nhận một số lớn hơn, do số trong ô hoặc do quy tắc cho các số bằng nhau. Trong một cột, các số của $U$ tăng ngặt, nên một ô thấp hơn nhận một số lớn hơn.
2. Dãy $i$ không giảm, vì cách đánh số đi qua các số của $U$ theo thứ tự tăng dần. Cho $j \in \operatorname{Des}(T)$, và giả sử $i_j = i_{j+1}$. Khi đó quy tắc cho các số bằng nhau đặt $j + 1$ hẳn về bên phải của $j$. Nhưng theo phần 1 của @lem:qsym-descent-cells, $j + 1$ nằm bên trái $j$ hoặc cùng cột với $j$. Vậy $i_j < i_{j+1}$.

Từ một cặp đến $U$. Cho $(T, i)$ là một cặp, và viết $i_j$ vào ô chứa $j$ của $T$. Gọi cách điền này là $U$. Dọc theo một hàng, các số của $T$ tăng, và do đó các giá trị $i_j$ không giảm. Giả sử các ô chứa $j < k$ nằm trong cùng một cột, $j$ ở trên $k$. Giả sử $i_j = i_k$. Khi đó $i_j = i_{j+1} = \dots = i_k$, nên không có số nào trong các số $j, \dots, k - 1$ là một điểm giảm. Theo phần 2 của @lem:qsym-descent-cells, mỗi bước từ $j$ đến $k$ đi hẳn sang phải. Khi đó $k$ không nằm trong cột của $j$, điều này sai. Vậy $i_j < i_k$, và $U$ là một bảng Young lệch.

Hai ánh xạ là ngược của nhau. Bắt đầu với $(T, i)$, và cho $v$ là một giá trị của dãy. Các số $j$ với $i_j = v$ tạo thành một đoạn liên tiếp $a, a + 1, \dots, b$ không có điểm giảm. Theo phần 2 của bổ đề, các ô của chúng đi hẳn từ trái sang phải. Vậy phép đưa về bảng chuẩn gán cho chúng các số $a, \dots, b$ theo thứ tự này, và các ô có giá trị nhỏ hơn nhận các số nhỏ hơn. Do đó $\operatorname{std}(U) = T$, và các số trong ô cho lại $i$. Theo chiều ngược lại, cặp được lập từ $U$ viết mỗi số của $U$ trở lại vào chính ô của nó.

Đơn thức $x^U$ là $x_{i_1} \cdots x_{i_n}$. Vậy các bảng Young $U$ với $\operatorname{std}(U) = T$ góp các số hạng của $F_{n, \operatorname{Des}(T)}$, và @def:schf-schur cho @eq:qsym-schur.
:::

Với các hình dạng ở trên, @eq:qsym-schur cho

$$ s_{21} = F_{3, \{2\}} + F_{3, \{1\}} = F_{21} + F_{12} , \qquad s_{22} = F_{4, \{2\}} + F_{4, \{1, 3\}} = F_{22} + F_{121} . $$

Gói kiểm tra @eq:qsym-schur trên $1872$ cặp $(\lambda, \mu)$. Đó là mọi cặp với $1 \le \lvert \lambda/\mu \rvert = m \le 5$ và $\lvert \lambda \rvert \le 2m + 2$. Với mỗi cặp, gói đếm trực tiếp các bảng Young lệch và so sánh với tổng theo các bảng Young chuẩn.

## Số Kostka từ các điểm giảm

Giờ hệ số của một đơn thức trong $s_{\lambda/\mu}$ có một mô tả thứ hai.

::: corollary cor:qsym-kostka-descent (Số Kostka theo tập điểm giảm) {lean="none: Mathlib không có bảng Young lệch"}
Cho $\mu \subseteq \lambda$, $n = \lvert \lambda/\mu \rvert \ge 1$ và $\alpha \vDash n$. Khi đó

$$ K_{\lambda/\mu, \alpha} = \#\{T \in \operatorname{SYT}(\lambda/\mu) : \operatorname{Des}(T) \subseteq D(\alpha)\} . $$ {#eq:qsym-kostka-descent}

Vế phải không thay đổi nếu ta hoán vị các phần của $\alpha$.
:::

::: proof
Theo @prop:schf-symmetric, hệ số của $x_1^{\alpha_1} \cdots x_k^{\alpha_k}$ trong $s_{\lambda/\mu}$ là $K_{\lambda/\mu, \alpha}$. Đây là hệ số của $M_\alpha$. Theo phần 2 của @prop:qsym-bases, hàm $F_{n, D}$ chứa $M_\alpha$ một lần nếu $D \subseteq D(\alpha)$, và không chứa $M_\alpha$ trong trường hợp còn lại. Áp dụng điều này cho mỗi số hạng của @eq:qsym-schur. Khẳng định thứ hai đúng vì $s_{\lambda/\mu}$ đối xứng, nên $K_{\lambda/\mu, \alpha}$ chỉ phụ thuộc vào đa tập các phần của $\alpha$.
:::

Với $\lambda = (2, 1)$, $\mu = \varnothing$ và $\alpha = (1, 2)$, tập $D(\alpha) = \{1\}$ chỉ chứa tập điểm giảm của $1\,3 \mid 2$. Với $\alpha = (2, 1)$, tập $\{2\}$ chỉ chứa tập điểm giảm của $1\,2 \mid 3$. Cả hai số đếm đều là $1$, như hệ quả khẳng định. Nếu $\alpha$ là một phân hoạch, thì vế trái là số Kostka $K_{\lambda\alpha}$ của @eq:schf-kostka.

::: check chk:qsym-schur
1. Liệt kê các bảng Young chuẩn có hình dạng $(3, 1)$ cùng với các tập điểm giảm của chúng, và khai triển $s_{31}$ theo cơ sở $F_\alpha$.
2. Đưa bảng Young với các hàng $1\,1\,2 \mid 2\,3$ về bảng chuẩn, và tìm tập điểm giảm của bảng Young nhận được.
3. Dùng @eq:qsym-kostka-descent để tìm $K_{31, (2, 2)}$.
:::
