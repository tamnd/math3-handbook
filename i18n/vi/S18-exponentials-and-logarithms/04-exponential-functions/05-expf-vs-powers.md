---
title: "Cuộc đua với các lũy thừa"
source: content/S18-exponentials-and-logarithms/04-exponential-functions/05-expf-vs-powers.md
source_hash: "69799b01"
translator: agent
reviewed_by: ""
---

Hình mở đầu cho thấy $y = 2^x$ và $y = x^2$ cắt nhau ba lần. Giữa $x = 2$ và $x = 4$ parabol cao hơn: $3^2 = 9$ lớn hơn $2^3 = 8$. Sau $x = 4$ hàm số mũ dẫn trước. Parabol có bao giờ đuổi kịp lại không? Trong mục này ta chứng minh rằng không, và rằng mọi hàm số mũ với cơ số lớn hơn 1 rốt cuộc đều vượt mọi lũy thừa của $x$.

## Nhân đôi thắng bình phương

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| $n^2$ | 1 | 4 | 9 | 16 | 25 | 36 | 49 | 64 | 100 | 400 |
| $2^n$ | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 1024 | 1 048 576 |

Bảng gợi ý rằng $2^n > n^2$ kể từ $n = 5$. Một bảng không thể kiểm tra mọi $n$, nhưng một cái thang thì có thể, như trong chứng minh bất đẳng thức Bernoulli.

::: proposition prop:expf-square (Nhân đôi thắng bình phương)
Với mọi số tự nhiên $n \ge 5$, $2^n > n^2$.
:::

::: proof
Bậc thang đầu tiên: $2^5 = 32 > 25 = 5^2$. Bước từ một bậc lên bậc kế tiếp: cho $n \ge 5$ với $2^n > n^2$. Khi đó
$$ 2^{n+1} = 2 \cdot 2^n > 2n^2 = n^2 + n^2 \ge n^2 + 5n > n^2 + 2n + 1 = (n + 1)^2, $$
vì $n^2 \ge 5n$ với $n \ge 5$, và $5n > 2n + 1$. Vậy bất đẳng thức leo từ mỗi bậc lên bậc kế tiếp, và nó đúng với mọi $n \ge 5$. @fig:expf-ladder cho thấy các bậc đầu tiên.
:::

::: figure fig:expf-ladder {fig=s18-expf-ladder width=0.8}
Các giá trị $n^2$ (cột sáng) và $2^n$ (cột tối) với $n = 1$ đến $8$. Các cột bằng nhau tại $n = 2$ và $n = 4$, và bình phương dẫn trước tại $n = 3$. Kể từ $n = 5$ cột tối cao hơn, và khoảng cách tăng lên sau mỗi bước.
:::

Mệnh đề nói về các số tự nhiên. Ở giữa các số tự nhiên ta cần thêm một ý, vì các đường cong không phải là những cái thang.

::: proposition prop:expf-square-real (Nhân đôi thắng bình phương trên trục số thực)
Với mọi số thực $x \ge 5$, $2^x > x^2$.
:::

::: proof
Trước hết cho $x \ge 6$, và cho $n$ là số tự nhiên với $n \le x < n + 1$. Ta chứng minh $2^n > (n + 1)^2$ với $n \ge 6$ bằng một cái thang. Bậc đầu tiên là $2^6 = 64 > 49$. Nếu $2^n > (n + 1)^2$, thì $2^{n + 1} > 2(n + 1)^2$, và $2(n + 1)^2 - (n + 2)^2 = n^2 - 2 > 0$. Vậy $2^x \ge 2^n > (n + 1)^2 > x^2$, theo quy tắc thứ tự.

Với $5 \le x < 6$, chia khoảng thành hai nửa. Với $5 \le x \le 5.5$ ta được $2^x \ge 2^5 = 32 > 30.25 = 5.5^2 \ge x^2$. Với $5.5 \le x < 6$ ta được $2^x \ge 2^{5.5} = 32\sqrt{2} > 45 > 36 > x^2$.
:::

Cùng cách chia đôi này cũng chứng minh được bất đẳng thức với $4.75 \le x \le 5$, nhưng gần $x = 4$ hai đường cong đến gần nhau tới mức ta cần các công cụ của N1 Giải tích. Các đồ thị trong @fig:expf-race cho thấy kết quả: sau giao điểm tại 4, hai đường cong không bao giờ gặp lại nhau.

