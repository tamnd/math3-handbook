---
title: "Những số mũ nào xuất hiện?"
source: content/D7-extremal-combinatorics/03-bipartite-turan/07-zara-exponents.md
source_hash: "e3f9dc2d"
translator: agent
reviewed_by: ""
---

Ta nói rằng một đồ thị $H$ có [số mũ]{.idx} $\alpha$ nếu có các hằng số $c_1, c_2 > 0$ sao cho $c_1 n^\alpha \le \operatorname{ex}(n, H) \le c_2 n^\alpha$ với mọi $n$ đủ lớn. Số mũ mô tả cấp của $\operatorname{ex}(n, H)$, sai khác một hằng số. Những số nào là số mũ?

::: proposition prop:zara-exponents (Ba loại đồ thị)
Cho $H$ là một đồ thị có ít nhất hai cạnh.

1. Nếu $H$ không phải là đồ thị hai phía, thì $H$ có số mũ 2.
2. Nếu $H$ là một rừng, thì $H$ có số mũ 1.
3. Nếu $H$ là đồ thị hai phía và chứa một chu trình, thì có các số $1 < \alpha \le \beta < 2$ và $c_1, c_2 > 0$, phụ thuộc vào $H$, với $c_1 n^\alpha \le \operatorname{ex}(n, H) \le c_2 n^\beta$ với mọi $n \ge 2$. Vậy nếu $H$ có một số mũ, thì số mũ đó lớn hơn 1 và nhỏ hơn 2.
:::

::: proof
1. Đồ thị hai phía đầy đủ với hai phía có kích thước $\lfloor n/2 \rfloor$ và $\lceil n/2 \rceil$ không chứa $H$. Vậy $\lfloor n^2/4 \rfloor \le \operatorname{ex}(n, H) \le \binom{n}{2}$.
2. Đây là @exr:zara-forest.
3. Cho $s \le t$ là kích thước của hai phía của $H$. Một chu trình cần hai đỉnh trong mỗi phía, nên $s \ge 2$. Theo @thm:tur-kst, cận trên đúng với $\beta = 2 - 1/s$ và $c_2 = t$. Với cận dưới, cho $C_{2k}$ là một chu trình trong $H$. Một đồ thị không chứa $C_{2k}$ thì không chứa $H$, nên @eq:zara-deletion dưới đây cho $\alpha = 1 + 1/(2k - 1)$ và $c_1 = \frac{1}{8}$.
:::

