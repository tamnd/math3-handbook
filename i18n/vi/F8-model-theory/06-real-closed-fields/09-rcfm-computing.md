---
title: "Tính toán với các dấu"
source: content/F8-model-theory/06-real-closed-fields/09-rcfm-computing.md
source_hash: "e7243499"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:rcfm-tarski cho thấy có một công thức không có lượng từ, nhưng không cho biết cách tìm công thức ấy. Phương pháp của mục này bắt nguồn từ Cohen [@cohen1969], và chỉ dùng các hệ số. Phương pháp lập một bảng dấu của một danh sách đa thức trên cả đường thẳng, và không cần giá trị bằng số của các nghiệm.

## Bảng dấu

::: definition def:rcfm-sign-table
Cho $R$ là một trường đóng thực, và cho $p_1, \dots, p_m \in R[x]$. Gọi $r_1 < \dots < r_k$ là các nghiệm trong $R$ của các $p_i$ khác hằng. Các *ô* là các điểm $r_1, \dots, r_k$ và các khoảng mở $(-\infty, r_1)$, $(r_1, r_2)$, $\dots$, $(r_k, \infty)$, hoặc là cả đường thẳng $R$ nếu $k = 0$. Theo phần 3 của @cor:rcfm-intermediate, mỗi $p_i$ có một dấu duy nhất trên mỗi ô. *Bảng dấu* của danh sách là dãy các ô từ trái sang phải, mỗi ô kèm theo các dấu $-1$, $0$ hoặc $1$ của $p_1, \dots, p_m$ trên ô ấy.
:::

Bảng không chứa các số $r_j$. Bảng là một từ hữu hạn, nên một chương trình có thể viết ra bảng ấy, và hai trường đóng thực có thể có cùng một bảng.

::: example ex:rcfm-table (Ba đa thức)
Với $x$, $x - 1$ và $x^2 - x$, các nghiệm là $0$ và $1$. Bảng dấu là bảng sau.

| | $(-\infty, 0)$ | $0$ | $(0, 1)$ | $1$ | $(1, \infty)$ |
| --- | --- | --- | --- | --- | --- |
| $x$ | $-$ | $0$ | $+$ | $+$ | $+$ |
| $x - 1$ | $-$ | $-$ | $-$ | $0$ | $+$ |
| $x^2 - x$ | $+$ | $0$ | $-$ | $0$ | $+$ |
:::

@fig:rcfm-table cho thấy ba đồ thị và năm ô.

::: figure fig:rcfm-table {fig=f8-rcfm-table width=0.85}
Ba đồ thị của @ex:rcfm-table trên $[-0.6, 1.6]$, với năm ô được đánh dấu phía dưới trục và dấu của $x^2 - x$ trong mỗi ô.
:::

Ta cần một kết quả của giải tích, ở dạng dành cho các trường đóng thực. Theo định lý giá trị trung bình trong @exr:rcfm-rolle, nếu $p' > 0$ trên $(a, b)$ thì $p(u) < p(v)$ khi $a \leq u < v \leq b$, vì $p(v) - p(u) = p'(t)(v - u)$ với một $t \in (u, v)$ nào đó. Lời giải của bài tập ấy chứng minh điều này từ @cor:rcfm-intermediate mà không dùng giới hạn.

## Thuật toán

Gọi $\operatorname{sgn} a$ là dấu $-1$, $0$ hoặc $1$ của $a$.

::: algorithm alg:rcfm-cohen-hormander (Bảng dấu của Cohen và Hörmander)
Đầu vào: một danh sách $L$ các đa thức trong $R[x]$. Đầu ra: bảng dấu của $L$.

