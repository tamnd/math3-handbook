---
title: Không gian dãy
source: content/N10-dynamical-systems/08-symbolic-dynamics/01-symb-sequences.md
source_hash: "53739c6f"
translator: agent
reviewed_by: ""
---

Tên của các điểm trong ví dụ mở đầu là các dãy vô hạn các ký hiệu. Mục này biến tập tất cả các dãy như vậy thành một không gian mêtric. Hai dãy gần nhau khi chúng trùng nhau trên một khối đầu dài, và không gian này hóa ra là một bản sao của tập Cantor.

## Dãy ký hiệu

Cố định một số nguyên $N \ge 2$ và bảng chữ cái $\{ 0, 1, \ldots, N - 1 \}$. Một từ độ dài $n$ là một chuỗi hữu hạn $w = w_0 w_1 \ldots w_{n-1}$ các ký hiệu, và một dãy là một chuỗi vô hạn $s = s_0 s_1 s_2 \ldots$, đánh chỉ số từ $0$. Gọi $\delta(a, b)$ là $0$ khi $a = b$ và là $1$ trong trường hợp ngược lại.

::: definition def:symb-sequence-space (Không gian dãy)
Không gian dãy $\Sigma_N$ là tập tất cả các dãy $s = s_0 s_1 s_2 \ldots$ với $s_i \in \{ 0, 1, \ldots, N - 1 \}$, cùng với khoảng cách
$$ d(s, t) = \sum_{i = 0}^{\infty} \frac{\delta(s_i, t_i)}{2^i} . $$ {#eq:symb-metric}
:::

Chuỗi này hội tụ, và $0 \le d(s, t) \le 2$. Như một tập hợp, $\Sigma_2$ là khối lập phương Cantor $\{ 0, 1 \}^{\mathbb{N}}$ của @def:tych-cantor-cube. Khoảng cách @eq:symb-metric bằng hai lần mêtric tích @eq:cpt-product-metric của N3, dựng trên mêtric rời rạc $\delta$ của mỗi thừa số, với các chỉ số dời đi một. Vậy nó là một mêtric, và một dãy các điểm của $\Sigma_N$ hội tụ khi và chỉ khi mỗi tọa độ hội tụ, tức là khi mỗi tọa độ cuối cùng là hằng. Chẳng hạn, các điểm $t^{(k)} = 0^k 1 1 1 \ldots$, với $k$ số không ở đầu, hội tụ tới $000\ldots$, vì $d(t^{(k)}, 000\ldots) = 2^{1 - k}$.

Mêtric này coi trọng nhất chỗ khác nhau đầu tiên. Nếu $s$ và $t$ khác nhau lần đầu tại vị trí $n$, thì
$$ \frac{1}{2^n} \le d(s, t) \le \sum_{i \ge n} \frac{1}{2^i} = \frac{1}{2^{n-1}} . $$
Vậy vị trí đầu tiên mà hai dãy khác nhau xác định khoảng cách của chúng sai khác không quá một thừa số $2$.

## Tập trụ

Các tập các dãy bắt đầu bằng một từ cho trước đóng vai trò của các khoảng trên đường thẳng.

::: definition def:symb-cylinder (Tập trụ)
Cho $w = w_0 \ldots w_{n-1}$ là một từ độ dài $n \ge 1$. **Tập trụ** của $w$ là
$$ [w] = \{ s \in \Sigma_N : s_i = w_i \text{ với } 0 \le i < n \} . $$
:::

Các tập trụ độ dài $n$ cắt $\Sigma_N$ thành $N^n$ mảnh rời nhau, và mỗi mảnh được cắt thành $N$ tập trụ độ dài $n + 1$. Với $s \in \Sigma_N$, viết $[s_0 \ldots s_{n-1}]$ cho tập trụ độ dài $n$ chứa $s$.

::: proposition prop:symb-cylinders (Tập trụ và hình cầu)
Cho $s, t \in \Sigma_N$ và $n \ge 1$.

1. Nếu $s_i = t_i$ với mọi $i < n$, thì $d(s, t) \le 2^{-(n-1)}$. Nếu $d(s, t) < 2^{-(n-1)}$, thì $s_i = t_i$ với mọi $i < n$.
2. Hình cầu mở bán kính $2^{-(n-1)}$ tâm $s$ nằm trong tập trụ $[s_0 \ldots s_{n-1}]$, và tập trụ này nằm trong hình cầu đóng cùng bán kính.
3. Mọi tập trụ đều vừa mở vừa đóng, và các tập trụ tạo thành một cơ sở của tô pô của $\Sigma_N$.
:::

::: proof
Phần 1 là ước lượng ở trên: nếu chỗ khác nhau đầu tiên ở vị trí $m < n$, thì $d(s, t) \ge 2^{-m} \ge 2^{-(n-1)}$. Phần 2 phát biểu lại phần 1. Với phần 3, một điểm $t \in [w]$ với $w$ độ dài $n$ có hình cầu bán kính $2^{-(n-1)}$ tâm tại nó nằm trong $[w]$, theo phần 2, nên $[w]$ mở. Phần bù của nó là hợp của các tập trụ khác độ dài $n$, vốn là các tập mở, nên $[w]$ đóng. Mọi hình cầu mở tâm $s$ chứa một tập trụ $[s_0 \ldots s_{n-1}]$ với $n$ lớn, theo phần 2, nên các tập trụ tạo thành một cơ sở.
:::

@fig:symb-cylinders vẽ các tập trụ của $\Sigma_2$ như các mảnh của tập Cantor, qua ánh xạ của @thm:tych-cantor-cube.

::: figure fig:symb-cylinders {fig=n10-symb-cylinders panels=1 width=0.8}
Các tập trụ của $\Sigma_2$ có độ dài $n = 1, 2, 3, 4$, được vẽ dưới dạng ảnh của chúng qua $h(s) = \sum_k 2 s_k 3^{-(k+1)}$. Tập trụ $[w]$ đi tới phần của tập Cantor nằm trong khoảng độ dài $3^{-n}$ có các chữ số tam phân là $2w$. Các tập trụ chứa dãy $s = 01101001\ldots$ được vẽ bằng màu nhấn; chúng lồng nhau, mỗi hàng một tập. Hai dãy trong cùng một tập trụ độ dài $n$ cách nhau không quá $2^{-(n-1)}$ theo @eq:symb-metric.
:::

## Không gian dãy là một tập Cantor

Một điểm của một không gian mêtric là cô lập nếu có một hình cầu tâm tại nó không chứa điểm nào khác. Một không gian là hoàn toàn không liên thông nếu các tập con liên thông duy nhất của nó là tập rỗng và các tập một điểm.

::: proposition prop:symb-cantor (Không gian dãy)
Không gian $\Sigma_N$ compact, không có điểm cô lập, và hoàn toàn không liên thông. Ánh xạ
$$ h(s) = \sum_{k = 0}^{\infty} \frac{2 s_k}{3^{k+1}} $$
là một phép đồng phôi từ $\Sigma_2$ lên tập Cantor $C$, và nó biến mỗi tập trụ $[w]$ lên $C \cap I_w$, trong đó $I_w$ là khoảng của @prop:cpt-cantor-digits với các chữ số $2 w_0, \ldots, 2 w_{n-1}$.
:::

::: proof
Mỗi thừa số $\{ 0, \ldots, N - 1 \}$ hữu hạn, nên compact, và $\Sigma_N$ compact theo @thm:cpt-countable-product, vì mêtric của nó bằng hai lần mêtric tích. Cho $s \in \Sigma_N$ và $n \ge 0$, và cho $t$ chỉ khác $s$ tại vị trí $n$. Khi đó $d(s, t) = 2^{-n}$, nên mọi hình cầu tâm $s$ đều chứa các điểm khác, và $s$ không cô lập.

Cho $s \ne t$, và cho $n$ là một vị trí tại đó chúng khác nhau. Tập trụ $U = [s_0 \ldots s_n]$ vừa mở vừa đóng theo @prop:symb-cylinders, nó chứa $s$ và không chứa $t$. Một tập $Y$ chứa $s$ và $t$ là hợp của hai tập rời nhau $Y \cap U$ và $Y \setminus U$, cả hai đều mở trong $Y$ và cả hai đều khác rỗng. Vậy $Y$ không liên thông, và $\Sigma_N$ hoàn toàn không liên thông.

Khẳng định về $h$ là @thm:tych-cantor-cube, cùng với @prop:cpt-cantor-digits: các dãy trong $[w]$ đi tới các số của $C$ có $n$ chữ số tam phân đầu tiên là $2 w_0, \ldots, 2 w_{n-1}$.
:::

Cùng lập luận đó vẫn đúng với các chữ số $0, 2, \ldots, 2N - 2$ trong cơ số $2N - 1$. Vậy $\Sigma_N$ đồng phôi với một tập con của $[0, 1]$ được dựng giống như tập Cantor, bằng cách giữ lại $N$ khoảng bằng nhau trong số $2N - 1$ khoảng ở mỗi bước. Một định lý của Brouwer nói rằng mọi không gian mêtric compact hoàn toàn không liên thông và không có điểm cô lập đều đồng phôi với tập Cantor. Vậy mọi $\Sigma_N$ đều là một bản sao của $C$. Với $N = 4$, một phép đồng phôi trực tiếp viết mỗi ký hiệu bằng hai chữ số nhị phân (@exr:symb-distance).

::: check chk:symb-sequences
1. Tìm $d(s, t)$ với $s = 0101\,0000\ldots$ và $t = 0110\,0000\ldots$ trong $\Sigma_2$, cả hai đều bằng $0$ từ vị trí $4$ trở đi.
2. Tập trụ độ dài $3$ nào chứa hình cầu bán kính $\frac14$ tâm $s = 1011\ldots$?
3. Chứng minh rằng tập các dãy có $s_0 = s_1$ vừa mở vừa đóng trong $\Sigma_2$.
:::