Cận dưới là một áp dụng của phương pháp xóa. Với $k \ge 2$ và $n \ge 2$, ta khẳng định rằng
$$ \operatorname{ex}(n, C_{2k}) \ge \frac{1}{8} \, n^{1 + 1/(2k-1)} . $$ {#eq:zara-deletion}
Đặt $a = n^{1/(2k-1)}$, và lấy đồ thị ngẫu nhiên $G(n, p)$ với $p = a/n \le 1$. Số cạnh trung bình là $p \binom{n}{2} = a(n - 1)/2$. Theo @prop:altr-short-cycles, số chu trình độ dài $2k$ trung bình không quá $(np)^{2k}/(4k)$ nếu $2k \le n$, và bằng 0 trong trường hợp còn lại. Ở đây $(np)^{2k}/(4k) = a \cdot a^{2k - 1}/(4k) = an/(4k) \le an/8$. Bỏ một cạnh khỏi mỗi chu trình như vậy. Số cạnh còn lại trung bình ít nhất là $a(n - 1)/2 - an/8 = a(3n - 4)/8 \ge an/8$, vì $n \ge 2$. Vậy có một đồ thị có ít nhất chừng đó cạnh và không có $C_{2k}$.

Với $C_4$, $C_6$ và $C_{10}$, điều này cho các số mũ $\frac{4}{3}$, $\frac{6}{5}$ và $\frac{10}{9}$, nhỏ hơn các giá trị đúng $\frac{3}{2}$, $\frac{4}{3}$ và $\frac{6}{5}$. @fig:zara-exponents cho thấy mười đồ thị đã biết số mũ.

::: figure fig:zara-exponents {fig=d7-zara-exponents width=1}
Đoạn từ 1 đến 2 với các số mũ của mười đồ thị. Số mũ là 1 với đường đi $P_4$, $\frac{6}{5}$ với $C_{10}$, $\frac{4}{3}$ với $C_6$ và $\theta_{3,3}$, và $\frac{3}{2}$ với $C_4$ và $K_{2,3}$. Nó là $\frac{5}{3}$ với $K_{3,3}$, $\frac{7}{4}$ với $K_{4,7}$, $\frac{9}{5}$ với $K_{5,25}$, và 2 với $K_3$.
:::

Các giá trị này đến từ chương này và từ các kết quả mà chương phát biểu. Số mũ của $C_{10}$ và $C_6$ đến từ @cor:zara-three-orders, và số mũ của $\theta_{3,3}$ đến từ @exr:zara-theta và đồ thị con $C_6$. Giá trị cho $K_{2,3}$ đến từ đồ thị con $C_4$ của nó và @thm:tur-kst. Với $K_{4,7}$ và $K_{5,25}$, đó là định lý về đồ thị chuẩn đã được phát biểu, với $3! + 1 = 7$ và $4! + 1 = 25$.

## Các trường hợp còn mở

Với phần lớn các đồ thị hai phía, số mũ chưa được biết, và người ta thậm chí chưa biết có phải mọi đồ thị hai phía đều có một số mũ hay không. Ba ví dụ nhỏ cho thấy tình trạng hiểu biết hiện nay.

| Đồ thị | Số mũ dưới | Số mũ trên | Lý do |
| --- | --- | --- | --- |
| $C_8$ | $6/5$ | $5/4$ | @sec:zara-wenger và @thm:zara-bondy-simonovits |
| $K_{4,4}$ | $5/3$ | $7/4$ | @cor:zara-k33 và @thm:tur-kst |
| đồ thị của khối lập phương | $3/2$ | $8/5$ | đồ thị con $C_4$, và một định lý của Erdős và Simonovits |

Cận cho đồ thị của khối lập phương có trong bài tổng quan [@furedisimonovits2013], và nó tốt hơn số mũ $\frac{5}{3}$ mà @thm:drch-turan-bipartite cho.

## Giả thuyết về số mũ hữu tỉ

P. Erdős và M. Simonovits phỏng đoán rằng mọi số hữu tỉ $r$ với $1 \le r \le 2$ là số mũ của một đồ thị nào đó. Ngoài 1 và 2, các đồ thị của chương này chỉ cho các số có dạng $1 + \frac{1}{k}$ và $2 - \frac{1}{s}$. Năm 2018, B. Bukh và D. Conlon đã chứng minh rằng mọi số hữu tỉ trong $[1, 2]$ là số mũ của một *họ* hữu hạn các đồ thị, trong đó một đồ thị phải tránh mọi thành viên của họ [@bukhconlon2018]. Các đồ thị của hai ông được định nghĩa bằng các phương trình đa thức ngẫu nhiên trên một trường hữu hạn. Định lý về đồ thị chuẩn dùng các phương trình cố định. Với các phương trình ngẫu nhiên, một hệ phương trình hoặc có ít nghiệm, hoặc có một tập nghiệm lớn, và trường hợp thứ hai đủ hiếm để dùng được phương pháp xóa. Ta phát biểu điều này mà không chứng minh.

Với các đồ thị đơn lẻ, nhiều bài báo sau năm 2018 đã tìm thêm được các số mũ hữu tỉ, nhưng chưa phải là tất cả. Ngày 13 tháng 10 năm 2026, một bản thảo xuất hiện với tuyên bố rằng giả thuyết đúng cho các đồ thị đơn lẻ [@conlon2026]. Các tác giả viết rằng họ trình bày một chứng minh mà Epoch AI tuyên bố, và họ giải thích chứng minh đó dựa trên các công trình trước như thế nào. Bản thảo này chưa được bình duyệt khi chương này được viết, nên ta ghi lại nó như một tuyên bố và không dùng nó cho việc gì.

::: check chk:zara-exponents
1. Tìm một cận trên và một cận dưới cho số mũ của đồ thị gồm $C_6$ và thêm một cạnh giữa hai đỉnh đối diện.
2. Vì sao số mũ của $K_{4,7}$ cũng là số mũ của $K_{4,t}$ với mỗi $t \ge 7$?
3. Một đồ thị $H$ có hai thành phần liên thông, một tam giác và một chu trình $C_4$. Số mũ của nó là bao nhiêu?
:::