1. Nếu mỗi đa thức của $L$ là hằng, trả về một ô, là cả đường thẳng, với dấu của các hằng số ấy.
2. Gọi $p$ là một đa thức của $L$ có bậc lớn nhất $d \geq 1$. Gọi $L'$ là danh sách gồm các đa thức còn lại của $L$ và $p'$. Với mỗi đa thức khác hằng trong số này, thêm vào $L'$ đa thức dư của phép chia $p$ cho đa thức ấy.
3. Tính bảng dấu của $L'$ bằng chính thuật toán này.
4. Gọi một điểm của bảng này là *đã biết* nếu có một đa thức khác hằng $q$ bằng không tại điểm ấy, với $q$ là một đa thức còn lại của $L$ hoặc $q = p'$. Tại một điểm đã biết, $p = sq + r$ với đa thức dư $r$ thuộc $L'$, nên $\operatorname{sgn} p = \operatorname{sgn} r$ tại đó, và dấu này có trong bảng.
5. Tại $-\infty$, dấu của $p$ là $(-1)^d \operatorname{sgn} c$, với $c$ là hệ số cao nhất, và tại $\infty$, dấu ấy là $\operatorname{sgn} c$. Giữa hai phần tử kề nhau của dãy gồm $-\infty$, các điểm đã biết và $\infty$, đặt một điểm mới nếu các dấu của $p$ tại hai đầu là trái nhau và khác $0$. Khi đó $p$ có dấu của đầu bên trái ở phía trước điểm mới, có dấu $0$ tại điểm mới, và có dấu của đầu bên phải ở phía sau điểm mới. Nếu không có điểm mới, thì trên khoảng đang xét, $p$ có dấu của một đầu mà tại đó $p$ khác $0$.
6. Bỏ các điểm trong bảng của $L'$ không phải là nghiệm của bất kỳ đa thức khác hằng nào của $L$, và nối các khoảng ở hai bên mỗi điểm bị bỏ. Đọc dấu của các đa thức còn lại của $L$ từ bảng của $L'$, và trả về kết quả.
:::

::: theorem thm:rcfm-cohen-hormander
Thuật toán dừng, và trả về bảng dấu của $L$. Mỗi bước chỉ dùng các phép toán của trường trên các hệ số, cùng với dấu của các kết quả.
:::

::: proof
*Thuật toán dừng.* Với một danh sách $L$, gọi $n_j$ là số đa thức bậc $j$ của danh sách. Cố định một số $D$ không nhỏ hơn bậc lớn nhất, và so sánh các từ $(n_D, \dots, n_1)$ theo thứ tự từ điển. Ở bước 2, đa thức $p$ bậc $d$ được thay bằng $p'$ và bằng các đa thức dư. Mỗi đa thức dư có bậc nhỏ hơn bậc của đa thức chia, và bậc của đa thức chia không quá $d$. Vậy $n_d$ giảm đi $1$, và ngoài ra chỉ các $n_j$ với $j < d$ thay đổi. Không có dãy giảm vô hạn nào gồm các từ như vậy, vì $n_D$ chỉ có thể giảm hữu hạn lần, rồi đến $n_{D-1}$, và cứ thế tiếp tục.

*Thuật toán đúng.* Ta quy nạp theo chính thứ tự này. Mọi nghiệm của các đa thức khác hằng của $L'$ đều là các điểm trong bảng của $L'$. Các điểm đã biết gồm mọi nghiệm của $p'$ và mọi nghiệm của các đa thức khác hằng còn lại của $L$. Cho $a < b$ là hai điểm đã biết kề nhau, trong đó $a$ có thể là $-\infty$ và $b$ có thể là $\infty$. Khi đó $p'$ không có nghiệm trong $(a, b)$. Vậy $p'$ có một dấu duy nhất trên khoảng ấy, theo phần 3 của @cor:rcfm-intermediate. Theo định lý giá trị trung bình, $p$ là đơn điệu ngặt trên $(a, b)$, và cũng đơn điệu ngặt trên $[a, b]$ nếu $a$ và $b$ là các điểm. Vậy $p$ có nhiều nhất một nghiệm trong $(a, b)$, và không có nghiệm nào nếu $p$ bằng $0$ tại $a$ hoặc $b$. Đa thức $p$ không thể đồng thời bằng $0$ tại cả hai đầu. Tại $\infty$, dấu của $p(x)$ là dấu của $c$ với mọi $x$ đủ lớn, theo @lem:rcfm-root-bound, và tại $-\infty$, dấu ấy là $(-1)^d \operatorname{sgn} c$. Nếu các dấu tại hai đầu là trái nhau và khác $0$ thì $p$ có một nghiệm, theo phần 2 của @cor:rcfm-intermediate. Nếu không như vậy, $p$ không có nghiệm nào ở đó. Các đa thức còn lại của $L$ không có nghiệm trong $(a, b)$, nên chúng có dấu mà bảng của $L'$ cho trên khoảng đầu tiên sau $a$. Vậy các bước 5 và 6 cho mọi nghiệm của các đa thức của $L$ theo đúng thứ tự, cùng với mọi dấu. Trong mỗi bước, ta chỉ chia cho các hệ số cao nhất, và các hệ số này khác $0$.
:::

