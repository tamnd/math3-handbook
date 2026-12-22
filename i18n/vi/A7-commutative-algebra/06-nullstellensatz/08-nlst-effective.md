---
title: "Các dạng hiệu quả"
source: content/A7-commutative-algebra/06-nullstellensatz/08-nlst-effective.md
source_hash: "e7c93190"
translator: agent
reviewed_by: ""
---

Để tính một chứng chỉ $1 = g_1 f_1 + \dots + g_m f_m$, ta cần một chặn cho bậc của các $g_i$.

## Đại số tuyến tính với bậc bị chặn

Cố định $N$, và tìm các $g_i$ có bậc toàn phần không quá $N$. Số đơn thức có bậc không quá $N$ theo $n$ biến là $\binom{n + N}{n}$. Vậy có $m\binom{n + N}{n}$ hệ số chưa biết, và @eq:nlst-certificate cho một phương trình tuyến tính ứng với mỗi đơn thức.

Phép khử Gauss cho cùng một câu trả lời trên $k$ và trên $\overline{k}$. Vậy giá trị nhỏ nhất của $N$ không đổi khi thay $k$ bởi $\overline{k}$. Ta vừa chứng minh lại phần 3 của @cor:nlst-any-field bằng con đường này.

Nếu biết trước một chặn $N$ thì một hệ tuyến tính duy nhất quyết định được các đa thức có không điểm chung trên $\overline{k}$ hay không.

## Hai chặn

Cho $f_1, \dots, f_m \in k[x_1, \dots, x_n]$ có bậc toàn phần không quá $d$ và không có không điểm chung trong $\overline{k}^n$. Năm 1926 Hermann chứng minh rằng có một chứng chỉ với
$$ \deg(g_i f_i) \leq 2 (2d)^{2^{n-1}} \quad \text{với mọi } i $$ {#eq:nlst-hermann}
[@hermann1926]. Chặn này là hàm mũ kép theo $n$. Năm 1988 Kollár chứng minh rằng với $n \geq 2$ luôn có một chứng chỉ với
$$ \deg(g_i f_i) \leq \max(3, d)^n $$ {#eq:nlst-kollar}
[@kollar1988]. Ta phát biểu cả hai chặn theo cách phần mở đầu của [@krickpardosombra2001] thuật lại, và ta không chứng minh chúng. Với $n = 3$ và $d = 3$, chặn thứ nhất là $2 \cdot 6^4 = 2592$, còn chặn thứ hai là $27$.

Chặn của Kollár cần $n \geq 2$. Trên $\mathbb{Q}$, mọi chứng chỉ $1 = g_1 x^4 + g_2 (x - 1)^4$ đều có $\deg(g_1 x^4) \geq 7$. Thật vậy, đạo hàm cho thấy $(x - 1)^3$ chia hết $4g_1 + x g_1'$, mà đa thức này khác không, nên $\deg g_1 \geq 3$.

## Một hệ cần bậc lớn

Không có chặn nào có thể nhỏ hơn nhiều so với chặn của Kollár. Với hai biến, ta có thể chứng minh điều này bằng tay.

::: example ex:nlst-degree (Một chứng chỉ có bậc $d^2$)
Cho $d \geq 2$, và cho
$$ f_1 = x^d , \qquad f_2 = 1 - x y^{d-1} $$
trong $k[x, y]$, với một trường $k$ bất kỳ. Một không điểm chung sẽ có $x = 0$, và khi đó $f_2 = 1$. Vậy không có không điểm chung nào. Với $u = x y^{d-1}$, ta có $1 = u^d + (1 - u)(1 + u + \dots + u^{d-1})$, đó chính là chứng chỉ
$$ 1 = y^{d(d-1)} \cdot f_1 + (1 + u + \dots + u^{d-1}) \cdot f_2 . $$
Ở đây $\deg g_1 = \deg g_2 = d(d-1)$, và $\deg(g_1 f_1) = d^2$.

Không có chứng chỉ nào mà $g_1$ có bậc nhỏ hơn. Cho $1 = g_1 f_1 + g_2 f_2$, và thế $x = t^{d-1}$ và $y = 1/t$ với một biến $t$. Khi đó $x y^{d-1} = 1$, nên $f_2$ trở thành $0$, và
$$ g_1(t^{d-1}, 1/t) \cdot t^{d(d-1)} = 1 . $$
Vậy hạng tử $t^{-d(d-1)}$ xuất hiện trong $g_1(t^{d-1}, 1/t)$. Một đơn thức $x^i y^j$ trở thành $t^{(d-1)i - j}$. Vậy có một đơn thức của $g_1$ với $(d - 1)i - j = -d(d-1)$, do đó $j \geq d(d-1)$. Điều này chứng minh $\deg g_1 \geq d^2 - d$ và $\deg(g_1 f_1) \geq d^2$. Với $d \geq 3$, đây đúng bằng chặn của Kollár.
:::

Các điểm $(t^{d-1}, 1/t)$ chạy dọc theo đường cong $f_2 = 0$, và trên đó $f_1 = t^{d(d-1)}$ dần tới $0$ khi $t$ dần tới $0$. Vậy hai đường cong chỉ gặp nhau ở vô cực, và $g_1$ phải tăng đủ nhanh để bù cho giá trị nhỏ của $f_1$. Với $n$ biến, cùng ý tưởng này cho các hệ bậc $d$ cần $\deg(g_1 f_1) \geq d^n$, như trong @exr:nlst-degree-three với $n = 3$. Các ví dụ loại này là của Masser và Philippon, như [@krickpardosombra2001] thuật lại.

Các bài kiểm thử trong `examples/A7/nullstellensatz` xác nhận điều này. Với $d = 2$, không có chứng chỉ nào với $N = 1$, và có một chứng chỉ với $N = 2$. Với $d = 3$, giá trị nhỏ nhất của $N$ là $6$.

Tìm kiếm với bậc bị chặn thì chậm. Chương 13 tính chứng chỉ bằng một cơ sở Gröbner của $(f_1, \dots, f_m)$, cơ sở này chứa một hằng số khác không đúng khi iđêan là cả vành. Cùng với @lem:nlst-rabinowitsch, nó cũng quyết định được một đa thức có nằm trong căn của một iđêan hay không.

@fig:nlst-map cho thấy các kết quả của chương phụ thuộc lẫn nhau ra sao.

::: figure fig:nlst-map {fig=a7-nlst-map width=0.95}
Các kết quả chính của chương. Một mũi tên từ ô này sang ô khác có nghĩa là kết quả thứ nhất được dùng để chứng minh kết quả thứ hai. Màu nhấn đánh dấu bổ đề Zariski, mà mọi kết quả ở cột thứ hai và thứ ba đều dùng tới. Phép chuẩn hóa Noether được chứng minh mà không cần nó.
:::

::: check chk:nlst-effective
1. Việc tìm một chứng chỉ có bao nhiêu hệ số chưa biết khi $m = 2$, $n = 2$ và $N = 6$?
2. Hãy viết ra chứng chỉ của @ex:nlst-degree với $d = 2$ và kiểm tra nó.
3. Cho $f_1, f_2 \in \mathbb{Q}[x]$ là các đa thức khác hằng một biến, không có nghiệm phức chung. Bằng phép chia có dư, hãy chứng minh rằng có một chứng chỉ với $\deg g_1 < \deg f_2$ và $\deg g_2 < \deg f_1$.
:::
