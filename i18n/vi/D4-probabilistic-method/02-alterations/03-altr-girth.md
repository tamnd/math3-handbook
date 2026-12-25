---
title: Lại bàn về chu vi vòng lớn và sắc số lớn
source: content/D4-probabilistic-method/02-alterations/03-altr-girth.md
source_hash: "58aecb86"
translator: agent
reviewed_by: ""
---

D3 đã chứng minh định lý Erdős (@thm:vcol-erdos-girth): với mọi $k$ và $g$, có một đồ thị có [[girth|chu vi vòng]] lớn hơn $g$ và sắc số lớn hơn $k$. Chứng minh của nó là phương pháp xóa. Một đồ thị ngẫu nhiên $G(n, p)$ với $p = n^{\theta - 1}$ và $0 < \theta < 1/g$, với một xác suất dương, có ít hơn $n/2$ chu trình độ dài nhiều nhất $g$ và không có tập độc lập nào cỡ $a = \lceil 3 \ln n / p \rceil$. Ta xóa một đỉnh khỏi mỗi chu trình ngắn. Đồ thị còn lại có hơn $n/2$ đỉnh, chu vi vòng lớn hơn $g$, và $\alpha < a$, nên sắc số của nó lớn hơn $n / (2a)$.

Bước đầu tiên cần số trung bình các chu trình ngắn. D3 đã chặn nó bởi $n^i p^i$ với mỗi độ dài $i$. Sau đây là giá trị chính xác.