Chứng minh cho ta nhiều hơn thế. Kết quả chỉ phụ thuộc vào dấu của hữu hạn biểu thức hữu tỉ theo các hệ số của $L$. Với một danh sách có các hệ số trong $\mathbb{Q}$, bảng mà thuật toán trả về là như nhau trong mỗi trường đóng thực, giống như điều @cor:rcfm-sturm-line khẳng định cho một đa thức.

Bước đi từ $L$ tới $L'$ viết bằng Go rất ngắn.

```go file=examples/F8/rcf/rcfm_cohen.go region=step
// The new list: the other members, p', and the remainders of p after
// division by each of these that is not constant.
var others []int
var list []Poly
for i, q := range ps {
    if i != top {
        others = append(others, i)
        list = append(list, q)
    }
}
list = append(list, p.Deriv())
k := len(list)
rem := make([]int, k)
for j := 0; j < k; j++ {
    rem[j] = -1
    if list[j].Deg() >= 1 {
        rem[j] = len(list)
        list = append(list, p.Rem(list[j]))
    }
}
sub := SignTable(list)
```

Gói `rcf` còn có dãy Sturm, số nghiệm trong một khoảng và các khoảng tách nghiệm. Các kiểm thử của gói kiểm tra ba nghiệm của $x^3 - 3x + 1$, điều kiện của @ex:rcfm-quartic trên một lưới gồm $425$ cặp $(a, b)$, và số nghiệm của $x^2 + bx + c$ với $\lvert b \rvert, \lvert c \rvert \leq 6$.

## Tham số

Bây giờ giả sử các hệ số là các đa thức của $y = (y_1, \dots, y_n)$ trên $\mathbb{Q}$. Thuật toán cần bậc của mỗi đa thức và dấu của các biểu thức ở bước 4 và bước 5. Trước mỗi phép chia, ta chia trường hợp theo dấu của hệ số cao nhất, là một đa thức của $y$. Nếu hệ số ấy bằng $0$, ta bỏ hạng tử tương ứng và tiếp tục với một bậc nhỏ hơn. Các trường hợp tạo thành một cây hữu hạn: mỗi nhánh là một lần chạy của thuật toán, và lần chạy ấy dừng. Mỗi biểu thức là một phân thức có mẫu là một tích của các hệ số cao nhất khác $0$ trên nhánh đang xét. Ta nhân với bình phương của mẫu, nên mỗi phép kiểm tra là xét dấu của một đa thức của $y$.

Vậy mỗi nhánh là một hội $\beta(y)$ của các điều kiện về dấu, và trên nhánh ấy bảng dấu là cố định. Khi đó $\exists x \, \varphi(x, y)$, với $\varphi$ không có lượng từ, trong mỗi trường đóng thực đều tương đương với tuyển của các $\beta$ có bảng dấu chứa một ô thỏa mãn $\varphi$. Đây là một chứng minh mới của @thm:rcfm-tarski, và là một thuật toán. Với các lượng từ lồng nhau, ta bắt đầu từ lượng từ trong cùng và viết $\forall$ thành $\neg \exists \neg$. Gói `rcf` chỉ có trường hợp không có tham số.

## Thời gian chạy

Cây các trường hợp lớn lên rất nhanh. Một phương pháp tốt hơn, phân hoạch đại số hình trụ của Collins [@collins1975], là chủ đề của Chương 13. Dù vậy, không phương pháp nào có thể nhanh trong trường hợp xấu nhất.

::: theorem thm:rcfm-doubly-exponential (Davenport và Heintz, phát biểu)
Có một dãy công thức của $\mathcal{L}_{\mathrm{or}}$ với tính chất sau: trong mỗi dãy công thức không có lượng từ tương đương với các công thức ấy, kích thước tăng theo hàm mũ kép.
:::

Đây là kết quả của [@davenportheintz1988], theo cách mô tả của bài tổng quan [@basu2014, Mục 2.1.3]. Số lần luân phiên các lượng từ trong những công thức này là tuyến tính theo số biến. Các công thức, cách đo kích thước và các hằng số có trong bài báo ấy.

::: check chk:rcfm-computing

1. Lập bảng dấu của $x^2 - 2$ và $x - 1$, bằng tay hoặc bằng thuật toán.
2. Ở bước 2, vì sao chỉ đưa $p'$ vào $L'$ là không đủ?
3. Bảng dấu của một danh sách chỉ gồm các hằng số có dạng như thế nào, và bảng ấy quyết định được công thức một lượng từ nào?
:::