::: figure fig:expf-race {fig=s18-expf-race width=0.9}
Cuộc đua. (a) $y = 2^x$ và $y = x^2$ với $-2 \le x \le 6$, với các giao điểm tại khoảng $-0.767$, tại 2 và tại 4. (b) Cuộc đua cho tới $x = 12$, có thêm $y = x^3$. Lập phương dẫn trước từ khoảng $x = 1.37$ đến khoảng $x = 9.94$, rồi $2^x$ vượt qua nó mãi mãi.
:::

## Mọi cơ số, mọi lũy thừa

Một cơ số gần 1, chẳng hạn $1.1$, tăng chậm. Tại $x = 10$ lũy thừa $1.1^{10} \approx 2.59$ thấp hơn nhiều so với $10^2 = 100$. Dù vậy, rốt cuộc hàm số mũ vẫn thắng.

::: theorem thm:expf-beats-powers (Tăng trưởng theo hàm mũ thắng mọi lũy thừa)
Cho $b > 1$, và cho $k \ge 1$ là một số tự nhiên. Khi đó $b^n > n^k$ với mọi số tự nhiên $n$ đủ lớn.
:::

::: proof
Đặt $c = b^{1/k}$. Khi đó $c > 1$, theo @thm:expf-shape. Theo @prop:dbl-wins, tăng theo hệ số $c$ thắng tăng theo một lượng cố định: có một số tự nhiên $N$ với $c^n > n$ với mọi $n \ge N$. Cả hai vế đều dương, nên nâng chúng lên lũy thừa $k$ giữ nguyên thứ tự (@prop:rexp-base-order). Vậy $b^n = \left(c^n\right)^k > n^k$ với mọi $n \ge N$.
:::

Chứng minh cho một chặn của $N$ từ @prop:dbl-wins. Với $b = 1.1$ và $k = 2$ nó cho một số lớn, còn giao điểm thật đến sớm hơn: $1.1^x$ vượt $x^2$ tại khoảng $x = 95.7$. @fig:expf-slow cho thấy cuộc đua này. Trong một thời gian dài hàm số mũ chậm có vẻ thua, rồi sau đó nó thắng.

::: figure fig:expf-slow {fig=s18-expf-slow width=0.75}
Cuộc đua chậm giữa $y = 1.1^x$ và $y = x^2$ với $0 \le x \le 110$. Parabol dẫn trước trong một thời gian dài. Tại khoảng $x = 95.7$ đường cong $1.1^x$ vượt qua nó, và sau đó dẫn trước mãi mãi.
:::

::: pitfall pit:expf-fast (Hàm mũ nghĩa là nhanh)
Ben nói: “Tăng trưởng theo hàm mũ là tăng trưởng nhanh.” Nhưng $1.001^x$ tăng rất ít sau 100 bước: khoảng 10 %, ít hơn hàm tuyến tính $1 + 0.002x$. Chữ “hàm mũ” cho biết biến nằm ở đâu, không cho biết đại lượng tăng nhanh thế nào lúc đầu. Điều mà @thm:expf-beats-powers hứa hẹn là rốt cuộc nó thắng.
:::

Đây là lý do vì sao một đại lượng tăng gấp đôi sẽ hết chỗ. Một dân số, một khoản nợ hay một dịch bệnh tăng theo một hệ số cố định sẽ vượt mọi tăng trưởng tuyến tính và mọi tăng trưởng đa thức, dù lúc đầu nó tăng chậm đến đâu.

::: check chk:expf-vs-powers
1. Kiểm tra bằng số rằng $2^n > n^2$ sai với $n = 3$ và đúng với $n = 5$, $6$ và $7$.
2. Chứng minh bằng một cái thang rằng $3^n > n^3$ với mọi số tự nhiên $n \ge 4$.
3. Trong chứng minh của @thm:expf-beats-powers với $b = 4$ và $k = 2$, $c$ bằng bao nhiêu?
4. Số nào lớn hơn, $1.01^{1000}$ hay $1000^2$? Dùng máy tính.
:::
