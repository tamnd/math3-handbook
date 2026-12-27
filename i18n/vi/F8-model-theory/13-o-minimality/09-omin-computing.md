---
title: "Tính các ô"
source: content/F8-model-theory/13-o-minimality/09-omin-computing.md
source_hash: "f1ff4191"
translator: agent
reviewed_by: ""
---

Chứng minh của định lý phân tích ô không cho ta phương pháp nào dành cho máy tính. Với các tập do đa thức định nghĩa thì có một phương pháp. Mục này xét mặt phẳng $\mathbb{R}^2$ và hữu hạn đa thức $p_1, \dots, p_m \in \mathbb{Q}[x, y]$, tất cả đều $\neq 0$. Đầu ra là một phép phân tích sao cho mỗi $p_i$ có một dấu duy nhất trên mỗi ô. Với nhiều biến hơn, ta dùng lặp đi lặp lại cùng một ý tưởng. Đây là phân hoạch đại số hình trụ của Collins [@collins1975]; một bản trình bày chi tiết có trong [@basupollackroy2006].

## Cắt ở đâu

Trên một điểm $a$ của trục thứ nhất, các ô được cho bởi các nghiệm thực của các đa thức $p_i(a, y)$ theo $y$. Khi $a$ di chuyển, hình chỉ thay đổi nếu một nghiệm đi ra vô hạn, hoặc nếu hai nghiệm gặp nhau. [[resultant|Kết thức]] (@def:splf-resultant) tìm ra các chỗ này.

Viết $p_i = c_i(x) \, q_i(x, y)$, trong đó $c_i \in \mathbb{Q}[x]$ là ước chung lớn nhất của các hệ số của $p_i$ khi xem $p_i$ như một đa thức theo $y$. Vậy $q_i$ là nguyên bản (@def:pring-primitive). Gọi $P$ là tích của các nhân tử bất khả quy khác nhau của $q_1 \cdots q_m$ trong $\mathbb{Q}[x, y]$, và đặt $P = 1$ nếu không có nhân tử nào. Khi đó $P$ là nguyên bản trong $\mathbb{Q}[x][y]$ và không có nhân tử bội. Theo bổ đề Gauss (@thm:pring-gauss-lemma), $P$ cũng không có nhân tử bội trong $\mathbb{Q}(x)[y]$. Chương trình tìm $P$ mà không phân tích thành nhân tử, chỉ dùng các ước chung lớn nhất.

Gọi $\ell \in \mathbb{Q}[x]$ là hệ số cao nhất của $P$ khi xem $P$ như một đa thức theo $y$, và gọi $P'$ là đạo hàm của $P$ theo $y$. Nếu $P$ có bậc ít nhất là $2$ theo $y$, đặt $\rho = \operatorname{Res}(P, P') \in \mathbb{Q}[x]$, tính bằng một định thức (@exr:splf-sylvester). Bài tập ấy xét các đa thức monic. Nếu nhân $f$ và $g$, có bậc $m$ và $n$, lần lượt với $a$ và $b$, thì cả hai số đều được nhân với $a^n b^m$. Vậy hai số ấy bằng nhau trong trường hợp tổng quát. Nếu bậc của $P$ theo $y$ không quá $1$, đặt $\rho = 1$. Các đa thức $P$ và $P'$ không có nghiệm chung trong bất kỳ mở rộng nào của $\mathbb{Q}(x)$, nên $\rho \neq 0$.

::: algorithm alg:omin-plane-cells (Các ô của mặt phẳng)
Đầu vào: các đa thức $p_1, \dots, p_m \neq 0$ trong $\mathbb{Q}[x, y]$. Đầu ra: một phép phân tích của $\mathbb{R}^2$ thành các ô, cùng với dấu của mỗi $p_i$ trên mỗi ô.

1. Tính các $c_i$ và $P$, rồi tính $s = c_1 \cdots c_m \cdot \ell \cdot \rho$. Các nghiệm thực $a_1 < \dots < a_r$ của $s$ là các *chỗ cắt*. Tách các nghiệm này bằng các khoảng có đầu mút hữu tỉ, nhờ định lý Sturm.
2. Chọn một điểm hữu tỉ trong mỗi khoảng trong số $r + 1$ khoảng giữa các chỗ cắt. Cùng với các chỗ cắt, ta có $2r + 1$ điểm mẫu.
3. Với mỗi điểm mẫu $a$, đếm và tách các nghiệm thực của $P(a, y)$ bằng một dãy Sturm. Nếu có $k$ nghiệm, thì cột trên $a$ có $2k + 1$ ô.
4. Với mỗi ô, tính dấu của mỗi $p_i$ tại một điểm của ô. Trả về các cột.
:::