::: proposition prop:altr-short-cycles (Chu trình ngắn trong một đồ thị ngẫu nhiên) {lean="none: counts of cycles in `G(n, p)`, which needs a theory of copies in random graphs"}
Cho $3 \le \ell \le n$. Số trung bình các chu trình độ dài $\ell$ trong $G(n, p)$ là
$$ \frac{n^{\underline{\ell}} \, p^\ell}{2 \ell} , \qquad n^{\underline{\ell}} = n (n - 1) \cdots (n - \ell + 1) . $$ {#eq:altr-cycles-mean}
Vậy số trung bình $X_g$ các chu trình độ dài nhiều nhất $g$ thỏa
$$ \mathbb{E}[X_g] = \sum_{\ell = 3}^{g} \frac{n^{\underline{\ell}} \, p^\ell}{2 \ell} \le \sum_{\ell = 3}^{g} \frac{(np)^\ell}{2 \ell} . $$
:::

::: proof
Một dãy $(v_1, \dots, v_\ell)$ gồm các đỉnh phân biệt cho chu trình với các cạnh $v_1 v_2, \dots, v_{\ell - 1} v_\ell, v_\ell v_1$ trong $K_n$. Có $n^{\underline{\ell}}$ dãy như vậy. Mỗi chu trình đến từ $2 \ell$ dãy: chu trình có $\ell$ đỉnh mà một dãy có thể bắt đầu từ đó, và hai chiều. Vậy $K_n$ có $n^{\underline{\ell}} / (2 \ell)$ chu trình độ dài $\ell$. Một chu trình cố định có $\ell$ cạnh, nên theo @lem:vcol-random-pairs nó nằm trong $G(n, p)$ với xác suất $p^\ell$. Tính tuyến tính của kỳ vọng cho @eq:altr-cycles-mean, và lấy tổng theo $\ell$ cho khẳng định thứ hai, với $n^{\underline{\ell}} \le n^\ell$.
:::

Với $p = n^{\theta - 1}$ ta được $np = n^\theta$, và cận này nhiều nhất là $g \, n^{\theta g}$. Vì $\theta g < 1$, đây là một phần nhỏ của $n$ khi $n$ lớn. @fig:altr-girth cho thấy trung bình tụt lại sau $n$ nhanh đến mức nào.

::: figure fig:altr-girth {fig=d4-altr-girth width=1}
Số trung bình các chu trình độ dài 3 và 4 trong $G(n, p)$ với $p = n^{\theta - 1}$, chia cho $n/2$, với $\theta = 1/8$, $1/6$ và $1/5$. Theo bất đẳng thức Markov, tỉ số này chặn xác suất để có ít nhất $n/2$ chu trình ngắn. Nó tiến về 0 như $n^{4\theta - 1}$.
:::

Phép xóa trong D3 bỏ đi các đỉnh, vì các đỉnh mang cận của $\alpha$. Khi chỉ số cạnh là quan trọng, ta nên bỏ đi các cạnh.

::: example ex:altr-girth-edges (Nhiều cạnh và không có chu trình ngắn)
Cho $g \ge 3$. Ta tìm một đồ thị có $n$ đỉnh, chu vi vòng lớn hơn $g$ và nhiều cạnh. Lấy $G(n, p)$ với $np = t \ge 2$. Số cạnh trung bình là $p \binom{n}{2} = t (n - 1)/2$. Theo @prop:altr-short-cycles, và tổng cấp số nhân với công bội $1/t \le 1/2$,
$$ \mathbb{E}[X_g] \le \frac{1}{6} \sum_{\ell = 3}^{g} t^\ell \le \frac{1}{6} \cdot \frac{t^g}{1 - 1/t} \le \frac{t^g}{3} . $$
Bỏ một cạnh khỏi mỗi chu trình ngắn. Số trung bình các cạnh còn lại ít nhất là $t (n - 1)/2 - t^g / 3$. Lấy $t = n^{1/(g - 1)}$, để $t^g = t^{g - 1} t = n t$. Khi đó trung bình ít nhất là $t (n - 1)/2 - tn/3 = t (n - 3)/6$. Vậy với $n \ge 2^{g - 1}$, có một đồ thị có $n$ đỉnh và chu vi vòng lớn hơn $g$ với ít nhất
$$ \frac{(n - 3) \, n^{1/(g - 1)}}{6} $$
cạnh. Với $g = 4$, đồ thị không có $C_3$ và không có $C_4$, và nó có khoảng $n^{4/3}/6$ cạnh. Đồ thị liên thuộc của một mặt phẳng xạ ảnh hữu hạn có chu vi vòng 6 và khoảng $n^{3/2} / (2 \sqrt{2})$ cạnh. Vậy phép xóa cho một lũy thừa của $n$ lớn hơn 1, nhưng không phải lũy thừa tốt nhất.
:::

Cùng chứng minh đó dùng được cho các hệ tập. Một siêu đồ thị $k$-đều là một họ các tập $k$ phần tử, gọi là các cạnh của nó, lấy từ một tập đỉnh. Sắc số của nó là số màu nhỏ nhất trong một cách tô các đỉnh mà không cạnh nào đơn sắc. Một chu trình độ dài $\ell \ge 2$ là một dãy các đỉnh phân biệt $v_1, \dots, v_\ell$ và các cạnh phân biệt $e_1, \dots, e_\ell$ với $v_i, v_{i+1} \in e_i$, trong đó $v_{\ell + 1} = v_1$. Một chu trình độ dài 2 là một cặp cạnh có chung hai đỉnh.

::: proposition prop:altr-hypergraph-girth (Erdős và Hajnal) {lean="none: cycles in hypergraphs and a random construction; the proof is long"}
Với mọi số nguyên $k \ge 2$, $g \ge 2$ và $r \ge 2$, có một siêu đồ thị $k$-đều không có chu trình nào độ dài nhiều nhất $g$ và có sắc số lớn hơn $r$.
:::

P. Erdős và A. Hajnal chứng minh điều này năm 1966 [@erdoshajnal1966]. Một siêu đồ thị $k$-đều ngẫu nhiên với khoảng $n^{1 + \theta}$ cạnh, với một $\theta > 0$ nhỏ, có ít chu trình ngắn và không có tập độc lập lớn. Xóa một đỉnh khỏi mỗi chu trình ngắn là xong chứng minh, như với đồ thị. Với $k = 2$, đó là @thm:vcol-erdos-girth.

::: check chk:altr-girth
1. $K_5$ có bao nhiêu chu trình độ dài 4? Kiểm tra câu trả lời của bạn bằng @eq:altr-cycles-mean.
2. Vì sao @ex:altr-girth-edges bỏ đi các cạnh, trong khi chứng minh của @thm:vcol-erdos-girth bỏ đi các đỉnh?
3. Trong @prop:altr-short-cycles, bước nào dùng việc $\ell$ cạnh của một chu trình là các cặp phân biệt?
:::
