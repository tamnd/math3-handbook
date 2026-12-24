---
title: "Giữa đa thức và hàm mũ"
source: content/G17-geometric-group-theory/03-growth/09-grow-intermediate.md
source_hash: "4f75ad9c"
translator: agent
reviewed_by: ""
---

Năm 1968 Milnor hỏi có gì nằm giữa tăng trưởng đa thức và tăng trưởng theo hàm mũ hay không, và năm 1983 Grigorchuk tìm ra các ví dụ đầu tiên [@grigorchuk1985]. Trong mục này, ta chỉ cần các Mục 3.1 và 3.2.

::: definition def:grow-intermediate (Tăng trưởng trung gian)
Một nhóm hữu hạn sinh có **tăng trưởng trung gian** nếu nó có tăng trưởng dưới hàm mũ nhưng không có tăng trưởng đa thức.
:::

## Bốn ánh xạ của một cây

Các đỉnh của cây nhị phân là các từ hữu hạn gồm các chữ cái $0$ và $1$. Bên dưới từ $w$ là $w0$ và $w1$. Ta định nghĩa bốn ánh xạ $a, b, c, d$ từ tập các từ đến chính nó. Chúng cố định từ rỗng, và với mỗi từ $w$, ta có

$$ \begin{aligned} a(0w) &= 1w , & b(0w) &= 0\,a(w) , & c(0w) &= 0\,a(w) , & d(0w) &= 0w , \\ a(1w) &= 0w , & b(1w) &= 1\,c(w) , & c(1w) &= 1\,d(w) , & d(1w) &= 1\,b(w) . \end{aligned} $$ {#eq:grow-four-maps}

Vậy $a$ đổi chỗ hai nửa của cây, còn $b$, $c$, $d$ được định nghĩa qua lẫn nhau, thấp hơn một tầng (@fig:grow-tree). Bằng quy nạp theo độ dài của từ, ta có $a^2 = b^2 = c^2 = d^2 = 1$. Vậy các ánh xạ này là song ánh. Chúng bảo toàn độ dài và quan hệ giữa một từ và các phần đầu của nó, nên chúng là các tự đẳng cấu của cây. **Nhóm Grigorchuk** $\mathfrak{G}$ là nhóm mà chúng sinh ra.

::: figure fig:grow-tree {fig=g17-grow-tree width=1.0}
Các phần tử sinh của $\mathfrak{G}$ trên cây nhị phân. (a) Ánh xạ $a$ đổi chỗ hai nửa. (b) Các ánh xạ $b$, $c$ và $d$ cố định nhánh bên phải $1, 11, 111, \dots$. Một chữ cái tại một đỉnh nói rằng ánh xạ đổi chỗ hai nửa bên dưới đỉnh này. Ở phía bên trái của nhánh, $b$ có mẫu $a, a, 1$, $c$ có mẫu $a, 1, a$, và $d$ có mẫu $1, a, a$, và mỗi mẫu lặp lại.
:::

Cho $\mathrm{St}$ là nhóm con gồm các phần tử cố định $0$ và $1$. Một phần tử của $\mathrm{St}$ tác động lên các từ $0w$ bằng một ánh xạ $g_0$ và lên các từ $1w$ bằng một ánh xạ $g_1$. Ta viết $g = (g_0, g_1)$. Khi đó các tích được tính trong từng phần, và ta có
$$ b = (a, c) , \quad c = (a, d) , \quad d = (1, b) , \quad aba = (c, a) , \quad aca = (d, a) , \quad ada = (b, 1) , $$ {#eq:grow-parts}
vì phép liên hợp bởi $a$ đổi chỗ hai phần. Một tích các phần tử sinh nằm trong $\mathrm{St}$ khi và chỉ khi nó có một số chẵn chữ cái $a$. Vậy $\mathrm{St}$ có chỉ số $2$, và nó được sinh bởi sáu phần tử trong @eq:grow-parts. Do đó $g_0, g_1 \in \mathfrak{G}$.

Các tích $bc = (1, cd)$, $cd = (a, db)$ và $db = (a, bc)$, cùng với quy nạp theo tầng, cho thấy $bc = d$, $cd = b$ và $db = c$. Vậy $1, b, c, d$ tạo thành một nhóm có bốn phần tử. Trong một từ, hai chữ cái đứng cạnh nhau thuộc $\{ b, c, d \}$ có thể được thay bằng một chữ cái hoặc bỏ đi. Vậy mỗi phần tử có một từ ngắn nhất trong đó $a$ và các chữ cái thuộc $\{ b, c, d \}$ xen kẽ nhau. Ta gọi các từ như vậy là *rút gọn*, và $|g|$ là độ dài đối với tập $\{ a, b, c, d \}$.

::: example ex:grow-orders (Ba cấp)
Ta có $(ad)^2 = ada \cdot d = (b, 1)(1, b) = (b, b)$, nên $ad$ có cấp $4$. Khi đó $(ac)^2 = aca \cdot c = (da, ad)$, và $ac$ có cấp $8$. Cuối cùng, $(ab)^2 = aba \cdot b = (ca, ac)$, và $ab$ có cấp $16$.
:::

::: theorem thm:grow-grigorchuk (Nhóm Grigorchuk)
1. Nhóm $\mathfrak{G}$ là vô hạn.
2. Cấp của mỗi phần tử của $\mathfrak{G}$ là một lũy thừa của $2$.
3. Hai nhóm $\mathfrak{G}$ và $\mathfrak{G} \times \mathfrak{G}$ thông ước với nhau.
:::

::: proof
*1.* Các phần thứ nhất trong @eq:grow-parts là $a$, $a$, $1$, $c$, $d$ và $b$. Vậy $g \mapsto g_0$ ánh xạ nhóm con $\mathrm{St}$ có chỉ số $2$ lên toàn bộ $\mathfrak{G}$. Với một nhóm hữu hạn, điều này là không thể.

*2.* Ta dùng quy nạp theo $|g|$. Với $|g| \leq 1$, cấp là $1$ hoặc $2$. Cho $|g| \geq 2$, và lấy một từ rút gọn ngắn nhất cho $g$. Nếu độ dài của từ này lẻ, thì chữ cái đầu và chữ cái cuối của nó cùng là $a$ hoặc cùng thuộc $\{ b, c, d \}$. Phép liên hợp bởi chữ cái đầu cho một phần tử ngắn hơn có cùng cấp. Vậy giả sử độ dài là $2m$. Sau khi liên hợp bởi $a$ nếu cần, ta có $g = au_1au_2 \cdots au_m$ với $u_i \in \{ b, c, d \}$, hoặc $g$ trở nên ngắn hơn.

Giả sử $m$ chẵn. Khi đó $g = (au_1a)u_2(au_3a)u_4 \cdots$ nằm trong $\mathrm{St}$. Mỗi nhân tử trong $m$ nhân tử cho không quá một chữ cái vào mỗi phần, nên $|g_0|, |g_1| \leq m < 2m$. Cấp của $g$ là số lớn hơn trong các cấp của $g_0$ và $g_1$, và các cấp này là lũy thừa của $2$.

Giả sử $m$ lẻ. Khi đó $g^2$ nằm trong $\mathrm{St}$ và là một tích của $2m$ nhân tử $au_ia$ và $u_i$. Mỗi $u_i$ xuất hiện một lần ở mỗi dạng. Vậy các phần của $g^2$ là các từ có độ dài không quá $2m$. Nếu có $u_i = d$ nào đó, thì trong mỗi phần có một nhân tử là $1$, vì $d = (1, b)$ và $ada = (b, 1)$. Các phần có độ dài nhỏ hơn $2m$, và ta đã xong. Tiếp theo, giả sử không có $u_i$ nào là $d$ nhưng có $u_i$ nào đó là $c$. Khi đó mỗi phần là một từ có độ dài $2m$ trong đó $a$ và các chữ cái khác xen kẽ nhau, và $d$ xuất hiện trong từ đó. Vậy phần đó ngắn hơn $2m$, hoặc nó là một trong các phần tử của trường hợp trước, sai khác một phép liên hợp bởi $a$. Trong cả hai trường hợp, cấp của nó là một lũy thừa của $2$. Nếu mọi $u_i$ là $b$, thì $g = (ab)^m$, và $g^{16} = 1$.

*3.* Cho $B$ là nhóm con chuẩn tắc của $\mathfrak{G}$ sinh bởi các phần tử liên hợp của $b$. Trong $\mathfrak{G}/B$, ta có $c = d$, nên nhóm này được sinh bởi các ảnh của $a$ và $d$ với $a^2 = d^2 = (ad)^4 = 1$. Nó có không quá $8$ phần tử. Cho $\psi(g) = (g_0, g_1)$ là đồng cấu đơn ánh từ $\mathrm{St}$ đến $\mathfrak{G} \times \mathfrak{G}$. Cho $h \in \mathfrak{G}$. Vì $g \mapsto g_1$ cũng là toàn ánh, có $g \in \mathrm{St}$ với $g_1 = h$, và $gdg^{-1} = (1, hbh^{-1})$. Vậy $\psi(\mathrm{St})$ chứa $1 \times B$, và tương tự nó chứa $B \times 1$. Nhóm $B \times B$ có chỉ số không quá $64$ trong $\mathfrak{G} \times \mathfrak{G}$. Vậy $\psi(\mathrm{St})$ có chỉ số hữu hạn, và nó đẳng cấu với nhóm con $\mathrm{St}$ có chỉ số $2$ trong $\mathfrak{G}$.
:::

Vậy $\mathfrak{G}$ là một nhóm vô hạn, hữu hạn sinh, trong đó mỗi phần tử có cấp hữu hạn.

## Sự tăng trưởng

Một phần tử của $\mathrm{St}$ có hai phần, và tổng độ dài của chúng không lớn hơn độ dài của phần tử đó, sai khác $1$. Nếu ta tách ba lần, thì ta được lợi một nhân tử.

::: lemma lem:grow-contraction (Phép co)
Cho $g \in \mathfrak{G}$ cố định cả $8$ từ $v$ có độ dài $3$, và cho $g_v$ là $8$ phần của $g$ ở bên dưới các từ đó. Khi đó ta có
$$ \sum_{|v| = 3} |g_v| \leq \frac34 |g| + 7 . $$ {#eq:grow-contraction}
:::

::: proof
Với một từ $w$ theo các chữ cái $a, b, c, d$, cho $|w|$ là độ dài của nó và $|w|_b$, $|w|_c$, $|w|_d$ là số các chữ cái $b$, $c$, $d$ trong nó. Đặt
$$ F_1(w) = |w| - \tfrac12 |w|_d , \qquad F_2(w) = |w| - \tfrac12 |w|_c - \tfrac12 |w|_d . $$
Nếu ta rút gọn một từ, thì không số nào trong hai số này tăng lên. Nếu $uu$ bị xóa, thì độ dài giảm $2$ và các số hạng khác thay đổi không quá $1$. Giả sử hai chữ cái khác nhau thuộc $\{ b, c, d \}$ trở thành chữ cái thứ ba. Khi đó độ dài giảm $1$, và các số hạng có $\frac12$ thay đổi không quá $1$: trường hợp xấu nhất là khi $cd$ trở thành $b$.

Cho $w$ là một từ rút gọn cho một phần tử của $\mathrm{St}$, với $m$ chữ cái thuộc $\{ b, c, d \}$. Khi đó $m \leq \frac12(|w| + 1)$. Viết $w$ thành một tích của các nhân tử $u$ và $aua$, và cho $w_0$ và $w_1$ là các từ của hai phần theo @eq:grow-parts, chưa được rút gọn. Một chữ cái $b$ của $w$ cho các chữ cái $a, c$, một chữ cái $c$ cho $a, d$, và một chữ cái $d$ chỉ cho $b$. Vậy ta có
$$ \begin{aligned} |w_0| + |w_1| &= 2m - |w|_d &&\leq F_1(w) + 1 , \\ F_1(w_0) + F_1(w_1) &= 2m - |w|_d - \tfrac12 |w|_c &&\leq F_2(w) + 1 , \\ F_2(w_0) + F_2(w_1) &= 2m - |w|_d - \tfrac12 |w|_c - \tfrac12 |w|_b = \tfrac32 m - \tfrac12 |w|_d &&\leq \tfrac34 (|w| + 1) . \end{aligned} $$
Bây giờ hãy bắt đầu với một từ rút gọn ngắn nhất cho $g$. Tách nó ra, rút gọn các phần, và làm như vậy ba lần. Tổng của các $F_2$ ở tầng thứ nhất không quá $\frac34(|g| + 1)$. Tổng của các $F_1$ trên bốn từ của tầng thứ hai không quá số này cộng $2$. Tổng độ dài của tám từ ở tầng thứ ba không quá số vừa rồi cộng $4$. Cộng tất cả lại, ta được $\frac34|g| + 6\frac34$.
:::

::: theorem thm:grow-intermediate (Sự tăng trưởng của nhóm Grigorchuk)
Nhóm $\mathfrak{G}$ có tăng trưởng trung gian. Chính xác hơn, $\lim b(n)^{1/n} = 1$, và có $\alpha, c > 0$ với $b(n) \geq 2^{cn^\alpha}$ với mọi $n$ đủ lớn.
:::

::: proof
*Cận trên.* Cho $\omega$ là tốc độ tăng trưởng và $\epsilon > 0$. Có $C$ với $b(n) \leq C(\omega + \epsilon)^n$ với mọi $n \geq 0$. Các phần tử cố định mọi từ có độ dài $3$ tạo thành một nhóm con $\mathrm{St}_3$ có chỉ số hữu hạn $M$. Chọn các phần tử đại diện của các lớp kề phải của nó, và cho $\rho$ là độ dài lớn nhất của chúng. Mỗi $g \in B(n)$ có dạng $g = hk$ với $h \in \mathrm{St}_3$, một phần tử đại diện $k$ và $|h| \leq n + \rho$. Phần tử $h$ được xác định bởi $8$ phần của nó. Theo @lem:grow-contraction, tổng các độ dài $l_1, \dots, l_8$ của chúng không quá $L = \frac34(n + \rho) + 7$. Có không quá $(L + 1)^8$ cách chọn các độ dài. Với mỗi cách chọn đó, có không quá $b(l_1) \cdots b(l_8) \leq C^8 (\omega + \epsilon)^L$ cách chọn các phần. Vậy ta có
$$ b(n) \leq M \, (L + 1)^8 \, C^8 \, (\omega + \epsilon)^L . $$
Lấy căn bậc $n$ và cho $n \to \infty$. Ta được $\omega \leq (\omega + \epsilon)^{3/4}$ với mỗi $\epsilon > 0$, nên $\omega \leq \omega^{3/4}$. Cùng với $\omega \geq 1$, điều này cho $\omega = 1$.

*Cận dưới.* Theo @thm:grow-grigorchuk và @prop:grow-invariant, các nhóm $\mathfrak{G}$ và $\mathfrak{G} \times \mathfrak{G}$ có cùng kiểu tăng trưởng. Hình cầu bán kính $2n$ trong $\mathfrak{G} \times \mathfrak{G}$, đối với các phần tử sinh $(s, 1)$ và $(1, s)$, chứa $B(n) \times B(n)$. Vậy có một số nguyên $K \geq 2$ với
$$ b(n)^2 \leq K \, b(Kn) \qquad \text{với mọi } n \geq 1 . $$ {#eq:grow-square}
Đặt $\beta(n) = b(n)/K$. Khi đó $\beta(Kn) \geq \beta(n)^2$. Vì $\mathfrak{G}$ là vô hạn, có $n_0$ với $\beta(n_0) \geq 2$. Bằng quy nạp, ta có $\beta(K^in_0) \geq 2^{2^i}$. Với $n \geq n_0$, cho $i$ là số nguyên với $K^in_0 \leq n < K^{i+1}n_0$, và đặt $\alpha = \log 2/\log K$. Khi đó $b(n) \geq 2^{2^i}$ và $2^i = (K^i)^\alpha > (n/(Kn_0))^\alpha$. Đây là cận cần tìm với $c = (Kn_0)^{-\alpha}$. Cận này lớn hơn mỗi hàm $Cn^d$ khi $n$ đủ lớn.
:::

Theo @thm:grow-milnor-wolf, một nhóm có tăng trưởng trung gian không phải là giải được ảo. Trong @fig:grow-grigorchuk, ta so sánh $\mathfrak{G}$ với hai nhóm khác.

::: figure fig:grow-grigorchuk {fig=g17-grow-grigorchuk width=1.0}
Các số $\log_2 b(n)$ với $1 \leq n \leq 16$. (a) Theo $\log_2 n$, một lũy thừa là một đường thẳng. Các dấu chấm của $\mathfrak{G}$ và $L_2$ cong lên trên. (b) Theo $n$, một hàm mũ là một đường thẳng. Các dấu chấm của $L_2$ tiến gần đến một đường thẳng có hệ số góc $\log_2 \varphi = 0.694$, còn các bước của $\mathfrak{G}$ nhìn chung nhỏ dần.
:::

## Bài toán từ

Từ @eq:grow-parts, ta có một phép kiểm tra nhanh cho $w = 1$ mà không cần danh sách hệ thức nào.

::: algorithm alg:grow-grigorchuk (Bài toán từ trong nhóm Grigorchuk)
*Đầu vào:* một từ $w$ theo các chữ cái $a, b, c, d$. *Đầu ra:* $w = 1$ trong $\mathfrak{G}$ hay không.

1. Rút gọn $w$. Nếu $w$ rỗng, trả về có. Nếu $w$ có một chữ cái, hoặc có một số lẻ chữ cái $a$, trả về không.
2. Tính các từ $w_0$ và $w_1$ của hai phần. Trả về có nếu thuật toán trả về có cho cả hai từ.
:::

Thuật toán kết thúc, vì mỗi phần có không quá $\frac12(|w| + 1) < |w|$ chữ cái nếu $|w| \geq 2$. Có khoảng $\log_2 |w|$ tầng.

```go file=examples/G17/growth/grigorchuk.go region=word
// IsOne says whether the word w in a, b, c, d is 1 in Grigorchuk's group.
func IsOne(w string) bool {
    w = Reduce(w)
    if len(w) < 2 {
        return w == ""
    }
    odd, w0, w1 := Split(w)
    return odd == 0 && IsOne(w0) && IsOne(w1)
}
```

Để tính các mặt cầu bằng @alg:grow-spheres, ta cần một tên cho mỗi phần tử thay cho một dạng chuẩn tắc. Tên này là một số ứng với một bộ ba: tính chẵn lẻ của số chữ cái $a$ và tên của hai phần. Các mặt cầu đầu tiên có $1, 4, 6, 12, 17, 28, 40, 68, 95, 156$ phần tử.

## Những điều đã biết

Bốn kết quả sau vượt ra ngoài chương này, và ta phát biểu chúng mà không chứng minh.

- *Số mũ của $\mathfrak{G}$.* Cho $\lambda_0$ là nghiệm dương của $X^3 - X^2 - 2X - 4$. Khi đó $\frac{\log \log b(n)}{\log n}$ hội tụ đến $\frac{\log 2}{\log \lambda_0} = 0.7674$ khi $n \to \infty$ [@erschlerzheng2020]. Chứng minh của ta cho một số mũ nhỏ hơn, và @exr:grow-square-root cải thiện nó thành $\frac12$.
- *Giả thuyết về khoảng trống.* Grigorchuk hỏi một nhóm có kiểu tăng trưởng nhỏ hơn ngặt kiểu của $e^{\sqrt n}$ có luôn có tăng trưởng đa thức hay không [@grigorchuk2014]. Đến tháng 12 năm 2026, ta không biết chứng minh hay phản ví dụ nào.
- *Một dạng hữu hạn của định lý Gromov.* Có một số $C$ với tính chất sau. Nếu một hình cầu thỏa mãn $b(R) \leq R^d$ với một $R > \exp(\exp(Cd^C))$ nào đó, thì $G$ lũy linh ảo [@shalomtao2010].
- *Các nhóm xấp xỉ.* Trong một nhóm, xét các tập hữu hạn $E = E^{-1}$ với $1 \in E$ mà $E \cdot E$ được phủ bởi một số bị chặn các bản tịnh tiến của $E$. Breuillard, Green và Tao mô tả các tập như vậy. Kết quả của họ cho một chứng minh mới của định lý Gromov [@breuillardgreentao2012].

::: check chk:grow-intermediate
1. Tính $b(110)$, $a(b(010))$ và các phần của $abab$.
2. Chứng tỏ rằng $(ad)^4 = 1$ bằng @alg:grow-grigorchuk.
3. Số $|g_0| + |g_1|$ có các giá trị nào với $g = b$, $g = d$ và $g = abab$? Vì sao một lần tách không đủ để được một nhân tử nhỏ hơn $1$?
:::