::: theorem thm:omin-plane-cells (Thuật toán đúng)
Cho $I$ là một trong các khoảng giữa các chỗ cắt. Số $k$ các nghiệm thực của $P(t, y)$ là như nhau với mọi $t \in I$, và các nghiệm ấy là các hàm nửa đại số liên tục $f_1 < \dots < f_k$ của $t \in I$. Các cột trên tất cả các khoảng này và trên các chỗ cắt tạo thành một phép phân tích của $\mathbb{R}^2$, và mỗi $p_i$ có một dấu duy nhất trên mỗi ô.
:::

::: proof
Ta dùng @lem:omin-fiber-count trong trường sắp thứ tự $\mathbb{R}$ cho tập $A$ gồm tất cả các $(t, y)$ thỏa mãn $t \in I$ và $P(t, y) = 0$. Cho $t_0 \in I$. Khi đó $\ell(t_0) \neq 0$. Nếu $P$ có bậc ít nhất là $2$ theo $y$, thì định thức cho $\rho$ tại $t_0$ là kết thức của $P(t_0, y)$ và đạo hàm của nó. Kết thức này khác $0$, nên mọi nghiệm của $P(t_0, y)$ đều là nghiệm đơn. Khi bậc bằng $1$, nghiệm duy nhất là nghiệm đơn. Ta chỉ ra rằng $t_0$ là điểm tốt.

Theo @lem:rcfm-root-bound áp dụng cho $P(t, y) / \ell(t)$, có một hàm liên tục trên $I$ chặn giá trị tuyệt đối của mọi nghiệm. Vậy $(t_0, \pm\infty)$ là cặp chuẩn. Nếu $P(t_0, r) \neq 0$, thì $P \neq 0$ trong một hộp quanh $(t_0, r)$, và $(t_0, r)$ là cặp chuẩn.

Cho $P(t_0, r) = 0$. Khi đó $P'(t_0, r) \neq 0$. Giả sử giá trị này dương, nên $P' > 0$ trên một hộp $V \times J$ nào đó quanh $(t_0, r)$. Lấy $u < r < v$ trong $J$. Theo định lý giá trị trung bình, $P(t, y)$ tăng theo $y$, nên $P(t_0, u) < 0 < P(t_0, v)$. Sau khi thu nhỏ $V$, ta có $P(t, u) < 0 < P(t, v)$ với mọi $t \in V$. Vậy với $t \in V$, có đúng một nghiệm $h(t)$ của $P(t, y)$ trong $(u, v)$. Ta có thể lặp lại điều này với $u$ và $v$ gần $r$ tùy ý, nên $h$ liên tục tại $t_0$. Tại các điểm khác của $V$, lập luận cũng như vậy. Do đó $(t_0, r)$ là cặp chuẩn. Bây giờ bổ đề cho ta $k$ và $f_1, \dots, f_k$.

*Các dấu trên $I$.* Trên $I$, không $c_i$ nào bằng $0$. Mỗi nhân tử bất khả quy của $q_i$ là một nhân tử của $P$. Vậy $p_i \neq 0$ trên các dải, và theo @lem:omin-connected, đa thức này có một dấu duy nhất trên mỗi dải. Viết $P = QR$, trong đó $Q$ là tích của các nhân tử bất khả quy của $q_i$. Trên đồ thị của $f_j$, đúng một trong hai đa thức $Q$ và $R$ bằng $0$ tại mỗi điểm, vì nghiệm là nghiệm đơn. Các tập $\{Q = 0\}$ và $\{R = 0\}$ là đóng, và đồ thị là liên thông định nghĩa được. Vậy một trong hai tập ấy chứa cả đồ thị. Do đó $p_i$ bằng $0$ trên cả đồ thị, hoặc $p_i$ không bằng $0$ tại điểm nào của đồ thị và có một dấu duy nhất.

*Các dấu trên một chỗ cắt $a$.* Đa thức $P(a, y)$ khác $0$, vì nếu không thì đa thức tối tiểu của $a$ trên $\mathbb{Q}$ là một ước chung của mọi hệ số của đa thức nguyên bản $P$. Vậy cột này gồm hữu hạn điểm và khoảng. Nếu $c_i(a) = 0$, thì $p_i$ bằng $0$ trên cả cột. Nếu không, mỗi nghiệm của $p_i(a, y)$ là một nghiệm của $P(a, y)$, và $p_i(a, y)$ có một dấu duy nhất trên mỗi khoảng.
:::

## Các số chính xác

Một chỗ cắt $a$ thường là số vô tỉ. Chương trình lưu $a$ dưới dạng một cặp gồm một đa thức $q \in \mathbb{Q}[x]$ không có nhân tử bội và một khoảng $(u, v)$ chứa đúng một nghiệm của $q$, chính là $a$. Thuật toán chỉ cần dấu của $g(a)$ với $g \in \mathbb{Q}[x]$. Nếu ước chung lớn nhất của $g$ và $q$ có một nghiệm trong $(u, v)$, thì dấu ấy là $0$. Nếu không, thì $g(a) \neq 0$. Khi đó chia đôi khoảng cho đến khi $g$ không có nghiệm trong $[u, v]$, rồi lấy dấu của $g(v)$. Các nghiệm được đếm bằng định lý Sturm, nên không có số gần đúng nào được dùng.

Các hệ số của $P(a, y)$ là các số $g(a)$, và chương trình lưu $g$ theo modulo $q$. Trong dãy Sturm, trước hết chương trình bỏ các hệ số cao nhất bằng $0$ tại $a$. Để chia mà không dùng phân số, chương trình nhân với bình phương của một hệ số cao nhất, và phép nhân này không làm thay đổi dấu nào.

Chương trình nằm trong `examples/F8/cad`, và dựa trên các dãy Sturm của Chương 6. Hàm sau đây duyệt qua các cột. Hai giá trị của `Cuts` là phần không có nhân tử bội của $s$ và đa thức $P$.

```go file=examples/F8/cad/omin_cells.go region=decompose
// Decompose returns the columns of a cell decomposition of the plane, from
// left to right. On each cell the sign of each polynomial in ps is constant.
func Decompose(ps []Poly2) []Column {
    cut, p := Cuts(ps)
    iv := rcf.Isolate(cut)
    if len(iv) == 0 {
        return []Column{column(Rational(new(big.Rat)), 1, ps, p)}
    }
    cs := []Column{column(Rational(iv[0].Lo), 1, ps, p)}
    for _, i := range iv {
        cs = append(cs, column(&Alg{cut, i.Lo, i.Hi}, 0, ps, p))
        cs = append(cs, column(Rational(i.Hi), 1, ps, p))
    }
    return cs
}
```

## Hai đường cong

::: example ex:omin-circle-cubic (Đường tròn và đường bậc ba)
Với đường tròn, $P = y^2 + x^2 - 1$ và $P' = 2y$. Kết thức là $4(x^2 - 1)$. Các chỗ cắt là $-1$ và $1$, và các cột có $1, 3, 5, 3, 1$ ô. Đây là $13$ ô của Mục 13.1.

Với đường cong $y^2 = x^3 - x$, ta có $P = y^2 - x^3 + x$ và $\rho = -4(x^3 - x)$. Các chỗ cắt là $-1$, $0$ và $1$. Đường cong có điểm trên $x$ khi và chỉ khi $x^3 - x \geq 0$, và điều kiện này đúng trên $[-1, 0]$ và $[1, \infty)$. Các cột có $1, 3, 5, 3, 1, 3, 5$ ô, tổng cộng là $21$. @fig:omin-cubic cho thấy các ô này.
:::

::: figure fig:omin-cubic {fig=f8-omin-cubic width=0.8}
Đây là $21$ ô của mặt phẳng ứng với đường cong $y^2 = x^3 - x$. Đường cong gồm ba điểm trên các chỗ cắt và bốn cung. Các con số ở dưới cho biết số ô của mỗi cột. Hình vẽ bỏ qua các phần của các ô ở ngoài khung hình.
:::

Chương trình cũng cộng các dấu: các ô mà trên đó $y^2 - x^3 + x$ bằng $0$ cho ta đặc trưng Euler $3 - 4 = -1$. Với đường tròn và hình tròn đóng, chương trình cho ta $0$ và $1$.

Phép phân tích thu được không phải lúc nào cũng là phép phân tích nhỏ nhất. Với $p_1 = y^2 + 1$ và $p_2 = y^2 + 1 + x$, đa thức $P = p_1 p_2$ có các nghiệm kép $\pm i$ tại $x = 0$. Vậy $0$ là một chỗ cắt, mặc dù không nghiệm thực nào thay đổi ở đó. Các cột có $5, 3, 1, 1, 1$ ô. Nếu bỏ chỗ cắt này, $9$ ô là đủ.

::: check chk:omin-computing

1. Tìm các chỗ cắt và số ô trong mỗi cột cho hypebol $xy = 1$. Nhân tử nào của $s$ cho ta chỗ cắt?
2. Vì sao thuật toán cần các nhân tử $c_i$? Hãy xét đa thức $x(y - 1)$.
3. Làm thế nào để chương trình quyết định được hai tập cho bởi các điều kiện về dấu của $p_1, \dots, p_m$ có rời nhau hay không?
:::
